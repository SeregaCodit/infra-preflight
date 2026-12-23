# Contributing to Infra Preflight

[Project home](README.md) · [Documentation](docs/README.md)

Bug reports, contribution requirements, development workflow and pull requests.

---

## Contents

- [27. Contributing](#27-contributing)

---

## 27. Contributing

Contributions are welcome through GitHub issues and pull requests.

Repository:

https://github.com/SeregaCodit/infra-preflight

### 27.1 Reporting a Problem

Include the following information where applicable:

- Infra Preflight version.
- Python version.
- Operating system.
- Linux kernel version.
- Native Linux or WSL environment.
- Docker Engine version.
- NVIDIA driver version.
- Relevant configuration settings.
- Diagnostic code.
- Expected behavior.
- Actual behavior.
- Steps to reproduce.

Remove sensitive infrastructure details before submitting public reports.

[Open an issue](https://github.com/SeregaCodit/infra-preflight/issues)

### 27.2 Submitting Changes

1. Fork the repository.
2. Create a dedicated development branch.
3. Implement the proposed changes.
4. Add automated tests.
5. Update relevant documentation.
6. Run the complete test suite.
7. Verify the portable build.
8. Submit a pull request.

### 27.3 Contribution Requirements

Contributions should:

- Preserve existing diagnostic behavior where practical.
- Avoid unnecessary external dependencies.
- Maintain read-only behavior for normal diagnostics.
- Handle unavailable commands and insufficient permissions.
- Include appropriate tests.
- Preserve meaningful exit codes.
- Document configuration changes.
- Use English for code comments and documentation.

---

## Development Documentation

- [Development and testing](docs/development.md)
- [Application architecture](docs/architecture.md)
- [Configuration reference](docs/configuration.md)
- [Security reporting](SECURITY.md)

---

[Back to documentation](docs/README.md) · [Project home](README.md)
