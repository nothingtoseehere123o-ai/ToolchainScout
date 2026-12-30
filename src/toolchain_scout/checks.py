"""Read-only discovery of common developer tools."""
from __future__ import annotations

import shutil
import subprocess
from dataclasses import asdict, dataclass
from typing import Iterable


@dataclass(frozen=True)
class ToolCheck:
    name: str
    executable: str
    available: bool
    version: str | None
    path: str | None
    detail: str


TOOL_SPECS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("Git", "git", ("--version",)),
    ("Python", "python", ("--version",)),
    ("Python 3", "python3", ("--version",)),
    ("Node.js", "node", ("--version",)),
    ("npm", "npm", ("--version",)),
    ("pnpm", "pnpm", ("--version",)),
    ("Yarn", "yarn", ("--version",)),
    ("Bun", "bun", ("--version",)),
    ("Java", "java", ("-version",)),
    ("Maven", "mvn", ("--version",)),
    ("Gradle", "gradle", ("--version",)),
    ("Docker", "docker", ("--version",)),
    ("Go", "go", ("version",)),
    ("Rust", "rustc", ("--version",)),
    ("Cargo", "cargo", ("--version",)),
    ("Ruby", "ruby", ("--version",)),
    ("Bundler", "bundle", ("--version",)),
    ("PHP", "php", ("--version",)),
    ("Composer", "composer", ("--version",)),
    ("dotnet", "dotnet", ("--version",)),
    ("Dart", "dart", ("--version",)),
    ("Flutter", "flutter", ("--version",)),
    ("Swift", "swift", ("--version",)),
    ("CMake", "cmake", ("--version",)),
    ("Meson", "meson", ("--version",)),
    ("Make", "make", ("--version",)),
    ("Kotlin", "kotlinc", ("-version",)),
    ("ADB", "adb", ("version",)),
)


def _version(executable: str, args: tuple[str, ...], timeout: float = 2.0) -> str | None:
    """Read a tool's version without invoking a shell or project-provided script."""
    try:
        result = subprocess.run(
            [executable, *args],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
            shell=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None

    output = "\n".join(part for part in (result.stdout, result.stderr) if part)
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    return lines[0][:200] if lines else None


def check_tools(
    specs: Iterable[tuple[str, str, tuple[str, ...]]] = TOOL_SPECS,
) -> list[ToolCheck]:
    """Return tool availability and a best-effort version string."""
    checks: list[ToolCheck] = []
    for name, executable, args in specs:
        path = shutil.which(executable)
        version = _version(path, args) if path else None
        if not path:
            detail = "Not found on PATH"
        elif version:
            detail = "Detected"
        else:
            detail = "Found on PATH; version could not be read"
        checks.append(
            ToolCheck(
                name=name,
                executable=executable,
                available=path is not None,
                version=version,
                path=path,
                detail=detail,
            )
        )
    return checks


def checks_as_dict(checks: Iterable[ToolCheck]) -> list[dict[str, object]]:
    """Convert checks to JSON-compatible dictionaries."""
    return [asdict(check) for check in checks]
