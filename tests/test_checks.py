from __future__ import annotations

import subprocess

from toolchain_scout.checks import _version, check_tools


def test_check_tools_reports_missing_tool(monkeypatch):
    monkeypatch.setattr("toolchain_scout.checks.shutil.which", lambda _name: None)
    checks = check_tools([("Definitely Missing", "toolchain-scout-tool-that-does-not-exist", ("--version",))])
    assert len(checks) == 1
    assert checks[0].available is False
    assert checks[0].version is None
    assert checks[0].detail == "Not found on PATH"


def test_version_reads_stderr(monkeypatch):
    class Result:
        stdout = ""
        stderr = "java version \"21.0.1\""

    monkeypatch.setattr("toolchain_scout.checks.subprocess.run", lambda *_args, **_kwargs: Result())
    assert _version("java", ("-version",)) == 'java version "21.0.1"'


def test_version_handles_timeout(monkeypatch):
    def timeout(*_args, **_kwargs):
        raise subprocess.TimeoutExpired("slow-tool", 2)

    monkeypatch.setattr("toolchain_scout.checks.subprocess.run", timeout)
    assert _version("slow-tool", ("--version",)) is None
