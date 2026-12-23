"""Human-readable diagnostic guidance for Hermes Preflight.

This module provides recommendations only.
It never executes remediation commands.
"""


CATALOG = {}


def register(
    codes,
    meaning,
    impact,
    checks,
    recommendation,
    package=None,
    causes=None,
    reference=None,
):

    entry = {
        "meaning": meaning,
        "impact": impact,
        "checks": checks,
        "recommendation": recommendation,
    }

    if package:
        entry["package"] = package

    if causes:
        entry["possible_causes"] = causes

    if reference:
        entry["reference"] = reference

    for code in codes.split():
        CATALOG[code] = entry


# ============================================================
# Operating system
# ============================================================

register(
    "OS os_version_VERSION os_version_UNKNOWN",
    "The operating system does not match the deployment requirements "
    "or its version could not be identified.",
    "Package availability and application compatibility may differ.",
    [
        "cat /etc/os-release",
        "uname -a",
    ],
    "Verify the distribution and release against the project configuration. "
    "Use an operating system supported by the required software.",
    causes=[
        "Unsupported Linux distribution.",
        "Operating system release below the configured minimum.",
        "Missing operating system metadata.",
    ],
)

register(
    "ARCH ENGINE_ARCH",
    "The CPU architecture differs from the required architecture.",
    "Native application binaries and Docker images may fail to execute.",
    [
        "uname -m",
        "dpkg --print-architecture",
        "docker info --format '{{.Architecture}}'",
    ],
    "Use binaries and container images built for the detected architecture. "
    "Review system.architecture in the configuration.",
)

register(
    "KERNEL_RELEASE kernel_version_VERSION kernel_version_UNKNOWN",
    "The running kernel may not match the expected Linux release baseline.",
    "Kernel modules, GPU drivers and container features may be unavailable.",
    [
        "uname -r",
        "ls -1 /lib/modules/",
        "ls -lh /boot/vmlinuz*",
        "apt-cache policy linux-generic linux-image-generic",
        "cat /proc/cmdline",
    ],
    "Check whether a newer kernel is already installed. "
    "Review the bootloader selection and kernel metapackages before "
    "installing or removing kernels.",
    package="linux-generic, linux-image-generic, linux-headers-generic",
    causes=[
        "A distribution upgrade has not been followed by a reboot.",
        "The bootloader selected an older kernel.",
        "Kernel metapackages are missing or held.",
        "A custom kernel is intentionally in use.",
    ],
)

register(
    "NEW_KERNEL",
    "A newer Linux kernel is installed but is not currently running.",
    "Recent kernel fixes and newly installed driver modules may not be active.",
    [
        "uname -r",
        "ls -lh /boot/vmlinuz*",
        "cat /proc/cmdline",
    ],
    "Check the bootloader configuration and schedule a reboot when safe. "
    "Keep the existing working kernel available as a fallback.",
)

register(
    "REBOOT_REQUIRED",
    "Installed packages have requested a system reboot.",
    "Some updated components may still be using previous versions.",
    [
        "cat /var/run/reboot-required",
        "cat /var/run/reboot-required.pkgs",
    ],
    "Save your work and schedule a controlled reboot.",
)

register(
    "HELD_PACKAGES",
    "APT packages are marked as held.",
    "Held packages may prevent dependency or version updates.",
    [
        "apt-mark showhold",
        "apt-cache policy",
    ],
    "Review why each package was held before changing its hold status.",
)

register(
    "NESTED",
    "The diagnostic process appears to be running inside a container.",
    "Detected resources may describe the container instead of the host.",
    [
        "cat /proc/1/cgroup",
        "cat /proc/self/mountinfo",
    ],
    "Run Hermes Preflight directly in the target Linux environment.",
)


# ============================================================
# Package management
# ============================================================

