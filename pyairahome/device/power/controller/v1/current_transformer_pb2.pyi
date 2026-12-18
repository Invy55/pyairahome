from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CurrentTransformerOrientation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CURRENT_TRANSFORMER_ORIENTATION_UNSPECIFIED: _ClassVar[CurrentTransformerOrientation]
    CURRENT_TRANSFORMER_ORIENTATION_LEFT: _ClassVar[CurrentTransformerOrientation]
    CURRENT_TRANSFORMER_ORIENTATION_RIGHT: _ClassVar[CurrentTransformerOrientation]

class CtPort(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CT_PORT_UNSPECIFIED: _ClassVar[CtPort]
    CT_PORT_1: _ClassVar[CtPort]
    CT_PORT_2: _ClassVar[CtPort]
    CT_PORT_3: _ClassVar[CtPort]
CURRENT_TRANSFORMER_ORIENTATION_UNSPECIFIED: CurrentTransformerOrientation
CURRENT_TRANSFORMER_ORIENTATION_LEFT: CurrentTransformerOrientation
CURRENT_TRANSFORMER_ORIENTATION_RIGHT: CurrentTransformerOrientation
CT_PORT_UNSPECIFIED: CtPort
CT_PORT_1: CtPort
CT_PORT_2: CtPort
CT_PORT_3: CtPort

class ThreePhaseCt(_message.Message):
    __slots__ = ("port", "orientation")
    PORT_FIELD_NUMBER: _ClassVar[int]
    ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    port: CtPort
    orientation: CurrentTransformerOrientation
    def __init__(self, port: _Optional[_Union[CtPort, str]] = ..., orientation: _Optional[_Union[CurrentTransformerOrientation, str]] = ...) -> None: ...

class ThreePhaseCts(_message.Message):
    __slots__ = ("phase_1", "phase_2", "phase_3")
    PHASE_1_FIELD_NUMBER: _ClassVar[int]
    PHASE_2_FIELD_NUMBER: _ClassVar[int]
    PHASE_3_FIELD_NUMBER: _ClassVar[int]
    phase_1: ThreePhaseCt
    phase_2: ThreePhaseCt
    phase_3: ThreePhaseCt
    def __init__(self, phase_1: _Optional[_Union[ThreePhaseCt, _Mapping]] = ..., phase_2: _Optional[_Union[ThreePhaseCt, _Mapping]] = ..., phase_3: _Optional[_Union[ThreePhaseCt, _Mapping]] = ...) -> None: ...

class OnePhaseCt(_message.Message):
    __slots__ = ("orientation",)
    ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    orientation: CurrentTransformerOrientation
    def __init__(self, orientation: _Optional[_Union[CurrentTransformerOrientation, str]] = ...) -> None: ...

class CurrentTransformerConfiguration(_message.Message):
    __slots__ = ("one_phase", "three_phase")
    ONE_PHASE_FIELD_NUMBER: _ClassVar[int]
    THREE_PHASE_FIELD_NUMBER: _ClassVar[int]
    one_phase: OnePhaseCt
    three_phase: ThreePhaseCts
    def __init__(self, one_phase: _Optional[_Union[OnePhaseCt, _Mapping]] = ..., three_phase: _Optional[_Union[ThreePhaseCts, _Mapping]] = ...) -> None: ...

class CtScanSuccess(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CurrentTransformerState(_message.Message):
    __slots__ = ("ct_ratio", "configuration", "success", "scan_progress", "scan_error")
    CT_RATIO_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    SCAN_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    SCAN_ERROR_FIELD_NUMBER: _ClassVar[int]
    ct_ratio: int
    configuration: CurrentTransformerConfiguration
    success: CtScanSuccess
    scan_progress: int
    scan_error: str
    def __init__(self, ct_ratio: _Optional[int] = ..., configuration: _Optional[_Union[CurrentTransformerConfiguration, _Mapping]] = ..., success: _Optional[_Union[CtScanSuccess, _Mapping]] = ..., scan_progress: _Optional[int] = ..., scan_error: _Optional[str] = ...) -> None: ...
