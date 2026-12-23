# Hermes Preflight

**Version:** 0.2.0  
**Configuration schema:** 2.0  
**Report schema:** 2.0  
**Project:** HermesBase  
**Language:** Python 3.10+  
**Platforms:** Ubuntu Linux and Ubuntu on WSL 2  
**External Python runtime dependencies:** None  
**Status:** Early Development

---

## Overview

Hermes Preflight is a portable infrastructure diagnostic utility
designed to evaluate whether a computer satisfies the requirements
for deploying Docker-based services, local AI applications,
GPU-accelerated workloads, and AI agent infrastructure.

The application is designed for repeatable assessments on new,
existing, and recently upgraded systems.

Hermes Preflight collects system information, compares detected
values against configurable requirements, identifies potential
problems, and provides human-readable diagnostic guidance.

The application does not automatically repair detected problems.

---

## Table of Contents

- [1. Getting Started](#1-getting-started)
- [2. Installation and Distribution](#2-installation-and-distribution)
- [3. Main Features](#3-main-features)
- [4. Project Structure](#4-project-structure)
- [5. Command-Line Interface](#5-command-line-interface)
- [6. Configuration](#6-configuration)
- [7. Configuration Reference](#7-configuration-reference)
- [8. Security Policies](#8-security-policies)
- [9. Logging and Output](#9-logging-and-output)
- [10. Diagnostic Statuses](#10-diagnostic-statuses)
- [11. Exit Codes](#11-exit-codes)
- [12. Diagnostic Guidance](#12-diagnostic-guidance)
- [13. Docker Diagnostics](#13-docker-diagnostics)
- [14. NVIDIA and CUDA](#14-nvidia-and-cuda)
- [15. WSL 2 Support](#15-wsl-2-support)
- [16. Compatibility Matrices](#16-compatibility-matrices)
- [17. JSON and Automation](#17-json-and-automation)
- [18. Building and Testing](#18-building-and-testing)
- [19. Troubleshooting](#19-troubleshooting)
- [20. Security and Privacy](#20-security-and-privacy)
- [21. Known Limitations](#21-known-limitations)
- [22. Development Guidelines](#22-development-guidelines)
- [23. Roadmap](#23-roadmap)
- [24. References](#24-references)

---

# 1. Getting Started

## 1.1 Requirements

To run Hermes Preflight, you need:

- A Linux environment.
- Python 3.10 or later.
- Access to the relevant system information.
- Standard Linux command-line utilities.

Docker and NVIDIA software are required only when their corresponding
diagnostic requirements are enabled.

No external Python libraries are required.

Check the installed Python version:

```bash
python3 --version
```

## 1.2 Quick Start Using the Portable Application

The simplest deployment consists of two files:

```text
hermes-preflight.pyz
system-check.yaml
```

Copy these files to the target computer.

Open a terminal in their directory and execute:

```bash
python3 hermes-preflight.pyz
```

The application automatically loads `system-check.yaml` from
the same directory as the portable application.

If the external configuration is missing, the embedded default
configuration is used.

## 1.3 Quick Start Using the Source Archive

Extract the release archive:

```bash
unzip hermes-preflight-0.2.0.zip
```

Enter the extracted directory:

```bash
cd hermes-preflight-0.2.0
```

Check the application version:

```bash
./preflight --version
```

Expected output:

```text
0.2.0
```

If execution permissions were not preserved during extraction:

```bash
bash preflight --version
```

You can also execute the portable application directly:

```bash
python3 dist/hermes-preflight.pyz --version
```

## 1.4 First Configuration Validation

Before running diagnostics, validate the configuration:

```bash
./preflight --validate-config
```

Expected output:

```text
[OK] Configuration valid. Effective schema: 2.0
```

## 1.5 First Infrastructure Assessment

Run the complete diagnostic report:

```bash
./preflight --log-level 3
```

Review the following sections:

1. System information.
2. Diagnostic events.
3. Infrastructure requirements.
4. Subsystem status.
5. Diagnostic event statistics.
6. Verification coverage.
7. Overall result.
8. Deployment assessment.

## 1.6 Create a Machine-Specific Configuration

Create a configuration based on the standard requirements:

```bash
cp -n configs/default.yaml configs/my-machine.yaml
```

Edit the configuration:

```bash
nano configs/my-machine.yaml
```

Validate it:

```bash
./preflight \
    --config configs/my-machine.yaml \
    --validate-config
```

Run diagnostics:

```bash
./preflight --config configs/my-machine.yaml
```

## 1.7 Make a Configuration the Local Default

After reviewing the configuration, copy it to the portable
application directory:

```bash
cp configs/my-machine.yaml dist/system-check.yaml
```

This command replaces the existing runtime configuration.

Future executions can use:

```bash
./preflight
```

The build system preserves an existing runtime configuration.

## 1.8 Recommended First-Run Workflow

```mermaid
flowchart TD
    A["Obtain release"] --> B["Verify Python"]
    B --> C["Prepare configuration"]
    C --> D["Validate configuration"]
    D --> E["Run full diagnostics"]
    E --> F{"Result"}
    F -->|Ready| G["Prepare deployment"]
    F -->|Warnings| H["Review recommendations"]
    F -->|Blocked| I["Investigate issues"]
    H --> J["Repeat diagnostics"]
    I --> J
```

---

# 2. Installation and Distribution

## 2.1 Portable Application

```text
hermes-preflight.pyz
```

The Python Zip Application includes:

- Diagnostic logic.
- Configuration parser.
- Embedded configuration.
- Compatibility matrices.
- Diagnostic guidance catalog.
- Console reporting.
- JSON reporting.

The portable application does not require:

- A virtual environment.
- Python package installation.
- pip.
- Docker images.
- Internet access for standard Linux diagnostics.

A compatible Python interpreter must be available on the target
machine.

## 2.2 Full Source Distribution

```text
hermes-preflight-0.2.0.zip
```

The full release includes:

- Source code.
- Portable application.
- Automated tests.
- Build utilities.
- Standard configuration.
- Documentation.
- Changelog.

Machine-specific configurations are excluded from the standard
release archive by the build script.

## 2.3 Optional Python Package Installation

Developers may install the source package into a virtual environment.

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
python3 -m pip install -e .
```

Run the installed command:

```bash
hermes-preflight --config configs/default.yaml
```

Editable installation may require Python build dependencies.

## 2.4 Artifact Integrity

The distribution directory contains a checksum manifest.

```bash
cd dist
```

```bash
sha256sum -c SHA256SUMS
```

The manifest covers the files present when the release was built.

Editing the external configuration changes its checksum.

Rebuild the release to regenerate the local checksum manifest.

Checksums establish file integrity when compared with a trusted
reference value.

---

# 3. Main Features

## 3.1 Operating System

- Linux distribution identification.
- Ubuntu release detection.
- CPU architecture detection.
- Kernel version validation.
- Ubuntu kernel baseline comparison.
- Installed kernel discovery.
- Pending reboot detection.
- WSL environment identification.
- WSL package version comparison.

## 3.2 Package Management

- Installed package inspection.
- Package database audit.
- Held package detection.
- Selected package conflict detection.
- Ubuntu package release marker comparison.
- APT repository inspection.
- Traditional APT source support.
- Deb822 repository support.

## 3.3 Hardware Resources

- Logical CPU count.
- Processor model.
- AVX2 support.
- Total RAM.
- Available RAM.
- Swap capacity.
- Available disk space.
- Filesystem type.
- Available inodes.

## 3.4 Docker

- Docker CLI discovery.
- Local Docker endpoint selection.
- Docker API connectivity.
- Docker Engine version.
- Docker API compatibility.
- Docker Compose.
- Docker Buildx.
- Docker Engine CPU and RAM.
- Docker storage information.
- Docker cgroup version.
- Docker container runtimes.

## 3.5 NVIDIA GPU

- NVIDIA hardware discovery.
- Driver availability.
- Driver version.
- NVIDIA kernel modules.
- GPU count.
- GPU memory capacity.
- Available GPU memory.
- NVIDIA Container Toolkit detection.
- NVIDIA runtime registration.
- Preliminary CDI discovery.
- CUDA driver baseline comparison.

## 3.6 Reporting

- Configurable logging levels.
- Optional terminal colors.
- Compact reporting.
- Detailed diagnostic explanations.
- Detected versus required values.
- Diagnostic event statistics.
- Machine-readable JSON.
- Independent subsystem statuses.
- Deployment preparation recommendations.

---

# 4. Project Structure

```text
hermes-preflight/
├── README.md
├── CHANGELOG.md
├── Makefile
├── build.py
├── preflight
├── pyproject.toml
├── system-check.yaml
├── configs/
│   └── default.yaml
├── src/
│   └── hermes_preflight/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── common.py
│       ├── config.py
│       ├── system.py
│       ├── docker.py
│       ├── gpu.py
│       ├── guidance.py
│       ├── environment.py
│       ├── security.py
│       ├── reporting.py
│       ├── compatibility.py
│       └── compatibility/
│           ├── ubuntu.json
│           └── nvidia.json
├── tests/
│   ├── test_preflight.py
│   ├── test_guidance.py
│   └── test_v020.py
└── dist/
    ├── hermes-preflight.pyz
    ├── system-check.yaml
    ├── hermes-preflight-0.2.0.zip
    └── SHA256SUMS
```

## Module Responsibilities

| Module | Responsibility |
|---|---|
| `cli.py` | CLI arguments and diagnostic orchestration |
| `common.py` | Shared functions and diagnostic events |
| `config.py` | Configuration loading, migration and validation |
| `system.py` | Linux system diagnostics |
| `docker.py` | Docker Engine diagnostics |
| `gpu.py` | NVIDIA GPU and CUDA diagnostics |
| `guidance.py` | Diagnostic explanations |
| `environment.py` | WSL, Windows and CDI discovery |
| `security.py` | Security policy evaluation |
| `reporting.py` | Console reports and structured comparisons |
| `compatibility.py` | Compatibility matrix loading |
| `build.py` | Offline build and release generation |
| `preflight` | Repository convenience launcher |

---

# 5. Command-Line Interface

## 5.1 General Syntax

Repository launcher:

```bash
./preflight [OPTIONS]
```

Portable application:

```bash
python3 hermes-preflight.pyz [OPTIONS]
```

Source repository:

```bash
python3 dist/hermes-preflight.pyz [OPTIONS]
```

## 5.2 Argument Reference

| Argument | Accepted Values | Description |
|---|---|---|
| `--help`, `-h` | None | Display help |
| `--version` | None | Display application version |
| `--config` | File path | Select configuration |
| `--log-level` | 1, 2, 3 | Select console verbosity |
| `--format` | console, json | Select report format |
| `--color` | auto, always, never | Select color behavior |
| `--passive` | None | Disable active external diagnostics |
| `--wsl-version` | Version | Override WSL package detection |
| `--validate-config` | None | Validate configuration |
| `--brief` | None | Hide expanded guidance |
| `--explain` | Code | Explain an issue |
| `--list-issues` | None | Display the diagnostic catalog |

## 5.3 Display Help

```bash
./preflight --help
```

## 5.4 Display Version

```bash
./preflight --version
```

## 5.5 Custom Configuration

```bash
./preflight --config configs/development.yaml
```

## 5.6 Full Diagnostic Report

```bash
./preflight --log-level 3
```

## 5.7 Compact Report

```bash
./preflight --brief
```

## 5.8 Critical Issues Only

```bash
./preflight --log-level 1 --brief
```

## 5.9 JSON Report

```bash
./preflight --format json
```

## 5.10 Disable Terminal Colors

```bash
./preflight --color never
```

## 5.11 Passive Diagnostics

```bash
./preflight --passive
```

## 5.12 Override WSL Version

```bash
./preflight --wsl-version 3.0.5.0
```

## 5.13 Validate Configuration

```bash
./preflight --validate-config
```

## 5.14 Explain a Diagnostic Code

```bash
./preflight --explain APPARMOR
```

```bash
./preflight --explain GPU_RUNTIME
```

## 5.15 List Known Diagnostic Codes

```bash
./preflight --list-issues
```

Filter the catalog:

```bash
./preflight --list-issues | grep -i docker
```

---

# 6. Configuration

## 6.1 Configuration Resolution

Configuration is selected in the following order:

1. Explicit file supplied through `--config`.
2. `system-check.yaml` beside the application entry point.
3. Embedded default configuration.

The repository launcher executes the application inside `dist/`.

Consequently, its automatic external configuration location is:

```text
dist/system-check.yaml
```

## 6.2 Configuration Locations

| File | Purpose |
|---|---|
| `configs/default.yaml` | Authoritative standard release configuration |
| `system-check.yaml` | Root configuration template |
| `dist/system-check.yaml` | Active portable runtime configuration |
| `configs/my-machine.yaml` | Optional custom configuration |
| `src/hermes_preflight/system-check.yaml` | Package configuration resource |

The release builder uses `configs/default.yaml` for portable
embedded defaults.

The release builder preserves an existing `dist/system-check.yaml`.

The root configuration is not automatically selected when the
repository launcher is executed.

To use it explicitly:

```bash
./preflight --config system-check.yaml
```

## 6.3 Configuration Schema

Current schema:

```yaml
version: "2.0"
```

Previous schema `1.0` is supported through in-memory migration.

Migration adds default values for:

- Logging color.
- Security policies.
- WSL version detection.
- Windows resource inspection.

The original configuration file is not modified by migration.

## 6.4 Supported YAML Syntax

The application uses a restricted YAML-compatible parser.

Supported syntax:

- Nested mappings.
- Two spaces per indentation level.
- Double-quoted strings.
- Nonnegative integers.
- Boolean values.
- Null values.
- Full-line comments.

Unsupported syntax:

- YAML lists.
- Inline comments.
- Anchors and aliases.
- Multiline strings.
- Floating-point numeric values.
- Tab indentation.
- Unquoted string values.

Correct:

```yaml
min_version: "27.0"
```

Incorrect:

```yaml
min_version: 27.0
```

Correct:

```yaml
required: true
```

Incorrect:

```yaml
required: "true"
```

---

# 7. Configuration Reference

## 7.1 Standard Configuration

```yaml
version: "2.0"

logging:
  level: 2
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

## 7.2 Logging

| Parameter | Type | Purpose |
|---|---|---|
| `logging.level` | integer | Default logging level |
| `logging.color` | string | Terminal color policy |

## 7.3 Operating System

| Parameter | Type | Purpose |
|---|---|---|
| `system.os` | string | Required distribution |
| `system.architecture` | string | Required CPU architecture |
| `system.min_version` | string | Minimum distribution version |
| `system.min_kernel` | string | Minimum kernel version |
| `system.allow_wsl` | boolean | Permit WSL environments |
| `system.min_wsl_version` | string | Required WSL package version |

## 7.4 CPU

| Parameter | Type | Purpose |
|---|---|---|
| `cpu.min_threads` | integer | Minimum logical processors |
| `cpu.require_avx2` | boolean | Require AVX2 instructions |

## 7.5 Memory

| Parameter | Type | Behavior |
|---|---|---|
| `memory.min_total_gib` | integer | Incompatible below threshold |
| `memory.min_available_gib` | integer | Warning below threshold |
| `memory.min_swap_gib` | integer | Warning below threshold |

## 7.6 Storage

| Parameter | Type | Purpose |
|---|---|---|
| `storage.path` | string | Absolute path to inspect |
| `storage.min_free_gib` | integer | Minimum available capacity |

The same capacity requirement is applied to the detected
native Docker storage directory.

## 7.7 Docker

| Parameter | Type | Purpose |
|---|---|---|
| `docker.required` | boolean | Require Docker |
| `docker.min_version` | string | Minimum Docker Engine release |
| `docker.min_api` | string | Minimum effective API |
| `docker.require_compose` | boolean | Require Compose |
| `docker.min_compose` | string | Minimum Compose release |
| `docker.require_buildx` | boolean | Require Buildx |
| `docker.require_cgroups_v2` | boolean | Require cgroups v2 |
| `docker.min_cpu` | integer | Minimum Docker CPU allocation |
| `docker.min_ram_gib` | integer | Minimum Docker memory allocation |

## 7.8 NVIDIA GPU

| Parameter | Type | Purpose |
|---|---|---|
| `gpu.required` | boolean | Enable GPU requirements |
| `gpu.min_count` | integer | Minimum GPU count |
| `gpu.min_vram_gib` | integer | Minimum single-GPU capacity |
| `gpu.min_free_vram_gib` | integer | Minimum currently free GPU memory |
| `gpu.min_driver` | string or null | Explicit driver minimum |
| `gpu.require_toolkit` | boolean | Require NVIDIA Container Toolkit |
| `gpu.min_toolkit` | string | Toolkit minimum |
| `gpu.require_runtime` | boolean | Require runtime confirmation |
| `gpu.target_cuda` | string or null | Target CUDA workload version |
| `gpu.require_host_cuda` | boolean | Require host CUDA compiler |

## 7.9 WSL

| Parameter | Type | Purpose |
|---|---|---|
| `wsl.auto_detect_version` | boolean | Execute WSL version discovery |
| `wsl.inspect_windows_resources` | boolean | Query Windows physical RAM and fixed disks |

## 7.10 Diagnostic Controls

| Parameter | Description |
|---|---|
| `diagnostics.docker_api` | Allow Docker API queries |
| `diagnostics.nvidia_smi` | Allow NVIDIA-SMI queries |
| `diagnostics.check_kernel` | Evaluate Ubuntu kernel baseline |
| `diagnostics.check_reboot` | Check pending reboot indicators |
| `diagnostics.check_packages` | Evaluate installed packages |
| `diagnostics.check_repositories` | Inspect APT sources |
| `diagnostics.check_dpkg` | Audit package consistency |
| `diagnostics.check_network` | Inspect network configuration |
| `diagnostics.check_security` | Evaluate security policies |

## 7.11 Resource Units

| Unit | Bytes |
|---|---:|
| KiB | 1,024 |
| MiB | 1,048,576 |
| GiB | 1,073,741,824 |
| GB | 1,000,000,000 |

All configuration memory thresholds use binary GiB.

An NVIDIA GPU reporting 8188 MiB provides approximately
7.996 GiB of reported GPU memory.

A strict requirement of 8 GiB represents 8192 MiB.

Configure thresholds according to the actual workload.

---

# 8. Security Policies

Version 0.2.0 introduces independent security policies.

```yaml
security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"
```

Each security feature accepts the following policy values.

| Policy | Behavior |
|---|---|
| `off` | Disable the individual check |
| `info` | Report the condition as information |
| `warning` | Report a warning |
| `error` | Report a blocking error for confirmed failure |
| `incompatible` | Report a confirmed requirement violation |

When a required security condition cannot be determined,
the result may become `INCOMPLETE`.

## 8.1 AppArmor

AppArmor restricts application and container access to
selected system resources.

Manual checks:

```bash
cat /sys/module/apparmor/parameters/enabled
```

```bash
sudo aa-status
```

Under WSL, kernel support must be verified separately.

## 8.2 Seccomp

Seccomp provides Linux system-call filtering capabilities.

Manual checks:

```bash
cat /proc/sys/kernel/seccomp/actions_avail
```

```bash
grep Seccomp /proc/self/status
```

An available Seccomp interface does not guarantee that a specific
container uses the intended filtering profile.

## 8.3 Secure Boot

Manual verification on native Ubuntu:

```bash
mokutil --sb-state
```

Windows Secure Boot state is not currently evaluated through WSL.

## 8.4 Example Development Policy

```yaml
security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"
```

## 8.5 Example Strict Policy

```yaml
security:
  apparmor: "error"
  seccomp: "error"
  secure_boot: "error"
```

Select policies according to actual deployment requirements.

Do not suppress warnings solely to obtain a successful status.

---

# 9. Logging and Output

## 9.1 Logging Levels

| Category | Level 1 | Level 2 | Level 3 |
|---|:---:|:---:|:---:|
| Information | No | No | Yes |
| Successful checks | No | No | Yes |
| Warnings | No | Yes | Yes |
| Errors | Yes | Yes | Yes |
| Incompatibilities | Yes | Yes | Yes |
| Skipped checks | No | Yes | Yes |
| Requirement table | No | No | Yes |
| Event statistics | No | No | Yes |
| Final result | Yes | Yes | Yes |

Logging levels affect presentation.

They do not change the configured requirements.

## 9.2 Terminal Colors

| Value | Behavior |
|---|---|
| `auto` | Enable colors on a supported terminal |
| `always` | Request colored output |
| `never` | Disable colors |

The `NO_COLOR` environment variable disables terminal colors.

```bash
NO_COLOR=1 ./preflight
```

JSON output does not include terminal color sequences.

## 9.3 Structured Requirement Comparison

Illustrative output:

```text
INFRASTRUCTURE REQUIREMENTS

Component              Detected          Required         Status
Logical CPUs           20                8                PASS
Total RAM              15.62 GiB         10 GiB           PASS
Available RAM          14.37 GiB         6 GiB            PASS
Docker Engine          29.9.2            27.0             PASS
Docker API             1.56              1.44             PASS
Docker Compose         5.6.1             2.24             PASS
NVIDIA Toolkit         1.20.3            1.17             PASS
```

The comparison table is a presentation of collected measurements.

Diagnostic events and the overall result remain authoritative when
a rounded display value is close to a configured threshold.

---

# 10. Diagnostic Statuses

## 10.1 Event Types

| Event | Meaning |
|---|---|
| `INFO` | Informational observation |
| `OK` | Successful verification |
| `WARN` | Issue requiring review |
| `ERROR` | Diagnostic or component failure |
| `INCOMPATIBLE` | Requirement mismatch |
| `SKIPPED` | Required verification unavailable |

## 10.2 Subsystem Statuses

| Status | Meaning |
|---|---|
| `PASSED` | No blocking findings recorded |
| `WARNING` | Review required |
| `FAILED` | A diagnostic error occurred |
| `INCOMPATIBLE` | An evaluated requirement was violated |
| `INCOMPLETE` | A required check was unavailable |
| `NOT_REQUIRED` | Subsystem disabled by configuration |

## 10.3 Overall Status Priority

The application evaluates results in the following priority order:

1. `INCOMPATIBLE`
2. `FAILED`
3. `INCOMPLETE`
4. `READY_WITH_WARNINGS`
5. `READY`

Multiple findings may exist simultaneously.

The detailed report preserves individual diagnostic events.

## 10.4 Deployment Assessment

| Assessment | Meaning |
|---|---|
| `READY_FOR_PREPARATION` | Infrastructure checks passed |
| `REVIEW_REQUIRED` | Warnings require evaluation |
| `BLOCKED` | Errors or incompatible requirements exist |
| `VERIFICATION_REQUIRED` | Required information is unavailable |

A deployment assessment is an infrastructure recommendation.

It does not start or authorize a deployment.

---

# 11. Exit Codes

| Code | Status |
|---:|---|
| 0 | READY |
| 1 | FAILED |
| 2 | INCOMPATIBLE |
| 3 | READY_WITH_WARNINGS |
| 4 | INCOMPLETE |
| 64 | Configuration or diagnostic lookup error |

Check the process result:

```bash
./preflight --brief
echo $?
```

Informational commands also return zero when successful.

Invalid command-line arguments may produce an argparse exit code
of 2.

Use structured JSON when automated workflows require additional
error classification.

---

# 12. Diagnostic Guidance

Hermes Preflight includes a catalog of infrastructure problems.

Guidance may contain:

- Problem explanation.
- Detected values.
- Expected values.
- Related configuration parameters.
- Potential impact.
- Possible causes.
- Relevant software packages.
- Diagnostic commands.
- Recommended actions.
- Official documentation links.

## Example Workflow

Run compact diagnostics:

```bash
./preflight --brief
```

Identify the diagnostic code:

```text
[WARN] [SECURITY] [APPARMOR] AppArmor disabled
```

Request detailed guidance:

```bash
./preflight --explain APPARMOR
```

Review the suggested commands and recommendations.

Repeat diagnostics after appropriate remediation.

## Common Diagnostic Codes

| Code | Description |
|---|---|
| `KERNEL_RELEASE` | Kernel below expected baseline |
| `NEW_KERNEL` | Newer installed kernel available |
| `REBOOT_REQUIRED` | Pending system reboot |
| `PACKAGE_RELEASE` | Package release mismatch |
| `APT_RELEASE` | Repository release mismatch |
| `CPU_COUNT` | Insufficient logical processors |
| `MemTotal` | Insufficient total RAM |
| `MemAvailable` | Low available RAM |
| `DISK_SPACE` | Insufficient free storage |
| `DOCKER_MISSING` | Docker CLI unavailable |
| `DOCKER_CONNECTION` | Docker daemon unreachable |
| `ENGINE_CPU` | Insufficient Docker processors |
| `ENGINE_RAM` | Insufficient Docker memory |
| `COMPOSE_MISSING` | Docker Compose unavailable |
| `NVIDIA_MODULE` | NVIDIA kernel module unconfirmed |
| `NVIDIA_DRIVER_UNAVAILABLE` | NVIDIA driver communication failed |
| `GPU_RUNTIME` | NVIDIA runtime unconfirmed |
| `VRAM` | Insufficient GPU memory |
| `VRAM_FREE` | Insufficient free GPU memory |
| `APPARMOR` | AppArmor disabled |
| `SECCOMP_UNKNOWN` | Seccomp status unavailable |
| `SECURE_BOOT` | Secure Boot disabled |

Display the complete catalog:

```bash
./preflight --list-issues
```

Suggested diagnostic commands are displayed as text.

The guidance module does not execute recommendations.

---

# 13. Docker Diagnostics

Docker diagnostics use informational Docker CLI commands.

No Docker images or containers are required.

The application evaluates the selected Docker endpoint and rejects
unsupported remote SSH and TCP endpoints.

Only Unix socket endpoints are accepted.

## Manual Verification

```bash
docker version
```

```bash
docker info
```

```bash
docker compose version
```

```bash
docker buildx version
```

## Docker API

```bash
docker version --format '{{.Client.APIVersion}}'
```

```bash
docker version --format '{{.Server.APIVersion}}'
```

## Docker Resources

```bash
docker info --format \
    'CPUs={{.NCPU}} MemoryBytes={{.MemTotal}}'
```

## Docker Runtimes

```bash
docker info --format \
    '{{range $name, $value := .Runtimes}}{{$name}} {{end}}'
```

A successful Docker API response confirms communication with
the selected daemon.

It does not verify the execution of a new container.

Docker resource information describes the Engine environment.
Individual container limits may differ.

---

# 14. NVIDIA and CUDA

## 14.1 GPU Discovery

Hermes Preflight evaluates:

- NVIDIA PCI devices on native Linux.
- Driver binding.
- NVIDIA kernel modules.
- WSL GPU virtualization.
- NVIDIA-SMI communication.
- GPU memory.
- NVIDIA Container Toolkit.
- Named Docker runtime registration.
- Preliminary CDI device discovery.

## 14.2 Manual GPU Verification

```bash
nvidia-smi
```

```bash
nvidia-smi \
    --query-gpu=index,name,driver_version,memory.total,memory.free \
    --format=csv
```

## 14.3 CUDA Driver Compatibility

Embedded baseline compatibility:

| CUDA Family | Linux Driver | Windows Driver |
|---|---:|---:|
| 11.x | 450.80.02 | 452.39 |
| 12.x | 525.60.13 | 528.33 |
| 13.x | 580 branch | 580 branch |

These are baseline minor-version compatibility checks.

Specific CUDA applications may require newer drivers, supported
GPU architectures, or additional features.

## 14.4 NVIDIA Container Toolkit

```bash
nvidia-ctk --version
```

```bash
apt-cache policy nvidia-container-toolkit
```

## 14.5 Container Device Interface

Manual inspection:

```bash
nvidia-ctk cdi list
```

```bash
docker info | grep -i -A 8 CDI
```

Hermes Preflight records detected CDI specification files and
NVIDIA CDI device identifiers when available.

CDI discovery alone does not prove working Docker GPU passthrough.

An unconfirmed named NVIDIA runtime may still produce an incomplete
assessment when runtime verification is required.

## 14.6 Host CUDA Toolkit

For container-based deployments:

```yaml
require_host_cuda: false
```

For native CUDA compilation:

```yaml
require_host_cuda: true
```

The host CUDA check verifies compiler availability.

It does not compile or execute CUDA applications.

---

# 15. WSL 2 Support

Hermes Preflight supports Ubuntu running under Windows Subsystem
for Linux.

## 15.1 Automatic WSL Detection

The application identifies WSL using Linux kernel information
and environment indicators.

When enabled, it attempts to retrieve the WSL package version through:

```bash
wsl.exe --version
```

If automatic discovery is unavailable, provide the value manually:

```bash
./preflight --wsl-version 3.0.5.0
```

The command-line value takes precedence.

## 15.2 Windows Physical Resources

When enabled, Windows PowerShell interoperability is used to request:

- Physical Windows RAM.
- Fixed disk identifiers.
- Fixed disk capacities.
- Available disk space.

Example configuration:

```yaml
wsl:
  auto_detect_version: true
  inspect_windows_resources: true
```

Windows resource discovery is informational.

The application does not automatically determine which physical
Windows volume contains the active WSL virtual disk.

## 15.3 WSL Memory

Windows physical memory and WSL-visible memory may differ.

Example:

| Resource | Capacity |
|---|---:|
| Physical Windows RAM | 24 GB |
| WSL-visible RAM | 15.62 GiB |
| Docker Engine RAM | 15.62 GiB |

WSL resource allocation can be reviewed through the Windows
configuration file:

```text
%UserProfile%\.wslconfig
```

Hermes Preflight does not modify this file.

## 15.4 WSL GPU

WSL uses GPU drivers provided by Windows.

Manual checks:

```bash
ls -l /dev/dxg
```

```bash
nvidia-smi
```

```bash
/usr/lib/wsl/lib/nvidia-smi
```

> [!WARNING]
> Do not install a native Linux NVIDIA GPU driver inside WSL
> to repair Windows GPU passthrough.

Verify the Windows driver and WSL integration first.

## 15.5 Laptop Configuration Example

For a laptop exposing approximately 16 GiB RAM to WSL and
approximately 8 GiB NVIDIA VRAM, consider the following
starting requirements:

| Configuration Key | Example Value |
|---|---:|
| `cpu.min_threads` | 8 |
| `memory.min_total_gib` | 10 |
| `memory.min_available_gib` | 6 |
| `docker.min_ram_gib` | 10 |
| `gpu.min_vram_gib` | 6 |
| `gpu.min_free_vram_gib` | 5 |

Adjust these values to the actual application workload.

---

# 16. Compatibility Matrices

Compatibility information is stored separately from diagnostic logic.

```text
src/hermes_preflight/compatibility/
├── ubuntu.json
└── nvidia.json
```

## Ubuntu Matrix

Contains:

- Ubuntu release codenames.
- Baseline kernel versions.

## NVIDIA Matrix

Contains:

- CUDA major version families.
- Linux driver baselines.
- Windows driver baselines.

## Updating Compatibility Data

1. Review the relevant official documentation.
2. Update the JSON matrix.
3. Add or update regression tests.
4. Run the test suite.
5. Rebuild the portable application.
6. Update project documentation.

The portable application embeds these matrices at build time.

Editing the source JSON files does not modify an existing `.pyz`
application.

---

# 17. JSON and Automation

## 17.1 Generate JSON

```bash
./preflight --format json
```

## 17.2 Save a Report

```bash
./preflight --format json > preflight-report.json
```

The shell creates the output file.

Existing files may be overwritten by shell redirection.

## 17.3 Report Structure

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
    "OK": 8,
    "WARN": 1,
    "ERROR": 0,
    "INCOMPATIBLE": 0,
    "SKIPPED": 0
  },
  "comparisons": [
    {
      "name": "Logical CPUs",
      "detected": 20,
      "required": 8,
      "unit": "",
      "status": "PASS"
    }
  ],
  "coverage": {
    "container_execution": "NOT_TESTED",
    "gpu_container_access": "NOT_TESTED",
    "cuda_computation": "NOT_TESTED",
    "application_deployment": "NOT_TESTED"
  }
}
```

The actual report also includes `facts` and `events`.

Statistics count diagnostic events, not individual system facts.

## 17.4 Bash Integration

```bash
#!/usr/bin/env bash

./preflight --brief

result=$?

case "$result" in
    0)
        echo "Infrastructure checks passed."
        ;;
    1)
        echo "Diagnostic errors detected."
        ;;
    2)
        echo "Infrastructure requirements violated."
        ;;
    3)
        echo "Review warnings before deployment."
        ;;
    4)
        echo "Additional verification required."
        ;;
    64)
        echo "Invalid configuration."
        ;;
    *)
        echo "Unexpected result: $result"
        ;;
esac

exit "$result"
```

## 17.5 Python Integration

```python
import json
import subprocess
import sys

result = subprocess.run(
    [
        sys.executable,
        "dist/hermes-preflight.pyz",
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

print(report["status"])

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

## 17.6 Hermes Agent Integration

Recommended orchestration workflow:

```mermaid
flowchart TD
    A["Deployment request"] --> B["PM Agent"]
    B --> C["Select project requirements"]
    C --> D["Run Hermes Preflight"]
    D --> E["Parse JSON"]
    E --> F{"Deployment status"}
    F -->|Ready| G["Continue preparation"]
    F -->|Review| H["Explain warnings"]
    F -->|Blocked| I["Prepare remediation plan"]
    H --> J["Operator decision"]
    I --> J
```

Automated agents should treat diagnostic messages as data.

Suggested commands must be reviewed before execution.

---

# 18. Building and Testing

## 18.1 Run Automated Tests

```bash
make test
```

Alternative:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=src \
python3 -B -m unittest discover -s tests -v
```

## 18.2 Build the Release

```bash
make build
```

Alternative:

```bash
python3 -B build.py
```

## 18.3 Build Process

The release builder performs the following operations:

1. Validate the standard configuration.
2. Validate the root configuration when present.
3. Execute automated tests.
4. Create the portable Python application.
5. Validate the portable entry point.
6. Validate portable configuration loading.
7. Verify diagnostic guidance availability.
8. Create the source ZIP archive.
9. Verify ZIP archive integrity.
10. Generate SHA-256 checksums.

The existing external runtime configuration is preserved.

## 18.4 Makefile Reference

| Command | Purpose |
|---|---|
| `make test` | Execute automated tests |
| `make build` | Create release artifacts |
| `make run` | Run standard diagnostics |
| `make full` | Run detailed diagnostics |
| `make brief` | Run compact diagnostics |
| `make json` | Generate JSON |
| `make validate` | Validate runtime configuration |
| `make issues` | Display diagnostic catalog |

GNU Make treats nonzero process exit codes as recipe failures.

A successful diagnostic execution with warnings returns exit code 3.

Use the direct application command when processing diagnostic status
codes in automation.

## 18.5 Running from Source

```bash
PYTHONPATH=src \
python3 -B -m hermes_preflight \
    --config configs/default.yaml \
    --log-level 3
```

## 18.6 Testing Coverage

The automated test suite includes selected tests for:

- Version comparison.
- Configuration parsing.
- Configuration migration.
- Diagnostic severity priority.
- Event deduplication.
- Docker API field parsing.
- Remote Docker endpoint rejection.
- Guidance generation.
- Security policies.
- Compatibility matrices.
- Windows output decoding.
- Requirement comparison.
- Diagnostic statistics.

Mock-based tests do not replace integration testing on real machines.

---

# 19. Troubleshooting

## Application File Not Found

Error:

```text
python3: can't open file 'hermes-preflight.pyz'
```

Verify the working directory:

```bash
pwd
ls -lah
ls -lah dist/
```

From the project root:

```bash
python3 dist/hermes-preflight.pyz
```

From the distribution directory:

```bash
python3 hermes-preflight.pyz
```

Alternatively:

```bash
./preflight
```

## Launcher Permission Denied

```bash
bash preflight
```

Alternatively, restore execution permission on the launcher:

```bash
chmod +x preflight
```

## Configuration Changes Are Ignored

Display the selected configuration:

```bash
./preflight --log-level 3 | grep configuration
```

Select the intended configuration explicitly:

```bash
./preflight --config configs/my-machine.yaml
```

## Invalid Configuration

```bash
./preflight --validate-config
```

Check:

- Indentation.
- Quoted version strings.
- Required configuration keys.
- Boolean values.
- Security policy values.
- Configuration schema version.

## Docker Connection Failure

```bash
systemctl is-active docker
```

```bash
docker context ls
```

```bash
ls -l /var/run/docker.sock
```

```bash
id
```

```bash
./preflight --explain DOCKER_CONNECTION
```

## NVIDIA Driver Failure

```bash
nvidia-smi
```

```bash
./preflight --explain NVIDIA_DRIVER_UNAVAILABLE
```

Native Ubuntu:

```bash
modinfo nvidia
dkms status
```

WSL:

```bash
ls -l /dev/dxg
```

## Insufficient Memory

```bash
free -h
```

```bash
./preflight --explain MemTotal
```

Review both physical host resources and virtual machine allocation.

## WSL Version Detection Failed

Check Windows interoperability:

```bash
command -v wsl.exe
```

```bash
wsl.exe --version
```

Supply the version explicitly if automatic detection is unavailable:

```bash
./preflight --wsl-version 3.0.5.0
```

## Unexpected Internal Error

Collect:

```bash
python3 --version
```

```bash
./preflight --version
```

```bash
./preflight --validate-config
```

```bash
./preflight --log-level 3
```

Review sensitive information before sharing terminal output.

---

# 20. Security and Privacy

## 20.1 Diagnostic Application

The diagnostic application does not intentionally:

- Install or remove software.
- Update package repositories.
- Modify configuration files.
- Create Docker containers.
- Download Docker images.
- Delete Docker data.
- Change user permissions.
- Apply automatic remediation.
- Execute suggested commands through sudo.

## 20.2 Active Diagnostics

Standard diagnostics may execute:

- Docker informational commands.
- NVIDIA-SMI.
- NVIDIA CDI inventory commands.
- WSL version queries.
- Windows PowerShell resource queries.

Docker API requests may activate a socket-managed Docker service.

NVIDIA-SMI may initialize GPU resources.

System services and external utilities may generate their own logs.

## 20.3 Passive Mode

Passive mode disables:

- Docker API requests.
- NVIDIA-SMI execution.
- NVIDIA CDI inventory execution.
- Automatic WSL package queries.
- Windows PowerShell resource queries.

Other local system inspection commands may still execute.

## 20.4 User Permissions

Run diagnostics using the account intended for deployment.

Use elevated privileges only when independently reviewing specific
diagnostic recommendations that require them.

Do not grant unnecessary Docker socket access.

## 20.5 Report Privacy

Diagnostic reports may contain:

- Operating system details.
- Kernel versions.
- Package versions.
- Hardware identifiers.
- Filesystem paths.
- Windows drive identifiers.
- Docker endpoint information.
- GPU model and driver information.
- Diagnostic command errors.

Review reports before sharing them externally.

## 20.6 Build Operations

The build system creates and updates project artifacts.

Read-only diagnostic behavior applies to the diagnostic application.

Build, installation, upgrade, archive extraction, and manual
configuration editing are separate filesystem operations.

---

# 21. Known Limitations

Hermes Preflight 0.2.0 does not currently verify:

- Docker container execution.
- Actual GPU passthrough into a container.
- CUDA kernel execution.
- AI model loading.
- AI inference performance.
- Model-specific memory requirements.
- Docker registry connectivity.
- Internet connectivity.
- DNS resolution success.
- External API availability.
- Telegram connectivity.
- Complete firewall policy.
- Complete operating system security compliance.
- Complete NVIDIA CDI integration.
- WSL virtual disk physical hosting location.

Additional limitations:

- Compatibility matrices require manual maintenance.
- The configuration parser implements a restricted YAML subset.
- Numeric version comparison does not implement every package
  manager version ordering rule.
- Resource measurements represent the current system state.
- The compatibility matrix assumes supported x86_64 CUDA conditions.
- Manually installed software may not appear in dpkg metadata.
- Docker Desktop resource verification is partial.
- A detected security feature does not guarantee enforcement
  for every individual container.

Repeat the assessment before important deployments.

---

# 22. Development Guidelines

## 22.1 Adding a Diagnostic Check

1. Identify the affected subsystem.
2. Define configuration requirements.
3. Collect the relevant system facts.
4. Implement diagnostic evaluation.
5. Register a stable diagnostic code.
6. Add human-readable guidance.
7. Update the structured comparison report when applicable.
8. Add regression tests.
9. Update documentation.
10. Update the changelog.

## 22.2 Recording Facts

```python
report.fact("host_cpu", cpu_count)
```

## 22.3 Recording Diagnostic Events

```python
report.add(
    "INCOMPATIBLE",
    "CPU",
    "CPU_COUNT",
    f"Insufficient logical CPUs: {cpu_count}"
)
```

## 22.4 Development Requirements

- Keep diagnostic codes stable whenever possible.
- Preserve machine-readable JSON compatibility.
- Use explicit subprocess argument lists.
- Avoid automatic infrastructure modification.
- Avoid collecting unnecessary sensitive information.
- Document configuration changes.
- Add tests for corrected defects.
- Preserve user configurations during upgrades.
- Keep all technical documentation in English.

## 22.5 Release Checklist

- [ ] Update package version.
- [ ] Update package metadata.
- [ ] Review compatibility matrices.
- [ ] Validate configuration migration.
- [ ] Run automated tests.
- [ ] Validate console output.
- [ ] Validate JSON output.
- [ ] Verify exit code behavior.
- [ ] Review diagnostic recommendations.
- [ ] Update README.md.
- [ ] Update CHANGELOG.md.
- [ ] Build portable application.
- [ ] Verify ZIP integrity.
- [ ] Generate checksums.
- [ ] Perform physical-machine integration tests.

---

# 23. Roadmap

Potential future development:

- [ ] Full YAML support.
- [ ] Configuration inheritance.
- [ ] Independent diagnostic module selection.
- [ ] JSON schema publication.
- [ ] Markdown report export.
- [ ] Historical report comparison.
- [ ] Physical WSL virtual disk location detection.
- [ ] Improved CDI integration verification.
- [ ] Rootless Docker diagnostics.
- [ ] Docker Compose configuration validation.
- [ ] Optional container execution diagnostics.
- [ ] Optional CUDA workload verification.
- [ ] Local LLM memory estimation.
- [ ] Local model server endpoint diagnostics.
- [ ] OpenAI-compatible API validation.
- [ ] Hermes Agent integration.
- [ ] Python Wheel distribution.
- [ ] Automated release pipeline.

These items represent proposed development directions.

---

# 24. References

## Docker

- [Docker Documentation](https://docs.docker.com/)
- [Docker Engine Installation](https://docs.docker.com/engine/install/ubuntu/)
- [Docker Engine API](https://docs.docker.com/reference/api/engine/)
- [Docker Version](https://docs.docker.com/reference/cli/docker/version/)
- [Docker System Information](https://docs.docker.com/reference/cli/docker/system/info/)
- [Docker Daemon](https://docs.docker.com/reference/cli/dockerd/)
- [Docker AppArmor Security](https://docs.docker.com/engine/security/apparmor/)

## NVIDIA

- [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/)
- [NVIDIA Container Toolkit Installation](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)
- [NVIDIA CDI Support](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/cdi-support.html)
- [CUDA Compatibility](https://docs.nvidia.com/deploy/cuda-compatibility/)
- [CUDA on WSL](https://docs.nvidia.com/cuda/wsl-user-guide/)

## Ubuntu

- [Ubuntu Documentation](https://documentation.ubuntu.com/)
- [Ubuntu Kernel Lifecycle](https://ubuntu.com/kernel/lifecycle)
- [Ubuntu NVIDIA Drivers](https://ubuntu.com/server/docs/nvidia-drivers-installation/)

## Microsoft WSL

- [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl/)
- [WSL Configuration](https://learn.microsoft.com/windows/wsl/wsl-config)
- [WSL Commands](https://learn.microsoft.com/windows/wsl/basic-commands)

## Python

- [Python Documentation](https://docs.python.org/3/)
- [Python Zip Applications](https://docs.python.org/3/library/zipapp.html)
- [Python Subprocess](https://docs.python.org/3/library/subprocess.html)
- [Python Unit Testing](https://docs.python.org/3/library/unittest.html)

---

## Project Status

Hermes Preflight is an infrastructure assessment component
developed as part of the HermesBase project.

Its responsibilities are to discover infrastructure capabilities,
evaluate requirements, explain diagnostic findings, and provide
structured results for operators and automation systems.

Infrastructure remediation and application deployment remain
separate responsibilities.

See [CHANGELOG.md](CHANGELOG.md) for release history.