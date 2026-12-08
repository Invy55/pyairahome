"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/heat_pump/cloud/v1/service.proto')
_sym_db = _symbol_database.Default()
from .....util.v1 import uuid_pb2 as util_dot_v1_dot_uuid__pb2
from ...command.v1 import command_progress_pb2 as device_dot_heat__pump_dot_command_dot_v1_dot_command__progress__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\'device/heat_pump/cloud/v1/service.proto\x12\x19device.heat_pump.cloud.v1\x1a\x12util/v1/uuid.proto\x1a2device/heat_pump/command/v1/command_progress.proto"g\n\x1dStreamCommandProgressResponse\x12F\n\x10command_progress\x18\x01 \x01(\x0b2,.device.heat_pump.command.v1.CommandProgress"A\n\x1cStreamCommandProgressRequest\x12!\n\ncommand_id\x18\x01 \x01(\x0b2\r.util.v1.Uuid2\xa5\x01\n\x14HeatPumpCloudService\x12\x8c\x01\n\x15StreamCommandProgress\x127.device.heat_pump.cloud.v1.StreamCommandProgressRequest\x1a8.device.heat_pump.cloud.v1.StreamCommandProgressResponse0\x01B\xac\x01\n\x19device.heat_pump.cloud.v1B\x0cServiceProtoP\x01\xa2\x02\x03DHC\xaa\x02\x18Device.HeatPump.Cloud.V1\xca\x02\x18Device\\HeatPump\\Cloud\\V1\xe2\x02$Device\\HeatPump\\Cloud\\V1\\GPBMetadata\xea\x02\x1bDevice::HeatPump::Cloud::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.heat_pump.cloud.v1.service_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x19device.heat_pump.cloud.v1B\x0cServiceProtoP\x01\xa2\x02\x03DHC\xaa\x02\x18Device.HeatPump.Cloud.V1\xca\x02\x18Device\\HeatPump\\Cloud\\V1\xe2\x02$Device\\HeatPump\\Cloud\\V1\\GPBMetadata\xea\x02\x1bDevice::HeatPump::Cloud::V1'
    _globals['_STREAMCOMMANDPROGRESSRESPONSE']._serialized_start = 142
    _globals['_STREAMCOMMANDPROGRESSRESPONSE']._serialized_end = 245
    _globals['_STREAMCOMMANDPROGRESSREQUEST']._serialized_start = 247
    _globals['_STREAMCOMMANDPROGRESSREQUEST']._serialized_end = 312
    _globals['_HEATPUMPCLOUDSERVICE']._serialized_start = 315
    _globals['_HEATPUMPCLOUDSERVICE']._serialized_end = 480