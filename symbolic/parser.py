"""
Expression parsing utilities.
"""
from sympy.core.expr import Expr
from symbolic.safe_parser import SafeExpressionParser

class SymbolicParser:
    CONSTANTS = SafeExpressionParser.CONSTANTS

    @classmethod
    def parse(cls, expression: str) -> Expr:
        result = SafeExpressionParser.parse(expression)

        if not isinstance(result, Expr):
            raise ValueError(
                "Input must be a mathematical expression."
            )

        return result

def parse_expression(expression: str) -> Expr:
    """Convenience function for parsing symbolic expressions."""
    return SymbolicParser.parse(expression)
