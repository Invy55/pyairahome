from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetHp2DhwModeSettings(_message.Message):
    __slots__ = ("comfort_delta_percent", "eco_delta_percent", "normal_delta_percent")
    COMFORT_DELTA_PERCENT_FIELD_NUMBER: _ClassVar[int]
    ECO_DELTA_PERCENT_FIELD_NUMBER: _ClassVar[int]
    NORMAL_DELTA_PERCENT_FIELD_NUMBER: _ClassVar[int]
    comfort_delta_percent: int
    eco_delta_percent: int
    normal_delta_percent: int
    def __init__(self, comfort_delta_percent: _Optional[int] = ..., eco_delta_percent: _Optional[int] = ..., normal_delta_percent: _Optional[int] = ...) -> None: ...
