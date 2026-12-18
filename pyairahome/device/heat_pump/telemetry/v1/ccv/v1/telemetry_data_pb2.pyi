from .....state.v1 import state_pb2 as _state_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class UnitCode(_message.Message):
    __slots__ = ('order_number', 'running_number', 'article_number', 'revision')
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    RUNNING_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ARTICLE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    order_number: str
    running_number: str
    article_number: str
    revision: str

    def __init__(self, order_number: _Optional[str]=..., running_number: _Optional[str]=..., article_number: _Optional[str]=..., revision: _Optional[str]=...) -> None:
        ...

class EnergyBalance(_message.Message):
    __slots__ = ('energy_balance',)
    ENERGY_BALANCE_FIELD_NUMBER: _ClassVar[int]
    energy_balance: int

    def __init__(self, energy_balance: _Optional[int]=...) -> None:
        ...

class InlineHeaterStatus(_message.Message):
    __slots__ = ('is_active', 'inline_heater_step_1_active', 'inline_heater_step_2_active', 'inline_heater_step_3_active')
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_STEP_1_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_STEP_2_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_STEP_3_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    is_active: bool
    inline_heater_step_1_active: bool
    inline_heater_step_2_active: bool
    inline_heater_step_3_active: bool

    def __init__(self, is_active: bool=..., inline_heater_step_1_active: bool=..., inline_heater_step_2_active: bool=..., inline_heater_step_3_active: bool=...) -> None:
        ...

class CirculationPumpStatus(_message.Message):
    __slots__ = ('pump_0_active', 'pump_1_active', 'pump_2_active', 'pump_0_speed')
    PUMP_0_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    PUMP_1_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    PUMP_2_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    PUMP_0_SPEED_FIELD_NUMBER: _ClassVar[int]
    pump_0_active: bool
    pump_1_active: bool
    pump_2_active: bool
    pump_0_speed: int

    def __init__(self, pump_0_active: bool=..., pump_1_active: bool=..., pump_2_active: bool=..., pump_0_speed: _Optional[int]=...) -> None:
        ...

class HeatingMode(_message.Message):
    __slots__ = ('deprecated_state', 'ambient_temp_avarage_1h', 'ambient_temp_avarage_3h', 'ambient_temp_avarage_24h', 'pump_mode_state')
    DEPRECATED_STATE_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMP_AVARAGE_1H_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMP_AVARAGE_3H_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMP_AVARAGE_24H_FIELD_NUMBER: _ClassVar[int]
    PUMP_MODE_STATE_FIELD_NUMBER: _ClassVar[int]
    deprecated_state: int
    ambient_temp_avarage_1h: float
    ambient_temp_avarage_3h: float
    ambient_temp_avarage_24h: float
    pump_mode_state: _state_pb2.PumpModeState

    def __init__(self, deprecated_state: _Optional[int]=..., ambient_temp_avarage_1h: _Optional[float]=..., ambient_temp_avarage_3h: _Optional[float]=..., ambient_temp_avarage_24h: _Optional[float]=..., pump_mode_state: _Optional[_Union[_state_pb2.PumpModeState, str]]=...) -> None:
        ...

