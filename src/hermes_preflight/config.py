"""Dependency-free configuration reader.

Supports a restricted YAML subset:
- nested mappings using two spaces;
- quoted strings;
- nonnegative integers;
- true, false and null;
- full-line comments.
"""

import json
import re

from pathlib import Path
from importlib.resources import files


def parse(text):

    root = {}
    stack = [(-1, root)]

    for number, raw in enumerate(text.splitlines(), 1):

        if not raw.strip() or raw.lstrip().startswith("#"):
            continue

        if "\t" in raw:
            raise ValueError(f"Tabs at line {number}")

        indent = len(raw) - len(raw.lstrip(" "))

        if indent % 2:
            raise ValueError(f"Invalid indentation at line {number}")

        depth = indent // 2

        match = re.fullmatch(
            r"([a-z][a-z0-9_]*):(?:\s+(.*))?",
            raw.strip()
        )

        if not match:
            raise ValueError(f"Invalid YAML at line {number}")

        key, value = match.groups()

        while stack[-1][0] >= depth:
            stack.pop()

        if stack[-1][0] != depth - 1:
            raise ValueError(f"Invalid nesting at line {number}")

        parent = stack[-1][1]

        if key in parent:
            raise ValueError(f"Duplicate key: {key}")

        if value is None:

            parent[key] = {}
            stack.append((depth, parent[key]))
            continue

        try:

            parsed = json.loads(value)

        except ValueError as exc:

            raise ValueError(
                f"Invalid value for {key} at line {number}"
            ) from exc

        if type(parsed) not in (str, int, bool, type(None)):
            raise ValueError(f"Unsupported value for {key}")

        if type(parsed) is int and parsed < 0:
            raise ValueError(f"Negative value for {key}")

        parent[key] = parsed

    return root


def defaults():

    return parse(
        files("hermes_preflight")
        .joinpath("system-check.yaml")
        .read_text(encoding="utf-8")
    )


def validate(data, template, prefix=""):

    if not isinstance(data, dict):
        raise ValueError(f"Mapping required: {prefix}")

    unknown = set(data) - set(template)
    missing = set(template) - set(data)

    if unknown:
        raise ValueError(
            f"Unknown parameters in {prefix}: {sorted(unknown)}"
        )

    if missing:
        raise ValueError(
            f"Missing parameters in {prefix}: {sorted(missing)}"
        )

    for key, sample in template.items():

        value = data[key]
        path = prefix + key

        if isinstance(sample, dict):

            validate(value, sample, path + ".")
            continue

        if path in ("gpu.min_driver", "gpu.target_cuda"):

            if value is None:
                continue

            if not isinstance(value, str):
                raise ValueError(f"Version expected: {path}")

        elif type(value) is not type(sample):

            raise ValueError(f"Invalid type: {path}")

        if path in {
            "system.min_version",
            "system.min_kernel",
            "system.min_wsl_version",
            "docker.min_version",
            "docker.min_api",
            "docker.min_compose",
            "gpu.min_driver",
            "gpu.min_toolkit",
            "gpu.target_cuda",
        }:

            if not re.fullmatch(r"\d+(?:\.\d+){0,3}", value):
                raise ValueError(f"Invalid version: {path}")


def migrate(data):

    if data.get("version") == "1.0":

        data["version"] = "2.0"

        if isinstance(data.get("logging"), dict):

            data["logging"].setdefault("color", "auto")

        data.setdefault(
            "security",
            {
                "apparmor": "warning",
                "seccomp": "warning",
                "secure_boot": "info",
            }
        )

        data.setdefault(
            "wsl",
            {
                "auto_detect_version": True,
                "inspect_windows_resources": True,
            }
        )

    return data


def load(path=None):

    template = defaults()

    if path is None:

        data = template

    else:

        data = parse(
            Path(path).read_text(encoding="utf-8-sig")
        )

    data = migrate(data)

    validate(data, template)

    if data["logging"]["color"] not in (
        "auto", "always", "never"
    ):

        raise ValueError("Invalid logging.color")

    for key, policy in data["security"].items():

        if policy not in (
            "off", "info", "warning", "error", "incompatible"
        ):

            raise ValueError(
                f"Invalid security policy: {key}"
            )

    if data["version"] != "2.0":
        raise ValueError("Unsupported configuration version")

    if data["logging"]["level"] not in (1, 2, 3):
        raise ValueError("Invalid log level")

    if not Path(data["storage"]["path"]).is_absolute():
        raise ValueError("Storage path must be absolute")

    if data["gpu"]["required"] and data["gpu"]["min_count"] < 1:
        raise ValueError("GPU count must be at least 1")

    return data
