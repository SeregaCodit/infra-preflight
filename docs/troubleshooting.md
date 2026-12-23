# Troubleshooting

[Project home](../README.md) · [Documentation](README.md)

Common configuration, Docker, NVIDIA, memory and application execution problems.

---

## Contents

- [22. Troubleshooting](#22-troubleshooting)

---

## 22. Troubleshooting

### 22.1 Portable Application Missing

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

### 22.2 Python Cannot Open the Application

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

### 22.3 Launcher Permission Denied

Execute the launcher through Bash:

```bash
bash preflight
```

Alternatively, restore execution permission:

```bash
chmod +x preflight
```

### 22.4 Configuration Changes Are Ignored

Inspect the selected configuration:

```bash
./preflight --log-level 3 | grep configuration
```

Select the configuration explicitly:

```bash
./preflight --config configs/my-machine.yaml
```

Check whether `dist/system-check.yaml` contains an older configuration.

### 22.5 Report Layout Is Different

Force full reporting:

```bash
./preflight --log-level 3
```

Force issue-oriented reporting:

```bash
./preflight --log-level 2
```

Inspect the selected configuration's `logging.level` value.

### 22.6 Invalid Configuration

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

### 22.7 Docker Connection Failure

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

### 22.8 NVIDIA Driver Failure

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

### 22.9 NVIDIA Container Toolkit Missing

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

### 22.10 Insufficient Memory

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

### 22.11 Insufficient GPU Memory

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

### 22.12 WSL Version Detection Failed

Run inside Ubuntu:

```bash
wsl.exe --version
```

If necessary, retrieve the version from Windows PowerShell and supply it manually:

```bash
./preflight --wsl-version 3.0.5.0
```

### 22.13 Unexpected Internal Error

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

[Back to documentation](README.md) · [Project home](../README.md)
