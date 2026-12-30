# Toolchain Scout

**A read-only environment doctor for software projects.**

Toolchain Scout identifies common project markers, checks whether the corresponding developer tools are discoverable on `PATH`, and writes a human-readable or JSON report. It is designed to answer a narrow question: *does this machine appear to have the basic tools this project usually needs?*

> **Alpha status:** Toolchain Scout is an early diagnostic utility. It does not prove that a project builds, tests pass, dependencies resolve, or a machine is secure.

## Quick start

Requires Python 3.10 or newer.

Unpack the source archive, open a terminal in the extracted `ToolchainScout` directory, and run:

```bash
python -m pip install .
toolchain-scout doctor
toolchain-scout scan .
toolchain-scout scan . --format json
```

For editable development:

```bash
python -m pip install -e ".[dev]"
python -m toolchain_scout doctor
python -m toolchain_scout scan /path/to/project --format json
```

A public package-registry release has not been published yet. Until one is announced, install from the source directory as shown above.

## What it detects

- Common runtimes and tools: Git, Python, Node.js and package managers, Java, Maven, Gradle, Docker, Go, Rust/Cargo, Ruby/Bundler, PHP/Composer, .NET, Dart, Flutter, Swift, Kotlin, CMake, Meson, Make, and Android Debug Bridge (ADB).
- Project markers for Python, Java/Maven, Java/Gradle, Node.js, Rust, Go, Ruby, PHP, .NET, Dart, Swift, C/C++, Make, and container projects.
- Maven and Gradle wrappers, so a checked-in wrapper does not require a global Maven or Gradle installation.
- Multiple nested projects, while skipping common dependency/build directories.

The scan is bounded to four directory levels. It reads directory entry names only; it does not parse project files in this alpha release.

## Commands

- `toolchain-scout doctor` checks common developer tools on `PATH`.
- `toolchain-scout scan [PATH]` discovers project markers and compares their usual prerequisites with detected tools.
- `toolchain-scout scan [PATH] --format json` emits a versioned JSON report (`schema_version: 1`).
- `toolchain-scout --version` prints the installed version.

A `ready-for-review` result means only that no inferred prerequisite was missing. It is not a build or test result. `no-supported-project-markers` means Toolchain Scout did not recognize the directory as one of the supported project types.

## Safety and privacy

The alpha scanner:

- does not install software, edit files, change environment variables, or modify `PATH`;
- does not execute project build scripts, package-manager scripts, or project code;
- does not upload files or send telemetry;
- locates common tool executables on `PATH` and invokes each one with a fixed version argument (for example, `--version`), without invoking a shell;
- reads directory names only and skips common generated/dependency directories;
- writes reports to stdout; it does not save a report unless the caller redirects output.

Version checks still launch the executable found on `PATH` with the current user's permissions. A malicious or unexpected executable earlier on `PATH` could run code when invoked; use a trusted development environment and review your `PATH` if that is a concern. The scanner does not launch commands from project manifests or scripts.

The JSON report includes the scanned absolute path and discovered tool paths. Review it before sharing, because those paths may reveal local usernames or directory names.

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
ruff check .
ruff format --check .
```

CI tests Python 3.10–3.13 on Ubuntu, macOS, and Windows.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [SUPPORT.md](SUPPORT.md), [RELEASING.md](RELEASING.md), and the issue templates. Reports with a small reproducible example are especially helpful. New checks must remain read-only and must not execute project-defined code.

## Security

Toolchain Scout is not a vulnerability scanner. See [SECURITY.md](SECURITY.md) for reporting guidance.

## License

MIT. See [LICENSE](LICENSE).
