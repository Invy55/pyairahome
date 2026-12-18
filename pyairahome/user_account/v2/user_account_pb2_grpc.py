"""Client and server classes corresponding to protobuf-defined services."""
import grpc
import warnings
from . import user_account_pb2 as user__account_dot_v2_dot_user__account__pb2
GRPC_GENERATED_VERSION = '1.72.1'
GRPC_VERSION = grpc.__version__
_version_not_supported = False
try:
    from grpc._utilities import first_version_is_lower
    _version_not_supported = first_version_is_lower(GRPC_VERSION, GRPC_GENERATED_VERSION)
except ImportError:
    _version_not_supported = True
if _version_not_supported:
    raise RuntimeError(f'The grpc package installed is at version {GRPC_VERSION},' + f' but the generated code in user_account/v2/user_account_pb2_grpc.py depends on' + f' grpcio>={GRPC_GENERATED_VERSION}.' + f' Please upgrade your grpc module to grpcio>={GRPC_GENERATED_VERSION}' + f' or downgrade your generated code using grpcio-tools<={GRPC_VERSION}.')

class UserAccountServiceStub(object):
    """Missing associated documentation comment in .proto file."""

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.GetUserAccountByCognitoId = channel.unary_unary('/user_account.v2.UserAccountService/GetUserAccountByCognitoId', request_serializer=user__account_dot_v2_dot_user__account__pb2.GetUserAccountByCognitoIdRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.GetUserAccountByCognitoIdResponse.FromString, _registered_method=True)
        self.UpdateUserAccount = channel.unary_unary('/user_account.v2.UserAccountService/UpdateUserAccount', request_serializer=user__account_dot_v2_dot_user__account__pb2.UpdateUserAccountRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.UpdateUserAccountResponse.FromString, _registered_method=True)
        self.ConfirmEmailChange = channel.unary_unary('/user_account.v2.UserAccountService/ConfirmEmailChange', request_serializer=user__account_dot_v2_dot_user__account__pb2.ConfirmEmailChangeRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.ConfirmEmailChangeResponse.FromString, _registered_method=True)
        self.ConfirmPhoneNumber = channel.unary_unary('/user_account.v2.UserAccountService/ConfirmPhoneNumber', request_serializer=user__account_dot_v2_dot_user__account__pb2.ConfirmPhoneNumberRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.ConfirmPhoneNumberResponse.FromString, _registered_method=True)
        self.GetHeatPumpZoneNames = channel.unary_unary('/user_account.v2.UserAccountService/GetHeatPumpZoneNames', request_serializer=user__account_dot_v2_dot_user__account__pb2.GetHeatPumpZoneNamesRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.GetHeatPumpZoneNamesResponse.FromString, _registered_method=True)
        self.DeleteResident = channel.unary_unary('/user_account.v2.UserAccountService/DeleteResident', request_serializer=user__account_dot_v2_dot_user__account__pb2.DeleteResidentRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.DeleteResidentResponse.FromString, _registered_method=True)
        self.VerifyProximity = channel.unary_unary('/user_account.v2.UserAccountService/VerifyProximity', request_serializer=user__account_dot_v2_dot_user__account__pb2.VerifyProximityRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.VerifyProximityResponse.FromString, _registered_method=True)
        self.UserHasAcceptedLatestLegalDocuments = channel.unary_unary('/user_account.v2.UserAccountService/UserHasAcceptedLatestLegalDocuments', request_serializer=user__account_dot_v2_dot_user__account__pb2.UserHasAcceptedLatestLegalDocumentsRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.UserHasAcceptedLatestLegalDocumentsResponse.FromString, _registered_method=True)
        self.CreateLegalDocumentUserAgreement = channel.unary_unary('/user_account.v2.UserAccountService/CreateLegalDocumentUserAgreement', request_serializer=user__account_dot_v2_dot_user__account__pb2.CreateLegalDocumentUserAgreementRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.CreateLegalDocumentUserAgreementResponse.FromString, _registered_method=True)
        self.GetHouseholdsByUserId = channel.unary_unary('/user_account.v2.UserAccountService/GetHouseholdsByUserId', request_serializer=user__account_dot_v2_dot_user__account__pb2.GetHouseholdsByUserIdRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.GetHouseholdsByUserIdResponse.FromString, _registered_method=True)
        self.GetProximityVerificationStatus = channel.unary_unary('/user_account.v2.UserAccountService/GetProximityVerificationStatus', request_serializer=user__account_dot_v2_dot_user__account__pb2.GetProximityVerificationStatusRequest.SerializeToString, response_deserializer=user__account_dot_v2_dot_user__account__pb2.GetProximityVerificationStatusResponse.FromString, _registered_method=True)

