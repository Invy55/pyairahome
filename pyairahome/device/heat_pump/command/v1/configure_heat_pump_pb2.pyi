from ...config.v1 import config_pb2 as _config_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class CcvConfigErrorCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CCV_CONFIG_ERROR_CODE_UNSPECIFIED: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_SENSOR_SOURCES: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_COMPRESSOR_SETTINGS: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_HEATING_MODE: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_HEATING_SYSTEM: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_DHW_SYSTEM: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_AWAY_MODE: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_HEATING_COOLING: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_OUTDOOR_UNIT_SIZE: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_FACTORY_RESET: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_PUMP_SPEED: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_ALARM_THRESHOLDS: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_REBOOT_WAIT_TIMED_OUT: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_ELECTRICITY_METER: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_INLINE_HEATER_STEPS: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_NIGHT_MODE: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_FLOW_METERS: _ClassVar[CcvConfigErrorCode]
    CCV_CONFIG_ERROR_CODE_ENERGY_BALANCY_KICK: _ClassVar[CcvConfigErrorCode]
CCV_CONFIG_ERROR_CODE_UNSPECIFIED: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_SENSOR_SOURCES: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_COMPRESSOR_SETTINGS: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_HEATING_MODE: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_HEATING_SYSTEM: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_DHW_SYSTEM: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_AWAY_MODE: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_HEATING_COOLING: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_OUTDOOR_UNIT_SIZE: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_FACTORY_RESET: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_PUMP_SPEED: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_ALARM_THRESHOLDS: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_REBOOT_WAIT_TIMED_OUT: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_ELECTRICITY_METER: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_INLINE_HEATER_STEPS: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_NIGHT_MODE: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_FLOW_METERS: CcvConfigErrorCode
CCV_CONFIG_ERROR_CODE_ENERGY_BALANCY_KICK: CcvConfigErrorCode

class ConfigError(_message.Message):
    __slots__ = ('ccv_config_errors',)
    CCV_CONFIG_ERRORS_FIELD_NUMBER: _ClassVar[int]
    ccv_config_errors: CcvConfigErrors

    def __init__(self, ccv_config_errors: _Optional[_Union[CcvConfigErrors, _Mapping]]=...) -> None:
        ...

class CcvConfigErrors(_message.Message):
    __slots__ = ('errors',)
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    errors: _containers.RepeatedCompositeFieldContainer[CcvConfigError]

    def __init__(self, errors: _Optional[_Iterable[_Union[CcvConfigError, _Mapping]]]=...) -> None:
        ...

class CcvConfigError(_message.Message):
    __slots__ = ('code', 'context')
    CODE_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    code: CcvConfigErrorCode
    context: str

    def __init__(self, code: _Optional[_Union[CcvConfigErrorCode, str]]=..., context: _Optional[str]=...) -> None:
        ...

class ConfigureHeatPump(_message.Message):
    __slots__ = ('config',)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: _config_pb2.Config

    def __init__(self, config: _Optional[_Union[_config_pb2.Config, _Mapping]]=...) -> None:
        ...