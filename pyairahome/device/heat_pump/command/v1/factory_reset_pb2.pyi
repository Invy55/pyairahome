from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FactoryResetDevice(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FACTORY_RESET_DEVICE_UNSPECIFIED: _ClassVar[FactoryResetDevice]
    FACTORY_RESET_DEVICE_CCV: _ClassVar[FactoryResetDevice]
FACTORY_RESET_DEVICE_UNSPECIFIED: FactoryResetDevice
FACTORY_RESET_DEVICE_CCV: FactoryResetDevice

class FactoryReset(_message.Message):
    __slots__ = ("device",)
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    device: FactoryResetDevice
    def __init__(self, device: _Optional[_Union[FactoryResetDevice, str]] = ...) -> None: ...
