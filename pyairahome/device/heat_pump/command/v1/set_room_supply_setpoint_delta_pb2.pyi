from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetRoomSupplySetpointDeltaError(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_UNSPECIFIED: _ClassVar[SetRoomSupplySetpointDeltaError]
    SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTAS: _ClassVar[SetRoomSupplySetpointDeltaError]
    SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: _ClassVar[SetRoomSupplySetpointDeltaError]
    SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_INVALID_DURATION: _ClassVar[SetRoomSupplySetpointDeltaError]
    SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: _ClassVar[SetRoomSupplySetpointDeltaError]
    SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: _ClassVar[SetRoomSupplySetpointDeltaError]
SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_UNSPECIFIED: SetRoomSupplySetpointDeltaError
SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTAS: SetRoomSupplySetpointDeltaError
SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_TOO_LONG_TOTAL_DURATION: SetRoomSupplySetpointDeltaError
SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_INVALID_DURATION: SetRoomSupplySetpointDeltaError
SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_DELTA_MAGNITUDE_TOO_LARGE: SetRoomSupplySetpointDeltaError
SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_MISSING_SETPOINT_DELTA_TEMPERATURE: SetRoomSupplySetpointDeltaError

class SetRoomSupplySetpointDelta(_message.Message):
    __slots__ = ("room_supply_setpoint_deltas",)
    ROOM_SUPPLY_SETPOINT_DELTAS_FIELD_NUMBER: _ClassVar[int]
    room_supply_setpoint_deltas: _containers.RepeatedCompositeFieldContainer[RoomSupplySetpointDelta]
    def __init__(self, room_supply_setpoint_deltas: _Optional[_Iterable[_Union[RoomSupplySetpointDelta, _Mapping]]] = ...) -> None: ...

class RoomSupplySetpointDelta(_message.Message):
    __slots__ = ("duration", "delta_zone_1", "delta_zone_2")
    DURATION_FIELD_NUMBER: _ClassVar[int]
    DELTA_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    DELTA_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    duration: _duration_pb2.Duration
    delta_zone_1: float
    delta_zone_2: float
    def __init__(self, duration: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., delta_zone_1: _Optional[float] = ..., delta_zone_2: _Optional[float] = ...) -> None: ...
