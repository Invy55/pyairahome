from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetHp2RoomHeatingRegulator(_message.Message):
    __slots__ = ("p_gain_zone_1", "i_gain_zone_1", "d_gain_zone_1", "p_gain_zone_2", "i_gain_zone_2", "d_gain_zone_2")
    P_GAIN_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    I_GAIN_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    D_GAIN_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    P_GAIN_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    I_GAIN_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    D_GAIN_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    p_gain_zone_1: float
    i_gain_zone_1: int
    d_gain_zone_1: int
    p_gain_zone_2: float
    i_gain_zone_2: int
    d_gain_zone_2: int
    def __init__(self, p_gain_zone_1: _Optional[float] = ..., i_gain_zone_1: _Optional[int] = ..., d_gain_zone_1: _Optional[int] = ..., p_gain_zone_2: _Optional[float] = ..., i_gain_zone_2: _Optional[int] = ..., d_gain_zone_2: _Optional[int] = ...) -> None: ...
