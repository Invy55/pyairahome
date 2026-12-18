from . import wifi_network_pb2 as _wifi_network_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class WifiNetworks(_message.Message):
    __slots__ = ('wifi_networks',)
    WIFI_NETWORKS_FIELD_NUMBER: _ClassVar[int]
    wifi_networks: _containers.RepeatedCompositeFieldContainer[_wifi_network_pb2.WifiNetwork]

    def __init__(self, wifi_networks: _Optional[_Iterable[_Union[_wifi_network_pb2.WifiNetwork, _Mapping]]]=...) -> None:
        ...