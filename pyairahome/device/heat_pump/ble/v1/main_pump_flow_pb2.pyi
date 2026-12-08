from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MainPumpFlowState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MAIN_PUMP_FLOW_STATE_UNSPECIFIED: _ClassVar[MainPumpFlowState]
    MAIN_PUMP_FLOW_STATE_NOT_STARTED: _ClassVar[MainPumpFlowState]
    MAIN_PUMP_FLOW_STATE_COLLECTING: _ClassVar[MainPumpFlowState]
    MAIN_PUMP_FLOW_STATE_DONE: _ClassVar[MainPumpFlowState]
MAIN_PUMP_FLOW_STATE_UNSPECIFIED: MainPumpFlowState
MAIN_PUMP_FLOW_STATE_NOT_STARTED: MainPumpFlowState
MAIN_PUMP_FLOW_STATE_COLLECTING: MainPumpFlowState
MAIN_PUMP_FLOW_STATE_DONE: MainPumpFlowState

class MainPumpFlow(_message.Message):
    __slots__ = ("remaining_circulation_time", "flow_data")
    class FlowData(_message.Message):
        __slots__ = ("timestamp", "flow")
        TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
        FLOW_FIELD_NUMBER: _ClassVar[int]
        timestamp: _duration_pb2.Duration
        flow: float
        def __init__(self, timestamp: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., flow: _Optional[float] = ...) -> None: ...
    REMAINING_CIRCULATION_TIME_FIELD_NUMBER: _ClassVar[int]
    FLOW_DATA_FIELD_NUMBER: _ClassVar[int]
    remaining_circulation_time: _duration_pb2.Duration
    flow_data: _containers.RepeatedCompositeFieldContainer[MainPumpFlow.FlowData]
    def __init__(self, remaining_circulation_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., flow_data: _Optional[_Iterable[_Union[MainPumpFlow.FlowData, _Mapping]]] = ...) -> None: ...
