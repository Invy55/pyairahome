from .....util.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from . import zone_heating_regulator_pb2 as _zone_heating_regulator_pb2
from . import update_system_pb2 as _update_system_pb2
from . import update_lte_hysteresis_pb2 as _update_lte_hysteresis_pb2
from . import update_linux_pb2 as _update_linux_pb2
from . import turn_signature_element_lights_on_pb2 as _turn_signature_element_lights_on_pb2
from . import turn_signature_element_lights_off_pb2 as _turn_signature_element_lights_off_pb2
from . import set_zone_setpoints_pb2 as _set_zone_setpoints_pb2
from . import set_wifi_credentials_pb2 as _set_wifi_credentials_pb2
from . import set_telemetry_interval_pb2 as _set_telemetry_interval_pb2
from . import set_target_hot_water_temperature_pb2 as _set_target_hot_water_temperature_pb2
from . import set_target_heat_pb2 as _set_target_heat_pb2
from . import set_sensor_sources_pb2 as _set_sensor_sources_pb2
from . import set_scheduled_heat_curve_deltas_pb2 as _set_scheduled_heat_curve_deltas_pb2
from . import set_room_temp_setpoint_delta_pb2 as _set_room_temp_setpoint_delta_pb2
from . import set_room_supply_setpoint_delta_pb2 as _set_room_supply_setpoint_delta_pb2
from . import set_pump_speed_settings_pb2 as _set_pump_speed_settings_pb2
from . import set_power_preference_pb2 as _set_power_preference_pb2
from . import set_outdoor_unit_current_limits_pb2 as _set_outdoor_unit_current_limits_pb2
from . import set_inline_heater_steps_pb2 as _set_inline_heater_steps_pb2
from . import set_inline_heater_ambient_threshold_pb2 as _set_inline_heater_ambient_threshold_pb2
from . import set_hp2_room_heating_regulator_pb2 as _set_hp2_room_heating_regulator_pb2
from . import set_hp2_heat_curve_offset_pb2 as _set_hp2_heat_curve_offset_pb2
from . import set_hp2_heat_curve_pb2 as _set_hp2_heat_curve_pb2
from . import set_hp2_dhw_mode_settings_pb2 as _set_hp2_dhw_mode_settings_pb2
from . import set_hp2_cool_curve_offset_pb2 as _set_hp2_cool_curve_offset_pb2
from . import set_heating_cooling_thresholds_pb2 as _set_heating_cooling_thresholds_pb2
from . import set_heat_curves_pb2 as _set_heat_curves_pb2
from . import set_heat_curve_deltas_pb2 as _set_heat_curve_deltas_pb2
from . import set_flow_meter_pb2 as _set_flow_meter_pb2
from . import set_flow_alarm_thresholds_pb2 as _set_flow_alarm_thresholds_pb2
from . import set_energy_balance_thresholds_pb2 as _set_energy_balance_thresholds_pb2
from . import set_diagnostic_poll_period_pb2 as _set_diagnostic_poll_period_pb2
from . import set_dhw_target_capacity_pb2 as _set_dhw_target_capacity_pb2
from . import set_dhw_setpoint_delta_pb2 as _set_dhw_setpoint_delta_pb2
from . import set_dhcp_pb2 as _set_dhcp_pb2
from . import set_cool_curves_pb2 as _set_cool_curves_pb2
from . import set_cool_curve_deltas_pb2 as _set_cool_curve_deltas_pb2
from . import set_away_mode_pb2 as _set_away_mode_pb2
from . import run_legionella_cycle_pb2 as _run_legionella_cycle_pb2
from . import rotate_certificate_pb2 as _rotate_certificate_pb2
from . import reset_legionella_schedule_pb2 as _reset_legionella_schedule_pb2
from . import remove_schedule_pb2 as _remove_schedule_pb2
from . import regenerate_thread_config_pb2 as _regenerate_thread_config_pb2
from . import reboot_device_pb2 as _reboot_device_pb2
from . import power_soc_limit_pb2 as _power_soc_limit_pb2
from . import power_import_limit_pb2 as _power_import_limit_pb2
from . import power_facility_active_power_pb2 as _power_facility_active_power_pb2
from . import power_export_limit_pb2 as _power_export_limit_pb2
from . import power_ct_clamp_setting_pb2 as _power_ct_clamp_setting_pb2
from . import power_cloud_installation_pb2 as _power_cloud_installation_pb2
from . import power_charge_limit_pb2 as _power_charge_limit_pb2
from . import ping_pb2 as _ping_pb2
from . import modbus_pb2 as _modbus_pb2
from . import install_firmware_pb2 as _install_firmware_pb2
from . import install_app_package_pb2 as _install_app_package_pb2
from . import forbid_lte_pb2 as _forbid_lte_pb2
from . import factory_reset_pb2 as _factory_reset_pb2
from . import enable_hot_water_heating_pb2 as _enable_hot_water_heating_pb2
from . import enable_force_heating_pb2 as _enable_force_heating_pb2
from . import enable_flow_optimizer_pb2 as _enable_flow_optimizer_pb2
from . import enable_disable_heating_cooling_pb2 as _enable_disable_heating_cooling_pb2
from . import disconnect_wifi_pb2 as _disconnect_wifi_pb2
from . import disable_manual_mode_pb2 as _disable_manual_mode_pb2
from . import disable_hot_water_heating_pb2 as _disable_hot_water_heating_pb2
from . import disable_force_heating_pb2 as _disable_force_heating_pb2
from . import disable_flow_optimizer_pb2 as _disable_flow_optimizer_pb2
from . import decommission_wall_thermostat_pb2 as _decommission_wall_thermostat_pb2
from . import deactivate_hot_water_boosting_pb2 as _deactivate_hot_water_boosting_pb2
from . import configure_time_zone_pb2 as _configure_time_zone_pb2
from . import configure_heat_pump_pb2 as _configure_heat_pump_pb2
from . import configure_g100_pb2 as _configure_g100_pb2
from . import command_source_pb2 as _command_source_pb2
from . import cls_user_reset_pb2 as _cls_user_reset_pb2
from . import cls_installer_reset_pb2 as _cls_installer_reset_pb2
from . import clear_scheduled_heat_curve_delta_pb2 as _clear_scheduled_heat_curve_delta_pb2
from . import clear_room_temp_setpoint_delta_pb2 as _clear_room_temp_setpoint_delta_pb2
from . import clear_room_supply_setpoint_delta_pb2 as _clear_room_supply_setpoint_delta_pb2
from . import clear_heat_curve_delta_pb2 as _clear_heat_curve_delta_pb2
from . import clear_dhw_setpoint_delta_pb2 as _clear_dhw_setpoint_delta_pb2
from . import clear_cool_curve_delta_pb2 as _clear_cool_curve_delta_pb2
from . import clear_away_mode_pb2 as _clear_away_mode_pb2
from . import allow_lte_pb2 as _allow_lte_pb2
from . import add_schedule_pb2 as _add_schedule_pb2
from . import activate_night_mode_for_one_hour_pb2 as _activate_night_mode_for_one_hour_pb2
from . import activate_hot_water_boosting_pb2 as _activate_hot_water_boosting_pb2
from . import acknowledge_errors_pb2 as _acknowledge_errors_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class Command(_message.Message):
    __slots__ = ('command_id', 'time', 'command_source', 'set_away_mode', 'clear_away_mode', 'activate_hot_water_boosting', 'deactivate_hot_water_boosting', 'set_target_hot_water_temperature', 'set_wifi_credentials', 'deprecated_set_target_heat', 'update_linux', 'turn_signature_element_lights_on', 'turn_signature_element_lights_off', 'acknowledge_errors', 'disconnect_wifi', 'install_app_package', 'install_firmware', 'configure_heat_pump', 'set_room_supply_setpoint_delta', 'clear_room_supply_setpoint_delta', 'set_dhw_setpoint_delta', 'clear_dhw_setpoint_delta', 'rotate_certificate', 'factory_reset', 'set_heat_curve_deltas', 'clear_heat_curve_deltas', 'set_zone_setpoints', 'ping', 'set_flow_alarm_thresholds', 'set_outdoor_unit_current_limits', 'update_system', 'set_cool_curve_deltas', 'clear_cool_curve_deltas', 'set_heat_curves', 'set_cool_curves', 'enable_heating_function', 'disable_heating_function', 'enable_cooling_function', 'disable_cooling_function', 'activate_night_mode_for_one_hour', 'regenerate_thread_config', 'set_diagnostic_poll_period', 'enable_hot_water_heating', 'disable_hot_water_heating', 'modbus_request', 'run_legionella_cycle', 'reset_legionella_schedule', 'decommission_wall_thermostat', 'set_heating_cooling_thresholds', 'set_pump_speed_settings', 'set_inline_heater_steps', 'set_sensor_sources', 'set_energy_balance_thresholds', 'disable_manual_mode', 'reboot_device', 'set_room_temp_setpoint_delta', 'clear_room_temp_setpoint_delta', 'set_scheduled_heat_curve_deltas', 'clear_scheduled_heat_curve_deltas', 'set_telemetry_interval', 'allow_lte', 'forbid_lte', 'update_lte_hysteresis', 'configure_time_zone', 'set_inline_heater_ambient_threshold', 'add_schedule', 'remove_schedule', 'zone_heating_regulator', 'enable_force_heating', 'disable_force_heating', 'set_power_preference', 'power_cloud_installation_command', 'set_dhcp', 'set_power_export_limit', 'power_facility_active_power', 'power_ct_clamp_setting', 'set_power_import_limit', 'set_power_soc_limit', 'set_flow_meter', 'set_power_charge_limit', 'enable_flow_optimizer', 'disable_flow_optimizer', 'collect_power_installation_state', 'set_hp2_heat_curve', 'set_hp2_heat_curve_offset', 'set_hp2_dhw_mode_settings', 'set_hp2_room_heating_regulator', 'set_hp2_cool_curve_offset', 'set_dhw_target_capacity', 'configure_g100', 'cls_user_reset', 'cls_installer_reset')
    COMMAND_ID_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    COMMAND_SOURCE_FIELD_NUMBER: _ClassVar[int]
    SET_AWAY_MODE_FIELD_NUMBER: _ClassVar[int]
    CLEAR_AWAY_MODE_FIELD_NUMBER: _ClassVar[int]
    ACTIVATE_HOT_WATER_BOOSTING_FIELD_NUMBER: _ClassVar[int]
    DEACTIVATE_HOT_WATER_BOOSTING_FIELD_NUMBER: _ClassVar[int]
    SET_TARGET_HOT_WATER_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    SET_WIFI_CREDENTIALS_FIELD_NUMBER: _ClassVar[int]
    DEPRECATED_SET_TARGET_HEAT_FIELD_NUMBER: _ClassVar[int]
    UPDATE_LINUX_FIELD_NUMBER: _ClassVar[int]
    TURN_SIGNATURE_ELEMENT_LIGHTS_ON_FIELD_NUMBER: _ClassVar[int]
    TURN_SIGNATURE_ELEMENT_LIGHTS_OFF_FIELD_NUMBER: _ClassVar[int]
    ACKNOWLEDGE_ERRORS_FIELD_NUMBER: _ClassVar[int]
    DISCONNECT_WIFI_FIELD_NUMBER: _ClassVar[int]
    INSTALL_APP_PACKAGE_FIELD_NUMBER: _ClassVar[int]
    INSTALL_FIRMWARE_FIELD_NUMBER: _ClassVar[int]
    CONFIGURE_HEAT_PUMP_FIELD_NUMBER: _ClassVar[int]
    SET_ROOM_SUPPLY_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    CLEAR_ROOM_SUPPLY_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    SET_DHW_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    CLEAR_DHW_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    ROTATE_CERTIFICATE_FIELD_NUMBER: _ClassVar[int]
    FACTORY_RESET_FIELD_NUMBER: _ClassVar[int]
    SET_HEAT_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    CLEAR_HEAT_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    SET_ZONE_SETPOINTS_FIELD_NUMBER: _ClassVar[int]
    PING_FIELD_NUMBER: _ClassVar[int]
    SET_FLOW_ALARM_THRESHOLDS_FIELD_NUMBER: _ClassVar[int]
    SET_OUTDOOR_UNIT_CURRENT_LIMITS_FIELD_NUMBER: _ClassVar[int]
    UPDATE_SYSTEM_FIELD_NUMBER: _ClassVar[int]
    SET_COOL_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    CLEAR_COOL_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    SET_HEAT_CURVES_FIELD_NUMBER: _ClassVar[int]
    SET_COOL_CURVES_FIELD_NUMBER: _ClassVar[int]
    ENABLE_HEATING_FUNCTION_FIELD_NUMBER: _ClassVar[int]
    DISABLE_HEATING_FUNCTION_FIELD_NUMBER: _ClassVar[int]
    ENABLE_COOLING_FUNCTION_FIELD_NUMBER: _ClassVar[int]
    DISABLE_COOLING_FUNCTION_FIELD_NUMBER: _ClassVar[int]
    ACTIVATE_NIGHT_MODE_FOR_ONE_HOUR_FIELD_NUMBER: _ClassVar[int]
    REGENERATE_THREAD_CONFIG_FIELD_NUMBER: _ClassVar[int]
    SET_DIAGNOSTIC_POLL_PERIOD_FIELD_NUMBER: _ClassVar[int]
    ENABLE_HOT_WATER_HEATING_FIELD_NUMBER: _ClassVar[int]
    DISABLE_HOT_WATER_HEATING_FIELD_NUMBER: _ClassVar[int]
    MODBUS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RUN_LEGIONELLA_CYCLE_FIELD_NUMBER: _ClassVar[int]
    RESET_LEGIONELLA_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    DECOMMISSION_WALL_THERMOSTAT_FIELD_NUMBER: _ClassVar[int]
    SET_HEATING_COOLING_THRESHOLDS_FIELD_NUMBER: _ClassVar[int]
    SET_PUMP_SPEED_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    SET_INLINE_HEATER_STEPS_FIELD_NUMBER: _ClassVar[int]
    SET_SENSOR_SOURCES_FIELD_NUMBER: _ClassVar[int]
    SET_ENERGY_BALANCE_THRESHOLDS_FIELD_NUMBER: _ClassVar[int]
    DISABLE_MANUAL_MODE_FIELD_NUMBER: _ClassVar[int]
    REBOOT_DEVICE_FIELD_NUMBER: _ClassVar[int]
    SET_ROOM_TEMP_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    CLEAR_ROOM_TEMP_SETPOINT_DELTA_FIELD_NUMBER: _ClassVar[int]
    SET_SCHEDULED_HEAT_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    CLEAR_SCHEDULED_HEAT_CURVE_DELTAS_FIELD_NUMBER: _ClassVar[int]
    SET_TELEMETRY_INTERVAL_FIELD_NUMBER: _ClassVar[int]
    ALLOW_LTE_FIELD_NUMBER: _ClassVar[int]
    FORBID_LTE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_LTE_HYSTERESIS_FIELD_NUMBER: _ClassVar[int]
    CONFIGURE_TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    SET_INLINE_HEATER_AMBIENT_THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    ADD_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    REMOVE_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    ZONE_HEATING_REGULATOR_FIELD_NUMBER: _ClassVar[int]
    ENABLE_FORCE_HEATING_FIELD_NUMBER: _ClassVar[int]
    DISABLE_FORCE_HEATING_FIELD_NUMBER: _ClassVar[int]
    SET_POWER_PREFERENCE_FIELD_NUMBER: _ClassVar[int]
    POWER_CLOUD_INSTALLATION_COMMAND_FIELD_NUMBER: _ClassVar[int]
    SET_DHCP_FIELD_NUMBER: _ClassVar[int]
    SET_POWER_EXPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
    POWER_FACILITY_ACTIVE_POWER_FIELD_NUMBER: _ClassVar[int]
    POWER_CT_CLAMP_SETTING_FIELD_NUMBER: _ClassVar[int]
    SET_POWER_IMPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
    SET_POWER_SOC_LIMIT_FIELD_NUMBER: _ClassVar[int]
    SET_FLOW_METER_FIELD_NUMBER: _ClassVar[int]
    SET_POWER_CHARGE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    ENABLE_FLOW_OPTIMIZER_FIELD_NUMBER: _ClassVar[int]
    DISABLE_FLOW_OPTIMIZER_FIELD_NUMBER: _ClassVar[int]
    COLLECT_POWER_INSTALLATION_STATE_FIELD_NUMBER: _ClassVar[int]
    SET_HP2_HEAT_CURVE_FIELD_NUMBER: _ClassVar[int]
    SET_HP2_HEAT_CURVE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    SET_HP2_DHW_MODE_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    SET_HP2_ROOM_HEATING_REGULATOR_FIELD_NUMBER: _ClassVar[int]
    SET_HP2_COOL_CURVE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    SET_DHW_TARGET_CAPACITY_FIELD_NUMBER: _ClassVar[int]
    CONFIGURE_G100_FIELD_NUMBER: _ClassVar[int]
    CLS_USER_RESET_FIELD_NUMBER: _ClassVar[int]
    CLS_INSTALLER_RESET_FIELD_NUMBER: _ClassVar[int]
    command_id: _uuid_pb2.Uuid
    time: _timestamp_pb2.Timestamp
    command_source: _command_source_pb2.CommandSource
    set_away_mode: _set_away_mode_pb2.SetAwayMode
    clear_away_mode: _clear_away_mode_pb2.ClearAwayMode
    activate_hot_water_boosting: _activate_hot_water_boosting_pb2.ActivateHotWaterBoosting
    deactivate_hot_water_boosting: _deactivate_hot_water_boosting_pb2.DeactivateHotWaterBoosting
    set_target_hot_water_temperature: _set_target_hot_water_temperature_pb2.SetTargetHotWaterTemperature
    set_wifi_credentials: _set_wifi_credentials_pb2.SetWifiCredentials
    deprecated_set_target_heat: _set_target_heat_pb2.SetTargetHeat
    update_linux: _update_linux_pb2.UpdateLinux
    turn_signature_element_lights_on: _turn_signature_element_lights_on_pb2.TurnSignatureElementLightsOn
    turn_signature_element_lights_off: _turn_signature_element_lights_off_pb2.TurnSignatureElementLightsOff
    acknowledge_errors: _acknowledge_errors_pb2.AcknowledgeErrors
    disconnect_wifi: _disconnect_wifi_pb2.DisconnectWiFi
    install_app_package: _install_app_package_pb2.InstallApplicationPackage
    install_firmware: _install_firmware_pb2.InstallFirmware
    configure_heat_pump: _configure_heat_pump_pb2.ConfigureHeatPump
    set_room_supply_setpoint_delta: _set_room_supply_setpoint_delta_pb2.SetRoomSupplySetpointDelta
    clear_room_supply_setpoint_delta: _clear_room_supply_setpoint_delta_pb2.ClearRoomSupplySetpointDelta
    set_dhw_setpoint_delta: _set_dhw_setpoint_delta_pb2.SetDhwSetpointDelta
    clear_dhw_setpoint_delta: _clear_dhw_setpoint_delta_pb2.ClearDhwSetpointDelta
    rotate_certificate: _rotate_certificate_pb2.RotateCertificate
    factory_reset: _factory_reset_pb2.FactoryReset
    set_heat_curve_deltas: _set_heat_curve_deltas_pb2.SetHeatCurveDeltas
    clear_heat_curve_deltas: _clear_heat_curve_delta_pb2.ClearHeatCurveDeltas
    set_zone_setpoints: _set_zone_setpoints_pb2.SetZoneSetpoints
    ping: _ping_pb2.Ping
    set_flow_alarm_thresholds: _set_flow_alarm_thresholds_pb2.SetFlowAlarmThresholds
    set_outdoor_unit_current_limits: _set_outdoor_unit_current_limits_pb2.SetOutdoorUnitCurrentLimits
    update_system: _update_system_pb2.UpdateSystem
    set_cool_curve_deltas: _set_cool_curve_deltas_pb2.SetCoolCurveDeltas
    clear_cool_curve_deltas: _clear_cool_curve_delta_pb2.ClearCoolCurveDeltas
    set_heat_curves: _set_heat_curves_pb2.SetHeatCurves
    set_cool_curves: _set_cool_curves_pb2.SetCoolCurves
    enable_heating_function: _enable_disable_heating_cooling_pb2.EnableHeatingFunction
    disable_heating_function: _enable_disable_heating_cooling_pb2.DisableHeatingFunction
    enable_cooling_function: _enable_disable_heating_cooling_pb2.EnableCoolingFunction
    disable_cooling_function: _enable_disable_heating_cooling_pb2.DisableCoolingFunction
    activate_night_mode_for_one_hour: _activate_night_mode_for_one_hour_pb2.ActivateNightModeForOneHour
    regenerate_thread_config: _regenerate_thread_config_pb2.RegenerateThreadConfig
    set_diagnostic_poll_period: _set_diagnostic_poll_period_pb2.SetDiagnosticPollPeriod
    enable_hot_water_heating: _enable_hot_water_heating_pb2.EnableHotWaterHeating
    disable_hot_water_heating: _disable_hot_water_heating_pb2.DisableHotWaterHeating
    modbus_request: _modbus_pb2.ModbusRequest
    run_legionella_cycle: _run_legionella_cycle_pb2.RunLegionellaCycle
    reset_legionella_schedule: _reset_legionella_schedule_pb2.ResetLegionellaSchedule
    decommission_wall_thermostat: _decommission_wall_thermostat_pb2.DecommissionWallThermostat
    set_heating_cooling_thresholds: _set_heating_cooling_thresholds_pb2.SetHeatingCoolingThresholds
    set_pump_speed_settings: _set_pump_speed_settings_pb2.SetPumpSpeedSettings
    set_inline_heater_steps: _set_inline_heater_steps_pb2.SetInlineHeaterSteps
    set_sensor_sources: _set_sensor_sources_pb2.SetSensorSources
    set_energy_balance_thresholds: _set_energy_balance_thresholds_pb2.SetEnergyBalanceThresholds
    disable_manual_mode: _disable_manual_mode_pb2.DisableManualMode
    reboot_device: _reboot_device_pb2.RebootDevice
    set_room_temp_setpoint_delta: _set_room_temp_setpoint_delta_pb2.SetRoomTempSetpointDelta
    clear_room_temp_setpoint_delta: _clear_room_temp_setpoint_delta_pb2.ClearRoomTempSetpointDelta
    set_scheduled_heat_curve_deltas: _set_scheduled_heat_curve_deltas_pb2.SetScheduledHeatCurveDeltas
    clear_scheduled_heat_curve_deltas: _clear_scheduled_heat_curve_delta_pb2.ClearScheduledHeatCurveDeltas
    set_telemetry_interval: _set_telemetry_interval_pb2.SetTelemetryInterval
    allow_lte: _allow_lte_pb2.AllowLte
    forbid_lte: _forbid_lte_pb2.ForbidLte
    update_lte_hysteresis: _update_lte_hysteresis_pb2.UpdateLteHysteresis
    configure_time_zone: _configure_time_zone_pb2.ConfigureTimeZone
    set_inline_heater_ambient_threshold: _set_inline_heater_ambient_threshold_pb2.SetInlineHeaterAmbientThreshold
    add_schedule: _add_schedule_pb2.AddSchedule
    remove_schedule: _remove_schedule_pb2.RemoveSchedule
    zone_heating_regulator: _zone_heating_regulator_pb2.ZoneHeatingRegulator
    enable_force_heating: _enable_force_heating_pb2.EnableForceHeating
    disable_force_heating: _disable_force_heating_pb2.DisableForceHeating
    set_power_preference: _set_power_preference_pb2.SetPowerPreference
    power_cloud_installation_command: _power_cloud_installation_pb2.PowerCloudInstallationCommand
    set_dhcp: _set_dhcp_pb2.SetDhcp
    set_power_export_limit: _power_export_limit_pb2.PowerExportLimit
    power_facility_active_power: _power_facility_active_power_pb2.PowerFacilityActivePower
    power_ct_clamp_setting: _power_ct_clamp_setting_pb2.PowerCtClampSetting
    set_power_import_limit: _power_import_limit_pb2.PowerImportLimit
    set_power_soc_limit: _power_soc_limit_pb2.PowerSocLimits
    set_flow_meter: _set_flow_meter_pb2.SetFlowMeter
    set_power_charge_limit: _power_charge_limit_pb2.PowerChargeLimit
    enable_flow_optimizer: _enable_flow_optimizer_pb2.EnableFlowOptimizer
    disable_flow_optimizer: _disable_flow_optimizer_pb2.DisableFlowOptimizer
    collect_power_installation_state: _power_cloud_installation_pb2.PowerCloudInstallationCollectState
    set_hp2_heat_curve: _set_hp2_heat_curve_pb2.SetHp2HeatCurve
    set_hp2_heat_curve_offset: _set_hp2_heat_curve_offset_pb2.SetHp2HeatCurveOffset
    set_hp2_dhw_mode_settings: _set_hp2_dhw_mode_settings_pb2.SetHp2DhwModeSettings
    set_hp2_room_heating_regulator: _set_hp2_room_heating_regulator_pb2.SetHp2RoomHeatingRegulator
    set_hp2_cool_curve_offset: _set_hp2_cool_curve_offset_pb2.SetHp2CoolCurveOffset
    set_dhw_target_capacity: _set_dhw_target_capacity_pb2.SetDhwTargetCapacity
    configure_g100: _configure_g100_pb2.ConfigureG100
    cls_user_reset: _cls_user_reset_pb2.ClsUserReset
    cls_installer_reset: _cls_installer_reset_pb2.ClsInstallerReset

    def __init__(self, command_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., command_source: _Optional[_Union[_command_source_pb2.CommandSource, str]]=..., set_away_mode: _Optional[_Union[_set_away_mode_pb2.SetAwayMode, _Mapping]]=..., clear_away_mode: _Optional[_Union[_clear_away_mode_pb2.ClearAwayMode, _Mapping]]=..., activate_hot_water_boosting: _Optional[_Union[_activate_hot_water_boosting_pb2.ActivateHotWaterBoosting, _Mapping]]=..., deactivate_hot_water_boosting: _Optional[_Union[_deactivate_hot_water_boosting_pb2.DeactivateHotWaterBoosting, _Mapping]]=..., set_target_hot_water_temperature: _Optional[_Union[_set_target_hot_water_temperature_pb2.SetTargetHotWaterTemperature, _Mapping]]=..., set_wifi_credentials: _Optional[_Union[_set_wifi_credentials_pb2.SetWifiCredentials, _Mapping]]=..., deprecated_set_target_heat: _Optional[_Union[_set_target_heat_pb2.SetTargetHeat, _Mapping]]=..., update_linux: _Optional[_Union[_update_linux_pb2.UpdateLinux, _Mapping]]=..., turn_signature_element_lights_on: _Optional[_Union[_turn_signature_element_lights_on_pb2.TurnSignatureElementLightsOn, _Mapping]]=..., turn_signature_element_lights_off: _Optional[_Union[_turn_signature_element_lights_off_pb2.TurnSignatureElementLightsOff, _Mapping]]=..., acknowledge_errors: _Optional[_Union[_acknowledge_errors_pb2.AcknowledgeErrors, _Mapping]]=..., disconnect_wifi: _Optional[_Union[_disconnect_wifi_pb2.DisconnectWiFi, _Mapping]]=..., install_app_package: _Optional[_Union[_install_app_package_pb2.InstallApplicationPackage, _Mapping]]=..., install_firmware: _Optional[_Union[_install_firmware_pb2.InstallFirmware, _Mapping]]=..., configure_heat_pump: _Optional[_Union[_configure_heat_pump_pb2.ConfigureHeatPump, _Mapping]]=..., set_room_supply_setpoint_delta: _Optional[_Union[_set_room_supply_setpoint_delta_pb2.SetRoomSupplySetpointDelta, _Mapping]]=..., clear_room_supply_setpoint_delta: _Optional[_Union[_clear_room_supply_setpoint_delta_pb2.ClearRoomSupplySetpointDelta, _Mapping]]=..., set_dhw_setpoint_delta: _Optional[_Union[_set_dhw_setpoint_delta_pb2.SetDhwSetpointDelta, _Mapping]]=..., clear_dhw_setpoint_delta: _Optional[_Union[_clear_dhw_setpoint_delta_pb2.ClearDhwSetpointDelta, _Mapping]]=..., rotate_certificate: _Optional[_Union[_rotate_certificate_pb2.RotateCertificate, _Mapping]]=..., factory_reset: _Optional[_Union[_factory_reset_pb2.FactoryReset, _Mapping]]=..., set_heat_curve_deltas: _Optional[_Union[_set_heat_curve_deltas_pb2.SetHeatCurveDeltas, _Mapping]]=..., clear_heat_curve_deltas: _Optional[_Union[_clear_heat_curve_delta_pb2.ClearHeatCurveDeltas, _Mapping]]=..., set_zone_setpoints: _Optional[_Union[_set_zone_setpoints_pb2.SetZoneSetpoints, _Mapping]]=..., ping: _Optional[_Union[_ping_pb2.Ping, _Mapping]]=..., set_flow_alarm_thresholds: _Optional[_Union[_set_flow_alarm_thresholds_pb2.SetFlowAlarmThresholds, _Mapping]]=..., set_outdoor_unit_current_limits: _Optional[_Union[_set_outdoor_unit_current_limits_pb2.SetOutdoorUnitCurrentLimits, _Mapping]]=..., update_system: _Optional[_Union[_update_system_pb2.UpdateSystem, _Mapping]]=..., set_cool_curve_deltas: _Optional[_Union[_set_cool_curve_deltas_pb2.SetCoolCurveDeltas, _Mapping]]=..., clear_cool_curve_deltas: _Optional[_Union[_clear_cool_curve_delta_pb2.ClearCoolCurveDeltas, _Mapping]]=..., set_heat_curves: _Optional[_Union[_set_heat_curves_pb2.SetHeatCurves, _Mapping]]=..., set_cool_curves: _Optional[_Union[_set_cool_curves_pb2.SetCoolCurves, _Mapping]]=..., enable_heating_function: _Optional[_Union[_enable_disable_heating_cooling_pb2.EnableHeatingFunction, _Mapping]]=..., disable_heating_function: _Optional[_Union[_enable_disable_heating_cooling_pb2.DisableHeatingFunction, _Mapping]]=..., enable_cooling_function: _Optional[_Union[_enable_disable_heating_cooling_pb2.EnableCoolingFunction, _Mapping]]=..., disable_cooling_function: _Optional[_Union[_enable_disable_heating_cooling_pb2.DisableCoolingFunction, _Mapping]]=..., activate_night_mode_for_one_hour: _Optional[_Union[_activate_night_mode_for_one_hour_pb2.ActivateNightModeForOneHour, _Mapping]]=..., regenerate_thread_config: _Optional[_Union[_regenerate_thread_config_pb2.RegenerateThreadConfig, _Mapping]]=..., set_diagnostic_poll_period: _Optional[_Union[_set_diagnostic_poll_period_pb2.SetDiagnosticPollPeriod, _Mapping]]=..., enable_hot_water_heating: _Optional[_Union[_enable_hot_water_heating_pb2.EnableHotWaterHeating, _Mapping]]=..., disable_hot_water_heating: _Optional[_Union[_disable_hot_water_heating_pb2.DisableHotWaterHeating, _Mapping]]=..., modbus_request: _Optional[_Union[_modbus_pb2.ModbusRequest, _Mapping]]=..., run_legionella_cycle: _Optional[_Union[_run_legionella_cycle_pb2.RunLegionellaCycle, _Mapping]]=..., reset_legionella_schedule: _Optional[_Union[_reset_legionella_schedule_pb2.ResetLegionellaSchedule, _Mapping]]=..., decommission_wall_thermostat: _Optional[_Union[_decommission_wall_thermostat_pb2.DecommissionWallThermostat, _Mapping]]=..., set_heating_cooling_thresholds: _Optional[_Union[_set_heating_cooling_thresholds_pb2.SetHeatingCoolingThresholds, _Mapping]]=..., set_pump_speed_settings: _Optional[_Union[_set_pump_speed_settings_pb2.SetPumpSpeedSettings, _Mapping]]=..., set_inline_heater_steps: _Optional[_Union[_set_inline_heater_steps_pb2.SetInlineHeaterSteps, _Mapping]]=..., set_sensor_sources: _Optional[_Union[_set_sensor_sources_pb2.SetSensorSources, _Mapping]]=..., set_energy_balance_thresholds: _Optional[_Union[_set_energy_balance_thresholds_pb2.SetEnergyBalanceThresholds, _Mapping]]=..., disable_manual_mode: _Optional[_Union[_disable_manual_mode_pb2.DisableManualMode, _Mapping]]=..., reboot_device: _Optional[_Union[_reboot_device_pb2.RebootDevice, _Mapping]]=..., set_room_temp_setpoint_delta: _Optional[_Union[_set_room_temp_setpoint_delta_pb2.SetRoomTempSetpointDelta, _Mapping]]=..., clear_room_temp_setpoint_delta: _Optional[_Union[_clear_room_temp_setpoint_delta_pb2.ClearRoomTempSetpointDelta, _Mapping]]=..., set_scheduled_heat_curve_deltas: _Optional[_Union[_set_scheduled_heat_curve_deltas_pb2.SetScheduledHeatCurveDeltas, _Mapping]]=..., clear_scheduled_heat_curve_deltas: _Optional[_Union[_clear_scheduled_heat_curve_delta_pb2.ClearScheduledHeatCurveDeltas, _Mapping]]=..., set_telemetry_interval: _Optional[_Union[_set_telemetry_interval_pb2.SetTelemetryInterval, _Mapping]]=..., allow_lte: _Optional[_Union[_allow_lte_pb2.AllowLte, _Mapping]]=..., forbid_lte: _Optional[_Union[_forbid_lte_pb2.ForbidLte, _Mapping]]=..., update_lte_hysteresis: _Optional[_Union[_update_lte_hysteresis_pb2.UpdateLteHysteresis, _Mapping]]=..., configure_time_zone: _Optional[_Union[_configure_time_zone_pb2.ConfigureTimeZone, _Mapping]]=..., set_inline_heater_ambient_threshold: _Optional[_Union[_set_inline_heater_ambient_threshold_pb2.SetInlineHeaterAmbientThreshold, _Mapping]]=..., add_schedule: _Optional[_Union[_add_schedule_pb2.AddSchedule, _Mapping]]=..., remove_schedule: _Optional[_Union[_remove_schedule_pb2.RemoveSchedule, _Mapping]]=..., zone_heating_regulator: _Optional[_Union[_zone_heating_regulator_pb2.ZoneHeatingRegulator, _Mapping]]=..., enable_force_heating: _Optional[_Union[_enable_force_heating_pb2.EnableForceHeating, _Mapping]]=..., disable_force_heating: _Optional[_Union[_disable_force_heating_pb2.DisableForceHeating, _Mapping]]=..., set_power_preference: _Optional[_Union[_set_power_preference_pb2.SetPowerPreference, _Mapping]]=..., power_cloud_installation_command: _Optional[_Union[_power_cloud_installation_pb2.PowerCloudInstallationCommand, _Mapping]]=..., set_dhcp: _Optional[_Union[_set_dhcp_pb2.SetDhcp, _Mapping]]=..., set_power_export_limit: _Optional[_Union[_power_export_limit_pb2.PowerExportLimit, _Mapping]]=..., power_facility_active_power: _Optional[_Union[_power_facility_active_power_pb2.PowerFacilityActivePower, _Mapping]]=..., power_ct_clamp_setting: _Optional[_Union[_power_ct_clamp_setting_pb2.PowerCtClampSetting, _Mapping]]=..., set_power_import_limit: _Optional[_Union[_power_import_limit_pb2.PowerImportLimit, _Mapping]]=..., set_power_soc_limit: _Optional[_Union[_power_soc_limit_pb2.PowerSocLimits, _Mapping]]=..., set_flow_meter: _Optional[_Union[_set_flow_meter_pb2.SetFlowMeter, _Mapping]]=..., set_power_charge_limit: _Optional[_Union[_power_charge_limit_pb2.PowerChargeLimit, _Mapping]]=..., enable_flow_optimizer: _Optional[_Union[_enable_flow_optimizer_pb2.EnableFlowOptimizer, _Mapping]]=..., disable_flow_optimizer: _Optional[_Union[_disable_flow_optimizer_pb2.DisableFlowOptimizer, _Mapping]]=..., collect_power_installation_state: _Optional[_Union[_power_cloud_installation_pb2.PowerCloudInstallationCollectState, _Mapping]]=..., set_hp2_heat_curve: _Optional[_Union[_set_hp2_heat_curve_pb2.SetHp2HeatCurve, _Mapping]]=..., set_hp2_heat_curve_offset: _Optional[_Union[_set_hp2_heat_curve_offset_pb2.SetHp2HeatCurveOffset, _Mapping]]=..., set_hp2_dhw_mode_settings: _Optional[_Union[_set_hp2_dhw_mode_settings_pb2.SetHp2DhwModeSettings, _Mapping]]=..., set_hp2_room_heating_regulator: _Optional[_Union[_set_hp2_room_heating_regulator_pb2.SetHp2RoomHeatingRegulator, _Mapping]]=..., set_hp2_cool_curve_offset: _Optional[_Union[_set_hp2_cool_curve_offset_pb2.SetHp2CoolCurveOffset, _Mapping]]=..., set_dhw_target_capacity: _Optional[_Union[_set_dhw_target_capacity_pb2.SetDhwTargetCapacity, _Mapping]]=..., configure_g100: _Optional[_Union[_configure_g100_pb2.ConfigureG100, _Mapping]]=..., cls_user_reset: _Optional[_Union[_cls_user_reset_pb2.ClsUserReset, _Mapping]]=..., cls_installer_reset: _Optional[_Union[_cls_installer_reset_pb2.ClsInstallerReset, _Mapping]]=...) -> None:
        ...