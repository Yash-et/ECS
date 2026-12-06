
from sympy import Symbol, FiniteSet

from symbolic.equations import EquationEngine

def test_solve_linear_equation():
    assert EquationEngine.solve_equation("2*x + 4 = 10", "x") == [3]


def test_solve_quadratic_equation():
    assert set(EquationEngine.solve_equation("x^2 - 5*x + 6 = 0", "x")) == {2, 3}


def test_solve_system():
    result = EquationEngine.solve_system(
        ["x + y = 5", "x - y = 1"],
        ["x", "y"],
    )
    assert result == FiniteSet((3, 2))


def test_nonlinear_system():
    result = EquationEngine.solve_nonlinear_system(
        ["x^2 - 1 = 0", "y - 2 = 0"],
        ["x", "y"],
    )
    assert result == FiniteSet((-1, 2), (1, 2))


def test_find_roots():
    result = EquationEngine.find_roots("x^2 - 4", "x")
    assert result == FiniteSet(-2, 2)
