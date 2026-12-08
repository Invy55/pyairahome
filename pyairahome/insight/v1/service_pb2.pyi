from ...util.v2 import uuid_pb2 as _uuid_pb2
from ...util.v1 import local_date_time_pb2 as _local_date_time_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Granularity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRANULARITY_UNSPECIFIED: _ClassVar[Granularity]
    GRANULARITY_HOURLY: _ClassVar[Granularity]
    GRANULARITY_DAILY: _ClassVar[Granularity]
    GRANULARITY_MONTHLY: _ClassVar[Granularity]
    GRANULARITY_QUARTER_HOURLY: _ClassVar[Granularity]
GRANULARITY_UNSPECIFIED: Granularity
GRANULARITY_HOURLY: Granularity
GRANULARITY_DAILY: Granularity
GRANULARITY_MONTHLY: Granularity
GRANULARITY_QUARTER_HOURLY: Granularity

class InsightsMetadata(_message.Message):
    __slots__ = ("insight_type", "earliest_available_time")
    class InsightType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        INSIGHT_TYPE_UNSPECIFIED: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_ENERGY_EFFICIENCY: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_HEAT_PUMP: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_OPTIMISATION_SAVINGS: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_PHOTOVOLTAIC_FLOW: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_TOTAL_PHOTOVOLTAIC_USAGE_BREAKDOWN: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_BATTERY_FLOW: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_BATTERY_STATE_OF_CHARGE: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_HOUSEHOLD: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_GRID_FLOW: _ClassVar[InsightsMetadata.InsightType]
        INSIGHT_TYPE_GRID_INDEPENDENCE: _ClassVar[InsightsMetadata.InsightType]
    INSIGHT_TYPE_UNSPECIFIED: InsightsMetadata.InsightType
    INSIGHT_TYPE_ENERGY_EFFICIENCY: InsightsMetadata.InsightType
    INSIGHT_TYPE_HEAT_PUMP: InsightsMetadata.InsightType
    INSIGHT_TYPE_OPTIMISATION_SAVINGS: InsightsMetadata.InsightType
    INSIGHT_TYPE_PHOTOVOLTAIC_FLOW: InsightsMetadata.InsightType
    INSIGHT_TYPE_TOTAL_PHOTOVOLTAIC_USAGE_BREAKDOWN: InsightsMetadata.InsightType
    INSIGHT_TYPE_BATTERY_FLOW: InsightsMetadata.InsightType
    INSIGHT_TYPE_BATTERY_STATE_OF_CHARGE: InsightsMetadata.InsightType
    INSIGHT_TYPE_HOUSEHOLD: InsightsMetadata.InsightType
    INSIGHT_TYPE_GRID_FLOW: InsightsMetadata.InsightType
    INSIGHT_TYPE_GRID_INDEPENDENCE: InsightsMetadata.InsightType
    INSIGHT_TYPE_FIELD_NUMBER: _ClassVar[int]
    EARLIEST_AVAILABLE_TIME_FIELD_NUMBER: _ClassVar[int]
    insight_type: InsightsMetadata.InsightType
    earliest_available_time: _local_date_time_pb2.LocalDateTime
    def __init__(self, insight_type: _Optional[_Union[InsightsMetadata.InsightType, str]] = ..., earliest_available_time: _Optional[_Union[_local_date_time_pb2.LocalDateTime, _Mapping]] = ...) -> None: ...

class GetAvailableInsightsMetadataResponse(_message.Message):
    __slots__ = ("insights_metadata",)
    INSIGHTS_METADATA_FIELD_NUMBER: _ClassVar[int]
    insights_metadata: _containers.RepeatedCompositeFieldContainer[InsightsMetadata]
    def __init__(self, insights_metadata: _Optional[_Iterable[_Union[InsightsMetadata, _Mapping]]] = ...) -> None: ...

class GetAvailableInsightsMetadataRequest(_message.Message):
    __slots__ = ("household_id",)
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...

