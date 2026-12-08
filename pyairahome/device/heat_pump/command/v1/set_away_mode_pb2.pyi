from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetAwayMode(_message.Message):
    __slots__ = ("current_time", "end_time", "target_room_temperature")
    CURRENT_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    TARGET_ROOM_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    current_time: _timestamp_pb2.Timestamp
    end_time: _timestamp_pb2.Timestamp
    target_room_temperature: float
    def __init__(self, current_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., end_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., target_room_temperature: _Optional[float] = ...) -> None: ...
