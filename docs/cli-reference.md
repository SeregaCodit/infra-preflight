# Command-Line Reference

[Project home](../README.md) · [Documentation](README.md)

Command-line arguments, logging levels, output formats and process exit codes.

---

## Contents

- [6. Command-Line Interface](#6-command-line-interface)
- [10. Logging and Output](#10-logging-and-output)
- [12. Exit Codes](#12-exit-codes)

---

## 6. Command-Line Interface

### 6.1 General Syntax

Repository launcher:

```bash
./preflight [OPTIONS]
```

Portable application:

```bash
python3 infra-preflight.pyz [OPTIONS]
```

Direct source execution:

```bash
PYTHONPATH=src python3 -B -m infra_preflight [OPTIONS]
```

Installed Python package:

```bash
infra-preflight [OPTIONS]
```

### 6.2 Argument Reference

| Argument | Value | Description |
|---|---|---|
| `--help` | None | Display available arguments |
| `--version` | None | Display application version |
| `--config` | File path | Select an external configuration |
| `--log-level` | `1`, `2`, `3` | Override console logging level |
| `--format` | `console`, `json` | Select output format |
| `--color` | `auto`, `always`, `never` | Select terminal color behavior |
| `--passive` | None | Disable selected active diagnostics |
| `--wsl-version` | Version | Override detected WSL package version |
| `--validate-config` | None | Validate configuration without running diagnostics |
| `--brief` | None | Hide expanded diagnostic guidance |
| `--explain` | Diagnostic code | Display an individual diagnostic explanation |
| `--list-issues` | None | List known diagnostic codes |

### 6.3 Display Help

```bash
./preflight --help
```

### 6.4 Display Version

```bash
./preflight --version
```

### 6.5 Select a Configuration

```bash
./preflight --config configs/default.yaml
```

A configuration may be located outside the project directory.

```bash
./preflight --config "$HOME/my-preflight.yaml"
```

### 6.6 Full Diagnostic Report

```bash
./preflight --log-level 3
```

Includes system information, diagnostic events, requirement comparisons, subsystem statuses, statistics and verification coverage.

### 6.7 Warnings and Errors

```bash
./preflight --log-level 2
```

Includes:

- Warnings.
- Errors.
- Incompatibilities.
- Skipped checks.
- Final assessment.

### 6.8 Critical Issues Only

```bash
./preflight --log-level 1
```

Includes errors, incompatibilities and the final assessment.

### 6.9 Compact Diagnostic Report

```bash
./preflight --log-level 2 --brief
```

The `--brief` argument hides extended explanations while preserving diagnostic messages.

### 6.10 JSON Report

```bash
./preflight --format json
```

### 6.11 Disable Terminal Colors

```bash
./preflight --color never
```

### 6.12 Passive Diagnostics

```bash
./preflight --passive
```

Passive mode reduces active interaction with Docker, NVIDIA and Windows interoperability components.

Some required capabilities may remain unverified.

### 6.13 Override WSL Version

```bash
./preflight --wsl-version 3.0.5.0
```

Use this option when automatic WSL package version discovery is unavailable.

### 6.14 Validate Configuration

```bash
./preflight \
    --config configs/default.yaml \
    --validate-config
```

### 6.15 Explain a Diagnostic Code

```bash
./preflight --explain APPARMOR
```

### 6.16 List Diagnostic Codes

```bash
./preflight --list-issues
```

Filter available Docker-related guidance:

```bash
./preflight --list-issues | grep -i docker
```

### 6.17 Combine Arguments

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 3 \
    --color never
```

Another example:

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 2 \
    --brief
```

---

## 10. Logging and Output

### 10.1 Logging Levels

Infra Preflight provides three logging levels.

| Category | Level 1 | Level 2 | Level 3 |
|---|:---:|:---:|:---:|
| System information | No | No | Yes |
| Informational events | No | No | Yes |
| Successful checks | No | No | Yes |
| Warnings | No | Yes | Yes |
| Errors | Yes | Yes | Yes |
| Incompatibilities | Yes | Yes | Yes |
| Skipped checks | No | Yes | Yes |
| Requirement comparison table | No | No | Yes |
| Detailed subsystem summary | No | No | Yes |
| Diagnostic statistics | No | No | Yes |
| Verification coverage | No | No | Yes |
| Final result | Yes | Yes | Yes |
| Deployment assessment | Yes | Yes | Yes |

#### Level 1

```bash
./preflight --log-level 1
```

Recommended for critical issue reporting.

#### Level 2

```bash
./preflight --log-level 2
```

Recommended for regular infrastructure maintenance.

#### Level 3

```bash
./preflight --log-level 3
```

Recommended for initial assessments, troubleshooting, and infrastructure documentation.

### 10.2 Logging Priority

The command-line logging level overrides the selected configuration.

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 2
```

The selected configuration remains unchanged.

Logging levels affect presentation and preserve the configured deployment requirements.

### 10.3 Output Differences Between Configurations

Ubuntu and WSL 2 use the same console reporting rules.

Different configurations can produce significantly different report layouts when their logging levels differ.

In the current repository:

- `configs/default.yaml` specifies logging level 3.
- `src/infra_preflight/system-check.yaml` specifies logging level 3.
- The portable build embeds `configs/default.yaml`.
- An existing `dist/system-check.yaml` is preserved during subsequent builds.

Use an explicit logging level when comparing machines or configurations.

```bash
./preflight \
    --config configs/default.yaml \
    --log-level 3
```

```bash
./preflight \
    --config configs/my-machine.yaml \
    --log-level 3
```

### 10.4 Brief Mode

```bash
./preflight --log-level 2 --brief
```

Brief mode hides expanded diagnostic explanations.

It does not change the logging level or remove the level 3 report tables.

### 10.5 Terminal Colors

Automatic detection:

```bash
./preflight --color auto
```

Always enable colors:

```bash
./preflight --color always
```

Disable colors:

```bash
./preflight --color never
```

### 10.6 Example Requirement Comparison

Illustrative output:

```text
INFRASTRUCTURE REQUIREMENTS

Component              Detected          Required         Status
Operating system       26.04             22.04            PASS
Linux kernel           6.18              5.15             PASS
Logical CPUs           20                8                PASS
AVX2                   True              True             PASS
Total RAM              15.62 GiB         10 GiB           PASS
Available RAM          14.37 GiB         6 GiB            PASS
Docker Engine          29.9.2            27.0             PASS
Docker API             1.56              1.44             PASS
Docker CPUs            20                8                PASS
Docker RAM             15.62 GiB         10 GiB           PASS
Docker Compose         5.6.1             2.24             PASS
GPU count              1                 1                PASS
Maximum GPU VRAM       7.996 GiB         6 GiB            PASS
NVIDIA Toolkit         1.20.3            1.17             PASS
```

The comparison table presents collected measurements and configured requirements.

Diagnostic events and the overall assessment should be reviewed alongside the table.

### 10.7 Diagnostic Statistics

Example:

```text
DIAGNOSTIC EVENT STATISTICS

INFO                           1
OK                             12
WARN                           1
ERROR                          0
INCOMPATIBLE                   0
SKIPPED                        0
```

Statistics count diagnostic events.

Several requirement comparisons may pass without generating separate `OK` events.

Consequently, the number of successful requirement rows may differ from the number of successful diagnostic events.

---

## 12. Exit Codes

Infra Preflight returns process exit codes suitable for shell scripts and automation.

| Exit code | Status | Meaning |
|---:|---|---|
| `0` | `READY` | Infrastructure requirements passed |
| `1` | `FAILED` | Diagnostic errors detected |
| `2` | `INCOMPATIBLE` | Infrastructure requirements violated |
| `3` | `READY_WITH_WARNINGS` | Manual review required |
| `4` | `INCOMPLETE` | Additional verification required |
| `64` | Configuration or lookup error | Invalid configuration or unknown diagnostic code |

Check the exit code immediately after execution:

```bash
./preflight --log-level 2 --brief

echo $?
```

Informational commands return zero upon success.

Invalid command-line arguments may also produce an `argparse` exit code of `2`.

Automation requiring precise error classification should inspect structured JSON output and process error messages.

---

[Back to documentation](README.md) · [Project home](../README.md)
