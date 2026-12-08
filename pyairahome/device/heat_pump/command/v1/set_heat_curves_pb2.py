"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/heat_pump/command/v1/set_heat_curves.proto')
_sym_db = _symbol_database.Default()
from ...config.v1.ccv.v1 import heat_curve_pb2 as device_dot_heat__pump_dot_config_dot_v1_dot_ccv_dot_v1_dot_heat__curve__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n1device/heat_pump/command/v1/set_heat_curves.proto\x12\x1bdevice.heat_pump.command.v1\x1a2device/heat_pump/config/v1/ccv/v1/heat_curve.proto"\xa9\x01\n\rSetHeatCurves\x12K\n\x06zone_1\x18\x01 \x01(\x0b2;.device.heat_pump.config.v1.ccv.v1.PiecewiseLinearHeatCurve\x12K\n\x06zone_2\x18\x02 \x01(\x0b2;.device.heat_pump.config.v1.ccv.v1.PiecewiseLinearHeatCurveB\xbc\x01\n\x1bdevice.heat_pump.command.v1B\x12SetHeatCurvesProtoP\x01\xa2\x02\x03DHC\xaa\x02\x1aDevice.HeatPump.Command.V1\xca\x02\x1aDevice\\HeatPump\\Command\\V1\xe2\x02&Device\\HeatPump\\Command\\V1\\GPBMetadata\xea\x02\x1dDevice::HeatPump::Command::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.heat_pump.command.v1.set_heat_curves_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x1bdevice.heat_pump.command.v1B\x12SetHeatCurvesProtoP\x01\xa2\x02\x03DHC\xaa\x02\x1aDevice.HeatPump.Command.V1\xca\x02\x1aDevice\\HeatPump\\Command\\V1\xe2\x02&Device\\HeatPump\\Command\\V1\\GPBMetadata\xea\x02\x1dDevice::HeatPump::Command::V1'
    _globals['_SETHEATCURVES']._serialized_start = 135
    _globals['_SETHEATCURVES']._serialized_end = 304