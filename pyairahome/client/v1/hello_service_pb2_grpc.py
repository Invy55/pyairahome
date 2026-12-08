"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import hello_service_pb2 as client_dot_v1_dot_hello__service__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in client/v1/hello_service_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class HelloServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.Hello = channel.unary_unary('/client.v1.HelloService/Hello', request_serializer=client_dot_v1_dot_hello__service__pb2.HelloRequest.SerializeToString, response_deserializer=client_dot_v1_dot_hello__service__pb2.HelloResponse.FromString, _registered_method=True)

class HelloServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def Hello(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_HelloServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'Hello': grpc.unary_unary_rpc_method_handler(servicer.Hello, request_deserializer=client_dot_v1_dot_hello__service__pb2.HelloRequest.FromString, response_serializer=client_dot_v1_dot_hello__service__pb2.HelloResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('client.v1.HelloService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('client.v1.HelloService', rpc_method_handlers)

class HelloService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def Hello(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/client.v1.HelloService/Hello', client_dot_v1_dot_hello__service__pb2.HelloRequest.SerializeToString, client_dot_v1_dot_hello__service__pb2.HelloResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)