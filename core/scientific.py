"""
Scientific expression evaluator.
"""

from __future__ import annotations
from sympy import (
    E,
    pi,
    sin,
    cos,
    tan,
    sqrt,
    log,
    exp,
    factorial,
)
from core.parser import ExpressionParser
from symbolic.safe_parser import SafeExpressionParser

class ScientificEngine:
    """
    Scientific calculator engine using safe AST-based parsing.
    """

    LOCAL_DICT = {
        "pi": pi,
        "e": E,
        "sin": sin,
        "cos": cos,
        "tan": tan,
        "sqrt": sqrt,
        "log": log,
        "ln": log,
        "exp": exp,
        "factorial": factorial,
    }

    @classmethod
    def evaluate(cls, expression: str):
        """
        Evaluate a mathematical expression.
        """

        expression = ExpressionParser.preprocess(expression)

        try:
            expr = SafeExpressionParser.parse(expression)

        except Exception as exc:
            raise ValueError(f"Invalid expression: {exc}") from exc
        
        if expr.free_symbols:
            variables = ", ".join(
                sorted(str(symbol) for symbol in expr.free_symbols)
            )
            raise ValueError(
                f"Cannot evaluate expression numerically: "
                f"undefined variable(s): {variables}"
            )

        if expr.is_Integer:
            return int(expr)

        if expr.is_Rational:
            return float(expr)

        return float(expr.evalf())
