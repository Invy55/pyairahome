from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Device(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEVICE_UNSPECIFIED: _ClassVar[Device]
    DEVICE_CONNECTIVITY_MANAGER: _ClassVar[Device]
    DEVICE_RANGE_EXTENDER: _ClassVar[Device]
    DEVICE_THERMOSTAT: _ClassVar[Device]
DEVICE_UNSPECIFIED: Device
DEVICE_CONNECTIVITY_MANAGER: Device
DEVICE_RANGE_EXTENDER: Device
DEVICE_THERMOSTAT: Device

class NodePair(_message.Message):
    __slots__ = ("first", "second")
    FIRST_FIELD_NUMBER: _ClassVar[int]
    SECOND_FIELD_NUMBER: _ClassVar[int]
    first: int
    second: int
    def __init__(self, first: _Optional[int] = ..., second: _Optional[int] = ...) -> None: ...

class Edge(_message.Message):
    __slots__ = ("node_pair", "rssi", "age")
    NODE_PAIR_FIELD_NUMBER: _ClassVar[int]
    RSSI_FIELD_NUMBER: _ClassVar[int]
    AGE_FIELD_NUMBER: _ClassVar[int]
    node_pair: NodePair
    rssi: int
    age: int
    def __init__(self, node_pair: _Optional[_Union[NodePair, _Mapping]] = ..., rssi: _Optional[int] = ..., age: _Optional[int] = ...) -> None: ...

class Node(_message.Message):
    __slots__ = ("index", "device", "serial_number")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    index: int
    device: Device
    serial_number: str
    def __init__(self, index: _Optional[int] = ..., device: _Optional[_Union[Device, str]] = ..., serial_number: _Optional[str] = ...) -> None: ...

class ThreadNetworkGraph(_message.Message):
    __slots__ = ("nodes", "edges")
    NODES_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    nodes: _containers.RepeatedCompositeFieldContainer[Node]
    edges: _containers.RepeatedCompositeFieldContainer[Edge]
    def __init__(self, nodes: _Optional[_Iterable[_Union[Node, _Mapping]]] = ..., edges: _Optional[_Iterable[_Union[Edge, _Mapping]]] = ...) -> None: ...
