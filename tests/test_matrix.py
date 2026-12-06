
import numpy as np
import pytest

from core.matrix import MatrixEngine


def test_add():
    result = MatrixEngine.add([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    assert np.array_equal(result, [[6, 8], [10, 12]])


def test_subtract():
    result = MatrixEngine.subtract([[5, 6], [7, 8]], [[1, 2], [3, 4]])
    assert np.array_equal(result, [[4, 4], [4, 4]])


def test_multiply():
    result = MatrixEngine.multiply([[1, 2]], [[3], [4]])
    assert np.array_equal(result, [[11]])


def test_scalar_multiply():
    result = MatrixEngine.scalar_multiply([[1, 2], [3, 4]], 2)
    assert np.array_equal(result, [[2, 4], [6, 8]])


def test_transpose():
    result = MatrixEngine.transpose([[1, 2, 3], [4, 5, 6]])
    assert np.array_equal(result, [[1, 4], [2, 5], [3, 6]])


def test_determinant():
    result = MatrixEngine.determinant([[1, 2], [3, 4]])
    assert result == pytest.approx(-2)


def test_inverse():
    result = MatrixEngine.inverse([[1, 2], [3, 4]])
    expected = [[-2, 1], [1.5, -0.5]]
    assert np.allclose(result, expected)


def test_rank():
    result = MatrixEngine.rank([[1, 2], [2, 4]])
    assert result == 1


def test_lu_decomposition():
    matrix = np.array([[4, 3], [6, 3]], dtype=float)
    result = MatrixEngine.lu_decomposition(matrix)

    assert np.allclose(
        result["P"] @ result["L"] @ result["U"],
        matrix
    )


def test_solve():
    result = MatrixEngine.solve([[2, 1], [1, 3]], [5, 6])
    assert np.allclose(result, [1.8, 1.4])


def test_add_dimension_mismatch():
    with pytest.raises(ValueError):
        MatrixEngine.add([[1, 2]], [[1], [2]])


def test_multiply_dimension_mismatch():
    with pytest.raises(ValueError):
        MatrixEngine.multiply([[1, 2]], [[1, 2]])


def test_non_square_determinant():
    with pytest.raises(ValueError):
        MatrixEngine.determinant([[1, 2, 3], [4, 5, 6]])


def test_singular_inverse():
    with pytest.raises(ValueError):
        MatrixEngine.inverse([[1, 2], [2, 4]])


def test_invalid_matrix():
    with pytest.raises(ValueError):
        MatrixEngine.add([[1, float("nan")]], [[1, 2]])


def test_empty_matrix():
    with pytest.raises(ValueError):
        MatrixEngine.transpose([])


def test_solve_dimension_mismatch():
    with pytest.raises(ValueError):
        MatrixEngine.solve([[1, 2], [3, 4]], [1, 2, 3])


def test_solve_singular_matrix():
    with pytest.raises(ValueError):
        MatrixEngine.solve([[1, 2], [2, 4]], [3, 6])
