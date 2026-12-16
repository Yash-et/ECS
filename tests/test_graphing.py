import numpy as np
import pytest
from graphing.engine import GraphingEngine

def test_linear_function():
    x, y = GraphingEngine.generate_plot_data("2*x + 1")

    assert len(x) == 1000
    assert len(y) == 1000
    assert np.allclose(y, 2 * x + 1)

def test_quadratic_function():
    x, y = GraphingEngine.generate_plot_data("x**2")

    assert np.allclose(y, x**2)

def test_trigonometric_function():
    x, y = GraphingEngine.generate_plot_data("sin(x)")

    assert np.allclose(y, np.sin(x))

def test_multiple_operations():
    x, y = GraphingEngine.generate_plot_data("sin(x) + x**2")

    assert np.allclose(y, np.sin(x) + x**2)

def test_custom_range():
    x, y = GraphingEngine.generate_plot_data(
        "x", x_min=-5, x_max=5, points=500
    )

    assert len(x) == 500
    assert x[0] == -5
    assert x[-1] == 5
    assert np.allclose(y, x)


@pytest.mark.parametrize(
    "expression",
    ["", " ", "__import__('os')", "x.__class__", "eval('1+1')"],
)
def test_invalid_expressions(expression):
    with pytest.raises(ValueError):
        GraphingEngine.generate_plot_data(expression)


def test_undefined_variable_rejected():
    with pytest.raises(ValueError, match="Only the variable x"):
        GraphingEngine.generate_plot_data("x + y")


def test_invalid_range_rejected():
    with pytest.raises(ValueError, match="Minimum x"):
        GraphingEngine.generate_plot_data("x", x_min=10, x_max=-10)


def test_equal_range_rejected():
    with pytest.raises(ValueError):
        GraphingEngine.generate_plot_data("x", x_min=5, x_max=5)


@pytest.mark.parametrize("points", [99, 5001, 0, -10])
def test_invalid_point_count(points):
    with pytest.raises(ValueError):
        GraphingEngine.generate_plot_data("x", points=points)


def test_non_integer_point_count_rejected():
    with pytest.raises(ValueError):
        GraphingEngine.generate_plot_data("x", points=500.5)


def test_discontinuous_function():
    x, y = GraphingEngine.generate_plot_data(
        "1/x",
        points=1001,
    )

    assert np.isnan(y).any()
    assert np.isfinite(y).any()

def test_non_real_expression_rejected():
    with pytest.raises(
        ValueError,
        match="Complex-valued expressions",
    ):
        GraphingEngine.generate_plot_data("1/0")


def test_sqrt_domain_handling():
    x, y = GraphingEngine.generate_plot_data("sqrt(x)")

    assert np.isnan(y[x < 0]).all()
    assert np.isfinite(y[x >= 0]).all()
