from ...util.v2 import uuid_pb2 as _uuid_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UpdateHouseholdResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateHouseholdRequest(_message.Message):
    __slots__ = ("household_id", "household_name")
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_NAME_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    household_name: str
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., household_name: _Optional[str] = ...) -> None: ...
