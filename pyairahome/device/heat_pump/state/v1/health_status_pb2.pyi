from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HealthStatus(_message.Message):
    __slots__ = ("heating", "power")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATUS_UNSPECIFIED: _ClassVar[HealthStatus.Status]
        STATUS_CRITICAL: _ClassVar[HealthStatus.Status]
        STATUS_PENDING: _ClassVar[HealthStatus.Status]
        STATUS_HEALTHY: _ClassVar[HealthStatus.Status]
        STATUS_TIME_NOT_SYNCHRONIZED: _ClassVar[HealthStatus.Status]
    STATUS_UNSPECIFIED: HealthStatus.Status
    STATUS_CRITICAL: HealthStatus.Status
    STATUS_PENDING: HealthStatus.Status
    STATUS_HEALTHY: HealthStatus.Status
    STATUS_TIME_NOT_SYNCHRONIZED: HealthStatus.Status
    HEATING_FIELD_NUMBER: _ClassVar[int]
    POWER_FIELD_NUMBER: _ClassVar[int]
    heating: HealthStatus.Status
    power: HealthStatus.Status
    def __init__(self, heating: _Optional[_Union[HealthStatus.Status, str]] = ..., power: _Optional[_Union[HealthStatus.Status, str]] = ...) -> None: ...
