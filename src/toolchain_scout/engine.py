"""Combine machine tool discovery with project marker analysis."""
from __future__ import annotations

from pathlib import Path

from toolchain_scout.checks import check_tools
from toolchain_scout.project import discover_project


TOOL_ALIASES: dict[str, set[str]] = {
    "Python": {"Python", "Python 3"},
}


def scan_project(path: str | Path) -> dict[str, object]:
    """Create a local prerequisite report; this does not validate a build."""
    markers, ecosystems = discover_project(path)
    tools = check_tools()
    available = {tool.name for tool in tools if tool.available}
    requirements = sorted({name for marker in markers for name in marker.required_tools})

    missing: list[str] = []
    for required in requirements:
        accepted_names = TOOL_ALIASES.get(required, {required})
        if not accepted_names.intersection(available):
            missing.append(required)

    if not markers:
        status = "no-supported-project-markers"
    elif missing:
        status = "needs-attention"
    else:
        status = "ready-for-review"

    return {
        "schema_version": 1,
        "path": str(Path(path).expanduser().resolve()),
        "ecosystems": ecosystems,
        "markers": [
            {
                "file": marker.file,
                "ecosystem": marker.ecosystem,
                "required_tools": list(marker.required_tools),
            }
            for marker in markers
        ],
        "tools": [
            {
                "name": tool.name,
                "executable": tool.executable,
                "available": tool.available,
                "version": tool.version,
                "path": tool.path,
                "detail": tool.detail,
            }
            for tool in tools
        ],
        "required_tools": requirements,
        "missing_tools": missing,
        "status": status,
        "notes": [
            "This is a prerequisite check, not a build, test, or security result.",
            "Toolchain Scout reads project directory names only in this release.",
            "Toolchain Scout does not execute project scripts or modify project files.",
        ],
    }
