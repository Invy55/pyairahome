from ...config.v1.ccv.v1 import heat_curve_pb2 as _heat_curve_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class SetHeatCurves(_message.Message):
    __slots__ = ('zone_1', 'zone_2')
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: _heat_curve_pb2.PiecewiseLinearHeatCurve
    zone_2: _heat_curve_pb2.PiecewiseLinearHeatCurve

    def __init__(self, zone_1: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearHeatCurve, _Mapping]]=..., zone_2: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearHeatCurve, _Mapping]]=...) -> None:
        ...