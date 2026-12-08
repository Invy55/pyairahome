from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class WallThermostatInfo(_message.Message):
    __slots__ = ("fw_version", "bootloader_version", "wakeup_count", "reboot_count", "setpoint_set_count", "dhw_boost_count")
    FW_VERSION_FIELD_NUMBER: _ClassVar[int]
    BOOTLOADER_VERSION_FIELD_NUMBER: _ClassVar[int]
    WAKEUP_COUNT_FIELD_NUMBER: _ClassVar[int]
    REBOOT_COUNT_FIELD_NUMBER: _ClassVar[int]
    SETPOINT_SET_COUNT_FIELD_NUMBER: _ClassVar[int]
    DHW_BOOST_COUNT_FIELD_NUMBER: _ClassVar[int]
    fw_version: int
    bootloader_version: int
    wakeup_count: int
    reboot_count: int
    setpoint_set_count: int
    dhw_boost_count: int
    def __init__(self, fw_version: _Optional[int] = ..., bootloader_version: _Optional[int] = ..., wakeup_count: _Optional[int] = ..., reboot_count: _Optional[int] = ..., setpoint_set_count: _Optional[int] = ..., dhw_boost_count: _Optional[int] = ...) -> None: ...

class WallThermostatUpdate(_message.Message):
    __slots__ = ("actual_temperature", "humidity", "warning_low_battery_level", "info")
    ACTUAL_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    HUMIDITY_FIELD_NUMBER: _ClassVar[int]
    WARNING_LOW_BATTERY_LEVEL_FIELD_NUMBER: _ClassVar[int]
    INFO_FIELD_NUMBER: _ClassVar[int]
    actual_temperature: int
    humidity: int
    warning_low_battery_level: bool
    info: WallThermostatInfo
    def __init__(self, actual_temperature: _Optional[int] = ..., humidity: _Optional[int] = ..., warning_low_battery_level: bool = ..., info: _Optional[_Union[WallThermostatInfo, _Mapping]] = ...) -> None: ...
