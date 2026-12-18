from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ForceHeating(_message.Message):
    __slots__ = ("enabled", "remaining_time")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    REMAINING_TIME_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    remaining_time: _duration_pb2.Duration
    def __init__(self, enabled: bool = ..., remaining_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ...) -> None: ...
