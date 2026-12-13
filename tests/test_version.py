"""pyclm.__version__ follows pyproject.toml in a source checkout."""

import tomllib
from pathlib import Path

import pyclm


def test_version_matches_pyproject_in_a_checkout():
    pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
    expected = tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"][
        "version"
    ]
    assert pyclm.__version__ == expected
