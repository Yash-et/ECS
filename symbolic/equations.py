
from sympy import Eq, solve, solveset, linsolve, nonlinsolve, S

from symbolic.parser import SymbolicParser


class EquationEngine:

    @staticmethod
    def solve_equation(
        equation: str,
        variable: str,
        domain=S.Complexes,
    ):
        if "=" not in equation:
            raise ValueError("Equation must contain '='.")

        left, right = equation.split("=", 1)

        lhs = SymbolicParser.parse(left)
        rhs = SymbolicParser.parse(right)
        symbol = SymbolicParser.parse(variable)

        if not symbol.is_Symbol:
            raise ValueError("Solving variable must be a valid symbol.")

        return solve(lhs - rhs, symbol, domain=domain)

    @staticmethod
    def solve_system(equations: list[str], variables: list[str]):
        if not equations or not variables:
            raise ValueError("Equations and variables cannot be empty.")

        symbols = [SymbolicParser.parse(v) for v in variables]

        if not all(symbol.is_Symbol for symbol in symbols):
            raise ValueError("All variables must be valid symbols.")

        expressions = []

        for equation in equations:
            if "=" in equation:
                left, right = equation.split("=", 1)
                expressions.append(
                    SymbolicParser.parse(left) -
                    SymbolicParser.parse(right)
                )
            else:
                expressions.append(SymbolicParser.parse(equation))

        return linsolve(expressions, symbols)

    @staticmethod
    def solve_nonlinear_system(
        equations: list[str],
        variables: list[str],
    ):
        if not equations or not variables:
            raise ValueError("Equations and variables cannot be empty.")

        symbols = [SymbolicParser.parse(v) for v in variables]

        if not all(symbol.is_Symbol for symbol in symbols):
            raise ValueError("All variables must be valid symbols.")

        expressions = []

        for equation in equations:
            if "=" in equation:
                left, right = equation.split("=", 1)
                expressions.append(
                    SymbolicParser.parse(left) -
                    SymbolicParser.parse(right)
                )
            else:
                expressions.append(SymbolicParser.parse(equation))

        return nonlinsolve(expressions, symbols)

    @staticmethod
    def find_roots(expression: str, variable: str):
        expr = SymbolicParser.parse(expression)
        symbol = SymbolicParser.parse(variable)

        if not symbol.is_Symbol:
            raise ValueError("Root variable must be a valid symbol.")

        return solveset(expr, symbol, domain=S.Complexes)
