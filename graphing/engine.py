import numpy as np
from sympy import Symbol, lambdify
from symbolic.parser import SymbolicParser

class GraphingEngine:
    MIN_POINTS = 100
    MAX_POINTS = 5000

    @classmethod
    def generate_plot_data(
        cls,
        expression: str,
        x_min: float = -10,
        x_max: float = 10,
        points: int = 1000,
    ):
        if not isinstance(expression, str) or not expression.strip():
            raise ValueError("Expression cannot be empty.")

        try:
            x_min = float(x_min)
            x_max = float(x_max)
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError("Graph range must contain valid numbers.") from exc

        if not np.isfinite(x_min) or not np.isfinite(x_max):
            raise ValueError("Graph range must be finite.")

        if x_min >= x_max:
            raise ValueError("Minimum x must be less than maximum x.")

        if type(points) is not int:
            raise ValueError("Number of points must be an integer.")

        if not cls.MIN_POINTS <= points <= cls.MAX_POINTS:
            raise ValueError(
                f"Number of points must be between "
                f"{cls.MIN_POINTS} and {cls.MAX_POINTS}."
            )

        x = Symbol("x")
        parsed = SymbolicParser.parse(expression)

        if parsed.free_symbols - {x}:
            raise ValueError("Only the variable x is supported for graphing.")

        if parsed.is_real is False:
            raise ValueError("Complex-valued expressions cannot be plotted.")

        try:
            function = lambdify(x, parsed, modules="numpy")
            x_values = np.linspace(x_min, x_max, points)

            with np.errstate(all="ignore"):
                y_values = np.asarray(function(x_values))

            if np.iscomplexobj(y_values):
                if np.any(np.abs(np.imag(y_values)) > 1e-12):
                    raise ValueError(
                        "Complex-valued results cannot be plotted."
                    )
                y_values = np.real(y_values)

            if y_values.ndim == 0:
                y_values = np.full(points, y_values.item())

            y_values = np.broadcast_to(
                y_values, x_values.shape
            ).astype(float, copy=True)

            y_values[~np.isfinite(y_values)] = np.nan

            if not np.isfinite(y_values).any():
                raise ValueError(
                    "Expression has no finite values in the selected range."
                )

            return x_values, y_values

        except ValueError:
            raise
        except (ArithmeticError, TypeError, NameError, ZeroDivisionError) as exc:
            raise ValueError(
                "Unable to evaluate this expression for graphing."
            ) from exc
