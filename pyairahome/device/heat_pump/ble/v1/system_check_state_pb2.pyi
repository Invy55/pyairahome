from google.protobuf import duration_pb2 as _duration_pb2
from ...telemetry.v1.ccv.v1 import telemetry_data_pb2 as _telemetry_data_pb2
from ...state.v1 import state_pb2 as _state_pb2
from ...state.v1 import error_pb2 as _error_pb2
from ...config.v1.ccv.v1 import ccv_config_pb2 as _ccv_config_pb2
from . import main_pump_flow_pb2 as _main_pump_flow_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class AirPurgingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AIR_PURGING_STATE_UNSPECIFIED: _ClassVar[AirPurgingState]
    AIR_PURGING_STATE_NOT_STARTED: _ClassVar[AirPurgingState]
    AIR_PURGING_STATE_STARTED: _ClassVar[AirPurgingState]
    AIR_PURGING_STATE_DONE: _ClassVar[AirPurgingState]

class TestType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TEST_TYPE_UNSPECIFIED: _ClassVar[TestType]
    TEST_TYPE_AIR_PURGING_HEAT: _ClassVar[TestType]
    TEST_TYPE_HEAT_FLOW: _ClassVar[TestType]
    TEST_TYPE_AIR_PURGING_DHW: _ClassVar[TestType]
    TEST_TYPE_DHW_FLOW: _ClassVar[TestType]
    TEST_TYPE_MANUAL_INTERACTION: _ClassVar[TestType]
    TEST_TYPE_HEAT_FLOW_OPTIMIZATION: _ClassVar[TestType]
    TEST_TYPE_DHW_FLOW_OPTIMIZATION: _ClassVar[TestType]
    TEST_TYPE_INLINE_HEATER: _ClassVar[TestType]
    TEST_TYPE_COMPRESSOR_SPEED: _ClassVar[TestType]
AIR_PURGING_STATE_UNSPECIFIED: AirPurgingState
AIR_PURGING_STATE_NOT_STARTED: AirPurgingState
AIR_PURGING_STATE_STARTED: AirPurgingState
AIR_PURGING_STATE_DONE: AirPurgingState
TEST_TYPE_UNSPECIFIED: TestType
TEST_TYPE_AIR_PURGING_HEAT: TestType
TEST_TYPE_HEAT_FLOW: TestType
TEST_TYPE_AIR_PURGING_DHW: TestType
TEST_TYPE_DHW_FLOW: TestType
TEST_TYPE_MANUAL_INTERACTION: TestType
TEST_TYPE_HEAT_FLOW_OPTIMIZATION: TestType
TEST_TYPE_DHW_FLOW_OPTIMIZATION: TestType
TEST_TYPE_INLINE_HEATER: TestType
TEST_TYPE_COMPRESSOR_SPEED: TestType

