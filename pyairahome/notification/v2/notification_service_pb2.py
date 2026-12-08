"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'notification/v2/notification_service.proto')
_sym_db = _symbol_database.Default()
from ...util.v2 import uuid_pb2 as util_dot_v2_dot_uuid__pb2
from . import notification_pb2 as notification_dot_v2_dot_notification__pb2
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n*notification/v2/notification_service.proto\x12\x0fnotification.v2\x1a\x12util/v2/uuid.proto\x1a"notification/v2/notification.proto\x1a\x1fgoogle/protobuf/timestamp.proto"\x1b\n\x19RemoveFidFromUserResponse"G\n\x18RemoveFidFromUserRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12\x0b\n\x03fid\x18\x02 \x01(\t"\x16\n\x14AddFidToUserResponse"B\n\x13AddFidToUserRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12\x0b\n\x03fid\x18\x02 \x01(\t"\x1a\n\x18ReadNotificationResponse"a\n\x17ReadNotificationRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12&\n\x0fnotification_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid"P\n\x18GetNotificationsResponse\x124\n\rnotifications\x18\x01 \x03(\x0b2\x1d.notification.v2.Notification"o\n\x17GetNotificationsRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x124\n\x10created_at_after\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp2\xb0\x03\n\x13NotificationService\x12g\n\x10GetNotifications\x12(.notification.v2.GetNotificationsRequest\x1a).notification.v2.GetNotificationsResponse\x12g\n\x10ReadNotification\x12(.notification.v2.ReadNotificationRequest\x1a).notification.v2.ReadNotificationResponse\x12[\n\x0cAddFidToUser\x12$.notification.v2.AddFidToUserRequest\x1a%.notification.v2.AddFidToUserResponse\x12j\n\x11RemoveFidFromUser\x12).notification.v2.RemoveFidFromUserRequest\x1a*.notification.v2.RemoveFidFromUserResponseB\x88\x01\n\x0fnotification.v2B\x18NotificationServiceProtoP\x01\xa2\x02\x03NXX\xaa\x02\x0fNotification.V2\xca\x02\x0fNotification\\V2\xe2\x02\x1bNotification\\V2\\GPBMetadata\xea\x02\x10Notification::V2b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'notification.v2.notification_service_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x0fnotification.v2B\x18NotificationServiceProtoP\x01\xa2\x02\x03NXX\xaa\x02\x0fNotification.V2\xca\x02\x0fNotification\\V2\xe2\x02\x1bNotification\\V2\\GPBMetadata\xea\x02\x10Notification::V2'
    _globals['_REMOVEFIDFROMUSERRESPONSE']._serialized_start = 152
    _globals['_REMOVEFIDFROMUSERRESPONSE']._serialized_end = 179
    _globals['_REMOVEFIDFROMUSERREQUEST']._serialized_start = 181
    _globals['_REMOVEFIDFROMUSERREQUEST']._serialized_end = 252
    _globals['_ADDFIDTOUSERRESPONSE']._serialized_start = 254
    _globals['_ADDFIDTOUSERRESPONSE']._serialized_end = 276
    _globals['_ADDFIDTOUSERREQUEST']._serialized_start = 278
    _globals['_ADDFIDTOUSERREQUEST']._serialized_end = 344
    _globals['_READNOTIFICATIONRESPONSE']._serialized_start = 346
    _globals['_READNOTIFICATIONRESPONSE']._serialized_end = 372
    _globals['_READNOTIFICATIONREQUEST']._serialized_start = 374
    _globals['_READNOTIFICATIONREQUEST']._serialized_end = 471
    _globals['_GETNOTIFICATIONSRESPONSE']._serialized_start = 473
    _globals['_GETNOTIFICATIONSRESPONSE']._serialized_end = 553
    _globals['_GETNOTIFICATIONSREQUEST']._serialized_start = 555
    _globals['_GETNOTIFICATIONSREQUEST']._serialized_end = 666
    _globals['_NOTIFICATIONSERVICE']._serialized_start = 669
    _globals['_NOTIFICATIONSERVICE']._serialized_end = 1101