
"""Unit tests for the core financial calculations."""

import pytest

from calculations import (
    compound_interest,
    investment_return,
    cagr,
    present_value,
    loan_payment,
)


# Compound interest tests


def test_compound_interest_annual():
    result = compound_interest(10000, 8, 10)
    assert result == pytest.approx(21589.25, abs=0.01)


def test_compound_interest_monthly():
    result = compound_interest(1000, 12, 1, 12)
    assert result == pytest.approx(1126.83, abs=0.01)


def test_compound_interest_zero_rate():
    assert compound_interest(5000, 0, 10) == 5000


def test_compound_interest_zero_years():
    assert compound_interest(5000, 8, 0) == 5000


def test_compound_interest_invalid_frequency():
    with pytest.raises(ValueError):
        compound_interest(1000, 5, 10, 0)


def test_compound_interest_negative_principal():
    with pytest.raises(ValueError):
        compound_interest(-1000, 5, 10)


# Investment return tests


def test_investment_return_with_dividends():
    result = investment_return(10000, 12000, 500)
    assert result == pytest.approx(25.0)


def test_investment_return_loss():
    result = investment_return(10000, 8000)
    assert result == pytest.approx(-20.0)


def test_investment_return_zero_initial_value():
    with pytest.raises(ValueError):
        investment_return(0, 1000)


# CAGR tests


def test_cagr_positive_growth():
    result = cagr(10000, 20000, 5)
    assert result == pytest.approx(14.8698, abs=0.0001)


def test_cagr_negative_growth():
    result = cagr(10000, 8100, 2)
    assert result == pytest.approx(-10.0)


def test_cagr_invalid_duration():
    with pytest.raises(ValueError):
        cagr(1000, 2000, 0)


# Present value tests


def test_present_value():
    result = present_value(10000, 5, 3)
    assert result == pytest.approx(8638.38, abs=0.01)


def test_present_value_zero_rate():
    assert present_value(10000, 0, 5) == 10000


def test_present_value_invalid_rate():
    with pytest.raises(ValueError):
        present_value(10000, -100, 5)


# Loan payment tests


def test_loan_payment():
    result = loan_payment(200000, 6, 30)
    assert result == pytest.approx(1199.10, abs=0.01)


def test_loan_payment_zero_interest():
    assert loan_payment(12000, 0, 1) == 1000


def test_loan_payment_invalid_duration():
    with pytest.raises(ValueError):
        loan_payment(10000, 5, 0)


def test_non_finite_input():
    with pytest.raises(ValueError):
        compound_interest(1000, float("nan"), 5)
