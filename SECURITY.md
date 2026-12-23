# Security Policy

[Project home](README.md) · [Documentation](docs/README.md)

Infra Preflight is a diagnostic utility that inspects local
infrastructure and produces readiness assessments.

## Security Reporting

Please avoid publishing sensitive security information,
credentials, private infrastructure details or exploitable
vulnerability information in public issues.

Use GitHub private vulnerability reporting when it is available
for this repository.

If private reporting is unavailable, contact the repository
maintainer through an appropriate private channel before sharing
sensitive technical details.

For ordinary configuration problems and diagnostic failures,
use the public issue tracker.

[Issue tracker](https://github.com/SeregaCodit/infra-preflight/issues)

## Information to Include

When applicable, provide:

- Application version.
- Operating system and kernel version.
- Execution environment.
- Description of the security concern.
- Expected behavior.
- Observed behavior.
- A minimal reproduction.
- Relevant sanitized diagnostic output.
- Potential impact.

## Sensitive Information

Before sharing diagnostic reports, remove:

- Credentials and tokens.
- Private network addresses where necessary.
- Sensitive hostnames.
- Personal filesystem paths.
- Private repository URLs.
- Confidential hardware identifiers.
- Environment-specific secrets.

## Diagnostic Behavior

Normal diagnostic execution is designed to avoid intentional
system configuration changes.

External utilities may interact with operating system services,
hardware drivers and local system interfaces.

Run diagnostics using the account intended for deployment.

Review privileged commands and recommendations independently
before executing them.

## Release Integrity

Download application artifacts from trusted project releases.

Verify available checksums before execution.

A checksum verifies consistency with the supplied reference.
Distribution authenticity also depends on the trustworthiness
of the release source.

## Security Documentation

- [Security policies and privacy](docs/security.md)
- [Diagnostic limitations](docs/diagnostics.md)
- [Docker diagnostics](docs/docker.md)
- [WSL 2 considerations](docs/wsl.md)
- [Troubleshooting](docs/troubleshooting.md)

## Project Status

Infra Preflight is under active development.

Security response timelines and long-term maintenance guarantees
have not yet been established.

---

[Project home](README.md)
