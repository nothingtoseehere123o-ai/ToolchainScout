from __future__ import annotations

from toolchain_scout.checks import ToolCheck
from toolchain_scout.engine import scan_project


def test_scan_reports_missing_node_tools(tmp_path, monkeypatch):
    (tmp_path / "package.json").write_text("{}", encoding="utf-8")
    monkeypatch.setattr(
        "toolchain_scout.engine.check_tools",
        lambda: [ToolCheck("Node.js", "node", False, None, None, "Not found on PATH")],
    )
    result = scan_project(tmp_path)
    assert result["schema_version"] == 1
    assert result["required_tools"] == ["Node.js"]
    assert result["missing_tools"] == ["Node.js"]
    assert result["status"] == "needs-attention"


def test_scan_does_not_claim_unknown_folder_is_ready(tmp_path, monkeypatch):
    monkeypatch.setattr("toolchain_scout.engine.check_tools", lambda: [])
    result = scan_project(tmp_path)
    assert result["status"] == "no-supported-project-markers"
