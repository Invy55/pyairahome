from google.protobuf import timestamp_pb2 as _timestamp_pb2
from ...peripheral.photovoltaics.v1 import config_pb2 as _config_pb2
from ...peripheral.battery.v1 import config_pb2 as _config_pb2_1
from ...grid.v1 import grid_code_preset_pb2 as _grid_code_preset_pb2
from ...grid.v1 import config_pb2 as _config_pb2_1_1
from ...controller.v1 import system_mode_pb2 as _system_mode_pb2
from ...controller.v1 import current_transformer_pb2 as _current_transformer_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class SpiAutotestStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SPI_AUTOTEST_STATUS_UNSPECIFIED: _ClassVar[SpiAutotestStatus]
    SPI_AUTOTEST_STATUS_NOT_STARTED: _ClassVar[SpiAutotestStatus]
    SPI_AUTOTEST_STATUS_RUNNING: _ClassVar[SpiAutotestStatus]
    SPI_AUTOTEST_STATUS_FINISHED_OK: _ClassVar[SpiAutotestStatus]
    SPI_AUTOTEST_STATUS_ABORTED_ERROR: _ClassVar[SpiAutotestStatus]

class SotaState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SOTA_STATE_UNSPECIFIED: _ClassVar[SotaState]
    SOTA_STATE_UP_TO_DATE: _ClassVar[SotaState]
    SOTA_STATE_SCHEDULED: _ClassVar[SotaState]
    SOTA_STATE_PENDING: _ClassVar[SotaState]
    SOTA_STATE_WORKING: _ClassVar[SotaState]
    SOTA_STATE_FAILED: _ClassVar[SotaState]

class CoreSotaStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CORE_SOTA_STATUS_UNSPECIFIED: _ClassVar[CoreSotaStatus]
    CORE_SOTA_STATUS_UP_TO_DATE: _ClassVar[CoreSotaStatus]
    CORE_SOTA_STATUS_INSTALLING: _ClassVar[CoreSotaStatus]
    CORE_SOTA_STATUS_READY_TO_REBOOT: _ClassVar[CoreSotaStatus]
    CORE_SOTA_STATUS_FAILED: _ClassVar[CoreSotaStatus]

class CmSotaControlStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CM_SOTA_CONTROL_STATUS_UNSPECIFIED: _ClassVar[CmSotaControlStatus]
    CM_SOTA_CONTROL_STATUS_IDLE: _ClassVar[CmSotaControlStatus]
    CM_SOTA_CONTROL_STATUS_RUNNING: _ClassVar[CmSotaControlStatus]
    CM_SOTA_CONTROL_STATUS_SUCCEEDED: _ClassVar[CmSotaControlStatus]
    CM_SOTA_CONTROL_STATUS_FAILED: _ClassVar[CmSotaControlStatus]

