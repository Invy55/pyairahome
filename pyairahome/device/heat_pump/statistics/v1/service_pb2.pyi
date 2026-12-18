from .....util.v2 import uuid_pb2 as _uuid_pb2
from .....util.v1 import year_month_pb2 as _year_month_pb2
from .....util.v1 import money_pb2 as _money_pb2
from .....util.v1 import local_date_time_pb2 as _local_date_time_pb2
from .....insight.v1 import service_pb2 as _service_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class InsightProblem(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INSIGHT_PROBLEM_UNSPECIFIED: _ClassVar[InsightProblem]
    INSIGHT_PROBLEM_TOO_EARLY: _ClassVar[InsightProblem]
    INSIGHT_PROBLEM_OFFLINE: _ClassVar[InsightProblem]
    INSIGHT_PROBLEM_SENSOR: _ClassVar[InsightProblem]
    INSIGHT_PROBLEM_OFFLINE_TINY_DIFFERENCE: _ClassVar[InsightProblem]
    INSIGHT_PROBLEM_SENSOR_TINY_DIFFERENCE: _ClassVar[InsightProblem]

class Granularity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRANULARITY_UNSPECIFIED: _ClassVar[Granularity]
    GRANULARITY_HOURLY: _ClassVar[Granularity]
    GRANULARITY_DAILY: _ClassVar[Granularity]
    GRANULARITY_MONTHLY: _ClassVar[Granularity]
    GRANULARITY_QUARTER_HOURLY: _ClassVar[Granularity]

class CopGranularity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    COP_GRANULARITY_UNSPECIFIED: _ClassVar[CopGranularity]
    COP_GRANULARITY_MONTHLY: _ClassVar[CopGranularity]
INSIGHT_PROBLEM_UNSPECIFIED: InsightProblem
INSIGHT_PROBLEM_TOO_EARLY: InsightProblem
INSIGHT_PROBLEM_OFFLINE: InsightProblem
INSIGHT_PROBLEM_SENSOR: InsightProblem
INSIGHT_PROBLEM_OFFLINE_TINY_DIFFERENCE: InsightProblem
INSIGHT_PROBLEM_SENSOR_TINY_DIFFERENCE: InsightProblem
GRANULARITY_UNSPECIFIED: Granularity
GRANULARITY_HOURLY: Granularity
GRANULARITY_DAILY: Granularity
GRANULARITY_MONTHLY: Granularity
GRANULARITY_QUARTER_HOURLY: Granularity
COP_GRANULARITY_UNSPECIFIED: CopGranularity
COP_GRANULARITY_MONTHLY: CopGranularity

class MonthlySavings(_message.Message):
    __slots__ = ("heat_pump_id", "month", "savings")
    HEAT_PUMP_ID_FIELD_NUMBER: _ClassVar[int]
    MONTH_FIELD_NUMBER: _ClassVar[int]
    SAVINGS_FIELD_NUMBER: _ClassVar[int]
    heat_pump_id: _uuid_pb2.Uuid
    month: _year_month_pb2.YearMonth
    savings: _money_pb2.Money
    def __init__(self, heat_pump_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., month: _Optional[_Union[_year_month_pb2.YearMonth, _Mapping]] = ..., savings: _Optional[_Union[_money_pb2.Money, _Mapping]] = ...) -> None: ...

class RollingMonthOptimisation(_message.Message):
    __slots__ = ("heat_pump_id", "weather_optimisation_hours", "savings")
    HEAT_PUMP_ID_FIELD_NUMBER: _ClassVar[int]
    WEATHER_OPTIMISATION_HOURS_FIELD_NUMBER: _ClassVar[int]
    SAVINGS_FIELD_NUMBER: _ClassVar[int]
    heat_pump_id: _uuid_pb2.Uuid
    weather_optimisation_hours: int
    savings: _money_pb2.Money
    def __init__(self, heat_pump_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., weather_optimisation_hours: _Optional[int] = ..., savings: _Optional[_Union[_money_pb2.Money, _Mapping]] = ...) -> None: ...

class GetOptimisationSavingsResponse(_message.Message):
    __slots__ = ("rolling_month_optimisation", "monthly_savings")
    ROLLING_MONTH_OPTIMISATION_FIELD_NUMBER: _ClassVar[int]
    MONTHLY_SAVINGS_FIELD_NUMBER: _ClassVar[int]
    rolling_month_optimisation: RollingMonthOptimisation
    monthly_savings: _containers.RepeatedCompositeFieldContainer[MonthlySavings]
    def __init__(self, rolling_month_optimisation: _Optional[_Union[RollingMonthOptimisation, _Mapping]] = ..., monthly_savings: _Optional[_Iterable[_Union[MonthlySavings, _Mapping]]] = ...) -> None: ...

class GetOptimisationSavingsRequest(_message.Message):
    __slots__ = ("household_id",)
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    household_id: _uuid_pb2.Uuid
    def __init__(self, household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...

class InsightEntry(_message.Message):
    __slots__ = ("start_time", "energy_consumption_wh", "is_energy_consumption_wh_interpolated", "delivered_heat_wh", "energy_consumption_wh_problem", "delivered_heat_wh_problem", "room_heating_energy_consumption_wh", "dhw_energy_consumption_wh", "room_cooling_energy_consumption_wh", "room_heating_delivered_heat_wh", "dhw_delivered_heat_wh", "room_cooling_delivered_heat_wh", "room_heating_energy_consumption_integrity", "dhw_energy_consumption_integrity", "room_cooling_energy_consumption_integrity", "room_heating_delivered_heat_integrity", "dhw_delivered_heat_integrity", "room_cooling_delivered_heat_integrity", "energy_consumption_integrity", "delivered_heat_integrity")
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    ENERGY_CONSUMPTION_WH_FIELD_NUMBER: _ClassVar[int]
    IS_ENERGY_CONSUMPTION_WH_INTERPOLATED_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_HEAT_WH_FIELD_NUMBER: _ClassVar[int]
    ENERGY_CONSUMPTION_WH_PROBLEM_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_HEAT_WH_PROBLEM_FIELD_NUMBER: _ClassVar[int]
    ROOM_HEATING_ENERGY_CONSUMPTION_WH_FIELD_NUMBER: _ClassVar[int]
    DHW_ENERGY_CONSUMPTION_WH_FIELD_NUMBER: _ClassVar[int]
    ROOM_COOLING_ENERGY_CONSUMPTION_WH_FIELD_NUMBER: _ClassVar[int]
    ROOM_HEATING_DELIVERED_HEAT_WH_FIELD_NUMBER: _ClassVar[int]
    DHW_DELIVERED_HEAT_WH_FIELD_NUMBER: _ClassVar[int]
    ROOM_COOLING_DELIVERED_HEAT_WH_FIELD_NUMBER: _ClassVar[int]
    ROOM_HEATING_ENERGY_CONSUMPTION_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    DHW_ENERGY_CONSUMPTION_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    ROOM_COOLING_ENERGY_CONSUMPTION_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    ROOM_HEATING_DELIVERED_HEAT_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    DHW_DELIVERED_HEAT_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    ROOM_COOLING_DELIVERED_HEAT_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    ENERGY_CONSUMPTION_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_HEAT_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    start_time: _local_date_time_pb2.LocalDateTime
    energy_consumption_wh: int
    is_energy_consumption_wh_interpolated: bool
    delivered_heat_wh: float
    energy_consumption_wh_problem: InsightProblem
    delivered_heat_wh_problem: InsightProblem
    room_heating_energy_consumption_wh: float
    dhw_energy_consumption_wh: float
    room_cooling_energy_consumption_wh: float
    room_heating_delivered_heat_wh: float
    dhw_delivered_heat_wh: float
    room_cooling_delivered_heat_wh: float
    room_heating_energy_consumption_integrity: _service_pb2.DataIntegrity
    dhw_energy_consumption_integrity: _service_pb2.DataIntegrity
    room_cooling_energy_consumption_integrity: _service_pb2.DataIntegrity
    room_heating_delivered_heat_integrity: _service_pb2.DataIntegrity
    dhw_delivered_heat_integrity: _service_pb2.DataIntegrity
    room_cooling_delivered_heat_integrity: _service_pb2.DataIntegrity
    energy_consumption_integrity: _service_pb2.DataIntegrity
    delivered_heat_integrity: _service_pb2.DataIntegrity
    def __init__(self, start_time: _Optional[_Union[_local_date_time_pb2.LocalDateTime, _Mapping]] = ..., energy_consumption_wh: _Optional[int] = ..., is_energy_consumption_wh_interpolated: bool = ..., delivered_heat_wh: _Optional[float] = ..., energy_consumption_wh_problem: _Optional[_Union[InsightProblem, str]] = ..., delivered_heat_wh_problem: _Optional[_Union[InsightProblem, str]] = ..., room_heating_energy_consumption_wh: _Optional[float] = ..., dhw_energy_consumption_wh: _Optional[float] = ..., room_cooling_energy_consumption_wh: _Optional[float] = ..., room_heating_delivered_heat_wh: _Optional[float] = ..., dhw_delivered_heat_wh: _Optional[float] = ..., room_cooling_delivered_heat_wh: _Optional[float] = ..., room_heating_energy_consumption_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., dhw_energy_consumption_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., room_cooling_energy_consumption_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., room_heating_delivered_heat_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., dhw_delivered_heat_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., room_cooling_delivered_heat_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., energy_consumption_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., delivered_heat_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ...) -> None: ...

class GetHeatPumpInsightsResponse(_message.Message):
    __slots__ = ("insights",)
    INSIGHTS_FIELD_NUMBER: _ClassVar[int]
    insights: _containers.RepeatedCompositeFieldContainer[InsightEntry]
    def __init__(self, insights: _Optional[_Iterable[_Union[InsightEntry, _Mapping]]] = ...) -> None: ...

class GetHeatPumpInsightsRequest(_message.Message):
    __slots__ = ("heat_pump_id", "start_time", "granularity", "end_time_exclusive")
    HEAT_PUMP_ID_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    GRANULARITY_FIELD_NUMBER: _ClassVar[int]
    END_TIME_EXCLUSIVE_FIELD_NUMBER: _ClassVar[int]
    heat_pump_id: _uuid_pb2.Uuid
    start_time: _local_date_time_pb2.LocalDateTime
    granularity: Granularity
    end_time_exclusive: _local_date_time_pb2.LocalDateTime
    def __init__(self, heat_pump_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., start_time: _Optional[_Union[_local_date_time_pb2.LocalDateTime, _Mapping]] = ..., granularity: _Optional[_Union[Granularity, str]] = ..., end_time_exclusive: _Optional[_Union[_local_date_time_pb2.LocalDateTime, _Mapping]] = ...) -> None: ...

class GetSavingsResponse(_message.Message):
    __slots__ = ("cost_savings", "currency_code", "co2_savings_kg", "number_of_data_points", "show")
    COST_SAVINGS_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_CODE_FIELD_NUMBER: _ClassVar[int]
    CO2_SAVINGS_KG_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_DATA_POINTS_FIELD_NUMBER: _ClassVar[int]
    SHOW_FIELD_NUMBER: _ClassVar[int]
    cost_savings: float
    currency_code: str
    co2_savings_kg: float
    number_of_data_points: int
    show: bool
    def __init__(self, cost_savings: _Optional[float] = ..., currency_code: _Optional[str] = ..., co2_savings_kg: _Optional[float] = ..., number_of_data_points: _Optional[int] = ..., show: bool = ...) -> None: ...

class GetSavingsRequest(_message.Message):
    __slots__ = ("heat_pump_id", "start_time", "end_time")
    HEAT_PUMP_ID_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    heat_pump_id: _uuid_pb2.Uuid
    start_time: _timestamp_pb2.Timestamp
    end_time: _timestamp_pb2.Timestamp
    def __init__(self, heat_pump_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., start_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., end_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CopEntry(_message.Message):
    __slots__ = ("room_heating_cop_value", "dhw_cop_value", "start_date", "average_outdoor_temperature", "room_heating_cop_integrity", "dhw_cop_integrity")
    ROOM_HEATING_COP_VALUE_FIELD_NUMBER: _ClassVar[int]
    DHW_COP_VALUE_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    AVERAGE_OUTDOOR_TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    ROOM_HEATING_COP_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    DHW_COP_INTEGRITY_FIELD_NUMBER: _ClassVar[int]
    room_heating_cop_value: float
    dhw_cop_value: float
    start_date: _year_month_pb2.YearMonth
    average_outdoor_temperature: float
    room_heating_cop_integrity: _service_pb2.DataIntegrity
    dhw_cop_integrity: _service_pb2.DataIntegrity
    def __init__(self, room_heating_cop_value: _Optional[float] = ..., dhw_cop_value: _Optional[float] = ..., start_date: _Optional[_Union[_year_month_pb2.YearMonth, _Mapping]] = ..., average_outdoor_temperature: _Optional[float] = ..., room_heating_cop_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ..., dhw_cop_integrity: _Optional[_Union[_service_pb2.DataIntegrity, _Mapping]] = ...) -> None: ...

class GetCopResponse(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[CopEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[CopEntry, _Mapping]]] = ...) -> None: ...

class GetCopRequest(_message.Message):
    __slots__ = ("heat_pump_id", "granularity", "start_date", "end_date_exclusive")
    HEAT_PUMP_ID_FIELD_NUMBER: _ClassVar[int]
    GRANULARITY_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_EXCLUSIVE_FIELD_NUMBER: _ClassVar[int]
    heat_pump_id: _uuid_pb2.Uuid
    granularity: CopGranularity
    start_date: _year_month_pb2.YearMonth
    end_date_exclusive: _year_month_pb2.YearMonth
    def __init__(self, heat_pump_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., granularity: _Optional[_Union[CopGranularity, str]] = ..., start_date: _Optional[_Union[_year_month_pb2.YearMonth, _Mapping]] = ..., end_date_exclusive: _Optional[_Union[_year_month_pb2.YearMonth, _Mapping]] = ...) -> None: ...
