"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import app_constants_service_pb2 as client_dot_v1_dot_app__constants__service__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in client/v1/app_constants_service_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class AppConstantsServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.GetAppConstants = channel.unary_unary('/client.v1.AppConstantsService/GetAppConstants', request_serializer=client_dot_v1_dot_app__constants__service__pb2.GetAppConstantsRequest.SerializeToString, response_deserializer=client_dot_v1_dot_app__constants__service__pb2.GetAppConstantsResponse.FromString, _registered_method=True)

class AppConstantsServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def GetAppConstants(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_AppConstantsServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'GetAppConstants': grpc.unary_unary_rpc_method_handler(servicer.GetAppConstants, request_deserializer=client_dot_v1_dot_app__constants__service__pb2.GetAppConstantsRequest.FromString, response_serializer=client_dot_v1_dot_app__constants__service__pb2.GetAppConstantsResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('client.v1.AppConstantsService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('client.v1.AppConstantsService', rpc_method_handlers)

class AppConstantsService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def GetAppConstants(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/client.v1.AppConstantsService/GetAppConstants', client_dot_v1_dot_app__constants__service__pb2.GetAppConstantsRequest.SerializeToString, client_dot_v1_dot_app__constants__service__pb2.GetAppConstantsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)