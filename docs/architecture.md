# Architecture and Project Objectives

[Project home](../README.md) · [Documentation](README.md)

Project objectives, capabilities, internal architecture and module responsibilities.

---

## Contents

- [1. Project Objectives](#1-project-objectives)
- [2. Main Features](#2-main-features)
- [5. Project Structure](#5-project-structure)

---

## 1. Project Objectives

Deploying containerized AI applications frequently requires verification of multiple independent infrastructure components.

A computer may have sufficient physical hardware while still being unable to satisfy deployment requirements because of configuration problems, incompatible software versions, missing drivers, or virtualization restrictions.

Common examples include:

- Docker Engine installed but inaccessible to the current user.
- Docker packages originating from an older Ubuntu release.
- NVIDIA hardware detected without an operational driver.
- NVIDIA drivers installed for a different kernel.
- NVIDIA Container Toolkit missing.
- Insufficient GPU memory.
- Insufficient memory allocated to WSL 2.
- Docker API incompatibility.
- Missing CPU instruction set extensions.
- Insufficient filesystem capacity.
- Unsupported or unavailable kernel security mechanisms.
- Pending operating system maintenance.
- Incomplete package management operations.

Infra Preflight provides a single diagnostic entry point for evaluating these conditions.

The main objectives are:

1. Collect relevant infrastructure information.
2. Compare detected values with configurable requirements.
3. Identify deployment blockers.
4. Explain the impact of detected problems.
5. Provide commands for further investigation.
6. Produce a consistent infrastructure readiness assessment.
7. Support integration with automated deployment workflows.
8. Avoid automatic system modifications.

### Diagnostic workflow

```mermaid
flowchart TD
    A["Load configuration"] --> B["Validate configuration"]
    B --> C["Collect system information"]
    C --> D["Inspect Docker and GPU"]
    D --> E["Evaluate requirements"]
    E --> F["Generate diagnostic guidance"]
    F --> G["Calculate subsystem statuses"]
    G --> H["Generate final report"]
    H --> I["Return exit code"]
```

---

## 2. Main Features

### 2.1 Operating System

- Ubuntu distribution detection.
- Distribution version detection.
- Linux kernel version comparison.
- CPU architecture verification.
- Native Linux and WSL environment detection.
- Installed kernel discovery.
- Reboot requirement inspection.
- Package management diagnostics.
- Repository suite inspection.
- Distribution and package compatibility diagnostics.

### 2.2 Hardware Resources

- CPU model detection.
- Logical CPU availability.
- AVX2 availability.
- Total system memory.
- Available system memory.
- Swap capacity.
- Filesystem detection.
- Available storage capacity.
- Docker storage filesystem inspection.

### 2.3 Linux Infrastructure

- Linux namespaces.
- Control groups.
- Cgroups v2 controllers.
- IPv4 forwarding status.
- AppArmor availability.
- Seccomp availability.
- Secure Boot inspection where supported.

### 2.4 Docker

- Docker CLI detection.
- Docker Engine API connectivity.
- Docker Engine version comparison.
- Docker API version comparison.
- Docker Compose detection.
- Docker Buildx detection.
- Docker Engine operating system.
- Docker Engine architecture.
- Docker-visible CPU resources.
- Docker-visible memory.
- Docker storage driver.
- Docker data root.
- Docker cgroup version.
- Default container runtime.
- Registered container runtimes.

### 2.5 NVIDIA GPU

- NVIDIA GPU discovery.
- GPU model identification.
- Driver version detection.
- GPU memory capacity.
- Available GPU memory.
- GPU memory utilization.
- Minimum GPU count verification.
- NVIDIA Container Toolkit detection.
- NVIDIA runtime registration.
- NVIDIA CDI discovery.
- CUDA driver compatibility baseline comparison.

### 2.6 WSL 2

- Automatic WSL environment detection.
- WSL package version discovery.
- Manual WSL version override.
- Windows physical memory inspection.
- Windows disk capacity inspection.
- WSL-visible resource assessment.
- Environment-specific diagnostic recommendations.

### 2.7 Reporting

- Three logging levels.
- Human-readable console reports.
- JSON reports.
- Configurable terminal colors.
- Requirement comparison tables.
- Subsystem status summaries.
- Diagnostic event statistics.
- Verification coverage.
- Deployment recommendations.
- Process exit codes.
- Individual diagnostic code explanations.

---

## 5. Project Structure

The following structure represents a typical project directory after building the application.

```text
infra-preflight/
├── .gitignore
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── docs/
│   ├── README.md
│   ├── installation.md
│   ├── configuration.md
│   ├── cli-reference.md
│   ├── diagnostics.md
│   ├── docker.md
│   ├── nvidia.md
│   ├── wsl.md
│   ├── security.md
│   ├── automation.md
│   ├── troubleshooting.md
│   ├── architecture.md
│   ├── development.md
│   ├── roadmap.md
│   └── references.md
├── CHANGELOG.md
├── Makefile
├── build.py
├── preflight
├── pyproject.toml
├── configs/
│   └── default.yaml
├── src/
│   └── infra_preflight/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── common.py
│       ├── config.py
│       ├── compatibility.py
│       ├── docker.py
│       ├── environment.py
│       ├── gpu.py
│       ├── guidance.py
│       ├── reporting.py
│       ├── security.py
│       ├── system.py
│       ├── system-check.yaml
│       └── compatibility/
│           ├── ubuntu.json
│           └── nvidia.json
├── tests/
│   ├── test_preflight.py
│   ├── test_guidance.py
│   ├── test_v020.py
│   ├── test_rename.py
│   └── test_documentation.py
└── dist/
    ├── infra-preflight.pyz
    ├── system-check.yaml
    ├── infra-preflight-0.2.0.zip
    └── SHA256SUMS
```

The `dist/` directory is generated locally and excluded from version control.

### 5.1 Module Responsibilities

| Module | Responsibility |
|---|---|
| `__init__.py` | Package version |
| `__main__.py` | Python module entry point |
| `cli.py` | Command-line interface and diagnostic orchestration |
| `common.py` | Shared utilities, report management and version comparisons |
| `config.py` | Configuration parsing, validation and migration |
| `compatibility.py` | Compatibility data access |
| `system.py` | Operating system, hardware and infrastructure checks |
| `environment.py` | Environment-specific diagnostics and CDI inspection |
| `docker.py` | Docker Engine and plugin diagnostics |
| `gpu.py` | NVIDIA GPU and driver diagnostics |
| `security.py` | Security mechanism assessment |
| `guidance.py` | Diagnostic explanations and recommendations |
| `reporting.py` | Console reports, comparisons and structured summaries |
| `build.py` | Testing, packaging and release generation |
| `preflight` | Portable application launcher |

### 5.2 Architecture

```mermaid
flowchart TD
    A["Command-line interface"] --> B["Configuration"]
    B --> C["Diagnostic orchestrator"]

    C --> D["System"]
    C --> E["Environment"]
    C --> F["Docker"]
    C --> G["GPU"]
    C --> H["Security"]

    D --> I["Report"]
    E --> I
    F --> I
    G --> I
    H --> I

    J["Compatibility data"] --> D
    J --> G

    I --> K["Diagnostic guidance"]
    K --> L["Reporting"]

    L --> M["Console"]
    L --> N["JSON"]
    L --> O["Exit code"]
```

---

[Back to documentation](README.md) · [Project home](../README.md)
