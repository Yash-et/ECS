
from sympy import (
    diff,
    integrate,
    limit,
    series,
    oo,
    sympify,
)

from symbolic.parser import SymbolicParser

class CalculusEngine:

    @staticmethod
    def differentiate(expression: str, variable: str, order: int = 1):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)

        if not symbol.is_Symbol:
            raise ValueError("Differentiation variable must be a valid symbol.")

        if not isinstance(order, int) or order < 1 or order > 10:
            raise ValueError("Differentiation order must be between 1 and 10.")

        return diff(expr, symbol, order)

    @staticmethod
    def integrate(expression: str, variable: str):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)

        if not symbol.is_Symbol:
            raise ValueError("Integration variable must be a valid symbol.")

        return integrate(expr, symbol)

    @staticmethod
    def definite_integral(
        expression: str,
        variable: str,
        lower: str,
        upper: str,
    ):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)
        lower_bound = SymbolicParser.parse(lower)
        upper_bound = SymbolicParser.parse(upper)

        if not symbol.is_Symbol:
            raise ValueError("Integration variable must be a valid symbol.")

        return integrate(expr, (symbol, lower_bound, upper_bound))

    @staticmethod
    def calculate_limit(
        expression: str,
        variable: str,
        point: str,
        direction: str = "+-",
    ):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)
        target = SymbolicParser.parse(point)

        if not symbol.is_Symbol:
            raise ValueError("Limit variable must be a valid symbol.")

        if direction not in ("+", "-", "+-"):
            raise ValueError("Direction must be '+', '-' or '+-'.")

        return limit(expr, symbol, target, dir=direction)

    @staticmethod
    def taylor_series(
        expression: str,
        variable: str,
        point: str = "0",
        order: int = 6,
    ):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)
        expansion_point = SymbolicParser.parse(point)

        if not symbol.is_Symbol:
            raise ValueError("Series variable must be a valid symbol.")

        if not isinstance(order, int) or order < 1 or order > 20:
            raise ValueError("Series order must be between 1 and 20.")

        return series(expr, symbol, expansion_point, order).removeO()
