from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class PowerChargeLimit(_message.Message):
    __slots__ = ("battery_product_id", "soc_min", "soc_max")
    BATTERY_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    SOC_MIN_FIELD_NUMBER: _ClassVar[int]
    SOC_MAX_FIELD_NUMBER: _ClassVar[int]
    battery_product_id: str
    soc_min: float
    soc_max: float
    def __init__(self, battery_product_id: _Optional[str] = ..., soc_min: _Optional[float] = ..., soc_max: _Optional[float] = ...) -> None: ...
