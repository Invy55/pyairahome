from .....util.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ChunkedMessage(_message.Message):
    __slots__ = ("message_id", "byte_offset", "total_bytes", "content")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    BYTE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    message_id: _uuid_pb2.Uuid
    byte_offset: int
    total_bytes: int
    content: bytes
    def __init__(self, message_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., byte_offset: _Optional[int] = ..., total_bytes: _Optional[int] = ..., content: _Optional[bytes] = ...) -> None: ...
