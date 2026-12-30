from __future__ import annotations

import pytest

from toolchain_scout.project import MAX_SCAN_DEPTH, discover_project


def test_discovers_python_and_node_markers(tmp_path):
    (tmp_path / "pyproject.toml").write_text("[project]\nname='sample'\n", encoding="utf-8")
    (tmp_path / "package.json").write_text('{"name":"sample"}', encoding="utf-8")
    (tmp_path / "pnpm-lock.yaml").write_text("lockfileVersion: '9.0'\n", encoding="utf-8")
    markers, ecosystems = discover_project(tmp_path)
    by_file = {marker.file: marker for marker in markers}
    assert set(by_file) == {"pyproject.toml", "package.json", "pnpm-lock.yaml"}
    assert by_file["pnpm-lock.yaml"].required_tools == ("Node.js", "pnpm")
    assert ecosystems == ["Node.js", "Python"]


def test_preserves_same_marker_in_multiple_projects(tmp_path):
    first = tmp_path / "apps" / "one"
    second = tmp_path / "apps" / "two"
    first.mkdir(parents=True)
    second.mkdir(parents=True)
    (first / "package.json").write_text("{}", encoding="utf-8")
    (second / "package.json").write_text("{}", encoding="utf-8")
    markers, _ = discover_project(tmp_path)
    assert [marker.file for marker in markers] == ["apps/one/package.json", "apps/two/package.json"]


def test_skips_dependency_directories(tmp_path):
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "package.json").write_text("{}", encoding="utf-8")
    markers, ecosystems = discover_project(tmp_path)
    assert markers == []
    assert ecosystems == []


def test_scan_is_bounded_by_depth(tmp_path):
    deep = tmp_path.joinpath(*(["nested"] * (MAX_SCAN_DEPTH + 1)))
    deep.mkdir(parents=True)
    (deep / "pyproject.toml").write_text("[project]", encoding="utf-8")
    markers, _ = discover_project(tmp_path)
    assert markers == []


def test_maven_wrapper_does_not_require_global_maven(tmp_path):
    (tmp_path / "pom.xml").write_text("<project />", encoding="utf-8")
    (tmp_path / "mvnw").write_text("#!/bin/sh\n", encoding="utf-8")
    markers, _ = discover_project(tmp_path)
    marker = next(marker for marker in markers if marker.file == "pom.xml")
    assert marker.required_tools == ("Java",)


def test_missing_path_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        discover_project(tmp_path / "not-here")


def test_file_path_raises(tmp_path):
    file_path = tmp_path / "file.txt"
    file_path.write_text("x", encoding="utf-8")
    with pytest.raises(NotADirectoryError):
        discover_project(file_path)


def test_discovers_additional_language_and_build_markers(tmp_path):
    for filename in ("pubspec.yaml", "Package.swift", "CMakeLists.txt", "meson.build", "Makefile"):
        (tmp_path / filename).write_text("", encoding="utf-8")

    markers, ecosystems = discover_project(tmp_path)
    by_file = {marker.file: marker for marker in markers}

    assert by_file["pubspec.yaml"].required_tools == ("Dart",)
    assert by_file["Package.swift"].required_tools == ("Swift",)
    assert by_file["CMakeLists.txt"].required_tools == ("CMake",)
    assert by_file["meson.build"].required_tools == ("Meson",)
    assert by_file["Makefile"].required_tools == ("Make",)
    assert ecosystems == ["Build system", "C/C++", "Dart", "Swift"]


def test_discovers_dotnet_solution_and_project_files(tmp_path):
    for filename in ("Sample.sln", "Sample.slnx", "Library.fsproj", "App.vbproj"):
        (tmp_path / filename).write_text("", encoding="utf-8")

    markers, ecosystems = discover_project(tmp_path)
    assert len(markers) == 4
    assert ecosystems == [".NET"]
    assert all(marker.required_tools == ("dotnet",) for marker in markers)
