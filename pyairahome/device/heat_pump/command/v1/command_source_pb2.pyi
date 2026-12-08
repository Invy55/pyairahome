from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class CommandSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    COMMAND_SOURCE_UNSPECIFIED: _ClassVar[CommandSource]
    COMMAND_SOURCE_APP_CONTROL: _ClassVar[CommandSource]
    COMMAND_SOURCE_SMART_CONTROL: _ClassVar[CommandSource]
    COMMAND_SOURCE_THINGS_BOARD: _ClassVar[CommandSource]
    COMMAND_SOURCE_WALL_THERMOSTAT: _ClassVar[CommandSource]
    COMMAND_SOURCE_GOVERNMENT_REGULATION: _ClassVar[CommandSource]
    COMMAND_SOURCE_DEVICE_MANAGER: _ClassVar[CommandSource]
COMMAND_SOURCE_UNSPECIFIED: CommandSource
COMMAND_SOURCE_APP_CONTROL: CommandSource
COMMAND_SOURCE_SMART_CONTROL: CommandSource
COMMAND_SOURCE_THINGS_BOARD: CommandSource
COMMAND_SOURCE_WALL_THERMOSTAT: CommandSource
COMMAND_SOURCE_GOVERNMENT_REGULATION: CommandSource
COMMAND_SOURCE_DEVICE_MANAGER: CommandSource