class UserAccountServiceServicer(object):
    """Missing associated documentation comment in .proto file."""

    def GetUserAccountByCognitoId(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def UpdateUserAccount(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def ConfirmEmailChange(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def ConfirmPhoneNumber(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetHeatPumpZoneNames(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def DeleteResident(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def VerifyProximity(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def UserHasAcceptedLatestLegalDocuments(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def CreateLegalDocumentUserAgreement(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetHouseholdsByUserId(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def GetProximityVerificationStatus(self, request, context):
        """Missing associated documentation comment in .proto file."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_UserAccountServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {'GetUserAccountByCognitoId': grpc.unary_unary_rpc_method_handler(servicer.GetUserAccountByCognitoId, request_deserializer=user__account_dot_v2_dot_user__account__pb2.GetUserAccountByCognitoIdRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.GetUserAccountByCognitoIdResponse.SerializeToString), 'UpdateUserAccount': grpc.unary_unary_rpc_method_handler(servicer.UpdateUserAccount, request_deserializer=user__account_dot_v2_dot_user__account__pb2.UpdateUserAccountRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.UpdateUserAccountResponse.SerializeToString), 'ConfirmEmailChange': grpc.unary_unary_rpc_method_handler(servicer.ConfirmEmailChange, request_deserializer=user__account_dot_v2_dot_user__account__pb2.ConfirmEmailChangeRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.ConfirmEmailChangeResponse.SerializeToString), 'ConfirmPhoneNumber': grpc.unary_unary_rpc_method_handler(servicer.ConfirmPhoneNumber, request_deserializer=user__account_dot_v2_dot_user__account__pb2.ConfirmPhoneNumberRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.ConfirmPhoneNumberResponse.SerializeToString), 'GetHeatPumpZoneNames': grpc.unary_unary_rpc_method_handler(servicer.GetHeatPumpZoneNames, request_deserializer=user__account_dot_v2_dot_user__account__pb2.GetHeatPumpZoneNamesRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.GetHeatPumpZoneNamesResponse.SerializeToString), 'DeleteResident': grpc.unary_unary_rpc_method_handler(servicer.DeleteResident, request_deserializer=user__account_dot_v2_dot_user__account__pb2.DeleteResidentRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.DeleteResidentResponse.SerializeToString), 'VerifyProximity': grpc.unary_unary_rpc_method_handler(servicer.VerifyProximity, request_deserializer=user__account_dot_v2_dot_user__account__pb2.VerifyProximityRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.VerifyProximityResponse.SerializeToString), 'UserHasAcceptedLatestLegalDocuments': grpc.unary_unary_rpc_method_handler(servicer.UserHasAcceptedLatestLegalDocuments, request_deserializer=user__account_dot_v2_dot_user__account__pb2.UserHasAcceptedLatestLegalDocumentsRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.UserHasAcceptedLatestLegalDocumentsResponse.SerializeToString), 'CreateLegalDocumentUserAgreement': grpc.unary_unary_rpc_method_handler(servicer.CreateLegalDocumentUserAgreement, request_deserializer=user__account_dot_v2_dot_user__account__pb2.CreateLegalDocumentUserAgreementRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.CreateLegalDocumentUserAgreementResponse.SerializeToString), 'GetHouseholdsByUserId': grpc.unary_unary_rpc_method_handler(servicer.GetHouseholdsByUserId, request_deserializer=user__account_dot_v2_dot_user__account__pb2.GetHouseholdsByUserIdRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.GetHouseholdsByUserIdResponse.SerializeToString), 'GetProximityVerificationStatus': grpc.unary_unary_rpc_method_handler(servicer.GetProximityVerificationStatus, request_deserializer=user__account_dot_v2_dot_user__account__pb2.GetProximityVerificationStatusRequest.FromString, response_serializer=user__account_dot_v2_dot_user__account__pb2.GetProximityVerificationStatusResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('user_account.v2.UserAccountService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
    server.add_registered_method_handlers('user_account.v2.UserAccountService', rpc_method_handlers)

class UserAccountService(object):
    """Missing associated documentation comment in .proto file."""

    @staticmethod
    def GetUserAccountByCognitoId(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/GetUserAccountByCognitoId', user__account_dot_v2_dot_user__account__pb2.GetUserAccountByCognitoIdRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.GetUserAccountByCognitoIdResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def UpdateUserAccount(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/UpdateUserAccount', user__account_dot_v2_dot_user__account__pb2.UpdateUserAccountRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.UpdateUserAccountResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def ConfirmEmailChange(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/ConfirmEmailChange', user__account_dot_v2_dot_user__account__pb2.ConfirmEmailChangeRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.ConfirmEmailChangeResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def ConfirmPhoneNumber(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/ConfirmPhoneNumber', user__account_dot_v2_dot_user__account__pb2.ConfirmPhoneNumberRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.ConfirmPhoneNumberResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetHeatPumpZoneNames(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/GetHeatPumpZoneNames', user__account_dot_v2_dot_user__account__pb2.GetHeatPumpZoneNamesRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.GetHeatPumpZoneNamesResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def DeleteResident(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/DeleteResident', user__account_dot_v2_dot_user__account__pb2.DeleteResidentRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.DeleteResidentResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def VerifyProximity(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/VerifyProximity', user__account_dot_v2_dot_user__account__pb2.VerifyProximityRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.VerifyProximityResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def UserHasAcceptedLatestLegalDocuments(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/UserHasAcceptedLatestLegalDocuments', user__account_dot_v2_dot_user__account__pb2.UserHasAcceptedLatestLegalDocumentsRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.UserHasAcceptedLatestLegalDocumentsResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def CreateLegalDocumentUserAgreement(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/CreateLegalDocumentUserAgreement', user__account_dot_v2_dot_user__account__pb2.CreateLegalDocumentUserAgreementRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.CreateLegalDocumentUserAgreementResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetHouseholdsByUserId(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/GetHouseholdsByUserId', user__account_dot_v2_dot_user__account__pb2.GetHouseholdsByUserIdRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.GetHouseholdsByUserIdResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)

    @staticmethod
    def GetProximityVerificationStatus(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/user_account.v2.UserAccountService/GetProximityVerificationStatus', user__account_dot_v2_dot_user__account__pb2.GetProximityVerificationStatusRequest.SerializeToString, user__account_dot_v2_dot_user__account__pb2.GetProximityVerificationStatusResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata, _registered_method=True)