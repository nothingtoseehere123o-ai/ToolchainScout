# Roadmap

This roadmap is a direction, not a promise or schedule. Priorities should follow user feedback and verified defects.

## 0.1 — trustworthy baseline

- [x] Read-only toolchain discovery
- [x] Project marker detection
- [x] Text and versioned JSON output
- [x] Bounded nested-project discovery
- [x] Cross-platform CI configuration
- [ ] Real-world false-positive and false-negative reports

## 0.2 — better diagnostics

- [ ] Parse declared runtime/version constraints safely
- [ ] Explain why each prerequisite was inferred
- [ ] Detect package-manager and lockfile mismatches
- [ ] Add stable machine-readable schema documentation and compatibility tests
- [ ] Add SARIF only if users demonstrate a concrete workflow need

## 0.3 — integrations

- [ ] GitHub Actions integration
- [ ] Pre-commit integration
- [ ] Reusable diagnostic API
- [ ] VS Code task/extension prototype

## Later — only after validated demand

- [ ] Optional remediation plans with explicit user approval
- [ ] Reproducible environment profiles
- [ ] Team policy checks
- [ ] Plugin API for ecosystem-specific checks
- [ ] Desktop UI

## Non-goals for the initial releases

- No autonomous execution of arbitrary project scripts
- No silent package installation or machine changes
- No telemetry by default
- No claim that prerequisite presence proves a project is secure or buildable
