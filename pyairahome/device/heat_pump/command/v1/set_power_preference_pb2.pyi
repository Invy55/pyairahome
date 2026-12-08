from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PowerPreference(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    POWER_PREFERENCE_UNSPECIFIED: _ClassVar[PowerPreference]
    POWER_PREFERENCE_SAVINGS: _ClassVar[PowerPreference]
    POWER_PREFERENCE_SELF_CONSUMPTION: _ClassVar[PowerPreference]
POWER_PREFERENCE_UNSPECIFIED: PowerPreference
POWER_PREFERENCE_SAVINGS: PowerPreference
POWER_PREFERENCE_SELF_CONSUMPTION: PowerPreference

class SetPowerPreference(_message.Message):
    __slots__ = ("power_preference",)
    POWER_PREFERENCE_FIELD_NUMBER: _ClassVar[int]
    power_preference: PowerPreference
    def __init__(self, power_preference: _Optional[_Union[PowerPreference, str]] = ...) -> None: ...