register(
    "DPKG_DATABASE DPKG_AUDIT DPKG_INCOMPLETE",
    "The Ubuntu package database is unavailable or contains unfinished operations.",
    "Software installation and dependency resolution may fail.",
    [
        "dpkg --audit",
        "apt-get check --simulate",
        "apt-get -s --fix-broken install",
    ],
    "Review incomplete packages and dependency conflicts. "
    "Complete the interrupted package operation before deployment.",
    package="dpkg, apt",
)

register(
    "PACKAGE_RELEASE",
    "Installed packages contain markers for another Ubuntu release.",
    "Future updates may introduce dependency or compatibility problems.",
    [
        "cat /etc/os-release",
        "apt-cache policy docker-ce docker-ce-cli containerd.io",
        "apt-cache policy docker-compose-plugin docker-buildx-plugin",
    ],
    "Verify the configured repositories and installed package origins. "
    "Plan migration to packages built for the current Ubuntu release.",
    causes=[
        "An operating system upgrade retained older packages.",
        "A repository targets an outdated Ubuntu codename.",
        "Packages were installed manually.",
    ],
)

register(
    "PACKAGE_CONFLICT",
    "Potentially conflicting container packages are installed together.",
    "Docker installation, upgrades or runtime selection may fail.",
    [
        "dpkg -l | grep -E 'docker|containerd|runc'",
        "apt-cache policy docker-ce docker.io containerd containerd.io",
    ],
    "Choose a consistent package provider. "
    "Review dependencies and existing Docker data before removing packages.",
)

register(
    "APT_RELEASE APT_READ DOCKER_APT_SOURCE",
    "An APT repository is missing, inaccessible or targets another release.",
    "Required packages may be unavailable or receive incorrect updates.",
    [
        "cat /etc/os-release",
        "ls -la /etc/apt/sources.list.d/",
        "apt-cache policy docker-ce",
    ],
    "Verify repository URLs, signing keys and Ubuntu release codenames. "
    "Use the official repository instructions for the installed release.",
    reference="https://docs.docker.com/engine/install/ubuntu/",
)


# ============================================================
# WSL
# ============================================================

register(
    "WSL WSL_VERSION wsl_version_VERSION wsl_version_UNKNOWN",
    "The WSL environment or its package version could not be validated.",
    "Docker integration and GPU virtualization may be affected.",
    [
        "uname -r",
        "wsl.exe --version",
        "wsl.exe --status",
        "wsl.exe --list --verbose",
    ],
    "Check WSL from Windows PowerShell. Confirm that the distribution "
    "uses WSL 2 and that the installed WSL package meets the requirements.",
    reference="https://learn.microsoft.com/windows/wsl/",
)


# ============================================================
# CPU and memory
# ============================================================

register(
    "CPU_COUNT ENGINE_CPU",
    "The available logical processor count is below the configured minimum.",
    "Agent concurrency and inference throughput may be limited.",
    [
        "nproc",
        "lscpu",
        "cat /sys/fs/cgroup/cpu.max",
        "docker info --format '{{.NCPU}}'",
    ],
    "Review CPU allocation, processor affinity and virtualization limits. "
    "Reduce workload concurrency only if the application supports it.",
)

register(
    "AVX2",
    "The required AVX2 CPU instruction set is not exposed.",
    "Applications compiled with mandatory AVX2 support may terminate.",
    [
        "lscpu",
        "grep -m1 '^flags' /proc/cpuinfo",
    ],
    "Check physical CPU capabilities and virtualization settings. "
    "Use a compatible application build if AVX2 is unavailable.",
)

register(
    "MemTotal ENGINE_RAM",
    "Available system or Docker Engine memory is below the configured minimum.",
    "Model loading or concurrent agent execution may exceed memory capacity.",
    [
        "free -h",
        "cat /proc/meminfo",
        "cat /sys/fs/cgroup/memory.max",
        "docker info --format '{{.MemTotal}}'",
    ],
    "Review physical memory and virtual machine limits. "
    "Select a workload that fits the available memory.",
)

