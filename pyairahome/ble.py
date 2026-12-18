"""BLE interaction class for Aira Home."""
# ble.py
from bleak_retry_connector import clear_cache as btc_clear_cache, establish_connection
from .device.heat_pump.command.v1.command_progress_pb2 import CommandProgress
from .device.heat_pump.ble.v1.chunked_message_pb2 import ChunkedMessage
from .device.heat_pump.ble.v1.get_data_pb2 import GetData, DataResponse
from bleak.backends.characteristic import BleakGATTCharacteristic
from .utils import Utils, BLEDiscoveryError, BLEConnectionError
from cryptography.hazmat.primitives.asymmetric import padding
from google.protobuf.message import Message, DecodeError
from cryptography.x509 import load_pem_x509_certificate
from typing import AsyncGenerator, Generator, cast
from .util.v1.uuid_pb2 import Uuid as Uuid1
from bleak import BleakScanner, BleakClient
from bleak.backends.device import BLEDevice
from .commands import CommandBase
from .enums import GetDataType
from .config import Settings
from uuid import UUID
from enum import Enum
import logging
import asyncio
import os

# Raw BLE frames used for integration development 
# Logged below DEBUG, so they don't show in ha or user logs, to avoid sensitive data leaks.
# Use `logging.getLogger("pyairahome.ble.raw").setLevel(pyairahome.config.Settings.RAW_LEVEL)`
_raw_logger = logging.getLogger("pyairahome.ble.raw")
def _raw(direction: str, characteristic: str, data: bytes) -> None:
    if _raw_logger.isEnabledFor(Settings.RAW_LEVEL):
        _raw_logger.log(Settings.RAW_LEVEL, "%s %s: %s", direction, characteristic, bytes(data).hex())

