"""
Expression parsing utilities.
"""

from sympy import E, I, oo, pi, sympify
from sympy.core.expr import Expr
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


class SymbolicParser:
    TRANSFORMATIONS = standard_transformations + (
        convert_xor,
        implicit_multiplication_application,
    )

    CONSTANTS = {
        "pi": pi,
        "e": E,
        "I": I,
        "oo": oo,
    }

    @classmethod
    def parse(cls, expression: str) -> Expr:
        if not isinstance(expression, str) or not expression.strip():
            raise ValueError("Expression cannot be empty.")

        if len(expression) > 500:
            raise ValueError("Expression exceeds the 500-character limit.")

        if "__" in expression:
            raise ValueError("Invalid expression.")

        try:
            result = parse_expr(
                expression.strip(),
                transformations=cls.TRANSFORMATIONS,
                local_dict=cls.CONSTANTS.copy(),
                evaluate=True,
            )
        except Exception as exc:
            raise ValueError("Unable to parse the mathematical expression.") from exc

        if not isinstance(result, Expr):
            raise ValueError("Input must be a mathematical expression.")

        return result
    
def parse_expression(expression: str) -> Expr:
    """
    Convenience function for parsing symbolic expressions.
    """
    return SymbolicParser.parse(expression)