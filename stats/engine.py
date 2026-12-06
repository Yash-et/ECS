from collections import Counter
import numpy as np

class StatisticsEngine:

    @staticmethod
    def _validate(data, minimum=1):
        try:
            values = np.asarray(data, dtype=float)
        except (TypeError, ValueError):
            raise ValueError("Dataset must contain numeric values.")

        if values.ndim != 1:
            raise ValueError("Dataset must be one-dimensional.")

        if len(values) < minimum:
            raise ValueError(
                f"At least {minimum} data point(s) are required."
            )

        if not np.all(np.isfinite(values)):
            raise ValueError("Dataset cannot contain NaN or infinite values.")

        return values

    @classmethod
    def descriptive_statistics(cls, data, sample=False):
        values = cls._validate(data, minimum=1)

        if sample and len(values) < 2:
            raise ValueError(
                "At least two values are required for sample statistics."
            )

        counts = Counter(values.tolist())
        highest_frequency = max(counts.values())
        modes = sorted(
            value for value, count in counts.items()
            if count == highest_frequency
        )

        return {
            "count": int(len(values)),
            "sum": float(np.sum(values)),
            "mean": float(np.mean(values)),
            "median": float(np.median(values)),
            "mode": modes,
            "minimum": float(np.min(values)),
            "maximum": float(np.max(values)),
            "range": float(np.ptp(values)),
            "variance": float(np.var(values, ddof=1 if sample else 0)),
            "standard_deviation": float(
                np.std(values, ddof=1 if sample else 0)
            ),
            "q1": float(np.percentile(values, 25)),
            "q2": float(np.percentile(values, 50)),
            "q3": float(np.percentile(values, 75)),
            "iqr": float(
                np.percentile(values, 75) -
                np.percentile(values, 25)
            ),
        }

    @classmethod
    def percentile(cls, data, percentile_value):
        values = cls._validate(data)

        if not 0 <= percentile_value <= 100:
            raise ValueError("Percentile must be between 0 and 100.")

        return float(np.percentile(values, percentile_value))

    @classmethod
    def frequency_distribution(cls, data):
        values = cls._validate(data)
        counts = Counter(values.tolist())
        total = len(values)

        return [
            {
                "value": float(value),
                "frequency": int(count),
                "relative_frequency": float(count / total),
                "percentage": float(count / total * 100),
            }
            for value, count in sorted(counts.items())
        ]

    @classmethod
    def z_scores(cls, data):
        values = cls._validate(data)

        standard_deviation = np.std(values)

        if standard_deviation == 0:
            raise ValueError(
                "Z-scores cannot be calculated when all values are identical."
            )

        return (
            (values - np.mean(values)) / standard_deviation
        ).tolist()

    @classmethod
    def detect_outliers(cls, data, multiplier=1.5):
        values = cls._validate(data, minimum=2)

        if multiplier <= 0 or not np.isfinite(multiplier):
            raise ValueError("IQR multiplier must be a positive finite number.")

        q1, q3 = np.percentile(values, [25, 75])
        iqr = q3 - q1

        lower_bound = q1 - multiplier * iqr
        upper_bound = q3 + multiplier * iqr

        outliers = values[
            (values < lower_bound) | (values > upper_bound)
        ]

        return {
            "lower_bound": float(lower_bound),
            "upper_bound": float(upper_bound),
            "outliers": outliers.tolist(),
        }

    @classmethod
    def covariance(cls, x, y, sample=False):
        x_values = cls._validate(x, minimum=2)
        y_values = cls._validate(y, minimum=2)

        if len(x_values) != len(y_values):
            raise ValueError("Both datasets must have equal lengths.")

        return float(
            np.cov(x_values, y_values, ddof=1 if sample else 0)[0, 1]
        )

    @classmethod
    def correlation(cls, x, y):
        x_values = cls._validate(x, minimum=2)
        y_values = cls._validate(y, minimum=2)

        if len(x_values) != len(y_values):
            raise ValueError("Both datasets must have equal lengths.")

        if np.std(x_values) == 0 or np.std(y_values) == 0:
            raise ValueError(
                "Correlation requires variation in both datasets."
            )

        return float(np.corrcoef(x_values, y_values)[0, 1])

    @classmethod
    def linear_regression(cls, x, y):
        x_values = cls._validate(x, minimum=2)
        y_values = cls._validate(y, minimum=2)

        if len(x_values) != len(y_values):
            raise ValueError("Both datasets must have equal lengths.")

        if np.ptp(x_values) == 0:
            raise ValueError("Independent variable must contain distinct values.")

        slope, intercept = np.polyfit(x_values, y_values, 1)

        predictions = slope * x_values + intercept
        residual_sum = np.sum((y_values - predictions) ** 2)
        total_sum = np.sum((y_values - np.mean(y_values)) ** 2)

        r_squared = (
            1.0 if total_sum == 0
            else 1 - residual_sum / total_sum
        )

        return {
            "slope": float(slope),
            "intercept": float(intercept),
            "r_squared": float(r_squared),
            "predictions": predictions.tolist(),
        }