register(
    "MemAvailable",
    "Currently available memory is below the configured minimum.",
    "Starting additional workloads may cause memory pressure or swapping.",
    [
        "free -h",
        "ps -eo pid,comm,%mem --sort=-%mem | head -15",
    ],
    "Review memory-intensive processes and running services. "
    "Stop unnecessary workloads only after identifying their purpose.",
)

register(
    "SwapTotal",
    "Configured swap capacity is below the requested minimum.",
    "Memory pressure may trigger process termination sooner.",
    [
        "free -h",
        "swapon --show",
    ],
    "Review swap requirements for the workload. "
    "Swap does not replace sufficient physical RAM.",
)


# ============================================================
# Storage
# ============================================================

register(
    "DISK_SPACE",
    "The selected filesystem has insufficient free disk space.",
    "Docker image extraction, model downloads or persistent data writes may fail.",
    [
        "df -hT",
        "docker system df",
        "docker info --format '{{.DockerRootDir}}'",
    ],
    "Identify large files, Docker images and model storage. "
    "Move data or increase storage capacity after reviewing its purpose. "
    "Do not remove Docker volumes without verifying their contents.",
)

register(
    "INODES",
    "The filesystem has exhausted its available inodes.",
    "New files may fail to be created even when disk space remains.",
    [
        "df -i",
        "df -hT",
    ],
    "Identify directories containing unusually large numbers of small files.",
)

register(
    "READ_ONLY",
    "The selected filesystem is mounted read-only.",
    "Docker cannot persist required application data on this filesystem.",
    [
        "findmnt",
        "df -hT",
        "journalctl -k -b --no-pager | tail -80",
    ],
    "Determine whether read-only mode is intentional or caused by filesystem errors.",
)

register(
    "STORAGE_ACCESS",
    "The selected storage directory could not be inspected.",
    "Available storage capacity remains unknown.",
    [
        "docker info --format '{{.DockerRootDir}}'",
        "df -hT",
        "namei -l /var/lib/docker",
    ],
    "Verify the configured path and directory access permissions. "
    "Avoid changing Docker directory ownership merely to run diagnostics.",
)

register(
    "WINDOWS_MOUNT DESKTOP_STORAGE",
    "Storage is managed through Windows or a virtualization layer.",
    "Linux filesystem performance or physical disk capacity may differ "
    "from the reported virtual filesystem values.",
    [
        "df -hT",
        "findmnt",
    ],
    "Prefer the Linux filesystem for Linux container workloads. "
    "Check free space on the Windows volume containing the virtual disk.",
)


# ============================================================
# Docker
# ============================================================

register(
    "DOCKER_MISSING",
    "The Docker command-line executable was not found.",
    "Docker-based deployment cannot proceed through the local CLI.",
    [
        "command -v docker",
        "apt-cache policy docker-ce docker-ce-cli docker.io",
    ],
    "Install a supported Docker Engine distribution and its CLI. "
    "Verify the executable is available in PATH.",
    package="docker-ce, docker-ce-cli, containerd.io",
    reference="https://docs.docker.com/engine/install/ubuntu/",
)

register(
    "DOCKER_CONNECTION",
    "The Docker CLI cannot communicate with the Docker daemon.",
    "Docker operations are unavailable to the current user.",
    [
        "systemctl is-active docker",
        "systemctl status docker --no-pager",
        "docker context show",
        "ls -l /var/run/docker.sock",
        "id",
        "journalctl -u docker -b --no-pager | tail -60",
    ],
    "Verify daemon status, the selected Docker context and socket permissions. "
    "Use the approved access method for this machine.",
    causes=[
        "Docker daemon is stopped.",
        "The current user lacks socket access.",
        "The selected context points to an unavailable engine.",
        "Docker daemon configuration is invalid.",
    ],
)

register(
    "DOCKER_ENDPOINT",
    "A supported local Docker Unix socket could not be selected.",
    "The checker refuses to inspect an unintended remote Docker daemon.",
    [
        "docker context ls",
        "docker context show",
        "printenv DOCKER_HOST",
        "printenv DOCKER_CONTEXT",
    ],
    "Select the intended local Docker context and review environment overrides.",
)

