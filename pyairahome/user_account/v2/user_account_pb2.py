"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 30, 0, '', 'user_account/v2/user_account.proto')
_sym_db = _symbol_database.Default()
from ...util.v2 import uuid_pb2 as util_dot_v2_dot_uuid__pb2
from ...util.v2 import market_pb2 as util_dot_v2_dot_market__pb2
from ...util.v2 import locale_pb2 as util_dot_v2_dot_locale__pb2
from . import role_pb2 as user__account_dot_v2_dot_role__pb2
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n"user_account/v2/user_account.proto\x12\x0fuser_account.v2\x1a\x12util/v2/uuid.proto\x1a\x14util/v2/market.proto\x1a\x14util/v2/locale.proto\x1a\x1auser_account/v2/role.proto\x1a\x1fgoogle/protobuf/timestamp.proto":\n\x17VerifyProximityResponse\x12\x1f\n\x17verification_successful\x18\x01 \x01(\x08"D\n\x16VerifyProximityRequest\x12*\n\x13close_heat_pump_ids\x18\x01 \x03(\x0b2\r.util.v2.Uuid"s\n&GetProximityVerificationStatusResponse\x12I\n\x13verification_status\x18\x01 \x01(\x0e2,.user_account.v2.ProximityVerificationStatus"\'\n%GetProximityVerificationStatusRequest"\x18\n\x16DeleteResidentResponse"\x9d\x01\n\x15DeleteResidentRequest\x12)\n\x12engagement_user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12#\n\x0chousehold_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid\x124\n\x1ddeleted_by_engagement_user_id\x18\x03 \x01(\x0b2\r.util.v2.Uuid"\xb7\x01\n\x08Resident\x12)\n\x12engagement_user_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid\x12#\n\x0chousehold_id\x18\x03 \x01(\x0b2\r.util.v2.Uuid\x12\x12\n\ngiven_name\x18\x04 \x01(\t\x12\x13\n\x0bfamily_name\x18\x05 \x01(\t\x12\r\n\x05email\x18\x06 \x01(\t\x12#\n\x04role\x18\x07 \x01(\x0e2\x15.user_account.v2.Role"%\n\x08HeatPump\x12\x19\n\x02id\x18\x01 \x01(\x0b2\r.util.v2.Uuid"\xb4\x01\n\tHousehold\x12\x19\n\x02id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12\x0c\n\x04name\x18\x02 \x01(\t\x12,\n\tresidents\x18\x03 \x03(\x0b2\x19.user_account.v2.Resident\x12,\n\theat_pump\x18\x04 \x01(\x0b2\x19.user_account.v2.HeatPump\x12"\n\x0bfacility_id\x18\x05 \x01(\x0b2\r.util.v2.Uuid"O\n\x1dGetHouseholdsByUserIdResponse\x12.\n\nhouseholds\x18\x01 \x03(\x0b2\x1a.user_account.v2.Household"I\n\x1cGetHouseholdsByUserIdRequest\x12)\n\x12engagement_user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid"n\n+UserHasAcceptedLatestLegalDocumentsResponse\x12?\n\nagreements\x18\x01 \x03(\x0b2+.user_account.v2.LegalDocumentUserAgreement"L\n*UserHasAcceptedLatestLegalDocumentsRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid"*\n(CreateLegalDocumentUserAgreementResponse"s\n\'CreateLegalDocumentUserAgreementRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12(\n\x11legal_document_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid"\xa5\x01\n\x1aLegalDocumentUserAgreement\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12/\n\x0baccepted_at\x18\x02 \x01(\x0b2\x1a.google.protobuf.Timestamp\x126\n\x0elegal_document\x18\x03 \x01(\x0b2\x1e.user_account.v2.LegalDocument"\xc3\x01\n\rLegalDocument\x12"\n\x0bdocument_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12\x0f\n\x07version\x18\x02 \x01(\x05\x129\n\rdocument_type\x18\x03 \x01(\x0e2".user_account.v2.LegalDocumentType\x12\x0f\n\x07content\x18\x04 \x01(\t\x12\x1f\n\x06market\x18\x05 \x01(\x0e2\x0f.util.v2.Market\x12\x10\n\x08web_link\x18\x06 \x01(\t"O\n\x19UpdateUserAccountResponse\x122\n\x0cuser_account\x18\x01 \x01(\x0b2\x1c.user_account.v2.UserAccount"\xfc\x01\n\x18UpdateUserAccountRequest\x12\x1e\n\x07user_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid\x12!\n\ncontact_id\x18\x03 \x01(\x0b2\r.util.v2.Uuid\x12\x14\n\x0cphone_number\x18\x04 \x01(\t\x12\x12\n\ngiven_name\x18\x05 \x01(\t\x12\x13\n\x0bfamily_name\x18\x06 \x01(\t\x12\x1f\n\x06locale\x18\x07 \x01(\x0e2\x0f.util.v2.Locale\x12\x1f\n\x06market\x18\x08 \x01(\x0e2\x0f.util.v2.Market\x12\x1c\n\x14notification_enabled\x18\t \x01(\x08"\x87\x01\n!GetUserAccountByCognitoIdResponse\x122\n\x0cuser_account\x18\x02 \x01(\x0b2\x1c.user_account.v2.UserAccount\x12.\n\nhouseholds\x18\x03 \x03(\x0b2\x1a.user_account.v2.Household"E\n GetUserAccountByCognitoIdRequest\x12!\n\ncognito_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid"\x96\x03\n\x0bUserAccount\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12!\n\ncontact_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid\x12\r\n\x05email\x18\x03 \x01(\t\x12\x14\n\x0cphone_number\x18\x04 \x01(\t\x12\x12\n\ngiven_name\x18\x05 \x01(\t\x12\x13\n\x0bfamily_name\x18\x06 \x01(\t\x12\x1f\n\x06locale\x18\x08 \x01(\x0e2\x0f.util.v2.Locale\x12\x1f\n\x06market\x18\t \x01(\x0e2\x0f.util.v2.Market\x12\x1c\n\x14notification_enabled\x18\n \x01(\x08\x12!\n\ncognito_id\x18\x0b \x01(\x0b2\r.util.v2.Uuid\x12\x1e\n\x16phone_number_confirmed\x18\x0c \x01(\x08\x12S\n\x1dproximity_verification_status\x18\r \x01(\x0e2,.user_account.v2.ProximityVerificationStatus"\x1c\n\x1aConfirmPhoneNumberResponse"\x82\x01\n\x19ConfirmPhoneNumberRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12\x14\n\x0cphone_number\x18\x02 \x01(\t\x12\x14\n\x0caccess_token\x18\x03 \x01(\t\x12\x19\n\x11confirmation_code\x18\x04 \x01(\t"\x1c\n\x1aConfirmEmailChangeResponse"\x7f\n\x19ConfirmEmailChangeRequest\x12\x1e\n\x07user_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12\x11\n\tnew_email\x18\x02 \x01(\t\x12\x14\n\x0caccess_token\x18\x03 \x01(\t\x12\x19\n\x11confirmation_code\x18\x04 \x01(\t"+\n\tZoneNames\x12\x0e\n\x06zone_1\x18\x01 \x01(\t\x12\x0e\n\x06zone_2\x18\x02 \x01(\t"N\n\x1cGetHeatPumpZoneNamesResponse\x12.\n\nzone_names\x18\x01 \x01(\x0b2\x1a.user_account.v2.ZoneNames"g\n\x1bGetHeatPumpZoneNamesRequest\x12#\n\x0cheat_pump_id\x18\x01 \x01(\x0b2\r.util.v2.Uuid\x12#\n\x0chousehold_id\x18\x02 \x01(\x0b2\r.util.v2.Uuid*\xd6\x01\n\x1bProximityVerificationStatus\x12-\n)PROXIMITY_VERIFICATION_STATUS_UNSPECIFIED\x10\x00\x12.\n*PROXIMITY_VERIFICATION_STATUS_NOT_VERIFIED\x10\x01\x12*\n&PROXIMITY_VERIFICATION_STATUS_VERIFIED\x10\x02\x12,\n(PROXIMITY_VERIFICATION_STATUS_NOT_NEEDED\x10\x03*\x8a\x01\n\x11LegalDocumentType\x12#\n\x1fLEGAL_DOCUMENT_TYPE_UNSPECIFIED\x10\x00\x12(\n$LEGAL_DOCUMENT_TYPE_TERMS_OF_SERVICE\x10\x01\x12&\n"LEGAL_DOCUMENT_TYPE_PRIVACY_POLICY\x10\x022\xea\n\n\x12UserAccountService\x12\x82\x01\n\x19GetUserAccountByCognitoId\x121.user_account.v2.GetUserAccountByCognitoIdRequest\x1a2.user_account.v2.GetUserAccountByCognitoIdResponse\x12j\n\x11UpdateUserAccount\x12).user_account.v2.UpdateUserAccountRequest\x1a*.user_account.v2.UpdateUserAccountResponse\x12m\n\x12ConfirmEmailChange\x12*.user_account.v2.ConfirmEmailChangeRequest\x1a+.user_account.v2.ConfirmEmailChangeResponse\x12m\n\x12ConfirmPhoneNumber\x12*.user_account.v2.ConfirmPhoneNumberRequest\x1a+.user_account.v2.ConfirmPhoneNumberResponse\x12s\n\x14GetHeatPumpZoneNames\x12,.user_account.v2.GetHeatPumpZoneNamesRequest\x1a-.user_account.v2.GetHeatPumpZoneNamesResponse\x12a\n\x0eDeleteResident\x12&.user_account.v2.DeleteResidentRequest\x1a\'.user_account.v2.DeleteResidentResponse\x12d\n\x0fVerifyProximity\x12\'.user_account.v2.VerifyProximityRequest\x1a(.user_account.v2.VerifyProximityResponse\x12\xa0\x01\n#UserHasAcceptedLatestLegalDocuments\x12;.user_account.v2.UserHasAcceptedLatestLegalDocumentsRequest\x1a<.user_account.v2.UserHasAcceptedLatestLegalDocumentsResponse\x12\x97\x01\n CreateLegalDocumentUserAgreement\x128.user_account.v2.CreateLegalDocumentUserAgreementRequest\x1a9.user_account.v2.CreateLegalDocumentUserAgreementResponse\x12v\n\x15GetHouseholdsByUserId\x12-.user_account.v2.GetHouseholdsByUserIdRequest\x1a..user_account.v2.GetHouseholdsByUserIdResponse\x12\x91\x01\n\x1eGetProximityVerificationStatus\x126.user_account.v2.GetProximityVerificationStatusRequest\x1a7.user_account.v2.GetProximityVerificationStatusResponseB|\n\x0fuser_account.v2B\x10UserAccountProtoP\x01\xa2\x02\x03UXX\xaa\x02\x0eUserAccount.V2\xca\x02\x0eUserAccount\\V2\xe2\x02\x1aUserAccount\\V2\\GPBMetadata\xea\x02\x0fUserAccount::V2b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'user_account.v2.user_account_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x0fuser_account.v2B\x10UserAccountProtoP\x01\xa2\x02\x03UXX\xaa\x02\x0eUserAccount.V2\xca\x02\x0eUserAccount\\V2\xe2\x02\x1aUserAccount\\V2\\GPBMetadata\xea\x02\x0fUserAccount::V2'
    _globals['_PROXIMITYVERIFICATIONSTATUS']._serialized_start = 3442
    _globals['_PROXIMITYVERIFICATIONSTATUS']._serialized_end = 3656
    _globals['_LEGALDOCUMENTTYPE']._serialized_start = 3659
    _globals['_LEGALDOCUMENTTYPE']._serialized_end = 3797
    _globals['_VERIFYPROXIMITYRESPONSE']._serialized_start = 180
    _globals['_VERIFYPROXIMITYRESPONSE']._serialized_end = 238
    _globals['_VERIFYPROXIMITYREQUEST']._serialized_start = 240
    _globals['_VERIFYPROXIMITYREQUEST']._serialized_end = 308
    _globals['_GETPROXIMITYVERIFICATIONSTATUSRESPONSE']._serialized_start = 310
    _globals['_GETPROXIMITYVERIFICATIONSTATUSRESPONSE']._serialized_end = 425
    _globals['_GETPROXIMITYVERIFICATIONSTATUSREQUEST']._serialized_start = 427
    _globals['_GETPROXIMITYVERIFICATIONSTATUSREQUEST']._serialized_end = 466
    _globals['_DELETERESIDENTRESPONSE']._serialized_start = 468
    _globals['_DELETERESIDENTRESPONSE']._serialized_end = 492
    _globals['_DELETERESIDENTREQUEST']._serialized_start = 495
    _globals['_DELETERESIDENTREQUEST']._serialized_end = 652
    _globals['_RESIDENT']._serialized_start = 655
    _globals['_RESIDENT']._serialized_end = 838
    _globals['_HEATPUMP']._serialized_start = 840
    _globals['_HEATPUMP']._serialized_end = 877
    _globals['_HOUSEHOLD']._serialized_start = 880
    _globals['_HOUSEHOLD']._serialized_end = 1060
    _globals['_GETHOUSEHOLDSBYUSERIDRESPONSE']._serialized_start = 1062
    _globals['_GETHOUSEHOLDSBYUSERIDRESPONSE']._serialized_end = 1141
    _globals['_GETHOUSEHOLDSBYUSERIDREQUEST']._serialized_start = 1143
    _globals['_GETHOUSEHOLDSBYUSERIDREQUEST']._serialized_end = 1216
    _globals['_USERHASACCEPTEDLATESTLEGALDOCUMENTSRESPONSE']._serialized_start = 1218
    _globals['_USERHASACCEPTEDLATESTLEGALDOCUMENTSRESPONSE']._serialized_end = 1328
    _globals['_USERHASACCEPTEDLATESTLEGALDOCUMENTSREQUEST']._serialized_start = 1330
    _globals['_USERHASACCEPTEDLATESTLEGALDOCUMENTSREQUEST']._serialized_end = 1406
    _globals['_CREATELEGALDOCUMENTUSERAGREEMENTRESPONSE']._serialized_start = 1408
    _globals['_CREATELEGALDOCUMENTUSERAGREEMENTRESPONSE']._serialized_end = 1450
    _globals['_CREATELEGALDOCUMENTUSERAGREEMENTREQUEST']._serialized_start = 1452
    _globals['_CREATELEGALDOCUMENTUSERAGREEMENTREQUEST']._serialized_end = 1567
    _globals['_LEGALDOCUMENTUSERAGREEMENT']._serialized_start = 1570
    _globals['_LEGALDOCUMENTUSERAGREEMENT']._serialized_end = 1735
    _globals['_LEGALDOCUMENT']._serialized_start = 1738
    _globals['_LEGALDOCUMENT']._serialized_end = 1933
    _globals['_UPDATEUSERACCOUNTRESPONSE']._serialized_start = 1935
    _globals['_UPDATEUSERACCOUNTRESPONSE']._serialized_end = 2014
    _globals['_UPDATEUSERACCOUNTREQUEST']._serialized_start = 2017
    _globals['_UPDATEUSERACCOUNTREQUEST']._serialized_end = 2269
    _globals['_GETUSERACCOUNTBYCOGNITOIDRESPONSE']._serialized_start = 2272
    _globals['_GETUSERACCOUNTBYCOGNITOIDRESPONSE']._serialized_end = 2407
    _globals['_GETUSERACCOUNTBYCOGNITOIDREQUEST']._serialized_start = 2409
    _globals['_GETUSERACCOUNTBYCOGNITOIDREQUEST']._serialized_end = 2478
    _globals['_USERACCOUNT']._serialized_start = 2481
    _globals['_USERACCOUNT']._serialized_end = 2887
    _globals['_CONFIRMPHONENUMBERRESPONSE']._serialized_start = 2889
    _globals['_CONFIRMPHONENUMBERRESPONSE']._serialized_end = 2917
    _globals['_CONFIRMPHONENUMBERREQUEST']._serialized_start = 2920
    _globals['_CONFIRMPHONENUMBERREQUEST']._serialized_end = 3050
    _globals['_CONFIRMEMAILCHANGERESPONSE']._serialized_start = 3052
    _globals['_CONFIRMEMAILCHANGERESPONSE']._serialized_end = 3080
    _globals['_CONFIRMEMAILCHANGEREQUEST']._serialized_start = 3082
    _globals['_CONFIRMEMAILCHANGEREQUEST']._serialized_end = 3209
    _globals['_ZONENAMES']._serialized_start = 3211
    _globals['_ZONENAMES']._serialized_end = 3254
    _globals['_GETHEATPUMPZONENAMESRESPONSE']._serialized_start = 3256
    _globals['_GETHEATPUMPZONENAMESRESPONSE']._serialized_end = 3334
    _globals['_GETHEATPUMPZONENAMESREQUEST']._serialized_start = 3336
    _globals['_GETHEATPUMPZONENAMESREQUEST']._serialized_end = 3439
    _globals['_USERACCOUNTSERVICE']._serialized_start = 3800
    _globals['_USERACCOUNTSERVICE']._serialized_end = 5186