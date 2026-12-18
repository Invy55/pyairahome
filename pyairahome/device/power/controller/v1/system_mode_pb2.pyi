from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class SystemMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYSTEM_MODE_UNSPECIFIED: _ClassVar[SystemMode]
    SYSTEM_MODE_DEFAULT: _ClassVar[SystemMode]
    SYSTEM_MODE_SELF_CONSUMPTION: _ClassVar[SystemMode]
    SYSTEM_MODE_PEAK_SHAVING: _ClassVar[SystemMode]
    SYSTEM_MODE_MEASUREMENT: _ClassVar[SystemMode]
SYSTEM_MODE_UNSPECIFIED: SystemMode
SYSTEM_MODE_DEFAULT: SystemMode
SYSTEM_MODE_SELF_CONSUMPTION: SystemMode
SYSTEM_MODE_PEAK_SHAVING: SystemMode
SYSTEM_MODE_MEASUREMENT: SystemMode
