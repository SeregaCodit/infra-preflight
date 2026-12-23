# JSON and Automation

[Project home](../README.md) · [Documentation](README.md)

Structured reports, Bash integration, Python integration and deployment workflows.

---

## Contents

- [19. JSON and Automation](#19-json-and-automation)

---

## 19. JSON and Automation

### 19.1 Generate a JSON Report

```bash
./preflight --format json
```

Use a specific configuration:

```bash
./preflight \
    --config configs/default.yaml \
    --format json
```

JSON output retains collected facts and diagnostic events independently of console logging filters.

### 19.2 Save a Report

```bash
./preflight --format json > report.json
```

The shell creates the output file through redirection.

The diagnostic application does not automatically save a report.

### 19.3 Report Structure

Abbreviated example:

```json
{
  "version": "0.2.0",
  "report_schema": "2.0",
  "status": "READY_WITH_WARNINGS",
  "exit_code": 3,
  "infrastructure_ready": false,
  "deployment_status": "REVIEW_REQUIRED",
  "container_execution_tested": false,
  "cuda_computation_tested": false,
  "areas": {
    "SYSTEM": "PASSED",
    "CPU": "PASSED",
    "MEMORY": "PASSED",
    "STORAGE": "PASSED",
    "DOCKER": "PASSED",
    "GPU": "PASSED",
    "NETWORK": "PASSED",
    "SECURITY": "WARNING"
  },
  "statistics": {
    "INFO": 1,
    "OK": 12,
    "WARN": 1,
    "ERROR": 0,
    "INCOMPATIBLE": 0,
    "SKIPPED": 0
  },
  "coverage": {
    "container_execution": "NOT_TESTED",
    "gpu_container_access": "NOT_TESTED",
    "cuda_computation": "NOT_TESTED",
    "application_deployment": "NOT_TESTED"
  }
}
```

Full reports additionally contain collected facts, diagnostic events and requirement comparisons.

### 19.4 Bash Integration

```bash
#!/usr/bin/env bash

result=0

./preflight \
    --config configs/default.yaml \
    --log-level 2 \
    --brief || result=$?

case "$result" in
    0)
        echo "Infrastructure checks passed."
        ;;
    1)
        echo "Diagnostic errors detected."
        ;;
    2)
        echo "Requirements violated or invalid arguments."
        ;;
    3)
        echo "Warnings require review."
        ;;
    4)
        echo "Additional verification required."
        ;;
    64)
        echo "Invalid configuration or diagnostic lookup."
        ;;
    *)
        echo "Unexpected result: $result"
        ;;
esac

exit "$result"
```

### 19.5 Python Integration

```python
import json
import subprocess
import sys


result = subprocess.run(
    [
        sys.executable,
        "dist/infra-preflight.pyz",
        "--config",
        "configs/default.yaml",
        "--format",
        "json",
    ],
    capture_output=True,
    text=True,
    check=False,
)

try:
    report = json.loads(result.stdout)
except json.JSONDecodeError as exc:
    raise RuntimeError(
        result.stderr or "Invalid diagnostic report"
    ) from exc

print("Status:", report.get("status"))
print("Exit code:", result.returncode)
print("Deployment:", report.get("deployment_status"))

for event in report.get("events", []):

    if event["level"] in {
        "WARN",
        "ERROR",
        "INCOMPATIBLE",
        "SKIPPED",
    }:
        print(event["code"])
        print(event["message"])

        guidance = event.get("guidance", {})

        print(guidance.get("recommendation", ""))
```

### 19.6 Deployment Gate Example

A deployment workflow may use a successful infrastructure assessment as a prerequisite.

```bash
#!/usr/bin/env bash

if ./preflight \
    --config configs/default.yaml \
    --log-level 2 \
    --brief
then
    echo "Infrastructure preparation may continue."
else
    result=$?
    echo "Deployment requires review. Exit code: $result"
    exit "$result"
fi
```

This example requires an exit code of zero.

Environments permitting reviewed warnings should implement an explicit warning acceptance policy.

### 19.7 AI Agent Integration

Structured reports can be consumed by:

- Deployment assistants.
- Infrastructure management agents.
- Local AI orchestration systems.
- Monitoring utilities.
- CI/CD pipelines.
- Automated provisioning workflows.
- Infrastructure inventory systems.

A typical integration workflow may follow this sequence:

```mermaid
flowchart TD
    A["Deployment request"] --> B["Run Infra Preflight"]
    B --> C["Parse JSON report"]
    C --> D{"Infrastructure result"}

    D -->|Ready| E["Prepare workload"]
    D -->|Warning| F["Request review"]
    D -->|Blocked| G["Report incompatibilities"]
    D -->|Incomplete| H["Collect missing information"]

    E --> I["Run integration tests"]
    I --> J["Evaluate deployment"]
```

Automated agents should treat diagnostic recommendations as information requiring appropriate authorization before changing infrastructure.

---

[Back to documentation](README.md) · [Project home](../README.md)
