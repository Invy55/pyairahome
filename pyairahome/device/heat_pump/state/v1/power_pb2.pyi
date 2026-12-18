from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CtScanState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CT_SCAN_STATE_UNSPECIFIED: _ClassVar[CtScanState]
    CT_SCAN_STATE_NOT_SCANNING: _ClassVar[CtScanState]
    CT_SCAN_STATE_SCANNING: _ClassVar[CtScanState]
CT_SCAN_STATE_UNSPECIFIED: CtScanState
CT_SCAN_STATE_NOT_SCANNING: CtScanState
CT_SCAN_STATE_SCANNING: CtScanState

class CurrentTransformer(_message.Message):
    __slots__ = ("ratio",)
    RATIO_FIELD_NUMBER: _ClassVar[int]
    ratio: int
    def __init__(self, ratio: _Optional[int] = ...) -> None: ...

class CurrentTransformerState(_message.Message):
    __slots__ = ("scan_state", "current_transformers")
    SCAN_STATE_FIELD_NUMBER: _ClassVar[int]
    CURRENT_TRANSFORMERS_FIELD_NUMBER: _ClassVar[int]
    scan_state: CtScanState
    current_transformers: _containers.RepeatedCompositeFieldContainer[CurrentTransformer]
    def __init__(self, scan_state: _Optional[_Union[CtScanState, str]] = ..., current_transformers: _Optional[_Iterable[_Union[CurrentTransformer, _Mapping]]] = ...) -> None: ...

class Inverter(_message.Message):
    __slots__ = ("product_id",)
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    def __init__(self, product_id: _Optional[str] = ...) -> None: ...

class Battery(_message.Message):
    __slots__ = ("product_id",)
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    def __init__(self, product_id: _Optional[str] = ...) -> None: ...

class Photovoltaics(_message.Message):
    __slots__ = ("product_id",)
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    def __init__(self, product_id: _Optional[str] = ...) -> None: ...

class PowerDevices(_message.Message):
    __slots__ = ("inverter", "photovoltaics", "batteries")
    INVERTER_FIELD_NUMBER: _ClassVar[int]
    PHOTOVOLTAICS_FIELD_NUMBER: _ClassVar[int]
    BATTERIES_FIELD_NUMBER: _ClassVar[int]
    inverter: _containers.RepeatedCompositeFieldContainer[Inverter]
    photovoltaics: _containers.RepeatedCompositeFieldContainer[Photovoltaics]
    batteries: _containers.RepeatedCompositeFieldContainer[Battery]
    def __init__(self, inverter: _Optional[_Iterable[_Union[Inverter, _Mapping]]] = ..., photovoltaics: _Optional[_Iterable[_Union[Photovoltaics, _Mapping]]] = ..., batteries: _Optional[_Iterable[_Union[Battery, _Mapping]]] = ...) -> None: ...

class PowerState(_message.Message):
    __slots__ = ("paired_core_serial", "paired_core_app_version", "devices", "current_transformer_state")
    PAIRED_CORE_SERIAL_FIELD_NUMBER: _ClassVar[int]
    PAIRED_CORE_APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    CURRENT_TRANSFORMER_STATE_FIELD_NUMBER: _ClassVar[int]
    paired_core_serial: str
    paired_core_app_version: str
    devices: PowerDevices
    current_transformer_state: CurrentTransformerState
    def __init__(self, paired_core_serial: _Optional[str] = ..., paired_core_app_version: _Optional[str] = ..., devices: _Optional[_Union[PowerDevices, _Mapping]] = ..., current_transformer_state: _Optional[_Union[CurrentTransformerState, _Mapping]] = ...) -> None: ...
