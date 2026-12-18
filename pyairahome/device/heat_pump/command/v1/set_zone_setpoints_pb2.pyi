from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ZoneTemperatures(_message.Message):
    __slots__ = ("zone_1", "zone_2")
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: float
    zone_2: float
    def __init__(self, zone_1: _Optional[float] = ..., zone_2: _Optional[float] = ...) -> None: ...

class SetZoneSetpoints(_message.Message):
    __slots__ = ("zone_setpoints", "kind")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        KIND_UNSPECIFIED: _ClassVar[SetZoneSetpoints.Kind]
        KIND_HEATING: _ClassVar[SetZoneSetpoints.Kind]
        KIND_COOLING: _ClassVar[SetZoneSetpoints.Kind]
    KIND_UNSPECIFIED: SetZoneSetpoints.Kind
    KIND_HEATING: SetZoneSetpoints.Kind
    KIND_COOLING: SetZoneSetpoints.Kind
    ZONE_SETPOINTS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    zone_setpoints: ZoneTemperatures
    kind: SetZoneSetpoints.Kind
    def __init__(self, zone_setpoints: _Optional[_Union[ZoneTemperatures, _Mapping]] = ..., kind: _Optional[_Union[SetZoneSetpoints.Kind, str]] = ...) -> None: ...
