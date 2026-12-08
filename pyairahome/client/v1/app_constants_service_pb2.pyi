from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class GetAppConstantsResponse(_message.Message):
    __slots__ = ("least_required_app_version", "support_phone_number_it", "support_phone_number_gb", "support_phone_number_de", "faq_link_de", "faq_link_gb", "faq_link_it", "license_link_mobile_app", "license_link_cm_application", "license_link_cm_platform", "away_mode_start_heating_before_in_days")
    LEAST_REQUIRED_APP_VERSION_FIELD_NUMBER: _ClassVar[int]
    SUPPORT_PHONE_NUMBER_IT_FIELD_NUMBER: _ClassVar[int]
    SUPPORT_PHONE_NUMBER_GB_FIELD_NUMBER: _ClassVar[int]
    SUPPORT_PHONE_NUMBER_DE_FIELD_NUMBER: _ClassVar[int]
    FAQ_LINK_DE_FIELD_NUMBER: _ClassVar[int]
    FAQ_LINK_GB_FIELD_NUMBER: _ClassVar[int]
    FAQ_LINK_IT_FIELD_NUMBER: _ClassVar[int]
    LICENSE_LINK_MOBILE_APP_FIELD_NUMBER: _ClassVar[int]
    LICENSE_LINK_CM_APPLICATION_FIELD_NUMBER: _ClassVar[int]
    LICENSE_LINK_CM_PLATFORM_FIELD_NUMBER: _ClassVar[int]
    AWAY_MODE_START_HEATING_BEFORE_IN_DAYS_FIELD_NUMBER: _ClassVar[int]
    least_required_app_version: str
    support_phone_number_it: str
    support_phone_number_gb: str
    support_phone_number_de: str
    faq_link_de: str
    faq_link_gb: str
    faq_link_it: str
    license_link_mobile_app: str
    license_link_cm_application: str
    license_link_cm_platform: str
    away_mode_start_heating_before_in_days: int
    def __init__(self, least_required_app_version: _Optional[str] = ..., support_phone_number_it: _Optional[str] = ..., support_phone_number_gb: _Optional[str] = ..., support_phone_number_de: _Optional[str] = ..., faq_link_de: _Optional[str] = ..., faq_link_gb: _Optional[str] = ..., faq_link_it: _Optional[str] = ..., license_link_mobile_app: _Optional[str] = ..., license_link_cm_application: _Optional[str] = ..., license_link_cm_platform: _Optional[str] = ..., away_mode_start_heating_before_in_days: _Optional[int] = ...) -> None: ...

class GetAppConstantsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
