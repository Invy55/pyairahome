"""Main class for the Aira Home library, providing high-level access to auth and heatpump data/controls."""
# airahome.py
from .utils import BLEInitializationError
from .config import Settings
from .cloud import Cloud
from .ble import Ble
import asyncio
import logging


class AiraHome:
    def __init__(self,
                 ext_loop: asyncio.AbstractEventLoop | None = None,
                 user_pool_id: str = Settings.USER_POOL_IDS[0],
                 client_id: str = Settings.CLIENT_ID,
                 aira_backend: str = Settings.AIRA_BACKEND,
                 user_agent: str = Settings.USER_AGENT,
                 app_package: str = Settings.APP_PACKAGE,
                 app_version: str = Settings.APP_VERSION,
                 grpc_timeout: int = Settings.GRPC_TIMEOUT,
                 max_ble_connection_retries: int = Settings.MAX_BLE_CONNECTION_RETRIES,
                 insecure_characteristic: str = Settings.INSECURE_CHARACTERISTIC,
                 secure_characteristic: str = Settings.SECURE_CHARACTERISTIC,
                 default_uuid_selection: int = Settings.DEFAULT_UUID_SELECTION,
                 ble_notify_timeout: int = Settings.BLE_NOTIFY_TIMEOUT,
                 max_ble_chunk_size: int = Settings.MAX_BLE_CHUNK_SIZE):
        # Store configuration for cloud access
        self.user_pool_id = user_pool_id
        self.client_id = client_id
        self.aira_backend = aira_backend
        self.user_agent = user_agent
        self.app_package = app_package
        self.app_version = app_version
        self.grpc_timeout = grpc_timeout
        # Store configuration for ble access
        self.max_ble_connection_retries = max_ble_connection_retries
        self.insecure_characteristic = insecure_characteristic
        self.secure_characteristic = secure_characteristic
        self.default_uuid_selection = default_uuid_selection
        self.ble_notify_timeout = ble_notify_timeout
        self.max_ble_chunk_size = max_ble_chunk_size

        # Setup logger with NullHandler (no output by default)
        self.logger = logging.getLogger('pyairahome')
        if not self.logger.handlers:
            self.logger.addHandler(logging.NullHandler())

        # Initialize cloud instance with reference to this class as parent
        self._cloud = None
        # Initialize ble instance with reference to this class as parent
        self.ext_loop = ext_loop
        self._ble = None

        # Store data needed for simple ble usage
        self.certificate = None
        self.uuid = None

        self.logger.info("AiraHome instance initialized")

    @property
    def cloud(self):
        """Get the Cloud instance with access to parent AiraHome methods."""
        if self._cloud is None:
            self._cloud = Cloud(self)
        return self._cloud

    @property
    def ble(self):
        """Get the Ble instance with access to parent AiraHome methods."""
        if self._ble is None:
            self._ble = Ble(self, ext_loop=self.ext_loop)
        return self._ble

    def close(self):
        """Closes the Cloud gRPC channel and runs BLE resources cleanup, if they were used."""
        if self._cloud is not None:
            self._cloud.close()
        if self._ble is not None:
            self._ble.cleanup()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    ###
    # Internal/Helpers methods
    ###

    def init_ble(self) -> bool:
        """Initialize BLE by fetching the certificate and UUID from the cloud."""
        self.logger.info("Initializing BLE connection")

        if not self.certificate or not self.uuid:
            self.logger.debug("Certificate or UUID not available, fetching from cloud")
            error_context = "Failed to initialize BLE"
            try:
                user_account = self.cloud.get_user_account(raw=False)
                if len(user_account["households"])-1 < self.default_uuid_selection:
                    error_msg = f"Default UUID selection index {self.default_uuid_selection} is out of range for available households ({len(user_account['households'])}). Please adjust using default_uuid_selection parameter when initiating AiraHome class."
                    self.logger.error(error_msg)
                    raise BLEInitializationError(error_msg)

                household = user_account["households"][self.default_uuid_selection]
                self.uuid = household["heat_pump"]["id"]["value"]
                household_id = household["id"]["value"]
                self.logger.debug(f"Selected device UUID: {self.uuid}")

                # the certificate used for BLE commands is stored on the CM device of the household
                devices = self.cloud.get_devices(household_id, raw=False)
                cm_devices = [device for device in devices["devices"] if "cm_details" in device.get("details", {})]
                if not cm_devices:
                    error_msg = f"No CM device with a certificate found for household {household_id}."
                    self.logger.error(error_msg)
                    raise BLEInitializationError(error_msg)

                cert_status = self.ble.add_certificate(cm_devices[0]["details"]["cm_details"]["certificate"]
                ["certificate_pem"])
                if not cert_status:
                    error_msg = "Failed to add certificate for BLE initialization."
                    self.logger.error(error_msg)
                    raise BLEInitializationError(error_msg)
                self.logger.debug("Certificate successfully retrieved from cloud")
            except Exception as e:
                self.logger.error(f"{error_context}: {e}", exc_info=True)
                raise
        else:
            self.logger.debug("Certificate and UUID already available, attempting direct connection")
            error_context = "Failed to connect BLE"

        try:
            connection_result = self.ble.connect()
            if connection_result:
                self.logger.info("BLE connection established successfully")
            else:
                self.logger.warning("BLE connection failed")
            return connection_result
        except Exception as e:
            self.logger.error(f"{error_context}: {e}", exc_info=True)
            raise