from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CtClampOrientation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CT_CLAMP_ORIENTATION_UNSPECIFIED: _ClassVar[CtClampOrientation]
    CT_CLAMP_ORIENTATION_LEFT: _ClassVar[CtClampOrientation]
    CT_CLAMP_ORIENTATION_RIGHT: _ClassVar[CtClampOrientation]
CT_CLAMP_ORIENTATION_UNSPECIFIED: CtClampOrientation
CT_CLAMP_ORIENTATION_LEFT: CtClampOrientation
CT_CLAMP_ORIENTATION_RIGHT: CtClampOrientation

class ThreePhaseCtClampSetting(_message.Message):
    __slots__ = ("port_1_orientation", "port_2_orientation", "port_3_orientation")
    PORT_1_ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    PORT_2_ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    PORT_3_ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    port_1_orientation: CtClampOrientation
    port_2_orientation: CtClampOrientation
    port_3_orientation: CtClampOrientation
    def __init__(self, port_1_orientation: _Optional[_Union[CtClampOrientation, str]] = ..., port_2_orientation: _Optional[_Union[CtClampOrientation, str]] = ..., port_3_orientation: _Optional[_Union[CtClampOrientation, str]] = ...) -> None: ...

class SinglePhaseCtClampSetting(_message.Message):
    __slots__ = ("orientation",)
    ORIENTATION_FIELD_NUMBER: _ClassVar[int]
    orientation: CtClampOrientation
    def __init__(self, orientation: _Optional[_Union[CtClampOrientation, str]] = ...) -> None: ...

class PowerCtClampSetting(_message.Message):
    __slots__ = ("single_phase", "three_phase")
    SINGLE_PHASE_FIELD_NUMBER: _ClassVar[int]
    THREE_PHASE_FIELD_NUMBER: _ClassVar[int]
    single_phase: SinglePhaseCtClampSetting
    three_phase: ThreePhaseCtClampSetting
    def __init__(self, single_phase: _Optional[_Union[SinglePhaseCtClampSetting, _Mapping]] = ..., three_phase: _Optional[_Union[ThreePhaseCtClampSetting, _Mapping]] = ...) -> None: ...
