from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class LedPattern(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LED_PATTERN_UNSPECIFIED: _ClassVar[LedPattern]
    LED_PATTERN_NORMAL: _ClassVar[LedPattern]
    LED_PATTERN_COMMISSIONING: _ClassVar[LedPattern]
    LED_PATTERN_PROCESSING: _ClassVar[LedPattern]
    LED_PATTERN_ATTENTION: _ClassVar[LedPattern]
    LED_PATTERN_AWAY_MODE: _ClassVar[LedPattern]
    LED_PATTERN_ERROR_UNACKNOWLEDGED: _ClassVar[LedPattern]
    LED_PATTERN_ERROR_ACKNOWLEDGED: _ClassVar[LedPattern]
    LED_PATTERN_CONFIRM: _ClassVar[LedPattern]
    LED_PATTERN_BLACK: _ClassVar[LedPattern]
    LED_PATTERN_BOOSTING: _ClassVar[LedPattern]
    LED_PATTERN_COOLING: _ClassVar[LedPattern]
LED_PATTERN_UNSPECIFIED: LedPattern
LED_PATTERN_NORMAL: LedPattern
LED_PATTERN_COMMISSIONING: LedPattern
LED_PATTERN_PROCESSING: LedPattern
LED_PATTERN_ATTENTION: LedPattern
LED_PATTERN_AWAY_MODE: LedPattern
LED_PATTERN_ERROR_UNACKNOWLEDGED: LedPattern
LED_PATTERN_ERROR_ACKNOWLEDGED: LedPattern
LED_PATTERN_CONFIRM: LedPattern
LED_PATTERN_BLACK: LedPattern
LED_PATTERN_BOOSTING: LedPattern
LED_PATTERN_COOLING: LedPattern
