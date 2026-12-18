from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetTelemetryIntervalError(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SET_TELEMETRY_INTERVAL_ERROR_UNSPECIFIED: _ClassVar[SetTelemetryIntervalError]
    SET_TELEMETRY_INTERVAL_ERROR_TYPE_UNSPECIFIED: _ClassVar[SetTelemetryIntervalError]
    SET_TELEMETRY_INTERVAL_ERROR_INVALID_INTERVAL: _ClassVar[SetTelemetryIntervalError]
    SET_TELEMETRY_INTERVAL_ERROR_VALUE_TOO_LOW: _ClassVar[SetTelemetryIntervalError]
SET_TELEMETRY_INTERVAL_ERROR_UNSPECIFIED: SetTelemetryIntervalError
SET_TELEMETRY_INTERVAL_ERROR_TYPE_UNSPECIFIED: SetTelemetryIntervalError
SET_TELEMETRY_INTERVAL_ERROR_INVALID_INTERVAL: SetTelemetryIntervalError
SET_TELEMETRY_INTERVAL_ERROR_VALUE_TOO_LOW: SetTelemetryIntervalError

class SetTelemetryInterval(_message.Message):
    __slots__ = ("sampling_interval", "telemetry_type")
    class TelemetryType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        TELEMETRY_TYPE_UNSPECIFIED: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_SENSOR_VALUES: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_DHW: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_STATUS: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_OUTDOOR_UNIT_STATUS: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_SETTINGS: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_OUTPUT: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_VERSIONS: _ClassVar[SetTelemetryInterval.TelemetryType]
        TELEMETRY_TYPE_OUTDOOR_UNIT_OUTPUT: _ClassVar[SetTelemetryInterval.TelemetryType]
    TELEMETRY_TYPE_UNSPECIFIED: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_SENSOR_VALUES: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_DHW: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_STATUS: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_OUTDOOR_UNIT_STATUS: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_SETTINGS: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_OUTPUT: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_VERSIONS: SetTelemetryInterval.TelemetryType
    TELEMETRY_TYPE_OUTDOOR_UNIT_OUTPUT: SetTelemetryInterval.TelemetryType
    SAMPLING_INTERVAL_FIELD_NUMBER: _ClassVar[int]
    TELEMETRY_TYPE_FIELD_NUMBER: _ClassVar[int]
    sampling_interval: _duration_pb2.Duration
    telemetry_type: SetTelemetryInterval.TelemetryType
    def __init__(self, sampling_interval: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., telemetry_type: _Optional[_Union[SetTelemetryInterval.TelemetryType, str]] = ...) -> None: ...
