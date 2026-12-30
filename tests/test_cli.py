from __future__ import annotations

import json

from toolchain_scout.cli import main


def test_scan_json_has_schema_version(tmp_path, capsys, monkeypatch):
    (tmp_path / "pyproject.toml").write_text("[project]", encoding="utf-8")
    monkeypatch.setattr("toolchain_scout.engine.check_tools", lambda: [])
    assert main(["scan", str(tmp_path), "--format", "json"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["schema_version"] == 1
    assert result["markers"][0]["file"] == "pyproject.toml"


def test_scan_missing_path_returns_error(tmp_path, capsys):
    assert main(["scan", str(tmp_path / "missing")]) == 2
    assert "does not exist" in capsys.readouterr().err
