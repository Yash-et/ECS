
from sympy import Symbol

from symbolic.algebra import AlgebraEngine


def test_simplify():
    assert AlgebraEngine.simplify("x + x") == 2 * Symbol("x")


def test_expand():
    assert AlgebraEngine.expand("(x + 2)^2") == Symbol("x")**2 + 4*Symbol("x") + 4


def test_factor():
    assert AlgebraEngine.factor("x^2 - 4") == (Symbol("x") - 2)*(Symbol("x") + 2)


def test_collect():
    result = AlgebraEngine.collect("x*y + x*z", "x")
    assert result == Symbol("x") * (Symbol("y") + Symbol("z"))


def test_substitute():
    assert AlgebraEngine.substitute("x^2 + 1", "x", "3") == 10


def test_combine():
    assert AlgebraEngine.combine("1/x + 1/y") == (Symbol("x") + Symbol("y")) / (Symbol("x") * Symbol("y"))


def test_cancel():
    assert AlgebraEngine.cancel("(x^2 - 1)/(x - 1)") == Symbol("x") + 1
