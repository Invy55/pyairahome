from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CoolCurvePoint(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    COOL_CURVE_POINT_UNSPECIFIED: _ClassVar[CoolCurvePoint]
    COOL_CURVE_POINT_P1: _ClassVar[CoolCurvePoint]
    COOL_CURVE_POINT_P2: _ClassVar[CoolCurvePoint]
    COOL_CURVE_POINT_P3: _ClassVar[CoolCurvePoint]

class HeatCurvePoint(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HEAT_CURVE_POINT_UNSPECIFIED: _ClassVar[HeatCurvePoint]
    HEAT_CURVE_POINT_P1: _ClassVar[HeatCurvePoint]
    HEAT_CURVE_POINT_P2: _ClassVar[HeatCurvePoint]
    HEAT_CURVE_POINT_P3: _ClassVar[HeatCurvePoint]
    HEAT_CURVE_POINT_P4: _ClassVar[HeatCurvePoint]
    HEAT_CURVE_POINT_P5: _ClassVar[HeatCurvePoint]
COOL_CURVE_POINT_UNSPECIFIED: CoolCurvePoint
COOL_CURVE_POINT_P1: CoolCurvePoint
COOL_CURVE_POINT_P2: CoolCurvePoint
COOL_CURVE_POINT_P3: CoolCurvePoint
HEAT_CURVE_POINT_UNSPECIFIED: HeatCurvePoint
HEAT_CURVE_POINT_P1: HeatCurvePoint
HEAT_CURVE_POINT_P2: HeatCurvePoint
HEAT_CURVE_POINT_P3: HeatCurvePoint
HEAT_CURVE_POINT_P4: HeatCurvePoint
HEAT_CURVE_POINT_P5: HeatCurvePoint

class ZoneSetpoints(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Timestamp(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MissingFieldError(_message.Message):
    __slots__ = ("heat_curve_point", "timestamp", "zone_setpoints", "cool_curve_point")
    HEAT_CURVE_POINT_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ZONE_SETPOINTS_FIELD_NUMBER: _ClassVar[int]
    COOL_CURVE_POINT_FIELD_NUMBER: _ClassVar[int]
    heat_curve_point: HeatCurvePoint
    timestamp: Timestamp
    zone_setpoints: ZoneSetpoints
    cool_curve_point: CoolCurvePoint
    def __init__(self, heat_curve_point: _Optional[_Union[HeatCurvePoint, str]] = ..., timestamp: _Optional[_Union[Timestamp, _Mapping]] = ..., zone_setpoints: _Optional[_Union[ZoneSetpoints, _Mapping]] = ..., cool_curve_point: _Optional[_Union[CoolCurvePoint, str]] = ...) -> None: ...
