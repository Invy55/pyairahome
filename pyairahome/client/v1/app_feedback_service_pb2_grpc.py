"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import app_feedback_service_pb2 as client_dot_v1_dot_app__feedback__service__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in client/v1/app_feedback_service_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class AppFeedbackServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.GetNextFeedbackPrompt = channel.unary_unary('/client.v1.AppFeedbackService/GetNextFeedbackPrompt', request_serializer=client_dot_v1_dot_app__feedback__service__pb2.GetNextFeedbackPromptRequest.SerializeToString, response_deserializer=client_dot_v1_dot_app__feedback__service__pb2.GetNextFeedbackPromptResponse.FromString, _registered_method=True)
        self.SubmitAppFeedback = channel.unary_unary('/client.v1.AppFeedbackService/SubmitAppFeedback', request_serializer=client_dot_v1_dot_app__feedback__service__pb2.SubmitAppFeedbackRequest.SerializeToString, response_deserializer=client_dot_v1_dot_app__feedback__service__pb2.SubmitAppFeedbackResponse.FromString, _registered_method=True)

class AppFeedbackServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def GetNextFeedbackPrompt(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def SubmitAppFeedback(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_AppFeedbackServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'GetNextFeedbackPrompt': grpc.unary_unary_rpc_method_handler(servicer.GetNextFeedbackPrompt, request_deserializer=client_dot_v1_dot_app__feedback__service__pb2.GetNextFeedbackPromptRequest.FromString, response_serializer=client_dot_v1_dot_app__feedback__service__pb2.GetNextFeedbackPromptResponse.SerializeToString), 'SubmitAppFeedback': grpc.unary_unary_rpc_method_handler(servicer.SubmitAppFeedback, request_deserializer=client_dot_v1_dot_app__feedback__service__pb2.SubmitAppFeedbackRequest.FromString, response_serializer=client_dot_v1_dot_app__feedback__service__pb2.SubmitAppFeedbackResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('client.v1.AppFeedbackService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('client.v1.AppFeedbackService', rpc_method_handlers)

class AppFeedbackService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def GetNextFeedbackPrompt(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/client.v1.AppFeedbackService/GetNextFeedbackPrompt', client_dot_v1_dot_app__feedback__service__pb2.GetNextFeedbackPromptRequest.SerializeToString, client_dot_v1_dot_app__feedback__service__pb2.GetNextFeedbackPromptResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def SubmitAppFeedback(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/client.v1.AppFeedbackService/SubmitAppFeedback', client_dot_v1_dot_app__feedback__service__pb2.SubmitAppFeedbackRequest.SerializeToString, client_dot_v1_dot_app__feedback__service__pb2.SubmitAppFeedbackResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)