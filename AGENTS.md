
# Agent and Contributor Instructions

## Project Overview

FinCalc CLI is a Python command-line financial calculator
that provides compound interest, investment return, CAGR,
present value, and fixed-rate loan payment calculations.

The project prioritizes financial accuracy, readable code,
simple interaction, and reliable automated testing.

## Environment Setup

Use Python 3.12.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

Install development dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Run from the repository root:

```bash
python main.py
```

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

All existing tests must pass before changes are committed.

Add meaningful tests whenever new financial functions,
validation rules, or CLI features are introduced.

## Repository Structure

- `calculations.py`: Financial calculation functions and
  shared numeric validation.
- `main.py`: Interactive CLI, input collection, and
  presentation of calculation results.
- `tests/test_calculations.py`: Tests for financial formulas
  and input validation.
- `tests/test_cli.py`: Tests for user interaction and output.
- `.github/workflows/ci.yml`: Continuous integration workflow.
- `README.md`: User-facing project documentation.
- `AI_USAGE.md`: Historical disclosure of AI assistance.
- `requirements.txt`: Development dependencies.

## Coding Conventions

- Follow PEP 8 Python style guidelines.
- Use snake_case for functions and variables.
- Use descriptive names for financial inputs and outputs.
- Include type hints for application functions.
- Include docstrings explaining the purpose of functions.
- Keep functions focused on a single responsibility.
- Avoid unnecessary external dependencies.
- Keep financial calculations separate from user interaction.
- Follow existing formatting and naming conventions.

## Financial Calculation Conventions

- Interest rates are accepted as percentages.
- Convert percentages to decimal form before calculations.
- Do not round intermediate financial calculations.
- Display monetary results to two decimal places.
- Validate inputs before performing calculations.
- Handle zero-interest loans separately.
- Allow negative investment returns when financially valid.
- Reject non-finite numeric inputs.
- Document assumptions used by financial formulas.

## Testing Conventions

- Use pytest for all automated tests.
- Use descriptive test function names beginning with test_.
- Test expected results, edge cases, and invalid inputs.
- Use pytest.approx for floating-point comparisons.
- Use pytest.raises to verify expected exceptions.
- Use monkeypatch and capsys for interactive CLI tests.

Do not modify expected test results simply to make a failing
implementation pass. Verify financial formulas independently.

## Git and Commit Conventions

Use small, meaningful commits with descriptive messages.

Examples:

- Add loan amortization calculator
- Fix compound interest input validation
- Add tests for negative investment returns
- Update installation instructions

Run the complete test suite before committing code changes.

## Restrictions

- Do not remove or disable existing tests to hide failures.
- Do not change financial formulas without verifying them.
- Do not change the percentage-based input convention
  without updating tests and documentation.
- Do not commit virtual environments, caches, credentials,
  or personal financial data.
- Do not disable the GitHub Actions workflow.
- Do not rewrite existing Git history.
- Do not change AI_USAGE.md to misrepresent previous work.
- Do not add external dependencies without a clear reason.
- Do not push changes without the repository owner's approval.

Update README.md whenever user-facing functionality changes.
