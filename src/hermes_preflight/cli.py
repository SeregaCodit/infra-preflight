"""Hermes Preflight command-line interface."""

import argparse
import json
import re
import sys

from pathlib import Path

from . import __version__

from . import (
    config,
    system,
    docker,
    gpu,
    environment,
    security,
    reporting,
)

from .common import Report

from .guidance import (
    CATALOG,
    enrich,
    explain,
    print_guidance,
)

from .compatibility import cuda_baselines


def diagnose(settings, passive=False, wsl_version=None):

    report = Report()

    context = {
        "passive": passive,
        "wsl_version": wsl_version,
        "wsl": False,
        "desktop": False,
        "packages": {},
        "kernels": set(),
        "kernel": "",
        "docker_connected": False,
        "runtimes": [],
    }

    checks = [
        ("SYSTEM", system.check),
        ("SYSTEM", environment.check),
        ("DOCKER", docker.check),
        ("GPU", gpu.check),
        ("SECURITY", security.check),
    ]

    for area, function in checks:

        try:

            function(settings, report, context)

        except Exception as exc:

            report.add(
                "ERROR",
                area,
                "INTERNAL_CHECK_ERROR",
                f"{function.__module__}: "
                f"{type(exc).__name__}: {exc}"
            )

    if settings["gpu"]["required"]:

        environment.inspect_cdi(report, context)

        target = settings["gpu"]["target_cuda"]

        if target:

            baseline = cuda_baselines().get(
                int(target.split(".")[0])
            )

            if baseline:

                minimum = baseline[1 if context["wsl"] else 0]

                report.fact("cuda_driver_minimum", minimum)
                report.fact(
                    "cuda_driver_detected",
                    report.facts.get("nvidia_driver")
                )

                report.fact(
                    "cuda_compatibility_mode",
                    "MINOR_VERSION_BASELINE"
                )

        report.facts.pop("cuda_driver_baseline", None)

    enrich(report, settings)

    for event in report.events:

        if event["code"] == "APPARMOR" and "guidance" in event:

            event["guidance"]["configuration"] = "security.apparmor"

        if (
            event["code"] == "GPU_RUNTIME"
            and context.get("nvidia_cdi_devices")
            and "guidance" in event
        ):

            event["guidance"]["detected"] = (
                "NVIDIA CDI devices found: "
                + ", ".join(context["nvidia_cdi_devices"])
            )

    return report


def main():

    parser = argparse.ArgumentParser(
        description="Hermes Preflight infrastructure diagnostics"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=__version__
    )

    parser.add_argument(
        "--config",
        type=Path,
        help="External YAML configuration"
    )

    parser.add_argument(
        "--log-level",
        type=int,
        choices=[1, 2, 3],
        help="Console logging level"
    )

    parser.add_argument(
        "--format",
        choices=["console", "json"],
        default="console",
        help="Report output format"
    )

    parser.add_argument(
        "--color",
        choices=["auto", "always", "never"],
        help="Console color policy"
    )

    parser.add_argument(
        "--passive",
        action="store_true",
        help="Disable Docker API, NVIDIA-SMI and Windows queries"
    )

    parser.add_argument(
        "--wsl-version",
        help="Override automatically detected WSL version"
    )

    parser.add_argument(
        "--validate-config",
        action="store_true"
    )

    parser.add_argument(
        "--brief",
        action="store_true",
        help="Suppress expanded diagnostic guidance"
    )

    parser.add_argument(
        "--explain",
        metavar="CODE"
    )

    parser.add_argument(
        "--list-issues",
        action="store_true"
    )

    args = parser.parse_args()

    path = args.config

    if path is None:

        candidate = (
            Path(sys.argv[0]).resolve().parent
            / "system-check.yaml"
        )

        if candidate.is_file():
            path = candidate

    try:

        settings = config.load(path)

        if args.wsl_version and not re.fullmatch(
            r"\d+(?:\.\d+){0,3}",
            args.wsl_version
        ):

            raise ValueError("Invalid WSL version")

    except (ValueError, OSError) as exc:

        if args.format == "json":

            print(json.dumps({
                "status": "CONFIG_ERROR",
                "exit_code": 64,
                "message": str(exc)
            }))

        else:

            print(f"[ERROR] Configuration: {exc}")

        return 64

    if args.list_issues:

        if args.format == "json":

            print(json.dumps(sorted(CATALOG), indent=2))

        else:

            for code in sorted(CATALOG):

                print(f"{code:<40} {CATALOG[code]['meaning']}")

        return 0

    if args.explain:

        lookup = {
            item.lower(): item
            for item in CATALOG
        }

        code = lookup.get(args.explain.lower())

        if not code:

            message = f"Unknown diagnostic code: {args.explain}"

            if args.format == "json":

                print(json.dumps({
                    "status": "UNKNOWN_CODE",
                    "exit_code": 64,
                    "message": message
                }))

            else:

                print("[ERROR] " + message)

            return 64

        import platform

        data = explain(
            code,
            {
                "wsl": "microsoft" in platform.release().lower()
            },
            settings
        )

        if code == "APPARMOR":
            data["configuration"] = "security.apparmor"

        if args.format == "json":

            print(json.dumps({
                "code": code,
                "guidance": data
            }, indent=2))

        else:

            print(f"[DIAGNOSTIC] [{code}]")
            print_guidance(data)

        return 0

    if args.validate_config:

        if args.format == "json":

            print(json.dumps({
                "status": "VALID",
                "schema": settings["version"]
            }))

        else:

            print(
                "[OK] Configuration valid. "
                f"Effective schema: {settings['version']}"
            )

        return 0

    level = args.log_level or settings["logging"]["level"]

    color = reporting.use_color(
        args.color or settings["logging"]["color"]
    )

    report = diagnose(
        settings,
        passive=args.passive,
        wsl_version=args.wsl_version
    )

    report.fact(
        "configuration",
        str(path) if path else "embedded defaults"
    )

    report.fact(
        "configuration_schema",
        settings["version"]
    )

    status, code = report.result()

    if args.format == "json":

        data = reporting.summary(report, settings)

        data.update({
            "version": __version__,
            "report_schema": "2.0",
            "container_execution_tested": False,
            "cuda_computation_tested": False,
            "areas": report.areas,
            "facts": report.facts,
            "events": report.events,
        })

        print(json.dumps(
            data,
            indent=2,
            ensure_ascii=False
        ))

        return code

    if level == 3:

        print("=" * 86)
        print(f"HERMES PREFLIGHT {__version__}")
        print("=" * 86)

        reporting.display_facts(report)

        print()
        print("DIAGNOSTIC EVENTS")
        print("-" * 86)

    for item in report.events:

        kind = item["level"]

        if level == 1 and kind not in (
            "ERROR", "INCOMPATIBLE"
        ):
            continue

        if level == 2 and kind in ("INFO", "OK"):
            continue

        print(
            f"[{reporting.paint(kind, color)}] "
            f"[{item['area']}] [{item['code']}] "
            f"{item['message']}"
        )

        if not args.brief and "guidance" in item:

            print_guidance(item["guidance"])

    reporting.print_summary(
        report,
        settings,
        level,
        color
    )

    return code
