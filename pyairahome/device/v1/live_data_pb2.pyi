from ...util.v2 import uuid_pb2 as _uuid_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from ...client.v1 import cm_message_pb2 as _cm_message_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HeatPumpConsumptionSnapshot(_message.Message):
    __slots__ = ("timestamp", "heat_pump_consumption_w")
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    HEAT_PUMP_CONSUMPTION_W_FIELD_NUMBER: _ClassVar[int]
    timestamp: _timestamp_pb2.Timestamp
    heat_pump_consumption_w: float
    def __init__(self, timestamp: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., heat_pump_consumption_w: _Optional[float] = ...) -> None: ...

class StreamLiveDataResponse(_message.Message):
    __slots__ = ("grid_state", "battery_state", "inverter_state", "photovoltaic_state", "heat_pump_snapshot")
    GRID_STATE_FIELD_NUMBER: _ClassVar[int]
    BATTERY_STATE_FIELD_NUMBER: _ClassVar[int]
    INVERTER_STATE_FIELD_NUMBER: _ClassVar[int]
    PHOTOVOLTAIC_STATE_FIELD_NUMBER: _ClassVar[int]
    HEAT_PUMP_SNAPSHOT_FIELD_NUMBER: _ClassVar[int]
    grid_state: _cm_message_pb2.CmMessage
    battery_state: _cm_message_pb2.CmMessage
    inverter_state: _cm_message_pb2.CmMessage
    photovoltaic_state: _cm_message_pb2.CmMessage
    heat_pump_snapshot: HeatPumpConsumptionSnapshot
    def __init__(self, grid_state: _Optional[_Union[_cm_message_pb2.CmMessage, _Mapping]] = ..., battery_state: _Optional[_Union[_cm_message_pb2.CmMessage, _Mapping]] = ..., inverter_state: _Optional[_Union[_cm_message_pb2.CmMessage, _Mapping]] = ..., photovoltaic_state: _Optional[_Union[_cm_message_pb2.CmMessage, _Mapping]] = ..., heat_pump_snapshot: _Optional[_Union[HeatPumpConsumptionSnapshot, _Mapping]] = ...) -> None: ...

class StreamLiveDataRequest(_message.Message):
    __slots__ = ("household_id",)
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...
