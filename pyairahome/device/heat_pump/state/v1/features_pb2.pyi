from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Feature(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FEATURE_UNSPECIFIED: _ClassVar[Feature]
    FEATURE_LEGIONELLA: _ClassVar[Feature]
    FEATURE_HEATING: _ClassVar[Feature]
    FEATURE_SCHEDULER: _ClassVar[Feature]
    FEATURE_STATE_REPORTING: _ClassVar[Feature]

class FeatureVersion(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FEATURE_VERSION_UNSPECIFIED: _ClassVar[FeatureVersion]
    FEATURE_VERSION_1: _ClassVar[FeatureVersion]
    FEATURE_VERSION_2: _ClassVar[FeatureVersion]
    FEATURE_VERSION_3: _ClassVar[FeatureVersion]
    FEATURE_VERSION_4: _ClassVar[FeatureVersion]
    FEATURE_VERSION_5: _ClassVar[FeatureVersion]
    FEATURE_VERSION_6: _ClassVar[FeatureVersion]
FEATURE_UNSPECIFIED: Feature
FEATURE_LEGIONELLA: Feature
FEATURE_HEATING: Feature
FEATURE_SCHEDULER: Feature
FEATURE_STATE_REPORTING: Feature
FEATURE_VERSION_UNSPECIFIED: FeatureVersion
FEATURE_VERSION_1: FeatureVersion
FEATURE_VERSION_2: FeatureVersion
FEATURE_VERSION_3: FeatureVersion
FEATURE_VERSION_4: FeatureVersion
FEATURE_VERSION_5: FeatureVersion
FEATURE_VERSION_6: FeatureVersion

class Features(_message.Message):
    __slots__ = ("feature_versions",)
    FEATURE_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    feature_versions: _containers.RepeatedCompositeFieldContainer[FeatureVersions]
    def __init__(self, feature_versions: _Optional[_Iterable[_Union[FeatureVersions, _Mapping]]] = ...) -> None: ...

class FeatureVersions(_message.Message):
    __slots__ = ("feature", "supported_versions")
    FEATURE_FIELD_NUMBER: _ClassVar[int]
    SUPPORTED_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    feature: Feature
    supported_versions: _containers.RepeatedScalarFieldContainer[FeatureVersion]
    def __init__(self, feature: _Optional[_Union[Feature, str]] = ..., supported_versions: _Optional[_Iterable[_Union[FeatureVersion, str]]] = ...) -> None: ...
