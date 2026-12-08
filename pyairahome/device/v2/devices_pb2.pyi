from ...util.v2 import uuid_pb2 as _uuid_pb2
from ...util.v1 import uuid_pb2 as _uuid_pb2_1
from . import device_pb2 as _device_pb2
from ..v1 import online_pb2 as _online_pb2
from ..heat_pump.state.v1 import state_pb2 as _state_pb2
from ..heat_pump.command.v1 import command_pb2 as _command_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class SendCommandResponse(_message.Message):
    __slots__ = ('command_id',)
    COMMAND_ID_FIELD_NUMBER: _ClassVar[int]
    command_id: _uuid_pb2_1.Uuid

    def __init__(self, command_id: _Optional[_Union[_uuid_pb2_1.Uuid, _Mapping]]=...) -> None:
        ...

class SendCommandRequest(_message.Message):
    __slots__ = ('command', 'household_id')
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    command: _command_pb2.Command
    household_id: _uuid_pb2.Uuid

    def __init__(self, command: _Optional[_Union[_command_pb2.Command, _Mapping]]=..., household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class GetStateResponse(_message.Message):
    __slots__ = ('state', 'cm_online')
    STATE_FIELD_NUMBER: _ClassVar[int]
    CM_ONLINE_FIELD_NUMBER: _ClassVar[int]
    state: _state_pb2.State
    cm_online: _online_pb2.Online

    def __init__(self, state: _Optional[_Union[_state_pb2.State, _Mapping]]=..., cm_online: _Optional[_Union[_online_pb2.Online, _Mapping]]=...) -> None:
        ...

class GetStateRequest(_message.Message):
    __slots__ = ('household_id',)
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid

    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class GetDevicesResponse(_message.Message):
    __slots__ = ('devices',)
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    devices: _containers.RepeatedCompositeFieldContainer[_device_pb2.Device]

    def __init__(self, devices: _Optional[_Iterable[_Union[_device_pb2.Device, _Mapping]]]=...) -> None:
        ...

class GetDevicesRequest(_message.Message):
    __slots__ = ('household_id',)
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid

    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...