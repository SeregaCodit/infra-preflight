# Infra Preflight

**Infrastructure readiness diagnostics for Linux, Docker, GPU and AI workloads.**

[![Release](https://img.shields.io/github/v/release/SeregaCodit/infra-preflight?include_prereleases)](https://github.com/SeregaCodit/infra-preflight/releases)
[![Downloads](https://img.shields.io/github/downloads/SeregaCodit/infra-preflight/total)](https://github.com/SeregaCodit/infra-preflight/releases)
[![Last Commit](https://img.shields.io/github/last-commit/SeregaCodit/infra-preflight)](https://github.com/SeregaCodit/infra-preflight/commits/main/)
[![Issues](https://img.shields.io/github/issues/SeregaCodit/infra-preflight)](https://github.com/SeregaCodit/infra-preflight/issues)

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Ubuntu](https://img.shields.io/badge/Ubuntu-supported-orange)
![WSL](https://img.shields.io/badge/WSL-2-blue)
![Docker](https://img.shields.io/badge/Docker-supported-2496ED)
![NVIDIA](https://img.shields.io/badge/NVIDIA-supported-76B900)
![Dependencies](https://img.shields.io/badge/Python_dependencies-none-green)

---

## Overview

Infra Preflight is a portable, configuration-driven infrastructure diagnostic utility for evaluating computer readiness before deploying Docker-based applications, local AI agents, language models, and GPU-accelerated workloads.

It collects system information, compares detected capabilities against configurable requirements, identifies incompatibilities, and provides actionable diagnostic guidance.

The application is designed for repeatable infrastructure assessments on new computers, existing installations, and recently upgraded operating systems.

Typical use cases include:

- Preparing a new AI workstation.
- Evaluating a laptop for local AI development.
- Verifying infrastructure after an Ubuntu upgrade.
- Checking Docker Engine compatibility.
- Diagnosing NVIDIA driver and container integration problems.
- Comparing hardware resources against application requirements.
- Evaluating resource allocation inside WSL 2.
- Automating infrastructure readiness checks.
- Preparing infrastructure for deployment of AI agent teams.

Infra Preflight originated as an infrastructure diagnostic component of the **HermesBase** project and evolved into an independent deployment readiness utility.

### Project information

| Property | Value |
|---|---|
| Current version | 0.2.0 |
| Configuration schema | 2.0 |
| JSON report schema | 2.0 |
| Language | Python |
| Minimum Python version | 3.10 |
| External Python runtime dependencies | None |
| Primary platforms | Ubuntu Linux, Ubuntu on WSL 2 |
| Configuration format | Restricted YAML |
| Output formats | Console, JSON |
| Diagnostic behavior | Read-only |
| Internet connection during diagnostics | Not required |
| Docker image required | No |
| Root privileges required | No |
| Development status | Early development |

---
## Download

[**Download Infra Preflight**](https://github.com/SeregaCodit/infra-preflight/releases)

Current public preview: **v0.2.0**

| Artifact | Description | Download |
|---|---|---|
| `infra-preflight.pyz` | Standalone portable application | [Download](https://github.com/SeregaCodit/infra-preflight/releases/download/v0.2.0/infra-preflight.pyz) |
| `system-check.yaml` | Standard configuration | [Download](https://github.com/SeregaCodit/infra-preflight/releases/download/v0.2.0/system-check.yaml) |
| `infra-preflight-0.2.0.zip` | Complete release distribution | [Download](https://github.com/SeregaCodit/infra-preflight/releases/download/v0.2.0/infra-preflight-0.2.0.zip) |
| `SHA256SUMS` | Artifact checksums | [Download](https://github.com/SeregaCodit/infra-preflight/releases/download/v0.2.0/SHA256SUMS) |

---

## Quick Start

Infra Preflight requires Python 3.10 or later.

The portable application requires no additional Python packages,
Docker images, or application installation.

### Download the portable application

```bash
mkdir -p ~/infra-preflight

cd ~/infra-preflight

VERSION="v0.2.0"

BASE_URL="https://github.com/SeregaCodit/infra-preflight/releases/download/${VERSION}"

curl -fLO "${BASE_URL}/infra-preflight.pyz"

curl -fLO "${BASE_URL}/system-check.yaml"

curl -fLO "${BASE_URL}/SHA256SUMS"
```

### Verify downloaded files

```bash
sha256sum --ignore-missing -c SHA256SUMS
```

Confirm that both downloaded files are reported as `OK`.

### Validate the configuration

```bash
python3 infra-preflight.pyz --validate-config
```

### Run infrastructure diagnostics

```bash
python3 infra-preflight.pyz
```

### Show warnings and errors

```bash
python3 infra-preflight.pyz --log-level 2
```

### Show critical issues only

```bash
python3 infra-preflight.pyz --log-level 1
```

### Generate a JSON report

```bash
python3 infra-preflight.pyz --format json
```

> [!NOTE]
> The portable application contains an embedded default configuration.
> An external YAML file is optional and allows customization of deployment requirements.

> [!IMPORTANT]
> The standard configuration targets a GPU workstation with at least
> 16 GiB of system memory and 16 GiB of GPU memory.
> Review these requirements before evaluating a laptop or a smaller system.

---

## Example Output

```text
INFRASTRUCTURE REQUIREMENTS

Component              Detected          Required         Status
Operating system       26.04             22.04            PASS
Logical CPUs           20                8                PASS
AVX2                   True              True             PASS
Total RAM              15.62 GiB         10 GiB           PASS
Available RAM          14.37 GiB         6 GiB            PASS
Docker Engine          29.9.2            27.0             PASS
Docker API             1.56              1.44             PASS
Docker Compose         5.6.1             2.24             PASS
Maximum GPU VRAM       7.996 GiB         6 GiB            PASS
NVIDIA Toolkit         1.20.3            1.17             PASS

SUBSYSTEM STATUS

SYSTEM                 PASSED
CPU                    PASSED
MEMORY                 PASSED
STORAGE                PASSED
DOCKER                 PASSED
GPU                    PASSED
NETWORK                PASSED
SECURITY               WARNING

[RESULT] READY_WITH_WARNINGS
[DEPLOYMENT] REVIEW_REQUIRED
Exit code: 3
```

The example uses customized laptop requirements.

---

## Build from Source

---
## Build from Source

### 1. Clone the repository

```bash
git clone https://github.com/SeregaCodit/infra-preflight.git

cd infra-preflight
```

### 2. Check Python

```bash
python3 --version
```

Python 3.10 or later is required.

### 3. Build the application

```bash
python3 -B build.py
```

Alternatively, if GNU Make is installed:

```bash
make build
```

The build process validates the configuration, executes automated tests, and creates the portable application and release archive.

### 4. Validate the configuration

```bash
./preflight --config configs/default.yaml --validate-config
```

Expected output:

```text
[OK] Configuration valid. Effective schema: 2.0
```

### 5. Run diagnostics

```bash
./preflight --config configs/default.yaml --log-level 3
```

For a shorter report:

```bash
./preflight --config configs/default.yaml --log-level 2
```

For a compact list of detected issues:

```bash
./preflight --config configs/default.yaml --log-level 2 --brief
```

### 6. Review the result

The final section of the report contains the infrastructure assessment and deployment recommendation.

Example:

```text
[RESULT] READY_WITH_WARNINGS
[DEPLOYMENT] REVIEW_REQUIRED
Exit code: 3
```

| Result | Meaning |
|---|---|
| `READY` | Configured infrastructure requirements passed |
| `READY_WITH_WARNINGS` | Review detected warnings before deployment |
| `INCOMPATIBLE` | One or more configured requirements are violated |
| `FAILED` | Diagnostic errors were detected |
| `INCOMPLETE` | Additional verification is required |

> [!IMPORTANT]
> The standard configuration represents a GPU workstation with at least 16 GiB of RAM and 16 GiB of GPU memory.
>
> Adjust the configuration to match the requirements of your actual workload before using the result as a deployment decision.

> [!NOTE]
> Infrastructure readiness does not guarantee successful application deployment.
> Infra Preflight 0.2.0 does not execute containers, perform CUDA computations, or load AI models.

---

## Table of Contents

- [1. Project Objectives](#1-project-objectives)
- [2. Main Features](#2-main-features)
- [3. Supported Environments](#3-supported-environments)
- [4. Installation and Distribution](#4-installation-and-distribution)
- [5. Project Structure](#5-project-structure)
- [6. Command-Line Interface](#6-command-line-interface)
- [7. Configuration](#7-configuration)
- [8. Configuration Reference](#8-configuration-reference)
- [9. Security Policies](#9-security-policies)
- [10. Logging and Output](#10-logging-and-output)
- [11. Diagnostic Statuses](#11-diagnostic-statuses)
- [12. Exit Codes](#12-exit-codes)
- [13. Diagnostic Guidance](#13-diagnostic-guidance)
- [14. Ubuntu Diagnostics](#14-ubuntu-diagnostics)
- [15. Docker Diagnostics](#15-docker-diagnostics)
- [16. NVIDIA and CUDA](#16-nvidia-and-cuda)
- [17. WSL 2 Support](#17-wsl-2-support)
- [18. Compatibility Matrices](#18-compatibility-matrices)
- [19. JSON and Automation](#19-json-and-automation)
- [20. Building and Testing](#20-building-and-testing)
- [21. Updating the Application](#21-updating-the-application)
- [22. Troubleshooting](#22-troubleshooting)
- [23. Security and Privacy](#23-security-and-privacy)
- [24. Known Limitations](#24-known-limitations)
- [25. Development Guidelines](#25-development-guidelines)
- [26. Roadmap](#26-roadmap)
- [27. Contributing](#27-contributing)
- [28. References](#28-references)

---

# 1. Project Objectives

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

## Diagnostic workflow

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

# 2. Main Features

## 2.1 Operating System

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

## 2.2 Hardware Resources

- CPU model detection.
- Logical CPU availability.
- AVX2 availability.
- Total system memory.
- Available system memory.
- Swap capacity.
- Filesystem detection.
- Available storage capacity.
- Docker storage filesystem inspection.

## 2.3 Linux Infrastructure

- Linux namespaces.
- Control groups.
- Cgroups v2 controllers.
- IPv4 forwarding status.
- AppArmor availability.
- Seccomp availability.
- Secure Boot inspection where supported.

## 2.4 Docker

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

## 2.5 NVIDIA GPU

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

## 2.6 WSL 2

- Automatic WSL environment detection.
- WSL package version discovery.
- Manual WSL version override.
- Windows physical memory inspection.
- Windows disk capacity inspection.
- WSL-visible resource assessment.
- Environment-specific diagnostic recommendations.

## 2.7 Reporting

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

# 3. Supported Environments

Infra Preflight primarily targets Ubuntu-based environments.

| Environment | Status |
|---|---|
| Native Ubuntu Linux | Target environment |
| Ubuntu on WSL 2 | Target environment |
| Ubuntu virtual machines | Subject to exposed capabilities |
| WSL 1 | Unsuitable for the intended local Docker infrastructure |
| Other Linux distributions | Limited or unverified support |
| Native Windows Python | Unsupported |
| macOS | Unsupported |

The application should be executed from a Linux terminal.

For Windows systems, execute it inside the Ubuntu WSL 2 distribution.

## 3.1 Application Requirements

The diagnostic application requires:

- Python 3.10 or later.
- A Linux environment.
- Access to relevant system information.
- Standard Linux command-line utilities.

Additional utilities may be required for individual diagnostic operations.

| Utility | Purpose |
|---|---|
| `python3` | Application execution |
| `bash` | Repository launcher |
| `git` | Repository cloning and updates |
| `make` | Optional development commands |
| `dpkg-query` | Installed package inspection |
| `dpkg` | Package management diagnostics |
| `findmnt` | Filesystem inspection |
| `docker` | Docker Engine diagnostics |
| `nvidia-smi` | NVIDIA GPU diagnostics |
| `nvidia-ctk` | NVIDIA CDI inspection |
| `wsl.exe` | WSL version discovery |
| `powershell.exe` | Windows resource discovery |

The application can be used to identify missing infrastructure components.

Docker and NVIDIA software do not need to be installed simply to start the diagnostic application.

Missing required components may result in failed, incompatible, or incomplete diagnostic results.

## 3.2 Standard Infrastructure Requirements

The standard workstation configuration defines the following minimum requirements.

| Component | Minimum requirement |
|---|---|
| Operating system | Ubuntu 22.04 |
| Architecture | AMD64 |
| Linux kernel | 5.15 |
| WSL package, when applicable | 2.1.5 |
| Logical CPUs | 8 |
| AVX2 | Required |
| Total RAM | 16 GiB |
| Available RAM | 8 GiB |
| Free storage | 50 GiB |
| Docker Engine | 27.0 |
| Docker API | 1.44 |
| Docker Compose | 2.24 |
| Docker Buildx | Required |
| Cgroups | v2 |
| Docker CPUs | 8 |
| Docker memory | 16 GiB |
| NVIDIA GPUs | 1 |
| GPU memory | 16 GiB |
| Available GPU memory | 8 GiB |
| NVIDIA Container Toolkit | 1.17 |
| NVIDIA container integration | Required |
| Target CUDA | 12.8 |

These values describe the requirements of the supplied workstation configuration.

They are configurable and should be reviewed for each deployment.

---

# 4. Installation and Distribution

Infra Preflight supports several execution methods.

| Method | Recommended use |
|---|---|
| Git repository | Development and regular updates |
| Portable `.pyz` application | Infrastructure diagnostics on target machines |
| Generated release ZIP | Offline distribution |
| Direct source execution | Development and debugging |
| Editable Python installation | Python development environments |

## 4.1 Git Repository

Clone the repository:

```bash
git clone https://github.com/SeregaCodit/infra-preflight.git
```

Enter the project directory:

```bash
cd infra-preflight
```

Build the application:

```bash
python3 -B build.py
```

Verify the version:

```bash
./preflight --version
```

Expected output:

```text
0.2.0
```

Run diagnostics:

```bash
./preflight
```

The repository launcher executes the generated portable application located inside `dist/`.

A fresh Git checkout requires a build before using the launcher.

## 4.2 Portable Application

After a successful build, the portable application is available at:

```text
dist/infra-preflight.pyz
```

The external runtime configuration is available at:

```text
dist/system-check.yaml
```

Copy these two files to the target computer.

Open a terminal in the destination directory and execute:

```bash
python3 infra-preflight.pyz
```

To produce a full report:

```bash
python3 infra-preflight.pyz --log-level 3
```

To select a configuration explicitly:

```bash
python3 infra-preflight.pyz \
    --config system-check.yaml
```

The portable application contains its own Python modules and embedded standard configuration.

An installed Python interpreter is still required.

No additional Python runtime packages are necessary.

## 4.3 Generated Release Archive

The build process generates a versioned archive.

```text
dist/infra-preflight-0.2.0.zip
```

Extract the archive:

```bash
unzip infra-preflight-0.2.0.zip
```

Enter the extracted directory:

```bash
cd infra-preflight-0.2.0
```

Run diagnostics:

```bash
./preflight
```

If execution permissions were lost during extraction:

```bash
bash preflight
```

The generated release archive includes:

- Source code.
- Portable application.
- Automated tests.
- Build utilities.
- Standard configuration.
- Documentation.
- Changelog.

> [!IMPORTANT]
> GitHub's **Code → Download ZIP** downloads the repository sources.
> Run `python3 -B build.py` after extracting that archive.
>
> The ZIP generated by `build.py` already includes the portable application.

## 4.4 Direct Source Execution

The application can run directly from the repository without creating a portable build.

```bash
PYTHONPATH=src \
python3 -B -m infra_preflight \
    --config configs/default.yaml \
    --log-level 3
```

This method is useful when developing or debugging changes.

## 4.5 Optional Python Package Installation

Developers may install Infra Preflight into a virtual environment.

Create the environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install the project:

```bash
python3 -m pip install -e .
```

Execute the installed command:

```bash
infra-preflight --config configs/default.yaml
```

Editable installation may require Python build dependencies.

## 4.6 Artifact Integrity

The build process creates a checksum manifest:

```text
dist/SHA256SUMS
```

Verify generated artifacts:

```bash
cd dist

sha256sum -c SHA256SUMS
```

The manifest includes checksums for:

- The portable application.
- The generated release ZIP.
- The external runtime configuration.

Editing the external configuration changes its checksum.

Rebuilding regenerates the local checksum manifest.

Checksum verification requires a trusted reference manifest when verifying externally distributed artifacts.

---

# 5. Project Structure

The following structure represents a typical project directory after building the application.

```text
infra-preflight/
├── .gitignore
├── README.md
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
│   └── test_rename.py
└── dist/
    ├── infra-preflight.pyz
    ├── system-check.yaml
    ├── infra-preflight-0.2.0.zip
    └── SHA256SUMS
```

The `dist/` directory is generated locally and excluded from version control.

## 5.1 Module Responsibilities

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

## 5.2 Architecture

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

# 6. Command-Line Interface

## 6.1 General Syntax

Repository launcher:

```bash
./preflight [OPTIONS]
```

Portable application:

```bash
python3 infra-preflight.pyz [OPTIONS]
```

Direct source execution:

```bash
PYTHONPATH=src python3 -B -m infra_preflight [OPTIONS]
```

Installed Python package:

```bash
infra-preflight [OPTIONS]
```

## 6.2 Argument Reference

| Argument | Value | Description |
|---|---|---|
| `--help` | None | Display available arguments |
| `--version` | None | Display application version |
| `--config` | File path | Select an external configuration |
| `--log-level` | `1`, `2`, `3` | Override console logging level |
| `--format` | `console`, `json` | Select output format |
| `--color` | `auto`, `always`, `never` | Select terminal color behavior |
| `--passive` | None | Disable selected active diagnostics |
| `--wsl-version` | Version | Override detected WSL package version |
| `--validate-config` | None | Validate configuration without running diagnostics |
| `--brief` | None | Hide expanded diagnostic guidance |
| `--explain` | Diagnostic code | Display an individual diagnostic explanation |
| `--list-issues` | None | List known diagnostic codes |

## 6.3 Display Help

```bash
./preflight --help
```

## 6.4 Display Version

```bash
./preflight --version
```

## 6.5 Select a Configuration

```bash
./preflight --config configs/default.yaml
```

A configuration may be located outside the project directory.

```bash
./preflight --config "$HOME/my-preflight.yaml"
```

## 6.6 Full Diagnostic Report

```bash
./preflight --log-level 3
```

Includes system information, diagnostic events, requirement comparisons, subsystem statuses, statistics and verification coverage.

## 6.7 Warnings and Errors

```bash
./preflight --log-level 2
```

Includes:

- Warnings.
- Errors.
- Incompatibilities.
- Skipped checks.
- Final assessment.

## 6.8 Critical Issues Only

```bash
./preflight --log-level 1
```

Includes errors, incompatibilities and the final assessment.

## 6.9 Compact Diagnostic Report

```bash
./preflight --log-level 2 --brief
```

The `--brief` argument hides extended explanations while preserving diagnostic messages.

## 6.10 JSON Report

```bash
./preflight --format json
```

## 6.11 Disable Terminal Colors

```bash
./preflight --color never
```

## 6.12 Passive Diagnostics

```bash
./preflight --passive
```

Passive mode reduces active interaction with Docker, NVIDIA and Windows interoperability components.

Some required capabilities may remain unverified.

## 6.13 Override WSL Version

```bash
./preflight --wsl-version 3.0.5.0
```

Use this option when automatic WSL package version discovery is unavailable.

## 6.14 Validate Configuration

```bash
./preflight \
    --config configs/default.yaml \
    --validate-config
```

## 6.15 Explain a Diagnostic Code

```bash
./preflight --explain APPARMOR
```

## 6.16 List Diagnostic Codes

```bash
./preflight --list-issues
```

Filter available Docker-related guidance:

```bash
./preflight --list-issues | grep -i docker
```

## 6.17 Combine Arguments

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 3 \
    --color never
```

Another example:

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 2 \
    --brief
```

---

# 7. Configuration

Infra Preflight uses a restricted YAML configuration format.

The configuration defines deployment requirements and diagnostic behavior.

Separate configurations can be maintained for different machines, applications and workloads.

## 7.1 Configuration Resolution

Configuration selection follows this priority:

1. Explicit configuration supplied through `--config`.
2. External `system-check.yaml` beside the application entry point.
3. Embedded default configuration.

For the repository launcher, the portable application is located inside `dist/`.

Its automatic external configuration is therefore:

```text
dist/system-check.yaml
```

## 7.2 Configuration Locations

| File | Purpose |
|---|---|
| `configs/default.yaml` | Standard workstation configuration and portable build source |
| `configs/my-machine.yaml` | User-created configuration |
| `dist/system-check.yaml` | External portable runtime configuration |
| `src/infra_preflight/system-check.yaml` | Python package configuration resource |
| `system-check.yaml` | Optional root configuration or generated archive template |

The repository launcher does not automatically select the root `system-check.yaml`.

Select it explicitly when required:

```bash
./preflight --config system-check.yaml
```

## 7.3 Create a Custom Configuration

Create a local copy of the standard configuration:

```bash
cp -n configs/default.yaml configs/my-machine.yaml
```

Edit the file:

```bash
nano configs/my-machine.yaml
```

Validate the configuration:

```bash
./preflight \
    --config configs/my-machine.yaml \
    --validate-config
```

Run diagnostics:

```bash
./preflight \
    --config configs/my-machine.yaml
```

## 7.4 Multiple Machine Configurations

A local configuration directory may contain several independent files.

```text
configs/
├── default.yaml
├── desktop.yaml
├── laptop-wsl.yaml
├── development.yaml
└── production.yaml
```

Run desktop diagnostics:

```bash
./preflight --config configs/desktop.yaml
```

Run laptop diagnostics:

```bash
./preflight --config configs/laptop-wsl.yaml
```

Personal configuration files are excluded from Git by the repository's default `.gitignore` rules, except for explicitly tracked files and permitted example directories.

## 7.5 Change the Default Runtime Configuration

After reviewing and validating a custom configuration, it can be selected as the portable application's local default.

```bash
cp configs/my-machine.yaml dist/system-check.yaml
```

This command replaces the current external runtime configuration.

Subsequent executions can use:

```bash
./preflight
```

The build process preserves an existing `dist/system-check.yaml`.

## 7.6 Configuration Schema

Current schema:

```yaml
version: "2.0"
```

Configuration schema versions and application versions are maintained independently.

The application supports in-memory migration of compatible schema `1.0` configurations.

Migration does not modify the original configuration file.

New configurations should use schema `2.0`.

## 7.7 Supported YAML Syntax

Infra Preflight uses a restricted YAML parser implemented with the Python standard library.

Supported features include:

- Nested mappings.
- Two-space indentation.
- Double-quoted strings.
- Non-negative integers.
- Boolean values.
- Null values.
- Full-line comments.

Example:

```yaml
logging:
  level: 3
  color: "auto"

cpu:
  min_threads: 8
  require_avx2: true
```

Use quoted strings for version numbers.

Correct:

```yaml
min_version: "27.0"
```

Incorrect:

```yaml
min_version: 27.0
```

Avoid:

- Tabs.
- Inline comments.
- YAML anchors.
- YAML aliases.
- Lists.
- Multiline strings.
- Floating-point values.
- Custom YAML tags.
- Unknown configuration keys.

Configuration files must contain all required configuration sections and keys.

Configuration fragments shown in this documentation illustrate individual settings. Apply them to a complete configuration file.

---

# 8. Configuration Reference

## 8.1 Standard Configuration

The standard configuration is available in [configs/default.yaml](configs/default.yaml).

```yaml
version: "2.0"

logging:
  level: 3
  color: "auto"

system:
  os: "ubuntu"
  architecture: "amd64"
  min_version: "22.04"
  min_kernel: "5.15"
  allow_wsl: true
  min_wsl_version: "2.1.5"

cpu:
  min_threads: 8
  require_avx2: true

memory:
  min_total_gib: 16
  min_available_gib: 8
  min_swap_gib: 0

storage:
  path: "/"
  min_free_gib: 50

docker:
  required: true
  min_version: "27.0"
  min_api: "1.44"
  require_compose: true
  min_compose: "2.24"
  require_buildx: true
  require_cgroups_v2: true
  min_cpu: 8
  min_ram_gib: 16

gpu:
  required: true
  min_count: 1
  min_vram_gib: 16
  min_free_vram_gib: 8
  min_driver: null
  require_toolkit: true
  min_toolkit: "1.17"
  require_runtime: true
  target_cuda: "12.8"
  require_host_cuda: false

security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"

wsl:
  auto_detect_version: true
  inspect_windows_resources: true

diagnostics:
  docker_api: true
  nvidia_smi: true
  check_kernel: true
  check_reboot: true
  check_packages: true
  check_repositories: true
  check_dpkg: true
  check_network: true
  check_security: true
```

## 8.2 Logging

| Parameter | Type | Description |
|---|---|---|
| `logging.level` | Integer | Default console logging level |
| `logging.color` | String | Terminal color policy |

Available color policies:

- `auto`
- `always`
- `never`

## 8.3 Operating System

| Parameter | Type | Description |
|---|---|---|
| `system.os` | String | Required operating system identifier |
| `system.architecture` | String | Required CPU architecture |
| `system.min_version` | String | Minimum operating system version |
| `system.min_kernel` | String | Minimum Linux kernel version |
| `system.allow_wsl` | Boolean | Permit WSL environments |
| `system.min_wsl_version` | String | Minimum WSL package version |

Example:

```yaml
system:
  os: "ubuntu"
  architecture: "amd64"
  min_version: "22.04"
  min_kernel: "5.15"
  allow_wsl: true
  min_wsl_version: "2.1.5"
```

The WSL package requirement applies to WSL environments.

## 8.4 CPU

| Parameter | Type | Description |
|---|---|---|
| `cpu.min_threads` | Integer | Minimum logical CPU count |
| `cpu.require_avx2` | Boolean | Require AVX2 instruction support |

Logical CPU count may differ from physical CPU core count.

Virtual machines and WSL environments may expose fewer CPU resources than the physical host.

## 8.5 Memory

| Parameter | Type | Description |
|---|---|---|
| `memory.min_total_gib` | Integer | Minimum visible total RAM |
| `memory.min_available_gib` | Integer | Minimum currently available RAM |
| `memory.min_swap_gib` | Integer | Minimum swap capacity |

Available memory can change between diagnostic executions.

A system may satisfy the total memory requirement while failing the available memory requirement.

## 8.6 Storage

| Parameter | Type | Description |
|---|---|---|
| `storage.path` | String | Absolute filesystem path |
| `storage.min_free_gib` | Integer | Minimum free storage capacity |

Example:

```yaml
storage:
  path: "/"
  min_free_gib: 50
```

Applications storing models or datasets on a separate filesystem should use the relevant storage path.

Example:

```yaml
storage:
  path: "/mnt/models"
  min_free_gib: 200
```

The selected path must exist and be accessible to the diagnostic user.

## 8.7 Docker

| Parameter | Type | Description |
|---|---|---|
| `docker.required` | Boolean | Require Docker infrastructure |
| `docker.min_version` | String | Minimum Docker Engine version |
| `docker.min_api` | String | Minimum Docker API version |
| `docker.require_compose` | Boolean | Require Docker Compose |
| `docker.min_compose` | String | Minimum Docker Compose version |
| `docker.require_buildx` | Boolean | Require Docker Buildx |
| `docker.require_cgroups_v2` | Boolean | Require cgroups v2 |
| `docker.min_cpu` | Integer | Minimum Docker-visible logical CPUs |
| `docker.min_ram_gib` | Integer | Minimum Docker-visible RAM |

Docker-visible resources are evaluated separately from Linux host resources.

This distinction is particularly important in virtualized environments.

## 8.8 NVIDIA GPU

| Parameter | Type | Description |
|---|---|---|
| `gpu.required` | Boolean | Require NVIDIA GPU infrastructure |
| `gpu.min_count` | Integer | Minimum detected GPU count |
| `gpu.min_vram_gib` | Integer | Minimum GPU memory capacity on a single GPU |
| `gpu.min_free_vram_gib` | Integer | Minimum available GPU memory |
| `gpu.min_driver` | String or null | Explicit minimum NVIDIA driver version |
| `gpu.require_toolkit` | Boolean | Require NVIDIA Container Toolkit |
| `gpu.min_toolkit` | String | Minimum NVIDIA Container Toolkit version |
| `gpu.require_runtime` | Boolean | Require NVIDIA container integration |
| `gpu.target_cuda` | String | Target CUDA version |
| `gpu.require_host_cuda` | Boolean | Require host CUDA installation |

Example:

```yaml
gpu:
  required: true
  min_count: 1
  min_vram_gib: 6
  min_free_vram_gib: 5
  min_driver: null
  require_toolkit: true
  min_toolkit: "1.17"
  require_runtime: true
  target_cuda: "12.8"
  require_host_cuda: false
```

## 8.9 WSL

| Parameter | Type | Description |
|---|---|---|
| `wsl.auto_detect_version` | Boolean | Attempt automatic WSL package version discovery |
| `wsl.inspect_windows_resources` | Boolean | Inspect Windows physical resources through interoperability |

These settings control WSL-specific information collection.

## 8.10 Diagnostic Controls

| Parameter | Description |
|---|---|
| `diagnostics.docker_api` | Enable Docker Engine API inspection |
| `diagnostics.nvidia_smi` | Enable NVIDIA-SMI diagnostics |
| `diagnostics.check_kernel` | Enable additional kernel diagnostics |
| `diagnostics.check_reboot` | Inspect reboot requirements |
| `diagnostics.check_packages` | Inspect installed packages |
| `diagnostics.check_repositories` | Inspect package repositories |
| `diagnostics.check_dpkg` | Inspect package management consistency |
| `diagnostics.check_network` | Inspect network configuration |
| `diagnostics.check_security` | Inspect security mechanisms |

Disabling diagnostics may reduce verification coverage.

## 8.11 Resource Units

Memory and storage requirements use binary units.

| Unit | Bytes |
|---|---:|
| KiB | 1,024 |
| MiB | 1,048,576 |
| GiB | 1,073,741,824 |

Examples:

| Reported value | Approximate GiB |
|---|---:|
| 6,144 MiB | 6.000 |
| 8,188 MiB | 7.996 |
| 8,192 MiB | 8.000 |
| 16,384 MiB | 16.000 |
| 24,576 MiB | 24.000 |

A GPU marketed as an 8 GB device may report slightly less than 8 GiB of usable memory.

A strict requirement of 8 GiB can therefore fail on a device reporting 8,188 MiB.

Set requirements according to the actual memory needs of the workload.

---

# 9. Security Policies

Infra Preflight supports configurable security assessment policies.

```yaml
security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"
```

## 9.1 Available Policies

| Policy | Behavior |
|---|---|
| `off` | Disable the corresponding policy assessment |
| `info` | Report informational findings |
| `warning` | Report a warning |
| `error` | Treat the finding as an error |
| `incompatible` | Treat the finding as an infrastructure incompatibility |

## 9.2 AppArmor

AppArmor provides application confinement through Linux kernel security policies.

Docker can use AppArmor profiles to restrict container access to host resources.

Diagnostic commands:

```bash
cat /sys/module/apparmor/parameters/enabled
```

```bash
cat /proc/cmdline
```

```bash
docker info --format '{{json .SecurityOptions}}'
```

If available:

```bash
sudo aa-status
```

Installing AppArmor user-space utilities alone does not guarantee kernel support.

## 9.3 Seccomp

Seccomp restricts the system calls available to processes.

Inspect available seccomp actions:

```bash
cat /proc/sys/kernel/seccomp/actions_avail
```

Inspect Docker security options:

```bash
docker info --format '{{json .SecurityOptions}}'
```

Kernel seccomp availability does not independently establish that a specific container uses the intended seccomp policy.

## 9.4 Secure Boot

Secure Boot may affect the ability to load unsigned kernel modules.

On supported native Ubuntu installations, inspect the status manually with:

```bash
mokutil --sb-state
```

Windows host Secure Boot status is not automatically established by the WSL diagnostics in version 0.2.0.

## 9.5 Development Policy

```yaml
security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"
```

## 9.6 Strict Policy Example

```yaml
security:
  apparmor: "incompatible"
  seccomp: "incompatible"
  secure_boot: "warning"
```

Security policies should reflect the requirements of the intended deployment environment.

---

# 10. Logging and Output

## 10.1 Logging Levels

Infra Preflight provides three logging levels.

| Category | Level 1 | Level 2 | Level 3 |
|---|:---:|:---:|:---:|
| System information | No | No | Yes |
| Informational events | No | No | Yes |
| Successful checks | No | No | Yes |
| Warnings | No | Yes | Yes |
| Errors | Yes | Yes | Yes |
| Incompatibilities | Yes | Yes | Yes |
| Skipped checks | No | Yes | Yes |
| Requirement comparison table | No | No | Yes |
| Detailed subsystem summary | No | No | Yes |
| Diagnostic statistics | No | No | Yes |
| Verification coverage | No | No | Yes |
| Final result | Yes | Yes | Yes |
| Deployment assessment | Yes | Yes | Yes |

### Level 1

```bash
./preflight --log-level 1
```

Recommended for critical issue reporting.

### Level 2

```bash
./preflight --log-level 2
```

Recommended for regular infrastructure maintenance.

### Level 3

```bash
./preflight --log-level 3
```

Recommended for initial assessments, troubleshooting, and infrastructure documentation.

## 10.2 Logging Priority

The command-line logging level overrides the selected configuration.

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 2
```

The selected configuration remains unchanged.

Logging levels affect presentation and preserve the configured deployment requirements.

## 10.3 Output Differences Between Configurations

Ubuntu and WSL 2 use the same console reporting rules.

Different configurations can produce significantly different report layouts when their logging levels differ.

In the current repository:

- `configs/default.yaml` specifies logging level 3.
- `src/infra_preflight/system-check.yaml` specifies logging level 3.
- The portable build embeds `configs/default.yaml`.
- An existing `dist/system-check.yaml` is preserved during subsequent builds.

Use an explicit logging level when comparing machines or configurations.

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 3
```

```bash
./preflight \
    --config configs/my-machine.yaml \
    --log-level 3
```

## 10.4 Brief Mode

```bash
./preflight --log-level 2 --brief
```

Brief mode hides expanded diagnostic explanations.

It does not change the logging level or remove the level 3 report tables.

## 10.5 Terminal Colors

Automatic detection:

```bash
./preflight --color auto
```

Always enable colors:

```bash
./preflight --color always
```

Disable colors:

```bash
./preflight --color never
```

## 10.6 Example Requirement Comparison

Illustrative output:

```text
INFRASTRUCTURE REQUIREMENTS

Component              Detected          Required         Status
Operating system       26.04             22.04            PASS
Linux kernel           6.18              5.15             PASS
Logical CPUs           20                8                PASS
AVX2                   True              True             PASS
Total RAM              15.62 GiB         10 GiB           PASS
Available RAM          14.37 GiB         6 GiB            PASS
Docker Engine          29.9.2            27.0             PASS
Docker API             1.56              1.44             PASS
Docker CPUs            20                8                PASS
Docker RAM             15.62 GiB         10 GiB           PASS
Docker Compose         5.6.1             2.24             PASS
GPU count              1                 1                PASS
Maximum GPU VRAM       7.996 GiB         6 GiB            PASS
NVIDIA Toolkit         1.20.3            1.17             PASS
```

The comparison table presents collected measurements and configured requirements.

Diagnostic events and the overall assessment should be reviewed alongside the table.

## 10.7 Diagnostic Statistics

Example:

```text
DIAGNOSTIC EVENT STATISTICS

INFO                           1
OK                             12
WARN                           1
ERROR                          0
INCOMPATIBLE                   0
SKIPPED                        0
```

Statistics count diagnostic events.

Several requirement comparisons may pass without generating separate `OK` events.

Consequently, the number of successful requirement rows may differ from the number of successful diagnostic events.

---

# 11. Diagnostic Statuses

## 11.1 Event Types

| Event | Meaning |
|---|---|
| `INFO` | Informational diagnostic event |
| `OK` | Successful diagnostic check |
| `WARN` | Potential issue requiring review |
| `ERROR` | Diagnostic or infrastructure error |
| `INCOMPATIBLE` | Configured requirement violation |
| `SKIPPED` | Required verification could not be completed |

## 11.2 Subsystem Statuses

The application evaluates the following subsystems:

| Subsystem | Responsibility |
|---|---|
| `SYSTEM` | Operating system, kernel and package consistency |
| `CPU` | CPU resources and instruction sets |
| `MEMORY` | System memory and swap |
| `STORAGE` | Filesystem capacity |
| `DOCKER` | Docker infrastructure |
| `GPU` | GPU, driver and container integration |
| `NETWORK` | Network configuration |
| `SECURITY` | Security mechanisms |

Possible subsystem statuses:

- `PASSED`
- `WARNING`
- `FAILED`
- `INCOMPATIBLE`
- `INCOMPLETE`

Example:

```text
SUBSYSTEM STATUS

SYSTEM                         PASSED
CPU                            PASSED
MEMORY                         PASSED
STORAGE                        PASSED
DOCKER                         PASSED
GPU                            PASSED
NETWORK                        PASSED
SECURITY                       WARNING
```

## 11.3 Overall Status Priority

When multiple findings occur, the overall result follows this priority.

| Priority | Status |
|---:|---|
| 1 | `INCOMPATIBLE` |
| 2 | `FAILED` |
| 3 | `INCOMPLETE` |
| 4 | `READY_WITH_WARNINGS` |
| 5 | `READY` |

A higher-priority status determines the overall result.

Individual findings remain available in the diagnostic report.

## 11.4 Deployment Assessment

| Infrastructure result | Deployment assessment |
|---|---|
| `READY` | `READY_FOR_PREPARATION` |
| `READY_WITH_WARNINGS` | `REVIEW_REQUIRED` |
| `INCOMPATIBLE` | `BLOCKED` |
| `FAILED` | `BLOCKED` |
| `INCOMPLETE` | `VERIFICATION_REQUIRED` |

## 11.5 Verification Coverage

Version 0.2.0 reports the following verification boundaries:

```text
VERIFICATION COVERAGE

container_execution            NOT_TESTED
gpu_container_access           NOT_TESTED
cuda_computation               NOT_TESTED
application_deployment         NOT_TESTED
```

A successful infrastructure assessment establishes that the evaluated requirements passed.

Additional integration tests are required to confirm actual workload execution.

---

# 12. Exit Codes

Infra Preflight returns process exit codes suitable for shell scripts and automation.

| Exit code | Status | Meaning |
|---:|---|---|
| `0` | `READY` | Infrastructure requirements passed |
| `1` | `FAILED` | Diagnostic errors detected |
| `2` | `INCOMPATIBLE` | Infrastructure requirements violated |
| `3` | `READY_WITH_WARNINGS` | Manual review required |
| `4` | `INCOMPLETE` | Additional verification required |
| `64` | Configuration or lookup error | Invalid configuration or unknown diagnostic code |

Check the exit code immediately after execution:

```bash
./preflight --log-level 2 --brief

echo $?
```

Informational commands return zero upon success.

Invalid command-line arguments may also produce an `argparse` exit code of `2`.

Automation requiring precise error classification should inspect structured JSON output and process error messages.

---

# 13. Diagnostic Guidance

Infra Preflight includes a diagnostic guidance catalog.

The purpose of this catalog is to help operators understand and investigate infrastructure problems without reading the application source code.

A detailed diagnostic explanation may include:

- Meaning.
- Detected value.
- Expected value.
- Configuration key.
- Operational impact.
- Possible causes.
- Relevant packages.
- Diagnostic commands.
- Recommended actions.
- Official documentation.

## 13.1 Example Warning

```text
[WARN] [SECURITY] [APPARMOR] AppArmor disabled

  Meaning:
    AppArmor is a Linux security mechanism that restricts
    application and container access to system resources.

  Detected:
    Disabled (kernel reports N)

  Expected:
    AppArmor enabled when supported

  Configuration:
    security.apparmor

  Impact:
    Docker containers cannot use AppArmor protection
    provided by this kernel.

  Diagnostic commands:
    - cat /sys/module/apparmor/parameters/enabled
    - cat /proc/cmdline
    - sudo aa-status

  Recommendation:
    Verify kernel support and Docker security options.
    Review whether the deployment requires AppArmor.
```

## 13.2 Example Incompatibility

```text
[INCOMPATIBLE] [MEMORY] [MemTotal]
MemTotal: 15.62 GiB below requirement

  Detected:
    15.62 GiB

  Expected:
    At least 16 GiB

  Configuration:
    memory.min_total_gib

  Impact:
    Model loading or concurrent agent execution may
    exceed memory capacity.
```

## 13.3 Look Up an Individual Diagnostic

```bash
./preflight --explain APPARMOR
```

JSON representation:

```bash
./preflight --explain APPARMOR --format json
```

## 13.4 Discover Available Diagnostic Codes

```bash
./preflight --list-issues
```

## 13.5 Common Diagnostic Areas

| Diagnostic code | Investigation area |
|---|---|
| `APPARMOR` | Linux application confinement |
| `MemTotal` | Total visible system memory |
| `ENGINE_RAM` | Docker-visible memory |
| `VRAM` | GPU memory requirements |
| `GPU_RUNTIME` | NVIDIA container runtime integration |

Use `--list-issues` to inspect the guidance catalog available in the current application version.

Diagnostic guidance provides investigation steps and recommendations.

The diagnostic application does not automatically execute remediation commands.

---

# 14. Ubuntu Diagnostics

## 14.1 Operating System

Inspect distribution information manually:

```bash
cat /etc/os-release
```

Inspect the running kernel:

```bash
uname -r
```

Inspect architecture:

```bash
uname -m
```

## 14.2 Installed Kernels

After distribution upgrades, the running kernel may differ from newly installed kernels.

Inspect available kernel module directories:

```bash
ls -1 /lib/modules/
```

Inspect installed kernel packages:

```bash
dpkg-query -W 'linux-image-*'
```

Inspect the active kernel:

```bash
uname -r
```

Kernel selection and compatibility should be reviewed when:

- The distribution has recently been upgraded.
- A new kernel has been installed.
- NVIDIA modules fail to load.
- The running kernel differs from the expected deployment kernel.
- A reboot is pending.

WSL uses a kernel managed separately from the Ubuntu distribution's normal kernel packages.

## 14.3 Package Consistency

Inspect installed Docker-related packages:

```bash
dpkg-query -W \
    docker-ce \
    docker-ce-cli \
    docker-compose-plugin \
    docker-buildx-plugin \
    containerd.io
```

Package versions may contain distribution-specific identifiers.

Example:

```text
5:28.1.1-1~ubuntu.20.04~focal
```

A package carrying an Ubuntu 20.04 identifier on a newer distribution warrants investigation.

The package may continue to function, but its origin and compatibility should be reviewed.

## 14.4 Package Management State

Inspect incomplete package operations:

```bash
dpkg --audit
```

Review installed package states:

```bash
dpkg -l
```

## 14.5 Reboot Requirements

Inspect the standard Ubuntu reboot indicator:

```bash
if [ -f /var/run/reboot-required ]; then
    cat /var/run/reboot-required
fi
```

Inspect related package information:

```bash
if [ -f /var/run/reboot-required.pkgs ]; then
    cat /var/run/reboot-required.pkgs
fi
```

The absence of these indicators does not guarantee that every installed component is currently active.

## 14.6 Repository Inspection

Ubuntu repositories can use traditional `.list` files or deb822 `.sources` files.

Inspect configured repositories:

```bash
ls -la /etc/apt/sources.list.d/
```

Inspect known package origins:

```bash
apt-cache policy
```

Third-party repositories may use different suite naming conventions.

A repository using `/` as its suite may represent a flat repository and should be evaluated according to its actual configuration.

---

# 15. Docker Diagnostics

Infra Preflight evaluates Docker infrastructure through local command-line and Docker Engine API information.

The application does not require a local Docker image.

An empty Docker image inventory does not prevent normal infrastructure diagnostics.

## 15.1 Docker CLI

```bash
command -v docker
```

```bash
docker --version
```

## 15.2 Docker Engine

```bash
docker version
```

```bash
docker info
```

A functioning Docker CLI does not guarantee access to Docker Engine.

The current user must have appropriate access to the selected local Docker endpoint.

## 15.3 Docker API

Inspect Docker version information:

```bash
docker version --format '{{json .}}'
```

Relevant values include:

- Docker CLI version.
- Docker Engine version.
- Client API version.
- Server API version.
- Minimum supported server API version.

The effective API version must satisfy the configured requirement.

## 15.4 Docker Compose

```bash
docker compose version
```

```bash
docker compose version --short
```

## 15.5 Docker Buildx

```bash
docker buildx version
```

## 15.6 Docker Resources

Inspect CPU availability:

```bash
docker info --format '{{.NCPU}}'
```

Inspect memory:

```bash
docker info --format '{{.MemTotal}}'
```

Inspect Docker storage:

```bash
docker info --format '{{.DockerRootDir}}'
```

Inspect storage driver:

```bash
docker info --format '{{.Driver}}'
```

Inspect cgroup version:

```bash
docker info --format '{{.CgroupVersion}}'
```

## 15.7 Docker Runtimes

Inspect available runtimes:

```bash
docker info --format \
    '{{range $name, $value := .Runtimes}}{{$name}} {{end}}'
```

Example:

```text
io.containerd.runc.v2 nvidia runc
```

Inspect the default runtime:

```bash
docker info --format '{{.DefaultRuntime}}'
```

A default runtime of `runc` can coexist with a registered NVIDIA runtime.

## 15.8 Docker Permissions

Inspect user identity:

```bash
id
```

Inspect socket permissions:

```bash
ls -l /var/run/docker.sock
```

Inspect the selected Docker context:

```bash
docker context show
```

Inspect the context configuration:

```bash
docker context inspect
```

Docker socket access has significant security implications.

Review access requirements before changing group membership or socket permissions.

## 15.9 Docker Storage

Docker may store its data on a separate filesystem.

Inspect the configured data root:

```bash
docker info --format '{{.DockerRootDir}}'
```

Inspect the corresponding filesystem:

```bash
df -h /var/lib/docker
```

A custom Docker data root may require a different path.

The Docker filesystem should have sufficient capacity for:

- Container images.
- Image layers.
- Writable container layers.
- Volumes.
- Build caches.
- Model downloads.
- Application data.
- Logs.

---

# 16. NVIDIA and CUDA

GPU-enabled container workloads depend on several independent infrastructure components.

```mermaid
flowchart TD
    A["NVIDIA GPU"] --> B["NVIDIA driver"]
    B --> C["GPU visibility"]
    C --> D["NVIDIA Container Toolkit"]
    D --> E["Runtime or CDI integration"]
    E --> F["Container GPU access"]
    F --> G["CUDA workload"]
```

Infra Preflight evaluates the available infrastructure information.

Actual GPU access from a running container and CUDA workload execution remain separate verification steps.

## 16.1 GPU Discovery

Run:

```bash
nvidia-smi
```

Inspect structured GPU information:

```bash
nvidia-smi \
    --query-gpu=index,name,driver_version,memory.total,memory.free \
    --format=csv
```

Example:

```text
index, name, driver_version, memory.total, memory.free
0, NVIDIA GeForce RTX 4060 Laptop GPU, 621.01, 8188 MiB, 7956 MiB
```

## 16.2 GPU Memory

Infra Preflight reports GPU memory in MiB and GiB.

Illustrative output:

```text
GPU 0
  Model: NVIDIA GeForce RTX 4060 Laptop GPU
  Driver: 621.01
  Total VRAM: 8188 MiB (7.996 GiB)
  Free VRAM: 7956 MiB (7.770 GiB)
  Used VRAM: 232 MiB
  Free ratio: 97.17%
```

GPU memory requirements depend on:

- Model size.
- Model quantization.
- Context length.
- KV cache requirements.
- Batch size.
- Concurrent requests.
- GPU offloading.
- Other applications using the GPU.

The diagnostic application does not calculate the exact memory requirements of a particular AI model.

## 16.3 Multiple GPUs

The configured single-GPU memory requirement is important for workloads that must fit on one device.

Two GPUs with 8 GiB each do not automatically satisfy a single-GPU requirement of 16 GiB.

Distributed inference and multi-GPU model splitting require workload-specific validation.

## 16.4 NVIDIA Driver

Inspect the active driver:

```bash
nvidia-smi \
    --query-gpu=driver_version \
    --format=csv,noheader
```

On native Ubuntu, inspect loaded kernel modules:

```bash
lsmod | grep nvidia
```

Inspect driver module information:

```bash
modinfo nvidia
```

An installed NVIDIA utility package does not guarantee an operational NVIDIA kernel driver.

## 16.5 CUDA Compatibility

The target CUDA version is configured through:

```yaml
gpu:
  target_cuda: "12.8"
```

The application compares the detected driver against compatibility data associated with the target CUDA major version.

The report may contain:

```text
target_cuda              12.8
cuda_driver_minimum      528.33
cuda_driver_detected     621.01
cuda_compatibility_mode  MINOR_VERSION_BASELINE
```

The example represents a Windows driver baseline used for a WSL environment.

CUDA minor-version compatibility has limitations.

A passing baseline comparison does not guarantee support for every CUDA feature, PTX compilation workflow, framework release, or container image.

Consult the official NVIDIA compatibility documentation for workload-specific requirements.

## 16.6 NVIDIA Container Toolkit

Inspect installed packages:

```bash
dpkg -l | grep -Ei 'nvidia-container|libnvidia-container'
```

Inspect toolkit availability:

```bash
command -v nvidia-ctk
```

Inspect the version:

```bash
nvidia-ctk --version
```

An operational NVIDIA driver and NVIDIA Container Toolkit serve different purposes.

The driver provides GPU access to the operating system.

The container toolkit provides integration required by supported container runtimes.

## 16.7 Container Device Interface

CDI provides a mechanism for describing devices available to container runtimes.

Inspect available NVIDIA CDI devices:

```bash
nvidia-ctk cdi list
```

Inspect specification directories:

```bash
ls -la /etc/cdi/ /var/run/cdi/ 2>/dev/null
```

Inspect Docker CDI information:

```bash
docker info | grep -i -A 8 CDI
```

Possible example:

```text
nvidia.com/gpu=all
```

The existence of a CDI directory alone does not establish successful GPU integration.

A valid device specification and compatible runtime configuration are required.

## 16.8 Host CUDA Toolkit

GPU-accelerated Docker applications commonly provide CUDA user-space libraries inside their container images.

In such deployments, a complete host CUDA development toolkit may be unnecessary.

The standard configuration uses:

```yaml
gpu:
  require_host_cuda: false
```

Enable this requirement when the deployment depends on host-side CUDA development tools.

---

# 17. WSL 2 Support

Infra Preflight includes environment-specific diagnostics for Ubuntu running inside Windows Subsystem for Linux.

## 17.1 Automatic WSL Detection

The application detects WSL through Linux environment and kernel information.

Typical kernel identification:

```text
6.18.58.1-microsoft-standard-WSL2
```

The WSL package version, Linux kernel version and Ubuntu distribution version are independent values.

Example:

| Component | Example version |
|---|---|
| Windows | Windows 11 |
| WSL package | 3.0.5.0 |
| WSL Linux kernel | 6.18.58.1 |
| Ubuntu | 26.04 |

## 17.2 Automatic WSL Version Discovery

When enabled, the application attempts to execute:

```bash
wsl.exe --version
```

Configuration:

```yaml
wsl:
  auto_detect_version: true
  inspect_windows_resources: true
```

When automatic discovery is unavailable, provide the version manually:

```bash
./preflight --wsl-version 3.0.5.0
```

## 17.3 Windows Resource Inspection

When supported and enabled, Windows PowerShell interoperability provides information about:

- Physical Windows memory.
- Fixed Windows disk identifiers.
- Disk capacity.
- Available disk space.

These values provide additional context for interpreting Linux resource availability.

## 17.4 WSL Memory Allocation

Physical Windows memory and WSL-visible memory can differ significantly.

Example:

| Resource | Capacity |
|---|---:|
| Installed physical RAM | 24 GB |
| Windows-visible physical RAM | 23.71 GiB |
| WSL-visible RAM | 15.62 GiB |
| Docker-visible RAM | 15.62 GiB |

A configuration requiring 16 GiB of RAM may fail in this environment.

Both memory and Docker memory requirements can fail because of the same WSL allocation limit.

The two requirements do not represent a combined allocation of 32 GiB.

WSL resource allocation can be reviewed through:

```text
%UserProfile%\.wslconfig
```

Changes to WSL allocation settings may require restarting WSL.

A WSL shutdown can interrupt running distributions and container workloads.

Infra Preflight does not change WSL settings or restart WSL.

## 17.5 WSL Storage

WSL virtual disk capacity can differ from the physical free storage available on Windows.

Example:

| Filesystem | Free capacity |
|---|---:|
| WSL root filesystem | 922.4 GiB |
| Windows C drive | 300.82 GiB |

The virtual filesystem may report a larger available capacity than the physical backing storage can currently provide.

Version 0.2.0 does not automatically identify which Windows volume contains the active WSL virtual disk.

Review physical storage capacity before downloading large models or container images.

## 17.6 WSL GPU Architecture

GPU acceleration inside WSL depends on the Windows NVIDIA driver and WSL GPU integration.

The absence of native Ubuntu NVIDIA kernel modules inside WSL does not independently indicate a GPU failure.

Relevant commands:

```bash
nvidia-smi
```

```bash
ls -la /dev/dxg
```

```bash
docker info
```

Driver installation and troubleshooting procedures differ between native Ubuntu and Ubuntu running inside WSL.

## 17.7 WSL Security

Some Linux security features may be unavailable or configured differently in WSL.

Example:

```text
[WARN] [SECURITY] [APPARMOR] AppArmor disabled
```

Review:

- Kernel support.
- Docker security options.
- Deployment isolation requirements.
- Application trust boundaries.
- Security policy requirements.

A security warning should be evaluated according to the intended workload.

## 17.8 Laptop Configuration Example

The following example targets a laptop with approximately 16 GiB of WSL-visible memory and an NVIDIA GPU with approximately 8 GiB of VRAM.

Create a configuration:

```bash
cp -n configs/default.yaml configs/laptop-wsl.yaml
```

Edit it:

```bash
nano configs/laptop-wsl.yaml
```

Example configuration:

```yaml
version: "2.0"

logging:
  level: 3
  color: "auto"

system:
  os: "ubuntu"
  architecture: "amd64"
  min_version: "22.04"
  min_kernel: "5.15"
  allow_wsl: true
  min_wsl_version: "2.1.5"

cpu:
  min_threads: 8
  require_avx2: true

memory:
  min_total_gib: 10
  min_available_gib: 6
  min_swap_gib: 0

storage:
  path: "/"
  min_free_gib: 50

docker:
  required: true
  min_version: "27.0"
  min_api: "1.44"
  require_compose: true
  min_compose: "2.24"
  require_buildx: true
  require_cgroups_v2: true
  min_cpu: 8
  min_ram_gib: 10

gpu:
  required: true
  min_count: 1
  min_vram_gib: 6
  min_free_vram_gib: 5
  min_driver: null
  require_toolkit: true
  min_toolkit: "1.17"
  require_runtime: true
  target_cuda: "12.8"
  require_host_cuda: false

security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"

wsl:
  auto_detect_version: true
  inspect_windows_resources: true

diagnostics:
  docker_api: true
  nvidia_smi: true
  check_kernel: true
  check_reboot: true
  check_packages: true
  check_repositories: true
  check_dpkg: true
  check_network: true
  check_security: true
```

Validate:

```bash
./preflight \
    --config configs/laptop-wsl.yaml \
    --validate-config
```

Run:

```bash
./preflight --config configs/laptop-wsl.yaml
```

These values are illustrative and must be reviewed against the intended application workload.

---

# 18. Compatibility Matrices

Compatibility data is maintained separately from the diagnostic application logic.

Current data files:

- [Ubuntu compatibility data](src/infra_preflight/compatibility/ubuntu.json)
- [NVIDIA compatibility data](src/infra_preflight/compatibility/nvidia.json)

## 18.1 Ubuntu Compatibility

Ubuntu compatibility information supports operating system and kernel-related assessments.

Distribution release numbers, codenames, installed packages and active kernels may need to be evaluated together.

## 18.2 NVIDIA Compatibility

NVIDIA compatibility information supports CUDA driver baseline comparisons.

Native Linux and Windows/WSL driver requirements may differ.

## 18.3 Updating Compatibility Data

Compatibility information is bundled with the application.

The diagnostic application does not automatically download updated compatibility matrices.

When updating compatibility data:

1. Review official vendor documentation.
2. Verify supported operating system and driver versions.
3. Update the corresponding JSON file.
4. Add or update automated tests.
5. Rebuild the application.
6. Review diagnostic output.
7. Document the change in the changelog.

Bundled compatibility information may become outdated as vendors release new software.

---

# 19. JSON and Automation

## 19.1 Generate a JSON Report

```bash
./preflight --format json
```

Use a specific configuration:

```bash
./preflight \
    --config configs/default.yaml \
    --format json
```

JSON output retains collected facts and diagnostic events independently of console logging filters.

## 19.2 Save a Report

```bash
./preflight --format json > report.json
```

The shell creates the output file through redirection.

The diagnostic application does not automatically save a report.

## 19.3 Report Structure

Abbreviated example:

```json
{
  "version": "0.2.0",
  "report_schema": "2.0",
  "status": "READY_WITH_WARNINGS",
  "exit_code": 3,
  "infrastructure_ready": false,
  "deployment_status": "REVIEW_REQUIRED",
  "container_execution_tested": false,
  "cuda_computation_tested": false,
  "areas": {
    "SYSTEM": "PASSED",
    "CPU": "PASSED",
    "MEMORY": "PASSED",
    "STORAGE": "PASSED",
    "DOCKER": "PASSED",
    "GPU": "PASSED",
    "NETWORK": "PASSED",
    "SECURITY": "WARNING"
  },
  "statistics": {
    "INFO": 1,
    "OK": 12,
    "WARN": 1,
    "ERROR": 0,
    "INCOMPATIBLE": 0,
    "SKIPPED": 0
  },
  "coverage": {
    "container_execution": "NOT_TESTED",
    "gpu_container_access": "NOT_TESTED",
    "cuda_computation": "NOT_TESTED",
    "application_deployment": "NOT_TESTED"
  }
}
```

Full reports additionally contain collected facts, diagnostic events and requirement comparisons.

## 19.4 Bash Integration

```bash
#!/usr/bin/env bash

result=0

./preflight \
    --config configs/default.yaml \
    --log-level 2 \
    --brief || result=$?

case "$result" in
    0)
        echo "Infrastructure checks passed."
        ;;
    1)
        echo "Diagnostic errors detected."
        ;;
    2)
        echo "Requirements violated or invalid arguments."
        ;;
    3)
        echo "Warnings require review."
        ;;
    4)
        echo "Additional verification required."
        ;;
    64)
        echo "Invalid configuration or diagnostic lookup."
        ;;
    *)
        echo "Unexpected result: $result"
        ;;
esac

exit "$result"
```

## 19.5 Python Integration

```python
import json
import subprocess
import sys


result = subprocess.run(
    [
        sys.executable,
        "dist/infra-preflight.pyz",
        "--config",
        "configs/default.yaml",
        "--format",
        "json",
    ],
    capture_output=True,
    text=True,
    check=False,
)

try:
    report = json.loads(result.stdout)
except json.JSONDecodeError as exc:
    raise RuntimeError(
        result.stderr or "Invalid diagnostic report"
    ) from exc

print("Status:", report.get("status"))
print("Exit code:", result.returncode)
print("Deployment:", report.get("deployment_status"))

for event in report.get("events", []):

    if event["level"] in {
        "WARN",
        "ERROR",
        "INCOMPATIBLE",
        "SKIPPED",
    }:
        print(event["code"])
        print(event["message"])

        guidance = event.get("guidance", {})

        print(guidance.get("recommendation", ""))
```

## 19.6 Deployment Gate Example

A deployment workflow may use a successful infrastructure assessment as a prerequisite.

```bash
#!/usr/bin/env bash

if ./preflight \
    --config configs/default.yaml \
    --log-level 2 \
    --brief
then
    echo "Infrastructure preparation may continue."
else
    result=$?
    echo "Deployment requires review. Exit code: $result"
    exit "$result"
fi
```

This example requires an exit code of zero.

Environments permitting reviewed warnings should implement an explicit warning acceptance policy.

## 19.7 AI Agent Integration

Structured reports can be consumed by:

- Deployment assistants.
- Infrastructure management agents.
- Local AI orchestration systems.
- Monitoring utilities.
- CI/CD pipelines.
- Automated provisioning workflows.
- Infrastructure inventory systems.

A typical integration workflow may follow this sequence:

```mermaid
flowchart TD
    A["Deployment request"] --> B["Run Infra Preflight"]
    B --> C["Parse JSON report"]
    C --> D{"Infrastructure result"}

    D -->|Ready| E["Prepare workload"]
    D -->|Warning| F["Request review"]
    D -->|Blocked| G["Report incompatibilities"]
    D -->|Incomplete| H["Collect missing information"]

    E --> I["Run integration tests"]
    I --> J["Evaluate deployment"]
```

Automated agents should treat diagnostic recommendations as information requiring appropriate authorization before changing infrastructure.

---

# 20. Building and Testing

## 20.1 Run Automated Tests

```bash
make test
```

Alternatively:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=src \
python3 -B -m unittest discover -s tests -v
```

## 20.2 Build the Application

```bash
make build
```

Alternatively:

```bash
python3 -B build.py
```

## 20.3 Build Process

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

## 20.4 Build Artifacts

| Artifact | Purpose |
|---|---|
| `dist/infra-preflight.pyz` | Portable Python application |
| `dist/system-check.yaml` | External runtime configuration |
| `dist/infra-preflight-0.2.0.zip` | Versioned release archive |
| `dist/SHA256SUMS` | Artifact checksum manifest |

## 20.5 Makefile Reference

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

## 20.6 Testing Scope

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

# 21. Updating the Application

## 21.1 Update a Git Installation

Enter the project directory:

```bash
cd infra-preflight
```

Review local changes:

```bash
git status
```

Download updates:

```bash
git pull --ff-only
```

Rebuild:

```bash
python3 -B build.py
```

Verify the application version:

```bash
./preflight --version
```

Validate the configuration:

```bash
./preflight --validate-config
```

Repeat diagnostics:

```bash
./preflight --log-level 3
```

## 21.2 Update a Portable Installation

For portable installations:

1. Obtain a trusted updated portable application.
2. Review the release notes.
3. Preserve the existing configuration.
4. Replace the portable application.
5. Validate the existing configuration.
6. Review newly introduced requirements.
7. Repeat diagnostics.

## 21.3 Configuration Updates

The build process preserves an existing `dist/system-check.yaml`.

Consequently, updating the application may leave previous configuration values unchanged.

Compare the runtime configuration with the current standard configuration:

```bash
diff -u configs/default.yaml dist/system-check.yaml
```

Review differences before replacing configuration files.

## 21.4 Release History

See [CHANGELOG.md](CHANGELOG.md) for release information.

---

# 22. Troubleshooting

## 22.1 Portable Application Missing

Example:

```text
[ERROR] Portable application missing.
Run: python3 -B build.py
```

Build the application from the repository root:

```bash
python3 -B build.py
```

Verify the generated files:

```bash
ls -lah dist/
```

## 22.2 Python Cannot Open the Application

Example:

```text
python3: can't open file 'infra-preflight.pyz'
```

Verify the working directory:

```bash
pwd
ls -lah
ls -lah dist/
```

From the project root:

```bash
python3 dist/infra-preflight.pyz
```

From the distribution directory:

```bash
python3 infra-preflight.pyz
```

## 22.3 Launcher Permission Denied

Execute the launcher through Bash:

```bash
bash preflight
```

Alternatively, restore execution permission:

```bash
chmod +x preflight
```

## 22.4 Configuration Changes Are Ignored

Inspect the selected configuration:

```bash
./preflight --log-level 3 | grep configuration
```

Select the configuration explicitly:

```bash
./preflight --config configs/my-machine.yaml
```

Check whether `dist/system-check.yaml` contains an older configuration.

## 22.5 Report Layout Is Different

Force full reporting:

```bash
./preflight --log-level 3
```

Force issue-oriented reporting:

```bash
./preflight --log-level 2
```

Inspect the selected configuration's `logging.level` value.

## 22.6 Invalid Configuration

Validate the configuration:

```bash
./preflight \
    --config configs/my-machine.yaml \
    --validate-config
```

Review:

- Configuration schema.
- Required keys.
- Indentation.
- Quoted version values.
- Boolean values.
- Security policy names.
- Absolute storage paths.
- Duplicate keys.
- Unsupported YAML syntax.

## 22.7 Docker Connection Failure

Run:

```bash
docker version
```

```bash
docker info
```

```bash
docker context show
```

```bash
id
```

```bash
ls -l /var/run/docker.sock
```

Where systemd is available:

```bash
systemctl is-active docker
```

Investigate:

- Docker Engine availability.
- Current user permissions.
- Docker endpoint selection.
- Docker context configuration.
- Rootless Docker configuration.
- WSL Docker integration.

## 22.8 NVIDIA Driver Failure

Run:

```bash
nvidia-smi
```

For native Ubuntu:

```bash
uname -r
```

```bash
lsmod | grep nvidia
```

```bash
modinfo nvidia
```

```bash
dkms status
```

```bash
mokutil --sb-state
```

For WSL:

```bash
ls -la /dev/dxg
```

Review Windows NVIDIA driver availability and WSL GPU integration.

## 22.9 NVIDIA Container Toolkit Missing

Inspect installed packages:

```bash
dpkg -l | grep -Ei 'nvidia-container|libnvidia-container'
```

Inspect package availability:

```bash
apt-cache policy nvidia-container-toolkit
```

Inspect available commands:

```bash
command -v nvidia-ctk
command -v nvidia-container-cli
command -v nvidia-container-runtime
```

Consult the NVIDIA Container Toolkit installation documentation when the required components are unavailable.

## 22.10 Insufficient Memory

Inspect system memory:

```bash
free -h
```

```bash
cat /proc/meminfo
```

Inspect Docker memory:

```bash
docker info --format '{{.MemTotal}}'
```

For WSL, review Windows physical memory and WSL resource allocation.

## 22.11 Insufficient GPU Memory

Inspect memory usage:

```bash
nvidia-smi
```

```bash
nvidia-smi \
    --query-gpu=name,memory.total,memory.used,memory.free \
    --format=csv
```

Review:

- Required model size.
- Quantization.
- Available GPU memory.
- Context length.
- Concurrent GPU workloads.
- CPU offloading capabilities.

## 22.12 WSL Version Detection Failed

Run inside Ubuntu:

```bash
wsl.exe --version
```

If necessary, retrieve the version from Windows PowerShell and supply it manually:

```bash
./preflight --wsl-version 3.0.5.0
```

## 22.13 Unexpected Internal Error

When reporting an internal error, collect:

```bash
./preflight --version
```

```bash
python3 --version
```

```bash
uname -a
```

```bash
./preflight --log-level 3 --color never
```

Review diagnostic output for sensitive information before sharing it publicly.

---

# 23. Security and Privacy

## 23.1 Diagnostic Behavior

Infra Preflight is designed for read-only infrastructure inspection.

During normal diagnostic execution, the application does not intentionally:

- Install packages.
- Upgrade packages.
- Remove packages.
- Modify system configuration.
- Change filesystem permissions.
- Create Docker containers.
- Start Docker containers.
- Stop Docker containers.
- Remove Docker containers.
- Pull Docker images.
- Create Docker volumes.
- Modify Docker daemon configuration.
- Configure NVIDIA runtimes.
- Load kernel modules.
- Restart system services.
- Reboot the operating system.
- Modify WSL settings.
- Automatically apply recommendations.

## 23.2 Active Diagnostics

Normal diagnostic execution may invoke external inspection utilities such as:

- `docker`
- `nvidia-smi`
- `nvidia-ctk`
- `dpkg`
- `dpkg-query`
- `findmnt`
- `wsl.exe`
- `powershell.exe`

These commands may interact with running services, hardware drivers and operating system interfaces.

External utilities and operating systems may independently produce logs or initialize internal resources.

## 23.3 Passive Mode

```bash
./preflight --passive
```

Passive mode disables selected active diagnostic operations, including:

- Docker API requests.
- NVIDIA-SMI execution.
- NVIDIA CDI inventory execution.
- Automatic WSL package version queries.
- Windows PowerShell resource queries.

Other local system inspection commands may still execute.

Passive mode can produce incomplete diagnostic results.

## 23.4 User Permissions

Run Infra Preflight using the account intended for deployment.

This allows the diagnostic application to identify permission problems that may affect the actual deployment process.

Running all diagnostics as root may hide access-related issues.

Review privileged diagnostic commands individually before execution.

## 23.5 Report Privacy

Diagnostic reports may contain:

- Operating system versions.
- Kernel versions.
- Installed package versions.
- Hardware identifiers.
- CPU and GPU models.
- Filesystem paths.
- Docker endpoint information.
- Container runtime information.
- Security configuration.
- Windows storage information.
- Local configuration paths.

Review reports before publishing them in public repositories, issue trackers or support forums.

## 23.6 Build Operations

Building and packaging are separate from diagnostic execution.

The build process writes files, creates directories, executes tests, generates archives and updates checksums inside the project directory.

These operations are required to produce distributable application artifacts.

---

# 24. Known Limitations

Version 0.2.0 has the following limitations:

- No actual Docker container execution tests.
- No GPU access verification from inside a running container.
- No CUDA computation tests.
- No AI model loading tests.
- No application deployment tests.
- No automatic infrastructure remediation.
- No automatic dependency installation.
- No automatic compatibility database updates.
- No automatic network throughput tests.
- No internet connectivity requirement verification.
- No automatic identification of the Windows volume backing a WSL virtual disk.
- No guaranteed detection of every possible NVIDIA integration configuration.
- Restricted YAML syntax.
- Resource measurements represent the current system state.
- Compatibility data may require updates after vendor releases.
- Some diagnostic findings depend on available system utilities.
- Virtualized environments may expose incomplete hardware information.
- Operating system and vendor-specific behavior requires continued integration testing.

A successful assessment does not establish application performance, production security compliance, or complete workload compatibility.

---

# 25. Development Guidelines

## 25.1 Development Principles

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

## 25.2 Adding a Diagnostic Check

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

## 25.3 Recommended Diagnostic Guidance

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

## 25.4 Development Workflow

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

## 25.5 Release Checklist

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

# 26. Roadmap

The following items represent potential future development directions.

They are subject to implementation, testing and review.

## Reporting Improvements

- Independent logging and report layout controls.
- Configurable report sections.
- More compact hardware summaries.
- Separate diagnostic and requirement statistics.
- Improved terminal width handling.
- Additional machine-readable diagnostic metadata.
- Markdown report generation.
- HTML report generation.
- Infrastructure report comparison.

## Infrastructure Diagnostics

- Extended Ubuntu kernel compatibility checks.
- Expanded package origin diagnostics.
- Additional Docker storage diagnostics.
- Rootless Docker assessment.
- Docker Compose configuration analysis.
- Improved multi-GPU assessment.
- Extended NVIDIA CDI verification.
- Improved WSL physical storage mapping.
- Additional CPU instruction set checks.
- AMD GPU infrastructure assessment.

## Optional Runtime Verification

- Explicitly authorized temporary container execution.
- CPU availability tests inside containers.
- Memory limit verification.
- Container filesystem capacity inspection.
- GPU visibility tests inside containers.
- CUDA computation verification.

Any future runtime verification should require explicit activation and maintain a clear distinction from normal read-only diagnostics.

## Automation and Distribution

- Continuous integration.
- Automated release generation.
- Expanded integration test coverage.
- Versioned report schemas.
- Deployment workflow integration.
- AI agent orchestration integration.
- Additional distribution formats.

---

# 27. Contributing

Contributions are welcome through GitHub issues and pull requests.

Repository:

https://github.com/SeregaCodit/infra-preflight

## 27.1 Reporting a Problem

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

## 27.2 Submitting Changes

1. Fork the repository.
2. Create a dedicated development branch.
3. Implement the proposed changes.
4. Add automated tests.
5. Update relevant documentation.
6. Run the complete test suite.
7. Verify the portable build.
8. Submit a pull request.

## 27.3 Contribution Requirements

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

# 28. References

## Docker

- [Docker Engine documentation](https://docs.docker.com/engine/)
- [Docker Engine installation on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [Docker Engine API](https://docs.docker.com/reference/api/engine/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Docker Buildx](https://docs.docker.com/reference/cli/docker/buildx/)
- [Docker resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)
- [Docker security](https://docs.docker.com/engine/security/)
- [Docker AppArmor](https://docs.docker.com/engine/security/apparmor/)
- [Docker Seccomp](https://docs.docker.com/engine/security/seccomp/)
- [Docker rootless mode](https://docs.docker.com/engine/security/rootless/)

## NVIDIA

- [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/)
- [NVIDIA Container Toolkit installation guide](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)
- [NVIDIA CDI support](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/cdi-support.html)
- [CUDA Compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/)
- [CUDA Minor Version Compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/minor-version-compatibility.html)
- [CUDA on WSL](https://docs.nvidia.com/cuda/wsl-user-guide/)
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/)

## Ubuntu and Linux

- [Ubuntu Server documentation](https://documentation.ubuntu.com/server/)
- [Ubuntu release cycle](https://ubuntu.com/about/release-cycle)
- [Ubuntu security](https://ubuntu.com/security)
- [Linux kernel documentation](https://docs.kernel.org/)
- [Linux cgroups v2](https://docs.kernel.org/admin-guide/cgroup-v2.html)

## Microsoft WSL

- [Windows Subsystem for Linux](https://learn.microsoft.com/en-us/windows/wsl/)
- [WSL installation](https://learn.microsoft.com/en-us/windows/wsl/install)
- [WSL configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)
- [WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)
- [WSL GPU acceleration](https://learn.microsoft.com/en-us/windows/wsl/tutorials/gpu-compute)
- [WSL disk space](https://learn.microsoft.com/en-us/windows/wsl/disk-space)

## Python

- [Python documentation](https://docs.python.org/3/)
- [Python zip applications](https://docs.python.org/3/library/zipapp.html)
- [Python subprocess](https://docs.python.org/3/library/subprocess.html)
- [Python unittest](https://docs.python.org/3/library/unittest.html)
- [Python packaging](https://packaging.python.org/)

---

## Project Status

Infra Preflight is an independent, early-stage infrastructure assessment utility for Linux, Docker and GPU-enabled deployment environments.

Its purpose is to provide a consistent, portable and explainable assessment of infrastructure readiness before deploying containerized applications and AI agent systems.

Infrastructure remediation, workload verification and application deployment remain separate responsibilities.

---

**Repository:** [SeregaCodit/infra-preflight](https://github.com/SeregaCodit/infra-preflight)

**Version:** 0.2.0

**Release history:** [CHANGELOG.md](CHANGELOG.md)