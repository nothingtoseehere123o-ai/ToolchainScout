"""Conservative, bounded discovery of common project files."""
from __future__ import annotations

import os
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProjectMarker:
    file: str
    ecosystem: str
    required_tools: tuple[str, ...]


# A marker maps to an ecosystem and the tools normally needed to work with it.
# Project wrappers are handled separately so a checked-in wrapper does not
# incorrectly require a globally installed Maven or Gradle executable.
MARKERS: dict[str, tuple[str, tuple[str, ...]]] = {
    "pyproject.toml": ("Python", ("Python",)),
    "requirements.txt": ("Python", ("Python",)),
    "requirements-dev.txt": ("Python", ("Python",)),
    "Pipfile": ("Python", ("Python",)),
    "Pipfile.lock": ("Python", ("Python",)),
    "poetry.lock": ("Python", ("Python",)),
    "uv.lock": ("Python", ("Python",)),
    "setup.py": ("Python", ("Python",)),
    "setup.cfg": ("Python", ("Python",)),
    "package.json": ("Node.js", ("Node.js",)),
    "package-lock.json": ("Node.js", ("Node.js", "npm")),
    "npm-shrinkwrap.json": ("Node.js", ("Node.js", "npm")),
    "pnpm-lock.yaml": ("Node.js", ("Node.js", "pnpm")),
    "yarn.lock": ("Node.js", ("Node.js", "Yarn")),
    "bun.lock": ("Node.js", ("Node.js", "Bun")),
    "bun.lockb": ("Node.js", ("Node.js", "Bun")),
    "pom.xml": ("Java/Maven", ("Java", "Maven")),
    "build.gradle": ("Java/Gradle", ("Java", "Gradle")),
    "build.gradle.kts": ("Java/Gradle", ("Java", "Gradle")),
    "Cargo.toml": ("Rust", ("Rust", "Cargo")),
    "go.mod": ("Go", ("Go",)),
    "Gemfile": ("Ruby", ("Ruby", "Bundler")),
    "composer.json": ("PHP", ("PHP", "Composer")),
    "pubspec.yaml": ("Dart", ("Dart",)),
    "Package.swift": ("Swift", ("Swift",)),
    "CMakeLists.txt": ("C/C++", ("CMake",)),
    "meson.build": ("C/C++", ("Meson",)),
    "Makefile": ("Build system", ("Make",)),
    "Dockerfile": ("Container", ("Docker",)),
    "compose.yaml": ("Container", ("Docker",)),
    "compose.yml": ("Container", ("Docker",)),
    "docker-compose.yml": ("Container", ("Docker",)),
    "docker-compose.yaml": ("Container", ("Docker",)),
}

SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "env",
    "node_modules",
    ".gradle",
    "build",
    "dist",
    "target",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    ".tox",
    ".nox",
    ".idea",
}
MAX_SCAN_DEPTH = 4


def _required_tools(filename: str, parent: Path, ecosystem: str, tools: tuple[str, ...]) -> tuple[str, ...]:
    if ecosystem == "Java/Maven":
        if (parent / "mvnw").is_file() or (parent / "mvnw.cmd").is_file():
            return ("Java",)
    if ecosystem == "Java/Gradle":
        if (parent / "gradlew").is_file() or (parent / "gradlew.bat").is_file():
            return ("Java",)
    return tools


def discover_project(path: str | Path) -> tuple[list[ProjectMarker], list[str]]:
    """Find recognized project markers up to four directory levels deep.

    The scan reads directory entry names only. It does not open project manifests,
    run build scripts, resolve dependencies, follow directory symlinks, or modify files.
    """
    root = Path(path).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Project path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Project path is not a directory: {root}")

    found: list[ProjectMarker] = []
    for current, dirs, filenames in os.walk(root, topdown=True, followlinks=False):
        current_path = Path(current)
        depth = len(current_path.relative_to(root).parts)
        dirs[:] = sorted(
            directory
            for directory in dirs
            if directory not in SKIP_DIRS and not (current_path / directory).is_symlink()
        )
        if depth >= MAX_SCAN_DEPTH:
            dirs[:] = []

        for filename in sorted(filenames):
            relative_file = (current_path / filename).relative_to(root).as_posix()
            if filename.endswith((".csproj", ".fsproj", ".vbproj", ".sln", ".slnx")):
                ecosystem, tools = ".NET", ("dotnet",)
            else:
                definition = MARKERS.get(filename)
                if definition is None:
                    continue
                ecosystem, tools = definition
            required = _required_tools(filename, current_path, ecosystem, tools)
            found.append(
                ProjectMarker(
                    file=relative_file,
                    ecosystem=ecosystem,
                    required_tools=required,
                )
            )

    markers = sorted(found, key=lambda item: (item.ecosystem, item.file))
    ecosystems = sorted({marker.ecosystem for marker in markers})
    return markers, ecosystems


def markers_as_dict(markers: list[ProjectMarker]) -> list[dict[str, object]]:
    """Convert markers to JSON-compatible dictionaries."""
    return [asdict(marker) for marker in markers]
