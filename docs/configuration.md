# Configuration Reference

[Project home](../README.md) · [Documentation](README.md)

Configuration resolution, YAML syntax, schema, hardware requirements and diagnostic controls.

---

## Contents

- [7. Configuration](#7-configuration)
- [8. Configuration Reference](#8-configuration-reference)

---

## 7. Configuration

Infra Preflight uses a restricted YAML configuration format.

The configuration defines deployment requirements and diagnostic behavior.

Separate configurations can be maintained for different machines, applications and workloads.

### 7.1 Configuration Resolution

Configuration selection follows this priority:

1. Explicit configuration supplied through `--config`.
2. External `system-check.yaml` beside the application entry point.
3. Embedded default configuration.

For the repository launcher, the portable application is located inside `dist/`.

Its automatic external configuration is therefore:

```text
dist/system-check.yaml
```

### 7.2 Configuration Locations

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

### 7.3 Create a Custom Configuration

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

### 7.4 Multiple Machine Configurations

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

### 7.5 Change the Default Runtime Configuration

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

### 7.6 Configuration Schema

Current schema:

```yaml
version: "2.0"
```

Configuration schema versions and application versions are maintained independently.

The application supports in-memory migration of compatible schema `1.0` configurations.

Migration does not modify the original configuration file.

New configurations should use schema `2.0`.

### 7.7 Supported YAML Syntax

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

## 8. Configuration Reference

### 8.1 Standard Configuration

The standard configuration is available in [configs/default.yaml](../configs/default.yaml).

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

### 8.2 Logging

| Parameter | Type | Description |
|---|---|---|
| `logging.level` | Integer | Default console logging level |
| `logging.color` | String | Terminal color policy |

Available color policies:

- `auto`
- `always`
- `never`

### 8.3 Operating System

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

### 8.4 CPU

| Parameter | Type | Description |
|---|---|---|
| `cpu.min_threads` | Integer | Minimum logical CPU count |
| `cpu.require_avx2` | Boolean | Require AVX2 instruction support |

Logical CPU count may differ from physical CPU core count.

Virtual machines and WSL environments may expose fewer CPU resources than the physical host.

### 8.5 Memory

| Parameter | Type | Description |
|---|---|---|
| `memory.min_total_gib` | Integer | Minimum visible total RAM |
| `memory.min_available_gib` | Integer | Minimum currently available RAM |
| `memory.min_swap_gib` | Integer | Minimum swap capacity |

Available memory can change between diagnostic executions.

A system may satisfy the total memory requirement while failing the available memory requirement.

### 8.6 Storage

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

### 8.7 Docker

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

### 8.8 NVIDIA GPU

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

### 8.9 WSL

| Parameter | Type | Description |
|---|---|---|
| `wsl.auto_detect_version` | Boolean | Attempt automatic WSL package version discovery |
| `wsl.inspect_windows_resources` | Boolean | Inspect Windows physical resources through interoperability |

These settings control WSL-specific information collection.

### 8.10 Diagnostic Controls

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

### 8.11 Resource Units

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

[Back to documentation](README.md) · [Project home](../README.md)
