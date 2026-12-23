"""Configurable Linux security diagnostics."""

import shutil

from .common import read, run


LEVELS = {
    "info": "INFO",
    "warning": "WARN",
    "error": "ERROR",
    "incompatible": "INCOMPATIBLE",
}


def evaluate(report, name, policy, available, message):

    report.fact(name + "_policy", policy)

    if policy == "off":
        return

    if available is True:

        report.add(
            "OK",
            "SECURITY",
            name.upper() + "_OK",
            f"{name} available"
        )

    elif available is False:

        report.add(
            LEVELS[policy],
            "SECURITY",
            name.upper(),
            message
        )

    else:

        level = (
            "SKIPPED"
            if policy in ("error", "incompatible")
            else LEVELS[policy]
        )

        report.add(
            level,
            "SECURITY",
            name.upper() + "_UNKNOWN",
            f"{name} status could not be determined"
        )


def check(config, report, context):

    if not config["diagnostics"]["check_security"]:

        report.set_state("SECURITY", "NOT_REQUIRED")
        return

    policies = config["security"]

    if all(value == "off" for value in policies.values()):

        report.set_state("SECURITY", "NOT_REQUIRED")
        return

    if policies["apparmor"] != "off":

        value = read(
            "/sys/module/apparmor/parameters/enabled"
        ).upper()

        report.fact("apparmor", value or "Unknown")

        evaluate(
            report,
            "apparmor",
            policies["apparmor"],
            {"Y": True, "N": False}.get(value),
            "AppArmor disabled"
        )

    if policies["seccomp"] != "off":

        value = read(
            "/proc/sys/kernel/seccomp/actions_avail"
        )

        report.fact("seccomp_actions", value or "Unknown")

        evaluate(
            report,
            "seccomp",
            policies["seccomp"],
            True if value else None,
            "Seccomp unavailable"
        )

    if policies["secure_boot"] != "off":

        state = None

        if context.get("wsl"):

            report.fact(
                "secure_boot",
                "Windows host status not inspected"
            )

        elif shutil.which("mokutil"):

            code, output, _ = run([
                "mokutil",
                "--sb-state"
            ])

            if code == 0:

                report.fact("secure_boot", output)

                if "SecureBoot enabled" in output:
                    state = True

                elif "SecureBoot disabled" in output:
                    state = False

        evaluate(
            report,
            "secure_boot",
            policies["secure_boot"],
            state,
            "Secure Boot disabled"
        )
