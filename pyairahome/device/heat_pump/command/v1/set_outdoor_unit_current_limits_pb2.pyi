from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetOutdoorUnitCurrentLimits(_message.Message):
    __slots__ = ("compressor_stop", "compressor_slow_down", "compressor_release")
    COMPRESSOR_STOP_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_SLOW_DOWN_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_RELEASE_FIELD_NUMBER: _ClassVar[int]
    compressor_stop: float
    compressor_slow_down: float
    compressor_release: float
    def __init__(self, compressor_stop: _Optional[float] = ..., compressor_slow_down: _Optional[float] = ..., compressor_release: _Optional[float] = ...) -> None: ...