register(
    "DOCKER_API_DISABLED",
    "Docker API diagnostics are disabled.",
    "Engine availability and runtime resources remain unverified.",
    [
        "docker version",
        "docker info",
    ],
    "Remove --passive and enable diagnostics.docker_api "
    "when active inspection is permitted.",
)

register(
    "DOCKER_RESPONSE DOCKER_INFO ENGINE_RESOURCES",
    "Docker returned an unavailable or unexpected diagnostic response.",
    "The checker could not validate Docker Engine capabilities.",
    [
        "docker version",
        "docker version --format '{{json .}}'",
        "docker info",
    ],
    "Check Docker daemon health and CLI compatibility. "
    "If Docker responds normally, report a possible parser issue.",
)

register(
    "docker_engine_VERSION docker_engine_UNKNOWN",
    "Docker Engine is below the required version or its version is unknown.",
    "Required container features may be unavailable.",
    [
        "docker version",
        "apt-cache policy docker-ce",
        "systemctl is-active docker",
    ],
    "Verify the Docker package repository and select a supported Engine release.",
    package="docker-ce",
    reference="https://docs.docker.com/engine/install/ubuntu/",
)

register(
    "docker_api_VERSION docker_api_UNKNOWN API_MINIMUM API_MAXIMUM FORCED_API",
    "The effective Docker API version is unavailable, overridden or incompatible.",
    "Docker commands or features may fail due to API negotiation problems.",
    [
        "docker version",
        "docker version --format '{{.Client.APIVersion}}'",
        "docker version --format '{{.Server.APIVersion}}'",
        "printenv DOCKER_API_VERSION",
    ],
    "Check the negotiated API and remove unintended API overrides. "
    "Verify that the CLI and Engine support the required API.",
    reference="https://docs.docker.com/reference/api/engine/",
)

register(
    "COMPOSE_MISSING docker_compose_VERSION docker_compose_UNKNOWN",
    "Docker Compose is missing, inaccessible or below the required version.",
    "Multi-container applications cannot be reliably deployed.",
    [
        "docker compose version",
        "apt-cache policy docker-compose-plugin",
    ],
    "Install or update the official Docker Compose plugin "
    "using the configured Docker repository.",
    package="docker-compose-plugin",
)

register(
    "BUILDX_MISSING",
    "The Docker Buildx plugin is unavailable.",
    "BuildKit-based image builds may fail.",
    [
        "docker buildx version",
        "apt-cache policy docker-buildx-plugin",
    ],
    "Install or repair the Docker Buildx plugin.",
    package="docker-buildx-plugin",
)

register(
    "CGROUPS",
    "Docker is not using the required cgroups version.",
    "CPU, memory and process controls may differ from project expectations.",
    [
        "docker info --format '{{.CgroupVersion}}'",
        "stat -fc %T /sys/fs/cgroup",
        "cat /proc/cmdline",
    ],
    "Review the kernel, boot configuration and Docker cgroup settings.",
)

register(
    "ENGINE_OS",
    "Docker Engine is not configured for Linux containers.",
    "Linux-based agent images cannot run in this engine mode.",
    [
        "docker info --format '{{.OSType}}'",
        "docker context ls",
    ],
    "Select a Linux Docker Engine or enable Linux containers in Docker Desktop.",
)


# ============================================================
# NVIDIA
# ============================================================

register(
    "WSL_GPU",
    "The WSL GPU virtualization interface is missing.",
    "Linux applications cannot access the Windows GPU interface.",
    [
        "ls -l /dev/dxg",
        "wsl.exe --version",
        "wsl.exe --status",
    ],
    "Verify the Windows NVIDIA driver and WSL 2 installation. "
    "Do not install a Linux NVIDIA GPU driver inside WSL.",
    reference="https://docs.nvidia.com/cuda/wsl-user-guide/",
)

