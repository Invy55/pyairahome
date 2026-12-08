from .....util.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf import empty_pb2 as _empty_pb2
from . import modbus_pb2 as _modbus_pb2
from . import command_error_pb2 as _command_error_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class PowerInstallationState(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class state(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class CommandProgress(_message.Message):
    __slots__ = ('command_id', 'time', 'aws_iot_received_time', 'received', 'error', 'succeeded', 'sent', 'file_downloaded', 'file_uploaded', 'file_verified', 'file_installed', 'modbus_response', 'power_installation_state')
    COMMAND_ID_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    AWS_IOT_RECEIVED_TIME_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    SUCCEEDED_FIELD_NUMBER: _ClassVar[int]
    SENT_FIELD_NUMBER: _ClassVar[int]
    FILE_DOWNLOADED_FIELD_NUMBER: _ClassVar[int]
    FILE_UPLOADED_FIELD_NUMBER: _ClassVar[int]
    FILE_VERIFIED_FIELD_NUMBER: _ClassVar[int]
    FILE_INSTALLED_FIELD_NUMBER: _ClassVar[int]
    MODBUS_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    POWER_INSTALLATION_STATE_FIELD_NUMBER: _ClassVar[int]
    command_id: _uuid_pb2.Uuid
    time: _timestamp_pb2.Timestamp
    aws_iot_received_time: _timestamp_pb2.Timestamp
    received: _empty_pb2.Empty
    error: _command_error_pb2.CommandError
    succeeded: _empty_pb2.Empty
    sent: _empty_pb2.Empty
    file_downloaded: _empty_pb2.Empty
    file_uploaded: _empty_pb2.Empty
    file_verified: _empty_pb2.Empty
    file_installed: _empty_pb2.Empty
    modbus_response: _modbus_pb2.ModbusResponse
    power_installation_state: PowerInstallationState

    def __init__(self, command_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., aws_iot_received_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., received: _Optional[_Union[_empty_pb2.Empty, _Mapping]]=..., error: _Optional[_Union[_command_error_pb2.CommandError, _Mapping]]=..., succeeded: _Optional[_Union[_empty_pb2.Empty, _Mapping]]=..., sent: _Optional[_Union[_empty_pb2.Empty, _Mapping]]=..., file_downloaded: _Optional[_Union[_empty_pb2.Empty, _Mapping]]=..., file_uploaded: _Optional[_Union[_empty_pb2.Empty, _Mapping]]=..., file_verified: _Optional[_Union[_empty_pb2.Empty, _Mapping]]=..., file_installed: _Optional[_Union[_empty_pb2.Empty, _Mapping]]=..., modbus_response: _Optional[_Union[_modbus_pb2.ModbusResponse, _Mapping]]=..., power_installation_state: _Optional[_Union[PowerInstallationState, _Mapping]]=...) -> None:
        ...