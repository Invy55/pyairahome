from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ConfigureG100(_message.Message):
    __slots__ = ("enable", "disable")
    class Disable(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Enable(_message.Message):
        __slots__ = ("maximum_import_limit", "maximum_export_limit")
        MAXIMUM_IMPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
        MAXIMUM_EXPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
        maximum_import_limit: float
        maximum_export_limit: float
        def __init__(self, maximum_import_limit: _Optional[float] = ..., maximum_export_limit: _Optional[float] = ...) -> None: ...
    ENABLE_FIELD_NUMBER: _ClassVar[int]
    DISABLE_FIELD_NUMBER: _ClassVar[int]
    enable: ConfigureG100.Enable
    disable: ConfigureG100.Disable
    def __init__(self, enable: _Optional[_Union[ConfigureG100.Enable, _Mapping]] = ..., disable: _Optional[_Union[ConfigureG100.Disable, _Mapping]] = ...) -> None: ...
