
import numpy as np
from scipy.linalg import lu


class MatrixEngine:

    @staticmethod
    def _validate(matrix):
        try:
            values = np.asarray(matrix, dtype=float)
        except (TypeError, ValueError):
            raise ValueError("Matrix must contain numeric values.")

        if values.ndim != 2:
            raise ValueError("Matrix must be two-dimensional.")

        if values.shape[0] == 0 or values.shape[1] == 0:
            raise ValueError("Matrix cannot be empty.")

        if not np.all(np.isfinite(values)):
            raise ValueError("Matrix cannot contain NaN or infinite values.")

        return values

    @classmethod
    def _validate_square(cls, matrix):
        values = cls._validate(matrix)

        if values.shape[0] != values.shape[1]:
            raise ValueError("Operation requires a square matrix.")

        return values

    @staticmethod
    def _validate_scalar(scalar):
        try:
            value = float(scalar)
        except (TypeError, ValueError):
            raise ValueError("Scalar must be numeric.")

        if not np.isfinite(value):
            raise ValueError("Scalar must be finite.")

        return value

    @classmethod
    def add(cls, a, b):
        a = cls._validate(a)
        b = cls._validate(b)

        if a.shape != b.shape:
            raise ValueError("Matrices must have identical dimensions.")

        return a + b

    @classmethod
    def subtract(cls, a, b):
        a = cls._validate(a)
        b = cls._validate(b)

        if a.shape != b.shape:
            raise ValueError("Matrices must have identical dimensions.")

        return a - b

    @classmethod
    def multiply(cls, a, b):
        a = cls._validate(a)
        b = cls._validate(b)

        if a.shape[1] != b.shape[0]:
            raise ValueError(
                "Number of columns in the first matrix must equal "
                "number of rows in the second matrix."
            )

        return a @ b

    @classmethod
    def scalar_multiply(cls, matrix, scalar):
        matrix = cls._validate(matrix)
        scalar = cls._validate_scalar(scalar)

        return matrix * scalar

    @classmethod
    def transpose(cls, matrix):
        return cls._validate(matrix).T

    @classmethod
    def determinant(cls, matrix):
        matrix = cls._validate_square(matrix)

        return float(np.linalg.det(matrix))

    @classmethod
    def inverse(cls, matrix):
        matrix = cls._validate_square(matrix)

        try:
            return np.linalg.inv(matrix)
        except np.linalg.LinAlgError as exc:
            raise ValueError("Matrix is singular and cannot be inverted.") from exc

    @classmethod
    def rank(cls, matrix):
        matrix = cls._validate(matrix)

        return int(np.linalg.matrix_rank(matrix))

    @classmethod
    def lu_decomposition(cls, matrix):
        matrix = cls._validate(matrix)

        try:
            permutation, lower, upper = lu(matrix)
        except (ValueError, np.linalg.LinAlgError) as exc:
            raise ValueError("LU decomposition could not be performed.") from exc

        return {
            "P": permutation,
            "L": lower,
            "U": upper,
        }

    @classmethod
    def solve(cls, a, b):
        a = cls._validate_square(a)

        try:
            b = np.asarray(b, dtype=float)
        except (TypeError, ValueError):
            raise ValueError("Right-hand side must contain numeric values.")

        if b.ndim not in (1, 2):
            raise ValueError("Right-hand side must be a vector or matrix.")

        if b.shape[0] != a.shape[0]:
            raise ValueError("Right-hand side dimensions do not match the matrix.")

        if not np.all(np.isfinite(b)):
            raise ValueError("Right-hand side cannot contain NaN or infinite values.")

        try:
            return np.linalg.solve(a, b)
        except np.linalg.LinAlgError as exc:
            raise ValueError("The system has no unique solution.") from exc
