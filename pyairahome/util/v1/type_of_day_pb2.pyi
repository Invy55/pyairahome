from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class TypeOfDay(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TYPE_OF_DAY_UNSPECIFIED: _ClassVar[TypeOfDay]
    TYPE_OF_DAY_WEEKDAY: _ClassVar[TypeOfDay]
    TYPE_OF_DAY_WEEKEND: _ClassVar[TypeOfDay]
TYPE_OF_DAY_UNSPECIFIED: TypeOfDay
TYPE_OF_DAY_WEEKDAY: TypeOfDay
TYPE_OF_DAY_WEEKEND: TypeOfDay
