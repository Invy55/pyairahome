from .....util.v1 import semantic_version_pb2 as _semantic_version_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Data(_message.Message):
    __slots__ = ("register", "message")
    REGISTER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    register: int
    message: str
    def __init__(self, register: _Optional[int] = ..., message: _Optional[str] = ...) -> None: ...

class Timeout(_message.Message):
    __slots__ = ("register", "elapsed_seconds")
    REGISTER_FIELD_NUMBER: _ClassVar[int]
    ELAPSED_SECONDS_FIELD_NUMBER: _ClassVar[int]
    register: int
    elapsed_seconds: float
    def __init__(self, register: _Optional[int] = ..., elapsed_seconds: _Optional[float] = ...) -> None: ...

class Version(_message.Message):
    __slots__ = ("minimum_supported_ccv_version", "current_ccv_version")
    MINIMUM_SUPPORTED_CCV_VERSION_FIELD_NUMBER: _ClassVar[int]
    CURRENT_CCV_VERSION_FIELD_NUMBER: _ClassVar[int]
    minimum_supported_ccv_version: _semantic_version_pb2.SemanticVersion
    current_ccv_version: _semantic_version_pb2.SemanticVersion
    def __init__(self, minimum_supported_ccv_version: _Optional[_Union[_semantic_version_pb2.SemanticVersion, _Mapping]] = ..., current_ccv_version: _Optional[_Union[_semantic_version_pb2.SemanticVersion, _Mapping]] = ...) -> None: ...

class CcvError(_message.Message):
    __slots__ = ("version", "timeout", "data")
    VERSION_FIELD_NUMBER: _ClassVar[int]
    TIMEOUT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    version: Version
    timeout: Timeout
    data: Data
    def __init__(self, version: _Optional[_Union[Version, _Mapping]] = ..., timeout: _Optional[_Union[Timeout, _Mapping]] = ..., data: _Optional[_Union[Data, _Mapping]] = ...) -> None: ...
