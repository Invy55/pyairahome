from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SoftwareVersions(_message.Message):
    __slots__ = ("linux_build_id", "connectivity_manager", "cm_care", "silabs_firmware", "climate_control_villa", "outdoor_unit_application", "outdoor_unit_eeprom", "hp2_indoor_unit_application")
    LINUX_BUILD_ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTIVITY_MANAGER_FIELD_NUMBER: _ClassVar[int]
    CM_CARE_FIELD_NUMBER: _ClassVar[int]
    SILABS_FIRMWARE_FIELD_NUMBER: _ClassVar[int]
    CLIMATE_CONTROL_VILLA_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_APPLICATION_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_EEPROM_FIELD_NUMBER: _ClassVar[int]
    HP2_INDOOR_UNIT_APPLICATION_FIELD_NUMBER: _ClassVar[int]
    linux_build_id: str
    connectivity_manager: str
    cm_care: str
    silabs_firmware: str
    climate_control_villa: str
    outdoor_unit_application: str
    outdoor_unit_eeprom: str
    hp2_indoor_unit_application: str
    def __init__(self, linux_build_id: _Optional[str] = ..., connectivity_manager: _Optional[str] = ..., cm_care: _Optional[str] = ..., silabs_firmware: _Optional[str] = ..., climate_control_villa: _Optional[str] = ..., outdoor_unit_application: _Optional[str] = ..., outdoor_unit_eeprom: _Optional[str] = ..., hp2_indoor_unit_application: _Optional[str] = ...) -> None: ...
