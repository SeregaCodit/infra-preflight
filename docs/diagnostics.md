# Diagnostics and Assessment

[Project home](../README.md) · [Documentation](README.md)

Diagnostic results, infrastructure assessment, Ubuntu inspection, compatibility and limitations.

---

## Contents

- [11. Diagnostic Statuses](#11-diagnostic-statuses)
- [13. Diagnostic Guidance](#13-diagnostic-guidance)
- [14. Ubuntu Diagnostics](#14-ubuntu-diagnostics)
- [18. Compatibility Matrices](#18-compatibility-matrices)
- [24. Known Limitations](#24-known-limitations)

---

## 11. Diagnostic Statuses

### 11.1 Event Types

| Event | Meaning |
|---|---|
| `INFO` | Informational diagnostic event |
| `OK` | Successful diagnostic check |
| `WARN` | Potential issue requiring review |
| `ERROR` | Diagnostic or infrastructure error |
| `INCOMPATIBLE` | Configured requirement violation |
| `SKIPPED` | Required verification could not be completed |

### 11.2 Subsystem Statuses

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

### 11.3 Overall Status Priority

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

### 11.4 Deployment Assessment

| Infrastructure result | Deployment assessment |
|---|---|
| `READY` | `READY_FOR_PREPARATION` |
| `READY_WITH_WARNINGS` | `REVIEW_REQUIRED` |
| `INCOMPATIBLE` | `BLOCKED` |
| `FAILED` | `BLOCKED` |
| `INCOMPLETE` | `VERIFICATION_REQUIRED` |

### 11.5 Verification Coverage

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

## 13. Diagnostic Guidance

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

### 13.1 Example Warning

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

### 13.2 Example Incompatibility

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

### 13.3 Look Up an Individual Diagnostic

```bash
./preflight --explain APPARMOR
```

JSON representation:

```bash
./preflight --explain APPARMOR --format json
```

### 13.4 Discover Available Diagnostic Codes

```bash
./preflight --list-issues
```

### 13.5 Common Diagnostic Areas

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

## 14. Ubuntu Diagnostics

### 14.1 Operating System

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

### 14.2 Installed Kernels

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

### 14.3 Package Consistency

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

### 14.4 Package Management State

Inspect incomplete package operations:

```bash
dpkg --audit
```

Review installed package states:

```bash
dpkg -l
```

### 14.5 Reboot Requirements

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

### 14.6 Repository Inspection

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

## 18. Compatibility Matrices

Compatibility data is maintained separately from the diagnostic application logic.

Current data files:

- [Ubuntu compatibility data](../src/infra_preflight/compatibility/ubuntu.json)
- [NVIDIA compatibility data](../src/infra_preflight/compatibility/nvidia.json)

### 18.1 Ubuntu Compatibility

Ubuntu compatibility information supports operating system and kernel-related assessments.

Distribution release numbers, codenames, installed packages and active kernels may need to be evaluated together.

### 18.2 NVIDIA Compatibility

NVIDIA compatibility information supports CUDA driver baseline comparisons.

Native Linux and Windows/WSL driver requirements may differ.

### 18.3 Updating Compatibility Data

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

## 24. Known Limitations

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

[Back to documentation](README.md) · [Project home](../README.md)
