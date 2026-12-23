"""Structured console and machine-readable reports."""

import os
import sys

from collections import Counter

from .common import ge, architecture
from .compatibility import cuda_baselines


COLORS = {
    "OK": "32",
    "PASS": "32",
    "PASSED": "32",
    "READY": "32",
    "WARN": "33",
    "WARNING": "33",
    "READY_WITH_WARNINGS": "33",
    "SKIPPED": "36",
    "INCOMPLETE": "36",
    "ERROR": "31",
    "FAILED": "31",
    "FAIL": "31",
    "INCOMPATIBLE": "31",
    "INFO": "34",
}


def paint(value, enabled):

    text = str(value)

    if enabled and text in COLORS:
        return f"\033[{COLORS[text]}m{text}\033[0m"

    return text


def use_color(mode):

    if "NO_COLOR" in os.environ:
        return False

    if mode == "always":
        return True

    return mode == "auto" and sys.stdout.isatty()


def comparisons(report, config):

    facts = report.facts
    rows = []

    def add(name, detected, expected, passed, unit="", warning=False):

        if passed is None:
            status = "UNKNOWN"

        elif passed:
            status = "PASS"

        else:
            status = "WARN" if warning else "FAIL"

        rows.append({
            "name": name,
            "detected": detected,
            "required": expected,
            "unit": unit,
            "status": status,
        })

    def number(name, actual, required, unit="", warning=False):

        try:

            passed = (
                float(actual) >= float(required)
                if actual is not None else None
            )

        except (ValueError, TypeError):

            passed = None

        add(name, actual, required, passed, unit, warning)

    def release(name, actual, required):

        if required is None:
            return

        add(
            name,
            actual,
            required,
            ge(actual, required) if actual else None
        )

    system = config["system"]
    docker = config["docker"]
    gpu = config["gpu"]

    release(
        "Operating system",
        facts.get("os_version"),
        system["min_version"]
    )

    release(
        "Linux kernel",
        facts.get("kernel_version"),
        system["min_kernel"]
    )

    if facts.get("wsl"):

        release(
            "WSL package",
            facts.get("wsl_version"),
            system["min_wsl_version"]
        )

    number(
        "Logical CPUs",
        facts.get("host_cpu"),
        config["cpu"]["min_threads"]
    )

    if config["cpu"]["require_avx2"]:

        add(
            "AVX2",
            facts.get("avx2"),
            True,
            facts.get("avx2")
        )

    number(
        "Total RAM",
        facts.get("MemTotal_gib"),
        config["memory"]["min_total_gib"],
        "GiB"
    )

    number(
        "Available RAM",
        facts.get("MemAvailable_gib"),
        config["memory"]["min_available_gib"],
        "GiB",
        True
    )

    number(
        "Swap",
        facts.get("SwapTotal_gib"),
        config["memory"]["min_swap_gib"],
        "GiB",
        True
    )

    for key, value in facts.items():

        if key.startswith("disk_free_gib:"):

            number(
                "Disk " + key.split(":", 1)[1],
                value,
                config["storage"]["min_free_gib"],
                "GiB"
            )

    if docker["required"]:

        release(
            "Docker Engine",
            facts.get("docker_engine"),
            docker["min_version"]
        )

        release(
            "Docker API",
            facts.get("docker_api"),
            docker["min_api"]
        )

        number(
            "Docker CPUs",
            facts.get("engine_cpu"),
            docker["min_cpu"]
        )

        number(
            "Docker RAM",
            facts.get("docker_ram_gib"),
            docker["min_ram_gib"],
            "GiB"
        )

        if docker["require_compose"]:

            release(
                "Docker Compose",
                facts.get("docker_compose"),
                docker["min_compose"]
            )

        if docker["require_buildx"]:

            value = facts.get("docker_buildx")

            add(
                "Docker Buildx",
                value,
                "Present",
                True if value else None
            )

        if docker["require_cgroups_v2"]:

            value = facts.get("engine_cgroup")

            add(
                "Docker cgroups",
                value,
                "2",
                str(value) == "2" if value is not None else None
            )

    if gpu["required"]:

        devices = facts.get("gpus")

        number(
            "GPU count",
            len(devices) if devices is not None else None,
            gpu["min_count"]
        )

        totals = [
            d["total_mib"] / 1024
            for d in devices or []
            if d.get("total_mib") is not None
        ]

        available = [
            d["free_mib"] / 1024
            for d in devices or []
            if d.get("free_mib") is not None
            and d.get("total_mib") is not None
            and d["total_mib"] >= gpu["min_vram_gib"] * 1024
        ]

        number(
            "Maximum GPU VRAM",
            round(max(totals), 3) if totals else None,
            gpu["min_vram_gib"],
            "GiB"
        )

        number(
            "Available GPU VRAM",
            round(max(available), 3) if available else None,
            gpu["min_free_vram_gib"],
            "GiB",
            True
        )

        release(
            "NVIDIA driver",
            facts.get("nvidia_driver"),
            gpu["min_driver"]
        )

        release(
            "CUDA driver baseline",
            facts.get("nvidia_driver"),
            facts.get("cuda_driver_minimum")
        )

        desktop = "Docker Desktop" in facts.get("engine_os", "")

        if gpu["require_toolkit"] and not (
            desktop and facts.get("wsl")
        ):

            release(
                "NVIDIA Toolkit",
                facts.get("nvidia_container_toolkit"),
                gpu["min_toolkit"]
            )

        if gpu["require_runtime"]:

            runtimes = facts.get("engine_runtimes", "").split()

            present = "nvidia" in runtimes

            add(
                "NVIDIA runtime",
                "Registered" if present else "Unverified",
                "Registered",
                True if present else None
            )

    return rows


