from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class Heat(_message.Message):
    __slots__ = ("temperature", "level")
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    temperature: float
    level: float
    def __init__(self, temperature: _Optional[float] = ..., level: _Optional[float] = ...) -> None: ...