register(
    "GPU_UNBOUND NVIDIA_MODULE NOUVEAU DRIVER_MISMATCH",
    "The NVIDIA GPU is not using a confirmed compatible kernel driver.",
    "GPU acceleration and CUDA workloads may be unavailable.",
    [
        "uname -r",
        "lspci -nnk | grep -A 3 -i nvidia",
        "modinfo nvidia",
        "dkms status",
        "ubuntu-drivers devices",
        "mokutil --sb-state",
    ],
    "Verify the running kernel and installed NVIDIA modules. "
    "Select an Ubuntu-supported driver matching the kernel.",
    causes=[
        "The NVIDIA module is missing for the running kernel.",
        "A kernel upgrade requires a reboot.",
        "Driver installation or DKMS compilation failed.",
        "Another driver is bound to the GPU.",
    ],
    reference="https://ubuntu.com/server/docs/nvidia-drivers-installation/",
)

register(
    "NVIDIA_SMI_MISSING NVIDIA_DRIVER_UNAVAILABLE nvidia_driver_UNKNOWN nvidia_driver_VERSION",
    "The NVIDIA driver is inaccessible, missing or below the required version.",
    "CUDA workloads cannot be considered ready.",
    [
        "command -v nvidia-smi",
        "nvidia-smi",
        "cat /proc/driver/nvidia/version",
    ],
    "Verify the driver installation and its compatibility with the running kernel. "
    "Check the required driver version before upgrading.",
)

register(
    "GPU_COUNT",
    "Fewer NVIDIA GPUs were detected than the deployment requires.",
    "The workload may not have sufficient GPU devices.",
    [
        "nvidia-smi -L",
        "lspci | grep -i nvidia",
    ],
    "Check GPU visibility, device allocation and configured GPU count.",
)

register(
    "VRAM VRAM_UNKNOWN",
    "The required amount of memory on a single GPU is unavailable or unknown.",
    "The selected model may fail to load or require CPU offloading.",
    [
        "nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv",
    ],
    "Select a smaller or more strongly quantized model, reduce context size "
    "or use a GPU with sufficient memory.",
)

register(
    "VRAM_FREE VRAM_FREE_UNKNOWN",
    "Available GPU memory is below the requested threshold or cannot be measured.",
    "Model initialization may fail because other processes occupy GPU memory.",
    [
        "nvidia-smi",
        "nvidia-smi --query-gpu=memory.total,memory.used,memory.free --format=csv",
    ],
    "Review active GPU workloads and their memory usage. "
    "Close unnecessary GPU applications when appropriate.",
)

register(
    "nvidia_container_toolkit_UNKNOWN nvidia_container_toolkit_VERSION",
    "NVIDIA Container Toolkit is missing, outdated or not detected through dpkg.",
    "Docker GPU integration remains unverified.",
    [
        "command -v nvidia-ctk",
        "nvidia-ctk --version",
        "apt-cache policy nvidia-container-toolkit",
        "dpkg -l | grep nvidia-container",
    ],
    "Verify the NVIDIA Container Toolkit repository. "
    "Install or update the toolkit if it is missing or outdated.",
    package="nvidia-container-toolkit",
    reference="https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html",
)

register(
    "GPU_RUNTIME GPU_RUNTIME_API DESKTOP_GPU",
    "NVIDIA GPU integration with Docker has not been confirmed.",
    "GPU availability inside Docker containers remains unknown.",
    [
        "docker info --format '{{range $k, $v := .Runtimes}}{{$k}} {{end}}'",
        "nvidia-ctk cdi list",
        "docker info | grep -i -A 8 CDI",
    ],
    "Verify NVIDIA Container Toolkit installation, registered runtimes "
    "and CDI device discovery. Docker Desktop manages GPU integration separately.",
    reference="https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/cdi-support.html",
)

