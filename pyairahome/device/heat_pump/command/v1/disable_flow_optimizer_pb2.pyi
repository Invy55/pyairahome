from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DisableFlowOptimizer(_message.Message):
    __slots__ = ("mode",)
    class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MODE_UNSPECIFIED: _ClassVar[DisableFlowOptimizer.Mode]
        MODE_HEATING: _ClassVar[DisableFlowOptimizer.Mode]
        MODE_COOLING: _ClassVar[DisableFlowOptimizer.Mode]
        MODE_DHW: _ClassVar[DisableFlowOptimizer.Mode]
    MODE_UNSPECIFIED: DisableFlowOptimizer.Mode
    MODE_HEATING: DisableFlowOptimizer.Mode
    MODE_COOLING: DisableFlowOptimizer.Mode
    MODE_DHW: DisableFlowOptimizer.Mode
    MODE_FIELD_NUMBER: _ClassVar[int]
    mode: DisableFlowOptimizer.Mode
    def __init__(self, mode: _Optional[_Union[DisableFlowOptimizer.Mode, str]] = ...) -> None: ...
