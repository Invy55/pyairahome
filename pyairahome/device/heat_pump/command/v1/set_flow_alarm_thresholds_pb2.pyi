from ...config.v1.ccv.v1 import ccv_config_pb2 as _ccv_config_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class SetFlowAlarmThresholds(_message.Message):
    __slots__ = ('alarm_thresholds',)
    ALARM_THRESHOLDS_FIELD_NUMBER: _ClassVar[int]
    alarm_thresholds: _ccv_config_pb2.AlarmThresholds

    def __init__(self, alarm_thresholds: _Optional[_Union[_ccv_config_pb2.AlarmThresholds, _Mapping]]=...) -> None:
        ...