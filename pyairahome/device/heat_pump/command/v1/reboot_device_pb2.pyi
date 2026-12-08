from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RebootDevice(_message.Message):
    __slots__ = ("cm", "ccv")
    class Ccv(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Cm(_message.Message):
        __slots__ = ("store_logs",)
        STORE_LOGS_FIELD_NUMBER: _ClassVar[int]
        store_logs: bool
        def __init__(self, store_logs: bool = ...) -> None: ...
    CM_FIELD_NUMBER: _ClassVar[int]
    CCV_FIELD_NUMBER: _ClassVar[int]
    cm: RebootDevice.Cm
    ccv: RebootDevice.Ccv
    def __init__(self, cm: _Optional[_Union[RebootDevice.Cm, _Mapping]] = ..., ccv: _Optional[_Union[RebootDevice.Ccv, _Mapping]] = ...) -> None: ...
