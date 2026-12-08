from ...util.v2 import uuid_pb2 as _uuid_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetNextFeedbackPromptResponse(_message.Message):
    __slots__ = ("next_prompt_at",)
    NEXT_PROMPT_AT_FIELD_NUMBER: _ClassVar[int]
    next_prompt_at: _timestamp_pb2.Timestamp
    def __init__(self, next_prompt_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetNextFeedbackPromptRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ...) -> None: ...

class SubmitAppFeedbackResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SubmitAppFeedbackRequest(_message.Message):
    __slots__ = ("user_id", "app_feedback")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    APP_FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.Uuid
    app_feedback: AppFeedback
    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.Uuid, _Mapping]] = ..., app_feedback: _Optional[_Union[AppFeedback, _Mapping]] = ...) -> None: ...

class AppFeedback(_message.Message):
    __slots__ = ("submitted_at", "qa_entries")
    SUBMITTED_AT_FIELD_NUMBER: _ClassVar[int]
    QA_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    submitted_at: _timestamp_pb2.Timestamp
    qa_entries: _containers.RepeatedCompositeFieldContainer[AppFeedbackQAEntry]
    def __init__(self, submitted_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., qa_entries: _Optional[_Iterable[_Union[AppFeedbackQAEntry, _Mapping]]] = ...) -> None: ...

class AppFeedbackQAEntry(_message.Message):
    __slots__ = ("question_key", "answer_bool", "answer_string")
    QUESTION_KEY_FIELD_NUMBER: _ClassVar[int]
    ANSWER_BOOL_FIELD_NUMBER: _ClassVar[int]
    ANSWER_STRING_FIELD_NUMBER: _ClassVar[int]
    question_key: str
    answer_bool: bool
    answer_string: str
    def __init__(self, question_key: _Optional[str] = ..., answer_bool: bool = ..., answer_string: _Optional[str] = ...) -> None: ...
