# NVIDIA and CUDA

[Project home](../README.md) · [Documentation](README.md)

NVIDIA hardware, GPU memory, driver compatibility, Container Toolkit and CDI.

---

## Contents

- [16. NVIDIA and CUDA](#16-nvidia-and-cuda)

---

## 16. NVIDIA and CUDA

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

### 16.1 GPU Discovery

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

### 16.2 GPU Memory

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

### 16.3 Multiple GPUs

The configured single-GPU memory requirement is important for workloads that must fit on one device.

Two GPUs with 8 GiB each do not automatically satisfy a single-GPU requirement of 16 GiB.

Distributed inference and multi-GPU model splitting require workload-specific validation.

### 16.4 NVIDIA Driver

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

### 16.5 CUDA Compatibility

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

### 16.6 NVIDIA Container Toolkit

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

### 16.7 Container Device Interface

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

### 16.8 Host CUDA Toolkit

GPU-accelerated Docker applications commonly provide CUDA user-space libraries inside their container images.

In such deployments, a complete host CUDA development toolkit may be unnecessary.

The standard configuration uses:

```yaml
gpu:
  require_host_cuda: false
```

Enable this requirement when the deployment depends on host-side CUDA development tools.

---

[Back to documentation](README.md) · [Project home](../README.md)
