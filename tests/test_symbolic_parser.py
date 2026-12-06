import pytest
from sympy import Symbol, pi

from symbolic.parser import SymbolicParser


def test_parse_arithmetic():
    assert SymbolicParser.parse("2 + 3") == 5


def test_parse_power():
    assert SymbolicParser.parse("x^2") == Symbol("x") ** 2


def test_parse_implicit_multiplication():
    assert SymbolicParser.parse("2x") == 2 * Symbol("x")


def test_parse_constant():
    assert SymbolicParser.parse("2*pi") == 2 * pi


def test_empty_expression():
    with pytest.raises(ValueError):
        SymbolicParser.parse("")


def test_reject_oversized_expression():
    with pytest.raises(ValueError):
        SymbolicParser.parse("x" * 501)