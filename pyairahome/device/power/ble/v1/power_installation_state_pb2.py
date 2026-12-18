"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/power/ble/v1/power_installation_state.proto')
_sym_db = _symbol_database.Default()
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
from ...peripheral.photovoltaics.v1 import config_pb2 as device_dot_power_dot_peripheral_dot_photovoltaics_dot_v1_dot_config__pb2
from ...peripheral.battery.v1 import config_pb2 as device_dot_power_dot_peripheral_dot_battery_dot_v1_dot_config__pb2
from ...grid.v1 import grid_code_preset_pb2 as device_dot_power_dot_grid_dot_v1_dot_grid__code__preset__pb2
from ...grid.v1 import config_pb2 as device_dot_power_dot_grid_dot_v1_dot_config__pb2
from ...controller.v1 import system_mode_pb2 as device_dot_power_dot_controller_dot_v1_dot_system__mode__pb2
from ...controller.v1 import current_transformer_pb2 as device_dot_power_dot_controller_dot_v1_dot_current__transformer__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n2device/power/ble/v1/power_installation_state.proto\x12\x13device.power.ble.v1\x1a\x1fgoogle/protobuf/timestamp.proto\x1a5device/power/peripheral/photovoltaics/v1/config.proto\x1a/device/power/peripheral/battery/v1/config.proto\x1a+device/power/grid/v1/grid_code_preset.proto\x1a!device/power/grid/v1/config.proto\x1a,device/power/controller/v1/system_mode.proto\x1a4device/power/controller/v1/current_transformer.proto"\xe3\x01\n\nG100Config\x12:\n\x07enabled\x18\x01 \x01(\x0b2\'.device.power.ble.v1.G100Config.EnabledH\x00\x12<\n\x08disabled\x18\x02 \x01(\x0b2(.device.power.ble.v1.G100Config.DisabledH\x00\x1a\n\n\x08Disabled\x1aE\n\x07Enabled\x12\x1c\n\x14maximum_import_limit\x18\x01 \x01(\x02\x12\x1c\n\x14maximum_export_limit\x18\x02 \x01(\x02B\x08\n\x06group0"\x9d\x01\n\x13SpiAutotestTestCase\x12\x0c\n\x04name\x18\x01 \x01(\t\x12\x0e\n\x06passed\x18\x02 \x01(\x08\x12\x1c\n\x14intervention_time_ms\x18\x03 \x01(\x03\x12%\n\x1dexpected_intervention_time_ms\x18\x04 \x01(\x03\x12\x11\n\tthreshold\x18\x05 \x01(\x02\x12\x10\n\x08quantity\x18\x06 \x01(\x02"\x89\x01\n\x11SpiAutotestResult\x126\n\x06status\x18\x01 \x01(\x0e2&.device.power.ble.v1.SpiAutotestStatus\x12<\n\ntest_cases\x18\x02 \x03(\x0b2(.device.power.ble.v1.SpiAutotestTestCase"\x84\x07\n\x08GridLive\x12K\n\x0bthree_phase\x18\x02 \x01(\x0b24.device.power.ble.v1.GridLive.ThreePhaseGridSnapshotH\x00\x12M\n\x0csingle_phase\x18\x05 \x01(\x0b25.device.power.ble.v1.GridLive.SinglePhaseGridSnapshotH\x00\x1av\n\x17SinglePhaseGridSnapshot\x12\x14\n\x0cline_voltage\x18\x01 \x01(\x02\x12\x14\n\x0cline_current\x18\x02 \x01(\x02\x12\x13\n\x0bphase_shift\x18\x03 \x01(\x02\x12\x1a\n\x12total_active_power\x18\x04 \x01(\x02\x1a\xd9\x04\n\x16ThreePhaseGridSnapshot\x12n\n\x16line_voltage_per_phase\x18\x01 \x01(\x0b2N.device.power.ble.v1.GridLive.ThreePhaseGridSnapshot.ThreePhaseGridLineVoltage\x12j\n\x16grid_current_per_phase\x18\x02 \x01(\x0b2J.device.power.ble.v1.GridLive.ThreePhaseGridSnapshot.ThreePhaseGridCurrent\x12\x1a\n\x12total_active_power\x18\x03 \x01(\x02\x12f\n\x10grid_phase_shift\x18\x04 \x01(\x0b2L.device.power.ble.v1.GridLive.ThreePhaseGridSnapshot.ThreePhaseGridPaseShift\x1aG\n\x15ThreePhaseGridCurrent\x12\x0e\n\x06phase1\x18\x01 \x01(\x02\x12\x0e\n\x06phase2\x18\x02 \x01(\x02\x12\x0e\n\x06phase3\x18\x03 \x01(\x02\x1aK\n\x19ThreePhaseGridLineVoltage\x12\x0e\n\x06phase1\x18\x01 \x01(\x02\x12\x0e\n\x06phase2\x18\x02 \x01(\x02\x12\x0e\n\x06phase3\x18\x03 \x01(\x02\x1aI\n\x17ThreePhaseGridPaseShift\x12\x0e\n\x06phase1\x18\x01 \x01(\x02\x12\x0e\n\x06phase2\x18\x02 \x01(\x02\x12\x0e\n\x06phase3\x18\x03 \x01(\x02B\x08\n\x06group0"\xba\x01\n\x14PeripheralSotaStatus\x127\n\x08inverter\x18\x01 \x03(\x0b2%.device.power.ble.v1.DeviceSotaStatus\x126\n\x07battery\x18\x02 \x03(\x0b2%.device.power.ble.v1.DeviceSotaStatus\x121\n\x02pv\x18\x03 \x03(\x0b2%.device.power.ble.v1.DeviceSotaStatus"O\n\x10DeviceSotaStatus\x12\x0b\n\x03pid\x18\x01 \x01(\t\x12.\n\x06status\x18\x02 \x01(\x0e2\x1e.device.power.ble.v1.SotaState"\x95\x01\n\nSotaStatus\x12H\n\x16cm_sota_control_status\x18\x01 \x01(\x0e2(.device.power.ble.v1.CmSotaControlStatus\x12=\n\x10core_sota_status\x18\x02 \x01(\x0e2#.device.power.ble.v1.CoreSotaStatus"\xab\x02\n\x14RuntimeConfiguration\x124\n\x04mode\x18\x01 \x01(\x0e2&.device.power.controller.v1.SystemMode\x125\n\x0bgrid_config\x18\x03 \x01(\x0b2 .device.power.grid.v1.GridConfig\x12I\n\x0ebattery_config\x18\x04 \x01(\x0b21.device.power.peripheral.battery.v1.BatteryConfig\x12[\n\x14photovoltaics_config\x18\x05 \x01(\x0b2=.device.power.peripheral.photovoltaics.v1.PhotovoltaicsConfig"Q\n\x0bImportLimit\x12\r\n\x05limit\x18\x01 \x01(\r\x123\n\x0flast_changed_at\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp"Q\n\x0bExportLimit\x12\r\n\x05limit\x18\x01 \x01(\r\x123\n\x0flast_changed_at\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp".\n\x03Eso\x12\x12\n\nproduct_id\x18\x01 \x01(\t\x12\x13\n\x0bapp_version\x18\x02 \x01(\t"\xaf\x02\n\x17BatterySetConfiguration\x12\x13\n\x0bterminal_id\x18\x01 \x01(\t\x12\x12\n\nproduct_id\x18\x02 \x01(\t\x12\x14\n\x0cpower_rating\x18\x03 \x01(\x05\x12\x17\n\x0fcapacity_rating\x18\x04 \x01(\x05\x12\x15\n\rc_rate_rating\x18\x05 \x01(\x02\x12>\n\x0cmanufacturer\x18\x06 \x01(\x0e2(.device.power.ble.v1.BatteryManufacturer\x12&\n\x04esos\x18\x07 \x03(\x0b2\x18.device.power.ble.v1.Eso\x12\x15\n\rsoc_limit_low\x18\x08 \x01(\x02\x12\x16\n\x0esoc_limit_high\x18\t \x01(\x02\x12\x0e\n\x06enable\x18\n \x01(\x08"\x83\x02\n\x14BatteryDiscoveryData\x12\x12\n\nproduct_id\x18\x01 \x01(\t\x12\x13\n\x0bapp_version\x18\x02 \x01(\t\x12\x14\n\x0cpower_rating\x18\x03 \x01(\x05\x12\x17\n\x0fcapacity_rating\x18\x04 \x01(\x05\x12\x15\n\rc_rate_rating\x18\x05 \x01(\x02\x12>\n\x0cmanufacturer\x18\x06 \x01(\x0e2(.device.power.ble.v1.BatteryManufacturer\x12&\n\x04esos\x18\x07 \x03(\x0b2\x18.device.power.ble.v1.Eso\x12\x14\n\x0ccommissioned\x18\x08 \x01(\x08"\x90\x01\n\x0bBatteryData\x12<\n\tdiscovery\x18\x01 \x01(\x0b2).device.power.ble.v1.BatteryDiscoveryData\x12C\n\rconfiguration\x18\x02 \x01(\x0b2,.device.power.ble.v1.BatterySetConfiguration"n\n\x1dPhotovoltaicsSetConfiguration\x12\x13\n\x0bterminal_id\x18\x01 \x01(\t\x12\x12\n\nproduct_id\x18\x02 \x01(\t\x12\x14\n\x0cpower_rating\x18\x03 \x01(\x05\x12\x0e\n\x06enable\x18\x04 \x01(\x08"q\n\x1aPhotovoltaicsDiscoveryData\x12\x12\n\nproduct_id\x18\x01 \x01(\t\x12\x13\n\x0bapp_version\x18\x02 \x01(\t\x12\x14\n\x0cpower_rating\x18\x03 \x01(\x05\x12\x14\n\x0ccommissioned\x18\x04 \x01(\x08"\xa2\x01\n\x11PhotovoltaicsData\x12B\n\tdiscovery\x18\x01 \x01(\x0b2/.device.power.ble.v1.PhotovoltaicsDiscoveryData\x12I\n\rconfiguration\x18\x02 \x01(\x0b22.device.power.ble.v1.PhotovoltaicsSetConfiguration"\x81\x01\n\x18InverterSetConfiguration\x12\x13\n\x0bterminal_id\x18\x01 \x01(\t\x12\x12\n\nproduct_id\x18\x02 \x01(\t\x12\x16\n\x0ecurrent_rating\x18\x03 \x01(\x02\x12\x14\n\x0cpower_rating\x18\x04 \x01(\x05\x12\x0e\n\x06enable\x18\x05 \x01(\x08"\x84\x01\n\x15InverterDiscoveryData\x12\x12\n\nproduct_id\x18\x01 \x01(\t\x12\x13\n\x0bapp_version\x18\x02 \x01(\t\x12\x14\n\x0cpower_rating\x18\x03 \x01(\x05\x12\x16\n\x0ecurrent_rating\x18\x04 \x01(\x02\x12\x14\n\x0ccommissioned\x18\x05 \x01(\x08"\x93\x01\n\x0cInverterData\x12=\n\tdiscovery\x18\x01 \x01(\x0b2*.device.power.ble.v1.InverterDiscoveryData\x12D\n\rconfiguration\x18\x02 \x01(\x0b2-.device.power.ble.v1.InverterSetConfiguration"\xb7\x01\n\x0cPowerDevices\x123\n\x08inverter\x18\x01 \x03(\x0b2!.device.power.ble.v1.InverterData\x12=\n\rphotovoltaics\x18\x02 \x03(\x0b2&.device.power.ble.v1.PhotovoltaicsData\x123\n\tbatteries\x18\x03 \x03(\x0b2 .device.power.ble.v1.BatteryData"H\n\x0cSotaSchedule\x12\x0f\n\x07battery\x18\x01 \x01(\t\x12\x10\n\x08inverter\x18\x02 \x01(\t\x12\x15\n\rphotovoltaics\x18\x03 \x01(\t"\xad\x01\n\x15FacilityConfiguration\x12\x11\n\tmain_fuse\x18\x01 \x01(\x05\x12?\n\x06phases\x18\x02 \x01(\x0e2/.device.power.ble.v1.FacilityPhaseConfiguration\x12\x1f\n\x17active_power_rating_neg\x18\x03 \x01(\x05\x12\x1f\n\x17active_power_rating_pos\x18\x04 \x01(\x05"g\n\x13InterpretedInverter\x12\x12\n\nproduct_id\x18\x01 \x01(\t\x12<\n\x10interpreted_kind\x18\x02 \x01(\x0e2".device.power.ble.v1.InverterModel"]\n\x0eCoreConnection\x12%\n\x1dinstallation_api_connected_ip\x18\x02 \x01(\t\x12$\n\x1cintegration_api_connected_ip\x18\x03 \x01(\t"\xcb\x08\n\x16PowerInstallationState\x12\x1a\n\x12paired_core_serial\x18\x01 \x01(\t\x12\x1f\n\x17paired_core_app_version\x18\x02 \x01(\t\x12>\n\x10grid_code_preset\x18\x03 \x01(\x0e2$.device.power.grid.v1.GridCodePreset\x12J\n\x16facility_configuration\x18\x04 \x01(\x0b2*.device.power.ble.v1.FacilityConfiguration\x122\n\x07devices\x18\x05 \x01(\x0b2!.device.power.ble.v1.PowerDevices\x12\x19\n\x11microgrid_powered\x18\x06 \x01(\x08\x12V\n\x19current_transformer_state\x18\x07 \x01(\x0b23.device.power.controller.v1.CurrentTransformerState\x12H\n\x15runtime_configuration\x18\x08 \x01(\x0b2).device.power.ble.v1.RuntimeConfiguration\x12<\n\x0fcore_connection\x18\t \x01(\x0b2#.device.power.ble.v1.CoreConnection\x12F\n\x14interpreted_inverter\x18\n \x01(\x0b2(.device.power.ble.v1.InterpretedInverter\x126\n\x0cexport_limit\x18\x0b \x01(\x0b2 .device.power.ble.v1.ExportLimit\x126\n\x0cimport_limit\x18\x0c \x01(\x0b2 .device.power.ble.v1.ImportLimit\x124\n\x0bsota_status\x18\r \x01(\x0b2\x1f.device.power.ble.v1.SotaStatus\x12\x19\n\x11microgrid_voltage\x18\x0e \x01(\x02\x128\n\rsota_schedule\x18\x0f \x01(\x0b2!.device.power.ble.v1.SotaSchedule\x12I\n\x16peripheral_sota_status\x18\x10 \x01(\x0b2).device.power.ble.v1.PeripheralSotaStatus\x120\n\tgrid_live\x18\x11 \x01(\x0b2\x1d.device.power.ble.v1.GridLive\x12C\n\x13spi_autotest_result\x18\x12 \x01(\x0b2&.device.power.ble.v1.SpiAutotestResult\x124\n\x0bg100_config\x18\x13 \x01(\x0b2\x1f.device.power.ble.v1.G100Config*\xca\x01\n\x11SpiAutotestStatus\x12#\n\x1fSPI_AUTOTEST_STATUS_UNSPECIFIED\x10\x00\x12#\n\x1fSPI_AUTOTEST_STATUS_NOT_STARTED\x10\x01\x12\x1f\n\x1bSPI_AUTOTEST_STATUS_RUNNING\x10\x02\x12#\n\x1fSPI_AUTOTEST_STATUS_FINISHED_OK\x10\x03\x12%\n!SPI_AUTOTEST_STATUS_ABORTED_ERROR\x10\x04*\xa3\x01\n\tSotaState\x12\x1a\n\x16SOTA_STATE_UNSPECIFIED\x10\x00\x12\x19\n\x15SOTA_STATE_UP_TO_DATE\x10\x01\x12\x18\n\x14SOTA_STATE_SCHEDULED\x10\x02\x12\x16\n\x12SOTA_STATE_PENDING\x10\x03\x12\x16\n\x12SOTA_STATE_WORKING\x10\x04\x12\x15\n\x11SOTA_STATE_FAILED\x10\x05*\xb7\x01\n\x0eCoreSotaStatus\x12 \n\x1cCORE_SOTA_STATUS_UNSPECIFIED\x10\x00\x12\x1f\n\x1bCORE_SOTA_STATUS_UP_TO_DATE\x10\x01\x12\x1f\n\x1bCORE_SOTA_STATUS_INSTALLING\x10\x02\x12$\n CORE_SOTA_STATUS_READY_TO_REBOOT\x10\x03\x12\x1b\n\x17CORE_SOTA_STATUS_FAILED\x10\x04*\xcb\x01\n\x13CmSotaControlStatus\x12&\n"CM_SOTA_CONTROL_STATUS_UNSPECIFIED\x10\x00\x12\x1f\n\x1bCM_SOTA_CONTROL_STATUS_IDLE\x10\x01\x12"\n\x1eCM_SOTA_CONTROL_STATUS_RUNNING\x10\x02\x12$\n CM_SOTA_CONTROL_STATUS_SUCCEEDED\x10\x03\x12!\n\x1dCM_SOTA_CONTROL_STATUS_FAILED\x10\x04*\\\n\x13BatteryManufacturer\x12$\n BATTERY_MANUFACTURER_UNSPECIFIED\x10\x00\x12\x1f\n\x1bBATTERY_MANUFACTURER_AMPACE\x10\x01*\x9b\x01\n\x1aFacilityPhaseConfiguration\x12,\n(FACILITY_PHASE_CONFIGURATION_UNSPECIFIED\x10\x00\x12\'\n#FACILITY_PHASE_CONFIGURATION_SINGLE\x10\x01\x12&\n"FACILITY_PHASE_CONFIGURATION_THREE\x10\x02*\xbd\x01\n\rInverterModel\x12\x1e\n\x1aINVERTER_MODEL_UNSPECIFIED\x10\x00\x12\x1a\n\x16INVERTER_MODEL_1P3680W\x10\x01\x12\x1a\n\x16INVERTER_MODEL_1P7360W\x10\x02\x12\x1b\n\x17INVERTER_MODEL_3P10000W\x10\x03\x12\x1b\n\x17INVERTER_MODEL_3P15000W\x10\x04\x12\x1a\n\x16INVERTER_MODEL_1P6000W\x10\x05B\xa1\x01\n\x13device.power.ble.v1B\x1bPowerInstallationStateProtoP\x01\xa2\x02\x03DPB\xaa\x02\x13Device.Power.Ble.V1\xca\x02\x13Device\\Power\\Ble\\V1\xe2\x02\x1fDevice\\Power\\Ble\\V1\\GPBMetadata\xea\x02\x16Device::Power::Ble::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.power.ble.v1.power_installation_state_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x13device.power.ble.v1B\x1bPowerInstallationStateProtoP\x01\xa2\x02\x03DPB\xaa\x02\x13Device.Power.Ble.V1\xca\x02\x13Device\\Power\\Ble\\V1\xe2\x02\x1fDevice\\Power\\Ble\\V1\\GPBMetadata\xea\x02\x16Device::Power::Ble::V1'
    _globals['_SPIAUTOTESTSTATUS']._serialized_start = 6026
    _globals['_SPIAUTOTESTSTATUS']._serialized_end = 6228
    _globals['_SOTASTATE']._serialized_start = 6231
    _globals['_SOTASTATE']._serialized_end = 6394
    _globals['_CORESOTASTATUS']._serialized_start = 6397
    _globals['_CORESOTASTATUS']._serialized_end = 6580
    _globals['_CMSOTACONTROLSTATUS']._serialized_start = 6583
    _globals['_CMSOTACONTROLSTATUS']._serialized_end = 6786
    _globals['_BATTERYMANUFACTURER']._serialized_start = 6788
    _globals['_BATTERYMANUFACTURER']._serialized_end = 6880
    _globals['_FACILITYPHASECONFIGURATION']._serialized_start = 6883
    _globals['_FACILITYPHASECONFIGURATION']._serialized_end = 7038
    _globals['_INVERTERMODEL']._serialized_start = 7041
    _globals['_INVERTERMODEL']._serialized_end = 7230
    _globals['_G100CONFIG']._serialized_start = 393
    _globals['_G100CONFIG']._serialized_end = 620
    _globals['_G100CONFIG_DISABLED']._serialized_start = 529
    _globals['_G100CONFIG_DISABLED']._serialized_end = 539
    _globals['_G100CONFIG_ENABLED']._serialized_start = 541
    _globals['_G100CONFIG_ENABLED']._serialized_end = 610
    _globals['_SPIAUTOTESTTESTCASE']._serialized_start = 623
    _globals['_SPIAUTOTESTTESTCASE']._serialized_end = 780
    _globals['_SPIAUTOTESTRESULT']._serialized_start = 783
    _globals['_SPIAUTOTESTRESULT']._serialized_end = 920
    _globals['_GRIDLIVE']._serialized_start = 923
    _globals['_GRIDLIVE']._serialized_end = 1823
    _globals['_GRIDLIVE_SINGLEPHASEGRIDSNAPSHOT']._serialized_start = 1091
    _globals['_GRIDLIVE_SINGLEPHASEGRIDSNAPSHOT']._serialized_end = 1209
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT']._serialized_start = 1212
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT']._serialized_end = 1813
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT_THREEPHASEGRIDCURRENT']._serialized_start = 1590
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT_THREEPHASEGRIDCURRENT']._serialized_end = 1661
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT_THREEPHASEGRIDLINEVOLTAGE']._serialized_start = 1663
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT_THREEPHASEGRIDLINEVOLTAGE']._serialized_end = 1738
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT_THREEPHASEGRIDPASESHIFT']._serialized_start = 1740
    _globals['_GRIDLIVE_THREEPHASEGRIDSNAPSHOT_THREEPHASEGRIDPASESHIFT']._serialized_end = 1813
    _globals['_PERIPHERALSOTASTATUS']._serialized_start = 1826
    _globals['_PERIPHERALSOTASTATUS']._serialized_end = 2012
    _globals['_DEVICESOTASTATUS']._serialized_start = 2014
    _globals['_DEVICESOTASTATUS']._serialized_end = 2093
    _globals['_SOTASTATUS']._serialized_start = 2096
    _globals['_SOTASTATUS']._serialized_end = 2245
    _globals['_RUNTIMECONFIGURATION']._serialized_start = 2248
    _globals['_RUNTIMECONFIGURATION']._serialized_end = 2547
    _globals['_IMPORTLIMIT']._serialized_start = 2549
    _globals['_IMPORTLIMIT']._serialized_end = 2630
    _globals['_EXPORTLIMIT']._serialized_start = 2632
    _globals['_EXPORTLIMIT']._serialized_end = 2713
    _globals['_ESO']._serialized_start = 2715
    _globals['_ESO']._serialized_end = 2761
    _globals['_BATTERYSETCONFIGURATION']._serialized_start = 2764
    _globals['_BATTERYSETCONFIGURATION']._serialized_end = 3067
    _globals['_BATTERYDISCOVERYDATA']._serialized_start = 3070
    _globals['_BATTERYDISCOVERYDATA']._serialized_end = 3329
    _globals['_BATTERYDATA']._serialized_start = 3332
    _globals['_BATTERYDATA']._serialized_end = 3476
    _globals['_PHOTOVOLTAICSSETCONFIGURATION']._serialized_start = 3478
    _globals['_PHOTOVOLTAICSSETCONFIGURATION']._serialized_end = 3588
    _globals['_PHOTOVOLTAICSDISCOVERYDATA']._serialized_start = 3590
    _globals['_PHOTOVOLTAICSDISCOVERYDATA']._serialized_end = 3703
    _globals['_PHOTOVOLTAICSDATA']._serialized_start = 3706
    _globals['_PHOTOVOLTAICSDATA']._serialized_end = 3868
    _globals['_INVERTERSETCONFIGURATION']._serialized_start = 3871
    _globals['_INVERTERSETCONFIGURATION']._serialized_end = 4000
    _globals['_INVERTERDISCOVERYDATA']._serialized_start = 4003
    _globals['_INVERTERDISCOVERYDATA']._serialized_end = 4135
    _globals['_INVERTERDATA']._serialized_start = 4138
    _globals['_INVERTERDATA']._serialized_end = 4285
    _globals['_POWERDEVICES']._serialized_start = 4288
    _globals['_POWERDEVICES']._serialized_end = 4471
    _globals['_SOTASCHEDULE']._serialized_start = 4473
    _globals['_SOTASCHEDULE']._serialized_end = 4545
    _globals['_FACILITYCONFIGURATION']._serialized_start = 4548
    _globals['_FACILITYCONFIGURATION']._serialized_end = 4721
    _globals['_INTERPRETEDINVERTER']._serialized_start = 4723
    _globals['_INTERPRETEDINVERTER']._serialized_end = 4826
    _globals['_CORECONNECTION']._serialized_start = 4828
    _globals['_CORECONNECTION']._serialized_end = 4921
    _globals['_POWERINSTALLATIONSTATE']._serialized_start = 4924
    _globals['_POWERINSTALLATIONSTATE']._serialized_end = 6023