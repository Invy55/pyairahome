from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetDiagnosticPollPeriod(_message.Message):
    __slots__ = ("poll_period_minutes",)
    POLL_PERIOD_MINUTES_FIELD_NUMBER: _ClassVar[int]
    poll_period_minutes: int
    def __init__(self, poll_period_minutes: _Optional[int] = ...) -> None: ...
