from . import rrule_pb2 as _rrule_pb2
from . import action_pb2 as _action_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class Event(_message.Message):
    __slots__ = ('event_start', 'event_end', 'rrule', 'action', 'event_start_dt', 'event_end_dt', 'remaining_time', 'active', 'name')
    EVENT_START_FIELD_NUMBER: _ClassVar[int]
    EVENT_END_FIELD_NUMBER: _ClassVar[int]
    RRULE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    EVENT_START_DT_FIELD_NUMBER: _ClassVar[int]
    EVENT_END_DT_FIELD_NUMBER: _ClassVar[int]
    REMAINING_TIME_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    event_start: _timestamp_pb2.Timestamp
    event_end: _timestamp_pb2.Timestamp
    rrule: _rrule_pb2.RRule
    action: _action_pb2.Action
    event_start_dt: str
    event_end_dt: str
    remaining_time: _duration_pb2.Duration
    active: bool
    name: str

    def __init__(self, event_start: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., event_end: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., rrule: _Optional[_Union[_rrule_pb2.RRule, _Mapping]]=..., action: _Optional[_Union[_action_pb2.Action, _Mapping]]=..., event_start_dt: _Optional[str]=..., event_end_dt: _Optional[str]=..., remaining_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]]=..., active: bool=..., name: _Optional[str]=...) -> None:
        ...

class Events(_message.Message):
    __slots__ = ('events',)
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[Event]

    def __init__(self, events: _Optional[_Iterable[_Union[Event, _Mapping]]]=...) -> None:
        ...