from ...util.v2 import uuid_pb2 as _uuid_pb2
from . import notification_pb2 as _notification_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class RemoveFidFromUserResponse(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class RemoveFidFromUserRequest(_message.Message):
    __slots__ = ('user_id', 'fid')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    FID_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    fid: str

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., fid: _Optional[str]=...) -> None:
        ...

class AddFidToUserResponse(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class AddFidToUserRequest(_message.Message):
    __slots__ = ('user_id', 'fid')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    FID_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    fid: str

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., fid: _Optional[str]=...) -> None:
        ...

class ReadNotificationResponse(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class ReadNotificationRequest(_message.Message):
    __slots__ = ('user_id', 'notification_id')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    notification_id: _uuid_pb2.Uuid

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., notification_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class GetNotificationsResponse(_message.Message):
    __slots__ = ('notifications',)
    NOTIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    notifications: _containers.RepeatedCompositeFieldContainer[_notification_pb2.Notification]

    def __init__(self, notifications: _Optional[_Iterable[_Union[_notification_pb2.Notification, _Mapping]]]=...) -> None:
        ...

class GetNotificationsRequest(_message.Message):
    __slots__ = ('user_id', 'created_at_after')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_AFTER_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    created_at_after: _timestamp_pb2.Timestamp

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., created_at_after: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=...) -> None:
        ...