from ...util.v2 import uuid_pb2 as _uuid_pb2
from ...util.v2 import market_pb2 as _market_pb2
from ...util.v2 import locale_pb2 as _locale_pb2
from . import role_pb2 as _role_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union
DESCRIPTOR: _descriptor.FileDescriptor

class ProximityVerificationStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROXIMITY_VERIFICATION_STATUS_UNSPECIFIED: _ClassVar[ProximityVerificationStatus]
    PROXIMITY_VERIFICATION_STATUS_NOT_VERIFIED: _ClassVar[ProximityVerificationStatus]
    PROXIMITY_VERIFICATION_STATUS_VERIFIED: _ClassVar[ProximityVerificationStatus]
    PROXIMITY_VERIFICATION_STATUS_NOT_NEEDED: _ClassVar[ProximityVerificationStatus]

class LegalDocumentType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LEGAL_DOCUMENT_TYPE_UNSPECIFIED: _ClassVar[LegalDocumentType]
    LEGAL_DOCUMENT_TYPE_TERMS_OF_SERVICE: _ClassVar[LegalDocumentType]
    LEGAL_DOCUMENT_TYPE_PRIVACY_POLICY: _ClassVar[LegalDocumentType]
PROXIMITY_VERIFICATION_STATUS_UNSPECIFIED: ProximityVerificationStatus
PROXIMITY_VERIFICATION_STATUS_NOT_VERIFIED: ProximityVerificationStatus
PROXIMITY_VERIFICATION_STATUS_VERIFIED: ProximityVerificationStatus
PROXIMITY_VERIFICATION_STATUS_NOT_NEEDED: ProximityVerificationStatus
LEGAL_DOCUMENT_TYPE_UNSPECIFIED: LegalDocumentType
LEGAL_DOCUMENT_TYPE_TERMS_OF_SERVICE: LegalDocumentType
LEGAL_DOCUMENT_TYPE_PRIVACY_POLICY: LegalDocumentType

class VerifyProximityResponse(_message.Message):
    __slots__ = ('verification_successful',)
    VERIFICATION_SUCCESSFUL_FIELD_NUMBER: _ClassVar[int]
    verification_successful: bool

    def __init__(self, verification_successful: bool=...) -> None:
        ...

class VerifyProximityRequest(_message.Message):
    __slots__ = ('close_heat_pump_ids',)
    CLOSE_HEAT_PUMP_IDS_FIELD_NUMBER: _ClassVar[int]
    close_heat_pump_ids: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.Uuid]

    def __init__(self, close_heat_pump_ids: _Optional[_Iterable[_Union[_uuid_pb2.Uuid, _Mapping]]]=...) -> None:
        ...

class GetProximityVerificationStatusResponse(_message.Message):
    __slots__ = ('verification_status',)
    VERIFICATION_STATUS_FIELD_NUMBER: _ClassVar[int]
    verification_status: ProximityVerificationStatus

    def __init__(self, verification_status: _Optional[_Union[ProximityVerificationStatus, str]]=...) -> None:
        ...

