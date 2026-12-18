from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Weekday(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WEEKDAY_UNSPECIFIED: _ClassVar[Weekday]
    WEEKDAY_MONDAY: _ClassVar[Weekday]
    WEEKDAY_TUESDAY: _ClassVar[Weekday]
    WEEKDAY_WEDNESDAY: _ClassVar[Weekday]
    WEEKDAY_THURSDAY: _ClassVar[Weekday]
    WEEKDAY_FRIDAY: _ClassVar[Weekday]
    WEEKDAY_SATURDAY: _ClassVar[Weekday]
    WEEKDAY_SUNDAY: _ClassVar[Weekday]

class Month(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MONTH_UNSPECIFIED: _ClassVar[Month]
    MONTH_JANUARY: _ClassVar[Month]
    MONTH_FEBRUARY: _ClassVar[Month]
    MONTH_MARCH: _ClassVar[Month]
    MONTH_APRIL: _ClassVar[Month]
    MONTH_MAY: _ClassVar[Month]
    MONTH_JUNE: _ClassVar[Month]
    MONTH_JULY: _ClassVar[Month]
    MONTH_AUGUST: _ClassVar[Month]
    MONTH_SEPTEMBER: _ClassVar[Month]
    MONTH_OCTOBER: _ClassVar[Month]
    MONTH_NOVEMBER: _ClassVar[Month]
    MONTH_DECEMBER: _ClassVar[Month]

class Frequency(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FREQUENCY_UNSPECIFIED: _ClassVar[Frequency]
    FREQUENCY_YEARLY: _ClassVar[Frequency]
    FREQUENCY_MONTHLY: _ClassVar[Frequency]
    FREQUENCY_WEEKLY: _ClassVar[Frequency]
    FREQUENCY_DAILY: _ClassVar[Frequency]
    FREQUENCY_HOURLY: _ClassVar[Frequency]
    FREQUENCY_MINUTELY: _ClassVar[Frequency]
WEEKDAY_UNSPECIFIED: Weekday
WEEKDAY_MONDAY: Weekday
WEEKDAY_TUESDAY: Weekday
WEEKDAY_WEDNESDAY: Weekday
WEEKDAY_THURSDAY: Weekday
WEEKDAY_FRIDAY: Weekday
WEEKDAY_SATURDAY: Weekday
WEEKDAY_SUNDAY: Weekday
MONTH_UNSPECIFIED: Month
MONTH_JANUARY: Month
MONTH_FEBRUARY: Month
MONTH_MARCH: Month
MONTH_APRIL: Month
MONTH_MAY: Month
MONTH_JUNE: Month
MONTH_JULY: Month
MONTH_AUGUST: Month
MONTH_SEPTEMBER: Month
MONTH_OCTOBER: Month
MONTH_NOVEMBER: Month
MONTH_DECEMBER: Month
FREQUENCY_UNSPECIFIED: Frequency
FREQUENCY_YEARLY: Frequency
FREQUENCY_MONTHLY: Frequency
FREQUENCY_WEEKLY: Frequency
FREQUENCY_DAILY: Frequency
FREQUENCY_HOURLY: Frequency
FREQUENCY_MINUTELY: Frequency

class Nth(_message.Message):
    __slots__ = ("nth", "weekday")
    NTH_FIELD_NUMBER: _ClassVar[int]
    WEEKDAY_FIELD_NUMBER: _ClassVar[int]
    nth: int
    weekday: Weekday
    def __init__(self, nth: _Optional[int] = ..., weekday: _Optional[_Union[Weekday, str]] = ...) -> None: ...

class Every(_message.Message):
    __slots__ = ("weekday",)
    WEEKDAY_FIELD_NUMBER: _ClassVar[int]
    weekday: Weekday
    def __init__(self, weekday: _Optional[_Union[Weekday, str]] = ...) -> None: ...

class ByWeekday(_message.Message):
    __slots__ = ("every", "nth")
    EVERY_FIELD_NUMBER: _ClassVar[int]
    NTH_FIELD_NUMBER: _ClassVar[int]
    every: Every
    nth: Nth
    def __init__(self, every: _Optional[_Union[Every, _Mapping]] = ..., nth: _Optional[_Union[Nth, _Mapping]] = ...) -> None: ...

class RRuleEnd(_message.Message):
    __slots__ = ("count", "until", "until_dt")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    UNTIL_FIELD_NUMBER: _ClassVar[int]
    UNTIL_DT_FIELD_NUMBER: _ClassVar[int]
    count: int
    until: _timestamp_pb2.Timestamp
    until_dt: str
    def __init__(self, count: _Optional[int] = ..., until: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., until_dt: _Optional[str] = ...) -> None: ...

class RRule(_message.Message):
    __slots__ = ("frequency", "interval", "rrule_end", "by_month", "by_weekday")
    FREQUENCY_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_FIELD_NUMBER: _ClassVar[int]
    RRULE_END_FIELD_NUMBER: _ClassVar[int]
    BY_MONTH_FIELD_NUMBER: _ClassVar[int]
    BY_WEEKDAY_FIELD_NUMBER: _ClassVar[int]
    frequency: Frequency
    interval: int
    rrule_end: RRuleEnd
    by_month: _containers.RepeatedScalarFieldContainer[Month]
    by_weekday: _containers.RepeatedCompositeFieldContainer[ByWeekday]
    def __init__(self, frequency: _Optional[_Union[Frequency, str]] = ..., interval: _Optional[int] = ..., rrule_end: _Optional[_Union[RRuleEnd, _Mapping]] = ..., by_month: _Optional[_Iterable[_Union[Month, str]]] = ..., by_weekday: _Optional[_Iterable[_Union[ByWeekday, _Mapping]]] = ...) -> None: ...
