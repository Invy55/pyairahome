from ...util.v2 import uuid_pb2 as _uuid_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DeleteInvitationResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteInvitationRequest(_message.Message):
    __slots__ = ("inviter_user_id", "invitee_email", "household_id")
    INVITER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    INVITEE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    inviter_user_id: _uuid_pb2.Uuid
    invitee_email: str
    household_id: _uuid_pb2.Uuid
    def __init__(self, inviter_user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., invitee_email: _Optional[str] = ..., household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...

class Invitee(_message.Message):
    __slots__ = ("invitee_email",)
    INVITEE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    invitee_email: str
    def __init__(self, invitee_email: _Optional[str] = ...) -> None: ...

class GetInvitationsByHouseholdIdResponse(_message.Message):
    __slots__ = ("invitees",)
    INVITEES_FIELD_NUMBER: _ClassVar[int]
    invitees: _containers.RepeatedCompositeFieldContainer[Invitee]
    def __init__(self, invitees: _Optional[_Iterable[_Union[Invitee, _Mapping]]] = ...) -> None: ...

class GetInvitationsByHouseholdIdRequest(_message.Message):
    __slots__ = ("household_owner_id", "household_id")
    HOUSEHOLD_OWNER_ID_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    household_owner_id: _uuid_pb2.Uuid
    household_id: _uuid_pb2.Uuid
    def __init__(self, household_owner_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...

class AcceptInvitationResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AcceptInvitationRequest(_message.Message):
    __slots__ = ("invitee_email",)
    INVITEE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    invitee_email: str
    def __init__(self, invitee_email: _Optional[str] = ...) -> None: ...

class InviteUserToHouseholdResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class InviteUserToHouseholdRequest(_message.Message):
    __slots__ = ("inviter_user_id", "invitee_email", "household_id")
    INVITER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    INVITEE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    inviter_user_id: _uuid_pb2.Uuid
    invitee_email: str
    household_id: _uuid_pb2.Uuid
    def __init__(self, inviter_user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., invitee_email: _Optional[str] = ..., household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...
