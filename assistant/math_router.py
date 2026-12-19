import re
from symbolic.algebra import AlgebraEngine
from symbolic.calculus import CalculusEngine
from symbolic.equations import EquationEngine

class DeterministicMathRouter:
    """Routes explicitly recognized math commands to ECS symbolic engines."""

    RESULT_PREFIX = "**Deterministic result (SymPy):**"

    @staticmethod
    def _format_result(result) -> str:
        return f"{DeterministicMathRouter.RESULT_PREFIX}\n\n`{result}`"

    @staticmethod
    def _clean_expression(expression: str) -> str:
        return expression.strip().rstrip("?").strip()

    def _execute(self, operation):
        try:
            return self._format_result(operation())
        except Exception as exc:
            return (
                "**Deterministic calculation error:**\n\n"
                f"{str(exc) or 'Unable to evaluate this expression.'}"
            )

    def route(self, message: str) -> str | None:
        text = message.strip()
        lowered = text.lower()

        # Definite integration
        match = re.fullmatch(
            r"integrate\s+(.+?)\s+from\s+(.+?)\s+to\s+(.+?)"
            r"(?:\s+(?:with respect to|wrt)\s+([a-zA-Z]\w*))?",
            text,
            re.IGNORECASE,
        )
        if match:
            expression, lower, upper, variable = match.groups()
            variable = variable or "x"
            return self._execute(
                lambda: CalculusEngine.definite_integral(
                    self._clean_expression(expression),
                    variable,
                    self._clean_expression(lower),
                    self._clean_expression(upper),
                )
            )

        # Limits
        match = re.fullmatch(
            r"limit\s+(.+?)\s+as\s+([a-zA-Z]\w*)\s+approaches\s+(.+?)"
            r"(?:\s+from\s+(left|right))?",
            text,
            re.IGNORECASE,
        )
        if match:
            expression, variable, point, side = match.groups()
            direction = {"left": "-", "right": "+"}.get(side, "+-")
            return self._execute(
                lambda: CalculusEngine.calculate_limit(
                    self._clean_expression(expression),
                    variable,
                    self._clean_expression(point),
                    direction,
                )
            )

        # Taylor series
        match = re.fullmatch(
            r"taylor(?:\s+series)?(?:\s+of)?\s+(.+?)"
            r"(?:\s+about|\s+around|\s+at)\s+(.+?)"
            r"\s+(?:to\s+)?order\s+(\d+)"
            r"(?:\s+(?:with respect to|wrt)\s+([a-zA-Z]\w*))?",
            text,
            re.IGNORECASE,
        )
        if match:
            expression, point, order, variable = match.groups()
            variable = variable or "x"
            return self._execute(
                lambda: CalculusEngine.taylor_series(
                    self._clean_expression(expression),
                    variable,
                    self._clean_expression(point),
                    int(order),
                )
            )

        # Differentiation
        match = re.fullmatch(
            r"(?:differentiate|derivative(?:\s+of)?)\s+(.+?)"
            r"(?:\s+(?:with respect to|wrt)\s+([a-zA-Z]\w*))?",
            text,
            re.IGNORECASE,
        )
        if match:
            expression, variable = match.groups()
            return self._execute(
                lambda: CalculusEngine.differentiate(
                    self._clean_expression(expression),
                    variable or "x",
                )
            )

        # Integration
        match = re.fullmatch(
            r"integrate\s+(.+?)"
            r"(?:\s+(?:with respect to|wrt)\s+([a-zA-Z]\w*))?",
            text,
            re.IGNORECASE,
        )
        if match:
            expression, variable = match.groups()
            return self._execute(
                lambda: CalculusEngine.integrate(
                    self._clean_expression(expression),
                    variable or "x",
                )
            )

        # Equation solving
        match = re.fullmatch(
            r"solve\s+(.+?)\s+for\s+([a-zA-Z]\w*)",
            text,
            re.IGNORECASE,
        )
        if match:
            equation, variable = match.groups()
            return self._execute(
                lambda: EquationEngine.solve_equation(
                    self._clean_expression(equation),
                    variable,
                )
            )

        # Root finding
        match = re.fullmatch(
            r"(?:find\s+)?roots?\s+of\s+(.+?)"
            r"(?:\s+(?:with respect to|wrt)\s+([a-zA-Z]\w*))?",
            text,
            re.IGNORECASE,
        )
        if match:
            expression, variable = match.groups()
            return self._execute(
                lambda: EquationEngine.find_roots(
                    self._clean_expression(expression),
                    variable or "x",
                )
            )

        # Algebra operations
        algebra_operations = {
            "simplify": AlgebraEngine.simplify,
            "expand": AlgebraEngine.expand,
            "factor": AlgebraEngine.factor,
            "combine": AlgebraEngine.combine,
            "cancel": AlgebraEngine.cancel,
        }

        for command, operation in algebra_operations.items():
            match = re.fullmatch(
                rf"{command}\s+(.+)",
                text,
                re.IGNORECASE,
            )
            if match:
                expression = self._clean_expression(match.group(1))
                return self._execute(lambda: operation(expression))

        # Recognized command prefixes with missing/unsupported syntax
        recognized_prefixes = (
            "simplify",
            "expand",
            "factor",
            "combine",
            "cancel",
            "differentiate",
            "derivative",
            "integrate",
            "limit",
            "taylor",
            "solve",
            "root",
            "find root",
        )

        if any(
            lowered == prefix or lowered.startswith(prefix + " ")
            for prefix in recognized_prefixes
        ):
            return (
                "**Mathematical request not understood.**\n\n"
                "Please provide a complete expression and any required "
                "variable, bounds, or equation details."
            )

        return None
