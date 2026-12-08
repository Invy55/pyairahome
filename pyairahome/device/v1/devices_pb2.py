"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'device/v1/devices.proto')
_sym_db = _symbol_database.Default()
from . import device_identifier_pb2 as device_dot_v1_dot_device__identifier__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x17device/v1/devices.proto\x12\tdevice.v1\x1a!device/v1/device_identifier.proto"t\n\x1eGetPhotovoltaicDetailsResponse\x12\x18\n\x10software_version\x18\x01 \x01(\t\x12\x19\n\x11power_rating_watt\x18\x03 \x01(\x02\x12\x1d\n\x15power_rating_watt_int\x18\x04 \x01(\x05"H\n\x1dGetPhotovoltaicDetailsRequest\x12\'\n\x02id\x18\x01 \x01(\x0b2\x1b.device.v1.DeviceIdentifier"\xd0\x01\n\x19GetBatteryDetailsResponse\x12\x18\n\x10software_version\x18\x01 \x01(\t\x12\x1d\n\x15power_rating_watt_int\x18\x03 \x01(\x05\x12!\n\x19capacity_rating_watt_hour\x18\x04 \x01(\x02\x12\x15\n\rc_rate_rating\x18\x05 \x01(\x02\x12%\n\x1dcapacity_rating_watt_hour_int\x18\x06 \x01(\x05\x12\x19\n\x11number_of_modules\x18\x07 \x01(\x05"C\n\x18GetBatteryDetailsRequest\x12\'\n\x02id\x18\x01 \x01(\x0b2\x1b.device.v1.DeviceIdentifier"\xbb\x01\n\x0fInverterDetails\x12\x18\n\x10software_version\x18\x01 \x01(\t\x12\x12\n\nproduct_id\x18\x02 \x01(\t\x12\x1d\n\x15power_rating_watt_int\x18\x03 \x01(\x05\x12\x1d\n\x15current_rating_ampere\x18\x04 \x01(\x02\x12\x1d\n\x15export_limit_watt_int\x18\x05 \x01(\r\x12\x1d\n\x15import_limit_watt_int\x18\x06 \x01(\r",\n\x10PowerCoreDetails\x12\x18\n\x10software_version\x18\x01 \x01(\t"u\n\x1aGetPowerHubDetailsResponse\x12)\n\x04core\x18\x01 \x01(\x0b2\x1b.device.v1.PowerCoreDetails\x12,\n\x08inverter\x18\x02 \x01(\x0b2\x1a.device.v1.InverterDetails"D\n\x19GetPowerHubDetailsRequest\x12\'\n\x02id\x18\x01 \x01(\x0b2\x1b.device.v1.DeviceIdentifier2\xc2\x02\n\x0eDevicesService\x12a\n\x12GetPowerHubDetails\x12$.device.v1.GetPowerHubDetailsRequest\x1a%.device.v1.GetPowerHubDetailsResponse\x12^\n\x11GetBatteryDetails\x12#.device.v1.GetBatteryDetailsRequest\x1a$.device.v1.GetBatteryDetailsResponse\x12m\n\x16GetPhotovoltaicDetails\x12(.device.v1.GetPhotovoltaicDetailsRequest\x1a).device.v1.GetPhotovoltaicDetailsResponseB^\n\tdevice.v1B\x0cDevicesProtoP\x01\xa2\x02\x03DXX\xaa\x02\tDevice.V1\xca\x02\tDevice\\V1\xe2\x02\x15Device\\V1\\GPBMetadata\xea\x02\nDevice::V1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'device.v1.devices_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\tdevice.v1B\x0cDevicesProtoP\x01\xa2\x02\x03DXX\xaa\x02\tDevice.V1\xca\x02\tDevice\\V1\xe2\x02\x15Device\\V1\\GPBMetadata\xea\x02\nDevice::V1'
    _globals['_GETPHOTOVOLTAICDETAILSRESPONSE']._serialized_start = 73
    _globals['_GETPHOTOVOLTAICDETAILSRESPONSE']._serialized_end = 189
    _globals['_GETPHOTOVOLTAICDETAILSREQUEST']._serialized_start = 191
    _globals['_GETPHOTOVOLTAICDETAILSREQUEST']._serialized_end = 263
    _globals['_GETBATTERYDETAILSRESPONSE']._serialized_start = 266
    _globals['_GETBATTERYDETAILSRESPONSE']._serialized_end = 474
    _globals['_GETBATTERYDETAILSREQUEST']._serialized_start = 476
    _globals['_GETBATTERYDETAILSREQUEST']._serialized_end = 543
    _globals['_INVERTERDETAILS']._serialized_start = 546
    _globals['_INVERTERDETAILS']._serialized_end = 733
    _globals['_POWERCOREDETAILS']._serialized_start = 735
    _globals['_POWERCOREDETAILS']._serialized_end = 779
    _globals['_GETPOWERHUBDETAILSRESPONSE']._serialized_start = 781
    _globals['_GETPOWERHUBDETAILSRESPONSE']._serialized_end = 898
    _globals['_GETPOWERHUBDETAILSREQUEST']._serialized_start = 900
    _globals['_GETPOWERHUBDETAILSREQUEST']._serialized_end = 968
    _globals['_DEVICESSERVICE']._serialized_start = 971
    _globals['_DEVICESSERVICE']._serialized_end = 1293