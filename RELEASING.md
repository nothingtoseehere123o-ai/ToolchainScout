# Publishing and releasing

This project is an alpha source drop. Do not publish it to a package registry until the repository is public, the CI workflow has passed on the supported operating systems, the package name is confirmed available, and the maintainer is ready to support users.

## First GitHub publication

1. Create an empty public GitHub repository named `toolchain-scout`.
2. Add the contents of this source archive to the repository root (the contents inside the `ToolchainScout` folder, not the outer folder itself).
3. Keep the default branch as `main` and allow GitHub Actions to run.
4. Review the Actions results, address any platform-specific failures, and only then publish a GitHub release.

## PyPI trusted publishing (optional)

The `.github/workflows/publish-pypi.yml` workflow is prepared for PyPI Trusted Publishing. Before using it:

1. Confirm that the `toolchain-scout` distribution name is available and does not conflict with another project or mark.
2. Create/claim the project on PyPI through the maintainer's own account.
3. Configure a PyPI Trusted Publisher for the GitHub owner, repository `toolchain-scout`, workflow file `.github/workflows/publish-pypi.yml`, and GitHub environment `pypi`.
4. Review the source and CI results, update the version in `pyproject.toml`, and create a matching Git tag/release such as `v0.1.2a1`.
5. Publish the GitHub release. The workflow runs tests, builds the wheel and source distribution, and only then attempts the PyPI upload using GitHub's OIDC trusted publishing.

Never put a PyPI API token in the repository or GitHub workflow file. Do not publish a release until the project owner has reviewed the final source and understands the ongoing maintenance obligations.
