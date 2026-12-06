import pytest

from stats.engine import StatisticsEngine

def test_descriptive_statistics():
    result = StatisticsEngine.descriptive_statistics([1, 2, 3, 4, 5])

    assert result["count"] == 5
    assert result["mean"] == 3
    assert result["median"] == 3
    assert result["minimum"] == 1
    assert result["maximum"] == 5
    assert result["range"] == 4
    assert result["variance"] == 2
    assert result["standard_deviation"] == pytest.approx(1.41421356)


def test_sample_variance():
    result = StatisticsEngine.descriptive_statistics(
        [1, 2, 3, 4, 5],
        sample=True,
    )

    assert result["variance"] == 2.5


def test_mode():
    result = StatisticsEngine.descriptive_statistics([1, 2, 2, 3, 3, 3])

    assert result["mode"] == [3.0]


def test_multiple_modes():
    result = StatisticsEngine.descriptive_statistics([1, 1, 2, 2, 3])

    assert result["mode"] == [1.0, 2.0]


def test_percentile():
    result = StatisticsEngine.percentile([10, 20, 30, 40, 50], 50)

    assert result == 30


def test_frequency_distribution():
    result = StatisticsEngine.frequency_distribution([1, 1, 2, 2, 2, 3])

    assert len(result) == 3
    assert result[1]["frequency"] == 3
    assert result[1]["percentage"] == 50


def test_z_scores():
    result = StatisticsEngine.z_scores([1, 2, 3])

    assert result[0] == pytest.approx(-1.22474487)
    assert result[1] == pytest.approx(0)
    assert result[2] == pytest.approx(1.22474487)


def test_z_scores_identical_values():
    with pytest.raises(ValueError):
        StatisticsEngine.z_scores([5, 5, 5])


def test_outlier_detection():
    result = StatisticsEngine.detect_outliers(
        [10, 12, 11, 13, 12, 100]
    )

    assert 100 in result["outliers"]


def test_covariance():
    result = StatisticsEngine.covariance([1, 2, 3], [2, 4, 6])

    assert result == pytest.approx(4 / 3)

def test_sample_covariance():
    result = StatisticsEngine.covariance(
        [1, 2, 3],
        [2, 4, 6],
        sample=True,
    )

    assert result == pytest.approx(2.0)
    
def test_correlation():
    result = StatisticsEngine.correlation([1, 2, 3], [2, 4, 6])

    assert result == pytest.approx(1.0)


def test_linear_regression():
    result = StatisticsEngine.linear_regression(
        [1, 2, 3, 4],
        [2, 4, 6, 8],
    )

    assert result["slope"] == pytest.approx(2)
    assert result["intercept"] == pytest.approx(0)
    assert result["r_squared"] == pytest.approx(1)


def test_invalid_dataset():
    with pytest.raises(ValueError):
        StatisticsEngine.descriptive_statistics([])


def test_non_numeric_dataset():
    with pytest.raises(ValueError):
        StatisticsEngine.descriptive_statistics([1, 2, "abc"])


def test_mismatched_dataset_lengths():
    with pytest.raises(ValueError):
        StatisticsEngine.correlation([1, 2, 3], [1, 2])


def test_invalid_percentile():
    with pytest.raises(ValueError):
        StatisticsEngine.percentile([1, 2, 3], 110)
