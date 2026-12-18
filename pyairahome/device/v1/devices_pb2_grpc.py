"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import devices_pb2 as device_dot_v1_dot_devices__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in device/v1/devices_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class DevicesServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.GetPowerHubDetails = channel.unary_unary('/device.v1.DevicesService/GetPowerHubDetails', request_serializer=device_dot_v1_dot_devices__pb2.GetPowerHubDetailsRequest.SerializeToString, response_deserializer=device_dot_v1_dot_devices__pb2.GetPowerHubDetailsResponse.FromString, _registered_method=True)
        self.GetBatteryDetails = channel.unary_unary('/device.v1.DevicesService/GetBatteryDetails', request_serializer=device_dot_v1_dot_devices__pb2.GetBatteryDetailsRequest.SerializeToString, response_deserializer=device_dot_v1_dot_devices__pb2.GetBatteryDetailsResponse.FromString, _registered_method=True)
        self.GetPhotovoltaicDetails = channel.unary_unary('/device.v1.DevicesService/GetPhotovoltaicDetails', request_serializer=device_dot_v1_dot_devices__pb2.GetPhotovoltaicDetailsRequest.SerializeToString, response_deserializer=device_dot_v1_dot_devices__pb2.GetPhotovoltaicDetailsResponse.FromString, _registered_method=True)

class DevicesServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def GetPowerHubDetails(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetBatteryDetails(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetPhotovoltaicDetails(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_DevicesServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'GetPowerHubDetails': grpc.unary_unary_rpc_method_handler(servicer.GetPowerHubDetails, request_deserializer=device_dot_v1_dot_devices__pb2.GetPowerHubDetailsRequest.FromString, response_serializer=device_dot_v1_dot_devices__pb2.GetPowerHubDetailsResponse.SerializeToString), 'GetBatteryDetails': grpc.unary_unary_rpc_method_handler(servicer.GetBatteryDetails, request_deserializer=device_dot_v1_dot_devices__pb2.GetBatteryDetailsRequest.FromString, response_serializer=device_dot_v1_dot_devices__pb2.GetBatteryDetailsResponse.SerializeToString), 'GetPhotovoltaicDetails': grpc.unary_unary_rpc_method_handler(servicer.GetPhotovoltaicDetails, request_deserializer=device_dot_v1_dot_devices__pb2.GetPhotovoltaicDetailsRequest.FromString, response_serializer=device_dot_v1_dot_devices__pb2.GetPhotovoltaicDetailsResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('device.v1.DevicesService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('device.v1.DevicesService', rpc_method_handlers)

class DevicesService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def GetPowerHubDetails(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/device.v1.DevicesService/GetPowerHubDetails', device_dot_v1_dot_devices__pb2.GetPowerHubDetailsRequest.SerializeToString, device_dot_v1_dot_devices__pb2.GetPowerHubDetailsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetBatteryDetails(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/device.v1.DevicesService/GetBatteryDetails', device_dot_v1_dot_devices__pb2.GetBatteryDetailsRequest.SerializeToString, device_dot_v1_dot_devices__pb2.GetBatteryDetailsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetPhotovoltaicDetails(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/device.v1.DevicesService/GetPhotovoltaicDetails', device_dot_v1_dot_devices__pb2.GetPhotovoltaicDetailsRequest.SerializeToString, device_dot_v1_dot_devices__pb2.GetPhotovoltaicDetailsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)