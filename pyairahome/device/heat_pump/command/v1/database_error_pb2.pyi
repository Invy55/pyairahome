from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ErrorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ERROR_TYPE_UNSPECIFIED: _ClassVar[ErrorType]
    ERROR_TYPE_MISSING_KEY: _ClassVar[ErrorType]
    ERROR_TYPE_FAILED_TO_STORE_DATA: _ClassVar[ErrorType]
    ERROR_TYPE_FAILED_TO_LOAD_DATA: _ClassVar[ErrorType]
    ERROR_TYPE_FAILED_TO_SERIALIZE: _ClassVar[ErrorType]
    ERROR_TYPE_FAILED_TO_DESERIALIZE: _ClassVar[ErrorType]
    ERROR_TYPE_FAILED_TO_DELETE_DATA: _ClassVar[ErrorType]
ERROR_TYPE_UNSPECIFIED: ErrorType
ERROR_TYPE_MISSING_KEY: ErrorType
ERROR_TYPE_FAILED_TO_STORE_DATA: ErrorType
ERROR_TYPE_FAILED_TO_LOAD_DATA: ErrorType
ERROR_TYPE_FAILED_TO_SERIALIZE: ErrorType
ERROR_TYPE_FAILED_TO_DESERIALIZE: ErrorType
ERROR_TYPE_FAILED_TO_DELETE_DATA: ErrorType

class DatabaseError(_message.Message):
    __slots__ = ("error_type", "context")
    ERROR_TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    error_type: ErrorType
    context: str
    def __init__(self, error_type: _Optional[_Union[ErrorType, str]] = ..., context: _Optional[str] = ...) -> None: ...
