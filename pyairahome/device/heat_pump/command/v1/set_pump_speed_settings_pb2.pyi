from ...config.v1.ccv.v1 import ccv_config_pb2 as _ccv_config_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class SetPumpSpeedSettings(_message.Message):
    __slots__ = ('settings',)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: _ccv_config_pb2.PumpSpeedSettings

    def __init__(self, settings: _Optional[_Union[_ccv_config_pb2.PumpSpeedSettings, _Mapping]]=...) -> None:
        ...