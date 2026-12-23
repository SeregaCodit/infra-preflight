"""Read-only Linux and WSL diagnostics."""

import os
import platform
import re

from pathlib import Path

from .common import GIB, architecture, ge, read, run


from .compatibility import kernel_baselines, ubuntu_releases
KERNELS = kernel_baselines()

RELEASES = ubuntu_releases()


def os_info():

    data = {}

    for line in read("/etc/os-release").splitlines():

        if "=" in line:

            key, value = line.split("=", 1)
            data[key] = value.strip().strip('"')

    return data


def packages(report):

    code, output, detail = run([
        "dpkg-query",
        "-W",
        "-f=${db:Status-Status}\t${Package}\t${Version}\n"
    ])

    result = {}

    if code:

        report.add(
            "SKIPPED", "SYSTEM", "DPKG_DATABASE", detail
        )

        return result

    for line in output.splitlines():

        fields = line.split("\t")

        if len(fields) == 3 and fields[0] == "installed":
            result[fields[1]] = fields[2]

    return result


def storage(report, path, required):

    try:

        stats = os.statvfs(path)

        free = stats.f_bavail * stats.f_frsize / GIB

        report.fact(f"disk_free_gib:{path}", round(free, 2))

        if free < required or free == 0:

            report.add(
                "INCOMPATIBLE", "STORAGE", "DISK_SPACE",
                f"{path}: {free:.2f} GiB free, required {required}"
            )

        if stats.f_files and stats.f_favail == 0:

            report.add(
                "INCOMPATIBLE", "STORAGE", "INODES",
                f"No free inodes on {path}"
            )

        if stats.f_flag & getattr(os, "ST_RDONLY", 1):

            report.add(
                "INCOMPATIBLE", "STORAGE", "READ_ONLY",
                f"Read-only filesystem: {path}"
            )

        code, output, _ = run([
            "findmnt", "-n", "-o", "FSTYPE",
            "--target", path
        ])

        if code == 0:

            report.fact(f"filesystem:{path}", output)

            if output in ("9p", "drvfs"):

                report.add(
                    "WARN", "STORAGE", "WINDOWS_MOUNT",
                    f"Windows-mounted filesystem: {path}"
                )

    except OSError as exc:

        report.add(
            "SKIPPED", "STORAGE", "STORAGE_ACCESS", str(exc)
        )


def check_repositories(report, codename, installed):

    sources = [Path("/etc/apt/sources.list")]

    base = Path("/etc/apt/sources.list.d")

    sources += list(base.glob("*.sources"))
    sources += list(base.glob("*.list"))

    repositories = []

    for source in sources:

        if not source.is_file():
            continue

        try:
            content = source.read_text(errors="replace")

        except OSError:

            report.add(
                "WARN", "SYSTEM", "APT_READ",
                f"Cannot read {source.name}"
            )

            continue

        if source.suffix == ".sources":

            for block in re.split(r"\n\s*\n", content):

                fields = {}
                current = None

                for line in block.splitlines():

                    if line.lstrip().startswith("#"):
                        continue

                    if line[:1].isspace() and current:

                        fields[current] += " " + line.strip()
                        continue

                    if ":" in line:

                        key, value = line.split(":", 1)
                        current = key.lower().strip()
                        fields[current] = value.strip()

                if fields.get("enabled", "yes").lower() == "no":
                    continue

                for suite in fields.get("suites", "").split():

                    repositories.append((
                        source.name,
                        fields.get("uris", ""),
                        suite
                    ))

        else:

            for line in content.splitlines():

                match = re.match(
                    r"^\s*deb(?:-src)?\s+"
                    r"(?:\[[^\]]+\]\s+)?"
                    r"(\S+)\s+(\S+)",
                    line
                )

                if match:

                    repositories.append((
                        source.name,
                        match.group(1),
                        match.group(2)
                    ))

    docker_repo = False
    suites = set()

    for filename, uri, suite in repositories:

        suites.add(suite)

        if "download.docker.com" in uri:
            docker_repo = True

        target = suite.split("-")[0]

        if (
            target in RELEASES.values()
            and codename
            and target != codename
        ):

            report.add(
                "WARN", "SYSTEM", "APT_RELEASE",
                f"{filename} targets {suite}, current {codename}"
            )

    report.fact("apt_suites", sorted(suites))

    if "docker-ce" in installed and not docker_repo:

        report.add(
            "WARN", "SYSTEM", "DOCKER_APT_SOURCE",
            "Official Docker APT source not detected"
        )


