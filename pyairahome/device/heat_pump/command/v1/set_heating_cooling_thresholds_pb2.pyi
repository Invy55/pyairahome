from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetHeatingCoolingThresholds(_message.Message):
    __slots__ = ("ambient_temperature_to_enable_heating_mode", "ambient_temperature_to_enable_cooling_mode")
    AMBIENT_TEMPERATURE_TO_ENABLE_HEATING_MODE_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMPERATURE_TO_ENABLE_COOLING_MODE_FIELD_NUMBER: _ClassVar[int]
    ambient_temperature_to_enable_heating_mode: float
    ambient_temperature_to_enable_cooling_mode: float
    def __init__(self, ambient_temperature_to_enable_heating_mode: _Optional[float] = ..., ambient_temperature_to_enable_cooling_mode: _Optional[float] = ...) -> None: ...
