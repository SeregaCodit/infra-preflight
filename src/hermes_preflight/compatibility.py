"""Load embedded compatibility matrices."""

import json

from importlib.resources import files


def matrix(name):

    if name not in {"ubuntu", "nvidia"}:
        raise ValueError(f"Unknown matrix: {name}")

    resource = (
        files("hermes_preflight")
        .joinpath("compatibility")
        .joinpath(name + ".json")
    )

    return json.loads(resource.read_text(encoding="utf-8"))


def kernel_baselines():

    return matrix("ubuntu")["kernels"]


def ubuntu_releases():

    return matrix("ubuntu")["releases"]


def cuda_baselines():

    return {
        int(key): tuple(value)
        for key, value in matrix("nvidia")["cuda"].items()
    }
