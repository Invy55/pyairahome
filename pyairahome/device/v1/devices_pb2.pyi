from . import device_identifier_pb2 as _device_identifier_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class GetPhotovoltaicDetailsResponse(_message.Message):
    __slots__ = ('software_version', 'power_rating_watt', 'power_rating_watt_int')
    SOFTWARE_VERSION_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_WATT_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_WATT_INT_FIELD_NUMBER: _ClassVar[int]
    software_version: str
    power_rating_watt: float
    power_rating_watt_int: int

    def __init__(self, software_version: _Optional[str]=..., power_rating_watt: _Optional[float]=..., power_rating_watt_int: _Optional[int]=...) -> None:
        ...

class GetPhotovoltaicDetailsRequest(_message.Message):
    __slots__ = ('id',)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _device_identifier_pb2.DeviceIdentifier

    def __init__(self, id: _Optional[_Union[_device_identifier_pb2.DeviceIdentifier, _Mapping]]=...) -> None:
        ...

class GetBatteryDetailsResponse(_message.Message):
    __slots__ = ('software_version', 'power_rating_watt_int', 'capacity_rating_watt_hour', 'c_rate_rating', 'capacity_rating_watt_hour_int', 'number_of_modules')
    SOFTWARE_VERSION_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_WATT_INT_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_RATING_WATT_HOUR_FIELD_NUMBER: _ClassVar[int]
    C_RATE_RATING_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_RATING_WATT_HOUR_INT_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_MODULES_FIELD_NUMBER: _ClassVar[int]
    software_version: str
    power_rating_watt_int: int
    capacity_rating_watt_hour: float
    c_rate_rating: float
    capacity_rating_watt_hour_int: int
    number_of_modules: int

    def __init__(self, software_version: _Optional[str]=..., power_rating_watt_int: _Optional[int]=..., capacity_rating_watt_hour: _Optional[float]=..., c_rate_rating: _Optional[float]=..., capacity_rating_watt_hour_int: _Optional[int]=..., number_of_modules: _Optional[int]=...) -> None:
        ...

class GetBatteryDetailsRequest(_message.Message):
    __slots__ = ('id',)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _device_identifier_pb2.DeviceIdentifier

    def __init__(self, id: _Optional[_Union[_device_identifier_pb2.DeviceIdentifier, _Mapping]]=...) -> None:
        ...

class InverterDetails(_message.Message):
    __slots__ = ('software_version', 'product_id', 'power_rating_watt_int', 'current_rating_ampere', 'export_limit_watt_int', 'import_limit_watt_int')
    SOFTWARE_VERSION_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    POWER_RATING_WATT_INT_FIELD_NUMBER: _ClassVar[int]
    CURRENT_RATING_AMPERE_FIELD_NUMBER: _ClassVar[int]
    EXPORT_LIMIT_WATT_INT_FIELD_NUMBER: _ClassVar[int]
    IMPORT_LIMIT_WATT_INT_FIELD_NUMBER: _ClassVar[int]
    software_version: str
    product_id: str
    power_rating_watt_int: int
    current_rating_ampere: float
    export_limit_watt_int: int
    import_limit_watt_int: int

    def __init__(self, software_version: _Optional[str]=..., product_id: _Optional[str]=..., power_rating_watt_int: _Optional[int]=..., current_rating_ampere: _Optional[float]=..., export_limit_watt_int: _Optional[int]=..., import_limit_watt_int: _Optional[int]=...) -> None:
        ...

class PowerCoreDetails(_message.Message):
    __slots__ = ('software_version',)
    SOFTWARE_VERSION_FIELD_NUMBER: _ClassVar[int]
    software_version: str

    def __init__(self, software_version: _Optional[str]=...) -> None:
        ...

class GetPowerHubDetailsResponse(_message.Message):
    __slots__ = ('core', 'inverter')
    CORE_FIELD_NUMBER: _ClassVar[int]
    INVERTER_FIELD_NUMBER: _ClassVar[int]
    core: PowerCoreDetails
    inverter: InverterDetails

    def __init__(self, core: _Optional[_Union[PowerCoreDetails, _Mapping]]=..., inverter: _Optional[_Union[InverterDetails, _Mapping]]=...) -> None:
        ...

class GetPowerHubDetailsRequest(_message.Message):
    __slots__ = ('id',)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _device_identifier_pb2.DeviceIdentifier

    def __init__(self, id: _Optional[_Union[_device_identifier_pb2.DeviceIdentifier, _Mapping]]=...) -> None:
        ...