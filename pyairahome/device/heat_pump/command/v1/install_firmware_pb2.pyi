from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FirmwareType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FIRMWARE_TYPE_UNSPECIFIED: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_CLIMATE_CONTROL_VILLA: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_OUTDOOR_UNIT_APPLICATION: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_OUTDOOR_UNIT_EEPROM: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_THERMOSTAT: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_CAREL: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_POWER_HUB_CORE: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_POWER_HUB_SIGNATURE_ELEMENT: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_MODEM_TELIT_LE910R1: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_MODEM_CINTERION_PLS63: _ClassVar[FirmwareType]
    FIRMWARE_TYPE_CAREL_OUTDOOR_UNIT: _ClassVar[FirmwareType]
FIRMWARE_TYPE_UNSPECIFIED: FirmwareType
FIRMWARE_TYPE_CLIMATE_CONTROL_VILLA: FirmwareType
FIRMWARE_TYPE_OUTDOOR_UNIT_APPLICATION: FirmwareType
FIRMWARE_TYPE_OUTDOOR_UNIT_EEPROM: FirmwareType
FIRMWARE_TYPE_THERMOSTAT: FirmwareType
FIRMWARE_TYPE_CAREL: FirmwareType
FIRMWARE_TYPE_POWER_HUB_CORE: FirmwareType
FIRMWARE_TYPE_POWER_HUB_SIGNATURE_ELEMENT: FirmwareType
FIRMWARE_TYPE_MODEM_TELIT_LE910R1: FirmwareType
FIRMWARE_TYPE_MODEM_CINTERION_PLS63: FirmwareType
FIRMWARE_TYPE_CAREL_OUTDOOR_UNIT: FirmwareType

class InstallFirmware(_message.Message):
    __slots__ = ("download_url", "sha_256", "firmware_type", "thermostat_serial_number")
    DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    SHA_256_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_TYPE_FIELD_NUMBER: _ClassVar[int]
    THERMOSTAT_SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    download_url: str
    sha_256: bytes
    firmware_type: FirmwareType
    thermostat_serial_number: str
    def __init__(self, download_url: _Optional[str] = ..., sha_256: _Optional[bytes] = ..., firmware_type: _Optional[_Union[FirmwareType, str]] = ..., thermostat_serial_number: _Optional[str] = ...) -> None: ...
