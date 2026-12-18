from .....util.v1 import uuid_pb2 as _uuid_pb2
from .....util.v1 import time_zone_pb2 as _time_zone_pb2
from .....schedule.v1 import schedule_pb2 as _schedule_pb2
from .....schedule.v1 import action_pb2 as _action_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from ....wall_thermostat.broadcast.v1 import wall_thermostat_update_pb2 as _wall_thermostat_update_pb2
from . import versions_pb2 as _versions_pb2
from . import power_pb2 as _power_pb2
from . import led_pattern_pb2 as _led_pattern_pb2
from . import heat_pb2 as _heat_pb2
from . import health_status_pb2 as _health_status_pb2
from . import force_heating_pb2 as _force_heating_pb2
from . import features_pb2 as _features_pb2
from . import error_pb2 as _error_pb2
from ...config.v1.ccv.v1 import heat_curve_pb2 as _heat_curve_pb2
from ...command.v1 import set_zone_setpoints_pb2 as _set_zone_setpoints_pb2
from ...command.v1 import set_heat_curve_deltas_pb2 as _set_heat_curve_deltas_pb2
from ...command.v1 import set_cool_curve_deltas_pb2 as _set_cool_curve_deltas_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class PowerPreference(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    POWER_PREFERENCE_UNSPECIFIED: _ClassVar[PowerPreference]
    POWER_PREFERENCE_SAVINGS: _ClassVar[PowerPreference]
    POWER_PREFERENCE_SELF_CONSUMPTION: _ClassVar[PowerPreference]

class HeatPumpControlType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HEAT_PUMP_CONTROL_TYPE_UNSPECIFIED: _ClassVar[HeatPumpControlType]
    HEAT_PUMP_CONTROL_TYPE_CCV: _ClassVar[HeatPumpControlType]
    HEAT_PUMP_CONTROL_TYPE_FAKE_CCV: _ClassVar[HeatPumpControlType]
    HEAT_PUMP_CONTROL_TYPE_CAREL: _ClassVar[HeatPumpControlType]
    HEAT_PUMP_CONTROL_TYPE_FAKE_CAREL: _ClassVar[HeatPumpControlType]

class PumpActiveState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PUMP_ACTIVE_STATE_UNSPECIFIED: _ClassVar[PumpActiveState]
    PUMP_ACTIVE_STATE_IDLE: _ClassVar[PumpActiveState]
    PUMP_ACTIVE_STATE_HEATING: _ClassVar[PumpActiveState]
    PUMP_ACTIVE_STATE_COOLING: _ClassVar[PumpActiveState]
    PUMP_ACTIVE_STATE_DHW: _ClassVar[PumpActiveState]
    PUMP_ACTIVE_STATE_ANTI_LEGIONELLA: _ClassVar[PumpActiveState]
    PUMP_ACTIVE_STATE_DEFROSTING: _ClassVar[PumpActiveState]

class PumpModeState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PUMP_MODE_STATE_UNSPECIFIED: _ClassVar[PumpModeState]
    PUMP_MODE_STATE_IDLE: _ClassVar[PumpModeState]
    PUMP_MODE_STATE_HEATING: _ClassVar[PumpModeState]
    PUMP_MODE_STATE_COOLING: _ClassVar[PumpModeState]
    PUMP_MODE_STATE_HEATING_COOLING: _ClassVar[PumpModeState]

class Zone(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ZONE_UNSPECIFIED: _ClassVar[Zone]
    ZONE_1: _ClassVar[Zone]
    ZONE_2: _ClassVar[Zone]

class OperatingStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OPERATING_STATUS_UNSPECIFIED: _ClassVar[OperatingStatus]
    OPERATING_STATUS_STANDBY: _ClassVar[OperatingStatus]
    OPERATING_STATUS_AUTO: _ClassVar[OperatingStatus]
    OPERATING_STATUS_USER_SPECIFIC: _ClassVar[OperatingStatus]
POWER_PREFERENCE_UNSPECIFIED: PowerPreference
POWER_PREFERENCE_SAVINGS: PowerPreference
POWER_PREFERENCE_SELF_CONSUMPTION: PowerPreference
HEAT_PUMP_CONTROL_TYPE_UNSPECIFIED: HeatPumpControlType
HEAT_PUMP_CONTROL_TYPE_CCV: HeatPumpControlType
HEAT_PUMP_CONTROL_TYPE_FAKE_CCV: HeatPumpControlType
HEAT_PUMP_CONTROL_TYPE_CAREL: HeatPumpControlType
HEAT_PUMP_CONTROL_TYPE_FAKE_CAREL: HeatPumpControlType
PUMP_ACTIVE_STATE_UNSPECIFIED: PumpActiveState
PUMP_ACTIVE_STATE_IDLE: PumpActiveState
PUMP_ACTIVE_STATE_HEATING: PumpActiveState
PUMP_ACTIVE_STATE_COOLING: PumpActiveState
PUMP_ACTIVE_STATE_DHW: PumpActiveState
PUMP_ACTIVE_STATE_ANTI_LEGIONELLA: PumpActiveState
PUMP_ACTIVE_STATE_DEFROSTING: PumpActiveState
PUMP_MODE_STATE_UNSPECIFIED: PumpModeState
PUMP_MODE_STATE_IDLE: PumpModeState
PUMP_MODE_STATE_HEATING: PumpModeState
PUMP_MODE_STATE_COOLING: PumpModeState
PUMP_MODE_STATE_HEATING_COOLING: PumpModeState
ZONE_UNSPECIFIED: Zone
ZONE_1: Zone
ZONE_2: Zone
OPERATING_STATUS_UNSPECIFIED: OperatingStatus
OPERATING_STATUS_STANDBY: OperatingStatus
OPERATING_STATUS_AUTO: OperatingStatus
OPERATING_STATUS_USER_SPECIFIC: OperatingStatus

class ZoneCurveOffsets(_message.Message):
    __slots__ = ('zone_1', 'zone_2')
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: int
    zone_2: int

    def __init__(self, zone_1: _Optional[int]=..., zone_2: _Optional[int]=...) -> None:
        ...

class DhcpState(_message.Message):
    __slots__ = ('on', 'internet_passthrough_until')
    ON_FIELD_NUMBER: _ClassVar[int]
    INTERNET_PASSTHROUGH_UNTIL_FIELD_NUMBER: _ClassVar[int]
    on: bool
    internet_passthrough_until: _timestamp_pb2.Timestamp

    def __init__(self, on: bool=..., internet_passthrough_until: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=...) -> None:
        ...

class Scheduler(_message.Message):
    __slots__ = ('schedules', 'active_actions')
    SCHEDULES_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    schedules: _containers.RepeatedCompositeFieldContainer[_schedule_pb2.Schedule]
    active_actions: _containers.RepeatedCompositeFieldContainer[_action_pb2.Action]

    def __init__(self, schedules: _Optional[_Iterable[_Union[_schedule_pb2.Schedule, _Mapping]]]=..., active_actions: _Optional[_Iterable[_Union[_action_pb2.Action, _Mapping]]]=...) -> None:
        ...

class HotWater(_message.Message):
    __slots__ = ('heating_enabled',)
    HEATING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    heating_enabled: bool

    def __init__(self, heating_enabled: bool=...) -> None:
        ...

class SignatureElement(_message.Message):
    __slots__ = ('enabled',)
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    enabled: bool

    def __init__(self, enabled: bool=...) -> None:
        ...

class ZonePumpModeState(_message.Message):
    __slots__ = ('zone_1', 'zone_2')
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: PumpModeState
    zone_2: PumpModeState

    def __init__(self, zone_1: _Optional[_Union[PumpModeState, str]]=..., zone_2: _Optional[_Union[PumpModeState, str]]=...) -> None:
        ...

class Thermostat(_message.Message):
    __slots__ = ('article_number', 'serial_number', 'last_update', 'last_update_timestamp', 'zone', 'rssi')
    ARTICLE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    LAST_UPDATE_FIELD_NUMBER: _ClassVar[int]
    LAST_UPDATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ZONE_FIELD_NUMBER: _ClassVar[int]
    RSSI_FIELD_NUMBER: _ClassVar[int]
    article_number: str
    serial_number: str
    last_update: _wall_thermostat_update_pb2.WallThermostatUpdate
    last_update_timestamp: _timestamp_pb2.Timestamp
    zone: Zone
    rssi: int

    def __init__(self, article_number: _Optional[str]=..., serial_number: _Optional[str]=..., last_update: _Optional[_Union[_wall_thermostat_update_pb2.WallThermostatUpdate, _Mapping]]=..., last_update_timestamp: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., zone: _Optional[_Union[Zone, str]]=..., rssi: _Optional[int]=...) -> None:
        ...

class ErrorMetadata(_message.Message):
    __slots__ = ('hp_has_stopping_alarms', 'hp_has_acknowledgeable_alarms', 'hp_has_some_alarm', 'compressor_has_stopping_alarm')
    HP_HAS_STOPPING_ALARMS_FIELD_NUMBER: _ClassVar[int]
    HP_HAS_ACKNOWLEDGEABLE_ALARMS_FIELD_NUMBER: _ClassVar[int]
    HP_HAS_SOME_ALARM_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_HAS_STOPPING_ALARM_FIELD_NUMBER: _ClassVar[int]
    hp_has_stopping_alarms: bool
    hp_has_acknowledgeable_alarms: bool
    hp_has_some_alarm: bool
    compressor_has_stopping_alarm: bool

    def __init__(self, hp_has_stopping_alarms: bool=..., hp_has_acknowledgeable_alarms: bool=..., hp_has_some_alarm: bool=..., compressor_has_stopping_alarm: bool=...) -> None:
        ...

class DhwBoost(_message.Message):
    __slots__ = ('start_time', 'end_time')
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    start_time: _timestamp_pb2.Timestamp
    end_time: _timestamp_pb2.Timestamp

    def __init__(self, start_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., end_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=...) -> None:
        ...

class CoolCurves(_message.Message):
    __slots__ = ('zone_1', 'zone_2')
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: _heat_curve_pb2.PiecewiseLinearCoolCurve
    zone_2: _heat_curve_pb2.PiecewiseLinearCoolCurve

    def __init__(self, zone_1: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearCoolCurve, _Mapping]]=..., zone_2: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearCoolCurve, _Mapping]]=...) -> None:
        ...

