"""Shared diagnostic functions."""

import os
import re
import subprocess

from pathlib import Path


GIB = 1024 ** 3


def read(path, default=""):

    try:

        return Path(path).read_text(
            encoding="utf-8",
            errors="replace"
        ).strip()

    except OSError:

        return default


def run(command, timeout=20, environment=None):

    env = dict(
        os.environ if environment is None else environment
    )

    env["LC_ALL"] = "C"
    env["PYTHONDONTWRITEBYTECODE"] = "1"

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout,
            env=env,
            check=False
        )

        return (
            result.returncode,
            result.stdout.strip(),
            result.stderr.strip()
        )

    except subprocess.TimeoutExpired:

        return 124, "", f"Timeout: {command[0]}"

    except OSError as exc:

        return 127, "", str(exc)


def version(value):

    if not value:
        return None

    value = str(value).split(":")[-1]

    match = re.match(
        r"^v?(\d+(?:\.\d+){0,3})",
        value
    )

    return match.group(1) if match else None


def version_tuple(value):

    value = version(value)

    if not value:
        return None

    parts = [int(item) for item in value.split(".")]

    return tuple((parts + [0, 0, 0, 0])[:4])


def ge(actual, minimum):

    left = version_tuple(actual)
    right = version_tuple(minimum)

    return bool(left and right and left >= right)


def architecture(value):

    return {
        "amd64": "x86_64",
        "arm64": "aarch64"
    }.get(value, value)


class Report:

    priorities = {
        "NOT_REQUIRED": 0,
        "PASSED": 0,
        "WARNING": 1,
        "INCOMPLETE": 2,
        "FAILED": 3,
        "INCOMPATIBLE": 4,
    }

    def __init__(self):

        self.events = []
        self.seen = set()
        self.facts = {}

        self.areas = {
            name: "PASSED"
            for name in (
                "SYSTEM",
                "CPU",
                "MEMORY",
                "STORAGE",
                "DOCKER",
                "GPU",
                "NETWORK",
                "SECURITY",
            )
        }

    def set_state(self, area, state):

        current = self.areas[area]

        if self.priorities[state] >= self.priorities[current]:
            self.areas[area] = state

    def add(self, level, area, code, message):

        states = {
            "WARN": "WARNING",
            "ERROR": "FAILED",
            "INCOMPATIBLE": "INCOMPATIBLE",
            "SKIPPED": "INCOMPLETE",
        }

        if level in states:
            self.set_state(area, states[level])

        message = re.sub(
            r"[\x00-\x08\x0b-\x1f\x7f]",
            "",
            str(message)
        )

        key = (area, code, message)

        if key in self.seen:
            return

        self.seen.add(key)

        self.events.append({
            "level": level,
            "area": area,
            "code": code,
            "message": message,
        })

    def fact(self, name, value):

        self.facts[name] = value

    def minimum(self, area, name, actual, minimum):

        self.fact(name, actual)

        if minimum is None:
            return

        if not version(actual):

            self.add(
                "SKIPPED",
                area,
                name + "_UNKNOWN",
                f"{name} version unknown"
            )

        elif not ge(actual, minimum):

            self.add(
                "INCOMPATIBLE",
                area,
                name + "_VERSION",
                f"{name} {actual} < {minimum}"
            )

        else:

            self.add(
                "OK",
                area,
                name + "_VERSION",
                f"{name} {actual} >= {minimum}"
            )

    def result(self):

        states = self.areas.values()

        if "INCOMPATIBLE" in states:
            return "INCOMPATIBLE", 2

        if "FAILED" in states:
            return "FAILED", 1

        if "INCOMPLETE" in states:
            return "INCOMPLETE", 4

        if "WARNING" in states:
            return "READY_WITH_WARNINGS", 3

        return "READY", 0
