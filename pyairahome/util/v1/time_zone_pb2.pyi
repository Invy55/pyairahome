from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class TimeZone(_message.Message):
    __slots__ = ("time_zone_identifier",)
    TIME_ZONE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    time_zone_identifier: str
    def __init__(self, time_zone_identifier: _Optional[str] = ...) -> None: ...
