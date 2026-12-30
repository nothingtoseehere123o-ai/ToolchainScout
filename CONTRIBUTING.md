# Contributing to Toolchain Scout

Thank you for considering a contribution.

## Before starting

1. Search existing issues and pull requests for related work.
2. For substantial changes, open an issue first to agree on the user problem and proposed behavior.
3. Keep the scanner read-only. Do not add checks that execute arbitrary project code or package scripts.
4. Add focused tests for new behavior and regression tests for bug fixes.
5. Update user-facing documentation when commands, supported markers, report fields, or safety behavior changes.

## Local setup

```bash
python -m pip install -e ".[dev]"
python -m pytest
ruff check .
ruff format --check .
```

## Useful first contributions

- Add a supported project marker with a focused test.
- Add a platform-specific test case for executable discovery.
- Improve detection of package-manager and build-tool wrappers.
- Report false positives or false negatives with a minimal directory layout.
- Improve CLI readability or JSON schema documentation.

## Pull request checklist

- [ ] The change addresses one clearly described problem.
- [ ] Tests cover the changed behavior.
- [ ] Ruff checks pass.
- [ ] Documentation is updated where needed.
- [ ] No secrets, credentials, private machine data, or unnecessary logs are included.
- [ ] The change does not silently modify a user's machine or project.
- [ ] The change does not execute project-defined scripts.