class Ble:
    """A client to interact with Aira devices over Bluetooth Low Energy (BLE)."""

    def __init__(self, airahome_instance, ext_loop: asyncio.AbstractEventLoop | None = None):
        """Initialize Cloud with reference to parent AiraHome instance."""
        self._ah_i = airahome_instance
        self.logger = self._ah_i.logger

        self.logger.debug("Initializing BLE instance")

        # setup asyncio loop, if explicitly provided use that one, otherwise try to get the running loop or create a new one
        self.loop = None
        # tracks loop ownership to destroy it in cleanup only if we own it
        self.loop_owner = False
        if ext_loop is not None:
            # explicitly provided external loop — always prefer this
            self.loop = ext_loop
        else:
            try:
                # try to get currently running loop (should work in any async context)
                self.loop = asyncio.get_running_loop()
            except RuntimeError:
                # no loop is running (called from sync context) — create a new event loop, which we own
                self.loop = asyncio.new_event_loop()
                self.loop_owner = True

        self.lock = asyncio.Lock()

        # store discovered devices to avoid rescanning
        self._discovery_cache = {} # uuid -> BleDevice
        # create a BleakScanner instance to always use for discovery
        self._scanner = None

        # store parts of received messages to reassemble them afterwards
        self._parts = {}
        self._lengths = {}
        self._progress = {}

        self._client = None
        self._last_client = None

    ###
    # Helper methods
    ###

    def _reset_client(self, client: BleakClient | None = None) -> None:
        """Reset the active client while retaining reference in _last_client for cache clearing."""
        self._last_client = client or self._client
        self._client = None

    def _run_async(self, coro, *args, **kwargs):
        """Helper method to run async methods."""
        # Check if we're in the same event loop that's already running
        try:
            running_loop = asyncio.get_running_loop()
        except RuntimeError:
            running_loop = None

        if running_loop is not None:
            if running_loop is self.loop:
                self.logger.debug("Attempted to run BLE operation in existing event loop directly, but blocking not allowed")
                raise RuntimeError("Cannot perform blocking BLE operation from within the same event loop. Use async methods directly, naming convention: `_methodname` for async methods.")
            else:
                if self.loop.is_running():
                    #self.logger.debug("Running BLE operation in existing event loop via thread-safe call")
                    future = asyncio.run_coroutine_threadsafe(coro(*args, **kwargs), self.loop)
                    return future.result()
                else:
                    #self.logger.debug("Cannot start idle loop while another loop is running")
                    raise RuntimeError("Cannot start a new event loop while another is already running in this thread. Provide a running external loop or call from a synchronous context.")
        else:
            if self.loop.is_running():
                #self.logger.debug("Running BLE operation in existing event loop via thread-safe call (from sync context)")
                future = asyncio.run_coroutine_threadsafe(coro(*args, **kwargs), self.loop)
                return future.result()
            else:
                #self.logger.debug("Running BLE operation in internal event loop")
                return self.loop.run_until_complete(coro(*args, **kwargs))

    def _on_device_adv(self, device, adv_data):
        """Callback for handling device advertisement events."""
        # Check for manufacturer data with company ID 0xFFFF (read below about this)
        if adv_data.manufacturer_data:
            for company_id, data_bytes in adv_data.manufacturer_data.items():
                if company_id == 0xFFFF:
                    if len(data_bytes) != 16:
                        self.logger.debug(f"Skipping manufacturer data with unexpected length {len(data_bytes)} (expected 16 bytes for UUID).")
                        continue
                    uuid = str(UUID(bytes=bytes(data_bytes)))
                    if uuid not in self._discovery_cache:
                        self.logger.debug(f"Discovered potential Aira device: {uuid} - {device.name} ({device.address})")
                    self._discovery_cache[uuid] = device
                    return

    def _on_disconnect(self, client: BleakClient):
        """Callback for handling disconnection events."""
        self.logger.info("BLE device disconnected")
        self._reset_client(client)

    def _on_notify(self, _sender: BleakGATTCharacteristic, data: bytearray):
        """Callback for handling notifications from the BLE device."""
        sender = str(_sender.uuid)
        self.logger.debug(f"NOTIFY from {sender}: {len(data)} bytes")
        _raw("RX", sender, data)

        if sender == self._ah_i.insecure_characteristic:
            # insecure characteristic - normal messages
            chunk = ChunkedMessage()
            try:
                chunk.ParseFromString(data)
            except DecodeError:
                self.logger.debug(f"Failed to parse BLE chunk ({len(data)} bytes). Possibly not a chunked message.")
                return

            message_id = chunk.message_id.value.hex() # messages ids are stored as normal hex data
            if message_id not in self._parts:
                self._parts[message_id] = {}
                self._lengths[message_id] = chunk.total_bytes
            self._parts[message_id][chunk.byte_offset] = chunk.content
            self.logger.debug(f"Received BLE chunk: message_id={message_id}, byte_offset={chunk.byte_offset}, total_bytes={chunk.total_bytes}, content_length={len(chunk.content)}")

        elif sender == self._ah_i.secure_characteristic:
            # secure characteristic - commands progress
            progress = CommandProgress()
            try:
                progress.ParseFromString(data)
            except DecodeError:
                self.logger.debug(f"Failed to parse BLE command progress ({len(data)} bytes)")
                return

            command_id = progress.command_id.value.hex()
            status = ",".join(fd.name for fd, _ in progress.ListFields() if fd.name not in ("command_id", "time", "aws_iot_received_time")) or "unknown"
            self.logger.debug(f"Received BLE command progress: command_id={command_id}, status={status}")
            if not command_id in self._progress:
                self._progress[command_id] = []
            self._progress[command_id].append(progress)

    def _rsa_encrypt(self, input_bytes: bytes) -> bytes:
        if not self._ah_i.certificate:
            raise ValueError("No certificate loaded for encryption.")

        public_key = self._ah_i.certificate.public_key()

        # Encrypt the input bytes using RSA with PKCS1 v1.5 padding
        ciphertext = public_key.encrypt(
            input_bytes,
            padding.PKCS1v15()
        )

        return ciphertext

    async def _setup_notifys(self):
        """Setup notifications on both characteristics."""
        if not self.is_connected():
            raise BLEConnectionError("Not connected to any BLE device.")
        self.logger.debug("Setting up BLE notifications for needed characteristics")

        await self._client.start_notify(self._ah_i.insecure_characteristic, self._on_notify)
        await self._client.start_notify(self._ah_i.secure_characteristic, self._on_notify)

    async def _send_ble(self, characteristic: str, message: Message, encrypt: bool = False, timeout: int = 10):
        """Send a protobuf message to the connected BLE device. Splits the message into chunks if it exceeds the MTU size. If `encrypt` is True, the message will be encrypted with the certificate key."""
        if not self.is_connected():
            raise BLEConnectionError("Not connected to any BLE device.")

        data = message.SerializeToString() # bytes
        payload_size = self._ah_i.max_ble_chunk_size

        # chunk the message if it exceeds the payload size or if it must be encrypted, since encrypting will increase the size to 256 bytes
        chunks = [None]
        if len(data) > payload_size or encrypt:
            plaintext_chunks = [data[i:i + payload_size] for i in range(0, len(data), payload_size)]
            # encrypt is applied per plaintext chunk; total_bytes/byte_offset must be computed on the resulting (possibly encrypted) content, not the plaintext
            chunks = [chunk if not encrypt else self._rsa_encrypt(chunk) for chunk in plaintext_chunks]
            total_bytes = sum(len(content) for content in chunks)
            # if the message has a message_id use it, otherwise generate a random one
            random_id = os.urandom(16)
            message_id = getattr(message, 'message_id', getattr(message, 'command_id', Uuid1(value=random_id)))
            byte_offset = 0
            for content in chunks:
                chunked_message = ChunkedMessage(
                    message_id=message_id,
                    byte_offset=byte_offset,
                    total_bytes=total_bytes,
                    content=content
                )
                chunk_data = chunked_message.SerializeToString()
                _raw("TX", characteristic, chunk_data)
                try:
                    await asyncio.wait_for(
                        self._client.write_gatt_char(char_specifier=characteristic, data=chunk_data),
                        timeout=timeout
                    )
                except asyncio.TimeoutError:
                    raise BLEConnectionError(f"Timeout writing BLE chunk to characteristic {characteristic} after {timeout}s.")
                byte_offset += len(content)
        else:
            # send as single message
            _raw("TX", characteristic, data)
            try:
                await asyncio.wait_for(
                    self._client.write_gatt_char(char_specifier=characteristic, data=data),
                    timeout=timeout
                )
            except asyncio.TimeoutError:
                raise BLEConnectionError(f"Timeout writing BLE message to characteristic {characteristic} after {timeout}s.")

        self.logger.debug(f"Sent {message.DESCRIPTOR.full_name} on characteristic {characteristic}: {len(data)} bytes, encrypted={encrypt}, chunks={len(chunks)}")

    async def _wait_for_response(self, message_id: Uuid1 | None = None, command_id: Uuid1 | None = None, timeout: int = -1) -> bytes | AsyncGenerator:
        if timeout < 0:
            timeout = self._ah_i.ble_notify_timeout
        if (not message_id and not command_id) or (message_id and command_id):
            raise ValueError("Either message_id or command_id must be provided. Not both or none.")

        if message_id:
            reconstructed = None
            msg_id_hex = message_id.value.hex()
            for i in range(timeout * 10):
                await asyncio.sleep(0.1)

                # check if the sum of part lenghts equals the actual total
                if msg_id_hex not in self._lengths:
                    continue

                parts_dict = self._parts.get(msg_id_hex, {})
                total_received = sum([len(part) for part in parts_dict.values()])
                expected_total = self._lengths[msg_id_hex]

                if total_received >= expected_total:
                    # all parts received - reassemble in correct order by byte offset
                    sorted_offsets = sorted(parts_dict.keys())
                    reconstructed = b''.join([parts_dict[offset] for offset in sorted_offsets])
                    del self._parts[msg_id_hex]
                    del self._lengths[msg_id_hex]
                    break

            if reconstructed is None:
                # log infos about missing parts for debugging
                parts_dict = self._parts.get(msg_id_hex, {})
                if parts_dict:
                    total_received = sum([len(part) for part in parts_dict.values()])
                    expected = self._lengths.get(msg_id_hex, 0)
                    self.logger.warning(f"Timeout waiting for BLE response of message_id={message_id.value.hex()}. Received {total_received} of expected {expected} bytes in {len(parts_dict)} parts.")
                else:
                    self.logger.warning(f"Timeout waiting for BLE response of message_id={message_id.value.hex()}. No parts received.")
                # cleanup leftover parts
                if msg_id_hex in self._parts:
                    del self._parts[msg_id_hex]
                if msg_id_hex in self._lengths:
                    del self._lengths[msg_id_hex]
                raise TimeoutError(f"No response received for message ID {message_id.value.hex()} within {timeout} seconds.")

            return reconstructed
        elif command_id:
            # Return a generator that yields CommandProgress messages as they arrive.
            cmd_id_hex = command_id.value.hex()

            async def _progress_generator():
                """Generator that yields CommandProgress messages for the given command id.
                Yields each CommandProgress object as it arrives. If no progress is
                received within the timeout, a TimeoutError is raised when the
                generator is iterated (on first next()). If some progress was
                yielded and the timeout expires afterwards, iteration simply ends.
                """
                yielded_any = False
                # total polling iterations
                total_iters = max(1, timeout * 10)
                for _ in range(total_iters):
                    # sleep a small amount to allow notifications to be processed
                    await asyncio.sleep(0.1)

                    if cmd_id_hex in self._progress and self._progress[cmd_id_hex]:
                        # pop current batch of progress entries and yield them
                        batch = self._progress[cmd_id_hex]
                        self._progress[cmd_id_hex] = []
                        for progress_msg in batch:
                            yielded_any = True
                            progress_dict = Utils.convert_to_dict(progress_msg) # convert to dict to spot success/error
                            yield progress_msg

                            if "error" in progress_dict or "succeeded" in progress_dict:
                                return  # Stop the generator if error/succeeded

                # finished polling
                if not yielded_any:
                    # no progress arrived within timeout
                    raise TimeoutError(f"No command progress received for command ID {command_id.value.hex()} within {timeout} seconds.")

            return _progress_generator()

    #async def _initialize_class(self, path, _class, *args, **kwargs):
    #    """Async initializer for the class."""
    #    setattr(self, path, _class(*args, **kwargs))

    def add_certificate(self, certificate: str) -> bool:
        """
        Add the aira certificate to allow secure ble communication for commands that require it.

        ### Parameters

        `certificate` : str
            The aira certificate to be added.

        ### Returns

        bool
            True if the certificate was added successfully, False otherwise. Usually will be false if not connected to a device or an invalid certificate is provided.

        ### Examples

        >>> certificate = \"\"\"-----BEGIN CERTIFICATE-----...-----END CERTIFICATE-----\"\"\"
        >>> AiraHome().ble.add_certificate(certificate)
        """
        if not self._ah_i.uuid:
            # No device connected. Please connect to a device before adding a certificate.
            return False
        try:
            self._ah_i.certificate = load_pem_x509_certificate(certificate.encode())
            return True
        except Exception as e:
            return False

    ###
    # Connection methods
    ###

    def is_connected(self) -> bool:
        """
        Check if there is an active BLE connection to a device.

        ### Returns

        bool
            True if connected to a device, False otherwise.

        ### Examples

        >>> AiraHome().ble.is_connected()
        """
        # return False and deletes the client if not connected
        if not self._client:
            return False
        if not self._client.is_connected:
            #self._client = None
            return False
        return True

    async def _discover(self, timeout: int = 5, raw: bool = False) -> dict:
        """Async method. Refer to discover() for documentation."""
        self.logger.info(f"Starting BLE device discovery (timeout: {timeout}s)")

        found_devices = {} # uuid -> (name, address)
        # Discover devices and advertisement data
        self._discovery_cache = {} # reset cache

        try:
            if not self._scanner:
                self._scanner = BleakScanner(self._on_device_adv)

            # Start scanning
            await self._scanner.start()

            await asyncio.sleep(timeout) # sleep to allow devices to be discovered

            # Stop scanning and process results
            await self._scanner.stop()

            self.logger.info(f"BLE discovery completed. Found {len(self._discovery_cache)} possible candidates.")

            if raw:
                return self._discovery_cache

            for uuid, device in self._discovery_cache.items():
                found_devices[uuid] = (device.name, device.address)
                self.logger.debug(f"Discovered device: {uuid} - {device.name} ({device.address})")

            return found_devices
        except Exception as e:
            self.logger.error(f"BLE discovery failed: {e}", exc_info=True)
            raise

    def discover(self, timeout: int = 5, raw: bool = False) -> dict:
        """
        Returns the list of devices that could be an aira heatpump. NOTICE: Aira is not member of the SIG, therefor it uses company id 0xFFFF which is reserved for development and testing. This means that some discovered devices might not be an actual heatpump.

        ### Parameters

        `timeout` : int, optional
            Timeout for the bluetooth discovery scan in seconds. Defaults to 5 seconds.

        `raw` : bool, optional
            If True, returns the raw discovery cache with BleakDevice objects. Defaults to False.

        ### Returns

        list 
            A list contaning discovered devices as dictionaries with their name and address or the raw BleakDevice objects if `raw=True`.

            Example:
            ```
[{'123e4567-e89b-12d3-a456-426614174000': ('AH-123', '12:34:56:78:9A:BC')}]
            ```

        ### Examples

        >>> AiraHome().ble.discover(timeout=5, raw=False)
        """
        return self._run_async(self._discover, timeout=timeout, raw=raw)

    async def _connect_uuid(self, uuid: str, timeout: int = 10) -> bool:
        """Async method. Refer to connect_uuid() for documentation."""
        self.logger.info(f"Attempting to connect to device with UUID: {uuid}")

        try:
            devices = await self._discover(timeout=timeout, raw=True)
            device = devices.get(uuid, None)
            if not device:
                error_msg = f"Device with UUID {uuid} not found during discovery. To check if the device is close enough, use discover method."
                self.logger.error(error_msg)
                raise BLEDiscoveryError(error_msg)

            result = await self._connect_device(device, timeout=timeout)
            if result:
                self.logger.info(f"Successfully connected to device {uuid}")
            else:
                self.logger.warning(f"Failed to connect to device {uuid}")
            return result
        except BLEDiscoveryError:
            raise
        except Exception as e:
            error_msg = f"Could not connect to device with UUID {uuid}. Exception: {e}"
            self.logger.error(error_msg, exc_info=True)
            raise BLEConnectionError(error_msg)

    def connect_uuid(self, uuid: str, timeout: int = 10) -> bool:
        """
        Connect to a device using its UUID.

        ### Parameters

        `uuid` : str
            The UUID of the device to connect to.

        `timeout` : int, optional
            Timeout for the bluetooth discovery in seconds. Defaults to 10 seconds.

        ### Returns

        bool
            True if the connection was successful, False otherwise. Usually will be false if the device is not found or cannot be connected to.

        ### Examples

        >>> AiraHome().ble.connect_uuid("123e4567-e89b-12d3-a456-426614174000")
        """
        return self._run_async(self._connect_uuid, uuid, timeout=timeout)

    async def _connect_device(self, device: BLEDevice, timeout: int = 10) -> bool:
        """Async method. Refer to connect_device() for documentation."""
        self.logger.debug(f"Creating BLE client for device at address: {device.address}")

        self._client = await establish_connection(
            BleakClient,
            device,
            device.name or device.address,
            self._on_disconnect,
            self._ah_i.max_ble_connection_retries,
            use_services_cache=False,
            timeout=timeout
        )

        if not self._client:
            error_msg = f"Could not create BLE client for device at address {device.address}."
            self.logger.error(error_msg)
            raise BLEConnectionError(error_msg)

        try:
            self.logger.debug("Attempting BLE connection...")
            #TODO CLEAN AND FIX FURTHER. Understand how to detect effective connections and process it
            #self._run_async(self._client.connect, timeout=timeout)
            if self._client.is_connected:
                # Subscribe to notifications on both characteristics
                await self._setup_notifys()
                return True
            else:
                self._reset_client()
                raise BLEConnectionError(f"Could not connect to device at address {device.address}.")
        except Exception as e:
            # If setup fails (e.g. stale CCCD handle 0x29), clear cache immediately while client is still valid
            await self._clear_cache(device.address)
            self._reset_client()
            raise BLEConnectionError(f"Could not connect to device at address {device.address}. Exception: {e}")

    def connect_device(self, device: BLEDevice, timeout: int = 10) -> bool:
        """Connect to a device using a BleakDevice object."""
        return self._run_async(self._connect_device, device, timeout=timeout)

    async def _connect(self, timeout: int = 10) -> bool:
        """Async method. Refer to connect() for documentation."""
        if not self._ah_i.uuid:
            raise BLEConnectionError("UUID not set. Please set it before running the automatic connection method.")
        return await self._connect_uuid(self._ah_i.uuid, timeout=timeout)

    def connect(self, timeout: int = 10) -> bool:
        """Connect to the device using the cloud defined uuid."""
        return self._run_async(self._connect, timeout=timeout)

    async def _get_rssi(self) -> int | None:
        """Async method. Refer to get_rssi() for documentation."""
        if not self.is_connected():
            return None

        rssi = None
        try:
            # This is NOT a public API and may break in future versions of Bleak, we use it here just to have a way to get RSSI. Different platforms may have different implementations, a consistent output is not guaranteed.
            # Tested on Linux (Works), HAOS (Works), Windows (Broken), Mac OS (Works).
            # https://github.com/hbldh/bleak/discussions/879#discussioncomment-3130707
            if hasattr(self._client, '_backend'): 
                if hasattr(self._client._backend, 'get_rssi'): # macos
                    rssi = await self._client._backend.get_rssi()
                elif hasattr(self._client._backend, '_device_info'): # linux
                    rssi = self._client._backend._device_info.get('RSSI', None)
                elif hasattr(self._client._backend, '_device'): # ha os
                    rssi = getattr(self._client._backend._device, 'rssi', None)
        except Exception:
            pass

        if isinstance(rssi, int):
            return rssi

        if isinstance(rssi, str):
            try:
                return int(rssi)
            except ValueError:
                return None
        return None

    def get_rssi(self) -> int | None:
        """
        Get the current RSSI (signal strength) of the BLE connection.

        ### Returns

        int | None
            RSSI value in dBm (negative number, closer to 0 is better), or None if not connected.
            Typical values: -50 (excellent) to -100 (very poor)

        ### Examples

        >>> rssi = AiraHome().ble.get_rssi()
        """
        return self._run_async(self._get_rssi)

    async def _clear_cache(self, address: str | None = None) -> bool:
        """Attempts to clear the OS-level (BlueZ) and client-level (ESPHome) GATT cache.

        When the hp reboots and its GATT handle database shifts, stale caches
        cause CCCD subscription writes to fail with WRITE_NOT_PERMITTED (status=3).

        For further details, see:
        - https://github.com/Invy55/ha-airahome/issues/24
        - https://github.com/Invy55/ha-airahome/issues/10
        """
        cleared = False
        # use last client if we have already disconnected and reset the current client
        # _reset_client() stores the last client in _last_client just for this purpose
        client = self._client or getattr(self, "_last_client", None) 

        # client-level (e.g. esp-proxy): Cache lives in-memory in Home Assistant's proxy manager
        # (ESPHomeBluetoothDevice.cache) and on the ESP32 chip. client.clear_cache()
        # purges Python's _gatt_services_cache and tells ESPHome to clear its local cache
        if client and hasattr(client, 'clear_cache'):
            try:
                cleared = await client.clear_cache()
                self.logger.debug("GATT cache cleared successfully via Bleak client (ESPHome/proxy cache).")
            except Exception:
                self.logger.warning("Failed to clear GATT cache via client.", exc_info=True)

        # os-level (e.g. BlueZ kernel driver): Cache lives persistently on disk in /var/lib/bluetooth/<adapter>/cache/<mac>.
        # bleak_retry_connector.clear_cache() sends D-Bus Adapter1.RemoveDevice to purge this file
        target_mac = address or (client.address if client else None)
        if target_mac:
            try:
                btc_cleared = await btc_clear_cache(target_mac)
                self.logger.debug(f"GATT cache cleared via bleak_retry_connector (BlueZ disk cache) for {target_mac}: {btc_cleared}")
                cleared = cleared or btc_cleared
            except Exception:
                self.logger.warning(f"Failed to clear GATT cache via bleak_retry_connector for {target_mac}.", exc_info=True)

        return cleared

    async def _disconnect(self, clean_cache: bool = False, address: str | None = None) -> bool:
        """Async method. Refer to disconnect() for documentation."""
        self.logger.debug("Attempting to disconnect from BLE device...")
        if clean_cache:
            await self._clear_cache(address)
        if self.is_connected():
            try:
                await asyncio.wait_for(self._client.disconnect(), timeout=8)
                self.logger.info("Successfully disconnected from BLE device.")
                return True
            except asyncio.TimeoutError:
                self.logger.warning("Timeout during BLE disconnection.")
                return False
            except Exception as e: # if disconnect fails consider the device disconnected
                self.logger.error("Error during disconnection", exc_info=True)
                return False
            finally:
                self._reset_client()
        else:
            self.logger.debug("No device connected, nothing to disconnect.")
            self._reset_client()
        return True

    def disconnect(self, clean_cache: bool = False) -> bool:
        """
        Disconnect from the currently connected device. If no device is connected, this method will simply return True.

        ### Returns

        bool
            True if disconnected from the device, False otherwise.
        """
        return self._run_async(self._disconnect, clean_cache=clean_cache)

    async def _cleanup(self):
        """Async method. Refer to cleanup() for documentation."""
        if self.is_connected():
            await self._disconnect()

        if self._scanner:
            try:
                await self._scanner.stop()
            except Exception as e:
                self.logger.error(f"Error during scanner stop: {e}", exc_info=True)

        self._discovery_cache = {}
        self._parts = {}
        self._lengths = {}
        self._client = None
        self._progress = {}

    def cleanup(self):
        """
        Cleanup BLE resources, disconnecting from any connected device and stopping any ongoing scans.
        """
        self._run_async(self._cleanup)

        # only close the loop if we created it. a loop like Home Assistant's should not be closed
        if self.loop_owner and self.loop is not None and not self.loop.is_closed():
            self.loop.close()

    ###
    # Heatpump methods
    ###

    async def _get_data(self, data_type: Enum | int, raw: bool = False) -> dict | Message:
        """Async method. Refer to get_data() for documentation."""
        self.logger.debug(f"Requesting BLE data of type: {data_type}. Attempting to acquire lock.")
        try:
            await asyncio.wait_for(self.lock.acquire(), timeout=30)
        except asyncio.TimeoutError:
            raise BLEConnectionError(f"Could not acquire BLE lock for data type {data_type} within 30 seconds. A previous operation may be hanging.")
        self.logger.debug(f"Lock acquired for BLE data request of type: {data_type}.")

        try:
            message_id = Uuid1(value=os.urandom(16))
            request = GetData(message_id=message_id,
                              data_type=getattr(data_type, 'value', data_type))

            await self._send_ble(self._ah_i.insecure_characteristic, request, False)
            response_bytes = await self._wait_for_response(message_id=message_id)

            # parse the response
            response = DataResponse()
            response.ParseFromString(response_bytes)

            self.logger.debug("BLE data request completed successfully")

            if raw:
                return response

            return Utils.convert_to_dict(response)
        except Exception as e:
            self.logger.error(f"BLE data request failed for type {data_type}: {e}", exc_info=True)
            raise
        finally:
            self.lock.release()
            self.logger.debug(f"Lock released for BLE data request of type: {data_type}.")

    def get_data(self, data_type: Enum | int, raw: bool = False) -> dict | Message:
        """
        Sends a GetData request to the connected device and returns the complete response.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `data_type` : Enum | int
            The type of data to request, this can be state, system check state, flow data, wifi networks, configuration, power installation. Use pyairahome.enums.GetDataType.* for values.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | DataResponse (Message)
            When `raw=False`: A dictionary containing requested data.
            When `raw=True`: The raw gRPC DataResponse protobuf message.

        ### Examples

        >>> from pyairahome.enums import GetDataType
        >>> AiraHome().ble.get_data(data_type=GetDataType.DATA_TYPE_STATE, raw=False)
        """
        return self._run_async(self._get_data, data_type, raw=raw)

    async def _get_states(self, raw: bool = False) -> dict | Message:
        """Async method. Refer to get_states() for documentation."""
        return await self._get_data(data_type=GetDataType.DATA_TYPE_STATE, raw=raw)

    def get_states(self, raw: bool = False) -> dict | Message:
        """
        Returns the states of the connected device.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | State (Message)
            When `raw=False`: A dictionary containing most states for the given device.
            When `raw=True`: The raw gRPC GetDevicesResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'state': [{'allowed_pump_mode_state': 'PUMP_MODE_STATE_IDLE',
                       'aws_iot_received_time': datetime.datetime(2025, 9, 23, 7, 17, 57, 122747),
                       'configured_pump_modes': 'PUMP_MODE_STATE_HEATING_COOLING',
                       'cool_curve_deltas': {},
                       'cool_curves': {...},
                       'current_hot_water_temperature': 23.4,
                       'current_outdoor_temperature': 22.5,
                       'current_pump_mode_state': {...}
                       ...]}
            ```

        ### Examples

        >>> AiraHome().ble.get_states(raw=False)
        """
        return self._run_async(self._get_states, raw=raw)

    async def _get_system_check_state(self, raw: bool = False) -> dict | Message:
        """Async method. Refer to get_system_check_state() for documentation."""
        return await self._get_data(data_type=GetDataType.DATA_TYPE_SYSTEM_CHECK_STATE, raw=raw)

    def get_system_check_state(self, raw: bool = False) -> dict | Message:
        """
        Returns the system check state of the connected device.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | SystemCheckState (Message)
            When `raw=False`: A dictionary containing the system check state for the given device.
            When `raw=True`: The raw gRPC SystemCheckState protobuf message.

        Example of the expected response content regardless of the `raw` parameter:
            ```
{'system_check_state': {'air_purging': {'state': 'AIR_PURGING_STATE_NOT_STARTED'},
                        'calculated_setpoints': {...},
                        'circulation_pump_status': {},
                        'compressor_speed_test': {'progress': 'PROGRESS_STOPPED'},
                        'energy_balance': {'energy_balance': 2},
                        'energy_calculation': {'current_electrical_power_w': 19,
                                               'current_phase0': 0.3,
                                               ...
                                               'electrical_energy_cum_kwh': 165,
                                               'electrical_energy_cum_wh': 165900,
                                               'voltage_phase0': 242.7,
                                               ...
                                               'water_energy_cum_kwh': 521,
                                               'water_energy_cum_wh': 521830},
                        ...}}
            ```

        ### Examples

        >>> AiraHome().ble.get_system_check_state(raw=False)
        """
        return self._run_async(self._get_system_check_state, raw=raw)

    async def _get_flow_data(self, raw: bool = False) -> dict | Message:
        """Async method. Refer to get_flow_data() for documentation."""
        return await self._get_data(data_type=GetDataType.DATA_TYPE_FLOW_DATA, raw=raw)

    def get_flow_data(self, raw: bool = False) -> dict | Message:
        """
        Returns the flow data of the connected device. This seems to be working only when a flow test is in progress.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | FlowData (Message)
            When `raw=False`: A dictionary containing the flow data for the given device.
            When `raw=True`: The raw gRPC FlowData protobuf message.

        Example of the expected response content regardless of the `raw` parameter:
            ```
{'flow_data': {}} # TODO add example response
            ```

        ### Examples

        >>> AiraHome().ble.get_flow_data(raw=False)
        """
        return self._run_async(self._get_flow_data, raw=raw)

    async def _get_wifi_networks(self, raw: bool = False) -> dict | Message:
        """Async method. Refer to get_wifi_networks() for documentation."""
        return await self._get_data(data_type=GetDataType.DATA_TYPE_WIFI_NETWORKS, raw=raw)

    def get_wifi_networks(self, raw: bool = False) -> dict | Message:
        """
        Returns the wifi networks close to the connected device.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | WifiNetworks (Message)
            When `raw=False`: A dictionary containing the wifi networks known to the given device.
            When `raw=True`: The raw gRPC WifiNetworks protobuf message.

        Example of the expected response content regardless of the `raw` parameter:
            ```
{'wifi_networks': {'wifi_networks': [{'mac_address': '00:1A:11:FF:AA:01',
                                      'password_required': True,
                                      'signal_strength': -66,
                                      'ssid': 'Wifi-Name-123'},
                                     ...]}}
            ```

        ### Examples

        >>> AiraHome().ble.get_wifi_networks(raw=False)
        """
        return self._run_async(self._get_wifi_networks, raw=raw)

    async def _get_configuration(self, raw: bool = False) -> dict | Message:
        """Async method. Refer to get_configuration() for documentation."""
        return await self._get_data(data_type=GetDataType.DATA_TYPE_CONFIGURATION, raw=raw)

    def get_configuration(self, raw: bool = False) -> dict | Message:
        """
        Returns the configuration of the connected device.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | CcvConfig (Message)
            When `raw=False`: A dictionary containing the configuration for the given device.
            When `raw=True`: The raw gRPC CcvConfig protobuf message.

        Example of the expected response content regardless of the `raw` parameter:
            ```
{'config': {'alarm_thresholds': {...},
            'away_mode': {'dhw_tank_temperature_change': -20.0,
                          'room_temperature_change': -3.0},
            'compressor_settings': {'compressor_inner_coil_block_time': 180,
                                    'compressor_limit_time': 3.0,
                                    'dhw_diverting_valve_prerun_time': 15,
                                    ...}
            ...}}
            ```

        ### Examples

        >>> AiraHome().ble.get_configuration(raw=False)
        """
        return self._run_async(self._get_configuration, raw=raw)

    async def _run_command(self, command_in: CommandBase, timestamp: float | int | None = None, raw: bool = False) -> dict | AsyncGenerator[dict | Message, None]:
        """Async method. Refer to run_command() for documentation."""
        command = CommandBase.build_command(command_in, timestamp)

        self.logger.debug("Running command on BLE. Attempting to acquire lock.")
        try:
            await asyncio.wait_for(self.lock.acquire(), timeout=30)
        except asyncio.TimeoutError:
            raise BLEConnectionError("Could not acquire BLE lock for command within 30 seconds. A previous operation may be hanging.")
        self.logger.debug("Lock acquired for BLE command.")

        lock_released = False
        try:
            cmd_id = Uuid1(value=command.command_id.value)

            await self._send_ble(self._ah_i.secure_characteristic, command, True)
            # When called with command_id, _wait_for_response always returns a Generator
            response_generator = cast(AsyncGenerator[Message, None], await self._wait_for_response(command_id=cmd_id))

            # Hold the lock for the lifetime of the progress stream, not only during write: aira
            # probably can't handle overlapping commands. lock must only release once the generator is
            # exhausted or some error occurs
            async def locked_progress_generator():
                try:
                    async for progress_msg in response_generator:
                        yield progress_msg if raw else Utils.convert_to_dict(progress_msg)
                finally:
                    self.lock.release()
                    self.logger.debug("Lock released for BLE command (progress generator exhausted).")

            lock_released = True # prevent double unlocking, generator gets ownership of the release
            return locked_progress_generator()
        except Exception as e:
            self.logger.error(f"Request failed for BLE command: {e}", exc_info=True)
            raise
        finally:
            if not lock_released:
                self.lock.release()
                self.logger.debug("Lock released for BLE command.")

    def run_command(self, command_in: CommandBase, timestamp: float | int | None = None, raw: bool = False) -> dict | Generator[dict | Message, None, None]:
        """
        Run a command on the BLE device. The command must be one of the supported commands found under pyairahome.commands. Command parameters can be set using the command class instance.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `command_in` : pyairahome.commands.*
            The command to send. Must be one of the supported commands found under pyairahome.commands.

        `timestamp` : float | int | None, optional
            The timestamp for the command. If None, uses the current time. Can be a float (seconds since epoch), int (seconds since epoch), or datetime object. A naive datetime is treated as UTC; an aware datetime is converted to UTC.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Yields

        dict | SendCommandResponse (Message)
            When `raw=False`: A dictionary containing the result of the command.
            When `raw=True`: The raw gRPC SendCommandResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'command_progress': {'aws_iot_received_time': datetime.datetime(2025, 9, 26, 15, 38, 49, 214993),
                      'command_id': {'value': '46ef4514-fe04-deb0-ffd8-7d07156975f2'},
                      'succeeded': {},
                      'time': datetime.datetime(2025, 9, 26, 15, 38, 47, 269748)}}
            ```

        ### Examples
        >>> from google.protobuf.duration_pb2 import Duration
        >>> from pyairahome.commands import ActivateHotWaterBoosting
        >>> command_in = ActivateHotWaterBoosting(hot_water_boost_duration=Duration(seconds=3600)) # 1 hour boost
        >>> AiraHome().ble.run_command(command_in, raw=False)
        """

        command = CommandBase.build_command(command_in, timestamp)

        self.logger.debug("Running command on BLE. Attempting to acquire lock.")
        try:
            self._run_async(asyncio.wait_for, self.lock.acquire(), timeout=30)
        except (asyncio.TimeoutError, TimeoutError):
            raise BLEConnectionError("Could not acquire BLE lock for command within 30 seconds. A previous operation may be hanging.")
        self.logger.debug("Lock acquired for BLE command.")

        lock_released = False
        try:
            cmd_id = Uuid1(value=command.command_id.value)

            self._run_async(self._send_ble, self._ah_i.secure_characteristic, command, True)
            # When called with command_id, _wait_for_response always returns an AsyncGenerator
            response_generator = cast(AsyncGenerator[Message, None], self._run_async(self._wait_for_response, command_id=cmd_id))

            # Hold the lock for the lifetime of the progress stream, not just the write: the device
            # likely can't handle an overlapping command while still replying to this one, so the lock
            # must only release once this generator is exhausted (or abandoned/GC'd via GeneratorExit).
            def locked_sync_generator():
                try:
                    while True:
                        msg = self._run_async(response_generator.__anext__)
                        yield msg if raw else Utils.convert_to_dict(msg)
                except StopAsyncIteration:
                    pass
                finally:
                    self.lock.release()
                    self.logger.debug("Lock released for BLE command (progress generator exhausted).")

            lock_released = True # ownership of the release transferred to the generator above
            return locked_sync_generator()
        except Exception as e:
            self.logger.error(f"Request failed for BLE command: {e}", exc_info=True)
            raise
        finally:
            if not lock_released:
                self.lock.release()
                self.logger.debug("Lock released for BLE command.")