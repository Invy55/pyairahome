"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/heat_pump/ble/v1/system_check_state.proto')
_sym_db = _symbol_database.Default()
from google.protobuf import duration_pb2 as google_dot_protobuf_dot_duration__pb2
from ...telemetry.v1.ccv.v1 import telemetry_data_pb2 as device_dot_heat__pump_dot_telemetry_dot_v1_dot_ccv_dot_v1_dot_telemetry__data__pb2
from ...state.v1 import state_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_state__pb2
from ...state.v1 import error_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_error__pb2
from ...config.v1.ccv.v1 import ccv_config_pb2 as device_dot_heat__pump_dot_config_dot_v1_dot_ccv_dot_v1_dot_ccv__config__pb2
from . import main_pump_flow_pb2 as device_dot_heat__pump_dot_ble_dot_v1_dot_main__pump__flow__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n0device/heat_pump/ble/v1/system_check_state.proto\x12\x17device.heat_pump.ble.v1\x1a\x1egoogle/protobuf/duration.proto\x1a9device/heat_pump/telemetry/v1/ccv/v1/telemetry_data.proto\x1a%device/heat_pump/state/v1/state.proto\x1a%device/heat_pump/state/v1/error.proto\x1a2device/heat_pump/config/v1/ccv/v1/ccv_config.proto\x1a,device/heat_pump/ble/v1/main_pump_flow.proto"\xc6\x0c\n\x10SystemCheckState\x120\n\x06errors\x18\x02 \x03(\x0b2 .device.heat_pump.state.v1.Error\x12I\n\rsensor_values\x18\x03 \x01(\x0b22.device.heat_pump.telemetry.v1.ccv.v1.SensorValues\x128\n\x0bair_purging\x18\x04 \x01(\x0b2#.device.heat_pump.ble.v1.AirPurging\x12S\n\x12energy_calculation\x18\n \x01(\x0b27.device.heat_pump.telemetry.v1.ccv.v1.EnergyCalculation\x12!\n\x19system_check_mode_enabled\x18\x0b \x01(\x08\x12W\n\x14calculated_setpoints\x18\x0c \x01(\x0b29.device.heat_pump.telemetry.v1.ccv.v1.CalculatedSetpoints\x12\\\n\x17circulation_pump_status\x18\r \x01(\x0b2;.device.heat_pump.telemetry.v1.ccv.v1.CirculationPumpStatus\x12V\n\x14inline_heater_status\x18\x0e \x01(\x0b28.device.heat_pump.telemetry.v1.ccv.v1.InlineHeaterStatus\x12G\n\x0cvalve_status\x18\x0f \x01(\x0b21.device.heat_pump.telemetry.v1.ccv.v1.ValveStatus\x12C\n\nsmart_grid\x18\x10 \x01(\x0b2/.device.heat_pump.telemetry.v1.ccv.v1.SmartGrid\x12I\n\rmegmet_status\x18\x11 \x01(\x0b22.device.heat_pump.telemetry.v1.ccv.v1.MegmetStatus\x12K\n\x0eenergy_balance\x18\x12 \x01(\x0b23.device.heat_pump.telemetry.v1.ccv.v1.EnergyBalance\x12G\n\x0cheating_mode\x18\x14 \x01(\x0b21.device.heat_pump.telemetry.v1.ccv.v1.HeatingMode\x12\x1b\n\x13manual_mode_enabled\x18\x15 \x01(\x08\x12D\n\x10operating_status\x18\x16 \x01(\x0e2*.device.heat_pump.state.v1.OperatingStatus\x12H\n\x14main_pump_flow_state\x18\x17 \x01(\x0e2*.device.heat_pump.ble.v1.MainPumpFlowState\x12<\n\rforce_heating\x18\x18 \x01(\x0b2%.device.heat_pump.ble.v1.ForceHeating\x127\n\x0cstarted_test\x18\x19 \x01(\x0e2!.device.heat_pump.ble.v1.TestType\x12D\n\x11external_hardware\x18\x1a \x01(\x0b2).device.heat_pump.ble.v1.ExternalHardware\x12D\n\x11flow_optimization\x18\x1b \x01(\x0b2).device.heat_pump.ble.v1.FlowOptimization\x12E\n\x12inline_heater_test\x18\x1c \x01(\x0b2).device.heat_pump.ble.v1.InlineHeaterTest\x12K\n\x15compressor_speed_test\x18\x1d \x01(\x0b2,.device.heat_pump.ble.v1.CompressorSpeedTest\x12A\n\tunit_code\x18\x1e \x01(\x0b2..device.heat_pump.telemetry.v1.ccv.v1.UnitCode"\xe0\x05\n\x13CompressorSpeedTest\x12\r\n\x05speed\x18\x01 \x01(\x05\x12?\n\x04mode\x18\x02 \x01(\x0e21.device.heat_pump.ble.v1.CompressorSpeedTest.Mode\x12G\n\x08progress\x18\x03 \x01(\x0e25.device.heat_pump.ble.v1.CompressorSpeedTest.Progress\x12*\n\x07runtime\x18\x04 \x01(\x0b2\x19.google.protobuf.Duration\x12-\n\ntotal_time\x18\x05 \x01(\x0b2\x19.google.protobuf.Duration\x12F\n\nlast_error\x18\x06 \x01(\x0e22.device.heat_pump.ble.v1.CompressorSpeedTest.Error"\xe1\x01\n\x05Error\x12\x15\n\x11ERROR_UNSPECIFIED\x10\x00\x12\x16\n\x12ERROR_FLOW_TOO_LOW\x10\x01\x12\'\n#ERROR_DHW_TANK_TEMPERATURE_TOO_HIGH\x10\x02\x12*\n&ERROR_BUFFER_TANK_TEMPERATURE_TOO_HIGH\x10\x03\x12&\n"ERROR_PRESSURE_DIFFERENCE_TOO_HIGH\x10\x04\x12\x13\n\x0fERROR_TIMED_OUT\x10\x05\x12\x17\n\x13ERROR_TEST_CANCELED\x10\x06"g\n\x08Progress\x12\x18\n\x14PROGRESS_UNSPECIFIED\x10\x00\x12\x14\n\x10PROGRESS_STOPPED\x10\x01\x12\x15\n\x11PROGRESS_STARTING\x10\x02\x12\x14\n\x10PROGRESS_RUNNING\x10\x03"@\n\x04Mode\x12\x14\n\x10MODE_UNSPECIFIED\x10\x00\x12\x10\n\x0cMODE_COOLING\x10\x01\x12\x10\n\x0cMODE_HEATING\x10\x02"\xcf\x04\n\x10InlineHeaterTest\x12D\n\x08progress\x18\x01 \x01(\x0e22.device.heat_pump.ble.v1.InlineHeaterTest.Progress\x122\n\x0ftotal_test_time\x18\x02 \x01(\x0b2\x19.google.protobuf.Duration\x12*\n\x07runtime\x18\x03 \x01(\x0b2\x19.google.protobuf.Duration\x12I\n\x0btested_step\x18\x04 \x01(\x0e24.device.heat_pump.ble.v1.InlineHeaterTest.TestedStep"q\n\nTestedStep\x12\x1b\n\x17TESTED_STEP_UNSPECIFIED\x10\x00\x12\x16\n\x12TESTED_STEP_STEP_1\x10\x01\x12\x16\n\x12TESTED_STEP_STEP_2\x10\x02\x12\x16\n\x12TESTED_STEP_STEP_3\x10\x03"\xd6\x01\n\x08Progress\x12\x18\n\x14PROGRESS_UNSPECIFIED\x10\x00\x12\x17\n\x13PROGRESS_FLOW_CHECK\x10\x01\x12\x14\n\x10PROGRESS_HEATING\x10\x02\x12\x11\n\rPROGRESS_DONE\x10\x03\x12\x1e\n\x1aPROGRESS_FAILED_FLOW_CHECK\x10\x04\x12/\n+PROGRESS_FAILED_CONTROL_BOARD_COMMUNICATION\x10\x05\x12\x1d\n\x19PROGRESS_INVALID_ARGUMENT\x10\x06"y\n\x10FlowOptimization\x12\x16\n\x0emin_pump_speed\x18\x01 \x01(\r\x12M\n\x11outdoor_unit_size\x18\x02 \x01(\x0e22.device.heat_pump.config.v1.ccv.v1.OutdoorUnitSize"R\n\x0cForceHeating\x12\x0f\n\x07enabled\x18\x01 \x01(\x08\x121\n\x0eremaining_time\x18\x02 \x01(\x0b2\x19.google.protobuf.Duration"\x93\x01\n\x10ExternalHardware\x12\n\n\x02p1\x18\x01 \x01(\x08\x12\n\n\x02p2\x18\x02 \x01(\x08\x12\x0b\n\x03mv1\x18\x03 \x01(\x08\x12\x0b\n\x03mv2\x18\x04 \x01(\x08\x12M\n\x14inline_heater_config\x18\x05 \x01(\x0b2/.device.heat_pump.config.v1.ccv.v1.InlineHeater"W\n\nAirPurging\x12\x10\n\x08progress\x18\x01 \x01(\r\x127\n\x05state\x18\x02 \x01(\x0e2(.device.heat_pump.ble.v1.AirPurgingState*\x92\x01\n\x0fAirPurgingState\x12!\n\x1dAIR_PURGING_STATE_UNSPECIFIED\x10\x00\x12!\n\x1dAIR_PURGING_STATE_NOT_STARTED\x10\x01\x12\x1d\n\x19AIR_PURGING_STATE_STARTED\x10\x02\x12\x1a\n\x16AIR_PURGING_STATE_DONE\x10\x03*\xbf\x02\n\x08TestType\x12\x19\n\x15TEST_TYPE_UNSPECIFIED\x10\x00\x12\x1e\n\x1aTEST_TYPE_AIR_PURGING_HEAT\x10\x01\x12\x17\n\x13TEST_TYPE_HEAT_FLOW\x10\x02\x12\x1d\n\x19TEST_TYPE_AIR_PURGING_DHW\x10\x03\x12\x16\n\x12TEST_TYPE_DHW_FLOW\x10\x04\x12 \n\x1cTEST_TYPE_MANUAL_INTERACTION\x10\x05\x12$\n TEST_TYPE_HEAT_FLOW_OPTIMIZATION\x10\x06\x12#\n\x1fTEST_TYPE_DHW_FLOW_OPTIMIZATION\x10\x07\x12\x1b\n\x17TEST_TYPE_INLINE_HEATER\x10\x08\x12\x1e\n\x1aTEST_TYPE_COMPRESSOR_SPEED\x10\tB\xab\x01\n\x17device.heat_pump.ble.v1B\x15SystemCheckStateProtoP\x01\xa2\x02\x03DHB\xaa\x02\x16Device.HeatPump.Ble.V1\xca\x02\x16Device\\HeatPump\\Ble\\V1\xe2\x02"Device\\HeatPump\\Ble\\V1\\GPBMetadata\xea\x02\x19Device::HeatPump::Ble::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.heat_pump.ble.v1.system_check_state_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x17device.heat_pump.ble.v1B\x15SystemCheckStateProtoP\x01\xa2\x02\x03DHB\xaa\x02\x16Device.HeatPump.Ble.V1\xca\x02\x16Device\\HeatPump\\Ble\\V1\xe2\x02"Device\\HeatPump\\Ble\\V1\\GPBMetadata\xea\x02\x19Device::HeatPump::Ble::V1'
    _globals['_AIRPURGINGSTATE']._serialized_start = 3733
    _globals['_AIRPURGINGSTATE']._serialized_end = 3879
    _globals['_TESTTYPE']._serialized_start = 3882
    _globals['_TESTTYPE']._serialized_end = 4201
    _globals['_SYSTEMCHECKSTATE']._serialized_start = 345
    _globals['_SYSTEMCHECKSTATE']._serialized_end = 1951
    _globals['_COMPRESSORSPEEDTEST']._serialized_start = 1954
    _globals['_COMPRESSORSPEEDTEST']._serialized_end = 2690
    _globals['_COMPRESSORSPEEDTEST_ERROR']._serialized_start = 2294
    _globals['_COMPRESSORSPEEDTEST_ERROR']._serialized_end = 2519
    _globals['_COMPRESSORSPEEDTEST_PROGRESS']._serialized_start = 2521
    _globals['_COMPRESSORSPEEDTEST_PROGRESS']._serialized_end = 2624
    _globals['_COMPRESSORSPEEDTEST_MODE']._serialized_start = 2626
    _globals['_COMPRESSORSPEEDTEST_MODE']._serialized_end = 2690
    _globals['_INLINEHEATERTEST']._serialized_start = 2693
    _globals['_INLINEHEATERTEST']._serialized_end = 3284
    _globals['_INLINEHEATERTEST_TESTEDSTEP']._serialized_start = 2954
    _globals['_INLINEHEATERTEST_TESTEDSTEP']._serialized_end = 3067
    _globals['_INLINEHEATERTEST_PROGRESS']._serialized_start = 3070
    _globals['_INLINEHEATERTEST_PROGRESS']._serialized_end = 3284
    _globals['_FLOWOPTIMIZATION']._serialized_start = 3286
    _globals['_FLOWOPTIMIZATION']._serialized_end = 3407
    _globals['_FORCEHEATING']._serialized_start = 3409
    _globals['_FORCEHEATING']._serialized_end = 3491
    _globals['_EXTERNALHARDWARE']._serialized_start = 3494
    _globals['_EXTERNALHARDWARE']._serialized_end = 3641
    _globals['_AIRPURGING']._serialized_start = 3643
    _globals['_AIRPURGING']._serialized_end = 3730