"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import service_pb2 as device_dot_heat__pump_dot_cloud_dot_v1_dot_service__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in device/heat_pump/cloud/v1/service_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class HeatPumpCloudServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.StreamCommandProgress = channel.unary_stream('/device.heat_pump.cloud.v1.HeatPumpCloudService/StreamCommandProgress', request_serializer=device_dot_heat__pump_dot_cloud_dot_v1_dot_service__pb2.StreamCommandProgressRequest.SerializeToString, response_deserializer=device_dot_heat__pump_dot_cloud_dot_v1_dot_service__pb2.StreamCommandProgressResponse.FromString, _registered_method=True)

class HeatPumpCloudServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def StreamCommandProgress(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_HeatPumpCloudServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'StreamCommandProgress': grpc.unary_stream_rpc_method_handler(servicer.StreamCommandProgress, request_deserializer=device_dot_heat__pump_dot_cloud_dot_v1_dot_service__pb2.StreamCommandProgressRequest.FromString, response_serializer=device_dot_heat__pump_dot_cloud_dot_v1_dot_service__pb2.StreamCommandProgressResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('device.heat_pump.cloud.v1.HeatPumpCloudService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('device.heat_pump.cloud.v1.HeatPumpCloudService', rpc_method_handlers)

class HeatPumpCloudService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def StreamCommandProgress(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_stream(request, target, '/device.heat_pump.cloud.v1.HeatPumpCloudService/StreamCommandProgress', device_dot_heat__pump_dot_cloud_dot_v1_dot_service__pb2.StreamCommandProgressRequest.SerializeToString, device_dot_heat__pump_dot_cloud_dot_v1_dot_service__pb2.StreamCommandProgressResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)