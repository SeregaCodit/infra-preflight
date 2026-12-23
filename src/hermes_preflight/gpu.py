"""NVIDIA driver, toolkit and CUDA baseline diagnostics."""

import csv
import platform
import shutil

from pathlib import Path

from .common import read, run, version


from .compatibility import cuda_baselines
CUDA_BASELINE = cuda_baselines()


def check(config, report, context):

    settings = config["gpu"]

    if not settings["required"]:

        report.set_state("GPU", "NOT_REQUIRED")
        return

    wsl = context["wsl"]
    driver = None

    if wsl:

        if not Path("/dev/dxg").exists():

            report.add(
                "ERROR", "GPU", "WSL_GPU",
                "WSL GPU interface /dev/dxg missing"
            )

    else:

        for device in Path("/sys/bus/pci/devices").glob("*"):

            if read(device / "vendor") != "0x10de":
                continue

            if not read(device / "class").startswith("0x03"):
                continue

            report.fact(
                "nvidia_pci:" + device.name,
                read(device / "device")
            )

            link = device / "driver"

            if not link.is_symlink():

                report.add(
                    "WARN", "GPU", "GPU_UNBOUND",
                    "NVIDIA PCI device has no bound driver"
                )

            elif link.resolve().name == "nouveau":

                report.add(
                    "INCOMPATIBLE", "GPU", "NOUVEAU",
                    "NVIDIA GPU is bound to Nouveau"
                )

        driver = read("/sys/module/nvidia/version") or None

        kernels = set(context["kernels"])

        for directory in Path("/lib/modules").glob("*"):

            if directory.is_dir():
                kernels.add(directory.name)

        for kernel in sorted(kernels):

            code, output, _ = run([
                "modinfo", "-k", kernel,
                "-F", "version", "nvidia"
            ])

            report.fact(
                "nvidia_module:" + kernel,
                output if code == 0 else None
            )

            if kernel == context["kernel"] and code:

                report.add(
                    "WARN", "GPU", "NVIDIA_MODULE",
                    f"NVIDIA module unconfirmed for {kernel}"
                )

            if (
                kernel == context["kernel"]
                and driver
                and output
                and driver != output
            ):

                report.add(
                    "WARN", "GPU", "DRIVER_MISMATCH",
                    "Loaded NVIDIA driver differs from disk module"
                )

        if shutil.which("dkms"):

            code, output, _ = run(["dkms", "status"])

            if not code:
                report.fact("dkms", output)

    if (
        context["passive"]
        or not config["diagnostics"]["nvidia_smi"]
    ):

        report.add(
            "SKIPPED", "GPU", "GPU_PASSIVE",
            "NVIDIA runtime diagnostics disabled"
        )

    else:

        smi = shutil.which("nvidia-smi")

        if not smi and Path("/usr/lib/wsl/lib/nvidia-smi").is_file():
            smi = "/usr/lib/wsl/lib/nvidia-smi"

        if not smi:

            report.add(
                "ERROR", "GPU", "NVIDIA_SMI_MISSING",
                "nvidia-smi unavailable"
            )

        else:

            code, output, detail = run([
                smi,
                "--query-gpu=index,name,driver_version,"
                "memory.total,memory.free",
                "--format=csv,noheader,nounits"
            ])

            if code:

                report.add(
                    "ERROR", "GPU", "NVIDIA_DRIVER_UNAVAILABLE",
                    detail or output or "NVIDIA driver unavailable"
                )

            else:

                devices = []

                for row in csv.reader(output.splitlines()):

                    if len(row) != 5:
                        continue

                    index, name, drv, total, free = [
                        value.strip() for value in row
                    ]

                    if not index.isdigit():
                        continue

                    driver = version(drv) or driver

                    devices.append({
                        "index": int(index),
                        "name": name,
                        "driver": drv,
                        "total_mib": (
                            int(total) if total.isdigit() else None
                        ),
                        "free_mib": (
                            int(free) if free.isdigit() else None
                        ),
                    })

                report.fact("gpus", devices)

                if len(devices) < settings["min_count"]:

                    report.add(
                        "INCOMPATIBLE", "GPU", "GPU_COUNT",
                        f"Only {len(devices)} GPU devices detected"
                    )

                totals = [
                    item["total_mib"]
                    for item in devices
                    if item["total_mib"] is not None
                ]

                required = settings["min_vram_gib"] * 1024

                if not totals:

                    report.add(
                        "SKIPPED", "GPU", "VRAM_UNKNOWN",
                        "GPU memory unknown"
                    )

                elif max(totals) < required:

                    report.add(
                        "INCOMPATIBLE", "GPU", "VRAM",
                        "Insufficient single-GPU VRAM"
                    )

                else:

                    free = [
                        item["free_mib"]
                        for item in devices
                        if item["total_mib"] is not None
                        and item["total_mib"] >= required
                        and item["free_mib"] is not None
                    ]

                    if not free:

                        report.add(
                            "WARN", "GPU", "VRAM_FREE_UNKNOWN",
                            "Free VRAM unknown"
                        )

                    elif max(free) < settings["min_free_vram_gib"] * 1024:

                        report.add(
                            "WARN", "GPU", "VRAM_FREE",
                            "Currently available VRAM below requirement"
                        )

    report.minimum(
        "GPU",
        "nvidia_driver",
        driver,
        settings["min_driver"]
    )

    target = settings["target_cuda"]

    if target:

        report.fact("target_cuda", target)

        major = int(target.split(".")[0])
        baseline = CUDA_BASELINE.get(major)

        if not baseline or platform.machine() != "x86_64":

            report.add(
                "SKIPPED", "GPU", "CUDA_MATRIX",
                "Unknown CUDA compatibility matrix"
            )

        elif driver:

            report.minimum(
                "GPU",
                "cuda_driver_baseline",
                driver,
                baseline[1 if wsl else 0]
            )

        else:

            report.add(
                "SKIPPED", "GPU", "CUDA_DRIVER",
                "CUDA compatibility requires a working driver"
            )

    if settings["require_host_cuda"] and not shutil.which("nvcc"):

        report.add(
            "ERROR", "GPU", "HOST_CUDA",
            "Host CUDA compiler unavailable"
        )

    if context["desktop"] and wsl:

        report.add(
            "WARN", "GPU", "DESKTOP_GPU",
            "Docker Desktop GPU passthrough unverified"
        )

        return

    if settings["require_toolkit"]:

        toolkit = version(
            context["packages"].get("nvidia-container-toolkit")
        )

        report.minimum(
            "GPU",
            "nvidia_container_toolkit",
            toolkit,
            settings["min_toolkit"]
        )

    if settings["require_runtime"]:

        if not context["docker_connected"]:

            report.add(
                "SKIPPED", "GPU", "GPU_RUNTIME_API",
                "NVIDIA runtime requires Docker API"
            )

        elif "nvidia" not in context["runtimes"]:

            report.add(
                "SKIPPED", "GPU", "GPU_RUNTIME",
                "Named NVIDIA runtime not confirmed. "
                "Alternative CDI integration may exist"
            )

        else:

            report.add(
                "OK", "GPU", "GPU_RUNTIME_OK",
                "NVIDIA runtime registered"
            )
