from symbolic.formatter import (
    latex_render,
    pretty_print,
)
from symbolic.parser import parse_expression

def test_pretty_output():
    expr = parse_expression("x**2 + 2*x + 1")
    text = pretty_print(expr)
    assert isinstance(text, str)
    assert len(text) > 0


def test_latex_output():
    expr = parse_expression("x**2")
    text = latex_render(expr)
    assert text == "x^{2}"