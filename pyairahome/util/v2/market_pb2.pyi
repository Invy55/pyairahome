from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class Market(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MARKET_UNSPECIFIED: _ClassVar[Market]
    MARKET_IT: _ClassVar[Market]
    MARKET_DE: _ClassVar[Market]
    MARKET_GB: _ClassVar[Market]
MARKET_UNSPECIFIED: Market
MARKET_IT: Market
MARKET_DE: Market
MARKET_GB: Market
