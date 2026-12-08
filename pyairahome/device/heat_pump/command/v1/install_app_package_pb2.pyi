from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class InstallApplicationPackage(_message.Message):
    __slots__ = ("download_url", "sha_256")
    DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    SHA_256_FIELD_NUMBER: _ClassVar[int]
    download_url: str
    sha_256: bytes
    def __init__(self, download_url: _Optional[str] = ..., sha_256: _Optional[bytes] = ...) -> None: ...
