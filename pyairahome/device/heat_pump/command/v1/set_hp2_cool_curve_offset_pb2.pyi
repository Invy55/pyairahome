from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetHp2CoolCurveOffset(_message.Message):
    __slots__ = ("offset_zone_1", "offset_zone_2")
    OFFSET_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    OFFSET_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    offset_zone_1: float
    offset_zone_2: float
    def __init__(self, offset_zone_1: _Optional[float] = ..., offset_zone_2: _Optional[float] = ...) -> None: ...
