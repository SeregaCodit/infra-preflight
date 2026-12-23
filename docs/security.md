# Security and Privacy

[Project home](../README.md) · [Documentation](README.md)

Security policies, AppArmor, Seccomp, Secure Boot, diagnostic behavior and report privacy.

---

## Contents

- [9. Security Policies](#9-security-policies)
- [23. Security and Privacy](#23-security-and-privacy)

---

## 9. Security Policies

Infra Preflight supports configurable security assessment policies.

```yaml
security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"
```

### 9.1 Available Policies

| Policy | Behavior |
|---|---|
| `off` | Disable the corresponding policy assessment |
| `info` | Report informational findings |
| `warning` | Report a warning |
| `error` | Treat the finding as an error |
| `incompatible` | Treat the finding as an infrastructure incompatibility |

### 9.2 AppArmor

AppArmor provides application confinement through Linux kernel security policies.

Docker can use AppArmor profiles to restrict container access to host resources.

Diagnostic commands:

```bash
cat /sys/module/apparmor/parameters/enabled
```

```bash
cat /proc/cmdline
```

```bash
docker info --format '{{json .SecurityOptions}}'
```

If available:

```bash
sudo aa-status
```

Installing AppArmor user-space utilities alone does not guarantee kernel support.

### 9.3 Seccomp

Seccomp restricts the system calls available to processes.

Inspect available seccomp actions:

```bash
cat /proc/sys/kernel/seccomp/actions_avail
```

Inspect Docker security options:

```bash
docker info --format '{{json .SecurityOptions}}'
```

Kernel seccomp availability does not independently establish that a specific container uses the intended seccomp policy.

### 9.4 Secure Boot

Secure Boot may affect the ability to load unsigned kernel modules.

On supported native Ubuntu installations, inspect the status manually with:

```bash
mokutil --sb-state
```

Windows host Secure Boot status is not automatically established by the WSL diagnostics in version 0.2.0.

### 9.5 Development Policy

```yaml
security:
  apparmor: "warning"
  seccomp: "warning"
  secure_boot: "info"
```

### 9.6 Strict Policy Example

```yaml
security:
  apparmor: "incompatible"
  seccomp: "incompatible"
  secure_boot: "warning"
```

Security policies should reflect the requirements of the intended deployment environment.

---

## 23. Security and Privacy

### 23.1 Diagnostic Behavior

Infra Preflight is designed for read-only infrastructure inspection.

During normal diagnostic execution, the application does not intentionally:

- Install packages.
- Upgrade packages.
- Remove packages.
- Modify system configuration.
- Change filesystem permissions.
- Create Docker containers.
- Start Docker containers.
- Stop Docker containers.
- Remove Docker containers.
- Pull Docker images.
- Create Docker volumes.
- Modify Docker daemon configuration.
- Configure NVIDIA runtimes.
- Load kernel modules.
- Restart system services.
- Reboot the operating system.
- Modify WSL settings.
- Automatically apply recommendations.

### 23.2 Active Diagnostics

Normal diagnostic execution may invoke external inspection utilities such as:

- `docker`
- `nvidia-smi`
- `nvidia-ctk`
- `dpkg`
- `dpkg-query`
- `findmnt`
- `wsl.exe`
- `powershell.exe`

These commands may interact with running services, hardware drivers and operating system interfaces.

External utilities and operating systems may independently produce logs or initialize internal resources.

### 23.3 Passive Mode

```bash
./preflight --passive
```

Passive mode disables selected active diagnostic operations, including:

- Docker API requests.
- NVIDIA-SMI execution.
- NVIDIA CDI inventory execution.
- Automatic WSL package version queries.
- Windows PowerShell resource queries.

Other local system inspection commands may still execute.

Passive mode can produce incomplete diagnostic results.

### 23.4 User Permissions

Run Infra Preflight using the account intended for deployment.

This allows the diagnostic application to identify permission problems that may affect the actual deployment process.

Running all diagnostics as root may hide access-related issues.

Review privileged diagnostic commands individually before execution.

### 23.5 Report Privacy

Diagnostic reports may contain:

- Operating system versions.
- Kernel versions.
- Installed package versions.
- Hardware identifiers.
- CPU and GPU models.
- Filesystem paths.
- Docker endpoint information.
- Container runtime information.
- Security configuration.
- Windows storage information.
- Local configuration paths.

Review reports before publishing them in public repositories, issue trackers or support forums.

### 23.6 Build Operations

Building and packaging are separate from diagnostic execution.

The build process writes files, creates directories, executes tests, generates archives and updates checksums inside the project directory.

These operations are required to produce distributable application artifacts.

---

[Back to documentation](README.md) · [Project home](../README.md)
