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

Infra Preflight is a portable, read-only diagnostic utility
for evaluating infrastructure readiness before deploying
Docker-based applications, AI agents and GPU workloads.

It compares detected system capabilities against configurable
requirements and provides actionable diagnostic guidance.

Designed for new installations, existing environments and
post-upgrade infrastructure verification.

**Python 3.10+** · **Ubuntu Linux** · **WSL 2** ·
**No external Python runtime dependencies**

[Documentation](docs/README.md) ·
[Configuration](docs/configuration.md) ·
[CLI Reference](docs/cli-reference.md) ·
[Troubleshooting](docs/troubleshooting.md)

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
mkdir -p ~/infra-preflight-portable

cd ~/infra-preflight-portable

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

## Features

| Area | Capabilities |
|---|---|
| System | Ubuntu, kernel, architecture and package inspection |
| Hardware | CPU, AVX2, RAM, swap and storage |
| Docker | Engine, API, Compose, Buildx and runtimes |
| NVIDIA | GPU, VRAM, driver, Container Toolkit and CDI |
| CUDA | Driver compatibility baseline assessment |
| WSL 2 | Windows interoperability and resource allocation |
| Security | AppArmor, Seccomp and Secure Boot assessment |
| Automation | JSON reports and process exit codes |
| Diagnostics | Explanations, recommendations and investigation commands |

## Diagnostic Behavior

Infra Preflight performs infrastructure inspection without
automatically installing packages, changing system configuration,
pulling Docker images or starting containers.

> [!IMPORTANT]
> Infrastructure readiness does not establish successful
> application deployment.
>
> Version 0.2.0 does not execute containers, verify GPU access
> inside a running container, perform CUDA computations or load
> AI models.

See [verification limitations](docs/diagnostics.md)
for additional details.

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

## Understanding Results

| Result | Exit code | Recommended action |
|---|---:|---|
| `READY` | 0 | Continue with workload integration tests |
| `FAILED` | 1 | Investigate diagnostic errors |
| `INCOMPATIBLE` | 2 | Resolve requirement violations |
| `READY_WITH_WARNINGS` | 3 | Review warnings |
| `INCOMPLETE` | 4 | Complete missing verification |

Configuration and diagnostic lookup errors return exit code `64`.

[Diagnostic statuses](docs/diagnostics.md) ·
[Exit codes and CLI](docs/cli-reference.md)

---

## Custom Configuration

Create a configuration for your workload using the
[standard configuration](configs/default.yaml) as a starting point.

```bash
cp -n system-check.yaml my-machine.yaml
```

Validate the configuration before running diagnostics.

```bash
python3 infra-preflight.pyz \
    --config my-machine.yaml \
    --validate-config
```

Run the assessment.

```bash
python3 infra-preflight.pyz \
    --config my-machine.yaml \
    --log-level 3
```

See the [configuration reference](docs/configuration.md)
and [WSL 2 configuration examples](docs/wsl.md).

---

## Build from Source

```bash
git clone https://github.com/SeregaCodit/infra-preflight.git

cd infra-preflight

python3 -B build.py

bash preflight --validate-config

bash preflight --log-level 3
```

The build process executes automated tests and generates
the portable application and release archive.

[Installation guide](docs/installation.md) ·
[Development and testing](docs/development.md)

---

## Documentation

| Guide | Description |
|---|---|
| [Installation](docs/installation.md) | Installation, distribution and updates |
| [Configuration](docs/configuration.md) | YAML schema and deployment requirements |
| [Command-line reference](docs/cli-reference.md) | Arguments, logging and exit codes |
| [Diagnostics](docs/diagnostics.md) | Results, compatibility and limitations |
| [Docker](docs/docker.md) | Docker Engine and container infrastructure |
| [NVIDIA and CUDA](docs/nvidia.md) | GPU and driver requirements |
| [WSL 2](docs/wsl.md) | Windows and Linux interoperability |
| [Security](docs/security.md) | Security policies and privacy |
| [Automation](docs/automation.md) | JSON, Bash and Python integration |
| [Troubleshooting](docs/troubleshooting.md) | Common diagnostic problems |
| [Architecture](docs/architecture.md) | Internal structure and responsibilities |
| [Development](docs/development.md) | Building and testing |
| [Roadmap](docs/roadmap.md) | Future development |
| [References](docs/references.md) | Vendor documentation |

[Browse all documentation](docs/README.md)

---

## Contributing

Bug reports, documentation improvements and contributions
are welcome.

- [Contribution guidelines](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Open an issue](https://github.com/SeregaCodit/infra-preflight/issues)
- [Release history](CHANGELOG.md)

---

## Project Background

Infra Preflight originated as an infrastructure diagnostic
component of the HermesBase project and evolved into an
independent deployment readiness utility.

The project is currently in early development.

---

**Repository:** [SeregaCodit/infra-preflight](https://github.com/SeregaCodit/infra-preflight)

**Application version:** 0.2.0

**Configuration schema:** 2.0

**Report schema:** 2.0
