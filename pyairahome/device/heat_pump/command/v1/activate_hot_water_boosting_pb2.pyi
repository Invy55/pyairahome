from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ActivateHotWaterBoosting(_message.Message):
    __slots__ = ("hot_water_boost_duration",)
    HOT_WATER_BOOST_DURATION_FIELD_NUMBER: _ClassVar[int]
    hot_water_boost_duration: _duration_pb2.Duration
    def __init__(self, hot_water_boost_duration: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ...) -> None: ...
