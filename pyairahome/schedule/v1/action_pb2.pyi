from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetHp2Dhw(_message.Message):
    __slots__ = ("mode", "adj_offset", "blocked")
    class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MODE_UNSPECIFIED: _ClassVar[SetHp2Dhw.Mode]
        MODE_ECO: _ClassVar[SetHp2Dhw.Mode]
        MODE_NORMAL: _ClassVar[SetHp2Dhw.Mode]
        MODE_COMFORT: _ClassVar[SetHp2Dhw.Mode]
    MODE_UNSPECIFIED: SetHp2Dhw.Mode
    MODE_ECO: SetHp2Dhw.Mode
    MODE_NORMAL: SetHp2Dhw.Mode
    MODE_COMFORT: SetHp2Dhw.Mode
    MODE_FIELD_NUMBER: _ClassVar[int]
    ADJ_OFFSET_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_FIELD_NUMBER: _ClassVar[int]
    mode: SetHp2Dhw.Mode
    adj_offset: int
    blocked: bool
    def __init__(self, mode: _Optional[_Union[SetHp2Dhw.Mode, str]] = ..., adj_offset: _Optional[int] = ..., blocked: bool = ...) -> None: ...

class SetAntiLegionella(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PostAwayMode(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetAwayMode(_message.Message):
    __slots__ = ("target_room_temperature",)
    TARGET_ROOM_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    target_room_temperature: float
    def __init__(self, target_room_temperature: _Optional[float] = ...) -> None: ...

class SetDhwBoost(_message.Message):
    __slots__ = ("on",)
    ON_FIELD_NUMBER: _ClassVar[int]
    on: bool
    def __init__(self, on: bool = ...) -> None: ...

class SetRoomSetpointDelta(_message.Message):
    __slots__ = ("zone", "temperature")
    class Zone(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ZONE_UNSPECIFIED: _ClassVar[SetRoomSetpointDelta.Zone]
        ZONE_1: _ClassVar[SetRoomSetpointDelta.Zone]
        ZONE_2: _ClassVar[SetRoomSetpointDelta.Zone]
    ZONE_UNSPECIFIED: SetRoomSetpointDelta.Zone
    ZONE_1: SetRoomSetpointDelta.Zone
    ZONE_2: SetRoomSetpointDelta.Zone
    ZONE_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    zone: SetRoomSetpointDelta.Zone
    temperature: float
    def __init__(self, zone: _Optional[_Union[SetRoomSetpointDelta.Zone, str]] = ..., temperature: _Optional[float] = ...) -> None: ...

class SetDhwSetpoint(_message.Message):
    __slots__ = ("temperature",)
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    temperature: float
    def __init__(self, temperature: _Optional[float] = ...) -> None: ...

class SetDhwSetpointDelta(_message.Message):
    __slots__ = ("temperature",)
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    temperature: float
    def __init__(self, temperature: _Optional[float] = ...) -> None: ...

class SetRoomSupplyDelta(_message.Message):
    __slots__ = ("temperature",)
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    temperature: float
    def __init__(self, temperature: _Optional[float] = ...) -> None: ...

class SetFerroampConfig(_message.Message):
    __slots__ = ("mode", "grid_config", "battery_config", "battery_config_v2")
    class SystemMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SYSTEM_MODE_UNSPECIFIED: _ClassVar[SetFerroampConfig.SystemMode]
        SYSTEM_MODE_DEFAULT: _ClassVar[SetFerroampConfig.SystemMode]
        SYSTEM_MODE_SELF_CONSUMPTION: _ClassVar[SetFerroampConfig.SystemMode]
        SYSTEM_MODE_PEAK_SHAVING: _ClassVar[SetFerroampConfig.SystemMode]
        SYSTEM_MODE_MEASUREMENT: _ClassVar[SetFerroampConfig.SystemMode]
    SYSTEM_MODE_UNSPECIFIED: SetFerroampConfig.SystemMode
    SYSTEM_MODE_DEFAULT: SetFerroampConfig.SystemMode
    SYSTEM_MODE_SELF_CONSUMPTION: SetFerroampConfig.SystemMode
    SYSTEM_MODE_PEAK_SHAVING: SetFerroampConfig.SystemMode
    SYSTEM_MODE_MEASUREMENT: SetFerroampConfig.SystemMode
    class BatteryConfig(_message.Message):
        __slots__ = ("charge", "discharge")
        CHARGE_FIELD_NUMBER: _ClassVar[int]
        DISCHARGE_FIELD_NUMBER: _ClassVar[int]
        charge: bool
        discharge: bool
        def __init__(self, charge: bool = ..., discharge: bool = ...) -> None: ...
    class BatteryConfigV2(_message.Message):
        __slots__ = ("power_ref_charge", "power_ref_discharge", "soc_ref_low", "soc_ref_high")
        POWER_REF_CHARGE_FIELD_NUMBER: _ClassVar[int]
        POWER_REF_DISCHARGE_FIELD_NUMBER: _ClassVar[int]
        SOC_REF_LOW_FIELD_NUMBER: _ClassVar[int]
        SOC_REF_HIGH_FIELD_NUMBER: _ClassVar[int]
        power_ref_charge: int
        power_ref_discharge: int
        soc_ref_low: int
        soc_ref_high: int
        def __init__(self, power_ref_charge: _Optional[int] = ..., power_ref_discharge: _Optional[int] = ..., soc_ref_low: _Optional[int] = ..., soc_ref_high: _Optional[int] = ...) -> None: ...
    class GridConfig(_message.Message):
        __slots__ = ("limit_import", "limit_export", "power_threshold_low", "power_threshold_high")
        LIMIT_IMPORT_FIELD_NUMBER: _ClassVar[int]
        LIMIT_EXPORT_FIELD_NUMBER: _ClassVar[int]
        POWER_THRESHOLD_LOW_FIELD_NUMBER: _ClassVar[int]
        POWER_THRESHOLD_HIGH_FIELD_NUMBER: _ClassVar[int]
        limit_import: bool
        limit_export: bool
        power_threshold_low: float
        power_threshold_high: float
        def __init__(self, limit_import: bool = ..., limit_export: bool = ..., power_threshold_low: _Optional[float] = ..., power_threshold_high: _Optional[float] = ...) -> None: ...
    MODE_FIELD_NUMBER: _ClassVar[int]
    GRID_CONFIG_FIELD_NUMBER: _ClassVar[int]
    BATTERY_CONFIG_FIELD_NUMBER: _ClassVar[int]
    BATTERY_CONFIG_V2_FIELD_NUMBER: _ClassVar[int]
    mode: SetFerroampConfig.SystemMode
    grid_config: SetFerroampConfig.GridConfig
    battery_config: SetFerroampConfig.BatteryConfig
    battery_config_v2: SetFerroampConfig.BatteryConfigV2
    def __init__(self, mode: _Optional[_Union[SetFerroampConfig.SystemMode, str]] = ..., grid_config: _Optional[_Union[SetFerroampConfig.GridConfig, _Mapping]] = ..., battery_config: _Optional[_Union[SetFerroampConfig.BatteryConfig, _Mapping]] = ..., battery_config_v2: _Optional[_Union[SetFerroampConfig.BatteryConfigV2, _Mapping]] = ...) -> None: ...

class SetChargeBattery(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetNightMode(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetHeatCurveDelta(_message.Message):
    __slots__ = ("p_1", "p_2", "p_3", "p_4", "p_5")
    P_1_FIELD_NUMBER: _ClassVar[int]
    P_2_FIELD_NUMBER: _ClassVar[int]
    P_3_FIELD_NUMBER: _ClassVar[int]
    P_4_FIELD_NUMBER: _ClassVar[int]
    P_5_FIELD_NUMBER: _ClassVar[int]
    p_1: float
    p_2: float
    p_3: float
    p_4: float
    p_5: float
    def __init__(self, p_1: _Optional[float] = ..., p_2: _Optional[float] = ..., p_3: _Optional[float] = ..., p_4: _Optional[float] = ..., p_5: _Optional[float] = ...) -> None: ...

class DisableDhw(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetDhwTargetCapacity(_message.Message):
    __slots__ = ("dhw_target_capacity", "disable_dhw")
    DHW_TARGET_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    DISABLE_DHW_FIELD_NUMBER: _ClassVar[int]
    dhw_target_capacity: float
    disable_dhw: DisableDhw
    def __init__(self, dhw_target_capacity: _Optional[float] = ..., disable_dhw: _Optional[_Union[DisableDhw, _Mapping]] = ...) -> None: ...

class Action(_message.Message):
    __slots__ = ("set_room_setpoint_delta", "set_dhw_setpoint_delta", "set_dhw_boost", "set_dhw_setpoint", "set_away_mode", "set_anti_legionella", "set_room_supply_delta", "post_away_mode", "set_ferroamp_config", "set_charge_battery", "set_heat_curve_delta", "set_night_mode", "set_hp2_dhw", "set_dhw_target_capacity")
    SET_ROOM_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    SET_DHW_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    SET_DHW_BOOST_FIELD_NUMBER: _ClassVar[int]
    SET_DHW_SETPOINT_FIELD_NUMBER: _ClassVar[int]
    SET_AWAY_MODE_FIELD_NUMBER: _ClassVar[int]
    SET_ANTI_LEGIONELLA_FIELD_NUMBER: _ClassVar[int]
    SET_ROOM_SUPPLY_DELTA_FIELD_NUMBER: _ClassVar[int]
    POST_AWAY_MODE_FIELD_NUMBER: _ClassVar[int]
    SET_FERROAMP_CONFIG_FIELD_NUMBER: _ClassVar[int]
    SET_CHARGE_BATTERY_FIELD_NUMBER: _ClassVar[int]
    SET_HEAT_CURVE_DELTA_FIELD_NUMBER: _ClassVar[int]
    SET_NIGHT_MODE_FIELD_NUMBER: _ClassVar[int]
    SET_HP2_DHW_FIELD_NUMBER: _ClassVar[int]
    SET_DHW_TARGET_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    set_room_setpoint_delta: SetRoomSetpointDelta
    set_dhw_setpoint_delta: SetDhwSetpointDelta
    set_dhw_boost: SetDhwBoost
    set_dhw_setpoint: SetDhwSetpoint
    set_away_mode: SetAwayMode
    set_anti_legionella: SetAntiLegionella
    set_room_supply_delta: SetRoomSupplyDelta
    post_away_mode: PostAwayMode
    set_ferroamp_config: SetFerroampConfig
    set_charge_battery: SetChargeBattery
    set_heat_curve_delta: SetHeatCurveDelta
    set_night_mode: SetNightMode
    set_hp2_dhw: SetHp2Dhw
    set_dhw_target_capacity: SetDhwTargetCapacity
    def __init__(self, set_room_setpoint_delta: _Optional[_Union[SetRoomSetpointDelta, _Mapping]] = ..., set_dhw_setpoint_delta: _Optional[_Union[SetDhwSetpointDelta, _Mapping]] = ..., set_dhw_boost: _Optional[_Union[SetDhwBoost, _Mapping]] = ..., set_dhw_setpoint: _Optional[_Union[SetDhwSetpoint, _Mapping]] = ..., set_away_mode: _Optional[_Union[SetAwayMode, _Mapping]] = ..., set_anti_legionella: _Optional[_Union[SetAntiLegionella, _Mapping]] = ..., set_room_supply_delta: _Optional[_Union[SetRoomSupplyDelta, _Mapping]] = ..., post_away_mode: _Optional[_Union[PostAwayMode, _Mapping]] = ..., set_ferroamp_config: _Optional[_Union[SetFerroampConfig, _Mapping]] = ..., set_charge_battery: _Optional[_Union[SetChargeBattery, _Mapping]] = ..., set_heat_curve_delta: _Optional[_Union[SetHeatCurveDelta, _Mapping]] = ..., set_night_mode: _Optional[_Union[SetNightMode, _Mapping]] = ..., set_hp2_dhw: _Optional[_Union[SetHp2Dhw, _Mapping]] = ..., set_dhw_target_capacity: _Optional[_Union[SetDhwTargetCapacity, _Mapping]] = ...) -> None: ...