def summary(report, settings):

    result, exit_code = report.result()

    counts = Counter(
        event["level"] for event in report.events
    )

    return {
        "status": result,
        "exit_code": exit_code,
        "infrastructure_ready": exit_code == 0,
        "deployment_status": {
            0: "READY_FOR_PREPARATION",
            1: "BLOCKED",
            2: "BLOCKED",
            3: "REVIEW_REQUIRED",
            4: "VERIFICATION_REQUIRED",
        }.get(exit_code, "UNKNOWN"),
        "statistics": {
            key: counts.get(key, 0)
            for key in [
                "INFO",
                "OK",
                "WARN",
                "ERROR",
                "INCOMPATIBLE",
                "SKIPPED",
            ]
        },
        "comparisons": comparisons(report, settings),
        "coverage": {
            "container_execution": "NOT_TESTED",
            "gpu_container_access": "NOT_TESTED",
            "cuda_computation": "NOT_TESTED",
            "application_deployment": "NOT_TESTED",
        }
    }


def display_facts(report):

    print()
    print("SYSTEM INFORMATION")
    print("-" * 80)

    for key, value in report.facts.items():

        if key == "gpus":

            for device in value:

                print()
                print(f"GPU {device['index']}")
                print(f"  Model: {device['name']}")
                print(f"  Driver: {device['driver']}")

                total = device.get("total_mib")
                free = device.get("free_mib")

                if total is not None:

                    print(
                        f"  Total VRAM: {total} MiB "
                        f"({total / 1024:.3f} GiB)"
                    )

                if free is not None:

                    print(
                        f"  Free VRAM: {free} MiB "
                        f"({free / 1024:.3f} GiB)"
                    )

                if total and free is not None:

                    print(f"  Used VRAM: {total - free} MiB")
                    print(f"  Free ratio: {free / total * 100:.2f}%")

            print()
            continue

        if key == "windows_disks":

            for disk in value:

                print(
                    f"Windows disk {disk['drive']}: "
                    f"{disk['free_gib']} GiB free / "
                    f"{disk['total_gib']} GiB"
                )

            continue

        if isinstance(value, list):
            value = ", ".join(str(x) for x in value)

        print(f"{key:<38} {value}")


def print_summary(report, settings, level, color):

    data = summary(report, settings)

    if level == 3:

        print()
        print("=" * 86)
        print("INFRASTRUCTURE REQUIREMENTS")
        print("=" * 86)

        print(
            f"{'Component':<29}"
            f"{'Detected':<24}"
            f"{'Required':<20}"
            "Status"
        )

        print("-" * 86)

        for row in data["comparisons"]:

            unit = (" " + row["unit"]) if row["unit"] else ""

            actual = (
                str(row["detected"]) + unit
                if row["detected"] is not None
                else "Unknown"
            )

            expected = str(row["required"]) + unit

            if len(actual) > 22:
                actual = actual[:19] + "..."

            print(
                f"{row['name']:<29}"
                f"{actual:<24}"
                f"{expected:<20}"
                f"{paint(row['status'], color)}"
            )

        print()
        print("SUBSYSTEM STATUS")
        print("-" * 86)

        for area, state in report.areas.items():

            print(f"{area:<30} {paint(state, color)}")

        print()
        print("DIAGNOSTIC EVENT STATISTICS")
        print("-" * 86)

        for key, count in data["statistics"].items():

            print(f"{key:<30} {count}")

        print()
        print("VERIFICATION COVERAGE")
        print("-" * 86)

        for key, value in data["coverage"].items():

            print(f"{key:<30} {value}")

        print()
        print("=" * 86)

    print(
        "[RESULT] "
        + paint(data["status"], color)
    )

    print(
        "[DEPLOYMENT] "
        + data["deployment_status"]
    )

    if level != 3:

        print(" | ".join(
            f"{area}={paint(state, color)}"
            for area, state in report.areas.items()
        ))

    if level == 3:

        print(f"Exit code: {data['exit_code']}")
        print("=" * 86)
