from ...modbus.v1 import exception_pb2 as _exception_pb2
from . import set_telemetry_interval_pb2 as _set_telemetry_interval_pb2
from . import set_scheduled_heat_curve_deltas_pb2 as _set_scheduled_heat_curve_deltas_pb2
from . import set_room_temp_setpoint_delta_pb2 as _set_room_temp_setpoint_delta_pb2
from . import set_room_supply_setpoint_delta_pb2 as _set_room_supply_setpoint_delta_pb2
from . import set_dhw_setpoint_delta_pb2 as _set_dhw_setpoint_delta_pb2
from . import missing_field_error_pb2 as _missing_field_error_pb2
from . import database_error_pb2 as _database_error_pb2
from . import configure_heat_pump_pb2 as _configure_heat_pump_pb2
from . import ccv_error_pb2 as _ccv_error_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class CommandError(_message.Message):
    __slots__ = ('code', 'message', 'will_retry', 'modbus_exception', 'config_error', 'set_dhw_setpoint_delta_error', 'set_room_supply_setpoint_delta_error', 'ccv_error', 'database_error', 'missing_field_error', 'set_room_temp_setpoint_delta_error', 'set_heat_curve_delta_error', 'set_telemetry_interval_error')
    CODE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    WILL_RETRY_FIELD_NUMBER: _ClassVar[int]
    MODBUS_EXCEPTION_FIELD_NUMBER: _ClassVar[int]
    CONFIG_ERROR_FIELD_NUMBER: _ClassVar[int]
    SET_DHW_SETPOINT_DELTA_ERROR_FIELD_NUMBER: _ClassVar[int]
    SET_ROOM_SUPPLY_SETPOINT_DELTA_ERROR_FIELD_NUMBER: _ClassVar[int]
    CCV_ERROR_FIELD_NUMBER: _ClassVar[int]
    DATABASE_ERROR_FIELD_NUMBER: _ClassVar[int]
    MISSING_FIELD_ERROR_FIELD_NUMBER: _ClassVar[int]
    SET_ROOM_TEMP_SETPOINT_DELTA_ERROR_FIELD_NUMBER: _ClassVar[int]
    SET_HEAT_CURVE_DELTA_ERROR_FIELD_NUMBER: _ClassVar[int]
    SET_TELEMETRY_INTERVAL_ERROR_FIELD_NUMBER: _ClassVar[int]
    code: int
    message: str
    will_retry: bool
    modbus_exception: _exception_pb2.Exception
    config_error: _configure_heat_pump_pb2.ConfigError
    set_dhw_setpoint_delta_error: _set_dhw_setpoint_delta_pb2.SetDhwSetpointDeltaError
    set_room_supply_setpoint_delta_error: _set_room_supply_setpoint_delta_pb2.SetRoomSupplySetpointDeltaError
    ccv_error: _ccv_error_pb2.CcvError
    database_error: _database_error_pb2.DatabaseError
    missing_field_error: _missing_field_error_pb2.MissingFieldError
    set_room_temp_setpoint_delta_error: _set_room_temp_setpoint_delta_pb2.SetRoomTempSetpointDeltaError
    set_heat_curve_delta_error: _set_scheduled_heat_curve_deltas_pb2.SetHeatCurveDeltaError
    set_telemetry_interval_error: _set_telemetry_interval_pb2.SetTelemetryIntervalError

    def __init__(self, code: _Optional[int]=..., message: _Optional[str]=..., will_retry: bool=..., modbus_exception: _Optional[_Union[_exception_pb2.Exception, str]]=..., config_error: _Optional[_Union[_configure_heat_pump_pb2.ConfigError, _Mapping]]=..., set_dhw_setpoint_delta_error: _Optional[_Union[_set_dhw_setpoint_delta_pb2.SetDhwSetpointDeltaError, str]]=..., set_room_supply_setpoint_delta_error: _Optional[_Union[_set_room_supply_setpoint_delta_pb2.SetRoomSupplySetpointDeltaError, str]]=..., ccv_error: _Optional[_Union[_ccv_error_pb2.CcvError, _Mapping]]=..., database_error: _Optional[_Union[_database_error_pb2.DatabaseError, _Mapping]]=..., missing_field_error: _Optional[_Union[_missing_field_error_pb2.MissingFieldError, _Mapping]]=..., set_room_temp_setpoint_delta_error: _Optional[_Union[_set_room_temp_setpoint_delta_pb2.SetRoomTempSetpointDeltaError, str]]=..., set_heat_curve_delta_error: _Optional[_Union[_set_scheduled_heat_curve_deltas_pb2.SetHeatCurveDeltaError, str]]=..., set_telemetry_interval_error: _Optional[_Union[_set_telemetry_interval_pb2.SetTelemetryIntervalError, str]]=...) -> None:
        ...