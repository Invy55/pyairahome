from . import event_pb2 as _event_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class Schedule(_message.Message):
    __slots__ = ('customer_room_temp_setback_zone_1', 'customer_room_temp_setback_zone_2', 'smart_room_temp_delta_zone_1', 'smart_room_temp_delta_zone_2', 'customer_dhw_temp_delta', 'smart_dhw_temp_delta', 'boost', 'customer_dhw_temp', 'away_mode', 'anti_legionella', 'smart_room_supply_delta_zone_1', 'smart_room_supply_delta_zone_2', 'smart_power_config', 'customer_charge_battery', 'smart_heat_curve_delta_zone_1', 'smart_heat_curve_delta_zone_2', 'night_mode', 'smart_charge_battery', 'smart_hp2_dhw', 'customer_dhw_capacity')
    CUSTOMER_ROOM_TEMP_SETBACK_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ROOM_TEMP_SETBACK_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    SMART_ROOM_TEMP_DELTA_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    SMART_ROOM_TEMP_DELTA_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_DHW_TEMP_DELTA_FIELD_NUMBER: _ClassVar[int]
    SMART_DHW_TEMP_DELTA_FIELD_NUMBER: _ClassVar[int]
    BOOST_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_DHW_TEMP_FIELD_NUMBER: _ClassVar[int]
    AWAY_MODE_FIELD_NUMBER: _ClassVar[int]
    ANTI_LEGIONELLA_FIELD_NUMBER: _ClassVar[int]
    SMART_ROOM_SUPPLY_DELTA_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    SMART_ROOM_SUPPLY_DELTA_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    SMART_POWER_CONFIG_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_CHARGE_BATTERY_FIELD_NUMBER: _ClassVar[int]
    SMART_HEAT_CURVE_DELTA_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    SMART_HEAT_CURVE_DELTA_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    NIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    SMART_CHARGE_BATTERY_FIELD_NUMBER: _ClassVar[int]
    SMART_HP2_DHW_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_DHW_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    customer_room_temp_setback_zone_1: _event_pb2.Events
    customer_room_temp_setback_zone_2: _event_pb2.Events
    smart_room_temp_delta_zone_1: _event_pb2.Events
    smart_room_temp_delta_zone_2: _event_pb2.Events
    customer_dhw_temp_delta: _event_pb2.Events
    smart_dhw_temp_delta: _event_pb2.Events
    boost: _event_pb2.Events
    customer_dhw_temp: _event_pb2.Events
    away_mode: _event_pb2.Events
    anti_legionella: _event_pb2.Events
    smart_room_supply_delta_zone_1: _event_pb2.Events
    smart_room_supply_delta_zone_2: _event_pb2.Events
    smart_power_config: _event_pb2.Events
    customer_charge_battery: _event_pb2.Events
    smart_heat_curve_delta_zone_1: _event_pb2.Events
    smart_heat_curve_delta_zone_2: _event_pb2.Events
    night_mode: _event_pb2.Events
    smart_charge_battery: _event_pb2.Events
    smart_hp2_dhw: _event_pb2.Events
    customer_dhw_capacity: _event_pb2.Events

    def __init__(self, customer_room_temp_setback_zone_1: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., customer_room_temp_setback_zone_2: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_room_temp_delta_zone_1: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_room_temp_delta_zone_2: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., customer_dhw_temp_delta: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_dhw_temp_delta: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., boost: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., customer_dhw_temp: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., away_mode: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., anti_legionella: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_room_supply_delta_zone_1: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_room_supply_delta_zone_2: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_power_config: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., customer_charge_battery: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_heat_curve_delta_zone_1: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_heat_curve_delta_zone_2: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., night_mode: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_charge_battery: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., smart_hp2_dhw: _Optional[_Union[_event_pb2.Events, _Mapping]]=..., customer_dhw_capacity: _Optional[_Union[_event_pb2.Events, _Mapping]]=...) -> None:
        ...