from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EnableFlowOptimizer(_message.Message):
    __slots__ = ("mode",)
    class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MODE_UNSPECIFIED: _ClassVar[EnableFlowOptimizer.Mode]
        MODE_HEATING: _ClassVar[EnableFlowOptimizer.Mode]
        MODE_COOLING: _ClassVar[EnableFlowOptimizer.Mode]
        MODE_DHW: _ClassVar[EnableFlowOptimizer.Mode]
    MODE_UNSPECIFIED: EnableFlowOptimizer.Mode
    MODE_HEATING: EnableFlowOptimizer.Mode
    MODE_COOLING: EnableFlowOptimizer.Mode
    MODE_DHW: EnableFlowOptimizer.Mode
    MODE_FIELD_NUMBER: _ClassVar[int]
    mode: EnableFlowOptimizer.Mode
    def __init__(self, mode: _Optional[_Union[EnableFlowOptimizer.Mode, str]] = ...) -> None: ...
