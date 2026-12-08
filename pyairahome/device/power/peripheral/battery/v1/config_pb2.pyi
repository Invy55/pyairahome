from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class BatteryConfig(_message.Message):
    __slots__ = ("power_ref_charge", "power_ref_discharge", "soc_ref_low", "soc_ref_high")
    POWER_REF_CHARGE_FIELD_NUMBER: _ClassVar[int]
    POWER_REF_DISCHARGE_FIELD_NUMBER: _ClassVar[int]
    SOC_REF_LOW_FIELD_NUMBER: _ClassVar[int]
    SOC_REF_HIGH_FIELD_NUMBER: _ClassVar[int]
    power_ref_charge: int
    power_ref_discharge: int
    soc_ref_low: float
    soc_ref_high: float
    def __init__(self, power_ref_charge: _Optional[int] = ..., power_ref_discharge: _Optional[int] = ..., soc_ref_low: _Optional[float] = ..., soc_ref_high: _Optional[float] = ...) -> None: ...
