from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class Exception(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXCEPTION_UNSPECIFIED: _ClassVar[Exception]
    EXCEPTION_ILLEGAL_FUNCTION: _ClassVar[Exception]
    EXCEPTION_ILLEGAL_DATA_ADDRESS: _ClassVar[Exception]
    EXCEPTION_ILLEGAL_DATA_VALUE: _ClassVar[Exception]
    EXCEPTION_SERVER_DEVICE_FAILURE: _ClassVar[Exception]
    EXCEPTION_ACKNOWLEDGE: _ClassVar[Exception]
    EXCEPTION_SERVER_DEVICE_BUSY: _ClassVar[Exception]
    EXCEPTION_MEMORY_PARITY_ERROR: _ClassVar[Exception]
    EXCEPTION_GATEWAY_PATH_UNAVAILABLE: _ClassVar[Exception]
    EXCEPTION_GATEWAY_TARGET_DEVICE: _ClassVar[Exception]
EXCEPTION_UNSPECIFIED: Exception
EXCEPTION_ILLEGAL_FUNCTION: Exception
EXCEPTION_ILLEGAL_DATA_ADDRESS: Exception
EXCEPTION_ILLEGAL_DATA_VALUE: Exception
EXCEPTION_SERVER_DEVICE_FAILURE: Exception
EXCEPTION_ACKNOWLEDGE: Exception
EXCEPTION_SERVER_DEVICE_BUSY: Exception
EXCEPTION_MEMORY_PARITY_ERROR: Exception
EXCEPTION_GATEWAY_PATH_UNAVAILABLE: Exception
EXCEPTION_GATEWAY_TARGET_DEVICE: Exception
