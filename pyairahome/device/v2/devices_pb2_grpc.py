"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import devices_pb2 as device_dot_v2_dot_devices__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in device/v2/devices_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class DevicesServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.GetState = channel.unary_unary('/device.v2.DevicesService/GetState', request_serializer=device_dot_v2_dot_devices__pb2.GetStateRequest.SerializeToString, response_deserializer=device_dot_v2_dot_devices__pb2.GetStateResponse.FromString, _registered_method=True)
        self.GetDevices = channel.unary_unary('/device.v2.DevicesService/GetDevices', request_serializer=device_dot_v2_dot_devices__pb2.GetDevicesRequest.SerializeToString, response_deserializer=device_dot_v2_dot_devices__pb2.GetDevicesResponse.FromString, _registered_method=True)
        self.SendCommand = channel.unary_unary('/device.v2.DevicesService/SendCommand', request_serializer=device_dot_v2_dot_devices__pb2.SendCommandRequest.SerializeToString, response_deserializer=device_dot_v2_dot_devices__pb2.SendCommandResponse.FromString, _registered_method=True)

class DevicesServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def GetState(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetDevices(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def SendCommand(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_DevicesServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'GetState': grpc.unary_unary_rpc_method_handler(servicer.GetState, request_deserializer=device_dot_v2_dot_devices__pb2.GetStateRequest.FromString, response_serializer=device_dot_v2_dot_devices__pb2.GetStateResponse.SerializeToString), 'GetDevices': grpc.unary_unary_rpc_method_handler(servicer.GetDevices, request_deserializer=device_dot_v2_dot_devices__pb2.GetDevicesRequest.FromString, response_serializer=device_dot_v2_dot_devices__pb2.GetDevicesResponse.SerializeToString), 'SendCommand': grpc.unary_unary_rpc_method_handler(servicer.SendCommand, request_deserializer=device_dot_v2_dot_devices__pb2.SendCommandRequest.FromString, response_serializer=device_dot_v2_dot_devices__pb2.SendCommandResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('device.v2.DevicesService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('device.v2.DevicesService', rpc_method_handlers)

class DevicesService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def GetState(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/device.v2.DevicesService/GetState', device_dot_v2_dot_devices__pb2.GetStateRequest.SerializeToString, device_dot_v2_dot_devices__pb2.GetStateResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetDevices(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/device.v2.DevicesService/GetDevices', device_dot_v2_dot_devices__pb2.GetDevicesRequest.SerializeToString, device_dot_v2_dot_devices__pb2.GetDevicesResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def SendCommand(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/device.v2.DevicesService/SendCommand', device_dot_v2_dot_devices__pb2.SendCommandRequest.SerializeToString, device_dot_v2_dot_devices__pb2.SendCommandResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)