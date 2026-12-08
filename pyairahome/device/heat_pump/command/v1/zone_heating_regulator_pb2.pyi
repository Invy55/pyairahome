from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class ZoneHeatingRegulator(_message.Message):
    __slots__ = ("zone_1_p", "zone_1_i", "zone_2_p", "zone_2_i")
    ZONE_1_P_FIELD_NUMBER: _ClassVar[int]
    ZONE_1_I_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_P_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_I_FIELD_NUMBER: _ClassVar[int]
    zone_1_p: float
    zone_1_i: float
    zone_2_p: float
    zone_2_i: float
    def __init__(self, zone_1_p: _Optional[float] = ..., zone_1_i: _Optional[float] = ..., zone_2_p: _Optional[float] = ..., zone_2_i: _Optional[float] = ...) -> None: ...
