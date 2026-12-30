# Changelog

## 0.1.2a1 — unreleased alpha

- Added Dart, Swift, C/C++, Make, and additional .NET project detection.
- Added discovery checks for Flutter, Kotlin, ADB, and additional build tools.
- Configured pytest to import the source package directly from a fresh checkout.
- Expanded ignored generated and IDE directories during scans.

## 0.1.1a1 — unreleased alpha

- Preserve marker paths for multiple nested packages with the same filename.
- Bound project discovery to four directory levels and skip additional generated directories.
- Add package-manager and container marker detection.
- Respect Maven and Gradle wrappers when inferring global tool requirements.
- Improve version output handling for tools that write to stderr.
- Add a versioned JSON report and distinguish unknown projects from projects with no inferred missing tools.
- Expand tests and improve privacy/safety documentation.

## 0.1.0 — initial alpha source

- Initial read-only toolchain and project marker prototype.
