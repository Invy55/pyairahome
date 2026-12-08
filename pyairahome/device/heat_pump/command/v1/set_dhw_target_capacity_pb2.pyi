from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetDhwTargetCapacity(_message.Message):
    __slots__ = ("dhw_target_capacity",)
    DHW_TARGET_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    dhw_target_capacity: float
    def __init__(self, dhw_target_capacity: _Optional[float] = ...) -> None: ...