class GetGridIndependenceLast24HoursResponse(_message.Message):
    __slots__ = ("grid_independence_percentage", "data_integrity")
    GRID_INDEPENDENCE_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    DATA_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    grid_independence_percentage: float
    data_integrity: DataIntegrity
    def __init__(self, grid_independence_percentage: _Optional[float] = ..., data_integrity: _Optional[_Union[DataIntegrity, _Mapping]] = ...) -> None: ...

class GetGridIndependenceLast24HoursRequest(_message.Message):
    __slots__ = ("household_id",)
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...

class HouseholdConsumptionInsight(_message.Message):
    __slots__ = ("time_window", "energy_consumed_by_load", "energy_consumed_by_heat_pump", "data_integrity")
    TIME_WINDOW_FIELD_NUMBER: _ClassVar[int]
    ENERGY_CONSUMED_BY_LOAD_FIELD_NUMBER: _ClassVar[int]
    ENERGY_CONSUMED_BY_HEAT_PUMP_FIELD_NUMBER: _ClassVar[int]
    DATA_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    time_window: TimeWindow
    energy_consumed_by_load: int
    energy_consumed_by_heat_pump: int
    data_integrity: DataIntegrity
    def __init__(self, time_window: _Optional[_Union[TimeWindow, _Mapping]] = ..., energy_consumed_by_load: _Optional[int] = ..., energy_consumed_by_heat_pump: _Optional[int] = ..., data_integrity: _Optional[_Union[DataIntegrity, _Mapping]] = ...) -> None: ...

class GetHouseholdInsightsResponse(_message.Message):
    __slots__ = ("consumed_values", "payload")
    CONSUMED_VALUES_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    consumed_values: _containers.RepeatedCompositeFieldContainer[Energy]
    payload: _containers.RepeatedCompositeFieldContainer[HouseholdConsumptionInsight]
    def __init__(self, consumed_values: _Optional[_Iterable[_Union[Energy, _Mapping]]] = ..., payload: _Optional[_Iterable[_Union[HouseholdConsumptionInsight, _Mapping]]] = ...) -> None: ...

class GetHouseholdInsightsRequest(_message.Message):
    __slots__ = ("household_id", "time_window", "granularity")
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    TIME_WINDOW_FIELD_NUMBER: _ClassVar[int]
    GRANULARITY_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    time_window: TimeWindow
    granularity: Granularity
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., time_window: _Optional[_Union[TimeWindow, _Mapping]] = ..., granularity: _Optional[_Union[Granularity, str]] = ...) -> None: ...

class GetBatteryStateOfChargeInsightsResponse(_message.Message):
    __slots__ = ("battery_states",)
    BATTERY_STATES_FIELD_NUMBER: _ClassVar[int]
    battery_states: _containers.RepeatedCompositeFieldContainer[BatteryState]
    def __init__(self, battery_states: _Optional[_Iterable[_Union[BatteryState, _Mapping]]] = ...) -> None: ...

class GetBatteryStateOfChargeInsightsRequest(_message.Message):
    __slots__ = ("household_id", "day")
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    DAY_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    day: _local_date_time_pb2.LocalDateTime
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., day: _Optional[_Union[_local_date_time_pb2.LocalDateTime, _Mapping]] = ...) -> None: ...

class BatteryState(_message.Message):
    __slots__ = ("time_window", "charge_percentage")
    TIME_WINDOW_FIELD_NUMBER: _ClassVar[int]
    CHARGE_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    time_window: TimeWindow
    charge_percentage: int
    def __init__(self, time_window: _Optional[_Union[TimeWindow, _Mapping]] = ..., charge_percentage: _Optional[int] = ...) -> None: ...

