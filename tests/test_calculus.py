
from sympy import Symbol, sin, cos

from symbolic.calculus import CalculusEngine


def test_differentiate():
    assert CalculusEngine.differentiate("x^3", "x") == 3 * Symbol("x")**2


def test_higher_order_derivative():
    assert CalculusEngine.differentiate("x^3", "x", 2) == 6 * Symbol("x")


def test_integrate():
    assert CalculusEngine.integrate("x^2", "x") == Symbol("x")**3 / 3


def test_definite_integral():
    assert CalculusEngine.definite_integral("x^2", "x", "0", "3") == 9


def test_limit():
    assert CalculusEngine.calculate_limit("sin(x)/x", "x", "0") == 1


def test_taylor_series():
    assert CalculusEngine.taylor_series("sin(x)", "x", "0", 4) == Symbol("x") - Symbol("x")**3 / 6