class GetProximityVerificationStatusRequest(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class DeleteResidentResponse(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class DeleteResidentRequest(_message.Message):
    __slots__ = ('engagement_user_id', 'household_id', 'deleted_by_engagement_user_id')
    ENGAGEMENT_USER_ID_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    DELETED_BY_ENGAGEMENT_USER_ID_FIELD_NUMBER: _ClassVar[int]
    engagement_user_id: _uuid_pb2.Uuid
    household_id: _uuid_pb2.Uuid
    deleted_by_engagement_user_id: _uuid_pb2.Uuid

    def __init__(self, engagement_user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., deleted_by_engagement_user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class Resident(_message.Message):
    __slots__ = ('engagement_user_id', 'household_id', 'given_name', 'family_name', 'email', 'role')
    ENGAGEMENT_USER_ID_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    GIVEN_NAME_FIELD_NUMBER: _ClassVar[int]
    FAMILY_NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    engagement_user_id: _uuid_pb2.Uuid
    household_id: _uuid_pb2.Uuid
    given_name: str
    family_name: str
    email: str
    role: _role_pb2.Role

    def __init__(self, engagement_user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., given_name: _Optional[str]=..., family_name: _Optional[str]=..., email: _Optional[str]=..., role: _Optional[_Union[_role_pb2.Role, str]]=...) -> None:
        ...

class HeatPump(_message.Message):
    __slots__ = ('id',)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.Uuid

    def __init__(self, id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class Household(_message.Message):
    __slots__ = ('id', 'name', 'residents', 'heat_pump', 'facility_id')
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    RESIDENTS_FIELD_NUMBER: _ClassVar[int]
    HEAT_PUMP_FIELD_NUMBER: _ClassVar[int]
    FACILITY_ID_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.Uuid
    name: str
    residents: _containers.RepeatedCompositeFieldContainer[Resident]
    heat_pump: HeatPump
    facility_id: _uuid_pb2.Uuid

    def __init__(self, id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., name: _Optional[str]=..., residents: _Optional[_Iterable[_Union[Resident, _Mapping]]]=..., heat_pump: _Optional[_Union[HeatPump, _Mapping]]=..., facility_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class GetHouseholdsByUserIdResponse(_message.Message):
    __slots__ = ('households',)
    HOUSEHOLDS_FIELD_NUMBER: _ClassVar[int]
    households: _containers.RepeatedCompositeFieldContainer[Household]

    def __init__(self, households: _Optional[_Iterable[_Union[Household, _Mapping]]]=...) -> None:
        ...

class GetHouseholdsByUserIdRequest(_message.Message):
    __slots__ = ('engagement_user_id',)
    ENGAGEMENT_USER_ID_FIELD_NUMBER: _ClassVar[int]
    engagement_user_id: _uuid_pb2.Uuid

    def __init__(self, engagement_user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class UserHasAcceptedLatestLegalDocumentsResponse(_message.Message):
    __slots__ = ('agreements',)
    AGREEMENTS_FIELD_NUMBER: _ClassVar[int]
    agreements: _containers.RepeatedCompositeFieldContainer[LegalDocumentUserAgreement]

    def __init__(self, agreements: _Optional[_Iterable[_Union[LegalDocumentUserAgreement, _Mapping]]]=...) -> None:
        ...

class UserHasAcceptedLatestLegalDocumentsRequest(_message.Message):
    __slots__ = ('user_id',)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class CreateLegalDocumentUserAgreementResponse(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class CreateLegalDocumentUserAgreementRequest(_message.Message):
    __slots__ = ('user_id', 'legal_document_id')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    LEGAL_DOCUMENT_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    legal_document_id: _uuid_pb2.Uuid

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., legal_document_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class LegalDocumentUserAgreement(_message.Message):
    __slots__ = ('user_id', 'accepted_at', 'legal_document')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_AT_FIELD_NUMBER: _ClassVar[int]
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    accepted_at: _timestamp_pb2.Timestamp
    legal_document: LegalDocument

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., accepted_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]]=..., legal_document: _Optional[_Union[LegalDocument, _Mapping]]=...) -> None:
        ...

class LegalDocument(_message.Message):
    __slots__ = ('document_id', 'version', 'document_type', 'content', 'market', 'web_link')
    DOCUMENT_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    MARKET_FIELD_NUMBER: _ClassVar[int]
    WEB_LINK_FIELD_NUMBER: _ClassVar[int]
    document_id: _uuid_pb2.Uuid
    version: int
    document_type: LegalDocumentType
    content: str
    market: _market_pb2.Market
    web_link: str

    def __init__(self, document_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., version: _Optional[int]=..., document_type: _Optional[_Union[LegalDocumentType, str]]=..., content: _Optional[str]=..., market: _Optional[_Union[_market_pb2.Market, str]]=..., web_link: _Optional[str]=...) -> None:
        ...

class UpdateUserAccountResponse(_message.Message):
    __slots__ = ('user_account',)
    USER_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    user_account: UserAccount

    def __init__(self, user_account: _Optional[_Union[UserAccount, _Mapping]]=...) -> None:
        ...

class UpdateUserAccountRequest(_message.Message):
    __slots__ = ('user_id', 'contact_id', 'phone_number', 'given_name', 'family_name', 'locale', 'market', 'notification_enabled')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CONTACT_ID_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    GIVEN_NAME_FIELD_NUMBER: _ClassVar[int]
    FAMILY_NAME_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    MARKET_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    contact_id: _uuid_pb2.Uuid
    phone_number: str
    given_name: str
    family_name: str
    locale: _locale_pb2.Locale
    market: _market_pb2.Market
    notification_enabled: bool

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., contact_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., phone_number: _Optional[str]=..., given_name: _Optional[str]=..., family_name: _Optional[str]=..., locale: _Optional[_Union[_locale_pb2.Locale, str]]=..., market: _Optional[_Union[_market_pb2.Market, str]]=..., notification_enabled: bool=...) -> None:
        ...

class GetUserAccountByCognitoIdResponse(_message.Message):
    __slots__ = ('user_account', 'households')
    USER_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLDS_FIELD_NUMBER: _ClassVar[int]
    user_account: UserAccount
    households: _containers.RepeatedCompositeFieldContainer[Household]

    def __init__(self, user_account: _Optional[_Union[UserAccount, _Mapping]]=..., households: _Optional[_Iterable[_Union[Household, _Mapping]]]=...) -> None:
        ...

class GetUserAccountByCognitoIdRequest(_message.Message):
    __slots__ = ('cognito_id',)
    COGNITO_ID_FIELD_NUMBER: _ClassVar[int]
    cognito_id: _uuid_pb2.Uuid

    def __init__(self, cognito_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...

class UserAccount(_message.Message):
    __slots__ = ('user_id', 'contact_id', 'email', 'phone_number', 'given_name', 'family_name', 'locale', 'market', 'notification_enabled', 'cognito_id', 'phone_number_confirmed', 'proximity_verification_status')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CONTACT_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    GIVEN_NAME_FIELD_NUMBER: _ClassVar[int]
    FAMILY_NAME_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    MARKET_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    COGNITO_ID_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    PROXIMITY_VERIFICATION_STATUS_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    contact_id: _uuid_pb2.Uuid
    email: str
    phone_number: str
    given_name: str
    family_name: str
    locale: _locale_pb2.Locale
    market: _market_pb2.Market
    notification_enabled: bool
    cognito_id: _uuid_pb2.Uuid
    phone_number_confirmed: bool
    proximity_verification_status: ProximityVerificationStatus

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., contact_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., email: _Optional[str]=..., phone_number: _Optional[str]=..., given_name: _Optional[str]=..., family_name: _Optional[str]=..., locale: _Optional[_Union[_locale_pb2.Locale, str]]=..., market: _Optional[_Union[_market_pb2.Market, str]]=..., notification_enabled: bool=..., cognito_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., phone_number_confirmed: bool=..., proximity_verification_status: _Optional[_Union[ProximityVerificationStatus, str]]=...) -> None:
        ...

class ConfirmPhoneNumberResponse(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class ConfirmPhoneNumberRequest(_message.Message):
    __slots__ = ('user_id', 'phone_number', 'access_token', 'confirmation_code')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TOKEN_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_CODE_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    phone_number: str
    access_token: str
    confirmation_code: str

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., phone_number: _Optional[str]=..., access_token: _Optional[str]=..., confirmation_code: _Optional[str]=...) -> None:
        ...

class ConfirmEmailChangeResponse(_message.Message):
    __slots__ = ()

    def __init__(self) -> None:
        ...

class ConfirmEmailChangeRequest(_message.Message):
    __slots__ = ('user_id', 'new_email', 'access_token', 'confirmation_code')
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NEW_EMAIL_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TOKEN_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_CODE_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    new_email: str
    access_token: str
    confirmation_code: str

    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., new_email: _Optional[str]=..., access_token: _Optional[str]=..., confirmation_code: _Optional[str]=...) -> None:
        ...

class ZoneNames(_message.Message):
    __slots__ = ('zone_1', 'zone_2')
    ZONE_1_FIELD_NUMBER: _ClassVar[int]
    ZONE_2_FIELD_NUMBER: _ClassVar[int]
    zone_1: str
    zone_2: str

    def __init__(self, zone_1: _Optional[str]=..., zone_2: _Optional[str]=...) -> None:
        ...

class GetHeatPumpZoneNamesResponse(_message.Message):
    __slots__ = ('zone_names',)
    ZONE_NAMES_FIELD_NUMBER: _ClassVar[int]
    zone_names: ZoneNames

    def __init__(self, zone_names: _Optional[_Union[ZoneNames, _Mapping]]=...) -> None:
        ...

class GetHeatPumpZoneNamesRequest(_message.Message):
    __slots__ = ('heat_pump_id', 'household_id')
    HEAT_PUMP_ID_FIELD_NUMBER: _ClassVar[int]
    HOUSEHOLD_ID_FIELD_NUMBER: _ClassVar[int]
    heat_pump_id: _uuid_pb2.Uuid
    household_id: _uuid_pb2.Uuid

    def __init__(self, heat_pump_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=..., household_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]]=...) -> None:
        ...