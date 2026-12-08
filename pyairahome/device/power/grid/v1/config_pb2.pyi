from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Ace(_message.Message):
    __slots__ = ("enabled", "treshold")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    TRESHOLD_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    treshold: float
    def __init__(self, enabled: bool = ..., treshold: _Optional[float] = ...) -> None: ...

class GridConfig(_message.Message):
    __slots__ = ("ace", "limit_import", "limit_export", "power_threshold_low", "power_threshold_high")
    ACE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_IMPORT_FIELD_NUMBER: _ClassVar[int]
    LIMIT_EXPORT_FIELD_NUMBER: _ClassVar[int]
    POWER_THRESHOLD_LOW_FIELD_NUMBER: _ClassVar[int]
    POWER_THRESHOLD_HIGH_FIELD_NUMBER: _ClassVar[int]
    ace: Ace
    limit_import: bool
    limit_export: bool
    power_threshold_low: float
    power_threshold_high: float
    def __init__(self, ace: _Optional[_Union[Ace, _Mapping]] = ..., limit_import: bool = ..., limit_export: bool = ..., power_threshold_low: _Optional[float] = ..., power_threshold_high: _Optional[float] = ...) -> None: ...