register(
    "CUDA_MATRIX CUDA_DRIVER cuda_driver_baseline_VERSION cuda_driver_baseline_UNKNOWN",
    "CUDA driver compatibility is unknown or the driver is below the baseline.",
    "The selected CUDA runtime may reject the installed driver.",
    [
        "nvidia-smi",
        "nvidia-smi --query-gpu=driver_version --format=csv",
    ],
    "Compare the target CUDA release with NVIDIA driver requirements. "
    "Verify application-specific requirements separately.",
    reference="https://docs.nvidia.com/deploy/cuda-compatibility/",
)

register(
    "HOST_CUDA",
    "The CUDA compiler is required by configuration but was not detected.",
    "Native CUDA compilation may be unavailable.",
    [
        "command -v nvcc",
        "nvcc --version",
        "ls -ld /usr/local/cuda*",
    ],
    "Install a compatible CUDA Toolkit if native compilation is required. "
    "For container-only workloads review gpu.require_host_cuda.",
    package="CUDA Toolkit without a bundled host GPU driver",
)

register(
    "GPU_PASSIVE",
    "Active GPU diagnostics are disabled.",
    "Driver operation and VRAM cannot be fully verified.",
    [
        "nvidia-smi",
    ],
    "Remove --passive and enable diagnostics.nvidia_smi "
    "when active inspection is permitted.",
)


# ============================================================
# Network and security
# ============================================================

register(
    "DEFAULT_ROUTE",
    "No IPv4 default route was detected.",
    "External IPv4 services may be unreachable.",
    [
        "ip route",
        "ip address",
    ],
    "Check the network interface, gateway, VPN and virtual network configuration.",
)

register(
    "DNS",
    "No DNS nameserver was detected in resolv.conf.",
    "Domain names used by registries and APIs may fail to resolve.",
    [
        "cat /etc/resolv.conf",
        "resolvectl status",
    ],
    "Verify the active DNS resolver and network configuration. "
    "Under WSL also inspect Windows networking and VPN settings.",
)

register(
    "FORWARDING",
    "IPv4 forwarding is disabled.",
    "Docker bridge networking may be affected.",
    [
        "sysctl net.ipv4.ip_forward",
        "docker network ls",
    ],
    "Review Docker networking requirements and firewall policy "
    "before enabling packet forwarding.",
)

register(
    "APPARMOR",
    "AppArmor is a Linux security mechanism that restricts "
    "application and container access to system resources.",
    "Docker containers cannot use AppArmor protection provided "
    "by this kernel.",
    [
        "cat /sys/module/apparmor/parameters/enabled",
        "cat /proc/cmdline",
        "sudo aa-status",
        "docker info --format '{{json .SecurityOptions}}'",
    ],
    "Verify kernel support and boot parameters. "
    "If supported, review AppArmor packages and loaded profiles. "
    "This warning does not by itself prevent Docker from starting.",
    package="apparmor, apparmor-utils",
    causes=[
        "AppArmor disabled by kernel configuration.",
        "AppArmor disabled by boot parameters.",
        "The virtualization environment does not expose AppArmor.",
    ],
    reference="https://docs.docker.com/engine/security/apparmor/",
)

register(
    "SECCOMP",
    "The Linux Seccomp filtering interface was not confirmed.",
    "Container system-call filtering may be unavailable.",
    [
        "cat /proc/sys/kernel/seccomp/actions_avail",
        "grep Seccomp /proc/self/status",
        "docker info --format '{{json .SecurityOptions}}'",
    ],
    "Verify kernel Seccomp support and Docker security options. "
    "Do not disable container filtering to suppress this warning.",
)

register(
    "INTERNAL_CHECK_ERROR",
    "A diagnostic function raised an unexpected exception.",
    "The affected diagnostic result cannot be trusted.",
    [
        "python3 --version",
        "python3 dist/hermes-preflight.pyz --version",
        "python3 dist/hermes-preflight.pyz --validate-config",
    ],
    "Review the exception message and package version. "
    "Report this as a possible Hermes Preflight defect.",
)