class SystemCheckState(_message.Message):
    __slots__ = ('errors', 'sensor_values', 'air_purging', 'energy_calculation', 'system_check_mode_enabled', 'calculated_setpoints', 'circulation_pump_status', 'inline_heater_status', 'valve_status', 'smart_grid', 'megmet_status', 'energy_balance', 'heating_mode', 'manual_mode_enabled', 'operating_status', 'main_pump_flow_state', 'force_heating', 'started_test', 'external_hardware', 'flow_optimization', 'inline_heater_test', 'compressor_speed_test', 'unit_code')
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    SENSOR_VALUES_FIELD_NUMBER: _ClassVar[int]
    AIR_PURGING_FIELD_NUMBER: _ClassVar[int]
    ENERGY_CALCULATION_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_CHECK_MODE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    CALCULATED_SETPOINTS_FIELD_NUMBER: _ClassVar[int]
    CIRCULATION_PUMP_STATUS_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_STATUS_FIELD_NUMBER: _ClassVar[int]
    VALVE_STATUS_FIELD_NUMBER: _ClassVar[int]
    SMART_GRID_FIELD_NUMBER: _ClassVar[int]
    MEGMET_STATUS_FIELD_NUMBER: _ClassVar[int]
    ENERGY_BALANCE_FIELD_NUMBER: _ClassVar[int]
    HEATING_MODE_FIELD_NUMBER: _ClassVar[int]
    MANUAL_MODE_ENABLED_FIELD_NUMBER: _ClassVar[int]
    OPERATING_STATUS_FIELD_NUMBER: _ClassVar[int]
    MAIN_PUMP_FLOW_STATE_FIELD_NUMBER: _ClassVar[int]
    FORCE_HEATING_FIELD_NUMBER: _ClassVar[int]
    STARTED_TEST_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_HARDWARE_FIELD_NUMBER: _ClassVar[int]
    FLOW_OPTIMIZATION_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_TEST_FIELD_NUMBER: _ClassVar[int]
    COMPRESSOR_SPEED_TEST_FIELD_NUMBER: _ClassVar[int]
    UNIT_CODE_FIELD_NUMBER: _ClassVar[int]
    errors: _containers.RepeatedCompositeFieldContainer[_error_pb2.Error]
    sensor_values: _telemetry_data_pb2.SensorValues
    air_purging: AirPurging
    energy_calculation: _telemetry_data_pb2.EnergyCalculation
    system_check_mode_enabled: bool
    calculated_setpoints: _telemetry_data_pb2.CalculatedSetpoints
    circulation_pump_status: _telemetry_data_pb2.CirculationPumpStatus
    inline_heater_status: _telemetry_data_pb2.InlineHeaterStatus
    valve_status: _telemetry_data_pb2.ValveStatus
    smart_grid: _telemetry_data_pb2.SmartGrid
    megmet_status: _telemetry_data_pb2.MegmetStatus
    energy_balance: _telemetry_data_pb2.EnergyBalance
    heating_mode: _telemetry_data_pb2.HeatingMode
    manual_mode_enabled: bool
    operating_status: _state_pb2.OperatingStatus
    main_pump_flow_state: _main_pump_flow_pb2.MainPumpFlowState
    force_heating: ForceHeating
    started_test: TestType
    external_hardware: ExternalHardware
    flow_optimization: FlowOptimization
    inline_heater_test: InlineHeaterTest
    compressor_speed_test: CompressorSpeedTest
    unit_code: _telemetry_data_pb2.UnitCode

    def __init__(self, errors: _Optional[_Iterable[_Union[_error_pb2.Error, _Mapping]]]=..., sensor_values: _Optional[_Union[_telemetry_data_pb2.SensorValues, _Mapping]]=..., air_purging: _Optional[_Union[AirPurging, _Mapping]]=..., energy_calculation: _Optional[_Union[_telemetry_data_pb2.EnergyCalculation, _Mapping]]=..., system_check_mode_enabled: bool=..., calculated_setpoints: _Optional[_Union[_telemetry_data_pb2.CalculatedSetpoints, _Mapping]]=..., circulation_pump_status: _Optional[_Union[_telemetry_data_pb2.CirculationPumpStatus, _Mapping]]=..., inline_heater_status: _Optional[_Union[_telemetry_data_pb2.InlineHeaterStatus, _Mapping]]=..., valve_status: _Optional[_Union[_telemetry_data_pb2.ValveStatus, _Mapping]]=..., smart_grid: _Optional[_Union[_telemetry_data_pb2.SmartGrid, _Mapping]]=..., megmet_status: _Optional[_Union[_telemetry_data_pb2.MegmetStatus, _Mapping]]=..., energy_balance: _Optional[_Union[_telemetry_data_pb2.EnergyBalance, _Mapping]]=..., heating_mode: _Optional[_Union[_telemetry_data_pb2.HeatingMode, _Mapping]]=..., manual_mode_enabled: bool=..., operating_status: _Optional[_Union[_state_pb2.OperatingStatus, str]]=..., main_pump_flow_state: _Optional[_Union[_main_pump_flow_pb2.MainPumpFlowState, str]]=..., force_heating: _Optional[_Union[ForceHeating, _Mapping]]=..., started_test: _Optional[_Union[TestType, str]]=..., external_hardware: _Optional[_Union[ExternalHardware, _Mapping]]=..., flow_optimization: _Optional[_Union[FlowOptimization, _Mapping]]=..., inline_heater_test: _Optional[_Union[InlineHeaterTest, _Mapping]]=..., compressor_speed_test: _Optional[_Union[CompressorSpeedTest, _Mapping]]=..., unit_code: _Optional[_Union[_telemetry_data_pb2.UnitCode, _Mapping]]=...) -> None:
        ...

