
"""Core financial calculation functions for FinCalc CLI."""

import math


def validate_finite(*values: float) -> None:
    """Ensure all numeric inputs are finite."""
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Inputs must be finite numbers.")


def compound_interest(
    principal: float,
    annual_rate: float,
    years: float,
    frequency: int = 1,
) -> float:
    """Calculate the future value of an investment."""
    validate_finite(principal, annual_rate, years, frequency)

    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if years < 0:
        raise ValueError("Years cannot be negative.")

    if not isinstance(frequency, int) or frequency <= 0:
        raise ValueError("Compounding frequency must be a positive integer.")

    rate = annual_rate / 100

    if 1 + rate / frequency <= 0:
        raise ValueError("Interest rate is too low.")

    return principal * (1 + rate / frequency) ** (
        frequency * years
    )


def investment_return(
    initial_value: float,
    final_value: float,
    income: float = 0,
) -> float:
    """Calculate the holding period return as a percentage."""
    validate_finite(initial_value, final_value, income)

    if initial_value <= 0:
        raise ValueError("Initial investment must be positive.")

    if final_value < 0:
        raise ValueError("Final investment value cannot be negative.")

    return (
        (final_value - initial_value + income)
        / initial_value
    ) * 100


def cagr(
    initial_value: float,
    final_value: float,
    years: float,
) -> float:
    """Calculate compound annual growth rate as a percentage."""
    validate_finite(initial_value, final_value, years)

    if initial_value <= 0:
        raise ValueError("Initial value must be positive.")

    if final_value < 0:
        raise ValueError("Final value cannot be negative.")

    if years <= 0:
        raise ValueError("Years must be positive.")

    return (
        (final_value / initial_value) ** (1 / years) - 1
    ) * 100


def present_value(
    future_value: float,
    annual_rate: float,
    years: float,
) -> float:
    """Calculate the present value of a future amount."""
    validate_finite(future_value, annual_rate, years)

    if future_value < 0:
        raise ValueError("Future value cannot be negative.")

    if annual_rate <= -100:
        raise ValueError("Discount rate must be greater than -100%.")

    if years < 0:
        raise ValueError("Years cannot be negative.")

    rate = annual_rate / 100

    return future_value / (1 + rate) ** years


def loan_payment(
    principal: float,
    annual_rate: float,
    years: int,
) -> float:
    """Calculate the monthly payment of a fixed-rate loan."""
    validate_finite(principal, annual_rate, years)

    if principal <= 0:
        raise ValueError("Loan principal must be positive.")

    if annual_rate < 0:
        raise ValueError("Loan interest rate cannot be negative.")

    if not isinstance(years, int) or years <= 0:
        raise ValueError("Loan duration must be a positive integer.")

    monthly_rate = annual_rate / 100 / 12
    total_payments = years * 12

    if monthly_rate == 0:
        return principal / total_payments

    return (
        principal * monthly_rate
        / (1 - (1 + monthly_rate) ** (-total_payments))
    )
