"""Docker diagnostics without container or image operations."""

import json
import os
import re
import shutil

from .common import GIB, architecture, ge, run, version
from .system import storage


def endpoint(binary):

    context = os.getenv("DOCKER_CONTEXT")

    if not context and os.getenv("DOCKER_HOST"):

        return os.environ["DOCKER_HOST"]

    command = [binary, "context", "inspect"]

    if context:
        command.append(context)

    command.extend([
        "--format",
        "{{.Endpoints.docker.Host}}"
    ])

    code, output, _ = run(command)

    return output if code == 0 else None


def check(config, report, context):

    settings = config["docker"]

    context["docker_connected"] = False
    context["runtimes"] = []

    if not settings["required"]:

        report.set_state("DOCKER", "NOT_REQUIRED")
        return

    binary = shutil.which("docker")

    if not binary:

        report.add(
            "ERROR", "DOCKER", "DOCKER_MISSING",
            "Docker CLI unavailable"
        )

        return

    report.fact("docker_cli_path", binary)

    if (
        context["passive"]
        or not config["diagnostics"]["docker_api"]
    ):

        report.add(
            "SKIPPED", "DOCKER", "DOCKER_API_DISABLED",
            "Docker API disabled"
        )

        return

    target = endpoint(binary)

    if not target or not target.startswith("unix:///"):

        report.add(
            "ERROR", "DOCKER", "DOCKER_ENDPOINT",
            "Local Docker Unix socket required"
        )

        return

    report.fact("docker_endpoint", target)

    environment = dict(os.environ)

    for key in (
        "DOCKER_CONTEXT",
        "DOCKER_HOST",
        "DOCKER_TLS_VERIFY",
        "DOCKER_CERT_PATH",
    ):

        environment.pop(key, None)

    def docker(*arguments):

        return run(
            [binary, "--host", target, *arguments],
            environment=environment
        )

    code, output, detail = docker(
        "version", "--format", "{{json .}}"
    )

    if code:

        report.add(
            "ERROR", "DOCKER", "DOCKER_CONNECTION",
            detail or output
        )

        return

    try:

        data = json.loads(output)

        client = data["Client"]
        server = data["Server"]

        engine = version(server["Version"])
        client_version = version(client["Version"])

        api = version(client.get("ApiVersion") or client.get("APIVersion"))
        minimum = version(server.get("MinAPIVersion") or server.get("MinApiVersion"))
        maximum = version(server.get("ApiVersion") or server.get("APIVersion"))

    except (ValueError, KeyError, TypeError, AttributeError):

        report.add(
            "ERROR", "DOCKER", "DOCKER_RESPONSE",
            "Invalid docker version response"
        )

        return

    context["docker_connected"] = True

    report.fact("docker_cli", client_version)

    report.minimum(
        "DOCKER", "docker_engine",
        engine, settings["min_version"]
    )

    report.minimum(
        "DOCKER", "docker_api",
        api, settings["min_api"]
    )

    report.fact("docker_api_min", minimum)
    report.fact("docker_api_max", maximum)

    if api and minimum and not ge(api, minimum):

        report.add(
            "INCOMPATIBLE", "DOCKER", "API_MINIMUM",
            "Client API below Engine minimum"
        )

    if api and maximum and not ge(maximum, api):

        report.add(
            "INCOMPATIBLE", "DOCKER", "API_MAXIMUM",
            "Client API above Engine maximum"
        )

    if os.getenv("DOCKER_API_VERSION"):

        report.add(
            "WARN", "DOCKER", "FORCED_API",
            "DOCKER_API_VERSION overrides negotiation"
        )

    fields = {
        "os": "{{.OperatingSystem}}",
        "type": "{{.OSType}}",
        "arch": "{{.Architecture}}",
        "cpu": "{{.NCPU}}",
        "ram": "{{.MemTotal}}",
        "driver": "{{.Driver}}",
        "cgroup": "{{.CgroupVersion}}",
        "root": "{{.DockerRootDir}}",
        "runtime": "{{.DefaultRuntime}}",
        "runtimes": (
            "{{range $name, $value := .Runtimes}}"
            "{{$name}} {{end}}"
        ),
    }

    code, output, detail = docker(
        "info",
        "--format",
        "|".join(fields.values())
    )

    if code or len(output.split("|")) != len(fields):

        report.add(
            "ERROR", "DOCKER", "DOCKER_INFO",
            detail or "Cannot read Docker Engine resources"
        )

        return

    daemon = dict(zip(fields, output.split("|")))

    context["desktop"] = "Docker Desktop" in daemon["os"]

    context["runtimes"] = daemon["runtimes"].split()

    for name, value in daemon.items():

        report.fact("engine_" + name, value.strip())

    if daemon["type"] != "linux":

        report.add(
            "INCOMPATIBLE", "DOCKER", "ENGINE_OS",
            "Docker Engine must use Linux containers"
        )

    if architecture(daemon["arch"]) != architecture(
        config["system"]["architecture"]
    ):

        report.add(
            "INCOMPATIBLE", "DOCKER", "ENGINE_ARCH",
            "Docker Engine architecture mismatch"
        )

    try:

        cpu = int(daemon["cpu"])
        ram = int(daemon["ram"]) / GIB

        report.fact("docker_ram_gib", round(ram, 2))

        if cpu < settings["min_cpu"]:

            report.add(
                "INCOMPATIBLE", "DOCKER", "ENGINE_CPU",
                f"Docker Engine exposes only {cpu} CPUs"
            )

        if ram < settings["min_ram_gib"]:

            report.add(
                "INCOMPATIBLE", "DOCKER", "ENGINE_RAM",
                f"Docker Engine exposes only {ram:.2f} GiB"
            )

    except ValueError:

        report.add(
            "ERROR", "DOCKER", "ENGINE_RESOURCES",
            "Invalid Docker resource response"
        )

    if settings["require_cgroups_v2"] and daemon["cgroup"] != "2":

        report.add(
            "INCOMPATIBLE", "DOCKER", "CGROUPS",
            "Docker cgroups v2 required"
        )

    if context["desktop"]:

        report.add(
            "WARN", "STORAGE", "DESKTOP_STORAGE",
            "Docker Desktop virtual disk capacity unverified"
        )


    elif daemon["root"]:

        storage(
            report,
            daemon["root"],
            config["storage"]["min_free_gib"]
        )

    if settings["require_compose"]:

        code, output, detail = docker(
            "compose", "version", "--short"
        )

        if code:

            report.add(
                "ERROR", "DOCKER", "COMPOSE_MISSING",
                detail or "Docker Compose unavailable"
            )

        else:

            report.minimum(
                "DOCKER", "docker_compose",
                version(output), settings["min_compose"]
            )

    if settings["require_buildx"]:

        code, output, detail = docker("buildx", "version")

        if code:

            report.add(
                "ERROR", "DOCKER", "BUILDX_MISSING",
                detail or "Docker Buildx unavailable"
            )

        else:

            match = re.search(
                r"\bv?(\d+\.\d+(?:\.\d+)?)",
                output
            )

            report.fact(
                "docker_buildx",
                match.group(1) if match else output
            )

    report.add(
        "OK", "DOCKER", "ENGINE_CONNECTED",
        "Docker Engine API responded"
    )
