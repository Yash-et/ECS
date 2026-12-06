from sympy import Symbol

from symbolic.formatter import SymbolicFormatter


def test_string_format():
    assert SymbolicFormatter.to_string(Symbol("x") ** 2) == "x**2"


def test_latex_format():
    assert SymbolicFormatter.to_latex(Symbol("x") ** 2) == "x^{2}"


def test_pretty_format():
    assert "x" in SymbolicFormatter.format(Symbol("x") ** 2)