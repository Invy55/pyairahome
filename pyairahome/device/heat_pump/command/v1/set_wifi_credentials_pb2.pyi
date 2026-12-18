from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class SetWifiCredentials(_message.Message):
    __slots__ = ("ssid", "password", "mac_address")
    SSID_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ssid: str
    password: str
    mac_address: str
    def __init__(self, ssid: _Optional[str] = ..., password: _Optional[str] = ..., mac_address: _Optional[str] = ...) -> None: ...
