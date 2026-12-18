from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class Locale(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOCALE_UNSPECIFIED: _ClassVar[Locale]
    LOCALE_IT: _ClassVar[Locale]
    LOCALE_DE: _ClassVar[Locale]
    LOCALE_EN: _ClassVar[Locale]
LOCALE_UNSPECIFIED: Locale
LOCALE_IT: Locale
LOCALE_DE: Locale
LOCALE_EN: Locale
