from ..device.heat_pump.statistics.v1.service_pb2 import Granularity, CopGranularity
from ..device.heat_pump.ble.v1.get_data_pb2 import DataType
from ..device.v1.device_identifier_pb2 import DeviceType

from enum import Enum

# Explicitly define __all__ for static analysis
__all__ = ['Granularity', 'CopGranularity', 'GetDataType', 'DeviceType']

# Convert Protobuf Granularity to Python Enum
Granularity = Enum('Granularity', {
    name: descriptor.number
    for name, descriptor in Granularity.DESCRIPTOR.values_by_name.items()
})

CopGranularity = Enum('CopGranularity', {
    name: descriptor.number
    for name, descriptor in CopGranularity.DESCRIPTOR.values_by_name.items()
})

GetDataType = Enum('GetDataType', {
    name: descriptor.number
    for name, descriptor in DataType.DESCRIPTOR.values_by_name.items()
})

DeviceType = Enum('DeviceType', {
    name: descriptor.number
    for name, descriptor in DeviceType.DESCRIPTOR.values_by_name.items()
})