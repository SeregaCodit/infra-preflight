"""WSL and Windows host information collection."""

import json
import os
import re
import shutil
import subprocess

from pathlib import Path

from .common import GIB, run


def decode_windows(data):

    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16", errors="replace")

    if b"\x00" in data:
        return data.decode("utf-16-le", errors="replace")

    return data.decode("utf-8-sig", errors="replace")


def detect_wsl_version():

    binary = shutil.which("wsl.exe")

    if not binary:
        return None

    try:

        result = subprocess.run(
            [binary, "--version"],
            capture_output=True,
            timeout=12,
            check=False
        )

        if result.returncode != 0:
            return None

        output = decode_windows(result.stdout)

        for line in output.splitlines():

            if "wsl" not in line.lower():
                continue

            match = re.search(
                r"\b(\d+\.\d+\.\d+(?:\.\d+)?)\b",
                line
            )

            if match:
                return match.group(1)

    except (OSError, subprocess.TimeoutExpired):

        return None

    return None


def windows_resources(report):

    binary = shutil.which("powershell.exe")

    if not binary:

        report.fact(
            "windows_resource_detection",
            "PowerShell interoperability unavailable"
        )

        return

    command = (
        "$ErrorActionPreference='Stop';"
        "$m=(Get-CimInstance Win32_ComputerSystem)"
        ".TotalPhysicalMemory;"
        "$d=@(Get-CimInstance Win32_LogicalDisk "
        "-Filter 'DriveType=3' | "
        "Select-Object DeviceID,Size,FreeSpace);"
        "[PSCustomObject]@{ram=$m;disks=$d} | "
        "ConvertTo-Json -Compress -Depth 4"
    )

    try:

        result = subprocess.run(
            [
                binary,
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                command
            ],
            capture_output=True,
            timeout=20,
            check=False
        )

        if result.returncode:
            raise ValueError("Windows resource query failed")

        data = json.loads(
            decode_windows(result.stdout)
        )

        report.fact(
            "windows_physical_ram_gib",
            round(int(data["ram"]) / GIB, 2)
        )

        disks = []

        for disk in data.get("disks") or []:

            if disk.get("Size") is None:
                continue

            disks.append({
                "drive": disk["DeviceID"],
                "total_gib": round(int(disk["Size"]) / GIB, 2),
                "free_gib": round(
                    int(disk.get("FreeSpace") or 0) / GIB,
                    2
                )
            })

        report.fact("windows_disks", disks)

    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.TimeoutExpired
    ):

        report.fact(
            "windows_resource_detection",
            "Unavailable"
        )


def check(settings, report, context):

    if not context.get("wsl"):
        return

    options = settings["wsl"]

    detected = context.get("wsl_version")

    if detected:

        report.fact("wsl_version_source", "command line")

    elif options["auto_detect_version"] and not context["passive"]:

        detected = detect_wsl_version()

        if detected:

            report.fact(
                "wsl_version_source",
                "wsl.exe --version"
            )

    context["wsl_version"] = detected

    report.minimum(
        "SYSTEM",
        "wsl_version",
        detected,
        settings["system"]["min_wsl_version"]
    )

    if (
        options["inspect_windows_resources"]
        and not context["passive"]
    ):

        windows_resources(report)


def inspect_cdi(report, context):

    if context.get("passive"):
        return

    directories = [
        Path("/etc/cdi"),
        Path("/var/run/cdi"),
    ]

    specifications = []

    for directory in directories:

        try:

            for path in directory.glob("*"):

                if (
                    path.is_file()
                    and path.suffix in (".yaml", ".json")
                ):
                    specifications.append(str(path))

        except OSError:
            continue

    report.fact("cdi_specifications", specifications)

    if not shutil.which("nvidia-ctk"):

        report.fact("nvidia_cdi_devices", [])
        return

    code, output, detail = run([
        "nvidia-ctk",
        "cdi",
        "list"
    ])

    devices = []

    if code == 0:

        devices = sorted(set(
            re.findall(
                r"nvidia\.com/gpu=[A-Za-z0-9_.:-]+",
                output + "\n" + detail
            )
        ))

    report.fact("nvidia_cdi_devices", devices)
    report.fact("nvidia_cdi_query_success", code == 0)

    context["nvidia_cdi_devices"] = devices
