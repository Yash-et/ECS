from unittest import result
from sympy import simplify, expand, factor, collect, together, cancel
from symbolic.parser import SymbolicParser
import sympy as sp
class AlgebraEngine:

    @staticmethod
    def simplify(expression: str):
        expr = SymbolicParser.parse(expression)
        result = simplify(expr)
        return factor(result)
        #result = sp.factor(sp.simplify(expr))
        #return simplify(expr)

    @staticmethod
    def expand(expression: str):
        expr = SymbolicParser.parse(expression)
        return expand(expr)

    @staticmethod
    def factor(expression: str):
        expr = SymbolicParser.parse(expression)
        return factor(expr)

    @staticmethod
    def collect(expression: str, variable: str):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)

        if not symbol.is_Symbol:
            raise ValueError("Collection variable must be a valid symbol.")

        return collect(expr, symbol)

    @staticmethod
    def substitute(expression: str, variable: str, value: str):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)
        replacement = SymbolicParser.parse(value)

        if not symbol.is_Symbol:
            raise ValueError("Substitution variable must be a valid symbol.")

        return expr.subs(symbol, replacement)

    @staticmethod
    def combine(expression: str):
        expr = SymbolicParser.parse(expression)
        return together(expr)

    @staticmethod
    def cancel(expression: str):
        expr = SymbolicParser.parse(expression)
        return cancel(expr)
