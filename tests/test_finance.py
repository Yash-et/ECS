import pytest
from finance.engine import FinanceEngine

def test_simple_interest():
    result = FinanceEngine.simple_interest(10000, 5, 2)
    assert result["interest"] == pytest.approx(1000)
    assert result["total_amount"] == pytest.approx(11000)


def test_compound_interest():
    result = FinanceEngine.compound_interest(10000, 10, 2, 1)
    assert result["interest"] == pytest.approx(2100)
    assert result["total_amount"] == pytest.approx(12100)


def test_compound_interest_monthly():
    result = FinanceEngine.compound_interest(10000, 12, 1, 12)
    assert result["total_amount"] == pytest.approx(11268.25, abs=0.01)


def test_emi():
    result = FinanceEngine.emi(100000, 12, 12)
    assert result["monthly_emi"] == pytest.approx(8884.88, abs=0.01)
    assert result["total_payment"] == pytest.approx(
        result["monthly_emi"] * 12
    )


def test_emi_zero_interest():
    result = FinanceEngine.emi(12000, 0, 12)
    assert result["monthly_emi"] == pytest.approx(1000)
    assert result["total_interest"] == pytest.approx(0)


def test_present_value():
    result = FinanceEngine.present_value(12100, 10, 2)
    assert result == pytest.approx(10000)


def test_future_value():
    result = FinanceEngine.future_value(10000, 10, 2)
    assert result == pytest.approx(12100)


def test_cagr():
    result = FinanceEngine.cagr(10000, 20000, 2)
    assert result == pytest.approx(41.421356, abs=0.0001)


def test_loan_amortization():
    result = FinanceEngine.loan_amortization(100000, 12, 12)
    schedule = result["schedule"]

    assert len(schedule) == 12
    assert schedule[0]["month"] == 1
    assert schedule[-1]["remaining_balance"] == pytest.approx(0)
    assert sum(row["principal"] for row in schedule) == pytest.approx(100000)
    assert result["total_payment"] == pytest.approx(
        sum(row["payment"] for row in schedule)
    )


@pytest.mark.parametrize(
    "method,args",
    [
        (FinanceEngine.simple_interest, (0, 5, 2)),
        (FinanceEngine.compound_interest, (10000, 5, 2, 0)),
        (FinanceEngine.emi, (100000, 12, 0)),
        (FinanceEngine.present_value, (10000, -5, 2)),
        (FinanceEngine.future_value, (-10000, 5, 2)),
        (FinanceEngine.cagr, (0, 20000, 2)),
        (FinanceEngine.loan_amortization, (100000, 12, -12)),
    ],
)
def test_invalid_inputs(method, args):
    with pytest.raises(ValueError):
        method(*args)


def test_fractional_compounding_frequency():
    with pytest.raises(ValueError):
        FinanceEngine.compound_interest(10000, 5, 2, 1.5)


def test_fractional_emi_tenure():
    with pytest.raises(ValueError):
        FinanceEngine.emi(100000, 12, 12.5)


def test_non_numeric_input():
    with pytest.raises(ValueError):
        FinanceEngine.simple_interest("abc", 5, 2)


def test_non_finite_input():
    with pytest.raises(ValueError):
        FinanceEngine.future_value(10000, float("inf"), 2)