# ============================================================
# Dynamic configuration values
# ============================================================

REQUIREMENTS = {
    "OS": ("system.os", "os"),
    "ARCH": ("system.architecture", "architecture"),
    "ENGINE_ARCH": ("system.architecture", "engine_arch"),
    "CPU_COUNT": ("cpu.min_threads", "host_cpu"),
    "AVX2": ("cpu.require_avx2", "avx2"),
    "MemTotal": ("memory.min_total_gib", "MemTotal_gib"),
    "MemAvailable": ("memory.min_available_gib", "MemAvailable_gib"),
    "SwapTotal": ("memory.min_swap_gib", "SwapTotal_gib"),
    "ENGINE_CPU": ("docker.min_cpu", "engine_cpu"),
    "ENGINE_RAM": ("docker.min_ram_gib", "docker_ram_gib"),
    "CGROUPS": ("docker.require_cgroups_v2", "engine_cgroup"),
    "GPU_COUNT": ("gpu.min_count", None),
    "VRAM": ("gpu.min_vram_gib", None),
    "VRAM_FREE": ("gpu.min_free_vram_gib", None),
    "DISK_SPACE": ("storage.min_free_gib", None),
    "HOST_CUDA": ("gpu.require_host_cuda", None),
    "GPU_RUNTIME": ("gpu.require_runtime", "engine_runtimes"),
    "APPARMOR": ("diagnostics.check_security", "apparmor"),
    "KERNEL_RELEASE": (None, "kernel"),
    "WSL": ("system.allow_wsl", "wsl"),
}

VERSION_REQUIREMENTS = {
    "os_version": "system.min_version",
    "kernel_version": "system.min_kernel",
    "wsl_version": "system.min_wsl_version",
    "docker_engine": "docker.min_version",
    "docker_api": "docker.min_api",
    "docker_compose": "docker.min_compose",
    "nvidia_driver": "gpu.min_driver",
    "nvidia_container_toolkit": "gpu.min_toolkit",
    "cuda_driver_baseline": "gpu.target_cuda",
}

for name, path in VERSION_REQUIREMENTS.items():

    for suffix in ("_VERSION", "_UNKNOWN"):

        REQUIREMENTS[name + suffix] = (path, name)


def config_value(settings, path):

    value = settings

    for part in path.split("."):

        if not isinstance(value, dict):
            return None

        value = value.get(part)

    return value


