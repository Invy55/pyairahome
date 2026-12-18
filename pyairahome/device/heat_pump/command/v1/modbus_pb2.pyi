from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ModbusRegisterType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODBUS_REGISTER_TYPE_UNSPECIFIED: _ClassVar[ModbusRegisterType]
    MODBUS_REGISTER_TYPE_COIL: _ClassVar[ModbusRegisterType]
    MODBUS_REGISTER_TYPE_BYTE: _ClassVar[ModbusRegisterType]
    MODBUS_REGISTER_TYPE_SIGNED_BYTE: _ClassVar[ModbusRegisterType]
    MODBUS_REGISTER_TYPE_WORD: _ClassVar[ModbusRegisterType]
    MODBUS_REGISTER_TYPE_SIGNED_WORD: _ClassVar[ModbusRegisterType]
    MODBUS_REGISTER_TYPE_LONG: _ClassVar[ModbusRegisterType]
    MODBUS_REGISTER_TYPE_SIGNED_LONG: _ClassVar[ModbusRegisterType]

class ModbusFunction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODBUS_FUNCTION_UNSPECIFIED: _ClassVar[ModbusFunction]
    MODBUS_FUNCTION_READ_COIL: _ClassVar[ModbusFunction]
    MODBUS_FUNCTION_READ_HOLDING: _ClassVar[ModbusFunction]
    MODBUS_FUNCTION_READ_INPUT: _ClassVar[ModbusFunction]
    MODBUS_FUNCTION_WRITE_COIL: _ClassVar[ModbusFunction]
    MODBUS_FUNCTION_WRITE_HOLDING: _ClassVar[ModbusFunction]

class ModbusUnit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODBUS_UNIT_UNSPECIFIED: _ClassVar[ModbusUnit]
    MODBUS_UNIT_CAREL: _ClassVar[ModbusUnit]
    MODBUS_UNIT_CM: _ClassVar[ModbusUnit]
    MODBUS_UNIT_CCV: _ClassVar[ModbusUnit]
    MODBUS_UNIT_OUTDOOR: _ClassVar[ModbusUnit]
MODBUS_REGISTER_TYPE_UNSPECIFIED: ModbusRegisterType
MODBUS_REGISTER_TYPE_COIL: ModbusRegisterType
MODBUS_REGISTER_TYPE_BYTE: ModbusRegisterType
MODBUS_REGISTER_TYPE_SIGNED_BYTE: ModbusRegisterType
MODBUS_REGISTER_TYPE_WORD: ModbusRegisterType
MODBUS_REGISTER_TYPE_SIGNED_WORD: ModbusRegisterType
MODBUS_REGISTER_TYPE_LONG: ModbusRegisterType
MODBUS_REGISTER_TYPE_SIGNED_LONG: ModbusRegisterType
MODBUS_FUNCTION_UNSPECIFIED: ModbusFunction
MODBUS_FUNCTION_READ_COIL: ModbusFunction
MODBUS_FUNCTION_READ_HOLDING: ModbusFunction
MODBUS_FUNCTION_READ_INPUT: ModbusFunction
MODBUS_FUNCTION_WRITE_COIL: ModbusFunction
MODBUS_FUNCTION_WRITE_HOLDING: ModbusFunction
MODBUS_UNIT_UNSPECIFIED: ModbusUnit
MODBUS_UNIT_CAREL: ModbusUnit
MODBUS_UNIT_CM: ModbusUnit
MODBUS_UNIT_CCV: ModbusUnit
MODBUS_UNIT_OUTDOOR: ModbusUnit

class ModbusResponse(_message.Message):
    __slots__ = ("data",)
    DATA_FIELD_NUMBER: _ClassVar[int]
    data: ModbusRegisterData
    def __init__(self, data: _Optional[_Union[ModbusRegisterData, _Mapping]] = ...) -> None: ...

class ModbusRegisterData(_message.Message):
    __slots__ = ("coil", "byte", "signed_byte", "word", "signed_word", "long", "signed_long")
    COIL_FIELD_NUMBER: _ClassVar[int]
    BYTE_FIELD_NUMBER: _ClassVar[int]
    SIGNED_BYTE_FIELD_NUMBER: _ClassVar[int]
    WORD_FIELD_NUMBER: _ClassVar[int]
    SIGNED_WORD_FIELD_NUMBER: _ClassVar[int]
    LONG_FIELD_NUMBER: _ClassVar[int]
    SIGNED_LONG_FIELD_NUMBER: _ClassVar[int]
    coil: bool
    byte: int
    signed_byte: int
    word: int
    signed_word: int
    long: int
    signed_long: int
    def __init__(self, coil: bool = ..., byte: _Optional[int] = ..., signed_byte: _Optional[int] = ..., word: _Optional[int] = ..., signed_word: _Optional[int] = ..., long: _Optional[int] = ..., signed_long: _Optional[int] = ...) -> None: ...

class ModbusRequest(_message.Message):
    __slots__ = ("unit", "function", "address", "data", "return_type")
    UNIT_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    RETURN_TYPE_FIELD_NUMBER: _ClassVar[int]
    unit: ModbusUnit
    function: ModbusFunction
    address: int
    data: ModbusRegisterData
    return_type: ModbusRegisterType
    def __init__(self, unit: _Optional[_Union[ModbusUnit, str]] = ..., function: _Optional[_Union[ModbusFunction, str]] = ..., address: _Optional[int] = ..., data: _Optional[_Union[ModbusRegisterData, _Mapping]] = ..., return_type: _Optional[_Union[ModbusRegisterType, str]] = ...) -> None: ...
