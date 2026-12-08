"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/heat_pump/state/v1/state.proto')
_sym_db = _symbol_database.Default()
from .....util.v1 import uuid_pb2 as util_dot_v1_dot_uuid__pb2
from .....util.v1 import time_zone_pb2 as util_dot_v1_dot_time__zone__pb2
from .....schedule.v1 import schedule_pb2 as schedule_dot_v1_dot_schedule__pb2
from .....schedule.v1 import action_pb2 as schedule_dot_v1_dot_action__pb2
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
from google.protobuf import duration_pb2 as google_dot_protobuf_dot_duration__pb2
from ....wall_thermostat.broadcast.v1 import wall_thermostat_update_pb2 as device_dot_wall__thermostat_dot_broadcast_dot_v1_dot_wall__thermostat__update__pb2
from . import versions_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_versions__pb2
from . import power_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_power__pb2
from . import led_pattern_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_led__pattern__pb2
from . import heat_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_heat__pb2
from . import health_status_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_health__status__pb2
from . import force_heating_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_force__heating__pb2
from . import features_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_features__pb2
from . import error_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_error__pb2
from ...config.v1.ccv.v1 import heat_curve_pb2 as device_dot_heat__pump_dot_config_dot_v1_dot_ccv_dot_v1_dot_heat__curve__pb2
from ...command.v1 import set_zone_setpoints_pb2 as device_dot_heat__pump_dot_command_dot_v1_dot_set__zone__setpoints__pb2
from ...command.v1 import set_heat_curve_deltas_pb2 as device_dot_heat__pump_dot_command_dot_v1_dot_set__heat__curve__deltas__pb2
from ...command.v1 import set_cool_curve_deltas_pb2 as device_dot_heat__pump_dot_command_dot_v1_dot_set__cool__curve__deltas__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n%device/heat_pump/state/v1/state.proto\x12\x19device.heat_pump.state.v1\x1a\x12util/v1/uuid.proto\x1a\x17util/v1/time_zone.proto\x1a\x1aschedule/v1/schedule.proto\x1a\x18schedule/v1/action.proto\x1a\x1fgoogle/protobuf/timestamp.proto\x1a\x1egoogle/protobuf/duration.proto\x1a@device/wall_thermostat/broadcast/v1/wall_thermostat_update.proto\x1a(device/heat_pump/state/v1/versions.proto\x1a%device/heat_pump/state/v1/power.proto\x1a+device/heat_pump/state/v1/led_pattern.proto\x1a$device/heat_pump/state/v1/heat.proto\x1a-device/heat_pump/state/v1/health_status.proto\x1a-device/heat_pump/state/v1/force_heating.proto\x1a(device/heat_pump/state/v1/features.proto\x1a%device/heat_pump/state/v1/error.proto\x1a2device/heat_pump/config/v1/ccv/v1/heat_curve.proto\x1a4device/heat_pump/command/v1/set_zone_setpoints.proto\x1a7device/heat_pump/command/v1/set_heat_curve_deltas.proto\x1a7device/heat_pump/command/v1/set_cool_curve_deltas.proto"2\n\x10ZoneCurveOffsets\x12\x0e\n\x06zone_1\x18\x01 \x01(\x05\x12\x0e\n\x06zone_2\x18\x02 \x01(\x05"W\n\tDhcpState\x12\n\n\x02on\x18\x01 \x01(\x08\x12>\n\x1ainternet_passthrough_until\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp"b\n\tScheduler\x12(\n\tschedules\x18\x01 \x03(\x0b2\x15.schedule.v1.Schedule\x12+\n\x0eactive_actions\x18\x02 \x03(\x0b2\x13.schedule.v1.Action"#\n\x08HotWater\x12\x17\n\x0fheating_enabled\x18\x01 \x01(\x08"#\n\x10SignatureElement\x12\x0f\n\x07enabled\x18\x01 \x01(\x08"\x87\x01\n\x11ZonePumpModeState\x128\n\x06zone_1\x18\x01 \x01(\x0e2(.device.heat_pump.state.v1.PumpModeState\x128\n\x06zone_2\x18\x02 \x01(\x0e2(.device.heat_pump.state.v1.PumpModeState"\x83\x02\n\nThermostat\x12\x16\n\x0earticle_number\x18\x01 \x01(\t\x12\x15\n\rserial_number\x18\x02 \x01(\t\x12N\n\x0blast_update\x18\x03 \x01(\x0b29.device.wall_thermostat.broadcast.v1.WallThermostatUpdate\x129\n\x15last_update_timestamp\x18\x04 \x01(\x0b2\x1a.google.protobuf.Timestamp\x12-\n\x04zone\x18\x05 \x01(\x0e2\x1f.device.heat_pump.state.v1.Zone\x12\x0c\n\x04rssi\x18\x06 \x01(\x05"\x98\x01\n\rErrorMetadata\x12\x1e\n\x16hp_has_stopping_alarms\x18\x01 \x01(\x08\x12%\n\x1dhp_has_acknowledgeable_alarms\x18\x02 \x01(\x08\x12\x19\n\x11hp_has_some_alarm\x18\x03 \x01(\x08\x12%\n\x1dcompressor_has_stopping_alarm\x18\x04 \x01(\x08"h\n\x08DhwBoost\x12.\n\nstart_time\x18\x01 \x01(\x0b2\x1a.google.protobuf.Timestamp\x12,\n\x08end_time\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp"\xa6\x01\n\nCoolCurves\x12K\n\x06zone_1\x18\x01 \x01(\x0b2;.device.heat_pump.config.v1.ccv.v1.PiecewiseLinearCoolCurve\x12K\n\x06zone_2\x18\x02 \x01(\x0b2;.device.heat_pump.config.v1.ccv.v1.PiecewiseLinearCoolCurve"\xa6\x01\n\nHeatCurves\x12K\n\x06zone_1\x18\x01 \x01(\x0b2;.device.heat_pump.config.v1.ccv.v1.PiecewiseLinearHeatCurve\x12K\n\x06zone_2\x18\x02 \x01(\x0b2;.device.heat_pump.config.v1.ccv.v1.PiecewiseLinearHeatCurve"\xe1\x17\n\x05State\x12(\n\x04time\x18\x01 \x01(\x0b2\x1a.google.protobuf.Timestamp\x12J\n\x1ddeprecated_target_indoor_heat\x18\x02 \x01(\x0b2\x1f.device.heat_pump.state.v1.HeatB\x02\x18\x01\x12$\n\x1ctarget_hot_water_temperature\x18\x03 \x01(\x02\x12%\n\x1dcurrent_hot_water_temperature\x18\x04 \x01(\x02\x12#\n\x0cheat_pump_id\x18\x07 \x01(\x0b2\r.util.v1.Uuid\x12#\n\x1bcurrent_outdoor_temperature\x18\x08 \x01(\x02\x121\n%deprecated_current_indoor_temperature\x18\t \x01(\x02B\x02\x18\x01\x12%\n\x19deprecated_linux_build_id\x18\n \x01(\tB\x02\x18\x01\x12:\n\x0bled_pattern\x18\x0c \x01(\x0e2%.device.heat_pump.state.v1.LedPattern\x120\n\x06errors\x18\r \x03(\x0b2 .device.heat_pump.state.v1.Error\x12;\n\x18away_mode_remaining_time\x18\x0e \x01(\x0b2\x19.google.protobuf.Duration\x12,\n\x08ccv_time\x18\x0f \x01(\x0b2\x1a.google.protobuf.Timestamp\x12=\n\x08versions\x18\x10 \x01(\x0b2+.device.heat_pump.state.v1.SoftwareVersions\x12\x1b\n\x13manual_mode_enabled\x18\x11 \x01(\x08\x12D\n\x10operating_status\x18\x12 \x01(\x0e2*.device.heat_pump.state.v1.OperatingStatus\x12:\n\x0bheat_curves\x18\x13 \x01(\x0b2%.device.heat_pump.state.v1.HeatCurves\x12G\n\x11heat_curve_deltas\x18\x14 \x01(\x0b2,.device.heat_pump.command.v1.HeatCurveDeltas\x12<\n\x0fhot_water_boost\x18\x16 \x01(\x0b2#.device.heat_pump.state.v1.DhwBoost\x12@\n\x0eerror_metadata\x18\x17 \x01(\x0b2(.device.heat_pump.state.v1.ErrorMetadata\x12M\n\x16zone_setpoints_heating\x18\x18 \x01(\x0b2-.device.heat_pump.command.v1.ZoneTemperatures\x12H\n\x11zone_temperatures\x18\x19 \x01(\x0b2-.device.heat_pump.command.v1.ZoneTemperatures\x12M\n\x16zone_setpoints_cooling\x18\x1b \x01(\x0b2-.device.heat_pump.command.v1.ZoneTemperatures\x12:\n\x0bcool_curves\x18\x1c \x01(\x0b2%.device.heat_pump.state.v1.CoolCurves\x12G\n\x11cool_curve_deltas\x18\x1d \x01(\x0b2,.device.heat_pump.command.v1.CoolCurveDeltas\x12P\n\x1adeprecated_pump_mode_state\x18\x1e \x01(\x0e2(.device.heat_pump.state.v1.PumpModeStateB\x02\x18\x01\x12\x11\n\tnum_zones\x18\x1f \x01(\r\x12:\n\x0bthermostats\x18  \x03(\x0b2%.device.heat_pump.state.v1.Thermostat\x12M\n\x17current_pump_mode_state\x18! \x01(\x0b2,.device.heat_pump.state.v1.ZonePumpModeState\x12I\n\x17allowed_pump_mode_state\x18" \x01(\x0e2(.device.heat_pump.state.v1.PumpModeState\x12\x1a\n\x12night_mode_enabled\x18# \x01(\x08\x12F\n\x11signature_element\x18$ \x01(\x0b2+.device.heat_pump.state.v1.SignatureElement\x126\n\thot_water\x18% \x01(\x0b2#.device.heat_pump.state.v1.HotWater\x12G\n\x15configured_pump_modes\x18& \x01(\x0e2(.device.heat_pump.state.v1.PumpModeState\x129\n\x15aws_iot_received_time\x18\' \x01(\x0b2\x1a.google.protobuf.Timestamp\x125\n\x08features\x18( \x01(\x0b2#.device.heat_pump.state.v1.Features\x12$\n\ttime_zone\x18) \x01(\x0b2\x11.util.v1.TimeZone\x12\x19\n\x11away_mode_enabled\x18* \x01(\x08\x127\n\tscheduler\x18+ \x01(\x0b2$.device.heat_pump.state.v1.Scheduler\x12E\n\x11pump_active_state\x18, \x01(\x0e2*.device.heat_pump.state.v1.PumpActiveState\x12\x1c\n\x14inline_heater_active\x18- \x01(\x08\x124\n\x05power\x18. \x01(\x0b2%.device.heat_pump.state.v1.PowerState\x12>\n\rforce_heating\x18/ \x01(\x0b2\'.device.heat_pump.state.v1.ForceHeating\x12D\n\x10power_preference\x180 \x01(\x0e2*.device.heat_pump.state.v1.PowerPreference\x12N\n\x16heat_pump_control_type\x181 \x01(\x0e2..device.heat_pump.state.v1.HeatPumpControlType\x12$\n\x1coutdoor_unit_defrost_enabled\x182 \x01(\x08\x128\n\ndhcp_state\x183 \x01(\x0b2$.device.heat_pump.state.v1.DhcpState\x12>\n\rhealth_status\x184 \x01(\x0b2\'.device.heat_pump.state.v1.HealthStatus\x12\r\n\x05cm_id\x185 \x01(\t\x12"\n\x1acurrent_hot_water_capacity\x186 \x01(\x02\x12G\n\x12heat_curve_offsets\x187 \x01(\x0b2+.device.heat_pump.state.v1.ZoneCurveOffsets\x12G\n\x12cool_curve_offsets\x188 \x01(\x0b2+.device.heat_pump.state.v1.ZoneCurveOffsets\x12"\n\x1ahp_can_run_anti_legionella\x189 \x01(\x08\x12\x13\n\x0bfacility_id\x18: \x01(\t\x12\x1b\n\x13target_dhw_capacity\x18; \x01(\x02\x12%\n\x1ddhw_target_capacity_range_min\x18< \x01(\x02\x12%\n\x1ddhw_target_capacity_range_max\x18= \x01(\x02*x\n\x0fPowerPreference\x12 \n\x1cPOWER_PREFERENCE_UNSPECIFIED\x10\x00\x12\x1c\n\x18POWER_PREFERENCE_SAVINGS\x10\x01\x12%\n!POWER_PREFERENCE_SELF_CONSUMPTION\x10\x02*\xcb\x01\n\x13HeatPumpControlType\x12&\n"HEAT_PUMP_CONTROL_TYPE_UNSPECIFIED\x10\x00\x12\x1e\n\x1aHEAT_PUMP_CONTROL_TYPE_CCV\x10\x01\x12#\n\x1fHEAT_PUMP_CONTROL_TYPE_FAKE_CCV\x10\x02\x12 \n\x1cHEAT_PUMP_CONTROL_TYPE_CAREL\x10\x03\x12%\n!HEAT_PUMP_CONTROL_TYPE_FAKE_CAREL\x10\x04*\xf2\x01\n\x0fPumpActiveState\x12!\n\x1dPUMP_ACTIVE_STATE_UNSPECIFIED\x10\x00\x12\x1a\n\x16PUMP_ACTIVE_STATE_IDLE\x10\x01\x12\x1d\n\x19PUMP_ACTIVE_STATE_HEATING\x10\x02\x12\x1d\n\x19PUMP_ACTIVE_STATE_COOLING\x10\x03\x12\x19\n\x15PUMP_ACTIVE_STATE_DHW\x10\x04\x12%\n!PUMP_ACTIVE_STATE_ANTI_LEGIONELLA\x10\x05\x12 \n\x1cPUMP_ACTIVE_STATE_DEFROSTING\x10\x06*\xa9\x01\n\rPumpModeState\x12\x1f\n\x1bPUMP_MODE_STATE_UNSPECIFIED\x10\x00\x12\x18\n\x14PUMP_MODE_STATE_IDLE\x10\x01\x12\x1b\n\x17PUMP_MODE_STATE_HEATING\x10\x02\x12\x1b\n\x17PUMP_MODE_STATE_COOLING\x10\x03\x12#\n\x1fPUMP_MODE_STATE_HEATING_COOLING\x10\x04*4\n\x04Zone\x12\x14\n\x10ZONE_UNSPECIFIED\x10\x00\x12\n\n\x06ZONE_1\x10\x01\x12\n\n\x06ZONE_2\x10\x02*\x90\x01\n\x0fOperatingStatus\x12 \n\x1cOPERATING_STATUS_UNSPECIFIED\x10\x00\x12\x1c\n\x18OPERATING_STATUS_STANDBY\x10\x01\x12\x19\n\x15OPERATING_STATUS_AUTO\x10\x02\x12"\n\x1eOPERATING_STATUS_USER_SPECIFIC\x10\x03B\xaa\x01\n\x19device.heat_pump.state.v1B\nStateProtoP\x01\xa2\x02\x03DHS\xaa\x02\x18Device.HeatPump.State.V1\xca\x02\x18Device\\HeatPump\\State\\V1\xe2\x02$Device\\HeatPump\\State\\V1\\GPBMetadata\xea\x02\x1bDevice::HeatPump::State::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.heat_pump.state.v1.state_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x19device.heat_pump.state.v1B\nStateProtoP\x01\xa2\x02\x03DHS\xaa\x02\x18Device.HeatPump.State.V1\xca\x02\x18Device\\HeatPump\\State\\V1\xe2\x02$Device\\HeatPump\\State\\V1\\GPBMetadata\xea\x02\x1bDevice::HeatPump::State::V1'
    _globals['_STATE'].fields_by_name['deprecated_target_indoor_heat']._loaded_options = None
    _globals['_STATE'].fields_by_name['deprecated_target_indoor_heat']._serialized_options = b'\x18\x01'
    _globals['_STATE'].fields_by_name['deprecated_current_indoor_temperature']._loaded_options = None
    _globals['_STATE'].fields_by_name['deprecated_current_indoor_temperature']._serialized_options = b'\x18\x01'
    _globals['_STATE'].fields_by_name['deprecated_linux_build_id']._loaded_options = None
    _globals['_STATE'].fields_by_name['deprecated_linux_build_id']._serialized_options = b'\x18\x01'
    _globals['_STATE'].fields_by_name['deprecated_pump_mode_state']._loaded_options = None
    _globals['_STATE'].fields_by_name['deprecated_pump_mode_state']._serialized_options = b'\x18\x01'
    _globals['_POWERPREFERENCE']._serialized_start = 5215
    _globals['_POWERPREFERENCE']._serialized_end = 5335
    _globals['_HEATPUMPCONTROLTYPE']._serialized_start = 5338
    _globals['_HEATPUMPCONTROLTYPE']._serialized_end = 5541
    _globals['_PUMPACTIVESTATE']._serialized_start = 5544
    _globals['_PUMPACTIVESTATE']._serialized_end = 5786
    _globals['_PUMPMODESTATE']._serialized_start = 5789
    _globals['_PUMPMODESTATE']._serialized_end = 5958
    _globals['_ZONE']._serialized_start = 5960
    _globals['_ZONE']._serialized_end = 6012
    _globals['_OPERATINGSTATUS']._serialized_start = 6015
    _globals['_OPERATINGSTATUS']._serialized_end = 6159
    _globals['_ZONECURVEOFFSETS']._serialized_start = 857
    _globals['_ZONECURVEOFFSETS']._serialized_end = 907
    _globals['_DHCPSTATE']._serialized_start = 909
    _globals['_DHCPSTATE']._serialized_end = 996
    _globals['_SCHEDULER']._serialized_start = 998
    _globals['_SCHEDULER']._serialized_end = 1096
    _globals['_HOTWATER']._serialized_start = 1098
    _globals['_HOTWATER']._serialized_end = 1133
    _globals['_SIGNATUREELEMENT']._serialized_start = 1135
    _globals['_SIGNATUREELEMENT']._serialized_end = 1170
    _globals['_ZONEPUMPMODESTATE']._serialized_start = 1173
    _globals['_ZONEPUMPMODESTATE']._serialized_end = 1308
    _globals['_THERMOSTAT']._serialized_start = 1311
    _globals['_THERMOSTAT']._serialized_end = 1570
    _globals['_ERRORMETADATA']._serialized_start = 1573
    _globals['_ERRORMETADATA']._serialized_end = 1725
    _globals['_DHWBOOST']._serialized_start = 1727
    _globals['_DHWBOOST']._serialized_end = 1831
    _globals['_COOLCURVES']._serialized_start = 1834
    _globals['_COOLCURVES']._serialized_end = 2000
    _globals['_HEATCURVES']._serialized_start = 2003
    _globals['_HEATCURVES']._serialized_end = 2169
    _globals['_STATE']._serialized_start = 2172
    _globals['_STATE']._serialized_end = 5213