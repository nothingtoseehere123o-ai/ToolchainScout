# Security Policy

Toolchain Scout is an early-stage, read-only prerequisite diagnostic. It is not a vulnerability scanner and must not be treated as a security certification.

## Reporting a vulnerability

Do not post credentials, access tokens, private keys, or exploitable vulnerability details in public issues. Use GitHub's private vulnerability reporting feature for this repository when available. If private reporting is not enabled, contact the repository maintainer through the private contact method listed on the GitHub profile.

Include the affected version, impact, and a minimal reproduction when it is safe to do so. Do not include secrets or another person's private data.

## Scope

Security reports are particularly relevant to unsafe command execution, path traversal, unintended file reads/writes, secret exposure, and unexpected network activity.

## Execution model

Toolchain Scout does not invoke project-defined build or package scripts. It does invoke executables discovered on the current process's `PATH` using fixed version arguments and `shell=False`. Those executables run with the user's permissions. Users should not run diagnostics with an untrusted `PATH` or untrusted executable shims earlier on `PATH`.
