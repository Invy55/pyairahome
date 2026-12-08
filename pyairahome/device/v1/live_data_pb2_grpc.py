"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import live_data_pb2 as device_dot_v1_dot_live__data__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in device/v1/live_data_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class LiveDataServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.StreamLiveData = channel.unary_stream('/device.v1.LiveDataService/StreamLiveData', request_serializer=device_dot_v1_dot_live__data__pb2.StreamLiveDataRequest.SerializeToString, response_deserializer=device_dot_v1_dot_live__data__pb2.StreamLiveDataResponse.FromString, _registered_method=True)

class LiveDataServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def StreamLiveData(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_LiveDataServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'StreamLiveData': grpc.unary_stream_rpc_method_handler(servicer.StreamLiveData, request_deserializer=device_dot_v1_dot_live__data__pb2.StreamLiveDataRequest.FromString, response_serializer=device_dot_v1_dot_live__data__pb2.StreamLiveDataResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('device.v1.LiveDataService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('device.v1.LiveDataService', rpc_method_handlers)

class LiveDataService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def StreamLiveData(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_stream(request, target, '/device.v1.LiveDataService/StreamLiveData', device_dot_v1_dot_live__data__pb2.StreamLiveDataRequest.SerializeToString, device_dot_v1_dot_live__data__pb2.StreamLiveDataResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)