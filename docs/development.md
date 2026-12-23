# Development and Testing

[Project home](../README.md) · [Documentation](README.md)

Build process, automated testing, development principles and release preparation.

---

## Contents

- [20. Building and Testing](#20-building-and-testing)
- [25. Development Guidelines](#25-development-guidelines)

---

## 20. Building and Testing

### 20.1 Run Automated Tests

```bash
make test
```

Alternatively:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=src \
python3 -B -m unittest discover -s tests -v
```

### 20.2 Build the Application

```bash
make build
```

Alternatively:

```bash
python3 -B build.py
```

### 20.3 Build Process

The release builder performs the following operations:

1. Validate the standard configuration.
2. Validate the optional root configuration when present.
3. Execute automated tests.
4. Create the portable Python application.
5. Verify the portable application version.
6. Validate portable configuration loading.
7. Verify diagnostic guidance availability.
8. Create the versioned release archive.
9. Verify ZIP archive integrity.
10. Publish generated artifacts to `dist/`.
11. Generate SHA-256 checksums.

An existing external runtime configuration is preserved.

### 20.4 Build Artifacts

| Artifact | Purpose |
|---|---|
| `dist/infra-preflight.pyz` | Portable Python application |
| `dist/system-check.yaml` | External runtime configuration |
| `dist/infra-preflight-0.2.0.zip` | Versioned release archive |
| `dist/SHA256SUMS` | Artifact checksum manifest |

### 20.5 Makefile Reference

| Command | Purpose |
|---|---|
| `make test` | Run automated tests |
| `make build` | Build release artifacts |
| `make run` | Run diagnostics |
| `make full` | Run detailed diagnostics |
| `make brief` | Hide expanded diagnostic guidance |
| `make json` | Generate JSON output |
| `make validate` | Validate runtime configuration |
| `make issues` | Display available diagnostic codes |

GNU Make treats nonzero process exit codes as recipe failures.

A successful diagnostic execution with warnings returns exit code `3`.

Use the direct application command when processing diagnostic exit codes in automation.

### 20.6 Testing Scope

The automated test suite covers selected application behavior, including:

- Version comparisons.
- Configuration parsing.
- Configuration validation.
- Configuration migration.
- Diagnostic severity priority.
- Event deduplication.
- Docker API field parsing.
- Remote Docker endpoint rejection.
- Diagnostic guidance.
- Security policies.
- Compatibility matrices.
- Windows output decoding.
- Requirement comparisons.
- Diagnostic statistics.

Mock-based tests should be complemented by integration testing on real target machines.

---

## 25. Development Guidelines

### 25.1 Development Principles

The project follows these principles:

- Preserve read-only diagnostic behavior.
- Keep runtime dependencies minimal.
- Maintain portable execution.
- Provide actionable diagnostic explanations.
- Preserve configuration compatibility where practical.
- Keep compatibility data separate from application logic.
- Distinguish successful checks from unavailable verification.
- Maintain predictable process exit codes.
- Support both human-readable and machine-readable reports.
- Use English for source comments, diagnostic messages and documentation.

### 25.2 Adding a Diagnostic Check

When introducing a new diagnostic check:

1. Define the infrastructure requirement.
2. Select the appropriate subsystem.
3. Identify a read-only information source.
4. Handle missing utilities and permissions.
5. Collect the relevant facts.
6. Compare detected values with configured requirements.
7. Assign a diagnostic severity.
8. Add an actionable guidance entry.
9. Update requirement comparisons where applicable.
10. Add automated tests.
11. Update the configuration reference.
12. Update the changelog.

### 25.3 Recommended Diagnostic Guidance

Diagnostic guidance should provide enough information for an operator to investigate a problem independently.

Include relevant fields such as:

- Meaning.
- Detected value.
- Expected value.
- Configuration key.
- Operational impact.
- Possible causes.
- Relevant packages.
- Diagnostic commands.
- Recommended action.
- Official documentation.

### 25.4 Development Workflow

Create a development branch:

```bash
git switch -c feature/new-diagnostic
```

Run tests:

```bash
make test
```

Build the application:

```bash
make build
```

Validate configuration:

```bash
./preflight --validate-config
```

Review the changes:

```bash
git diff
```

Check for whitespace problems:

```bash
git diff --check
```

### 25.5 Release Checklist

Before publishing a release:

- [ ] Update the package version.
- [ ] Update Python project metadata.
- [ ] Update the changelog.
- [ ] Review compatibility matrices.
- [ ] Validate the standard configuration.
- [ ] Review embedded configuration consistency.
- [ ] Execute automated tests.
- [ ] Test a fresh repository checkout.
- [ ] Build the portable application.
- [ ] Verify generated checksums.
- [ ] Verify console reporting.
- [ ] Verify JSON reporting.
- [ ] Verify configuration migration.
- [ ] Test native Ubuntu.
- [ ] Test Ubuntu on WSL 2.
- [ ] Test environments without Docker.
- [ ] Test environments without NVIDIA hardware.
- [ ] Review documentation.
- [ ] Verify that personal configurations are excluded from release artifacts.

---

[Back to documentation](README.md) · [Project home](../README.md)