class HeatCurves(_message.Message):
    __slots__ = ('zone_1', 'zone_2')
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: _heat_curve_pb2.PiecewiseLinearHeatCurve
    zone_2: _heat_curve_pb2.PiecewiseLinearHeatCurve

    def __init__(self, zone_1: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearHeatCurve, _Mapping]]=..., zone_2: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearHeatCurve, _Mapping]]=...) -> None:
        ...

class State(_message.Message):
    __slots__ = ('time', 'deprecated_target_indoor_heat', 'target_hot_water_temperature', 'current_hot_water_temperature', 'heat_pump_id', 'current_outdoor_temperature', 'deprecated_current_indoor_temperature', 'deprecated_linux_build_id', 'led_pattern', 'errors', 'away_mode_remaining_time', 'ccv_time', 'versions', 'manual_mode_enabled', 'operating_status', 'heat_curves', 'heat_curve_deltas', 'hot_water_boost', 'error_metadata', 'zone_setpoints_heating', 'zone_temperatures', 'zone_setpoints_cooling', 'cool_curves', 'cool_curve_deltas', 'deprecated_pump_mode_state', 'num_zones', 'thermostats', 'current_pump_mode_state', 'allowed_pump_mode_state', 'night_mode_enabled', 'signature_element', 'hot_water', 'configured_pump_modes', 'aws_iot_received_time', 'features', 'time_zone', 'away_mode_enabled', 'scheduler', 'pump_active_state', 'inline_heater_active', 'power', 'force_heating', 'power_preference', 'heat_pump_control_type', 'outdoor_unit_defrost_enabled', 'dhcp_state', 'health_status', 'cm_id', 'current_hot_water_capacity', 'heat_curve_offsets', 'cool_curve_offsets', 'hp_can_run_anti_legionella', 'facility_id', 'target_dhw_capacity', 'dhw_target_capacity_range_min', 'dhw_target_capacity_range_max')
    TIME_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_TARGET_INDOOR_HEAT_FIELD_NUMBER: _ClassVar[int]
    TARGET_HOT_WATER_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    CURRENT_HOT_WATER_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    HEAT_PUMP_ID_FIELD_NUMBER: _ClassVar[int]
    CURRENT_OUTDOOR_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_CURRENT_INDOOR_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_LINUX_BUILD_ID_FIELD_NUMBER: _ClassVar[int]
    LED_PATTERN_FIELD_NUMBER: _ClassVar[int]
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    AWAY_MODE_REMAINING_TIME_FIELD_NUMBER: _ClassVar[int]
    CCV_TIME_FIELD_NUMBER: _ClassVar[int]
    VERSIONS_FIELD_NUMBER: _ClassVar[int]
    MANUAL_MODE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    OPERATING_STATUS_FIELD_NUMBER: _ClassVar[int]
    HEAT_CURVES_FIELD_NUMBER: _ClassVar[int]
    HEAT_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    HOT_WATER_BOOST_FIELD_NUMBER: _ClassVar[int]
    ERROR_METADATA_FIELD_NUMBER: _ClassVar[int]
    ZONE_SETPOINTS_HEATING_FIELD_NUMBER: _ClassVar[int]
    ZONE_TEMPERATURES_FIELD_NUMBER: _ClassVar[int]
    ZONE_SETPOINTS_COOLING_FIELD_NUMBER: _ClassVar[int]
    COOL_CURVES_FIELD_NUMBER: _ClassVar[int]
    COOL_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_PUMP_MODE_STATE_FIELD_NUMBER: _ClassVar[int]
    NUM_ZONES_FIELD_NUMBER: _ClassVar[int]
    THERMOSTATS_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PUMP_MODE_STATE_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_PUMP_MODE_STATE_FIELD_NUMBER: _ClassVar[int]
    NIGHT_MODE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_ELEMENT_FIELD_NUMBER: _ClassVar[int]
    HOT_WATER_FIELD_NUMBER: _ClassVar[int]
    CONFIGURED_PUMP_MODES_FIELD_NUMBER: _ClassVar[int]
    AWS_IOT_RECEIVED_TIME_FIELD_NUMBER: _ClassVar[int]
    FEATURES_FIELD_NUMBER: _ClassVar[int]
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    AWAY_MODE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    SCHEDULER_FIELD_NUMBER: _ClassVar[int]
    PUMP_ACTIVE_STATE_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    POWER_FIELD_NUMBER: _ClassVar[int]
    FORCE_HEATING_FIELD_NUMBER: _ClassVar[int]
    POWER_PREFERENCE_FIELD_NUMBER: _ClassVar[int]
    HEAT_PUMP_CONTROL_TYPE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_DEFROST_ENABLED_FIELD_NUMBER: _ClassVar[int]
    DHCP_STATE_FIELD_NUMBER: _ClassVar[int]
    HEALTH_STATUS_FIELD_NUMBER: _ClassVar[int]
    CM_ID_FIELD_NUMBER: _ClassVar[int]
    CURRENT_HOT_WATER_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    HEAT_CURVE_OFFSETS_FIELD_NUMBER: _ClassVar[int]
    COOL_CURVE_OFFSETS_FIELD_NUMBER: _ClassVar[int]
    HP_CAN_RUN_ANTI_LEGIONELLA_FIELD_NUMBER: _ClassVar[int]
    FACILITY_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_DHW_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    DHW_TARGET_CAPACITY_RANGE_MIN_FIELD_NUMBER: _ClassVar[int]
    DHW_TARGET_CAPACITY_RANGE_MAX_FIELD_NUMBER: _ClassVar[int]
    time: _timestamp_pb2.Timestamp
    deprecated_target_indoor_heat: _heat_pb2.Heat
    target_hot_water_temperature: float
    current_hot_water_temperature: float
    heat_pump_id: _uuid_pb2.Uuid
    current_outdoor_temperature: float
    deprecated_current_indoor_temperature: float
    deprecated_linux_build_id: str
    led_pattern: _led_pattern_pb2.LedPattern
    errors: _containers.RepeatedCompositeFieldContainer[_error_pb2.Error]
    away_mode_remaining_time: _duration_pb2.Duration
    ccv_time: _timestamp_pb2.Timestamp
    versions: _versions_pb2.SoftwareVersions
    manual_mode_enabled: bool
    operating_status: OperatingStatus
    heat_curves: HeatCurves
    heat_curve_deltas: _set_heat_curve_deltas_pb2.HeatCurveDeltas
    hot_water_boost: DhwBoost
    error_metadata: ErrorMetadata
    zone_setpoints_heating: _set_zone_setpoints_pb2.ZoneTemperatures
    zone_temperatures: _set_zone_setpoints_pb2.ZoneTemperatures
    zone_setpoints_cooling: _set_zone_setpoints_pb2.ZoneTemperatures
    cool_curves: CoolCurves
    cool_curve_deltas: _set_cool_curve_deltas_pb2.CoolCurveDeltas
    deprecated_pump_mode_state: PumpModeState
    num_zones: int
    thermostats: _containers.RepeatedCompositeFieldContainer[Thermostat]
    current_pump_mode_state: ZonePumpModeState
    allowed_pump_mode_state: PumpModeState
    night_mode_enabled: bool
    signature_element: SignatureElement
    hot_water: HotWater
    configured_pump_modes: PumpModeState
    aws_iot_received_time: _timestamp_pb2.Timestamp
    features: _features_pb2.Features
    time_zone: _time_zone_pb2.TimeZone
    away_mode_enabled: bool
    scheduler: Scheduler
    pump_active_state: PumpActiveState
    inline_heater_active: bool
    power: _power_pb2.PowerState
    force_heating: _force_heating_pb2.ForceHeating
    power_preference: PowerPreference
    heat_pump_control_type: HeatPumpControlType
    outdoor_unit_defrost_enabled: bool
    dhcp_state: DhcpState
    health_status: _health_status_pb2.HealthStatus
    cm_id: str
    current_hot_water_capacity: float
    heat_curve_offsets: ZoneCurveOffsets
    cool_curve_offsets: ZoneCurveOffsets
    hp_can_run_anti_legionella: bool
    facility_id: str
    target_dhw_capacity: float
    dhw_target_capacity_range_min: float
    dhw_target_capacity_range_max: float

    def __init__(self, time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., deprecated_target_indoor_heat: _Optional[_Union[_heat_pb2.Heat, _Mapping]]=..., target_hot_water_temperature: _Optional[float]=..., current_hot_water_temperature: _Optional[float]=..., heat_pump_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., current_outdoor_temperature: _Optional[float]=..., deprecated_current_indoor_temperature: _Optional[float]=..., deprecated_linux_build_id: _Optional[str]=..., led_pattern: _Optional[_Union[_led_pattern_pb2.LedPattern, str]]=..., errors: _Optional[_Iterable[_Union[_error_pb2.Error, _Mapping]]]=..., away_mode_remaining_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]]=..., ccv_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., versions: _Optional[_Union[_versions_pb2.SoftwareVersions, _Mapping]]=..., manual_mode_enabled: bool=..., operating_status: _Optional[_Union[OperatingStatus, str]]=..., heat_curves: _Optional[_Union[HeatCurves, _Mapping]]=..., heat_curve_deltas: _Optional[_Union[_set_heat_curve_deltas_pb2.HeatCurveDeltas, _Mapping]]=..., hot_water_boost: _Optional[_Union[DhwBoost, _Mapping]]=..., error_metadata: _Optional[_Union[ErrorMetadata, _Mapping]]=..., zone_setpoints_heating: _Optional[_Union[_set_zone_setpoints_pb2.ZoneTemperatures, _Mapping]]=..., zone_temperatures: _Optional[_Union[_set_zone_setpoints_pb2.ZoneTemperatures, _Mapping]]=..., zone_setpoints_cooling: _Optional[_Union[_set_zone_setpoints_pb2.ZoneTemperatures, _Mapping]]=..., cool_curves: _Optional[_Union[CoolCurves, _Mapping]]=..., cool_curve_deltas: _Optional[_Union[_set_cool_curve_deltas_pb2.CoolCurveDeltas, _Mapping]]=..., deprecated_pump_mode_state: _Optional[_Union[PumpModeState, str]]=..., num_zones: _Optional[int]=..., thermostats: _Optional[_Iterable[_Union[Thermostat, _Mapping]]]=..., current_pump_mode_state: _Optional[_Union[ZonePumpModeState, _Mapping]]=..., allowed_pump_mode_state: _Optional[_Union[PumpModeState, str]]=..., night_mode_enabled: bool=..., signature_element: _Optional[_Union[SignatureElement, _Mapping]]=..., hot_water: _Optional[_Union[HotWater, _Mapping]]=..., configured_pump_modes: _Optional[_Union[PumpModeState, str]]=..., aws_iot_received_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., features: _Optional[_Union[_features_pb2.Features, _Mapping]]=..., time_zone: _Optional[_Union[_time_zone_pb2.TimeZone, _Mapping]]=..., away_mode_enabled: bool=..., scheduler: _Optional[_Union[Scheduler, _Mapping]]=..., pump_active_state: _Optional[_Union[PumpActiveState, str]]=..., inline_heater_active: bool=..., power: _Optional[_Union[_power_pb2.PowerState, _Mapping]]=..., force_heating: _Optional[_Union[_force_heating_pb2.ForceHeating, _Mapping]]=..., power_preference: _Optional[_Union[PowerPreference, str]]=..., heat_pump_control_type: _Optional[_Union[HeatPumpControlType, str]]=..., outdoor_unit_defrost_enabled: bool=..., dhcp_state: _Optional[_Union[DhcpState, _Mapping]]=..., health_status: _Optional[_Union[_health_status_pb2.HealthStatus, _Mapping]]=..., cm_id: _Optional[str]=..., current_hot_water_capacity: _Optional[float]=..., heat_curve_offsets: _Optional[_Union[ZoneCurveOffsets, _Mapping]]=..., cool_curve_offsets: _Optional[_Union[ZoneCurveOffsets, _Mapping]]=..., hp_can_run_anti_legionella: bool=..., facility_id: _Optional[str]=..., target_dhw_capacity: _Optional[float]=..., dhw_target_capacity_range_min: _Optional[float]=..., dhw_target_capacity_range_max: _Optional[float]=...) -> None:
        ...