from . import heat_curve_pb2 as _heat_curve_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class OutdoorUnitSize(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OUTDOOR_UNIT_SIZE_UNSPECIFIED: _ClassVar[OutdoorUnitSize]
    OUTDOOR_UNIT_SIZE_AIRA_6KW: _ClassVar[OutdoorUnitSize]
    OUTDOOR_UNIT_SIZE_AIRA_8KW: _ClassVar[OutdoorUnitSize]
    OUTDOOR_UNIT_SIZE_AIRA_12KW: _ClassVar[OutdoorUnitSize]
OUTDOOR_UNIT_SIZE_UNSPECIFIED: OutdoorUnitSize
OUTDOOR_UNIT_SIZE_AIRA_6KW: OutdoorUnitSize
OUTDOOR_UNIT_SIZE_AIRA_8KW: OutdoorUnitSize
OUTDOOR_UNIT_SIZE_AIRA_12KW: OutdoorUnitSize

class CcvConfig(_message.Message):
    __slots__ = ('sensor_sources', 'compressor_settings', 'heating_system', 'dhw_system', 'away_mode', 'heating_cooling', 'outdoor_unit_size', 'pump_speed_settings', 'alarm_thresholds', 'electricity_meter', 'inline_heater', 'night_mode', 'flow_meters', 'energy_balance_kick')
    SENSOR_SOURCES_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    HEATING_SYSTEM_FIELD_NUMBER: _ClassVar[int]
    DHW_SYSTEM_FIELD_NUMBER: _ClassVar[int]
    AWAY_MODE_FIELD_NUMBER: _ClassVar[int]
    HEATING_COOLING_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_SIZE_FIELD_NUMBER: _ClassVar[int]
    PUMP_SPEED_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    ALARM_THRESHOLDS_FIELD_NUMBER: _ClassVar[int]
    ELECTRICITY_METER_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_FIELD_NUMBER: _ClassVar[int]
    NIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    FLOW_METERS_FIELD_NUMBER: _ClassVar[int]
    ENERGY_BALANCE_KICK_FIELD_NUMBER: _ClassVar[int]
    sensor_sources: SensorSources
    compressor_settings: CompressorSettings
    heating_system: HeatingSystem
    dhw_system: DhwSystem
    away_mode: AwayMode
    heating_cooling: HeatingCooling
    outdoor_unit_size: OutdoorUnitSize
    pump_speed_settings: PumpSpeedSettings
    alarm_thresholds: AlarmThresholds
    electricity_meter: ElectricityMeter
    inline_heater: InlineHeater
    night_mode: NightMode
    flow_meters: FlowMeters
    energy_balance_kick: EnergyBalanceKick

    def __init__(self, sensor_sources: _Optional[_Union[SensorSources, _Mapping]]=..., compressor_settings: _Optional[_Union[CompressorSettings, _Mapping]]=..., heating_system: _Optional[_Union[HeatingSystem, _Mapping]]=..., dhw_system: _Optional[_Union[DhwSystem, _Mapping]]=..., away_mode: _Optional[_Union[AwayMode, _Mapping]]=..., heating_cooling: _Optional[_Union[HeatingCooling, _Mapping]]=..., outdoor_unit_size: _Optional[_Union[OutdoorUnitSize, str]]=..., pump_speed_settings: _Optional[_Union[PumpSpeedSettings, _Mapping]]=..., alarm_thresholds: _Optional[_Union[AlarmThresholds, _Mapping]]=..., electricity_meter: _Optional[_Union[ElectricityMeter, _Mapping]]=..., inline_heater: _Optional[_Union[InlineHeater, _Mapping]]=..., night_mode: _Optional[_Union[NightMode, _Mapping]]=..., flow_meters: _Optional[_Union[FlowMeters, _Mapping]]=..., energy_balance_kick: _Optional[_Union[EnergyBalanceKick, _Mapping]]=...) -> None:
        ...

class EnergyBalanceKick(_message.Message):
    __slots__ = ('time_between_kicks', 'kick_temperature_up', 'kick_temperature_down')
    TIME_BETWEEN_KICKS_FIELD_NUMBER: _ClassVar[int]
    KICK_TEMPERATURE_UP_FIELD_NUMBER: _ClassVar[int]
    KICK_TEMPERATURE_DOWN_FIELD_NUMBER: _ClassVar[int]
    time_between_kicks: int
    kick_temperature_up: float
    kick_temperature_down: float

    def __init__(self, time_between_kicks: _Optional[int]=..., kick_temperature_up: _Optional[float]=..., kick_temperature_down: _Optional[float]=...) -> None:
        ...

class FlowMeters(_message.Message):
    __slots__ = ('meter_1_type', 'meter_2_type')

    class FlowMeterType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FLOW_METER_TYPE_UNSPECIFIED: _ClassVar[FlowMeters.FlowMeterType]
        FLOW_METER_TYPE_NOT_CONNECTED: _ClassVar[FlowMeters.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN20_BRONZE: _ClassVar[FlowMeters.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN25_BRONZE: _ClassVar[FlowMeters.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN20_PLASTIC: _ClassVar[FlowMeters.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN25_PLASTIC: _ClassVar[FlowMeters.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN10_PLASTIC: _ClassVar[FlowMeters.FlowMeterType]
    FLOW_METER_TYPE_UNSPECIFIED: FlowMeters.FlowMeterType
    FLOW_METER_TYPE_NOT_CONNECTED: FlowMeters.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN20_BRONZE: FlowMeters.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN25_BRONZE: FlowMeters.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN20_PLASTIC: FlowMeters.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN25_PLASTIC: FlowMeters.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN10_PLASTIC: FlowMeters.FlowMeterType
    METER_1_TYPE_FIELD_NUMBER: _ClassVar[int]
    METER_2_TYPE_FIELD_NUMBER: _ClassVar[int]
    meter_1_type: FlowMeters.FlowMeterType
    meter_2_type: FlowMeters.FlowMeterType

    def __init__(self, meter_1_type: _Optional[_Union[FlowMeters.FlowMeterType, str]]=..., meter_2_type: _Optional[_Union[FlowMeters.FlowMeterType, str]]=...) -> None:
        ...

class NightMode(_message.Message):
    __slots__ = ('enabled',)
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    enabled: bool

    def __init__(self, enabled: bool=...) -> None:
        ...

class InlineHeater(_message.Message):
    __slots__ = ('step_1', 'step_2', 'step_3')

    class InlineHeaterUsage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        INLINE_HEATER_USAGE_UNSPECIFIED: _ClassVar[InlineHeater.InlineHeaterUsage]
        INLINE_HEATER_USAGE_DISABLED: _ClassVar[InlineHeater.InlineHeaterUsage]
        INLINE_HEATER_USAGE_BACKUP: _ClassVar[InlineHeater.InlineHeaterUsage]
        INLINE_HEATER_USAGE_NORMAL: _ClassVar[InlineHeater.InlineHeaterUsage]
    INLINE_HEATER_USAGE_UNSPECIFIED: InlineHeater.InlineHeaterUsage
    INLINE_HEATER_USAGE_DISABLED: InlineHeater.InlineHeaterUsage
    INLINE_HEATER_USAGE_BACKUP: InlineHeater.InlineHeaterUsage
    INLINE_HEATER_USAGE_NORMAL: InlineHeater.InlineHeaterUsage
    STEP_1_FIELD_NUMBER: _ClassVar[int]
    STEP_2_FIELD_NUMBER: _ClassVar[int]
    STEP_3_FIELD_NUMBER: _ClassVar[int]
    step_1: InlineHeater.InlineHeaterUsage
    step_2: InlineHeater.InlineHeaterUsage
    step_3: InlineHeater.InlineHeaterUsage

    def __init__(self, step_1: _Optional[_Union[InlineHeater.InlineHeaterUsage, str]]=..., step_2: _Optional[_Union[InlineHeater.InlineHeaterUsage, str]]=..., step_3: _Optional[_Union[InlineHeater.InlineHeaterUsage, str]]=...) -> None:
        ...

class ElectricityMeter(_message.Message):
    __slots__ = ('type',)

    class ElectricityMeterType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ELECTRICITY_METER_TYPE_UNSPECIFIED: _ClassVar[ElectricityMeter.ElectricityMeterType]
        ELECTRICITY_METER_TYPE_NONE: _ClassVar[ElectricityMeter.ElectricityMeterType]
        ELECTRICITY_METER_TYPE_ET340: _ClassVar[ElectricityMeter.ElectricityMeterType]
        ELECTRICITY_METER_TYPE_ET112: _ClassVar[ElectricityMeter.ElectricityMeterType]
    ELECTRICITY_METER_TYPE_UNSPECIFIED: ElectricityMeter.ElectricityMeterType
    ELECTRICITY_METER_TYPE_NONE: ElectricityMeter.ElectricityMeterType
    ELECTRICITY_METER_TYPE_ET340: ElectricityMeter.ElectricityMeterType
    ELECTRICITY_METER_TYPE_ET112: ElectricityMeter.ElectricityMeterType
    TYPE_FIELD_NUMBER: _ClassVar[int]
    type: ElectricityMeter.ElectricityMeterType

    def __init__(self, type: _Optional[_Union[ElectricityMeter.ElectricityMeterType, str]]=...) -> None:
        ...

class AlarmThresholds(_message.Message):
    __slots__ = ('flow_level_1_low_12kw', 'flow_level_1_low_8kw', 'flow_level_1_low_6kw')
    FLOW_LEVEL_1_LOW_12KW_FIELD_NUMBER: _ClassVar[int]
    FLOW_LEVEL_1_LOW_8KW_FIELD_NUMBER: _ClassVar[int]
    FLOW_LEVEL_1_LOW_6KW_FIELD_NUMBER: _ClassVar[int]
    flow_level_1_low_12kw: float
    flow_level_1_low_8kw: float
    flow_level_1_low_6kw: float

    def __init__(self, flow_level_1_low_12kw: _Optional[float]=..., flow_level_1_low_8kw: _Optional[float]=..., flow_level_1_low_6kw: _Optional[float]=...) -> None:
        ...

class PumpSpeedSettings(_message.Message):
    __slots__ = ('heating', 'cooling', 'defrost', 'minimum', 'legionella', 'dhw')
    HEATING_FIELD_NUMBER: _ClassVar[int]
    COOLING_FIELD_NUMBER: _ClassVar[int]
    DEFROST_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_FIELD_NUMBER: _ClassVar[int]
    LEGIONELLA_FIELD_NUMBER: _ClassVar[int]
    DHW_FIELD_NUMBER: _ClassVar[int]
    heating: int
    cooling: int
    defrost: int
    minimum: int
    legionella: int
    dhw: int

    def __init__(self, heating: _Optional[int]=..., cooling: _Optional[int]=..., defrost: _Optional[int]=..., minimum: _Optional[int]=..., legionella: _Optional[int]=..., dhw: _Optional[int]=...) -> None:
        ...

class HeatingCooling(_message.Message):
    __slots__ = ('num_zones', 'ambient_temperature_to_enable_heating_mode', 'ambient_temperature_to_enable_cooling_mode', 'minimum_time_heating_cooling_switch', 'supply_temperature_too_high_alarm_temp_diff', 'supply_temperature_too_high_alarm_delay', 'settings_zone_1', 'settings_zone_2', 'ambient_temperature_to_allow_inline_heater')
    NUM_ZONES_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMPERATURE_TO_ENABLE_HEATING_MODE_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMPERATURE_TO_ENABLE_COOLING_MODE_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_TIME_HEATING_COOLING_SWITCH_FIELD_NUMBER: _ClassVar[int]
    SUPPLY_TEMPERATURE_TOO_HIGH_ALARM_TEMP_DIFF_FIELD_NUMBER: _ClassVar[int]
    SUPPLY_TEMPERATURE_TOO_HIGH_ALARM_DELAY_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMPERATURE_TO_ALLOW_INLINE_HEATER_FIELD_NUMBER: _ClassVar[int]
    num_zones: int
    ambient_temperature_to_enable_heating_mode: float
    ambient_temperature_to_enable_cooling_mode: float
    minimum_time_heating_cooling_switch: int
    supply_temperature_too_high_alarm_temp_diff: float
    supply_temperature_too_high_alarm_delay: int
    settings_zone_1: ZoneSettings
    settings_zone_2: ZoneSettings
    ambient_temperature_to_allow_inline_heater: float

    def __init__(self, num_zones: _Optional[int]=..., ambient_temperature_to_enable_heating_mode: _Optional[float]=..., ambient_temperature_to_enable_cooling_mode: _Optional[float]=..., minimum_time_heating_cooling_switch: _Optional[int]=..., supply_temperature_too_high_alarm_temp_diff: _Optional[float]=..., supply_temperature_too_high_alarm_delay: _Optional[int]=..., settings_zone_1: _Optional[_Union[ZoneSettings, _Mapping]]=..., settings_zone_2: _Optional[_Union[ZoneSettings, _Mapping]]=..., ambient_temperature_to_allow_inline_heater: _Optional[float]=...) -> None:
        ...

class AwayMode(_message.Message):
    __slots__ = ('dhw_tank_temperature_change', 'room_temperature_change')
    DHW_TANK_TEMPERATURE_CHANGE_FIELD_NUMBER: _ClassVar[int]
    ROOM_TEMPERATURE_CHANGE_FIELD_NUMBER: _ClassVar[int]
    dhw_tank_temperature_change: float
    room_temperature_change: float

    def __init__(self, dhw_tank_temperature_change: _Optional[float]=..., room_temperature_change: _Optional[float]=...) -> None:
        ...

class ZoneSettings(_message.Message):
    __slots__ = ('deprecated_control_enabled', 'heating', 'cooling', 'room_pi_regulator', 'deprecated_mixing_valve_pi_regulator', 'mixing_valve')
    DEPRECATED_CONTROL_ENABLED_FIELD_NUMBER: _ClassVar[int]
    HEATING_FIELD_NUMBER: _ClassVar[int]
    COOLING_FIELD_NUMBER: _ClassVar[int]
    ROOM_PI_REGULATOR_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_MIXING_VALVE_PI_REGULATOR_FIELD_NUMBER: _ClassVar[int]
    MIXING_VALVE_FIELD_NUMBER: _ClassVar[int]
    deprecated_control_enabled: bool
    heating: ZoneHeatingSettings
    cooling: ZoneCoolingSettings
    room_pi_regulator: PiRegulator
    deprecated_mixing_valve_pi_regulator: PiRegulator
    mixing_valve: ZoneMixingValve

    def __init__(self, deprecated_control_enabled: bool=..., heating: _Optional[_Union[ZoneHeatingSettings, _Mapping]]=..., cooling: _Optional[_Union[ZoneCoolingSettings, _Mapping]]=..., room_pi_regulator: _Optional[_Union[PiRegulator, _Mapping]]=..., deprecated_mixing_valve_pi_regulator: _Optional[_Union[PiRegulator, _Mapping]]=..., mixing_valve: _Optional[_Union[ZoneMixingValve, _Mapping]]=...) -> None:
        ...

class ZoneCoolingSettings(_message.Message):
    __slots__ = ('enabled', 'room_setpoint', 'minimum_supply_setpoint', 'maximum_supply_setpoint', 'cool_curve')
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    ROOM_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_SUPPLY_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_SUPPLY_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    COOL_CURVE_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    room_setpoint: float
    minimum_supply_setpoint: float
    maximum_supply_setpoint: float
    cool_curve: _heat_curve_pb2.PiecewiseLinearCoolCurve

    def __init__(self, enabled: bool=..., room_setpoint: _Optional[float]=..., minimum_supply_setpoint: _Optional[float]=..., maximum_supply_setpoint: _Optional[float]=..., cool_curve: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearCoolCurve, _Mapping]]=...) -> None:
        ...

class ZoneHeatingSettings(_message.Message):
    __slots__ = ('enabled', 'room_setpoint', 'minimum_supply_setpoint', 'maximum_supply_setpoint', 'heat_curve')
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    ROOM_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_SUPPLY_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_SUPPLY_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    HEAT_CURVE_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    room_setpoint: float
    minimum_supply_setpoint: float
    maximum_supply_setpoint: float
    heat_curve: _heat_curve_pb2.PiecewiseLinearHeatCurve

    def __init__(self, enabled: bool=..., room_setpoint: _Optional[float]=..., minimum_supply_setpoint: _Optional[float]=..., maximum_supply_setpoint: _Optional[float]=..., heat_curve: _Optional[_Union[_heat_curve_pb2.PiecewiseLinearHeatCurve, _Mapping]]=...) -> None:
        ...

class ZoneMixingValve(_message.Message):
    __slots__ = ('regulation_period_time', 'end_to_end_running_time', 'minimum_relay_output_pulse_length', 'control_enabled', 'pi_regulator')
    REGULATION_PERIOD_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TO_END_RUNNING_TIME_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_RELAY_OUTPUT_PULSE_LENGTH_FIELD_NUMBER: _ClassVar[int]
    CONTROL_ENABLED_FIELD_NUMBER: _ClassVar[int]
    PI_REGULATOR_FIELD_NUMBER: _ClassVar[int]
    regulation_period_time: int
    end_to_end_running_time: int
    minimum_relay_output_pulse_length: int
    control_enabled: bool
    pi_regulator: PiRegulator

    def __init__(self, regulation_period_time: _Optional[int]=..., end_to_end_running_time: _Optional[int]=..., minimum_relay_output_pulse_length: _Optional[int]=..., control_enabled: bool=..., pi_regulator: _Optional[_Union[PiRegulator, _Mapping]]=...) -> None:
        ...

class DhwSystem(_message.Message):
    __slots__ = ('enabled', 'dhw_setpoint', 'dhw_setpoint_diff', 'boost', 'tank_temperature_night_change', 'compressor_speed_dhw_mode', 'maximum_setpoint_temperature', 'unacknowledged_alarm_temperature_change', 'legionella_settings')
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    DHW_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    DHW_SETPOINT_DIFF_FIELD_NUMBER: _ClassVar[int]
    BOOST_FIELD_NUMBER: _ClassVar[int]
    TANK_TEMPERATURE_NIGHT_CHANGE_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_SPEED_DHW_MODE_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_SETPOINT_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    UNACKNOWLEDGED_ALARM_TEMPERATURE_CHANGE_FIELD_NUMBER: _ClassVar[int]
    LEGIONELLA_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    dhw_setpoint: float
    dhw_setpoint_diff: float
    boost: DomesticHotWaterBoost
    tank_temperature_night_change: float
    compressor_speed_dhw_mode: int
    maximum_setpoint_temperature: float
    unacknowledged_alarm_temperature_change: float
    legionella_settings: LegionellaSettings

    def __init__(self, enabled: bool=..., dhw_setpoint: _Optional[float]=..., dhw_setpoint_diff: _Optional[float]=..., boost: _Optional[_Union[DomesticHotWaterBoost, _Mapping]]=..., tank_temperature_night_change: _Optional[float]=..., compressor_speed_dhw_mode: _Optional[int]=..., maximum_setpoint_temperature: _Optional[float]=..., unacknowledged_alarm_temperature_change: _Optional[float]=..., legionella_settings: _Optional[_Union[LegionellaSettings, _Mapping]]=...) -> None:
        ...

class LegionellaSettings(_message.Message):
    __slots__ = ('enabled', 'interval_time_start', 'interval_time_stop', 'maximum_duration', 'target_temperature', 'interval_days')
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_TIME_START_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_TIME_STOP_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_DURATION_FIELD_NUMBER: _ClassVar[int]
    TARGET_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_DAYS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    interval_time_start: int
    interval_time_stop: int
    maximum_duration: int
    target_temperature: float
    interval_days: int

    def __init__(self, enabled: bool=..., interval_time_start: _Optional[int]=..., interval_time_stop: _Optional[int]=..., maximum_duration: _Optional[int]=..., target_temperature: _Optional[float]=..., interval_days: _Optional[int]=...) -> None:
        ...

class HeatingSystem(_message.Message):
    __slots__ = ('heating_time', 'dhw_time', 'minimum_inline_heater_cooling_time_before_compressor_stop', 'heat_balance_a0', 'heat_balance_a2', 'cooling_time', 'cool_balance_k0', 'compressor_speed_pi_regulator')
    HEATING_TIME_FIELD_NUMBER: _ClassVar[int]
    DHW_TIME_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_INLINE_HEATER_COOLING_TIME_BEFORE_COMPRESSOR_STOP_FIELD_NUMBER: _ClassVar[int]
    HEAT_BALANCE_A0_FIELD_NUMBER: _ClassVar[int]
    HEAT_BALANCE_A2_FIELD_NUMBER: _ClassVar[int]
    COOLING_TIME_FIELD_NUMBER: _ClassVar[int]
    COOL_BALANCE_K0_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_SPEED_PI_REGULATOR_FIELD_NUMBER: _ClassVar[int]
    heating_time: int
    dhw_time: int
    minimum_inline_heater_cooling_time_before_compressor_stop: int
    heat_balance_a0: int
    heat_balance_a2: int
    cooling_time: int
    cool_balance_k0: int
    compressor_speed_pi_regulator: PiRegulator

    def __init__(self, heating_time: _Optional[int]=..., dhw_time: _Optional[int]=..., minimum_inline_heater_cooling_time_before_compressor_stop: _Optional[int]=..., heat_balance_a0: _Optional[int]=..., heat_balance_a2: _Optional[int]=..., cooling_time: _Optional[int]=..., cool_balance_k0: _Optional[int]=..., compressor_speed_pi_regulator: _Optional[_Union[PiRegulator, _Mapping]]=...) -> None:
        ...

class PiRegulator(_message.Message):
    __slots__ = ('p_factor', 'i_factor')
    P_FACTOR_FIELD_NUMBER: _ClassVar[int]
    I_FACTOR_FIELD_NUMBER: _ClassVar[int]
    p_factor: float
    i_factor: float

    def __init__(self, p_factor: _Optional[float]=..., i_factor: _Optional[float]=...) -> None:
        ...

class DomesticHotWaterBoost(_message.Message):
    __slots__ = ('deprecated_remaining_boost_time', 'tank_temp_boost_change')
    DEPRECATED_REMAINING_BOOST_TIME_FIELD_NUMBER: _ClassVar[int]
    TANK_TEMP_BOOST_CHANGE_FIELD_NUMBER: _ClassVar[int]
    deprecated_remaining_boost_time: int
    tank_temp_boost_change: float

    def __init__(self, deprecated_remaining_boost_time: _Optional[int]=..., tank_temp_boost_change: _Optional[float]=...) -> None:
        ...

class CompressorSettings(_message.Message):
    __slots__ = ('deprecated_speed_level', 'deprecated_working_mode', 'minimum_time_start_start_cycle', 'minimum_time_stop_start_cycle', 'p0_compressor_prerun_time', 'dhw_diverting_valve_prerun_time', 'p0_compressor_afterrun_time', 'diverting_valve_afterrun_time', 'p0_autostart_temperature', 'maximum_outlet_temperature', 'minimum_outlet_temperature', 'maximum_inlet_temperature', 'minimum_inlet_temperature', 'minimum_inner_coil_temperature', 'deprecated_compressor_limit_time', 'compressor_inner_coil_block_time', 'compressor_limit_time')
    DEPRECATED_SPEED_LEVEL_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_WORKING_MODE_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_TIME_START_START_CYCLE_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_TIME_STOP_START_CYCLE_FIELD_NUMBER: _ClassVar[int]
    P0_COMPRESSOR_PRERUN_TIME_FIELD_NUMBER: _ClassVar[int]
    DHW_DIVERTING_VALVE_PRERUN_TIME_FIELD_NUMBER: _ClassVar[int]
    P0_COMPRESSOR_AFTERRUN_TIME_FIELD_NUMBER: _ClassVar[int]
    DIVERTING_VALVE_AFTERRUN_TIME_FIELD_NUMBER: _ClassVar[int]
    P0_AUTOSTART_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_OUTLET_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_OUTLET_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_INLET_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_INLET_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_INNER_COIL_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_COMPRESSOR_LIMIT_TIME_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_INNER_COIL_BLOCK_TIME_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_LIMIT_TIME_FIELD_NUMBER: _ClassVar[int]
    deprecated_speed_level: int
    deprecated_working_mode: int
    minimum_time_start_start_cycle: int
    minimum_time_stop_start_cycle: int
    p0_compressor_prerun_time: int
    dhw_diverting_valve_prerun_time: int
    p0_compressor_afterrun_time: int
    diverting_valve_afterrun_time: int
    p0_autostart_temperature: float
    maximum_outlet_temperature: float
    minimum_outlet_temperature: float
    maximum_inlet_temperature: float
    minimum_inlet_temperature: float
    minimum_inner_coil_temperature: float
    deprecated_compressor_limit_time: int
    compressor_inner_coil_block_time: int
    compressor_limit_time: float

    def __init__(self, deprecated_speed_level: _Optional[int]=..., deprecated_working_mode: _Optional[int]=..., minimum_time_start_start_cycle: _Optional[int]=..., minimum_time_stop_start_cycle: _Optional[int]=..., p0_compressor_prerun_time: _Optional[int]=..., dhw_diverting_valve_prerun_time: _Optional[int]=..., p0_compressor_afterrun_time: _Optional[int]=..., diverting_valve_afterrun_time: _Optional[int]=..., p0_autostart_temperature: _Optional[float]=..., maximum_outlet_temperature: _Optional[float]=..., minimum_outlet_temperature: _Optional[float]=..., maximum_inlet_temperature: _Optional[float]=..., minimum_inlet_temperature: _Optional[float]=..., minimum_inner_coil_temperature: _Optional[float]=..., deprecated_compressor_limit_time: _Optional[int]=..., compressor_inner_coil_block_time: _Optional[int]=..., compressor_limit_time: _Optional[float]=...) -> None:
        ...

class SensorSources(_message.Message):
    __slots__ = ('outdoor_unit_ambient_temperature_source', 'outdoor_unit_supply_temperature_source', 'outdoor_unit_return_temperature_source', 'outdoor_unit_inner_coil_temperature_source', 'indoor_unit_dhw_tank_temperature_source', 'indoor_unit_supply_temperature_source', 'indoor_unit_supply_temperature_zone_1_source', 'indoor_unit_supply_temperature_zone_2_source', 'indoor_unit_room_temperature_zone_1_source', 'indoor_unit_room_temperature_zone_2_source')
    OUTDOOR_UNIT_AMBIENT_TEMPERATURE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_SUPPLY_TEMPERATURE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_RETURN_TEMPERATURE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_INNER_COIL_TEMPERATURE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_DHW_TANK_TEMPERATURE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_SUPPLY_TEMPERATURE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_SUPPLY_TEMPERATURE_ZONE_1_SOURCE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_SUPPLY_TEMPERATURE_ZONE_2_SOURCE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_ROOM_TEMPERATURE_ZONE_1_SOURCE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_ROOM_TEMPERATURE_ZONE_2_SOURCE_FIELD_NUMBER: _ClassVar[int]
    outdoor_unit_ambient_temperature_source: int
    outdoor_unit_supply_temperature_source: int
    outdoor_unit_return_temperature_source: int
    outdoor_unit_inner_coil_temperature_source: int
    indoor_unit_dhw_tank_temperature_source: int
    indoor_unit_supply_temperature_source: int
    indoor_unit_supply_temperature_zone_1_source: int
    indoor_unit_supply_temperature_zone_2_source: int
    indoor_unit_room_temperature_zone_1_source: int
    indoor_unit_room_temperature_zone_2_source: int

    def __init__(self, outdoor_unit_ambient_temperature_source: _Optional[int]=..., outdoor_unit_supply_temperature_source: _Optional[int]=..., outdoor_unit_return_temperature_source: _Optional[int]=..., outdoor_unit_inner_coil_temperature_source: _Optional[int]=..., indoor_unit_dhw_tank_temperature_source: _Optional[int]=..., indoor_unit_supply_temperature_source: _Optional[int]=..., indoor_unit_supply_temperature_zone_1_source: _Optional[int]=..., indoor_unit_supply_temperature_zone_2_source: _Optional[int]=..., indoor_unit_room_temperature_zone_1_source: _Optional[int]=..., indoor_unit_room_temperature_zone_2_source: _Optional[int]=...) -> None:
        ...