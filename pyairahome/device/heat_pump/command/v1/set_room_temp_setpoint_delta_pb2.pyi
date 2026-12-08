from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetRoomTempSetpointDeltaError(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_UNSPECIFIED: _ClassVar[SetRoomTempSetpointDeltaError]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTAS: _ClassVar[SetRoomTempSetpointDeltaError]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: _ClassVar[SetRoomTempSetpointDeltaError]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_INVALID_DURATION: _ClassVar[SetRoomTempSetpointDeltaError]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: _ClassVar[SetRoomTempSetpointDeltaError]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: _ClassVar[SetRoomTempSetpointDeltaError]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_MISSING_KIND: _ClassVar[SetRoomTempSetpointDeltaError]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_UNSUPPORTED: _ClassVar[SetRoomTempSetpointDeltaError]
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_UNSPECIFIED: SetRoomTempSetpointDeltaError
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTAS: SetRoomTempSetpointDeltaError
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: SetRoomTempSetpointDeltaError
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_INVALID_DURATION: SetRoomTempSetpointDeltaError
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: SetRoomTempSetpointDeltaError
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: SetRoomTempSetpointDeltaError
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_MISSING_KIND: SetRoomTempSetpointDeltaError
SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_UNSUPPORTED: SetRoomTempSetpointDeltaError

class SetRoomTempSetpointDelta(_message.Message):
    __slots__ = ("room_temp_setpoint_deltas",)
    ROOM_TEMP_SETPOINT_DELTAS_FIELD_NUMBER: _ClassVar[int]
    room_temp_setpoint_deltas: _containers.RepeatedCompositeFieldContainer[RoomTempSetpointDelta]
    def __init__(self, room_temp_setpoint_deltas: _Optional[_Iterable[_Union[RoomTempSetpointDelta, _Mapping]]] = ...) -> None: ...

class RoomTempSetpointDelta(_message.Message):
    __slots__ = ("kind", "duration", "delta_zone_1", "delta_zone_2")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        KIND_UNSPECIFIED: _ClassVar[RoomTempSetpointDelta.Kind]
        KIND_HEATING: _ClassVar[RoomTempSetpointDelta.Kind]
    KIND_UNSPECIFIED: RoomTempSetpointDelta.Kind
    KIND_HEATING: RoomTempSetpointDelta.Kind
    KIND_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    DELTA_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    DELTA_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    kind: RoomTempSetpointDelta.Kind
    duration: _duration_pb2.Duration
    delta_zone_1: float
    delta_zone_2: float
    def __init__(self, kind: _Optional[_Union[RoomTempSetpointDelta.Kind, str]] = ..., duration: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., delta_zone_1: _Optional[float] = ..., delta_zone_2: _Optional[float] = ...) -> None: ...
