from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class CmMessage(_message.Message):
    __slots__ = ("full_message_name", "payload")
    FULL_MESSAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    full_message_name: str
    payload: bytes
    def __init__(self, full_message_name: _Optional[str] = ..., payload: _Optional[bytes] = ...) -> None: ...
