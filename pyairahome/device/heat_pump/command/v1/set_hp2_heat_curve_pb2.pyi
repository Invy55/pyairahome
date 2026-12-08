from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetHp2HeatCurve(_message.Message):
    __slots__ = ("curve_zone_1", "curve_zone_2")
    CURVE_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    CURVE_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    curve_zone_1: int
    curve_zone_2: int
    def __init__(self, curve_zone_1: _Optional[int] = ..., curve_zone_2: _Optional[int] = ...) -> None: ...
