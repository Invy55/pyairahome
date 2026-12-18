from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HeatCurveDelta(_message.Message):
    __slots__ = ("p1", "p2", "p3", "p4", "p5")
    P1_FIELD_NUMBER: _ClassVar[int]
    P2_FIELD_NUMBER: _ClassVar[int]
    P3_FIELD_NUMBER: _ClassVar[int]
    P4_FIELD_NUMBER: _ClassVar[int]
    P5_FIELD_NUMBER: _ClassVar[int]
    p1: float
    p2: float
    p3: float
    p4: float
    p5: float
    def __init__(self, p1: _Optional[float] = ..., p2: _Optional[float] = ..., p3: _Optional[float] = ..., p4: _Optional[float] = ..., p5: _Optional[float] = ...) -> None: ...

class HeatCurveDeltas(_message.Message):
    __slots__ = ("zone_1", "zone_2")
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: HeatCurveDelta
    zone_2: HeatCurveDelta
    def __init__(self, zone_1: _Optional[_Union[HeatCurveDelta, _Mapping]] = ..., zone_2: _Optional[_Union[HeatCurveDelta, _Mapping]] = ...) -> None: ...

class SetHeatCurveDeltas(_message.Message):
    __slots__ = ("heat_curve_deltas",)
    HEAT_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    heat_curve_deltas: HeatCurveDeltas
    def __init__(self, heat_curve_deltas: _Optional[_Union[HeatCurveDeltas, _Mapping]] = ...) -> None: ...
