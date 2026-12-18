"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/heat_pump/command/v1/command_progress.proto')
_sym_db = _symbol_database.Default()
from .....util.v1 import uuid_pb2 as util_dot_v1_dot_uuid__pb2
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
from google.protobuf import empty_pb2 as google_dot_protobuf_dot_empty__pb2
from . import modbus_pb2 as device_dot_heat__pump_dot_command_dot_v1_dot_modbus__pb2
from . import command_error_pb2 as device_dot_heat__pump_dot_command_dot_v1_dot_command__error__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n2device/heat_pump/command/v1/command_progress.proto\x12\x1bdevice.heat_pump.command.v1\x1a\x12util/v1/uuid.proto\x1a\x1fgoogle/protobuf/timestamp.proto\x1a\x1bgoogle/protobuf/empty.proto\x1a(device/heat_pump/command/v1/modbus.proto\x1a/device/heat_pump/command/v1/command_error.proto"\x18\n\x16PowerInstallationState"\x07\n\x05state"\xc8\x05\n\x0fCommandProgress\x12!\n\ncommand_id\x18\x01 \x01(\x0b2\r.util.v1.Uuid\x12(\n\x04time\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp\x129\n\x15aws_iot_received_time\x18\r \x01(\x0b2\x1a.google.protobuf.Timestamp\x12*\n\x08received\x18\x03 \x01(\x0b2\x16.google.protobuf.EmptyH\x00\x12:\n\x05error\x18\x05 \x01(\x0b2).device.heat_pump.command.v1.CommandErrorH\x00\x12+\n\tsucceeded\x18\x06 \x01(\x0b2\x16.google.protobuf.EmptyH\x00\x12&\n\x04sent\x18\x07 \x01(\x0b2\x16.google.protobuf.EmptyH\x00\x121\n\x0ffile_downloaded\x18\x08 \x01(\x0b2\x16.google.protobuf.EmptyH\x00\x12/\n\rfile_uploaded\x18\t \x01(\x0b2\x16.google.protobuf.EmptyH\x00\x12/\n\rfile_verified\x18\n \x01(\x0b2\x16.google.protobuf.EmptyH\x00\x120\n\x0efile_installed\x18\x0b \x01(\x0b2\x16.google.protobuf.EmptyH\x00\x12F\n\x0fmodbus_response\x18\x0c \x01(\x0b2+.device.heat_pump.command.v1.ModbusResponseH\x00\x12W\n\x18power_installation_state\x18\x0e \x01(\x0b23.device.heat_pump.command.v1.PowerInstallationStateH\x00B\x08\n\x06group0B\xbe\x01\n\x1bdevice.heat_pump.command.v1B\x14CommandProgressProtoP\x01\xa2\x02\x03DHC\xaa\x02\x1aDevice.HeatPump.Command.V1\xca\x02\x1aDevice\\HeatPump\\Command\\V1\xe2\x02&Device\\HeatPump\\Command\\V1\\GPBMetadata\xea\x02\x1dDevice::HeatPump::Command::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.heat_pump.command.v1.command_progress_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x1bdevice.heat_pump.command.v1B\x14CommandProgressProtoP\x01\xa2\x02\x03DHC\xaa\x02\x1aDevice.HeatPump.Command.V1\xca\x02\x1aDevice\\HeatPump\\Command\\V1\xe2\x02&Device\\HeatPump\\Command\\V1\\GPBMetadata\xea\x02\x1dDevice::HeatPump::Command::V1'
    _globals['_POWERINSTALLATIONSTATE']._serialized_start = 256
    _globals['_POWERINSTALLATIONSTATE']._serialized_end = 280
    _globals['_STATE']._serialized_start = 282
    _globals['_STATE']._serialized_end = 289
    _globals['_COMMANDPROGRESS']._serialized_start = 292
    _globals['_COMMANDPROGRESS']._serialized_end = 1004