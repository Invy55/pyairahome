from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CoolCurveDelta(_message.Message):
    __slots__ = ("p1", "p2", "p3")
    P1_FIELD_NUMBER: _ClassVar[int]
    P2_FIELD_NUMBER: _ClassVar[int]
    P3_FIELD_NUMBER: _ClassVar[int]
    p1: float
    p2: float
    p3: float
    def __init__(self, p1: _Optional[float] = ..., p2: _Optional[float] = ..., p3: _Optional[float] = ...) -> None: ...

class CoolCurveDeltas(_message.Message):
    __slots__ = ("zone_1", "zone_2")
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: CoolCurveDelta
    zone_2: CoolCurveDelta
    def __init__(self, zone_1: _Optional[_Union[CoolCurveDelta, _Mapping]] = ..., zone_2: _Optional[_Union[CoolCurveDelta, _Mapping]] = ...) -> None: ...

class SetCoolCurveDeltas(_message.Message):
    __slots__ = ("cool_curve_deltas",)
    COOL_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    cool_curve_deltas: CoolCurveDeltas
    def __init__(self, cool_curve_deltas: _Optional[_Union[CoolCurveDeltas, _Mapping]] = ...) -> None: ...