def explain(code, facts, settings):

    original = CATALOG.get(code)

    if not original:

        return {
            "meaning": "A diagnostic condition requires investigation.",
            "impact": "The affected component may require attention.",
            "checks": [
                "python3 dist/hermes-preflight.pyz --log-level 3",
                "python3 dist/hermes-preflight.pyz --validate-config",
            ],
            "recommendation": (
                "Review the original diagnostic message, detected system "
                "facts and project configuration."
            ),
        }

    result = dict(original)

    path, fact = REQUIREMENTS.get(code, (None, None))

    if path:

        result["configuration"] = path

        expected = config_value(settings, path)

        if expected is not None:

            if "_gib" in path:
                expected = f"At least {expected} GiB"

            elif path == "gpu.target_cuda":
                expected = f"Driver compatible with CUDA {expected}"

            elif ".min_" in path:
                expected = f"At least {expected}"

            result["expected"] = expected

    if fact and fact in facts:

        value = facts[fact]

        if value is None:
            value = "Unknown"

        elif fact.endswith("_gib"):
            value = f"{value} GiB"

        result["detected"] = value

    if code == "GPU_COUNT" and "gpus" in facts:

        result["detected"] = len(facts["gpus"])

    if code in ("VRAM", "VRAM_FREE"):

        field = "total_mib" if code == "VRAM" else "free_mib"

        values = [
            item[field]
            for item in facts.get("gpus", [])
            if item.get(field) is not None
            and (
                field == "total_mib"
                or (
                    item.get("total_mib") is not None
                    and item["total_mib"] >=
                    settings["gpu"]["min_vram_gib"] * 1024
                )
            )
        ]

        if values:

            result["detected"] = (
                f"{max(values)} MiB "
                f"({max(values) / 1024:.3f} GiB)"
            )

    if code == "DISK_SPACE":

        disks = [
            f"{key.split(':', 1)[1]}: {value} GiB"
            for key, value in facts.items()
            if key.startswith("disk_free_gib:")
        ]

        if disks:
            result["detected"] = ", ".join(disks)

    if code == "APPARMOR":

        result["expected"] = "AppArmor enabled when supported"

        if facts.get("apparmor") == "N":

            result["detected"] = "Disabled (kernel reports N)"

        if facts.get("wsl"):

            result["recommendation"] = (
                "This system uses WSL. Verify Microsoft kernel support "
                "and Docker security options. Installing Ubuntu AppArmor "
                "utilities alone may not enable kernel support. "
                "Review whether the deployment requires AppArmor."
            )

            result["package"] = (
                "apparmor-utils provides diagnostic utilities. "
                "Kernel support is a separate requirement."
            )

    if facts.get("wsl"):

        if code in ("MemTotal", "ENGINE_RAM", "MemAvailable"):

            result["recommendation"] = (
                "Review WSL memory allocation in "
                "%UserProfile%\\.wslconfig on Windows. "
                "Check available Windows RAM before increasing the WSL limit. "
                "A WSL shutdown may interrupt all running distributions."
            )

        if code in ("CPU_COUNT", "ENGINE_CPU"):

            result["recommendation"] = (
                "Review the processors setting in "
                "%UserProfile%\\.wslconfig and Windows CPU resources."
            )

        if code in (
            "NVIDIA_SMI_MISSING",
            "NVIDIA_DRIVER_UNAVAILABLE",
            "nvidia_driver_UNKNOWN",
            "nvidia_driver_VERSION",
        ):

            result["recommendation"] = (
                "Verify the NVIDIA driver in Windows and GPU support "
                "in WSL 2. Do not install a Linux GPU driver inside WSL."
            )

            result["checks"] = [
                "ls -l /dev/dxg",
                "ls -l /usr/lib/wsl/lib/nvidia-smi",
                "/usr/lib/wsl/lib/nvidia-smi",
                "wsl.exe --version",
            ]

    return result


def enrich(report, settings):

    for item in report.events:

        if item["level"] in (
            "WARN",
            "ERROR",
            "INCOMPATIBLE",
            "SKIPPED",
        ):

            item["guidance"] = explain(
                item["code"],
                report.facts,
                settings
            )


def print_guidance(data):

    labels = [
        ("meaning", "Meaning"),
        ("detected", "Detected"),
        ("expected", "Expected"),
        ("configuration", "Configuration"),
        ("impact", "Impact"),
        ("possible_causes", "Possible causes"),
        ("package", "Relevant packages"),
        ("checks", "Diagnostic commands"),
        ("recommendation", "Recommendation"),
        ("reference", "Documentation"),
    ]

    for key, label in labels:

        if key not in data:
            continue

        value = data[key]

        print(f"  {label}:")

        if isinstance(value, list):

            for entry in value:
                print(f"    - {entry}")

        else:

            print(f"    {value}")

    print()


register(
    "SECURE_BOOT SECURE_BOOT_UNKNOWN",
    "Secure Boot is disabled or its state could not be verified.",
    "Boot integrity requirements may be affected.",
    [
        "mokutil --sb-state",
    ],
    "Review firmware settings and the deployment security policy. "
    "Under WSL, verify Secure Boot from the Windows host.",
)

register(
    "APPARMOR_UNKNOWN SECCOMP_UNKNOWN",
    "The requested Linux security feature could not be verified.",
    "Security coverage remains uncertain.",
    [
        "cat /proc/cmdline",
        "docker info --format '{{json .SecurityOptions}}'",
    ],
    "Review kernel support, diagnostic permissions and security policy.",
)
