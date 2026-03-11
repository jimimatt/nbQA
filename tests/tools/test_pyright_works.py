"""Check :code:`pyright` works as intended."""

from pathlib import Path
from typing import TYPE_CHECKING

from nbqa.__main__ import main

if TYPE_CHECKING:
    from _pytest.capture import CaptureFixture
    from pytest import MonkeyPatch


def test_pyright_works(capsys: "CaptureFixture") -> None:
    """
    Check pyright works. Shouldn't alter the notebook content.

    Parameters
    ----------
    capsys
        Pytest fixture to capture stdout and stderr.
    """
    main(
        [
            "pyright",
            str(Path("tests") / "data"),
        ]
    )

    # check out and err
    out, err = capsys.readouterr()
    # Pyright output should contain error and warning messages
    assert "error:" in out or "warning:" in out
    assert err == ""


def test_pyright_with_local_import(capsys: "CaptureFixture") -> None:
    """
    Check pyright can find local import.

    Parameters
    ----------
    capsys
        Pytest fixture to capture stdout and stderr.
    """
    main(
        [
            "pyright",
            str(Path("tests") / "data/notebook_with_local_import.ipynb"),
        ]
    )

    # check out and err
    out, _ = capsys.readouterr()
    # Pyright output format: "0 errors, 0 warnings, 0 information"
    expected = "0 errors, 0 warnings, 0 information"
    assert expected in out


def test_notebook_doesnt_shadow_python_module(
    capsys: "CaptureFixture", monkeypatch: "MonkeyPatch"
) -> None:
    """Check that notebook with same name as a Python file doesn't overshadow it."""
    monkeypatch.chdir(Path("tests") / "data")
    main(["pyright", "t.ipynb"])
    result, _ = capsys.readouterr()
    # Pyright output format: "0 errors, 0 warnings, 0 information"
    expected = "0 errors, 0 warnings, 0 information"
    assert expected in result
