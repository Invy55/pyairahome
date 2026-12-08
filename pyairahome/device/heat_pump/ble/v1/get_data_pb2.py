"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/heat_pump/ble/v1/get_data.proto')
_sym_db = _symbol_database.Default()
from .....util.v1 import uuid_pb2 as util_dot_v1_dot_uuid__pb2
from ....power.ble.v1 import power_installation_state_pb2 as device_dot_power_dot_ble_dot_v1_dot_power__installation__state__pb2
from ...state.v1 import state_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_state__pb2
from ...config.v1.ccv.v1 import ccv_config_pb2 as device_dot_heat__pump_dot_config_dot_v1_dot_ccv_dot_v1_dot_ccv__config__pb2
from . import wifi_networks_pb2 as device_dot_heat__pump_dot_ble_dot_v1_dot_wifi__networks__pb2
from . import thread_network_graph_pb2 as device_dot_heat__pump_dot_ble_dot_v1_dot_thread__network__graph__pb2
from . import system_check_state_pb2 as device_dot_heat__pump_dot_ble_dot_v1_dot_system__check__state__pb2
from . import main_pump_flow_pb2 as device_dot_heat__pump_dot_ble_dot_v1_dot_main__pump__flow__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n&device/heat_pump/ble/v1/get_data.proto\x12\x17device.heat_pump.ble.v1\x1a\x12util/v1/uuid.proto\x1a2device/power/ble/v1/power_installation_state.proto\x1a%device/heat_pump/state/v1/state.proto\x1a2device/heat_pump/config/v1/ccv/v1/ccv_config.proto\x1a+device/heat_pump/ble/v1/wifi_networks.proto\x1a2device/heat_pump/ble/v1/thread_network_graph.proto\x1a0device/heat_pump/ble/v1/system_check_state.proto\x1a,device/heat_pump/ble/v1/main_pump_flow.proto"\xa9\x04\n\x0cDataResponse\x129\n\x05error\x18\x05 \x01(\x0e2*.device.heat_pump.ble.v1.DataResponseError\x121\n\x05state\x18\x01 \x01(\x0b2 .device.heat_pump.state.v1.StateH\x00\x12G\n\x12system_check_state\x18\x02 \x01(\x0b2).device.heat_pump.ble.v1.SystemCheckStateH\x00\x12:\n\tflow_data\x18\x03 \x01(\x0b2%.device.heat_pump.ble.v1.MainPumpFlowH\x00\x12>\n\rwifi_networks\x18\x04 \x01(\x0b2%.device.heat_pump.ble.v1.WifiNetworksH\x00\x12>\n\x06config\x18\x06 \x01(\x0b2,.device.heat_pump.config.v1.ccv.v1.CcvConfigH\x00\x12O\n\x18power_installation_state\x18\x07 \x01(\x0b2+.device.power.ble.v1.PowerInstallationStateH\x00\x12K\n\x14thread_network_graph\x18\x08 \x01(\x0b2+.device.heat_pump.ble.v1.ThreadNetworkGraphH\x00B\x08\n\x06group0"b\n\x07GetData\x12!\n\nmessage_id\x18\x01 \x01(\x0b2\r.util.v1.Uuid\x124\n\tdata_type\x18\x02 \x01(\x0e2!.device.heat_pump.ble.v1.DataType*\xaa\x01\n\x11DataResponseError\x12#\n\x1fDATA_RESPONSE_ERROR_UNSPECIFIED\x10\x00\x12%\n!DATA_RESPONSE_ERROR_NOT_SUPPORTED\x10\x01\x12%\n!DATA_RESPONSE_ERROR_NOT_AVAILABLE\x10\x02\x12"\n\x1eDATA_RESPONSE_ERROR_READ_ERROR\x10\x03*\xfb\x01\n\x08DataType\x12\x19\n\x15DATA_TYPE_UNSPECIFIED\x10\x00\x12\x13\n\x0fDATA_TYPE_STATE\x10\x01\x12 \n\x1cDATA_TYPE_SYSTEM_CHECK_STATE\x10\x02\x12\x17\n\x13DATA_TYPE_FLOW_DATA\x10\x03\x12\x1b\n\x17DATA_TYPE_WIFI_NETWORKS\x10\x04\x12\x1b\n\x17DATA_TYPE_CONFIGURATION\x10\x05\x12&\n"DATA_TYPE_POWER_INSTALLATION_STATE\x10\x06\x12"\n\x1eDATA_TYPE_THREAD_NETWORK_GRAPH\x10\x07B\xa2\x01\n\x17device.heat_pump.ble.v1B\x0cGetDataProtoP\x01\xa2\x02\x03DHB\xaa\x02\x16Device.HeatPump.Ble.V1\xca\x02\x16Device\\HeatPump\\Ble\\V1\xe2\x02"Device\\HeatPump\\Ble\\V1\\GPBMetadata\xea\x02\x19Device::HeatPump::Ble::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.heat_pump.ble.v1.get_data_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x17device.heat_pump.ble.v1B\x0cGetDataProtoP\x01\xa2\x02\x03DHB\xaa\x02\x16Device.HeatPump.Ble.V1\xca\x02\x16Device\\HeatPump\\Ble\\V1\xe2\x02"Device\\HeatPump\\Ble\\V1\\GPBMetadata\xea\x02\x19Device::HeatPump::Ble::V1'
    _globals['_DATARESPONSEERROR']._serialized_start = 1080
    _globals['_DATARESPONSEERROR']._serialized_end = 1250
    _globals['_DATATYPE']._serialized_start = 1253
    _globals['_DATATYPE']._serialized_end = 1504
    _globals['_DATARESPONSE']._serialized_start = 424
    _globals['_DATARESPONSE']._serialized_end = 977
    _globals['_GETDATA']._serialized_start = 979
    _globals['_GETDATA']._serialized_end = 1077