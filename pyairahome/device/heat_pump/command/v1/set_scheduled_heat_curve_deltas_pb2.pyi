from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetHeatCurveDeltaError(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SET_HEAT_CURVE_DELTA_ERROR_UNSPECIFIED: _ClassVar[SetHeatCurveDeltaError]
    SET_HEAT_CURVE_DELTA_ERROR_MISSING_SETPOINT_DELTAS: _ClassVar[SetHeatCurveDeltaError]
    SET_HEAT_CURVE_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: _ClassVar[SetHeatCurveDeltaError]
    SET_HEAT_CURVE_DELTA_ERROR_INVALID_DURATION: _ClassVar[SetHeatCurveDeltaError]
    SET_HEAT_CURVE_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: _ClassVar[SetHeatCurveDeltaError]
    SET_HEAT_CURVE_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: _ClassVar[SetHeatCurveDeltaError]
SET_HEAT_CURVE_DELTA_ERROR_UNSPECIFIED: SetHeatCurveDeltaError
SET_HEAT_CURVE_DELTA_ERROR_MISSING_SETPOINT_DELTAS: SetHeatCurveDeltaError
SET_HEAT_CURVE_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: SetHeatCurveDeltaError
SET_HEAT_CURVE_DELTA_ERROR_INVALID_DURATION: SetHeatCurveDeltaError
SET_HEAT_CURVE_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: SetHeatCurveDeltaError
SET_HEAT_CURVE_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: SetHeatCurveDeltaError

class ScheduledHeatCurveDelta(_message.Message):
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

class ScheduledHeatCurveDeltas(_message.Message):
    __slots__ = ("duration", "zone_1", "zone_2")
    DURATION_FIELD_NUMBER: _ClassVar[int]
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    duration: _duration_pb2.Duration
    zone_1: ScheduledHeatCurveDelta
    zone_2: ScheduledHeatCurveDelta
    def __init__(self, duration: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., zone_1: _Optional[_Union[ScheduledHeatCurveDelta, _Mapping]] = ..., zone_2: _Optional[_Union[ScheduledHeatCurveDelta, _Mapping]] = ...) -> None: ...

class SetScheduledHeatCurveDeltas(_message.Message):
    __slots__ = ("heat_curve_deltas",)
    HEAT_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    heat_curve_deltas: _containers.RepeatedCompositeFieldContainer[ScheduledHeatCurveDeltas]
    def __init__(self, heat_curve_deltas: _Optional[_Iterable[_Union[ScheduledHeatCurveDeltas, _Mapping]]] = ...) -> None: ...
