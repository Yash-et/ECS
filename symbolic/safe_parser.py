import ast
import io
import re
import math
import operator
import tokenize
from sympy import Mul
from sympy.printing.str import StrPrinter
from sympy.polys.polyerrors import PolynomialError
from sympy import (
    Abs,
    E,
    Float,
    I,
    Integer,
    Mod,
    Mul,
    Symbol,
    Add,
    Poly,
    ceiling,
    cos,
    cosh,
    exp,
    factorial,
    floor,
    log,
    oo,
    pi,
    sin,
    sinh,
    sqrt,
    tan,
    tanh,
    asin,
    acos,
    atan,
)

class OrderedStrPrinter(StrPrinter):

    def _print_Mul(self, expr):

        args = expr.args

        if not expr.is_commutative:
            return super()._print_Mul(expr)

        return "*".join(
            self.parenthesize(arg, expr, strict=False)
            for arg in args
        )

class SafeExpressionParser:
    MAX_LENGTH = 500
    MAX_NODES = 150
    MAX_DEPTH = 25
    MAX_POWER = 1000
    MAX_FACTORIAL = 1000

    CONSTANTS = {
        "pi": pi,
        "e": E,
        "E": E,
        "I": I,
        "oo": oo,
    }

    FUNCTIONS = {
        "sin": sin,
        "cos": cos,
        "tan": tan,
        "asin": asin,
        "acos": acos,
        "atan": atan,
        "sinh": sinh,
        "cosh": cosh,
        "tanh": tanh,
        "sqrt": sqrt,
        "log": log,
        "ln": log,
        "exp": exp,
        "abs": Abs,
        "floor": floor,
        "ceiling": ceiling,
        "factorial": factorial,
    }

    BINARY_OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: Mod,
    }

    UNARY_OPERATORS = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    @classmethod
    def parse(cls, expression: str):

        if not isinstance(expression, str):
            raise ValueError("Expression must be a string.")

        expression = expression.strip()

        if not expression:
            raise ValueError("Expression cannot be empty.")

        if len(expression) > cls.MAX_LENGTH:
            raise ValueError("Expression exceeds the allowed length.")

        expression = cls._normalize_expression(expression)

        try:
            tree = ast.parse(expression, mode="eval")

        except (
            SyntaxError,
            ValueError,
            MemoryError,
            RecursionError,
        ) as exc:
            raise ValueError(
                "Unable to parse the mathematical expression."
            ) from exc

        nodes = list(ast.walk(tree))

        if len(nodes) > cls.MAX_NODES:
            raise ValueError("Expression is too complex.")

        try:
            return cls._evaluate(tree.body, depth=0)

        except RecursionError as exc:
            raise ValueError(
                "Expression is too deeply nested."
            ) from exc

        except (OverflowError, ZeroDivisionError) as exc:
            raise ValueError(
                "Invalid mathematical operation."
            ) from exc

    @classmethod
    def _normalize_expression(cls, expression: str) -> str:
        expression = expression.replace("^", "**")
        expression = cls._convert_postfix_factorials(expression)
        return cls._insert_implicit_multiplication(expression)

    @classmethod
    def _convert_postfix_factorials(cls, expression: str) -> str:
        try:
            tokens = list(
                tokenize.generate_tokens(
                    io.StringIO(expression).readline
                )
            )
        except (tokenize.TokenError, IndentationError) as exc:
            raise ValueError("Invalid mathematical expression.") from exc

        ignored = {
            tokenize.ENCODING,
            tokenize.ENDMARKER,
            tokenize.NEWLINE,
            tokenize.NL,
            tokenize.INDENT,
            tokenize.DEDENT,
        }

        output = [
            (token.type, token.string)
            for token in tokens
            if token.type not in ignored
        ]

        index = 0

        while index < len(output):
            if output[index][1] != "!":
                index += 1
                continue

            if not output:
                raise ValueError("Invalid factorial expression.")

            end = index
            last = output[end - 1][1] if end > 0 else ""

            if end == 0:
                raise ValueError("Factorial requires an operand.")

            if last == ")":
                depth = 0
                start = None

                for position in range(end - 1, -1, -1):
                    value = output[position][1]

                    if value == ")":
                        depth += 1
                    elif value == "(":
                        depth -= 1

                        if depth == 0:
                            start = position
                            break

                if start is None:
                    raise ValueError("Invalid factorial expression.")

                if (
                    start > 0
                    and output[start - 1][0] == tokenize.NAME
                    and output[start - 1][1] in cls.FUNCTIONS
                ):
                    start -= 1

            elif output[end - 1][0] in {
                tokenize.NUMBER,
                tokenize.NAME,
            }:
                start = end - 1

            else:
                raise ValueError("Factorial requires a valid operand.")

            operand = output[start:end]

            output = (
                output[:start]
                + [
                    (tokenize.NAME, "factorial"),
                    (tokenize.OP, "("),
                ]
                + operand
                + [(tokenize.OP, ")")]
                + output[index + 1:]
            )

            index = start + len(operand) + 3

        return "".join(value for _, value in output)

    @classmethod
    def _insert_implicit_multiplication(cls, expression: str):

        try:
            tokens = list(
                tokenize.generate_tokens(
                    io.StringIO(expression).readline
                )
            )

        except (
            tokenize.TokenError,
            IndentationError,
        ) as exc:
            raise ValueError(
                "Invalid mathematical expression."
            ) from exc

        ignored = {
            tokenize.ENCODING,
            tokenize.ENDMARKER,
            tokenize.NEWLINE,
            tokenize.NL,
            tokenize.INDENT,
            tokenize.DEDENT,
        }

        meaningful = [
            token
            for token in tokens
            if token.type not in ignored
        ]

        output = []

        def ends_value(token):
            return (
                token.type in {
                    tokenize.NUMBER,
                    tokenize.NAME,
                }
                or token.string == ")"
            )

        def starts_value(token):
            return (
                token.type in {
                    tokenize.NUMBER,
                    tokenize.NAME,
                }
                or token.string == "("
            )

        for index, token in enumerate(meaningful):

            if output:

                previous = meaningful[index - 1]

                if ends_value(previous) and starts_value(token):

                    previous_is_function = (
                        previous.type == tokenize.NAME
                        and previous.string in cls.FUNCTIONS
                        and token.string == "("
                    )

                    if not previous_is_function:
                        output.append("*")

            output.append(token.string)

        return "".join(output)

    @classmethod
    def _evaluate(cls, node, depth: int):

        if depth > cls.MAX_DEPTH:
            raise ValueError(
                "Expression nesting limit exceeded."
            )
        # Numeric literals
        if isinstance(node, ast.Constant):
            return cls._number(node.value)

        # Variables and constants
        if isinstance(node, ast.Name):

            if node.id.startswith("_"):
                raise ValueError("Unsupported identifier.")

            if node.id in cls.CONSTANTS:
                return cls.CONSTANTS[node.id]

            return Symbol(node.id)

        # Binary operations
        if isinstance(node, ast.BinOp):

            operation = cls.BINARY_OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError(
                    "Unsupported mathematical operator."
                )

            left = cls._evaluate(node.left, depth + 1)
            right = cls._evaluate(node.right, depth + 1)
            if isinstance(node.op, ast.Pow):
                cls._validate_power(right)

            #result = operation(left, right)

            # Expand products of linear expressions.
            if isinstance(node.op, ast.Mult):

                if left.is_Add and right.is_Add:

                    try:
                        left_poly = Poly(left)
                        right_poly = Poly(right)

                        left_degree = left_poly.total_degree()
                        right_degree = right_poly.total_degree()
                        if left_degree <= 1 and right_degree <= 1:
                            return (left * right).expand()
                        return Mul(
                            left,
                            right,
                            evaluate=False
                        )

                    except (TypeError, ValueError, PolynomialError):
                        pass
                if left.is_number or right.is_number:
                    return (left * right).expand()
                return left * right
            
            result = operation(left, right)
            return result

        # Unary operations
        if isinstance(node, ast.UnaryOp):

            operation = cls.UNARY_OPERATORS.get(type(node.op))

            if operation is None:
                raise ValueError(
                    "Unsupported unary operator."
                )

            operand = cls._evaluate(
                node.operand,
                depth + 1,
            )

            return operation(operand)

        # Function calls
        if isinstance(node, ast.Call):

            if not isinstance(node.func, ast.Name):
                raise ValueError(
                    "Unsupported function call."
                )

            function = cls.FUNCTIONS.get(node.func.id)

            if function is None:
                raise ValueError(
                    f"Unsupported function: {node.func.id}"
                )

            if node.keywords:
                raise ValueError(
                    "Keyword arguments are not supported."
                )

            if node.func.id == "log":

                if len(node.args) not in {1, 2}:
                    raise ValueError(
                        "log() requires one or two arguments."
                    )

            elif len(node.args) != 1:
                raise ValueError(
                    f"{node.func.id}() requires exactly one argument."
                )

            arguments = [
                cls._evaluate(argument, depth + 1)
                for argument in node.args
            ]

            if node.func.id == "factorial":
                cls._validate_factorial(arguments[0])

            return function(*arguments)

        raise ValueError(
            "Unsupported mathematical expression."
        )

    @staticmethod
    def _number(value):

        if isinstance(value, bool):
            raise ValueError(
                "Unsupported numeric literal."
            )

        if isinstance(value, int):

            if len(str(abs(value))) > 64:
                raise ValueError(
                    "Numeric literal is too long."
                )

            return Integer(value)

        if isinstance(value, float):

            if not math.isfinite(value):
                raise ValueError(
                    "Numeric literal must be finite."
                )

            return Float(value)

        raise ValueError(
            "Unsupported numeric literal."
        )

    @classmethod
    def _validate_power(cls, exponent):

        if exponent.is_number:

            if exponent.is_real is not True:
                raise ValueError(
                    "Complex numeric exponents are not supported."
                )

            if exponent.is_finite is not True:
                raise ValueError(
                    "Exponent must be finite."
                )

            if abs(float(exponent)) > cls.MAX_POWER:
                raise ValueError(
                    "Exponent exceeds the allowed limit."
                )

    @classmethod
    def _validate_factorial(cls, value):

        if value.is_number:

            if value.is_integer is not True:
                raise ValueError(
                    "Factorial requires an integer argument."
                )

            if value.is_negative is True:
                raise ValueError(
                    "Factorial requires a non-negative argument."
                )

            if int(value) > cls.MAX_FACTORIAL:
                raise ValueError(
                    "Factorial argument exceeds the allowed limit."
                )