class BatteryManufacturer(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BATTERY_MANUFACTURER_UNSPECIFIED: _ClassVar[BatteryManufacturer]
    BATTERY_MANUFACTURER_AMPACE: _ClassVar[BatteryManufacturer]

class FacilityPhaseConfiguration(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FACILITY_PHASE_CONFIGURATION_UNSPECIFIED: _ClassVar[FacilityPhaseConfiguration]
    FACILITY_PHASE_CONFIGURATION_SINGLE: _ClassVar[FacilityPhaseConfiguration]
    FACILITY_PHASE_CONFIGURATION_THREE: _ClassVar[FacilityPhaseConfiguration]

class InverterModel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INVERTER_MODEL_UNSPECIFIED: _ClassVar[InverterModel]
    INVERTER_MODEL_1P3680W: _ClassVar[InverterModel]
    INVERTER_MODEL_1P7360W: _ClassVar[InverterModel]
    INVERTER_MODEL_3P10000W: _ClassVar[InverterModel]
    INVERTER_MODEL_3P15000W: _ClassVar[InverterModel]
    INVERTER_MODEL_1P6000W: _ClassVar[InverterModel]
SPI_AUTOTEST_STATUS_UNSPECIFIED: SpiAutotestStatus
SPI_AUTOTEST_STATUS_NOT_STARTED: SpiAutotestStatus
SPI_AUTOTEST_STATUS_RUNNING: SpiAutotestStatus
SPI_AUTOTEST_STATUS_FINISHED_OK: SpiAutotestStatus
SPI_AUTOTEST_STATUS_ABORTED_ERROR: SpiAutotestStatus
SOTA_STATE_UNSPECIFIED: SotaState
SOTA_STATE_UP_TO_DATE: SotaState
SOTA_STATE_SCHEDULED: SotaState
SOTA_STATE_PENDING: SotaState
SOTA_STATE_WORKING: SotaState
SOTA_STATE_FAILED: SotaState
CORE_SOTA_STATUS_UNSPECIFIED: CoreSotaStatus
CORE_SOTA_STATUS_UP_TO_DATE: CoreSotaStatus
CORE_SOTA_STATUS_INSTALLING: CoreSotaStatus
CORE_SOTA_STATUS_READY_TO_REBOOT: CoreSotaStatus
CORE_SOTA_STATUS_FAILED: CoreSotaStatus
CM_SOTA_CONTROL_STATUS_UNSPECIFIED: CmSotaControlStatus
CM_SOTA_CONTROL_STATUS_IDLE: CmSotaControlStatus
CM_SOTA_CONTROL_STATUS_RUNNING: CmSotaControlStatus
CM_SOTA_CONTROL_STATUS_SUCCEEDED: CmSotaControlStatus
CM_SOTA_CONTROL_STATUS_FAILED: CmSotaControlStatus
BATTERY_MANUFACTURER_UNSPECIFIED: BatteryManufacturer
BATTERY_MANUFACTURER_AMPACE: BatteryManufacturer
FACILITY_PHASE_CONFIGURATION_UNSPECIFIED: FacilityPhaseConfiguration
FACILITY_PHASE_CONFIGURATION_SINGLE: FacilityPhaseConfiguration
FACILITY_PHASE_CONFIGURATION_THREE: FacilityPhaseConfiguration
INVERTER_MODEL_UNSPECIFIED: InverterModel
INVERTER_MODEL_1P3680W: InverterModel
INVERTER_MODEL_1P7360W: InverterModel
INVERTER_MODEL_3P10000W: InverterModel
INVERTER_MODEL_3P15000W: InverterModel
INVERTER_MODEL_1P6000W: InverterModel

class G100Config(_message.Message):
    __slots__ = ('enabled', 'disabled')

    class Disabled(_message.Message):
        __slots__ = ()

        def __init__(self) -> None:
            ...

    class Enabled(_message.Message):
        __slots__ = ('maximum_import_limit', 'maximum_export_limit')
        MAXIMUM_IMPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
        MAXIMUM_EXPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
        maximum_import_limit: float
        maximum_export_limit: float

        def __init__(self, maximum_import_limit: _Optional[float]=..., maximum_export_limit: _Optional[float]=...) -> None:
            ...
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    DISABLED_FIELD_NUMBER: _ClassVar[int]
    enabled: G100Config.Enabled
    disabled: G100Config.Disabled

    def __init__(self, enabled: _Optional[_Union[G100Config.Enabled, _Mapping]]=..., disabled: _Optional[_Union[G100Config.Disabled, _Mapping]]=...) -> None:
        ...

class SpiAutotestTestCase(_message.Message):
    __slots__ = ('name', 'passed', 'intervention_time_ms', 'expected_intervention_time_ms', 'threshold', 'quantity')
    NAME_FIELD_NUMBER: _ClassVar[int]
    PASSED_FIELD_NUMBER: _ClassVar[int]
    INTERVENTION_TIME_MS_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_INTERVENTION_TIME_MS_FIELD_NUMBER: _ClassVar[int]
    THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    name: str
    passed: bool
    intervention_time_ms: int
    expected_intervention_time_ms: int
    threshold: float
    quantity: float

    def __init__(self, name: _Optional[str]=..., passed: bool=..., intervention_time_ms: _Optional[int]=..., expected_intervention_time_ms: _Optional[int]=..., threshold: _Optional[float]=..., quantity: _Optional[float]=...) -> None:
        ...

class SpiAutotestResult(_message.Message):
    __slots__ = ('status', 'test_cases')
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TEST_CASES_FIELD_NUMBER: _ClassVar[int]
    status: SpiAutotestStatus
    test_cases: _containers.RepeatedCompositeFieldContainer[SpiAutotestTestCase]

    def __init__(self, status: _Optional[_Union[SpiAutotestStatus, str]]=..., test_cases: _Optional[_Iterable[_Union[SpiAutotestTestCase, _Mapping]]]=...) -> None:
        ...

class GridLive(_message.Message):
    __slots__ = ('three_phase', 'single_phase')

    class SinglePhaseGridSnapshot(_message.Message):
        __slots__ = ('line_voltage', 'line_current', 'phase_shift', 'total_active_power')
        LINE_VOLTAGE_FIELD_NUMBER: _ClassVar[int]
        LINE_CURRENT_FIELD_NUMBER: _ClassVar[int]
        PHASE_SHIFT_FIELD_NUMBER: _ClassVar[int]
        TOTAL_ACTIVE_POWER_FIELD_NUMBER: _ClassVar[int]
        line_voltage: float
        line_current: float
        phase_shift: float
        total_active_power: float

        def __init__(self, line_voltage: _Optional[float]=..., line_current: _Optional[float]=..., phase_shift: _Optional[float]=..., total_active_power: _Optional[float]=...) -> None:
            ...

    class ThreePhaseGridSnapshot(_message.Message):
        __slots__ = ('line_voltage_per_phase', 'grid_current_per_phase', 'total_active_power', 'grid_phase_shift')

        class ThreePhaseGridCurrent(_message.Message):
            __slots__ = ('phase1', 'phase2', 'phase3')
            PHASE1_FIELD_NUMBER: _ClassVar[int]
            PHASE2_FIELD_NUMBER: _ClassVar[int]
            PHASE3_FIELD_NUMBER: _ClassVar[int]
            phase1: float
            phase2: float
            phase3: float

            def __init__(self, phase1: _Optional[float]=..., phase2: _Optional[float]=..., phase3: _Optional[float]=...) -> None:
                ...

        class ThreePhaseGridLineVoltage(_message.Message):
            __slots__ = ('phase1', 'phase2', 'phase3')
            PHASE1_FIELD_NUMBER: _ClassVar[int]
            PHASE2_FIELD_NUMBER: _ClassVar[int]
            PHASE3_FIELD_NUMBER: _ClassVar[int]
            phase1: float
            phase2: float
            phase3: float

            def __init__(self, phase1: _Optional[float]=..., phase2: _Optional[float]=..., phase3: _Optional[float]=...) -> None:
                ...

        class ThreePhaseGridPaseShift(_message.Message):
            __slots__ = ('phase1', 'phase2', 'phase3')
            PHASE1_FIELD_NUMBER: _ClassVar[int]
            PHASE2_FIELD_NUMBER: _ClassVar[int]
            PHASE3_FIELD_NUMBER: _ClassVar[int]
            phase1: float
            phase2: float
            phase3: float

            def __init__(self, phase1: _Optional[float]=..., phase2: _Optional[float]=..., phase3: _Optional[float]=...) -> None:
                ...
        LINE_VOLTAGE_PER_PHASE_FIELD_NUMBER: _ClassVar[int]
        GRID_CURRENT_PER_PHASE_FIELD_NUMBER: _ClassVar[int]
        TOTAL_ACTIVE_POWER_FIELD_NUMBER: _ClassVar[int]
        GRID_PHASE_SHIFT_FIELD_NUMBER: _ClassVar[int]
        line_voltage_per_phase: GridLive.ThreePhaseGridSnapshot.ThreePhaseGridLineVoltage
        grid_current_per_phase: GridLive.ThreePhaseGridSnapshot.ThreePhaseGridCurrent
        total_active_power: float
        grid_phase_shift: GridLive.ThreePhaseGridSnapshot.ThreePhaseGridPaseShift

        def __init__(self, line_voltage_per_phase: _Optional[_Union[GridLive.ThreePhaseGridSnapshot.ThreePhaseGridLineVoltage, _Mapping]]=..., grid_current_per_phase: _Optional[_Union[GridLive.ThreePhaseGridSnapshot.ThreePhaseGridCurrent, _Mapping]]=..., total_active_power: _Optional[float]=..., grid_phase_shift: _Optional[_Union[GridLive.ThreePhaseGridSnapshot.ThreePhaseGridPaseShift, _Mapping]]=...) -> None:
            ...
    THREE_PHASE_FIELD_NUMBER: _ClassVar[int]
    SINGLE_PHASE_FIELD_NUMBER: _ClassVar[int]
    three_phase: GridLive.ThreePhaseGridSnapshot
    single_phase: GridLive.SinglePhaseGridSnapshot

    def __init__(self, three_phase: _Optional[_Union[GridLive.ThreePhaseGridSnapshot, _Mapping]]=..., single_phase: _Optional[_Union[GridLive.SinglePhaseGridSnapshot, _Mapping]]=...) -> None:
        ...

class PeripheralSotaStatus(_message.Message):
    __slots__ = ('inverter', 'battery', 'pv')
    INVERTER_FIELD_NUMBER: _ClassVar[int]
    BATTERY_FIELD_NUMBER: _ClassVar[int]
    PV_FIELD_NUMBER: _ClassVar[int]
    inverter: _containers.RepeatedCompositeFieldContainer[DeviceSotaStatus]
    battery: _containers.RepeatedCompositeFieldContainer[DeviceSotaStatus]
    pv: _containers.RepeatedCompositeFieldContainer[DeviceSotaStatus]

    def __init__(self, inverter: _Optional[_Iterable[_Union[DeviceSotaStatus, _Mapping]]]=..., battery: _Optional[_Iterable[_Union[DeviceSotaStatus, _Mapping]]]=..., pv: _Optional[_Iterable[_Union[DeviceSotaStatus, _Mapping]]]=...) -> None:
        ...

class DeviceSotaStatus(_message.Message):
    __slots__ = ('pid', 'status')
    PID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    pid: str
    status: SotaState

    def __init__(self, pid: _Optional[str]=..., status: _Optional[_Union[SotaState, str]]=...) -> None:
        ...

class SotaStatus(_message.Message):
    __slots__ = ('cm_sota_control_status', 'core_sota_status')
    CM_SOTA_CONTROL_STATUS_FIELD_NUMBER: _ClassVar[int]
    CORE_SOTA_STATUS_FIELD_NUMBER: _ClassVar[int]
    cm_sota_control_status: CmSotaControlStatus
    core_sota_status: CoreSotaStatus

    def __init__(self, cm_sota_control_status: _Optional[_Union[CmSotaControlStatus, str]]=..., core_sota_status: _Optional[_Union[CoreSotaStatus, str]]=...) -> None:
        ...

class RuntimeConfiguration(_message.Message):
    __slots__ = ('mode', 'grid_config', 'battery_config', 'photovoltaics_config')
    MODE_FIELD_NUMBER: _ClassVar[int]
    GRID_CONFIG_FIELD_NUMBER: _ClassVar[int]
    BATTERY_CONFIG_FIELD_NUMBER: _ClassVar[int]
    PHOTOVOLTAICS_CONFIG_FIELD_NUMBER: _ClassVar[int]
    mode: _system_mode_pb2.SystemMode
    grid_config: _config_pb2_1_1.GridConfig
    battery_config: _config_pb2_1.BatteryConfig
    photovoltaics_config: _config_pb2.PhotovoltaicsConfig

    def __init__(self, mode: _Optional[_Union[_system_mode_pb2.SystemMode, str]]=..., grid_config: _Optional[_Union[_config_pb2_1_1.GridConfig, _Mapping]]=..., battery_config: _Optional[_Union[_config_pb2_1.BatteryConfig, _Mapping]]=..., photovoltaics_config: _Optional[_Union[_config_pb2.PhotovoltaicsConfig, _Mapping]]=...) -> None:
        ...

class ImportLimit(_message.Message):
    __slots__ = ('limit', 'last_changed_at')
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    LAST_CHANGED_AT_FIELD_NUMBER: _ClassVar[int]
    limit: int
    last_changed_at: _timestamp_pb2.Timestamp

    def __init__(self, limit: _Optional[int]=..., last_changed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=...) -> None:
        ...

class ExportLimit(_message.Message):
    __slots__ = ('limit', 'last_changed_at')
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    LAST_CHANGED_AT_FIELD_NUMBER: _ClassVar[int]
    limit: int
    last_changed_at: _timestamp_pb2.Timestamp

    def __init__(self, limit: _Optional[int]=..., last_changed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=...) -> None:
        ...

class Eso(_message.Message):
    __slots__ = ('product_id', 'app_version')
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    app_version: str

    def __init__(self, product_id: _Optional[str]=..., app_version: _Optional[str]=...) -> None:
        ...

class BatterySetConfiguration(_message.Message):
    __slots__ = ('terminal_id', 'product_id', 'power_rating', 'capacity_rating', 'c_rate_rating', 'manufacturer', 'esos', 'soc_limit_low', 'soc_limit_high', 'enable')
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_RATING_FIELD_NUMBER: _ClassVar[int]
    C_RATE_RATING_FIELD_NUMBER: _ClassVar[int]
    MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    ESOS_FIELD_NUMBER: _ClassVar[int]
    SOC_LIMIT_LOW_FIELD_NUMBER: _ClassVar[int]
    SOC_LIMIT_HIGH_FIELD_NUMBER: _ClassVar[int]
    ENABLE_FIELD_NUMBER: _ClassVar[int]
    terminal_id: str
    product_id: str
    power_rating: int
    capacity_rating: int
    c_rate_rating: float
    manufacturer: BatteryManufacturer
    esos: _containers.RepeatedCompositeFieldContainer[Eso]
    soc_limit_low: float
    soc_limit_high: float
    enable: bool

    def __init__(self, terminal_id: _Optional[str]=..., product_id: _Optional[str]=..., power_rating: _Optional[int]=..., capacity_rating: _Optional[int]=..., c_rate_rating: _Optional[float]=..., manufacturer: _Optional[_Union[BatteryManufacturer, str]]=..., esos: _Optional[_Iterable[_Union[Eso, _Mapping]]]=..., soc_limit_low: _Optional[float]=..., soc_limit_high: _Optional[float]=..., enable: bool=...) -> None:
        ...

class BatteryDiscoveryData(_message.Message):
    __slots__ = ('product_id', 'app_version', 'power_rating', 'capacity_rating', 'c_rate_rating', 'manufacturer', 'esos', 'commissioned')
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_RATING_FIELD_NUMBER: _ClassVar[int]
    C_RATE_RATING_FIELD_NUMBER: _ClassVar[int]
    MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    ESOS_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONED_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    app_version: str
    power_rating: int
    capacity_rating: int
    c_rate_rating: float
    manufacturer: BatteryManufacturer
    esos: _containers.RepeatedCompositeFieldContainer[Eso]
    commissioned: bool

    def __init__(self, product_id: _Optional[str]=..., app_version: _Optional[str]=..., power_rating: _Optional[int]=..., capacity_rating: _Optional[int]=..., c_rate_rating: _Optional[float]=..., manufacturer: _Optional[_Union[BatteryManufacturer, str]]=..., esos: _Optional[_Iterable[_Union[Eso, _Mapping]]]=..., commissioned: bool=...) -> None:
        ...

class BatteryData(_message.Message):
    __slots__ = ('discovery', 'configuration')
    DISCOVERY_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    discovery: BatteryDiscoveryData
    configuration: BatterySetConfiguration

    def __init__(self, discovery: _Optional[_Union[BatteryDiscoveryData, _Mapping]]=..., configuration: _Optional[_Union[BatterySetConfiguration, _Mapping]]=...) -> None:
        ...

class PhotovoltaicsSetConfiguration(_message.Message):
    __slots__ = ('terminal_id', 'product_id', 'power_rating', 'enable')
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_FIELD_NUMBER: _ClassVar[int]
    ENABLE_FIELD_NUMBER: _ClassVar[int]
    terminal_id: str
    product_id: str
    power_rating: int
    enable: bool

    def __init__(self, terminal_id: _Optional[str]=..., product_id: _Optional[str]=..., power_rating: _Optional[int]=..., enable: bool=...) -> None:
        ...

class PhotovoltaicsDiscoveryData(_message.Message):
    __slots__ = ('product_id', 'app_version', 'power_rating', 'commissioned')
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONED_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    app_version: str
    power_rating: int
    commissioned: bool

    def __init__(self, product_id: _Optional[str]=..., app_version: _Optional[str]=..., power_rating: _Optional[int]=..., commissioned: bool=...) -> None:
        ...

class PhotovoltaicsData(_message.Message):
    __slots__ = ('discovery', 'configuration')
    DISCOVERY_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    discovery: PhotovoltaicsDiscoveryData
    configuration: PhotovoltaicsSetConfiguration

    def __init__(self, discovery: _Optional[_Union[PhotovoltaicsDiscoveryData, _Mapping]]=..., configuration: _Optional[_Union[PhotovoltaicsSetConfiguration, _Mapping]]=...) -> None:
        ...

class InverterSetConfiguration(_message.Message):
    __slots__ = ('terminal_id', 'product_id', 'current_rating', 'power_rating', 'enable')
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CURRENT_RATING_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_FIELD_NUMBER: _ClassVar[int]
    ENABLE_FIELD_NUMBER: _ClassVar[int]
    terminal_id: str
    product_id: str
    current_rating: float
    power_rating: int
    enable: bool

    def __init__(self, terminal_id: _Optional[str]=..., product_id: _Optional[str]=..., current_rating: _Optional[float]=..., power_rating: _Optional[int]=..., enable: bool=...) -> None:
        ...

class InverterDiscoveryData(_message.Message):
    __slots__ = ('product_id', 'app_version', 'power_rating', 'current_rating', 'commissioned')
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_FIELD_NUMBER: _ClassVar[int]
    CURRENT_RATING_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONED_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    app_version: str
    power_rating: int
    current_rating: float
    commissioned: bool

    def __init__(self, product_id: _Optional[str]=..., app_version: _Optional[str]=..., power_rating: _Optional[int]=..., current_rating: _Optional[float]=..., commissioned: bool=...) -> None:
        ...

class InverterData(_message.Message):
    __slots__ = ('discovery', 'configuration')
    DISCOVERY_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    discovery: InverterDiscoveryData
    configuration: InverterSetConfiguration

    def __init__(self, discovery: _Optional[_Union[InverterDiscoveryData, _Mapping]]=..., configuration: _Optional[_Union[InverterSetConfiguration, _Mapping]]=...) -> None:
        ...

class PowerDevices(_message.Message):
    __slots__ = ('inverter', 'photovoltaics', 'batteries')
    INVERTER_FIELD_NUMBER: _ClassVar[int]
    PHOTOVOLTAICS_FIELD_NUMBER: _ClassVar[int]
    BATTERIES_FIELD_NUMBER: _ClassVar[int]
    inverter: _containers.RepeatedCompositeFieldContainer[InverterData]
    photovoltaics: _containers.RepeatedCompositeFieldContainer[PhotovoltaicsData]
    batteries: _containers.RepeatedCompositeFieldContainer[BatteryData]

    def __init__(self, inverter: _Optional[_Iterable[_Union[InverterData, _Mapping]]]=..., photovoltaics: _Optional[_Iterable[_Union[PhotovoltaicsData, _Mapping]]]=..., batteries: _Optional[_Iterable[_Union[BatteryData, _Mapping]]]=...) -> None:
        ...

class SotaSchedule(_message.Message):
    __slots__ = ('battery', 'inverter', 'photovoltaics')
    BATTERY_FIELD_NUMBER: _ClassVar[int]
    INVERTER_FIELD_NUMBER: _ClassVar[int]
    PHOTOVOLTAICS_FIELD_NUMBER: _ClassVar[int]
    battery: str
    inverter: str
    photovoltaics: str

    def __init__(self, battery: _Optional[str]=..., inverter: _Optional[str]=..., photovoltaics: _Optional[str]=...) -> None:
        ...

class FacilityConfiguration(_message.Message):
    __slots__ = ('main_fuse', 'phases', 'active_power_rating_neg', 'active_power_rating_pos')
    MAIN_FUSE_FIELD_NUMBER: _ClassVar[int]
    PHASES_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_POWER_RATING_NEG_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_POWER_RATING_POS_FIELD_NUMBER: _ClassVar[int]
    main_fuse: int
    phases: FacilityPhaseConfiguration
    active_power_rating_neg: int
    active_power_rating_pos: int

    def __init__(self, main_fuse: _Optional[int]=..., phases: _Optional[_Union[FacilityPhaseConfiguration, str]]=..., active_power_rating_neg: _Optional[int]=..., active_power_rating_pos: _Optional[int]=...) -> None:
        ...

class InterpretedInverter(_message.Message):
    __slots__ = ('product_id', 'interpreted_kind')
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    INTERPRETED_KIND_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    interpreted_kind: InverterModel

    def __init__(self, product_id: _Optional[str]=..., interpreted_kind: _Optional[_Union[InverterModel, str]]=...) -> None:
        ...

class CoreConnection(_message.Message):
    __slots__ = ('installation_api_connected_ip', 'integration_api_connected_ip')
    INSTALLATION_API_CONNECTED_IP_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_API_CONNECTED_IP_FIELD_NUMBER: _ClassVar[int]
    installation_api_connected_ip: str
    integration_api_connected_ip: str

    def __init__(self, installation_api_connected_ip: _Optional[str]=..., integration_api_connected_ip: _Optional[str]=...) -> None:
        ...

class PowerInstallationState(_message.Message):
    __slots__ = ('paired_core_serial', 'paired_core_app_version', 'grid_code_preset', 'facility_configuration', 'devices', 'microgrid_powered', 'current_transformer_state', 'runtime_configuration', 'core_connection', 'interpreted_inverter', 'export_limit', 'import_limit', 'sota_status', 'microgrid_voltage', 'sota_schedule', 'peripheral_sota_status', 'grid_live', 'spi_autotest_result', 'g100_config')
    PAIRED_CORE_SERIAL_FIELD_NUMBER: _ClassVar[int]
    PAIRED_CORE_APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    GRID_CODE_PRESET_FIELD_NUMBER: _ClassVar[int]
    FACILITY_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    MICROGRID_POWERED_FIELD_NUMBER: _ClassVar[int]
    CURRENT_TRANSFORMER_STATE_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_CONFIGURATION_FIELD_NUMBER: _ClassVar[int]
    CORE_CONNECTION_FIELD_NUMBER: _ClassVar[int]
    INTERPRETED_INVERTER_FIELD_NUMBER: _ClassVar[int]
    EXPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
    IMPORT_LIMIT_FIELD_NUMBER: _ClassVar[int]
    SOTA_STATUS_FIELD_NUMBER: _ClassVar[int]
    MICROGRID_VOLTAGE_FIELD_NUMBER: _ClassVar[int]
    SOTA_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    PERIPHERAL_SOTA_STATUS_FIELD_NUMBER: _ClassVar[int]
    GRID_LIVE_FIELD_NUMBER: _ClassVar[int]
    SPI_AUTOTEST_RESULT_FIELD_NUMBER: _ClassVar[int]
    G100_CONFIG_FIELD_NUMBER: _ClassVar[int]
    paired_core_serial: str
    paired_core_app_version: str
    grid_code_preset: _grid_code_preset_pb2.GridCodePreset
    facility_configuration: FacilityConfiguration
    devices: PowerDevices
    microgrid_powered: bool
    current_transformer_state: _current_transformer_pb2.CurrentTransformerState
    runtime_configuration: RuntimeConfiguration
    core_connection: CoreConnection
    interpreted_inverter: InterpretedInverter
    export_limit: ExportLimit
    import_limit: ImportLimit
    sota_status: SotaStatus
    microgrid_voltage: float
    sota_schedule: SotaSchedule
    peripheral_sota_status: PeripheralSotaStatus
    grid_live: GridLive
    spi_autotest_result: SpiAutotestResult
    g100_config: G100Config

    def __init__(self, paired_core_serial: _Optional[str]=..., paired_core_app_version: _Optional[str]=..., grid_code_preset: _Optional[_Union[_grid_code_preset_pb2.GridCodePreset, str]]=..., facility_configuration: _Optional[_Union[FacilityConfiguration, _Mapping]]=..., devices: _Optional[_Union[PowerDevices, _Mapping]]=..., microgrid_powered: bool=..., current_transformer_state: _Optional[_Union[_current_transformer_pb2.CurrentTransformerState, _Mapping]]=..., runtime_configuration: _Optional[_Union[RuntimeConfiguration, _Mapping]]=..., core_connection: _Optional[_Union[CoreConnection, _Mapping]]=..., interpreted_inverter: _Optional[_Union[InterpretedInverter, _Mapping]]=..., export_limit: _Optional[_Union[ExportLimit, _Mapping]]=..., import_limit: _Optional[_Union[ImportLimit, _Mapping]]=..., sota_status: _Optional[_Union[SotaStatus, _Mapping]]=..., microgrid_voltage: _Optional[float]=..., sota_schedule: _Optional[_Union[SotaSchedule, _Mapping]]=..., peripheral_sota_status: _Optional[_Union[PeripheralSotaStatus, _Mapping]]=..., grid_live: _Optional[_Union[GridLive, _Mapping]]=..., spi_autotest_result: _Optional[_Union[SpiAutotestResult, _Mapping]]=..., g100_config: _Optional[_Union[G100Config, _Mapping]]=...) -> None:
        ...