class CompressorSpeedTest(_message.Message):
    __slots__ = ('speed', 'mode', 'progress', 'runtime', 'total_time', 'last_error')

    class Error(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ERROR_UNSPECIFIED: _ClassVar[CompressorSpeedTest.Error]
        ERROR_FLOW_TOO_LOW: _ClassVar[CompressorSpeedTest.Error]
        ERROR_DHW_TANK_TEMPERATURE_TOO_HIGH: _ClassVar[CompressorSpeedTest.Error]
        ERROR_BUFFER_TANK_TEMPERATURE_TOO_HIGH: _ClassVar[CompressorSpeedTest.Error]
        ERROR_PRESSURE_DIFFERENCE_TOO_HIGH: _ClassVar[CompressorSpeedTest.Error]
        ERROR_TIMED_OUT: _ClassVar[CompressorSpeedTest.Error]
        ERROR_TEST_CANCELED: _ClassVar[CompressorSpeedTest.Error]
    ERROR_UNSPECIFIED: CompressorSpeedTest.Error
    ERROR_FLOW_TOO_LOW: CompressorSpeedTest.Error
    ERROR_DHW_TANK_TEMPERATURE_TOO_HIGH: CompressorSpeedTest.Error
    ERROR_BUFFER_TANK_TEMPERATURE_TOO_HIGH: CompressorSpeedTest.Error
    ERROR_PRESSURE_DIFFERENCE_TOO_HIGH: CompressorSpeedTest.Error
    ERROR_TIMED_OUT: CompressorSpeedTest.Error
    ERROR_TEST_CANCELED: CompressorSpeedTest.Error

    class Progress(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PROGRESS_UNSPECIFIED: _ClassVar[CompressorSpeedTest.Progress]
        PROGRESS_STOPPED: _ClassVar[CompressorSpeedTest.Progress]
        PROGRESS_STARTING: _ClassVar[CompressorSpeedTest.Progress]
        PROGRESS_RUNNING: _ClassVar[CompressorSpeedTest.Progress]
    PROGRESS_UNSPECIFIED: CompressorSpeedTest.Progress
    PROGRESS_STOPPED: CompressorSpeedTest.Progress
    PROGRESS_STARTING: CompressorSpeedTest.Progress
    PROGRESS_RUNNING: CompressorSpeedTest.Progress

    class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MODE_UNSPECIFIED: _ClassVar[CompressorSpeedTest.Mode]
        MODE_COOLING: _ClassVar[CompressorSpeedTest.Mode]
        MODE_HEATING: _ClassVar[CompressorSpeedTest.Mode]
    MODE_UNSPECIFIED: CompressorSpeedTest.Mode
    MODE_COOLING: CompressorSpeedTest.Mode
    MODE_HEATING: CompressorSpeedTest.Mode
    SPEED_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_FIELD_NUMBER: _ClassVar[int]
    TOTAL_TIME_FIELD_NUMBER: _ClassVar[int]
    LAST_ERROR_FIELD_NUMBER: _ClassVar[int]
    speed: int
    mode: CompressorSpeedTest.Mode
    progress: CompressorSpeedTest.Progress
    runtime: _duration_pb2.Duration
    total_time: _duration_pb2.Duration
    last_error: CompressorSpeedTest.Error

    def __init__(self, speed: _Optional[int]=..., mode: _Optional[_Union[CompressorSpeedTest.Mode, str]]=..., progress: _Optional[_Union[CompressorSpeedTest.Progress, str]]=..., runtime: _Optional[_Union[_duration_pb2.Duration, _Mapping]]=..., total_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]]=..., last_error: _Optional[_Union[CompressorSpeedTest.Error, str]]=...) -> None:
        ...

