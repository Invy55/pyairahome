"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/v2/devices.proto')
_sym_db = _symbol_database.Default()
from ...util.v2 import uuid_pb2 as util_dot_v2_dot_uuid__pb2
from ...util.v1 import uuid_pb2 as util_dot_v1_dot_uuid__pb2
from . import device_pb2 as device_dot_v2_dot_device__pb2
from ..v1 import online_pb2 as device_dot_v1_dot_online__pb2
from ..heat_pump.state.v1 import state_pb2 as device_dot_heat__pump_dot_state_dot_v1_dot_state__pb2
from ..heat_pump.command.v1 import command_pb2 as device_dot_heat__pump_dot_command_dot_v1_dot_command__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x17device/v2/devices.proto\x12\tdevice.v2\x1a\x12util/v2/uuid.proto\x1a\x12util/v1/uuid.proto\x1a\x16device/v2/device.proto\x1a\x16device/v1/online.proto\x1a%device/heat_pump/state/v1/state.proto\x1a)device/heat_pump/command/v1/command.proto"8\n\x13SendCommandResponse\x12!\n\ncommand_id\x18\x01 \x01(\x0b2\r.util.v1.Uuid"p\n\x12SendCommandRequest\x125\n\x07command\x18\x01 \x01(\x0b2$.device.heat_pump.command.v1.Command\x12#\n\x0chousehold_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid"i\n\x10GetStateResponse\x12/\n\x05state\x18\x01 \x01(\x0b2 .device.heat_pump.state.v1.State\x12$\n\tcm_online\x18\x02 \x01(\x0b2\x11.device.v1.Online"6\n\x0fGetStateRequest\x12#\n\x0chousehold_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid"8\n\x12GetDevicesResponse\x12"\n\x07devices\x18\x01 \x03(\x0b2\x11.device.v2.Device"8\n\x11GetDevicesRequest\x12#\n\x0chousehold_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid2\xee\x01\n\x0eDevicesService\x12C\n\x08GetState\x12\x1a.device.v2.GetStateRequest\x1a\x1b.device.v2.GetStateResponse\x12I\n\nGetDevices\x12\x1c.device.v2.GetDevicesRequest\x1a\x1d.device.v2.GetDevicesResponse\x12L\n\x0bSendCommand\x12\x1d.device.v2.SendCommandRequest\x1a\x1e.device.v2.SendCommandResponseB^\n\tdevice.v2B\x0cDevicesProtoP\x01\xa2\x02\x03DXX\xaa\x02\tDevice.V2\xca\x02\tDevice\\V2\xe2\x02\x15Device\\V2\\GPBMetadata\xea\x02\nDevice::V2b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.v2.devices_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\tdevice.v2B\x0cDevicesProtoP\x01\xa2\x02\x03DXX\xaa\x02\tDevice.V2\xca\x02\tDevice\\V2\xe2\x02\x15Device\\V2\\GPBMetadata\xea\x02\nDevice::V2'
    _globals['_SENDCOMMANDRESPONSE']._serialized_start = 208
    _globals['_SENDCOMMANDRESPONSE']._serialized_end = 264
    _globals['_SENDCOMMANDREQUEST']._serialized_start = 266
    _globals['_SENDCOMMANDREQUEST']._serialized_end = 378
    _globals['_GETSTATERESPONSE']._serialized_start = 380
    _globals['_GETSTATERESPONSE']._serialized_end = 485
    _globals['_GETSTATEREQUEST']._serialized_start = 487
    _globals['_GETSTATEREQUEST']._serialized_end = 541
    _globals['_GETDEVICESRESPONSE']._serialized_start = 543
    _globals['_GETDEVICESRESPONSE']._serialized_end = 599
    _globals['_GETDEVICESREQUEST']._serialized_start = 601
    _globals['_GETDEVICESREQUEST']._serialized_end = 657
    _globals['_DEVICESSERVICE']._serialized_start = 660
    _globals['_DEVICESSERVICE']._serialized_end = 898