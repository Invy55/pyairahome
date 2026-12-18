from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DhcpOff(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DhcpOn(_message.Message):
    __slots__ = ("hours",)
    HOURS_FIELD_NUMBER: _ClassVar[int]
    hours: int
    def __init__(self, hours: _Optional[int] = ...) -> None: ...

class SetDhcp(_message.Message):
    __slots__ = ("dhcp_off", "dhcp_on")
    DHCP_OFF_FIELD_NUMBER: _ClassVar[int]
    DHCP_ON_FIELD_NUMBER: _ClassVar[int]
    dhcp_off: DhcpOff
    dhcp_on: DhcpOn
    def __init__(self, dhcp_off: _Optional[_Union[DhcpOff, _Mapping]] = ..., dhcp_on: _Optional[_Union[DhcpOn, _Mapping]] = ...) -> None: ...
