from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PiecewiseLinearCoolCurve(_message.Message):
    __slots__ = ("p_1", "p_2", "p_3")
    P_1_FIELD_NUMBER: _ClassVar[int]
    P_2_FIELD_NUMBER: _ClassVar[int]
    P_3_FIELD_NUMBER: _ClassVar[int]
    p_1: PiecewiseLinearCurvePoint
    p_2: PiecewiseLinearCurvePoint
    p_3: PiecewiseLinearCurvePoint
    def __init__(self, p_1: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ..., p_2: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ..., p_3: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ...) -> None: ...

class PiecewiseLinearHeatCurve(_message.Message):
    __slots__ = ("p_1", "p_2", "p_3", "p_4", "p_5")
    P_1_FIELD_NUMBER: _ClassVar[int]
    P_2_FIELD_NUMBER: _ClassVar[int]
    P_3_FIELD_NUMBER: _ClassVar[int]
    P_4_FIELD_NUMBER: _ClassVar[int]
    P_5_FIELD_NUMBER: _ClassVar[int]
    p_1: PiecewiseLinearCurvePoint
    p_2: PiecewiseLinearCurvePoint
    p_3: PiecewiseLinearCurvePoint
    p_4: PiecewiseLinearCurvePoint
    p_5: PiecewiseLinearCurvePoint
    def __init__(self, p_1: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ..., p_2: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ..., p_3: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ..., p_4: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ..., p_5: _Optional[_Union[PiecewiseLinearCurvePoint, _Mapping]] = ...) -> None: ...

class PiecewiseLinearCurvePoint(_message.Message):
    __slots__ = ("ambient", "supply")
    AMBIENT_FIELD_NUMBER: _ClassVar[int]
    SUPPLY_FIELD_NUMBER: _ClassVar[int]
    ambient: float
    supply: float
    def __init__(self, ambient: _Optional[float] = ..., supply: _Optional[float] = ...) -> None: ...