class GetGridInsightsResponse(_message.Message):
    __slots__ = ("imported_values", "exported_values")
    IMPORTED_VALUES_FIELD_NUMBER: _ClassVar[int]
    EXPORTED_VALUES_FIELD_NUMBER: _ClassVar[int]
    imported_values: _containers.RepeatedCompositeFieldContainer[Energy]
    exported_values: _containers.RepeatedCompositeFieldContainer[Energy]
    def __init__(self, imported_values: _Optional[_Iterable[_Union[Energy, _Mapping]]] = ..., exported_values: _Optional[_Iterable[_Union[Energy, _Mapping]]] = ...) -> None: ...

class GetGridInsightsRequest(_message.Message):
    __slots__ = ("household_id", "time_window", "granularity")
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    TIME_WINDOW_FIELD_NUMBER: _ClassVar[int]
    GRANULARITY_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    time_window: TimeWindow
    granularity: Granularity
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., time_window: _Optional[_Union[TimeWindow, _Mapping]] = ..., granularity: _Optional[_Union[Granularity, str]] = ...) -> None: ...

class PhotovoltaicInsights(_message.Message):
    __slots__ = ("device_id", "produced_values")
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCED_VALUES_FIELD_NUMBER: _ClassVar[int]
    device_id: str
    produced_values: _containers.RepeatedCompositeFieldContainer[Energy]
    def __init__(self, device_id: _Optional[str] = ..., produced_values: _Optional[_Iterable[_Union[Energy, _Mapping]]] = ...) -> None: ...

class GetPhotovoltaicInsightsResponse(_message.Message):
    __slots__ = ("photovoltaic_insights",)
    PHOTOVOLTAIC_INSIGHTS_FIELD_NUMBER: _ClassVar[int]
    photovoltaic_insights: _containers.RepeatedCompositeFieldContainer[PhotovoltaicInsights]
    def __init__(self, photovoltaic_insights: _Optional[_Iterable[_Union[PhotovoltaicInsights, _Mapping]]] = ...) -> None: ...

class GetPhotovoltaicInsightsRequest(_message.Message):
    __slots__ = ("household_id", "time_window", "granularity")
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    TIME_WINDOW_FIELD_NUMBER: _ClassVar[int]
    GRANULARITY_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    time_window: TimeWindow
    granularity: Granularity
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., time_window: _Optional[_Union[TimeWindow, _Mapping]] = ..., granularity: _Optional[_Union[Granularity, str]] = ...) -> None: ...

class Energy(_message.Message):
    __slots__ = ("time_window", "energy", "data_integrity")
    TIME_WINDOW_FIELD_NUMBER: _ClassVar[int]
    ENERGY_FIELD_NUMBER: _ClassVar[int]
    DATA_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    time_window: TimeWindow
    energy: int
    data_integrity: DataIntegrity
    def __init__(self, time_window: _Optional[_Union[TimeWindow, _Mapping]] = ..., energy: _Optional[int] = ..., data_integrity: _Optional[_Union[DataIntegrity, _Mapping]] = ...) -> None: ...

class TimeWindow(_message.Message):
    __slots__ = ("start_time", "end_time", "local_start_time", "local_end_time")
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    LOCAL_START_TIME_FIELD_NUMBER: _ClassVar[int]
    LOCAL_END_TIME_FIELD_NUMBER: _ClassVar[int]
    start_time: _timestamp_pb2.Timestamp
    end_time: _timestamp_pb2.Timestamp
    local_start_time: _local_date_time_pb2.LocalDateTime
    local_end_time: _local_date_time_pb2.LocalDateTime
    def __init__(self, start_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., end_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., local_start_time: _Optional[_Union[_local_date_time_pb2.LocalDateTime, _Mapping]] = ..., local_end_time: _Optional[_Union[_local_date_time_pb2.LocalDateTime, _Mapping]] = ...) -> None: ...

class DataIntegrity(_message.Message):
    __slots__ = ("data_complete",)
    DATA_COMPLETE_FIELD_NUMBER: _ClassVar[int]
    data_complete: bool
    def __init__(self, data_complete: bool = ...) -> None: ...
