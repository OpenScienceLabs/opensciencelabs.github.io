"""Tests for the internal link checker script."""

import importlib.util
import subprocess

from pathlib import Path
from unittest import mock

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-broken-links-internal.py"
SPEC = importlib.util.spec_from_file_location(
    "check_broken_links_internal", SCRIPT
)
linkcheck = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(linkcheck)


def test_successful_wget_reports_all_links_ok(capsys):
    """A successful wget run reports that all links are ok."""
    with mock.patch("subprocess.run"):
        linkcheck.check_links(ROOT, 8000)
    assert "All links are ok." in capsys.readouterr().out


def test_wget_failure_without_found_section_exits_nonzero(capsys):
    """A wget failure without a Found section fails the check."""
    error = subprocess.CalledProcessError(
        8,
        ["wget"],
        stderr="Connecting to localhost:8000... failed: Connection refused.",
    )
    with mock.patch("subprocess.run", side_effect=error):
        with pytest.raises(SystemExit) as excinfo:
            linkcheck.check_links(ROOT, 8000)
    assert excinfo.value.code == 1
    output = capsys.readouterr().out
    assert "All links are ok." not in output
    assert "Connection refused" in output


def test_wget_failure_with_found_section_reports_broken_links(capsys):
    """A wget failure with a Found section lists the broken links."""
    stderr = (
        "Found 1 broken link:\n"
        "\n"
        "--2026-12-30 00:00:00--  http://localhost:8000/missing/\n"
        "404 Not Found\n"
        "FINISHED\n"
    )
    error = subprocess.CalledProcessError(8, ["wget"], stderr=stderr)
    with mock.patch("subprocess.run", side_effect=error):
        with pytest.raises(SystemExit) as excinfo:
            linkcheck.check_links(ROOT, 8000)
    assert excinfo.value.code == 1
    assert "http://localhost:8000/missing/" in capsys.readouterr().out
