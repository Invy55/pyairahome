from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class GridCodePreset(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRID_CODE_PRESET_UNSPECIFIED: _ClassVar[GridCodePreset]
    GRID_CODE_PRESET_SWEDEN: _ClassVar[GridCodePreset]
    GRID_CODE_PRESET_GREAT_BRITAIN: _ClassVar[GridCodePreset]
    GRID_CODE_PRESET_ITALY: _ClassVar[GridCodePreset]
GRID_CODE_PRESET_UNSPECIFIED: GridCodePreset
GRID_CODE_PRESET_SWEDEN: GridCodePreset
GRID_CODE_PRESET_GREAT_BRITAIN: GridCodePreset
GRID_CODE_PRESET_ITALY: GridCodePreset
