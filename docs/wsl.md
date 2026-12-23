# WSL 2

[Project home](../README.md) · [Documentation](README.md)

Windows interoperability, WSL resource allocation, GPU integration and environment-specific checks.

---

## Contents

- [17. WSL 2 Support](#17-wsl-2-support)

---

## 17. WSL 2 Support

Infra Preflight includes environment-specific diagnostics for Ubuntu running inside Windows Subsystem for Linux.

### 17.1 Automatic WSL Detection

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

### 17.2 Automatic WSL Version Discovery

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

### 17.3 Windows Resource Inspection

When supported and enabled, Windows PowerShell interoperability provides information about:

- Physical Windows memory.
- Fixed Windows disk identifiers.
- Disk capacity.
- Available disk space.

These values provide additional context for interpreting Linux resource availability.

### 17.4 WSL Memory Allocation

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

### 17.5 WSL Storage

WSL virtual disk capacity can differ from the physical free storage available on Windows.

Example:

| Filesystem | Free capacity |
|---|---:|
| WSL root filesystem | 922.4 GiB |
| Windows C drive | 300.82 GiB |

The virtual filesystem may report a larger available capacity than the physical backing storage can currently provide.

Version 0.2.0 does not automatically identify which Windows volume contains the active WSL virtual disk.

Review physical storage capacity before downloading large models or container images.

### 17.6 WSL GPU Architecture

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

### 17.7 WSL Security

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

### 17.8 Laptop Configuration Example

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

[Back to documentation](README.md) · [Project home](../README.md)
