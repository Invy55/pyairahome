from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class ClearCoolCurveDeltas(_message.Message):
    __slots__ = ("clear_zone_1", "clear_zone_2")
    CLEAR_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    CLEAR_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    clear_zone_1: bool
    clear_zone_2: bool
    def __init__(self, clear_zone_1: bool = ..., clear_zone_2: bool = ...) -> None: ...
