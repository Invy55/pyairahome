from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetEnergyBalanceThresholds(_message.Message):
    __slots__ = ("heating", "cooling")
    HEATING_FIELD_NUMBER: _ClassVar[int]
    COOLING_FIELD_NUMBER: _ClassVar[int]
    heating: int
    cooling: int
    def __init__(self, heating: _Optional[int] = ..., cooling: _Optional[int] = ...) -> None: ...