def check(config, report, context):

    system = config["system"]
    diagnostics = config["diagnostics"]

    release = os_info()

    os_id = release.get("ID", "")
    os_version = release.get("VERSION_ID", "")

    codename = release.get(
        "UBUNTU_CODENAME",
        release.get("VERSION_CODENAME", "")
    )

    kernel = platform.release()
    machine = platform.machine()

    wsl = (
        "microsoft" in kernel.lower()
        or bool(os.getenv("WSL_DISTRO_NAME"))
    )

    wsl2 = wsl and (
        "wsl2" in kernel.lower()
        or "microsoft-standard" in kernel.lower()
        or Path("/dev/dxg").exists()
    )

    installed = packages(report)

    context.update({
        "wsl": wsl,
        "wsl2": wsl2,
        "kernel": kernel,
        "packages": installed,
        "desktop": False,
    })

    report.fact("os", release.get("PRETTY_NAME", "Unknown"))
    report.fact("kernel", kernel)
    report.fact("architecture", machine)
    report.fact("wsl", wsl)
    report.fact("wsl2", wsl2)

    if os_id != system["os"]:

        report.add(
            "INCOMPATIBLE", "SYSTEM", "OS",
            f"Required {system['os']}, detected {os_id}"
        )

    report.minimum(
        "SYSTEM", "os_version",
        os_version, system["min_version"]
    )

    report.minimum(
        "SYSTEM", "kernel_version",
        kernel, system["min_kernel"]
    )

    if architecture(machine) != architecture(system["architecture"]):

        report.add(
            "INCOMPATIBLE", "CPU", "ARCH",
            f"Unsupported architecture: {machine}"
        )

    if wsl and not system["allow_wsl"]:

        report.add(
            "INCOMPATIBLE", "SYSTEM", "WSL",
            "WSL is disabled in configuration"
        )

    if wsl and not wsl2:

        report.add(
            "WARN", "SYSTEM", "WSL_VERSION",
            "WSL 2 is not confirmed"
        )

    if Path("/.dockerenv").exists():

        report.add(
            "SKIPPED", "SYSTEM", "NESTED",
            "Running inside a container"
        )

    kernels = {kernel}

    if not wsl and diagnostics["check_kernel"]:

        baseline = KERNELS.get(os_version)

        if baseline and not ge(kernel, baseline):

            report.add(
                "WARN", "SYSTEM", "KERNEL_RELEASE",
                f"Running kernel {kernel} older than "
                f"Ubuntu {os_version} baseline {baseline}"
            )

        for path in Path("/boot").glob("vmlinuz-*"):

            kernels.add(path.name.removeprefix("vmlinuz-"))

        for name in installed:

            match = re.match(
                r"^linux-image-(?:unsigned-)?(\d.*)$",
                name
            )

            if match:
                kernels.add(match.group(1))

        for item in sorted(kernels):

            if item == kernel:
                continue

            code, _, _ = run([
                "dpkg", "--compare-versions",
                item, "gt", kernel
            ])

            if code == 0:

                report.add(
                    "WARN", "SYSTEM", "NEW_KERNEL",
                    f"Newer installed kernel: {item}"
                )

    context["kernels"] = kernels

    report.fact("installed_kernels", sorted(kernels))

    if diagnostics["check_reboot"] and not wsl:

        if Path("/var/run/reboot-required").exists():

            report.add(
                "WARN", "SYSTEM", "REBOOT_REQUIRED",
                "System reports reboot required"
            )

    if diagnostics["check_dpkg"]:

        code, output, detail = run(["dpkg", "--audit"])

        if code:

            report.add(
                "SKIPPED", "SYSTEM", "DPKG_AUDIT", detail
            )

        elif output:

            report.add(
                "ERROR", "SYSTEM", "DPKG_INCOMPLETE", output
            )

        else:

            report.add(
                "OK", "SYSTEM", "DPKG_OK",
                "dpkg audit passed"
            )

        code, output, _ = run(["apt-mark", "showhold"])

        if not code and output:

            report.add(
                "WARN", "SYSTEM", "HELD_PACKAGES",
                "Held packages: " + ", ".join(output.splitlines())
            )

    if diagnostics["check_packages"]:

        foreign = {}

        for name, value in installed.items():

            if not name.startswith((
                "docker", "containerd", "nvidia",
                "libnvidia", "cuda", "linux-modules-nvidia"
            )):

                continue

            report.fact("package:" + name, value)

            match = re.search(
                r"ubuntu[.~_-]?(\d{2}\.\d{2})",
                value,
                re.I
            )

            target = match.group(1) if match else None

            for number, release_name in RELEASES.items():

                if re.search(
                    rf"(?:^|[~.+_-]){release_name}(?:$|[~.+_-])",
                    value
                ):

                    target = number
                    break

            if target and target != os_version:

                foreign.setdefault(target, []).append(name)

        for target, names in foreign.items():

            report.add(
                "WARN", "SYSTEM", "PACKAGE_RELEASE",
                f"Target Ubuntu {target} on {os_version}: "
                + ", ".join(sorted(names))
            )

        for first, second in [
            ("docker-ce", "docker.io"),
            ("containerd.io", "containerd")
        ]:

            if first in installed and second in installed:

                report.add(
                    "INCOMPATIBLE", "DOCKER", "PACKAGE_CONFLICT",
                    f"{first} and {second} installed together"
                )

    if diagnostics["check_repositories"]:

        check_repositories(report, codename, installed)

    cpuinfo = read("/proc/cpuinfo")

    model = re.search(
        r"^model name\s*:\s*(.+)",
        cpuinfo,
        re.M
    )

    if model:
        report.fact("cpu_model", model.group(1))

    try:
        cpus = len(os.sched_getaffinity(0))

    except (OSError, AttributeError):
        cpus = os.cpu_count() or 0

    report.fact("host_cpu", cpus)

    if cpus < config["cpu"]["min_threads"]:

        report.add(
            "INCOMPATIBLE", "CPU", "CPU_COUNT",
            f"Insufficient logical CPUs: {cpus}"
        )

    avx2 = bool(re.search(r"\bavx2\b", cpuinfo))

    report.fact("avx2", avx2)

    if config["cpu"]["require_avx2"] and not avx2:

        report.add(
            "INCOMPATIBLE", "CPU", "AVX2",
            "AVX2 unavailable"
        )

    memory = {}

    for line in read("/proc/meminfo").splitlines():

        match = re.match(r"^(\w+):\s+(\d+)", line)

        if match:

            memory[match.group(1)] = (
                int(match.group(2)) / 1048576
            )

    for key, requirement, severity in [
        ("MemTotal", "min_total_gib", "INCOMPATIBLE"),
        ("MemAvailable", "min_available_gib", "WARN"),
        ("SwapTotal", "min_swap_gib", "WARN"),
    ]:

        if key not in memory:

            report.add(
                "SKIPPED", "MEMORY", key,
                f"Cannot determine {key}"
            )

            continue

        actual = memory[key]

        report.fact(key + "_gib", round(actual, 2))

        if actual < config["memory"][requirement]:

            report.add(
                severity, "MEMORY", key,
                f"{key}: {actual:.2f} GiB below requirement"
            )

    storage(
        report,
        config["storage"]["path"],
        config["storage"]["min_free_gib"]
    )

    report.fact(
        "cgroup_controllers",
        read("/sys/fs/cgroup/cgroup.controllers").split()
    )

    report.fact(
        "namespaces",
        sorted(p.name for p in Path("/proc/self/ns").glob("*"))
    )

    if diagnostics["check_network"]:

        routes = read("/proc/net/route").splitlines()[1:]

        if not any(
            len(line.split()) > 1
            and line.split()[1] == "00000000"
            for line in routes
        ):

            report.add(
                "WARN", "NETWORK", "DEFAULT_ROUTE",
                "No IPv4 default route"
            )

        if not re.search(
            r"^\s*nameserver\s+",
            read("/etc/resolv.conf"),
            re.M
        ):

            report.add(
                "WARN", "NETWORK", "DNS",
                "No configured DNS nameservers"
            )

        forwarding = read("/proc/sys/net/ipv4/ip_forward")

        report.fact("ipv4_forwarding", forwarding)

        if forwarding == "0" and not wsl:

            report.add(
                "WARN", "NETWORK", "FORWARDING",
                "IPv4 forwarding disabled"
            )

    else:

        report.set_state("NETWORK", "NOT_REQUIRED")
