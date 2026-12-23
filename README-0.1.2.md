# Hermes Preflight 0.1.2

Read-only infrastructure diagnostics for Linux and WSL 2.

## Requirements

- Python 3.10 or later
- No external Python dependencies

## Quick start

    python3 dist/hermes-preflight.pyz

## Full report

    python3 dist/hermes-preflight.pyz --log-level 3

## Compact report

    python3 dist/hermes-preflight.pyz --brief

## Explain a diagnostic code

    python3 dist/hermes-preflight.pyz --explain APPARMOR

## List known diagnostic codes

    python3 dist/hermes-preflight.pyz --list-issues

## JSON report

    python3 dist/hermes-preflight.pyz --format json

## Passive mode

    python3 dist/hermes-preflight.pyz --passive

Passive mode avoids Docker API and NVIDIA-SMI calls.

## Configuration

    python3 dist/hermes-preflight.pyz --config system-check.yaml

The application supports a restricted YAML subset.
Use two spaces for nesting and double quotes for versions.

## WSL

    python3 dist/hermes-preflight.pyz --wsl-version 3.0.5.0

Use the actual WSL package version reported by Windows.

## Diagnostic guidance

Warnings, errors, incompatible requirements and skipped checks
include explanations, diagnostic commands and recommendations.

Suggested commands are never executed by the guidance module.

## Build and test

    make test
    make build

Alternatively:

    python3 -B build.py

## Exit codes

- 0 READY
- 1 FAILED
- 2 INCOMPATIBLE
- 3 READY_WITH_WARNINGS
- 4 INCOMPLETE
- 64 CONFIG_ERROR or UNKNOWN_CODE

## Limitations

The checker does not start containers or download images.
Docker API calls may activate a socket-managed Docker service.
GPU passthrough and CUDA computation are not tested.
