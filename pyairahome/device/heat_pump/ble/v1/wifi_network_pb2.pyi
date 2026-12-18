from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class WifiNetwork(_message.Message):
    __slots__ = ("mac_address", "ssid", "signal_strength", "password_required")
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    SSID_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_STRENGTH_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    mac_address: str
    ssid: str
    signal_strength: int
    password_required: bool
    def __init__(self, mac_address: _Optional[str] = ..., ssid: _Optional[str] = ..., signal_strength: _Optional[int] = ..., password_required: bool = ...) -> None: ...