class InlineHeaterTest(_message.Message):
    __slots__ = ('progress', 'total_test_time', 'runtime', 'tested_step')

    class TestedStep(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        TESTED_STEP_UNSPECIFIED: _ClassVar[InlineHeaterTest.TestedStep]
        TESTED_STEP_STEP_1: _ClassVar[InlineHeaterTest.TestedStep]
        TESTED_STEP_STEP_2: _ClassVar[InlineHeaterTest.TestedStep]
        TESTED_STEP_STEP_3: _ClassVar[InlineHeaterTest.TestedStep]
    TESTED_STEP_UNSPECIFIED: InlineHeaterTest.TestedStep
    TESTED_STEP_STEP_1: InlineHeaterTest.TestedStep
    TESTED_STEP_STEP_2: InlineHeaterTest.TestedStep
    TESTED_STEP_STEP_3: InlineHeaterTest.TestedStep

    class Progress(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PROGRESS_UNSPECIFIED: _ClassVar[InlineHeaterTest.Progress]
        PROGRESS_FLOW_CHECK: _ClassVar[InlineHeaterTest.Progress]
        PROGRESS_HEATING: _ClassVar[InlineHeaterTest.Progress]
        PROGRESS_DONE: _ClassVar[InlineHeaterTest.Progress]
        PROGRESS_FAILED_FLOW_CHECK: _ClassVar[InlineHeaterTest.Progress]
        PROGRESS_FAILED_CONTROL_BOARD_COMMUNICATION: _ClassVar[InlineHeaterTest.Progress]
        PROGRESS_INVALID_ARGUMENT: _ClassVar[InlineHeaterTest.Progress]
    PROGRESS_UNSPECIFIED: InlineHeaterTest.Progress
    PROGRESS_FLOW_CHECK: InlineHeaterTest.Progress
    PROGRESS_HEATING: InlineHeaterTest.Progress
    PROGRESS_DONE: InlineHeaterTest.Progress
    PROGRESS_FAILED_FLOW_CHECK: InlineHeaterTest.Progress
    PROGRESS_FAILED_CONTROL_BOARD_COMMUNICATION: InlineHeaterTest.Progress
    PROGRESS_INVALID_ARGUMENT: InlineHeaterTest.Progress
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_TEST_TIME_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_FIELD_NUMBER: _ClassVar[int]
    TESTED_STEP_FIELD_NUMBER: _ClassVar[int]
    progress: InlineHeaterTest.Progress
    total_test_time: _duration_pb2.Duration
    runtime: _duration_pb2.Duration
    tested_step: InlineHeaterTest.TestedStep

    def __init__(self, progress: _Optional[_Union[InlineHeaterTest.Progress, str]]=..., total_test_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]]=..., runtime: _Optional[_Union[_duration_pb2.Duration, _Mapping]]=..., tested_step: _Optional[_Union[InlineHeaterTest.TestedStep, str]]=...) -> None:
        ...

class FlowOptimization(_message.Message):
    __slots__ = ('min_pump_speed', 'outdoor_unit_size')
    MIN_PUMP_SPEED_FIELD_NUMBER: _ClassVar[int]
    OUTDOOR_UNIT_SIZE_FIELD_NUMBER: _ClassVar[int]
    min_pump_speed: int
    outdoor_unit_size: _ccv_config_pb2.OutdoorUnitSize

    def __init__(self, min_pump_speed: _Optional[int]=..., outdoor_unit_size: _Optional[_Union[_ccv_config_pb2.OutdoorUnitSize, str]]=...) -> None:
        ...

class ForceHeating(_message.Message):
    __slots__ = ('enabled', 'remaining_time')
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    REMAINING_TIME_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    remaining_time: _duration_pb2.Duration

    def __init__(self, enabled: bool=..., remaining_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]]=...) -> None:
        ...

class ExternalHardware(_message.Message):
    __slots__ = ('p1', 'p2', 'mv1', 'mv2', 'inline_heater_config')
    P1_FIELD_NUMBER: _ClassVar[int]
    P2_FIELD_NUMBER: _ClassVar[int]
    MV1_FIELD_NUMBER: _ClassVar[int]
    MV2_FIELD_NUMBER: _ClassVar[int]
    INLINE_HEATER_CONFIG_FIELD_NUMBER: _ClassVar[int]
    p1: bool
    p2: bool
    mv1: bool
    mv2: bool
    inline_heater_config: _ccv_config_pb2.InlineHeater

    def __init__(self, p1: bool=..., p2: bool=..., mv1: bool=..., mv2: bool=..., inline_heater_config: _Optional[_Union[_ccv_config_pb2.InlineHeater, _Mapping]]=...) -> None:
        ...

class AirPurging(_message.Message):
    __slots__ = ('progress', 'state')
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    progress: int
    state: AirPurgingState

    def __init__(self, progress: _Optional[int]=..., state: _Optional[_Union[AirPurgingState, str]]=...) -> None:
        ...