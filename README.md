
# FinCalc CLI

![FinCalc CI](https://github.com/TrucHuynh-lab/fincalc-cli/actions/workflows/ci.yml/badge.svg)

## Overview

FinCalc CLI is an interactive Python command-line financial
calculator designed to help students and individuals perform
common financial calculations without relying on spreadsheets
or specialized financial calculators.

As a finance student, I wanted to develop a practical tool
that connects programming concepts with financial analysis.
The application provides five calculators covering investment
growth, investment performance, time value of money, and
loan repayment.

## Features

- Compound interest with customizable compounding frequency
- Holding period return, including dividend income
- Compound annual growth rate (CAGR)
- Present value of future cash flows
- Fixed-rate monthly loan payments
- Total loan repayment and interest calculations
- Input validation and error handling
- Interactive menu with formatted financial results
- Automated testing through GitHub Actions

## Requirements

- Python 3.12
- Git
- pytest (for development and testing only)

The application itself uses only Python's standard library
and does not require external packages or internet access.

## Installation

Clone the repository:

```bash
git clone https://github.com/TrucHuynh-lab/fincalc-cli.git
cd fincalc-cli
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the testing dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project directory:

```bash
python main.py
```

The following menu will appear:

```text
=============================================
         FINCALC - FINANCIAL CALCULATOR
=============================================
1. Compound Interest
2. Investment Return
3. Compound Annual Growth Rate (CAGR)
4. Present Value
5. Loan Payment
6. Exit
=============================================
Select an option (1-6):
```

Select a calculator by entering its corresponding number.
Follow the prompts to provide the required financial inputs.

Interest rates should be entered as percentages.
For example, enter 8 for an interest rate of 8%.

Enter 6 to exit the application.

## Usage Examples

### Example 1: Compound Interest

Calculate the future value of a $10,000 investment earning
8% annually for 10 years.

Input:

```text
Select an option (1-6): 1
Initial investment ($): 10000
Annual interest rate (%): 8
Investment duration (years): 10
Compounding periods per year: 1
```

Expected output:

```text
Initial investment: $10,000.00
Future value:       $21,589.25
Interest earned:    $11,589.25
```

### Example 2: Investment Return

Calculate the total return of a $10,000 investment that
increased to $12,000 and generated $500 in dividends.

Input:

```text
Select an option (1-6): 2
Initial investment ($): 10000
Final investment value ($): 12000
Dividends or other income ($): 500
```

Expected output:

```text
Net profit/loss: $2,500.00
Total return:    25.00%
```

### Example 3: Compound Annual Growth Rate

Calculate the annualized growth rate of an investment
that increased from $10,000 to $20,000 over five years.

Input:

```text
Select an option (1-6): 3
Initial investment value ($): 10000
Final investment value ($): 20000
Investment duration (years): 5
```

Expected output:

```text
Initial value: $10,000.00
Final value:   $20,000.00
CAGR:          14.87%
```

### Example 4: Present Value

Calculate the present value of receiving $10,000 in
three years using a 5% annual discount rate.

Input:

```text
Select an option (1-6): 4
Future cash flow ($): 10000
Annual discount rate (%): 5
Number of years: 3
```

Expected output:

```text
Future value:  $10,000.00
Present value: $8,638.38
```

### Example 5: Loan Payment

Calculate the monthly payment for a $200,000 fixed-rate
loan with a 6% annual interest rate over 30 years.

Input:

```text
Select an option (1-6): 5
Loan amount ($): 200000
Annual interest rate (%): 6
Loan duration (years): 30
```

Expected output:

```text
Monthly payment: $1,199.10
Total repayment: $431,676.38
Total interest:  $231,676.38
```

## Financial Formulas

### Compound Interest

FV = P × (1 + r/n)^(n × t)

- P: Initial principal
- r: Annual interest rate in decimal form
- n: Compounding periods per year
- t: Number of years

### Holding Period Return

HPR = (Ending Value - Initial Value + Income) / Initial Value

The result is multiplied by 100 to express it as a percentage.

### Compound Annual Growth Rate

CAGR = (Ending Value / Initial Value)^(1/t) - 1

The result is multiplied by 100 to express it as a percentage.

### Present Value

PV = FV / (1 + r)^t

This calculation assumes annual discounting.

### Loan Payment

PMT = P × r / (1 - (1 + r)^(-n))

For this formula, r is the monthly interest rate and
n is the total number of monthly payments.

A separate calculation handles zero-interest loans.

## Project Structure

```text
fincalc-cli/
├── .github/
│   └── workflows/
│       └── ci.yml
├── tests/
│   ├── test_calculations.py
│   └── test_cli.py
├── .gitignore
├── AGENTS.md
├── AI_USAGE.md
├── calculations.py
├── main.py
├── README.md
└── requirements.txt
```

- `calculations.py`: Core financial formulas and validation.
- `main.py`: Interactive menu, user input, and output formatting.
- `tests/`: Automated financial calculation and CLI tests.
- `ci.yml`: GitHub Actions workflow for automated testing.
- `AGENTS.md`: Development guidelines for future contributors.
- `AI_USAGE.md`: Disclosure of AI-assisted development.
- `requirements.txt`: Testing dependencies.

## Testing

The project includes 23 automated tests covering:

- All five financial calculation functions
- Annual and monthly compounding
- Zero-interest scenarios
- Negative investment returns
- Invalid financial inputs
- Non-finite numeric inputs
- CLI input validation
- Menu navigation and application exit
- Financial output formatting

Run all tests:

```bash
python -m pytest -v
```

For a shorter test summary:

```bash
python -m pytest -q
```

## Continuous Integration

GitHub Actions automatically runs the test suite whenever
changes are pushed to the main branch or a pull request
targets the main branch.

The workflow:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs testing dependencies.
4. Executes the pytest test suite.

The workflow can also be triggered manually.

## Known Limitations

- The application does not retrieve live financial market data.
- Calculations assume constant interest or discount rates.
- Taxes, inflation, transaction costs, and loan fees are excluded.
- Loan durations are restricted to positive whole years.
- Results use floating-point arithmetic and are displayed
  to two decimal places.
- The application does not save calculation history.

## Future Improvements

- Net present value (NPV) and internal rate of return (IRR)
- Loan amortization schedules
- Recurring investment contributions
- Export calculation results to CSV
- Direct command-line arguments
- Portfolio performance analysis

## Educational Disclaimer

FinCalc CLI is intended for educational and informational
purposes. It is not a substitute for professional financial
advice.

## Author

Truc Huynh

Developed as the IS4010 final assessment project.
