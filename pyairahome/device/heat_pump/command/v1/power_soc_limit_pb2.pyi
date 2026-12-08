from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class PowerSocLimits(_message.Message):
    __slots__ = ("battery_product_id", "soc_limit_low", "soc_limit_high")
    BATTERY_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    SOC_LIMIT_LOW_FIELD_NUMBER: _ClassVar[int]
    SOC_LIMIT_HIGH_FIELD_NUMBER: _ClassVar[int]
    battery_product_id: str
    soc_limit_low: float
    soc_limit_high: float
    def __init__(self, battery_product_id: _Optional[str] = ..., soc_limit_low: _Optional[float] = ..., soc_limit_high: _Optional[float] = ...) -> None: ...
