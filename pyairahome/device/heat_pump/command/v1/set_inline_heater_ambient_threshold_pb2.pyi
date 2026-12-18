from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetInlineHeaterAmbientThreshold(_message.Message):
    __slots__ = ("ambient_temperature_to_allow_inline_heater",)
    AMBIENT_TEMPERATURE_TO_ALLOW_INLINE_HEATER_FIELD_NUMBER: _ClassVar[int]
    ambient_temperature_to_allow_inline_heater: float
    def __init__(self, ambient_temperature_to_allow_inline_heater: _Optional[float] = ...) -> None: ...
