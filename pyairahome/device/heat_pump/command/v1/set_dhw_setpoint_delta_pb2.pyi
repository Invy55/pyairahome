from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetDhwSetpointDeltaError(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SET_DHW_SETPOINT_DELTA_ERROR_UNSPECIFIED: _ClassVar[SetDhwSetpointDeltaError]
    SET_DHW_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTAS: _ClassVar[SetDhwSetpointDeltaError]
    SET_DHW_SETPOINT_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: _ClassVar[SetDhwSetpointDeltaError]
    SET_DHW_SETPOINT_DELTA_ERROR_INVALID_DURATION: _ClassVar[SetDhwSetpointDeltaError]
    SET_DHW_SETPOINT_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: _ClassVar[SetDhwSetpointDeltaError]
    SET_DHW_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: _ClassVar[SetDhwSetpointDeltaError]
SET_DHW_SETPOINT_DELTA_ERROR_UNSPECIFIED: SetDhwSetpointDeltaError
SET_DHW_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTAS: SetDhwSetpointDeltaError
SET_DHW_SETPOINT_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: SetDhwSetpointDeltaError
SET_DHW_SETPOINT_DELTA_ERROR_INVALID_DURATION: SetDhwSetpointDeltaError
SET_DHW_SETPOINT_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: SetDhwSetpointDeltaError
SET_DHW_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: SetDhwSetpointDeltaError

class SetDhwSetpointDelta(_message.Message):
    __slots__ = ("dhw_setpoint_deltas",)
    DHW_SETPOINT_DELTAS_FIELD_NUMBER: _ClassVar[int]
    dhw_setpoint_deltas: _containers.RepeatedCompositeFieldContainer[DhwSetpointDelta]
    def __init__(self, dhw_setpoint_deltas: _Optional[_Iterable[_Union[DhwSetpointDelta, _Mapping]]] = ...) -> None: ...

class DhwSetpointDelta(_message.Message):
    __slots__ = ("duration", "delta")
    DURATION_FIELD_NUMBER: _ClassVar[int]
    DELTA_FIELD_NUMBER: _ClassVar[int]
    duration: _duration_pb2.Duration
    delta: float
    def __init__(self, duration: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., delta: _Optional[float] = ...) -> None: ...
