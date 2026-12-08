from .ccv.v1 import ccv_config_pb2 as _ccv_config_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class Config(_message.Message):
    __slots__ = ('ccv',)
    CCV_FIELD_NUMBER: _ClassVar[int]
    ccv: _ccv_config_pb2.CcvConfig

    def __init__(self, ccv: _Optional[_Union[_ccv_config_pb2.CcvConfig, _Mapping]]=...) -> None:
        ...