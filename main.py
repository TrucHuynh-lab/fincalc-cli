
"""Command-line interface for FinCalc CLI."""

from calculations import (
    compound_interest,
    investment_return,
    cagr,
    present_value,
    loan_payment,
    validate_finite,
)


def display_menu() -> None:
    """Display the main calculator menu."""
    print("\n" + "=" * 45)
    print("         FINCALC - FINANCIAL CALCULATOR")
    print("=" * 45)
    print("1. Compound Interest")
    print("2. Investment Return")
    print("3. Compound Annual Growth Rate (CAGR)")
    print("4. Present Value")
    print("5. Loan Payment")
    print("6. Exit")
    print("=" * 45)


def get_float(prompt: str) -> float:
    """Read a valid finite floating-point number."""
    while True:
        try:
            value = float(input(prompt))
            validate_finite(value)
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_int(prompt: str) -> int:
    """Read a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def show_compound_interest() -> None:
    """Collect inputs and display compound interest results."""
    print("\n--- Compound Interest Calculator ---")

    principal = get_float("Initial investment ($): ")
    rate = get_float("Annual interest rate (%): ")
    years = get_float("Investment duration (years): ")
    frequency = get_int("Compounding periods per year: ")

    future_value = compound_interest(
        principal, rate, years, frequency
    )
    interest = future_value - principal
    validate_finite(future_value, interest)

    print("\nResults")
    print("-" * 40)
    print(f"Initial investment: ${principal:,.2f}")
    print(f"Future value:       ${future_value:,.2f}")
    print(f"Interest earned:    ${interest:,.2f}")


def show_investment_return() -> None:
    """Collect inputs and display investment return results."""
    print("\n--- Investment Return Calculator ---")

    initial = get_float("Initial investment ($): ")
    final = get_float("Final investment value ($): ")
    income = get_float("Dividends or other income ($): ")

    result = investment_return(initial, final, income)
    profit = final - initial + income
    validate_finite(result, profit)

    print("\nResults")
    print("-" * 40)
    print(f"Net profit/loss: ${profit:,.2f}")
    print(f"Total return:    {result:.2f}%")


def show_cagr() -> None:
    """Collect inputs and display CAGR results."""
    print("\n--- CAGR Calculator ---")

    initial = get_float("Initial investment value ($): ")
    final = get_float("Final investment value ($): ")
    years = get_float("Investment duration (years): ")

    result = cagr(initial, final, years)
    validate_finite(result)

    print("\nResults")
    print("-" * 40)
    print(f"Initial value: ${initial:,.2f}")
    print(f"Final value:   ${final:,.2f}")
    print(f"CAGR:          {result:.2f}%")


def show_present_value() -> None:
    """Collect inputs and display present value results."""
    print("\n--- Present Value Calculator ---")

    future = get_float("Future cash flow ($): ")
    rate = get_float("Annual discount rate (%): ")
    years = get_float("Number of years: ")

    result = present_value(future, rate, years)
    validate_finite(result)

    print("\nResults")
    print("-" * 40)
    print(f"Future value:  ${future:,.2f}")
    print(f"Present value: ${result:,.2f}")


def show_loan_payment() -> None:
    """Collect inputs and display loan payment results."""
    print("\n--- Loan Payment Calculator ---")

    principal = get_float("Loan amount ($): ")
    rate = get_float("Annual interest rate (%): ")
    years = get_int("Loan duration (years): ")

    monthly = loan_payment(principal, rate, years)
    total = monthly * years * 12
    interest = total - principal
    validate_finite(monthly, total, interest)

    print("\nResults")
    print("-" * 40)
    print(f"Monthly payment: ${monthly:,.2f}")
    print(f"Total repayment: ${total:,.2f}")
    print(f"Total interest:  ${interest:,.2f}")


def main() -> None:
    """Run the financial calculator until the user exits."""

    actions = {
        "1": show_compound_interest,
        "2": show_investment_return,
        "3": show_cagr,
        "4": show_present_value,
        "5": show_loan_payment,
    }

    try:
        while True:
            display_menu()
            choice = input("Select an option (1-6): ").strip()

            if choice == "6":
                print("\nThank you for using FinCalc!")
                break

            if choice not in actions:
                print("Invalid option. Please select 1-6.")
                continue

            try:
                actions[choice]()
            except ValueError as error:
                print(f"\nCalculation error: {error}")
            except ArithmeticError:
                print("\nCalculation error: Numeric values are out of range.")

            input("\nPress Enter to return to the menu...")

    except (KeyboardInterrupt, EOFError):
        print("\nFinCalc closed.")


if __name__ == "__main__":
    main()
