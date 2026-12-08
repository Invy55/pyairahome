from .....util.v1 import uuid_pb2 as _uuid_pb2
from ....power.ble.v1 import power_installation_state_pb2 as _power_installation_state_pb2
from ...state.v1 import state_pb2 as _state_pb2
from ...config.v1.ccv.v1 import ccv_config_pb2 as _ccv_config_pb2
from . import wifi_networks_pb2 as _wifi_networks_pb2
from . import thread_network_graph_pb2 as _thread_network_graph_pb2
from . import system_check_state_pb2 as _system_check_state_pb2
from . import main_pump_flow_pb2 as _main_pump_flow_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class DataResponseError(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DATA_RESPONSE_ERROR_UNSPECIFIED: _ClassVar[DataResponseError]
    DATA_RESPONSE_ERROR_NOT_SUPPORTED: _ClassVar[DataResponseError]
    DATA_RESPONSE_ERROR_NOT_AVAILABLE: _ClassVar[DataResponseError]
    DATA_RESPONSE_ERROR_READ_ERROR: _ClassVar[DataResponseError]

class DataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DATA_TYPE_UNSPECIFIED: _ClassVar[DataType]
    DATA_TYPE_STATE: _ClassVar[DataType]
    DATA_TYPE_SYSTEM_CHECK_STATE: _ClassVar[DataType]
    DATA_TYPE_FLOW_DATA: _ClassVar[DataType]
    DATA_TYPE_WIFI_NETWORKS: _ClassVar[DataType]
    DATA_TYPE_CONFIGURATION: _ClassVar[DataType]
    DATA_TYPE_POWER_INSTALLATION_STATE: _ClassVar[DataType]
    DATA_TYPE_THREAD_NETWORK_GRAPH: _ClassVar[DataType]
DATA_RESPONSE_ERROR_UNSPECIFIED: DataResponseError
DATA_RESPONSE_ERROR_NOT_SUPPORTED: DataResponseError
DATA_RESPONSE_ERROR_NOT_AVAILABLE: DataResponseError
DATA_RESPONSE_ERROR_READ_ERROR: DataResponseError
DATA_TYPE_UNSPECIFIED: DataType
DATA_TYPE_STATE: DataType
DATA_TYPE_SYSTEM_CHECK_STATE: DataType
DATA_TYPE_FLOW_DATA: DataType
DATA_TYPE_WIFI_NETWORKS: DataType
DATA_TYPE_CONFIGURATION: DataType
DATA_TYPE_POWER_INSTALLATION_STATE: DataType
DATA_TYPE_THREAD_NETWORK_GRAPH: DataType

class DataResponse(_message.Message):
    __slots__ = ('error', 'state', 'system_check_state', 'flow_data', 'wifi_networks', 'config', 'power_installation_state', 'thread_network_graph')
    ERROR_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_CHECK_STATE_FIELD_NUMBER: _ClassVar[int]
    FLOW_DATA_FIELD_NUMBER: _ClassVar[int]
    WIFI_NETWORKS_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    POWER_INSTALLATION_STATE_FIELD_NUMBER: _ClassVar[int]
    THREAD_NETWORK_GRAPH_FIELD_NUMBER: _ClassVar[int]
    error: DataResponseError
    state: _state_pb2.State
    system_check_state: _system_check_state_pb2.SystemCheckState
    flow_data: _main_pump_flow_pb2.MainPumpFlow
    wifi_networks: _wifi_networks_pb2.WifiNetworks
    config: _ccv_config_pb2.CcvConfig
    power_installation_state: _power_installation_state_pb2.PowerInstallationState
    thread_network_graph: _thread_network_graph_pb2.ThreadNetworkGraph

    def __init__(self, error: _Optional[_Union[DataResponseError, str]]=..., state: _Optional[_Union[_state_pb2.State, _Mapping]]=..., system_check_state: _Optional[_Union[_system_check_state_pb2.SystemCheckState, _Mapping]]=..., flow_data: _Optional[_Union[_main_pump_flow_pb2.MainPumpFlow, _Mapping]]=..., wifi_networks: _Optional[_Union[_wifi_networks_pb2.WifiNetworks, _Mapping]]=..., config: _Optional[_Union[_ccv_config_pb2.CcvConfig, _Mapping]]=..., power_installation_state: _Optional[_Union[_power_installation_state_pb2.PowerInstallationState, _Mapping]]=..., thread_network_graph: _Optional[_Union[_thread_network_graph_pb2.ThreadNetworkGraph, _Mapping]]=...) -> None:
        ...

class GetData(_message.Message):
    __slots__ = ('message_id', 'data_type')
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    message_id: _uuid_pb2.Uuid
    data_type: DataType

    def __init__(self, message_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., data_type: _Optional[_Union[DataType, str]]=...) -> None:
        ...