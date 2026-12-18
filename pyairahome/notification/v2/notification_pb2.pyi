from ...util.v2 import uuid_pb2 as _uuid_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class NotificationActionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOTIFICATION_ACTION_TYPE_UNSPECIFIED: _ClassVar[NotificationActionType]
    NOTIFICATION_ACTION_TYPE_URL: _ClassVar[NotificationActionType]
    NOTIFICATION_ACTION_TYPE_ROUTE: _ClassVar[NotificationActionType]

class NotificationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOTIFICATION_TYPE_UNSPECIFIED: _ClassVar[NotificationType]
    NOTIFICATION_TYPE_INFO: _ClassVar[NotificationType]
    NOTIFICATION_TYPE_ERROR: _ClassVar[NotificationType]
    NOTIFICATION_TYPE_WARNING: _ClassVar[NotificationType]

class Subject(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SUBJECT_UNSPECIFIED: _ClassVar[Subject]
    SUBJECT_HEAT_PUMP: _ClassVar[Subject]
    SUBJECT_INVITATION: _ClassVar[Subject]
    SUBJECT_THERMOSTAT: _ClassVar[Subject]
    SUBJECT_AIRA_INTELLIGENCE: _ClassVar[Subject]
NOTIFICATION_ACTION_TYPE_UNSPECIFIED: NotificationActionType
NOTIFICATION_ACTION_TYPE_URL: NotificationActionType
NOTIFICATION_ACTION_TYPE_ROUTE: NotificationActionType
NOTIFICATION_TYPE_UNSPECIFIED: NotificationType
NOTIFICATION_TYPE_INFO: NotificationType
NOTIFICATION_TYPE_ERROR: NotificationType
NOTIFICATION_TYPE_WARNING: NotificationType
SUBJECT_UNSPECIFIED: Subject
SUBJECT_HEAT_PUMP: Subject
SUBJECT_INVITATION: Subject
SUBJECT_THERMOSTAT: Subject
SUBJECT_AIRA_INTELLIGENCE: Subject

class NotificationAction(_message.Message):
    __slots__ = ("type", "value", "label")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    type: NotificationActionType
    value: str
    label: str
    def __init__(self, type: _Optional[_Union[NotificationActionType, str]] = ..., value: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class NotificationContent(_message.Message):
    __slots__ = ("title", "body")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    title: str
    body: str
    def __init__(self, title: _Optional[str] = ..., body: _Optional[str] = ...) -> None: ...

class Notification(_message.Message):
    __slots__ = ("id", "title", "body", "created_at", "read", "notification_type", "subject", "content", "action", "min_app_version")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    READ_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    MIN_APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.Uuid
    title: str
    body: str
    created_at: _timestamp_pb2.Timestamp
    read: bool
    notification_type: NotificationType
    subject: Subject
    content: NotificationContent
    action: NotificationAction
    min_app_version: str
    def __init__(self, id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., read: bool = ..., notification_type: _Optional[_Union[NotificationType, str]] = ..., subject: _Optional[_Union[Subject, str]] = ..., content: _Optional[_Union[NotificationContent, _Mapping]] = ..., action: _Optional[_Union[NotificationAction, _Mapping]] = ..., min_app_version: _Optional[str] = ...) -> None: ...
