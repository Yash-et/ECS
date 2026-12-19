import pytest
from assistant.math_router import DeterministicMathRouter

@pytest.fixture
def router():
    return DeterministicMathRouter()

@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("simplify x^2 + 2*x + 1", "(x + 1)**2"),
        ("expand (x + 1)^2", "x**2 + 2*x + 1"),
        ("factor x^2 - 1", "(x - 1)*(x + 1)"),
    ],
)
def test_algebra_operations(router, message, expected):
    result = router.route(message)

    assert "Deterministic result (SymPy)" in result
    assert expected in result


def test_differentiate(router):
    result = router.route("differentiate x^3 with respect to x")

    assert "`3*x**2`" in result


def test_integrate(router):
    result = router.route("integrate x^2 with respect to x")

    assert "x**3/3" in result


def test_definite_integral(router):
    result = router.route("integrate x from 0 to 2")

    assert "`2`" in result


def test_limit(router):
    result = router.route("limit sin(x)/x as x approaches 0")

    assert "`1`" in result


def test_taylor_series(router):
    result = router.route("taylor series of exp(x) about 0 to order 4")

    assert "x**3/6" in result
    assert "x**2/2" in result


def test_solve_equation(router):
    result = router.route("solve x^2 - 4 = 0 for x")

    assert "-2" in result
    assert "2" in result


def test_find_roots(router):
    result = router.route("find roots of x^2 - 4")

    assert "-2" in result
    assert "2" in result


def test_invalid_recognized_expression_does_not_fall_back(router):
    result = router.route("simplify __import__('os')")

    assert "Deterministic calculation error" in result


def test_incomplete_math_command_returns_guidance(router):
    result = router.route("differentiate")

    assert "Mathematical request not understood" in result


def test_ordinary_message_is_not_routed(router):
    assert router.route("Explain Newton's second law") is None


def test_general_math_question_is_not_routed(router):
    assert router.route("Why is the derivative useful in physics?") is None

@pytest.mark.parametrize(
    "message",
    [
        "simplify __import__('os')",
        "expand open('test.txt')",
        "factor x.__class__",
        "simplify eval('1+1')",
        "differentiate sin.__call__(x)",
        "simplify x^1001",
        "factor " + ("x+" * 260) + "1",
    ],
)
def test_unsafe_or_excessive_expressions_are_rejected(router, message):
    result = router.route(message)

    assert "Deterministic calculation error" in result
    assert "Deterministic result (SymPy)" not in result

def test_safe_parser_accepts_implicit_multiplication(router):
    result = router.route("simplify 2x + 3x")

    assert "Deterministic result (SymPy)" in result
    assert "`5*x`" in result

def test_safe_parser_accepts_supported_functions(router):
    result = router.route("differentiate sin(x)")

    assert "Deterministic result (SymPy)" in result
    assert "`cos(x)`" in result
