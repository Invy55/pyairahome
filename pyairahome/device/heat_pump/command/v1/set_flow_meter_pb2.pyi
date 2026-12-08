from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SetFlowMeter(_message.Message):
    __slots__ = ("flow_meter", "flow_meter_type")
    class FlowMeterType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FLOW_METER_TYPE_UNSPECIFIED: _ClassVar[SetFlowMeter.FlowMeterType]
        FLOW_METER_TYPE_DISABLED: _ClassVar[SetFlowMeter.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN20_BRONZE: _ClassVar[SetFlowMeter.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN25_BRONZE: _ClassVar[SetFlowMeter.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN20_PLASTIC: _ClassVar[SetFlowMeter.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN25_PLASTIC: _ClassVar[SetFlowMeter.FlowMeterType]
        FLOW_METER_TYPE_HUBA_DN10_PLASTIC: _ClassVar[SetFlowMeter.FlowMeterType]
    FLOW_METER_TYPE_UNSPECIFIED: SetFlowMeter.FlowMeterType
    FLOW_METER_TYPE_DISABLED: SetFlowMeter.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN20_BRONZE: SetFlowMeter.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN25_BRONZE: SetFlowMeter.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN20_PLASTIC: SetFlowMeter.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN25_PLASTIC: SetFlowMeter.FlowMeterType
    FLOW_METER_TYPE_HUBA_DN10_PLASTIC: SetFlowMeter.FlowMeterType
    class FlowMeter(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FLOW_METER_UNSPECIFIED: _ClassVar[SetFlowMeter.FlowMeter]
        FLOW_METER_HEATING_SYSTEM: _ClassVar[SetFlowMeter.FlowMeter]
        FLOW_METER_DHW_INLET: _ClassVar[SetFlowMeter.FlowMeter]
    FLOW_METER_UNSPECIFIED: SetFlowMeter.FlowMeter
    FLOW_METER_HEATING_SYSTEM: SetFlowMeter.FlowMeter
    FLOW_METER_DHW_INLET: SetFlowMeter.FlowMeter
    FLOW_METER_FIELD_NUMBER: _ClassVar[int]
    FLOW_METER_TYPE_FIELD_NUMBER: _ClassVar[int]
    flow_meter: SetFlowMeter.FlowMeter
    flow_meter_type: SetFlowMeter.FlowMeterType
    def __init__(self, flow_meter: _Optional[_Union[SetFlowMeter.FlowMeter, str]] = ..., flow_meter_type: _Optional[_Union[SetFlowMeter.FlowMeterType, str]] = ...) -> None: ...
