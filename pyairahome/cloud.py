"""Cloud API interaction class for Aira Home."""
# cloud.py
from .device.heat_pump.statistics.v1 import service_pb2 as stats_service_pb2, service_pb2_grpc as stats_service_pb2_grpc
from .device.heat_pump.cloud.v1 import service_pb2 as cloud_service_pb2, service_pb2_grpc as cloud_service_pb2_grpc
from .insight.v1 import service_pb2 as insights_service_pb2, service_pb2_grpc as insights_service_pb2_grpc
from .notification.v2 import notification_service_pb2, notification_service_pb2_grpc
from .client.v1 import app_constants_service_pb2, app_constants_service_pb2_grpc
from .user_account.v2 import user_invitation_pb2, user_invitation_pb2_grpc
from .device.heat_pump.statistics.v1.service_pb2 import CopGranularity
from .user_account.v2 import user_account_pb2, user_account_pb2_grpc
from grpc import secure_channel, ssl_channel_credentials
from .device.v1.device_identifier_pb2 import DeviceType
from .device.v2 import devices_pb2, devices_pb2_grpc
from google.protobuf.message import Message
from .commands import CommandBase
from datetime import datetime
from .auth import CognitoAuth
from typing import Generator
from .utils import Utils
from enum import Enum


class Cloud:
    """A client to interact with the Aira Home API using the cloud."""

    def __init__(self, airahome_instance):
        """Initialize Cloud with reference to parent AiraHome instance."""
        self._ah_i = airahome_instance
        self.logger = self._ah_i.logger

        self.logger.debug("Initializing Cloud instance")

        # Initialize cognitoauth instance
        self._auth = CognitoAuth(self._ah_i.user_pool_id, self._ah_i.client_id)

        # Initialize gRPC channel and stubs
        channel_options = [                             # Channel options to keep the connection alive
            ('grpc.keepalive_time_ms', 10000),          # Send keepalive ping every 10 seconds
            ('grpc.keepalive_timeout_ms', 5000),        # Wait 5 seconds for keepalive response
            ('grpc.keepalive_permit_without_calls', 1), # Allow keepalive pings without active RPCs
        ]
        self._channel = secure_channel(self._ah_i.aira_backend, ssl_channel_credentials(), options=channel_options)
        self._devices_stub = devices_pb2_grpc.DevicesServiceStub(self._channel)
        self._cloud_service_stub = cloud_service_pb2_grpc.HeatPumpCloudServiceStub(self._channel)
        self._stats_service_stub = stats_service_pb2_grpc.HeatPumpStatisticsServiceStub(self._channel)
        self._user_account_stub = user_account_pb2_grpc.UserAccountServiceStub(self._channel)
        self._user_invitation_stub = user_invitation_pb2_grpc.UserInvitationServiceStub(self._channel)
        self._notification_stub = notification_service_pb2_grpc.NotificationServiceStub(self._channel)
        self._insights_service_stub = insights_service_pb2_grpc.EngagementInsightsServiceStub(self._channel)
        self._app_constants_stub = app_constants_service_pb2_grpc.AppConstantsServiceStub(self._channel)

    def close(self):
        """Closes the underlying gRPC channel."""
        self._channel.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    ###
    # Helper methods
    ###

    def _get_id_token(self):
        """Get the ID token from the TokenManager."""
        return self._auth.get_tokens().get_id_token()

    def _get_cognito_id(self):
        """Get the cognito id of the logged in user from the TokenManager."""
        return self._auth.get_tokens().get_cognito_id()

    def _get_metadatas(self) -> tuple[tuple[str, str], ...]:
        """Create Metadatas instance with the current settings."""
        id_token = self._get_id_token()
        metadata = (
            ('authorization', f'Bearer {id_token}'),
            ('user-agent', self._ah_i.user_agent),
            ('app-package', self._ah_i.app_package),
            ('app-version', self._ah_i.app_version)
        )
        return metadata

    def call_service(self, stub, method_name: str, request, timeout: int = -1, raw: bool = False) -> Message | dict:
        """Call a gRPC service method with the given request."""
        self.logger.debug(f"Calling gRPC service method: {method_name}")

        try:
            # Get the method from the stub dynamically
            method = getattr(stub, method_name)
            if timeout < 0:
                timeout = self._ah_i.grpc_timeout

            # Call the method with the request, timeout, and generated metadata
            response = method(
                request,
                timeout=timeout,
                metadata=self._get_metadatas()
            )

            self.logger.debug(f"gRPC call {method_name} completed successfully")

            if raw:
                return response

            return Utils.convert_to_dict(response)
        except Exception as e:
            self.logger.error(f"gRPC call {method_name} failed: {e}", exc_info=True)
            raise

    def get_tokens(self):
        """Get the TokenManager instance if available."""
        return self._auth.get_tokens()

    ###
    # Auth methods
    ###

    def login_with_credentials(self, username: str, password: str):
        """Login using username and password."""
        self.logger.info("Attempting login with credentials")
        try:
            result = self._auth.login_credentials(username, password)
            self.logger.info("Login with credentials successful")
            return result
        except Exception as e:
            self.logger.error(f"Login with credentials failed: {type(e).__name__}: {e}", exc_info=True)
            raise

    def login_with_tokens(self, id_token: str, access_token: str, refresh_token: str):
        """Login using existing tokens."""
        self.logger.info("Attempting login with existing tokens")
        try:
            result = self._auth.login_tokens(id_token, access_token, refresh_token)
            self.logger.info("Login with tokens successful")
            return result
        except Exception as e:
            self.logger.error(f"Login with tokens failed: {e}", exc_info=True)
            raise

    ###
    # User methods
    ###

    # User ro methods
    def get_user_account(self, raw: bool = False) -> dict | Message:
        """
        Returns the account of the authenticated user and the households it belongs to. Each household contains its id, needed by the heatpump methods, and the id of its heat pump.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetUserAccountByCognitoIdResponse (Message)
            When `raw=False`: A dictionary containing the user account and its households.
            When `raw=True`: The raw gRPC GetUserAccountByCognitoIdResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'households': [{'facility_id': {'value': '012e4567-e89b-12d3-a456-426614174000'},
                 'heat_pump': {'id': {'value': '123e4567-e89b-12d3-a456-426614174000'}},
                 'id': {'value': '456e4567-e89b-12d3-a456-426614174000'},
                 'name': 'Home',
                 'residents': [{'email': 'user@example.com',
                                'engagement_user_id': {'value': '789e4567-e89b-12d3-a456-426614174000'},
                                'family_name': 'White',
                                'given_name': 'John',
                                'household_id': {'value': '456e4567-e89b-12d3-a456-426614174000'},
                                'role': 'ROLE_OWNER'}]}],
 'user_account': {'cognito_id': {'value': '345e4567-e89b-12d3-a456-426614174000'},
                  'email': 'user@example.com',
                  'family_name': 'White',
                  'given_name': 'John',
                  'locale': 'LOCALE_IT',
                  'market': 'MARKET_IT',
                  'notification_enabled': True,
                  'user_id': {'value': '789e4567-e89b-12d3-a456-426614174000'},
                  ...}}
            ```

        ### Examples

        >>> AiraHome().cloud.get_user_account(raw=False)
        """

        request = user_account_pb2.GetUserAccountByCognitoIdRequest(cognito_id=Utils.convert_str_to_v2(self._get_cognito_id()))

        return self.call_service(
            self._user_account_stub,
            "GetUserAccountByCognitoId",
            request,
            raw=raw
        )

    def get_households(self, user_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the households a specific user belongs to by its user ID. The user ID of the authenticated user can be found using `get_user_account`.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `user_id` : str
            User id in UUID format. E.g., '789e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetHouseholdsByUserIdResponse (Message)
            When `raw=False`: A dictionary containing the households of the given user.
            When `raw=True`: The raw gRPC GetHouseholdsByUserIdResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'households': [{'facility_id': {'value': '012e4567-e89b-12d3-a456-426614174000'},
                 'heat_pump': {'id': {'value': '123e4567-e89b-12d3-a456-426614174000'}},
                 'id': {'value': '456e4567-e89b-12d3-a456-426614174000'},
                 'name': 'Home',
                 'residents': [{'email': 'user@example.com',
                                'engagement_user_id': {'value': '789e4567-e89b-12d3-a456-426614174000'},
                                'family_name': 'White',
                                'given_name': 'John',
                                'household_id': {'value': '456e4567-e89b-12d3-a456-426614174000'},
                                'role': 'ROLE_OWNER'}]}]}
            ```

        ### Examples

        >>> AiraHome().cloud.get_households("789e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = user_account_pb2.GetHouseholdsByUserIdRequest(engagement_user_id=Utils.convert_str_to_v2(user_id))

        return self.call_service(
            self._user_account_stub,
            "GetHouseholdsByUserId",
            request,
            raw=raw
        )

    def get_invitations(self, household_owner_id: str, household_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the pending invitations of a specific household by its household ID. Only the owner of the household can read them, other residents get a PERMISSION_DENIED error.
        The owner ID is the `engagement_user_id` of the resident with role ROLE_OWNER, both can be found using `get_user_account`.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `household_owner_id` : str
            User id of the household owner in UUID format. E.g., '789e4567-e89b-12d3-a456-426614174000'.

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetInvitationsByHouseholdIdResponse (Message)
            When `raw=False`: A dictionary containing the invited emails.
            When `raw=True`: The raw gRPC GetInvitationsByHouseholdIdResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'invitees': [{'invitee_email': 'user@example.com'}]}
            ```

        ### Examples

        >>> AiraHome().cloud.get_invitations("789e4567-e89b-12d3-a456-426614174000", "456e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = user_invitation_pb2.GetInvitationsByHouseholdIdRequest(
            household_owner_id=Utils.convert_str_to_v2(household_owner_id),
            household_id=Utils.convert_str_to_v2(household_id)
        )

        return self.call_service(
            self._user_invitation_stub,
            "GetInvitationsByHouseholdId",
            request,
            raw=raw
        )

    def get_notifications(self, user_id: str, created_at_after: datetime | None = None, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the notifications of a specific user by its user ID, optionally only the ones created after a given time. The user ID of the authenticated user can be found using `get_user_account`.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `user_id` : str
            User id in UUID format. E.g., '789e4567-e89b-12d3-a456-426614174000'.

        `created_at_after` : datetime, optional
            Only return notifications created after this time. If None, returns all notifications. A naive datetime is treated as UTC.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetNotificationsResponse (Message)
            When `raw=False`: A dictionary containing the notifications of the given user.
            When `raw=True`: The raw gRPC GetNotificationsResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'notifications': [{'body': 'Il tuo termostato Aira è stato scollegato.',
                    'content': {'body': 'Il tuo termostato Aira Zone 1 è stato scollegato. Per favore '
                                        'controlla se non era intenzionale.',
                                'title': 'Termostato scollegato'},
                    'created_at': datetime.datetime(2026, 6, 30, 14, 16, 51),
                    'id': {'value': '678e4567-e89b-12d3-a456-426614174000'},
                    'min_app_version': '',
                    'notification_type': 'NOTIFICATION_TYPE_INFO',
                    'read': True,
                    'subject': 'SUBJECT_THERMOSTAT',
                    'title': 'Termostato scollegato'},
                   ...]}
            ```

        ### Examples

        >>> AiraHome().cloud.get_notifications("789e4567-e89b-12d3-a456-426614174000", created_at_after=datetime(2026, 6, 1), raw=False)
        """

        if created_at_after is not None:
            created_at_after = Utils.convert_to_timestamp(created_at_after)

        request = notification_service_pb2.GetNotificationsRequest(
            user_id=Utils.convert_str_to_v2(user_id),
            created_at_after=created_at_after
        )

        return self.call_service(
            self._notification_stub,
            "GetNotifications",
            request,
            raw=raw
        )

    # User wo methods
    def read_notification(self, user_id: str, notification_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Marks a notification of a specific user as read by its notification ID. Notification IDs can be found using `get_notifications`.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `user_id` : str
            User id in UUID format. E.g., '789e4567-e89b-12d3-a456-426614174000'.

        `notification_id` : str
            Notification id in UUID format. E.g., '678e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | ReadNotificationResponse (Message)
            When `raw=False`: An empty dictionary.
            When `raw=True`: The raw gRPC ReadNotificationResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{}
            ```

        ### Examples

        >>> AiraHome().cloud.read_notification("789e4567-e89b-12d3-a456-426614174000", "678e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = notification_service_pb2.ReadNotificationRequest(
            user_id=Utils.convert_str_to_v2(user_id),
            notification_id=Utils.convert_str_to_v2(notification_id)
        )

        return self.call_service(
            self._notification_stub,
            "ReadNotification",
            request,
            raw=raw
        )

    ###
    # App methods
    ###

    # App ro methods
    def get_app_constants(self, raw: bool = False) -> dict | Message:
        """
        Returns the constants the Aira app uses, like support phone numbers, FAQ and license links and the least required app version.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetAppConstantsResponse (Message)
            When `raw=False`: A dictionary containing the app constants.
            When `raw=True`: The raw gRPC GetAppConstantsResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'away_mode_start_heating_before_in_days': 0,
 'faq_link_de': 'https://www.airahome.com/de-de/kundenservice',
 'faq_link_gb': 'https://www.airahome.com/en-gb/customer-support',
 'faq_link_it': 'https://www.airahome.com/it-it/assistenza-clienti',
 'least_required_app_version': '1.0.0',
 'license_link_cm_application': 'https://engagement-web-view.airahome.com/en/licenses/cm-application/latest/index.html',
 'license_link_cm_platform': 'https://engagement-web-view.airahome.com/en/licenses/cm-platform/latest/index.html',
 'license_link_mobile_app': 'https://engagement-web-view.airahome.com/en/licenses/mobile-app/latest/index.html',
 'support_phone_number_de': '+493041733550',
 'support_phone_number_gb': '+443308281111',
 'support_phone_number_it': '+390282958511'}
            ```

        ### Examples

        >>> AiraHome().cloud.get_app_constants(raw=False)
        """

        request = app_constants_service_pb2.GetAppConstantsRequest()

        return self.call_service(
            self._app_constants_stub,
            "GetAppConstants",
            request,
            raw=raw
        )

    ###
    # Heatpump methods
    ###

    # Heatpump ro methods
    def get_devices(self, household_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the list of devices of a specific household by its household ID. Household IDs can be found using `get_user_account`.
        The heat pump device carries its details (e.g. tank size), the CM device carries the certificate used for BLE commands.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetDevicesResponse (Message)
            When `raw=False`: A dictionary containing the list of devices with their details.
            When `raw=True`: The raw gRPC GetDevicesResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'devices': [{'details': {'heat_pump_details': {'tank_size': 'WATER_TANK_SIZE_300_LITERS'}},
              'device_id': {'household_id': {'value': '456e4567-e89b-12d3-a456-426614174000'},
                            'local_id': '',
                            'type': 'DEVICE_TYPE_HEAT_PUMP'}},
             {'details': {'cm_details': {'certificate': {'certificate_pem': '-----BEGIN '
                                                                            'CERTIFICATE-----\n'
                                                                            '...certificate content...\n'
                                                                            '-----END '
                                                                            'CERTIFICATE-----\n'}}},
              'device_id': {'household_id': {'value': '456e4567-e89b-12d3-a456-426614174000'},
                            'local_id': '123e4567-e89b-12d3-a456-426614174000',
                            'type': 'DEVICE_TYPE_CM'}}]}
            ```

        ### Examples

        >>> AiraHome().cloud.get_devices("456e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = devices_pb2.GetDevicesRequest(household_id=Utils.convert_str_to_v2(household_id))

        return self.call_service(
            self._devices_stub,
            "GetDevices",
            request,
            raw=raw
        )

    def get_state(self, household_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the state of the heat pump of a specific household by its household ID, together with the online status of its CM. Household IDs can be found using `get_user_account`.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetStateResponse (Message)
            When `raw=False`: A dictionary containing most states for the given household's heat pump.
            When `raw=True`: The raw gRPC GetStateResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'cm_online': {'online': True,
               'time': datetime.datetime(2025, 9, 23, 7, 17, 57, 122747)},
 'state': {'allowed_pump_mode_state': 'PUMP_MODE_STATE_IDLE',
           'aws_iot_received_time': datetime.datetime(2025, 9, 23, 7, 17, 57, 122747),
           'configured_pump_modes': 'PUMP_MODE_STATE_HEATING_COOLING',
           'cool_curve_deltas': {},
           'cool_curves': {...},
           'current_hot_water_temperature': 23.4,
           'current_outdoor_temperature': 22.5,
           'current_pump_mode_state': {...},
           'heat_pump_id': {'value': '123e4567-e89b-12d3-a456-426614174000'},
           ...}}
            ```

        ### Examples

        >>> AiraHome().cloud.get_state("456e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = devices_pb2.GetStateRequest(household_id=Utils.convert_str_to_v2(household_id))

        return self.call_service(
            self._devices_stub,
            "GetState",
            request,
            raw=raw
        )

    def get_heat_pump_zone_names(self, heat_pump_id: str, household_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the names given to the zones of a specific heat pump by its heat pump ID and household ID. Both can be found using `get_user_account`.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `heat_pump_id` : str
            Heat pump id in UUID format. E.g., '123e4567-e89b-12d3-a456-426614174000'.

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetHeatPumpZoneNamesResponse (Message)
            When `raw=False`: A dictionary containing the zone names.
            When `raw=True`: The raw gRPC GetHeatPumpZoneNamesResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'zone_names': {'zone_1': 'Zone 1', 'zone_2': 'Zone 2'}}
            ```

        ### Examples

        >>> AiraHome().cloud.get_heat_pump_zone_names("123e4567-e89b-12d3-a456-426614174000", "456e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = user_account_pb2.GetHeatPumpZoneNamesRequest(
            heat_pump_id=Utils.convert_str_to_v2(heat_pump_id),
            household_id=Utils.convert_str_to_v2(household_id)
        )

        return self.call_service(
            self._user_account_stub,
            "GetHeatPumpZoneNames",
            request,
            raw=raw
        )

    def get_insights(self,
                     heat_pump_id: str,
                     granularity: Enum | int,
                     start_time: datetime | None = None,
                     end_time: datetime | None = None,
                     raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns insights for a specific heat pump within a given time range. If no time range is provided, it defaults to whatever the backend returns.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `heat_pump_id` : str
            Heat pump id in UUID format. E.g., '123e4567-e89b-12d3-a456-426614174000'.

        `granularity` : Enum | int
            The granularity of the insights, can be hourly, daily, monthly. Use pyairahome.enums.Granularity.GRANULARITY_* for values (Granularity.GRANULARITY_DAILY, Granularity.GRANULARITY_HOURLY, Granularity.GRANULARITY_MONTHLY). The backend rejects GRANULARITY_UNSPECIFIED and GRANULARITY_QUARTER_HOURLY for this method.

        `start_time` : datetime, optional
            The start time for the insights. If None, defaults to the backend's default.

        `end_time` : datetime, optional
            The end time for the insights. If None, defaults to the backend's default.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetHeatPumpInsightsResponse (Message)
            When `raw=False`: A dictionary containing insights for the given heat pump.
            When `raw=True`: The raw gRPC GetHeatPumpInsightsResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'insights': [{'delivered_heat_wh': 11127.97278440123,
               'energy_consumption_wh': 4900,
               'start_time': {'day': 21, 'month': 9, 'year': 2025}},
              {'delivered_heat_wh': 11529.97278440123,
               'energy_consumption_wh': 3000,
               'start_time': {'day': 22, 'month': 9, 'year': 2025}},
              {'delivered_heat_wh': 436.3242614670768,
               'energy_consumption_wh': 200,
               'start_time': {'day': 23, 'month': 9, 'year': 2025}}]}
            ```

        ### Examples

        >>> from pyairahome.enums import Granularity
        >>> AiraHome().cloud.get_insights("123e4567-e89b-12d3-a456-426614174000", granularity=Granularity.GRANULARITY_DAILY, start_time=datetime(2025, 9, 21), end_time=datetime(2025, 9, 23), raw=False)
        """

        if start_time is not None:
            start_time = Utils.datetime_to_localdatetime(start_time)
        if end_time is not None:
            end_time = Utils.datetime_to_localdatetime(end_time)

        request = stats_service_pb2.GetHeatPumpInsightsRequest(
            heat_pump_id=Utils.convert_str_to_v2(heat_pump_id),
            start_time=start_time,
            end_time_exclusive=end_time,
            granularity=getattr(granularity, 'value', granularity)
        )

        return self.call_service(
            self._stats_service_stub,
            "GetHeatPumpInsights",
            request,
            raw=raw
        )

    def get_available_insights_metadata(self, household_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns which insight types are available for a specific household by its household ID, and the earliest time each one has data for.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetAvailableInsightsMetadataResponse (Message)
            When `raw=False`: A dictionary containing the available insight types.
            When `raw=True`: The raw gRPC GetAvailableInsightsMetadataResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'insights_metadata': [{'earliest_available_time': {'day': 4,
                                                    'hour': 15,
                                                    'minute': 0,
                                                    'month': 8,
                                                    'nanos': 0,
                                                    'second': 0,
                                                    'year': 2025},
                        'insight_type': 'INSIGHT_TYPE_HEAT_PUMP'},
                       {'earliest_available_time': {'day': 1,
                                                    'hour': 0,
                                                    'minute': 0,
                                                    'month': 8,
                                                    'nanos': 0,
                                                    'second': 0,
                                                    'year': 2025},
                        'insight_type': 'INSIGHT_TYPE_ENERGY_EFFICIENCY'},
                       ...]}
            ```

        ### Examples

        >>> AiraHome().cloud.get_available_insights_metadata("456e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = insights_service_pb2.GetAvailableInsightsMetadataRequest(household_id=Utils.convert_str_to_v2(household_id))

        return self.call_service(
            self._insights_service_stub,
            "GetAvailableInsightsMetadata",
            request,
            raw=raw
        )

    def get_cop(self,
                heat_pump_id: str,
                granularity: Enum | int = CopGranularity.COP_GRANULARITY_MONTHLY,
                start_date: datetime | None = None,
                end_date: datetime | None = None,
                raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the coefficient of performance (COP) of a specific heat pump for room heating and hot water, with the average outdoor temperature, per month. If no dates are provided, it returns every month since the installation.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `heat_pump_id` : str
            Heat pump id in UUID format. E.g., '123e4567-e89b-12d3-a456-426614174000'.

        `granularity` : Enum | int, optional
            The granularity of the COP values. Monthly is the only one available and the default. Use pyairahome.enums.CopGranularity.COP_GRANULARITY_* for values.

        `start_date` : datetime, optional
            The month to start from, only year and month are used. If None, defaults to the backend's default.

        `end_date` : datetime, optional
            The month to end at, excluded, only year and month are used. If None, defaults to the backend's default.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetCopResponse (Message)
            When `raw=False`: A dictionary containing the COP values per month.
            When `raw=True`: The raw gRPC GetCopResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'entries': [{'average_outdoor_temperature': 3.5853127243359655,
              'dhw_cop_value': 3.0677946278467108,
              'room_heating_cop_value': 2.9929962731694344,
              'start_date': {'month': 1, 'year': 2026}},
             {'average_outdoor_temperature': 8.698242264974215,
              'dhw_cop_value': 3.24933750003641,
              'room_heating_cop_value': 3.5855633144028403,
              'start_date': {'month': 2, 'year': 2026}},
             ...]}
            ```

        ### Examples

        >>> AiraHome().cloud.get_cop("123e4567-e89b-12d3-a456-426614174000", start_date=datetime(2026, 1, 1), end_date=datetime(2026, 12, 1), raw=False)
        """

        if start_date is not None:
            start_date = Utils.datetime_to_yearmonth(start_date)
        if end_date is not None:
            end_date = Utils.datetime_to_yearmonth(end_date)

        request = stats_service_pb2.GetCopRequest(
            heat_pump_id=Utils.convert_str_to_v2(heat_pump_id),
            granularity=getattr(granularity, 'value', granularity),
            start_date=start_date,
            end_date_exclusive=end_date
        )

        return self.call_service(
            self._stats_service_stub,
            "GetCop",
            request,
            raw=raw
        )

    def get_savings(self, heat_pump_id: str, start_time: datetime, end_time: datetime, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the cost and CO2 savings of a specific heat pump within a given time range.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `heat_pump_id` : str
            Heat pump id in UUID format. E.g., '123e4567-e89b-12d3-a456-426614174000'.

        `start_time` : datetime
            The start time of the range. A naive datetime is treated as UTC.

        `end_time` : datetime
            The end time of the range. A naive datetime is treated as UTC.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetSavingsResponse (Message)
            When `raw=False`: A dictionary containing the savings for the given time range.
            When `raw=True`: The raw gRPC GetSavingsResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'co2_savings_kg': 726.8604,
 'cost_savings': 249.48323,
 'currency_code': 'EUR',
 'number_of_data_points': 31,
 'show': True}
            ```

        ### Examples

        >>> AiraHome().cloud.get_savings("123e4567-e89b-12d3-a456-426614174000", start_time=datetime(2026, 11, 1), end_time=datetime(2026, 12, 1), raw=False)
        """

        request = stats_service_pb2.GetSavingsRequest(
            heat_pump_id=Utils.convert_str_to_v2(heat_pump_id),
            start_time=Utils.convert_to_timestamp(start_time),
            end_time=Utils.convert_to_timestamp(end_time)
        )

        return self.call_service(
            self._stats_service_stub,
            "GetSavings",
            request,
            raw=raw
        )

    def get_optimisation_savings(self, household_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Returns the optimisation savings of a specific household by its household ID: the hours of weather optimisation in the last rolling month and the monthly savings.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | GetOptimisationSavingsResponse (Message)
            When `raw=False`: A dictionary containing the optimisation savings.
            When `raw=True`: The raw gRPC GetOptimisationSavingsResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'monthly_savings': [],
 'rolling_month_optimisation': {'weather_optimisation_hours': 252}}
            ```

        ### Examples

        >>> AiraHome().cloud.get_optimisation_savings("456e4567-e89b-12d3-a456-426614174000", raw=False)
        """

        request = stats_service_pb2.GetOptimisationSavingsRequest(household_id=Utils.convert_str_to_v2(household_id))

        return self.call_service(
            self._stats_service_stub,
            "GetOptimisationSavings",
            request,
            raw=raw
        )

    # Heatpump wo methods
    def send_command(self, household_id: str, command_in: CommandBase, timestamp: float | int | None = None, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        (Use aira.cloud.run_command for convenience)
        Send a command to the heat pump of a specific household by its household ID. Household IDs can be found using `get_user_account`. The command must be one of the supported commands found under pyairahome.commands. Command parameters can be set using the command class instance.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `command_in` : pyairahome.commands.*
            The command to send. Must be one of the supported commands found under pyairahome.commands.

        `timestamp` : float | int | None, optional
            The timestamp for the command. If None, uses the current time. Can be a float (seconds since epoch), int (seconds since epoch), or datetime object. A naive datetime is treated as UTC; an aware datetime is converted to UTC.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Returns

        dict | SendCommandResponse (Message)
            When `raw=False`: A dictionary containing the result of the command.
            When `raw=True`: The raw gRPC SendCommandResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'command_id': {'value': '46ef4514-fe04-deb0-ffd8-7d07156975f2'}}
            ```

        ### Examples
        >>> from google.protobuf.duration_pb2 import Duration
        >>> from pyairahome.commands import ActivateHotWaterBoosting
        >>> command_in = ActivateHotWaterBoosting(hot_water_boost_duration=Duration(seconds=3600)) # 1 hour boost
        >>> AiraHome().cloud.send_command("456e4567-e89b-12d3-a456-426614174000", command_in, raw=False)
        """

        command = CommandBase.build_command(command_in, timestamp)

        request = devices_pb2.SendCommandRequest(household_id=Utils.convert_str_to_v2(household_id),
                                                 command=command)

        return self.call_service(
            self._devices_stub,
            "SendCommand",
            request,
            raw=raw
        )

    # Heatpump stream methods
    def stream_command_progress(self, command_id: str, raw: bool = False) -> Generator[dict | Message, None, None]: # uuid_format: v1
        """
        (Use aira.cloud.run_command for convenience)
        Stream the progress of a command. Returns a generator object that yields updates as they are received until success or failure.
        Use `raw=True` to get the raw gRPC response.

        ### Parameters

        `command_id` : str
            Command id in UUID format. E.g., '46ef4514-fe04-deb0-ffd8-7d07156975f2'.

        `raw` : bool, optional
            If True, yields the raw gRPC response. Defaults to False.

        ### Yields

        dict | StreamCommandProgressResponse (Message)
            When `raw=False`: A dictionary containing the progress update of the command.
            When `raw=True`: The raw gRPC StreamCommandProgressResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'command_progress': {'aws_iot_received_time': datetime.datetime(2025, 9, 26, 15, 38, 49, 214993),
                      'command_id': {'value': '46ef4514-fe04-deb0-ffd8-7d07156975f2'},
                      'succeeded': {},
                      'time': datetime.datetime(2025, 9, 26, 15, 38, 47, 269748)}}
            ```

        ### Examples

        >>> for update in AiraHome().cloud.stream_command_progress("46ef4514-fe04-deb0-ffd8-7d07156975f2", raw=False):
        ...     print(update)
        """

        request = cloud_service_pb2.StreamCommandProgressRequest(command_id=Utils.convert_uuid_from_v2(command_id))

        response = self.call_service(
            self._cloud_service_stub,
            "StreamCommandProgress",
            request,
            raw=True # always raw since we need to map the generator
        )

        if raw:
            return response

        return map(Utils.convert_to_dict, response)

    def run_command(self, household_id: str, command_in: CommandBase, timestamp: float | int | None = None, raw: bool = False) -> Generator[dict | Message, None, None]: # uuid_format: v2
        """
        Run a command and stream its progress until completion. This is a convenience method that combines send_command and stream_command_progress. The command must be one of the supported commands found under pyairahome.commands. Command parameters can be set using the command class instance.
        Use `raw=True` to get the raw gRPC response.
        ### Parameters

        `household_id` : str
            Household id in UUID format. E.g., '456e4567-e89b-12d3-a456-426614174000'.

        `command_in` : pyairahome.commands.*
            The command to send. Must be one of the supported commands found under pyairahome.commands.

        `timestamp` : float | int | None, optional
            The timestamp for the command. If None, uses the current time. Can be a float (seconds since epoch), int (seconds since epoch), or datetime object. A naive datetime is treated as UTC; an aware datetime is converted to UTC.

        `raw` : bool, optional
            If True, returns the raw gRPC response. Defaults to False.

        ### Yields

        dict | SendCommandResponse (Message)
            When `raw=False`: A dictionary containing the result of the command.
            When `raw=True`: The raw gRPC SendCommandResponse protobuf message.

            Example of the expected response content regardless of the `raw` parameter:
            ```
{'command_progress': {'aws_iot_received_time': datetime.datetime(2025, 9, 26, 15, 38, 49, 214993),
                      'command_id': {'value': '46ef4514-fe04-deb0-ffd8-7d07156975f2'},
                      'succeeded': {},
                      'time': datetime.datetime(2025, 9, 26, 15, 38, 47, 269748)}}
            ```

        ### Examples
        >>> from google.protobuf.duration_pb2 import Duration
        >>> from pyairahome.commands import ActivateHotWaterBoosting
        >>> command_in = ActivateHotWaterBoosting(hot_water_boost_duration=Duration(seconds=3600)) # 1 hour boost
        >>> AiraHome().cloud.run_command("456e4567-e89b-12d3-a456-426614174000", command_in, raw=False)
        """

        send_response = self.send_command(household_id, command_in, timestamp, raw=False)
        command_id = send_response['command_id']['value']

        def progress_dict_generator():
            last_received = {}
            for progress_msg in self.stream_command_progress(command_id=command_id, raw=raw):
                process_dict = Utils.convert_to_dict(progress_msg) if raw else progress_msg

                if last_received is not None:
                    # Compare with last received message
                    if process_dict != last_received:
                        yield progress_msg

                last_received = process_dict

        return progress_dict_generator()

    ###
    # Energy methods
    ###

    # The energy methods below are not implemented yet. I'm looking for someone who owns an Aira energy system
    # (photovoltaic, battery or Power Hub) to implement and test them: if you own one and want to help, please open an issue.
    # Notes from testing them on a household without an energy system:
    # - the insights time_window must be set with local_start_time/local_end_time (LocalDateTime), start_time/end_time alone are rejected
    # - the details methods need DeviceIdentifier.type set to DEVICE_TYPE_PHOTOVOLTAIC, DEVICE_TYPE_BATTERY or the Power Hub type
    # - StreamLiveData sends nothing for a household without an energy system

    # Energy ro methods
    def get_household_insights(self, household_id: str, granularity: Enum | int, start_time: datetime | None = None, end_time: datetime | None = None, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the energy consumed by a specific household within a given time range. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_household_insights is not implemented yet: it needs an Aira energy system to be tested.")

    def get_grid_insights(self, household_id: str, granularity: Enum | int, start_time: datetime | None = None, end_time: datetime | None = None, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the energy imported from and exported to the grid by a specific household within a given time range. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_grid_insights is not implemented yet: it needs an Aira energy system to be tested.")

    def get_photovoltaic_insights(self, household_id: str, granularity: Enum | int, start_time: datetime | None = None, end_time: datetime | None = None, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the energy produced by the photovoltaic system of a specific household within a given time range. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_photovoltaic_insights is not implemented yet: it needs an Aira energy system to be tested.")

    def get_battery_state_of_charge_insights(self, household_id: str, day: datetime, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the battery state of charge of a specific household during a given day. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_battery_state_of_charge_insights is not implemented yet: it needs an Aira energy system to be tested.")

    def get_grid_independence_last_24_hours(self, household_id: str, raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the grid independence percentage of a specific household in the last 24 hours. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_grid_independence_last_24_hours is not implemented yet: it needs an Aira energy system to be tested.")

    def get_photovoltaic_details(self, household_id: str, local_id: str = "", raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the details of the photovoltaic system of a specific household. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_photovoltaic_details is not implemented yet: it needs an Aira energy system to be tested.")

    def get_battery_details(self, household_id: str, local_id: str = "", raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the details of the battery of a specific household. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_battery_details is not implemented yet: it needs an Aira energy system to be tested.")

    def get_power_hub_details(self, household_id: str, local_id: str = "", raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Not implemented yet: returns the details of the Power Hub of a specific household. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("get_power_hub_details is not implemented yet: it needs an Aira energy system to be tested.")

    # Energy stream methods
    def stream_live_data(self, household_id: str, raw: bool = False) -> Generator[dict | Message, None, None]: # uuid_format: v2
        """
        Not implemented yet: streams the live power data (grid, photovoltaic, battery) of a specific household. Needs an Aira energy system to be tested.
        Always raises NotImplementedError.
        """

        raise NotImplementedError("stream_live_data is not implemented yet: it needs an Aira energy system to be tested.")

    ###
    # Deprecated methods
    ###

    def get_heatpump_details(self, household_id: str, _type: Enum | int = DeviceType.DEVICE_TYPE_HEAT_PUMP, local_id: str = "", raw: bool = False) -> dict | Message: # uuid_format: v2
        """
        Deprecated: GetHeatPumpDetails was removed from the Aira API. Use `get_devices` instead, its response contains the heat pump details and the certificate.
        Always raises DeprecationWarning.
        """

        raise DeprecationWarning("get_heatpump_details was removed from the Aira API. Use get_devices(household_id) instead.")

    def get_states(self, device_ids: str | list[str], raw: bool = False) -> dict | Message: # uuid_format: v1
        """
        Deprecated: GetStates was removed from the Aira API. Use `get_state` instead, it takes the household id found using `get_user_account`.
        Always raises DeprecationWarning.
        """

        raise DeprecationWarning("get_states was removed from the Aira API. Use get_state(household_id) instead.")