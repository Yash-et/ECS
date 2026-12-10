import pytest
from programmer.engine import ProgrammerEngine

# BASE CONVERSION

def test_binary_to_decimal():
    assert ProgrammerEngine.convert_base("1010", 2, 10) == "10"

def test_decimal_to_binary():
    assert ProgrammerEngine.convert_base("25", 10, 2) == "11001"

def test_decimal_to_hexadecimal():
    assert ProgrammerEngine.convert_base("255", 10, 16) == "FF"

def test_hexadecimal_to_octal():
    assert ProgrammerEngine.convert_base("FF", 16, 8) == "377"

def test_negative_base_conversion():
    assert ProgrammerEngine.convert_base("-10", 10, 2) == "-1010"

def test_zero_conversion():
    assert ProgrammerEngine.convert_base("0", 10, 16) == "0"

def test_convert_all_bases():
    result = ProgrammerEngine.convert_all_bases("255", 10)

    assert result == {
        "binary": "11111111",
        "octal": "377",
        "decimal": "255",
        "hexadecimal": "FF",
    }

@pytest.mark.parametrize(
    "value,source,target",
    [
        ("102", 2, 10),
        ("89", 8, 10),
        ("1G", 16, 10),
        ("10", 3, 10),
        ("", 10, 2),
    ],
)
def test_invalid_base_conversion(value, source, target):
    with pytest.raises(ValueError):
        ProgrammerEngine.convert_base(value, source, target)

# BITWISE OPERATIONS

def test_bitwise_and():
    result = ProgrammerEngine.bitwise("AND", 12, 10, 8)
    assert result["result"] == 8

def test_bitwise_or():
    result = ProgrammerEngine.bitwise("OR", 12, 10, 8)
    assert result["result"] == 14

def test_bitwise_xor():
    result = ProgrammerEngine.bitwise("XOR", 12, 10, 8)
    assert result["result"] == 6

def test_bitwise_not():
    result = ProgrammerEngine.bitwise("NOT", 0, width=8)
    assert result["result"] == 255
    assert result["binary"] == "11111111"

def test_left_shift():
    result = ProgrammerEngine.bitwise("LEFT SHIFT", 5, 2, 8)
    assert result["result"] == 20

def test_right_shift():
    result = ProgrammerEngine.bitwise("RIGHT SHIFT", 20, 2, 8)
    assert result["result"] == 5

def test_bitwise_negative_operand():
    result = ProgrammerEngine.bitwise("AND", -1, 15, 8)
    assert result["result"] == 15

def test_bitwise_signed_representation():
    result = ProgrammerEngine.bitwise("NOT", 0, width=8)
    assert result["decimal_signed"] == -1

@pytest.mark.parametrize(
    "operation,a,b,width",
    [
        ("INVALID", 10, 5, 8),
        ("AND", 10, None, 8),
        ("LEFT SHIFT", 10, -1, 8),
        ("LEFT SHIFT", 10, 8, 8),
        ("AND", 300, 5, 8),
        ("AND", 10, 5, 7),
    ],
)
def test_invalid_bitwise_operations(operation, a, b, width):
    with pytest.raises(ValueError):
        ProgrammerEngine.bitwise(operation, a, b, width)

# IEEE-754 REPRESENTATION

def test_ieee754_single_precision():
    result = ProgrammerEngine.ieee754(1.0, 32)

    assert len(result["binary"]) == 32
    assert result["sign"] == "0"
    assert result["exponent"] == "01111111"
    assert result["mantissa"] == "0" * 23

def test_ieee754_double_precision():
    result = ProgrammerEngine.ieee754(1.0, 64)

    assert len(result["binary"]) == 64
    assert result["sign"] == "0"
    assert result["exponent"] == "01111111111"
    assert result["mantissa"] == "0" * 52

def test_ieee754_negative_value():
    result = ProgrammerEngine.ieee754(-1.0, 32)
    assert result["sign"] == "1"

def test_ieee754_zero():
    result = ProgrammerEngine.ieee754(0.0, 32)
    assert result["binary"] == "0" * 32

@pytest.mark.parametrize(
    "value,precision",
    [
        (float("inf"), 32),
        (float("nan"), 32),
        ("invalid", 32),
        (1.0, 16),
        (1e100, 32),
    ],
)
def test_invalid_ieee754_inputs(value, precision):
    with pytest.raises(ValueError):
        ProgrammerEngine.ieee754(value, precision)

# INPUT VALIDATION

@pytest.mark.parametrize(
    "value",
    [
        "abc",
        10.5,
        float("inf"),
        None,
        True,
    ],
)
def test_invalid_integer_input(value):
    with pytest.raises(ValueError):
        ProgrammerEngine._validate_integer(value)

def test_invalid_bitwise_operand_type():
    with pytest.raises(ValueError):
        ProgrammerEngine.bitwise("AND", "abc", 5, 8)
