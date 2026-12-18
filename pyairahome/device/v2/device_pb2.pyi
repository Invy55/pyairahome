from google.protobuf import timestamp_pb2 as _timestamp_pb2
from ..v1 import device_identifier_pb2 as _device_identifier_pb2
from ..v1 import certificate_pb2 as _certificate_pb2
from ..heat_pump.util.v1 import water_tank_size_pb2 as _water_tank_size_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class HeatPumpDetails(_message.Message):
    __slots__ = ('tank_size',)
    TANK_SIZE_FIELD_NUMBER: _ClassVar[int]
    tank_size: _water_tank_size_pb2.WaterTankSize

    def __init__(self, tank_size: _Optional[_Union[_water_tank_size_pb2.WaterTankSize, str]]=...) -> None:
        ...

class CmDetails(_message.Message):
    __slots__ = ('certificate',)
    CERTIFICATE_FIELD_NUMBER: _ClassVar[int]
    certificate: _certificate_pb2.Certificate

    def __init__(self, certificate: _Optional[_Union[_certificate_pb2.Certificate, _Mapping]]=...) -> None:
        ...

class DeviceDetails(_message.Message):
    __slots__ = ('cm_details', 'heat_pump_details')
    CM_DETAILS_FIELD_NUMBER: _ClassVar[int]
    HEAT_PUMP_DETAILS_FIELD_NUMBER: _ClassVar[int]
    cm_details: CmDetails
    heat_pump_details: HeatPumpDetails

    def __init__(self, cm_details: _Optional[_Union[CmDetails, _Mapping]]=..., heat_pump_details: _Optional[_Union[HeatPumpDetails, _Mapping]]=...) -> None:
        ...

class Device(_message.Message):
    __slots__ = ('device_id', 'commissioned_at', 'details')
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONED_AT_FIELD_NUMBER: _ClassVar[int]
    DETAILS_FIELD_NUMBER: _ClassVar[int]
    device_id: _device_identifier_pb2.DeviceIdentifier
    commissioned_at: _timestamp_pb2.Timestamp
    details: DeviceDetails

    def __init__(self, device_id: _Optional[_Union[_device_identifier_pb2.DeviceIdentifier, _Mapping]]=..., commissioned_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., details: _Optional[_Union[DeviceDetails, _Mapping]]=...) -> None:
        ...