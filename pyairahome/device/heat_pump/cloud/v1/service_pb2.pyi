from .....util.v1 import uuid_pb2 as _uuid_pb2
from ...command.v1 import command_progress_pb2 as _command_progress_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class StreamCommandProgressResponse(_message.Message):
    __slots__ = ('command_progress',)
    COMMAND_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    command_progress: _command_progress_pb2.CommandProgress

    def __init__(self, command_progress: _Optional[_Union[_command_progress_pb2.CommandProgress, _Mapping]]=...) -> None:
        ...

class StreamCommandProgressRequest(_message.Message):
    __slots__ = ('command_id',)
    COMMAND_ID_FIELD_NUMBER: _ClassVar[int]
    command_id: _uuid_pb2.Uuid

    def __init__(self, command_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...