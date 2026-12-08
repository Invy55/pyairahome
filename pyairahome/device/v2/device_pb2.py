"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/v2/device.proto')
_sym_db = _symbol_database.Default()
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
from ..v1 import device_identifier_pb2 as device_dot_v1_dot_device__identifier__pb2
from ..v1 import certificate_pb2 as device_dot_v1_dot_certificate__pb2
from ..heat_pump.util.v1 import water_tank_size_pb2 as device_dot_heat__pump_dot_util_dot_v1_dot_water__tank__size__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x16device/v2/device.proto\x12\tdevice.v2\x1a\x1fgoogle/protobuf/timestamp.proto\x1a!device/v1/device_identifier.proto\x1a\x1bdevice/v1/certificate.proto\x1a.device/heat_pump/util/v1/water_tank_size.proto"M\n\x0fHeatPumpDetails\x12:\n\ttank_size\x18\x01 \x01(\x0e2\'.device.heat_pump.util.v1.WaterTankSize"8\n\tCmDetails\x12+\n\x0bcertificate\x18\x01 \x01(\x0b2\x16.device.v1.Certificate"~\n\rDeviceDetails\x12*\n\ncm_details\x18\x01 \x01(\x0b2\x14.device.v2.CmDetailsH\x00\x127\n\x11heat_pump_details\x18\x02 \x01(\x0b2\x1a.device.v2.HeatPumpDetailsH\x00B\x08\n\x06group0"\x98\x01\n\x06Device\x12.\n\tdevice_id\x18\x01 \x01(\x0b2\x1b.device.v1.DeviceIdentifier\x123\n\x0fcommissioned_at\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp\x12)\n\x07details\x18\x03 \x01(\x0b2\x18.device.v2.DeviceDetailsB]\n\tdevice.v2B\x0bDeviceProtoP\x01\xa2\x02\x03DXX\xaa\x02\tDevice.V2\xca\x02\tDevice\\V2\xe2\x02\x15Device\\V2\\GPBMetadata\xea\x02\nDevice::V2b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.v2.device_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\tdevice.v2B\x0bDeviceProtoP\x01\xa2\x02\x03DXX\xaa\x02\tDevice.V2\xca\x02\tDevice\\V2\xe2\x02\x15Device\\V2\\GPBMetadata\xea\x02\nDevice::V2'
    _globals['_HEATPUMPDETAILS']._serialized_start = 182
    _globals['_HEATPUMPDETAILS']._serialized_end = 259
    _globals['_CMDETAILS']._serialized_start = 261
    _globals['_CMDETAILS']._serialized_end = 317
    _globals['_DEVICEDETAILS']._serialized_start = 319
    _globals['_DEVICEDETAILS']._serialized_end = 445
    _globals['_DEVICE']._serialized_start = 448
    _globals['_DEVICE']._serialized_end = 600