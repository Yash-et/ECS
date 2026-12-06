
"""
Formatting utilities for symbolic expressions.
"""

from sympy import latex, pretty


class SymbolicFormatter:

    @staticmethod
    def format(expression) -> str:
        return pretty(expression)

    @staticmethod
    def to_latex(expression) -> str:
        return latex(expression)

    @staticmethod
    def to_string(expression) -> str:
        return str(expression)


def pretty_print(expression) -> str:
    """Return a pretty-printed symbolic expression."""
    return SymbolicFormatter.format(expression)


def latex_render(expression) -> str:
    """Return the LaTeX representation of a symbolic expression."""
    return SymbolicFormatter.to_latex(expression)
