import pytest
from sympy import E, pi, sin, sqrt
from symbolic.safe_parser import SafeExpressionParser
from sympy import Symbol
from sympy import sympify
from core.scientific import ScientificEngine
@pytest.mark.parametrize(
    "expression",
    [
        "3*x + 5",
        "x**2 - 5*x + 6",
        "sin(x) + cos(x)",
        "sqrt(x**2 + 1)",
        "(x + 3)*(x - 4)",
        "pi*x + E",
        "2^3",
        "-5*x",
        "log(x)",
        "factorial(5)",
    ],
)
def test_valid_expressions(expression):
    result = SafeExpressionParser.parse(expression)

    assert result is not None


@pytest.mark.parametrize(
    "expression",
    [
        "__import__('os')",
        "open('test.txt')",
        "x.__class__",
        "x[0]",
        "lambda x: x",
        "x.y",
        "eval('1+1')",
        "sin.__call__(x)",
        "sin(x, y)",
        "x ** 1001",
        "factorial(1001)",
    ],
)
def test_unsafe_expressions_are_rejected_basic(expression):
    with pytest.raises(ValueError):
        SafeExpressionParser.parse(expression)


def test_parse_constants():
    assert SafeExpressionParser.parse("pi") == pi
    assert SafeExpressionParser.parse("E") == E


def test_parse_trigonometric_expression():
    result = SafeExpressionParser.parse("sin(x)")

    assert result == sin(SafeExpressionParser.parse("x"))


def test_parse_square_root():
    result = SafeExpressionParser.parse("sqrt(9)")

    assert result == 3


def test_empty_expression():
    with pytest.raises(ValueError):
        SafeExpressionParser.parse("")


def test_non_string_expression():
    with pytest.raises(ValueError):
        SafeExpressionParser.parse(123)


def test_expression_length_limit():
    expression = "1+" * 251

    with pytest.raises(ValueError):
        SafeExpressionParser.parse(expression)

@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("3x", 3 * Symbol("x")),
        ("2(x + 1)", 2 * (Symbol("x") + 1)),
        ("(x + 1)(x - 1)", Symbol("x") ** 2 - 1),
        ("(x + 1)y", (Symbol("x") + 1) * Symbol("y")),
        ("2sin(x)", 2 * __import__("sympy").sin(Symbol("x"))),
        ("xy", Symbol("xy")),
    ],
)
def test_implicit_multiplication(expression, expected):
    assert SafeExpressionParser.parse(expression) == expected


def test_function_call_is_not_split():
    assert str(SafeExpressionParser.parse("sin(x)")) == "sin(x)"


def test_number_followed_by_function():
    assert str(SafeExpressionParser.parse("2cos(x)")) == "2*cos(x)"

@pytest.mark.parametrize(
    "expression",
    [
        "__import__('os')",
        "x.__class__",
        "open('file.txt')",
        "eval('1+1')",
        "sin.__call__(x)",
    ],
)
def test_unsafe_expressions_are_rejected_extended(expression):
    with pytest.raises(ValueError):
        SafeExpressionParser.parse(expression)

@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("(x^2 + 1)(x - 1)", "(x**2 + 1)*(x - 1)"),
        ("3(x + 2)", "3*x + 6"),
        ("2sin(x)", "2*sin(x)"),
        ("(x + 1)(x + 2)", "x**2 + 3*x + 2"),
        ("xy", "xy"),
    ],
)
def test_implicit_multiplication_extended(expression, expected):
    result = SafeExpressionParser.parse(expression)
    assert result.equals(sympify(expected))
    #assert str(result) == expected
    
def test_postfix_factorial():
    assert SafeExpressionParser.parse("5!") == 120

def test_parenthesized_factorial():
    assert SafeExpressionParser.parse("(3+2)!") == 120

def test_factorial_function_still_works():
    assert SafeExpressionParser.parse("factorial(5)") == 120
    
def test_undefined_variable():
    with pytest.raises(ValueError, match="undefined variable"):
        ScientificEngine.evaluate("3x")
        
def test_postfix_factorial():
    assert SafeExpressionParser.parse("5!") == 120

def test_parenthesized_factorial():
    assert SafeExpressionParser.parse("(3+2)!") == 120

def test_nested_parenthesized_factorial():
    assert SafeExpressionParser.parse("(2+(3*2))!") == 40320

def test_function_expression_factorial():
    assert SafeExpressionParser.parse("factorial(3)!") == 720
    