class EnergyCalculation(_message.Message):
    __slots__ = ('current_electrical_power_w', 'electrical_energy_cum_kwh', 'current_phase_0', 'current_phase_1', 'current_phase_2', 'voltage_phase_0', 'voltage_phase_1', 'voltage_phase_2', 'electrical_energy_cum_wh', 'water_energy_cum_kwh', 'water_energy_cum_wh', 'cop_now', 'current_electrical_power_wi32', 'electrical_energy_cum_kwh_i32', 'electrical_energy_cum_wh_i32', 'water_energy_cum_kwh_i32', 'water_energy_cum_wh_i32')
    CURRENT_ELECTRICAL_POWER_W_FIELD_NUMBER: _ClassVar[int]
    ELECTRICAL_ENERGY_CUM_KWH_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PHASE_0_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PHASE_1_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PHASE_2_FIELD_NUMBER: _ClassVar[int]
    VOLTAGE_PHASE_0_FIELD_NUMBER: _ClassVar[int]
    VOLTAGE_PHASE_1_FIELD_NUMBER: _ClassVar[int]
    VOLTAGE_PHASE_2_FIELD_NUMBER: _ClassVar[int]
    ELECTRICAL_ENERGY_CUM_WH_FIELD_NUMBER: _ClassVar[int]
    WATER_ENERGY_CUM_KWH_FIELD_NUMBER: _ClassVar[int]
    WATER_ENERGY_CUM_WH_FIELD_NUMBER: _ClassVar[int]
    COP_NOW_FIELD_NUMBER: _ClassVar[int]
    CURRENT_ELECTRICAL_POWER_WI32_FIELD_NUMBER: _ClassVar[int]
    ELECTRICAL_ENERGY_CUM_KWH_I32_FIELD_NUMBER: _ClassVar[int]
    ELECTRICAL_ENERGY_CUM_WH_I32_FIELD_NUMBER: _ClassVar[int]
    WATER_ENERGY_CUM_KWH_I32_FIELD_NUMBER: _ClassVar[int]
    WATER_ENERGY_CUM_WH_I32_FIELD_NUMBER: _ClassVar[int]
    current_electrical_power_w: int
    electrical_energy_cum_kwh: int
    current_phase_0: float
    current_phase_1: float
    current_phase_2: float
    voltage_phase_0: float
    voltage_phase_1: float
    voltage_phase_2: float
    electrical_energy_cum_wh: int
    water_energy_cum_kwh: int
    water_energy_cum_wh: int
    cop_now: float
    current_electrical_power_wi32: int
    electrical_energy_cum_kwh_i32: int
    electrical_energy_cum_wh_i32: int
    water_energy_cum_kwh_i32: int
    water_energy_cum_wh_i32: int

    def __init__(self, current_electrical_power_w: _Optional[int]=..., electrical_energy_cum_kwh: _Optional[int]=..., current_phase_0: _Optional[float]=..., current_phase_1: _Optional[float]=..., current_phase_2: _Optional[float]=..., voltage_phase_0: _Optional[float]=..., voltage_phase_1: _Optional[float]=..., voltage_phase_2: _Optional[float]=..., electrical_energy_cum_wh: _Optional[int]=..., water_energy_cum_kwh: _Optional[int]=..., water_energy_cum_wh: _Optional[int]=..., cop_now: _Optional[float]=..., current_electrical_power_wi32: _Optional[int]=..., electrical_energy_cum_kwh_i32: _Optional[int]=..., electrical_energy_cum_wh_i32: _Optional[int]=..., water_energy_cum_kwh_i32: _Optional[int]=..., water_energy_cum_wh_i32: _Optional[int]=...) -> None:
        ...

