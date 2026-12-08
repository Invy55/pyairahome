"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import service_pb2 as insight_dot_v1_dot_service__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in insight/v1/service_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class EngagementInsightsServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.GetGridIndependenceLast24Hours = channel.unary_unary('/insight.v1.EngagementInsightsService/GetGridIndependenceLast24Hours', request_serializer=insight_dot_v1_dot_service__pb2.GetGridIndependenceLast24HoursRequest.SerializeToString, response_deserializer=insight_dot_v1_dot_service__pb2.GetGridIndependenceLast24HoursResponse.FromString, _registered_method=True)
        self.GetBatteryStateOfChargeInsights = channel.unary_unary('/insight.v1.EngagementInsightsService/GetBatteryStateOfChargeInsights', request_serializer=insight_dot_v1_dot_service__pb2.GetBatteryStateOfChargeInsightsRequest.SerializeToString, response_deserializer=insight_dot_v1_dot_service__pb2.GetBatteryStateOfChargeInsightsResponse.FromString, _registered_method=True)
        self.GetHouseholdInsights = channel.unary_unary('/insight.v1.EngagementInsightsService/GetHouseholdInsights', request_serializer=insight_dot_v1_dot_service__pb2.GetHouseholdInsightsRequest.SerializeToString, response_deserializer=insight_dot_v1_dot_service__pb2.GetHouseholdInsightsResponse.FromString, _registered_method=True)
        self.GetGridInsights = channel.unary_unary('/insight.v1.EngagementInsightsService/GetGridInsights', request_serializer=insight_dot_v1_dot_service__pb2.GetGridInsightsRequest.SerializeToString, response_deserializer=insight_dot_v1_dot_service__pb2.GetGridInsightsResponse.FromString, _registered_method=True)
        self.GetPhotovoltaicInsights = channel.unary_unary('/insight.v1.EngagementInsightsService/GetPhotovoltaicInsights', request_serializer=insight_dot_v1_dot_service__pb2.GetPhotovoltaicInsightsRequest.SerializeToString, response_deserializer=insight_dot_v1_dot_service__pb2.GetPhotovoltaicInsightsResponse.FromString, _registered_method=True)
        self.GetAvailableInsightsMetadata = channel.unary_unary('/insight.v1.EngagementInsightsService/GetAvailableInsightsMetadata', request_serializer=insight_dot_v1_dot_service__pb2.GetAvailableInsightsMetadataRequest.SerializeToString, response_deserializer=insight_dot_v1_dot_service__pb2.GetAvailableInsightsMetadataResponse.FromString, _registered_method=True)

class EngagementInsightsServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def GetGridIndependenceLast24Hours(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetBatteryStateOfChargeInsights(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetHouseholdInsights(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetGridInsights(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetPhotovoltaicInsights(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetAvailableInsightsMetadata(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_EngagementInsightsServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'GetGridIndependenceLast24Hours': grpc.unary_unary_rpc_method_handler(servicer.GetGridIndependenceLast24Hours, request_deserializer=insight_dot_v1_dot_service__pb2.GetGridIndependenceLast24HoursRequest.FromString, response_serializer=insight_dot_v1_dot_service__pb2.GetGridIndependenceLast24HoursResponse.SerializeToString), 'GetBatteryStateOfChargeInsights': grpc.unary_unary_rpc_method_handler(servicer.GetBatteryStateOfChargeInsights, request_deserializer=insight_dot_v1_dot_service__pb2.GetBatteryStateOfChargeInsightsRequest.FromString, response_serializer=insight_dot_v1_dot_service__pb2.GetBatteryStateOfChargeInsightsResponse.SerializeToString), 'GetHouseholdInsights': grpc.unary_unary_rpc_method_handler(servicer.GetHouseholdInsights, request_deserializer=insight_dot_v1_dot_service__pb2.GetHouseholdInsightsRequest.FromString, response_serializer=insight_dot_v1_dot_service__pb2.GetHouseholdInsightsResponse.SerializeToString), 'GetGridInsights': grpc.unary_unary_rpc_method_handler(servicer.GetGridInsights, request_deserializer=insight_dot_v1_dot_service__pb2.GetGridInsightsRequest.FromString, response_serializer=insight_dot_v1_dot_service__pb2.GetGridInsightsResponse.SerializeToString), 'GetPhotovoltaicInsights': grpc.unary_unary_rpc_method_handler(servicer.GetPhotovoltaicInsights, request_deserializer=insight_dot_v1_dot_service__pb2.GetPhotovoltaicInsightsRequest.FromString, response_serializer=insight_dot_v1_dot_service__pb2.GetPhotovoltaicInsightsResponse.SerializeToString), 'GetAvailableInsightsMetadata': grpc.unary_unary_rpc_method_handler(servicer.GetAvailableInsightsMetadata, request_deserializer=insight_dot_v1_dot_service__pb2.GetAvailableInsightsMetadataRequest.FromString, response_serializer=insight_dot_v1_dot_service__pb2.GetAvailableInsightsMetadataResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('insight.v1.EngagementInsightsService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('insight.v1.EngagementInsightsService', rpc_method_handlers)

class EngagementInsightsService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def GetGridIndependenceLast24Hours(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/insight.v1.EngagementInsightsService/GetGridIndependenceLast24Hours', insight_dot_v1_dot_service__pb2.GetGridIndependenceLast24HoursRequest.SerializeToString, insight_dot_v1_dot_service__pb2.GetGridIndependenceLast24HoursResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetBatteryStateOfChargeInsights(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/insight.v1.EngagementInsightsService/GetBatteryStateOfChargeInsights', insight_dot_v1_dot_service__pb2.GetBatteryStateOfChargeInsightsRequest.SerializeToString, insight_dot_v1_dot_service__pb2.GetBatteryStateOfChargeInsightsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetHouseholdInsights(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/insight.v1.EngagementInsightsService/GetHouseholdInsights', insight_dot_v1_dot_service__pb2.GetHouseholdInsightsRequest.SerializeToString, insight_dot_v1_dot_service__pb2.GetHouseholdInsightsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetGridInsights(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/insight.v1.EngagementInsightsService/GetGridInsights', insight_dot_v1_dot_service__pb2.GetGridInsightsRequest.SerializeToString, insight_dot_v1_dot_service__pb2.GetGridInsightsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetPhotovoltaicInsights(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/insight.v1.EngagementInsightsService/GetPhotovoltaicInsights', insight_dot_v1_dot_service__pb2.GetPhotovoltaicInsightsRequest.SerializeToString, insight_dot_v1_dot_service__pb2.GetPhotovoltaicInsightsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetAvailableInsightsMetadata(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/insight.v1.EngagementInsightsService/GetAvailableInsightsMetadata', insight_dot_v1_dot_service__pb2.GetAvailableInsightsMetadataRequest.SerializeToString, insight_dot_v1_dot_service__pb2.GetAvailableInsightsMetadataResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)