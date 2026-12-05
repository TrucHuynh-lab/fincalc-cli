
"""Tests for the interactive command-line interface."""

from main import main, get_float


def test_exit_application(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "6")

    main()

    output = capsys.readouterr().out
    assert "Thank you for using FinCalc!" in output


def test_invalid_menu_option(monkeypatch, capsys):
    responses = iter(["9", "6"])

    monkeypatch.setattr(
        "builtins.input", lambda _: next(responses)
    )

    main()

    output = capsys.readouterr().out
    assert "Invalid option" in output


def test_invalid_numeric_input(monkeypatch, capsys):
    responses = iter(["hello", "1000"])

    monkeypatch.setattr(
        "builtins.input", lambda _: next(responses)
    )

    result = get_float("Enter a number: ")

    assert result == 1000

    output = capsys.readouterr().out
    assert "Invalid input" in output


def test_compound_interest_cli(monkeypatch, capsys):
    responses = iter([
        "1",
        "10000",
        "8",
        "10",
        "1",
        "",
        "6",
    ])

    monkeypatch.setattr(
        "builtins.input", lambda _: next(responses)
    )

    main()

    output = capsys.readouterr().out

    assert "$21,589.25" in output
    assert "$11,589.25" in output
    assert "Thank you for using FinCalc!" in output
