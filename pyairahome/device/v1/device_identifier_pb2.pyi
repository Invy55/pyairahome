from ...util.v2 import uuid_pb2 as _uuid_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DeviceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEVICE_TYPE_UNSPECIFIED: _ClassVar[DeviceType]
    DEVICE_TYPE_HEAT_PUMP: _ClassVar[DeviceType]
    DEVICE_TYPE_BATTERY: _ClassVar[DeviceType]
    DEVICE_TYPE_INVERTER: _ClassVar[DeviceType]
    DEVICE_TYPE_PHOTOVOLTAIC: _ClassVar[DeviceType]
    DEVICE_TYPE_CM: _ClassVar[DeviceType]
DEVICE_TYPE_UNSPECIFIED: DeviceType
DEVICE_TYPE_HEAT_PUMP: DeviceType
DEVICE_TYPE_BATTERY: DeviceType
DEVICE_TYPE_INVERTER: DeviceType
DEVICE_TYPE_PHOTOVOLTAIC: DeviceType
DEVICE_TYPE_CM: DeviceType

class DeviceIdentifier(_message.Message):
    __slots__ = ("household_id", "type", "local_id")
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    LOCAL_ID_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    type: DeviceType
    local_id: str
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., type: _Optional[_Union[DeviceType, str]] = ..., local_id: _Optional[str] = ...) -> None: ...