class MegmetStatus(_message.Message):
    __slots__ = ('requested_state', 'compressor_need_percent_calculated', 'compressor_limit_percent_calculated', 'current_operation_mode', 'ac_input_voltage', 'ac_input_current', 'compressor_frequency_limit', 'compressor_running_speed', 'dc_fan_speed_limit', 'dc_fan_1_running_speed', 'dc_fan_2_running_speed', 'eev_step', 'relay_feedback', 'ambient_temperature', 'evaporator_coil_temperature', 'gas_discharge_temperature', 'gas_return_temperature', 'compressor_code', 'outdoor_unit_dip_switch', 'evaporator_pressure', 'condenser_pressure', 'outdoor_unit_defrosting', 'outdoor_unit_pcb_program_version', 'outdoor_unit_pcb_eeprom_version', 'main_control_board_item_number', 'condensing_temperature', 'evaporating_temperature', 'inlet_water_temperature', 'outlet_water_temperature', 'inner_coil_temperature', 'outdoor_unit_model', 'outdoor_unit_serial_number', 'outdoor_unit_defrost_allowed')
    REQUESTED_STATE_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_NEED_PERCENT_CALCULATED_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_LIMIT_PERCENT_CALCULATED_FIELD_NUMBER: _ClassVar[int]
    CURRENT_OPERATION_MODE_FIELD_NUMBER: _ClassVar[int]
    AC_INPUT_VOLTAGE_FIELD_NUMBER: _ClassVar[int]
    AC_INPUT_CURRENT_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_FREQUENCY_LIMIT_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_RUNNING_SPEED_FIELD_NUMBER: _ClassVar[int]
    DC_FAN_SPEED_LIMIT_FIELD_NUMBER: _ClassVar[int]
    DC_FAN_1_RUNNING_SPEED_FIELD_NUMBER: _ClassVar[int]
    DC_FAN_2_RUNNING_SPEED_FIELD_NUMBER: _ClassVar[int]
    EEV_STEP_FIELD_NUMBER: _ClassVar[int]
    RELAY_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    AMBIENT_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    EVAPORATOR_COIL_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    GAS_DISCHARGE_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    GAS_RETURN_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_CODE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_DIP_SWITCH_FIELD_NUMBER: _ClassVar[int]
    EVAPORATOR_PRESSURE_FIELD_NUMBER: _ClassVar[int]
    CONDENSER_PRESSURE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_DEFROSTING_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_PCB_PROGRAM_VERSION_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_PCB_EEPROM_VERSION_FIELD_NUMBER: _ClassVar[int]
    MAIN_CONTROL_BOARD_ITEM_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CONDENSING_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    EVAPORATING_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    INLET_WATER_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    OUTLET_WATER_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    INNER_COIL_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_MODEL_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_DEFROST_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    requested_state: int
    compressor_need_percent_calculated: int
    compressor_limit_percent_calculated: int
    current_operation_mode: int
    ac_input_voltage: int
    ac_input_current: int
    compressor_frequency_limit: int
    compressor_running_speed: int
    dc_fan_speed_limit: int
    dc_fan_1_running_speed: int
    dc_fan_2_running_speed: int
    eev_step: int
    relay_feedback: int
    ambient_temperature: float
    evaporator_coil_temperature: float
    gas_discharge_temperature: float
    gas_return_temperature: float
    compressor_code: int
    outdoor_unit_dip_switch: int
    evaporator_pressure: float
    condenser_pressure: float
    outdoor_unit_defrosting: bool
    outdoor_unit_pcb_program_version: int
    outdoor_unit_pcb_eeprom_version: int
    main_control_board_item_number: int
    condensing_temperature: float
    evaporating_temperature: float
    inlet_water_temperature: float
    outlet_water_temperature: float
    inner_coil_temperature: float
    outdoor_unit_model: str
    outdoor_unit_serial_number: str
    outdoor_unit_defrost_allowed: bool

    def __init__(self, requested_state: _Optional[int]=..., compressor_need_percent_calculated: _Optional[int]=..., compressor_limit_percent_calculated: _Optional[int]=..., current_operation_mode: _Optional[int]=..., ac_input_voltage: _Optional[int]=..., ac_input_current: _Optional[int]=..., compressor_frequency_limit: _Optional[int]=..., compressor_running_speed: _Optional[int]=..., dc_fan_speed_limit: _Optional[int]=..., dc_fan_1_running_speed: _Optional[int]=..., dc_fan_2_running_speed: _Optional[int]=..., eev_step: _Optional[int]=..., relay_feedback: _Optional[int]=..., ambient_temperature: _Optional[float]=..., evaporator_coil_temperature: _Optional[float]=..., gas_discharge_temperature: _Optional[float]=..., gas_return_temperature: _Optional[float]=..., compressor_code: _Optional[int]=..., outdoor_unit_dip_switch: _Optional[int]=..., evaporator_pressure: _Optional[float]=..., condenser_pressure: _Optional[float]=..., outdoor_unit_defrosting: bool=..., outdoor_unit_pcb_program_version: _Optional[int]=..., outdoor_unit_pcb_eeprom_version: _Optional[int]=..., main_control_board_item_number: _Optional[int]=..., condensing_temperature: _Optional[float]=..., evaporating_temperature: _Optional[float]=..., inlet_water_temperature: _Optional[float]=..., outlet_water_temperature: _Optional[float]=..., inner_coil_temperature: _Optional[float]=..., outdoor_unit_model: _Optional[str]=..., outdoor_unit_serial_number: _Optional[str]=..., outdoor_unit_defrost_allowed: bool=...) -> None:
        ...

class SmartGrid(_message.Message):
    __slots__ = ('state',)

    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATE_UNSPECIFIED: _ClassVar[SmartGrid.State]
        STATE_BLOCKED: _ClassVar[SmartGrid.State]
        STATE_NORMAL: _ClassVar[SmartGrid.State]
        STATE_ENCOURAGED: _ClassVar[SmartGrid.State]
        STATE_ORDERED: _ClassVar[SmartGrid.State]
    STATE_UNSPECIFIED: SmartGrid.State
    STATE_BLOCKED: SmartGrid.State
    STATE_NORMAL: SmartGrid.State
    STATE_ENCOURAGED: SmartGrid.State
    STATE_ORDERED: SmartGrid.State
    STATE_FIELD_NUMBER: _ClassVar[int]
    state: SmartGrid.State

    def __init__(self, state: _Optional[_Union[SmartGrid.State, str]]=...) -> None:
        ...

