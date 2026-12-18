"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import notification_service_pb2 as notification_dot_v2_dot_notification__service__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in notification/v2/notification_service_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class NotificationServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.GetNotifications = channel.unary_unary('/notification.v2.NotificationService/GetNotifications', request_serializer=notification_dot_v2_dot_notification__service__pb2.GetNotificationsRequest.SerializeToString, response_deserializer=notification_dot_v2_dot_notification__service__pb2.GetNotificationsResponse.FromString, _registered_method=True)
        self.ReadNotification = channel.unary_unary('/notification.v2.NotificationService/ReadNotification', request_serializer=notification_dot_v2_dot_notification__service__pb2.ReadNotificationRequest.SerializeToString, response_deserializer=notification_dot_v2_dot_notification__service__pb2.ReadNotificationResponse.FromString, _registered_method=True)
        self.AddFidToUser = channel.unary_unary('/notification.v2.NotificationService/AddFidToUser', request_serializer=notification_dot_v2_dot_notification__service__pb2.AddFidToUserRequest.SerializeToString, response_deserializer=notification_dot_v2_dot_notification__service__pb2.AddFidToUserResponse.FromString, _registered_method=True)
        self.RemoveFidFromUser = channel.unary_unary('/notification.v2.NotificationService/RemoveFidFromUser', request_serializer=notification_dot_v2_dot_notification__service__pb2.RemoveFidFromUserRequest.SerializeToString, response_deserializer=notification_dot_v2_dot_notification__service__pb2.RemoveFidFromUserResponse.FromString, _registered_method=True)

class NotificationServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def GetNotifications(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def ReadNotification(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def AddFidToUser(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def RemoveFidFromUser(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_NotificationServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'GetNotifications': grpc.unary_unary_rpc_method_handler(servicer.GetNotifications, request_deserializer=notification_dot_v2_dot_notification__service__pb2.GetNotificationsRequest.FromString, response_serializer=notification_dot_v2_dot_notification__service__pb2.GetNotificationsResponse.SerializeToString), 'ReadNotification': grpc.unary_unary_rpc_method_handler(servicer.ReadNotification, request_deserializer=notification_dot_v2_dot_notification__service__pb2.ReadNotificationRequest.FromString, response_serializer=notification_dot_v2_dot_notification__service__pb2.ReadNotificationResponse.SerializeToString), 'AddFidToUser': grpc.unary_unary_rpc_method_handler(servicer.AddFidToUser, request_deserializer=notification_dot_v2_dot_notification__service__pb2.AddFidToUserRequest.FromString, response_serializer=notification_dot_v2_dot_notification__service__pb2.AddFidToUserResponse.SerializeToString), 'RemoveFidFromUser': grpc.unary_unary_rpc_method_handler(servicer.RemoveFidFromUser, request_deserializer=notification_dot_v2_dot_notification__service__pb2.RemoveFidFromUserRequest.FromString, response_serializer=notification_dot_v2_dot_notification__service__pb2.RemoveFidFromUserResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('notification.v2.NotificationService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('notification.v2.NotificationService', rpc_method_handlers)

class NotificationService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def GetNotifications(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/notification.v2.NotificationService/GetNotifications', notification_dot_v2_dot_notification__service__pb2.GetNotificationsRequest.SerializeToString, notification_dot_v2_dot_notification__service__pb2.GetNotificationsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def ReadNotification(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/notification.v2.NotificationService/ReadNotification', notification_dot_v2_dot_notification__service__pb2.ReadNotificationRequest.SerializeToString, notification_dot_v2_dot_notification__service__pb2.ReadNotificationResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def AddFidToUser(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/notification.v2.NotificationService/AddFidToUser', notification_dot_v2_dot_notification__service__pb2.AddFidToUserRequest.SerializeToString, notification_dot_v2_dot_notification__service__pb2.AddFidToUserResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def RemoveFidFromUser(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/notification.v2.NotificationService/RemoveFidFromUser', notification_dot_v2_dot_notification__service__pb2.RemoveFidFromUserRequest.SerializeToString, notification_dot_v2_dot_notification__service__pb2.RemoveFidFromUserResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)