class ValveStatus(_message.Message):
    __slots__ = ('dhw_heating_cooling_valve', 'mixing_valve_1_opening', 'mixing_valve_2_opening', 'mixing_valve_1_closing', 'mixing_valve_2_closing', 'mixing_valve_1_calculated_position', 'mixing_valve_2_calculated_position')

    class Position(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        POSITION_UNSPECIFIED: _ClassVar[ValveStatus.Position]
        POSITION_DHW: _ClassVar[ValveStatus.Position]
        POSITION_HEATING_COOLING: _ClassVar[ValveStatus.Position]
    POSITION_UNSPECIFIED: ValveStatus.Position
    POSITION_DHW: ValveStatus.Position
    POSITION_HEATING_COOLING: ValveStatus.Position
    DHW_HEATING_COOLING_VALVE_FIELD_NUMBER: _ClassVar[int]
    MIXING_VALVE_1_OPENING_FIELD_NUMBER: _ClassVar[int]
    MIXING_VALVE_2_OPENING_FIELD_NUMBER: _ClassVar[int]
    MIXING_VALVE_1_CLOSING_FIELD_NUMBER: _ClassVar[int]
    MIXING_VALVE_2_CLOSING_FIELD_NUMBER: _ClassVar[int]
    MIXING_VALVE_1_CALCULATED_POSITION_FIELD_NUMBER: _ClassVar[int]
    MIXING_VALVE_2_CALCULATED_POSITION_FIELD_NUMBER: _ClassVar[int]
    dhw_heating_cooling_valve: ValveStatus.Position
    mixing_valve_1_opening: bool
    mixing_valve_2_opening: bool
    mixing_valve_1_closing: bool
    mixing_valve_2_closing: bool
    mixing_valve_1_calculated_position: int
    mixing_valve_2_calculated_position: int

    def __init__(self, dhw_heating_cooling_valve: _Optional[_Union[ValveStatus.Position, str]]=..., mixing_valve_1_opening: bool=..., mixing_valve_2_opening: bool=..., mixing_valve_1_closing: bool=..., mixing_valve_2_closing: bool=..., mixing_valve_1_calculated_position: _Optional[int]=..., mixing_valve_2_calculated_position: _Optional[int]=...) -> None:
        ...

class CalculatedSetpoints(_message.Message):
    __slots__ = ('supply', 'supply_zone_1', 'supply_zone_2', 'temp_room_1', 'temp_room_2')
    SUPPLY_FIELD_NUMBER: _ClassVar[int]
    SUPPLY_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    SUPPLY_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    TEMP_ROOM_1_FIELD_NUMBER: _ClassVar[int]
    TEMP_ROOM_2_FIELD_NUMBER: _ClassVar[int]
    supply: float
    supply_zone_1: float
    supply_zone_2: float
    temp_room_1: float
    temp_room_2: float

    def __init__(self, supply: _Optional[float]=..., supply_zone_1: _Optional[float]=..., supply_zone_2: _Optional[float]=..., temp_room_1: _Optional[float]=..., temp_room_2: _Optional[float]=...) -> None:
        ...

class SensorValues(_message.Message):
    __slots__ = ('outdoor_unit_ambient_temperature', 'outdoor_unit_supply_temperature', 'outdoor_unit_return_temperature', 'outdoor_unit_inner_coil_temperature', 'indoor_unit_dhw_tank_temperature', 'indoor_unit_supply_temperature', 'indoor_unit_supply_temperature_zone_1', 'indoor_unit_supply_temperature_zone_2', 'indoor_unit_room_temperature_zone_1', 'indoor_unit_room_temperature_zone_2', 'flow_meter_1', 'flow_meter_2')
    OUTDOOR_UNIT_AMBIENT_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_SUPPLY_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_RETURN_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_INNER_COIL_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_DHW_TANK_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_SUPPLY_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_SUPPLY_TEMPERATURE_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_SUPPLY_TEMPERATURE_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_ROOM_TEMPERATURE_ZONE_1_FIELD_NUMBER: _ClassVar[int]
    INDOOR_UNIT_ROOM_TEMPERATURE_ZONE_2_FIELD_NUMBER: _ClassVar[int]
    FLOW_METER_1_FIELD_NUMBER: _ClassVar[int]
    FLOW_METER_2_FIELD_NUMBER: _ClassVar[int]
    outdoor_unit_ambient_temperature: float
    outdoor_unit_supply_temperature: float
    outdoor_unit_return_temperature: float
    outdoor_unit_inner_coil_temperature: float
    indoor_unit_dhw_tank_temperature: float
    indoor_unit_supply_temperature: float
    indoor_unit_supply_temperature_zone_1: float
    indoor_unit_supply_temperature_zone_2: float
    indoor_unit_room_temperature_zone_1: float
    indoor_unit_room_temperature_zone_2: float
    flow_meter_1: float
    flow_meter_2: float

    def __init__(self, outdoor_unit_ambient_temperature: _Optional[float]=..., outdoor_unit_supply_temperature: _Optional[float]=..., outdoor_unit_return_temperature: _Optional[float]=..., outdoor_unit_inner_coil_temperature: _Optional[float]=..., indoor_unit_dhw_tank_temperature: _Optional[float]=..., indoor_unit_supply_temperature: _Optional[float]=..., indoor_unit_supply_temperature_zone_1: _Optional[float]=..., indoor_unit_supply_temperature_zone_2: _Optional[float]=..., indoor_unit_room_temperature_zone_1: _Optional[float]=..., indoor_unit_room_temperature_zone_2: _Optional[float]=..., flow_meter_1: _Optional[float]=..., flow_meter_2: _Optional[float]=...) -> None:
        ...