# Installation and Distribution

[Project home](../README.md) · [Documentation](README.md)

Supported environments, installation methods, portable execution and application updates.

---

## Contents

- [Build from Source](#build-from-source)
- [3. Supported Environments](#3-supported-environments)
- [4. Installation and Distribution](#4-installation-and-distribution)
- [21. Updating the Application](#21-updating-the-application)

---

## Build from Source

### 1. Clone the repository

```bash
git clone https://github.com/SeregaCodit/infra-preflight.git

cd infra-preflight
```

### 2. Check Python

```bash
python3 --version
```

Python 3.10 or later is required.

### 3. Build the application

```bash
python3 -B build.py
```

Alternatively, if GNU Make is installed:

```bash
make build
```

The build process validates the configuration, executes automated tests, and creates the portable application and release archive.

### 4. Validate the configuration

```bash
./preflight --config configs/default.yaml --validate-config
```

Expected output:

```text
[OK] Configuration valid. Effective schema: 2.0
```

### 5. Run diagnostics

```bash
./preflight --config configs/default.yaml --log-level 3
```

For a shorter report:

```bash
./preflight --config configs/default.yaml --log-level 2
```

For a compact list of detected issues:

```bash
./preflight --config configs/default.yaml --log-level 2 --brief
```

### 6. Review the result

The final section of the report contains the infrastructure assessment and deployment recommendation.

Example:

```text
[RESULT] READY_WITH_WARNINGS
[DEPLOYMENT] REVIEW_REQUIRED
Exit code: 3
```

| Result | Meaning |
|---|---|
| `READY` | Configured infrastructure requirements passed |
| `READY_WITH_WARNINGS` | Review detected warnings before deployment |
| `INCOMPATIBLE` | One or more configured requirements are violated |
| `FAILED` | Diagnostic errors were detected |
| `INCOMPLETE` | Additional verification is required |

> [!IMPORTANT]
> The standard configuration represents a GPU workstation with at least 16 GiB of RAM and 16 GiB of GPU memory.
>
> Adjust the configuration to match the requirements of your actual workload before using the result as a deployment decision.

> [!NOTE]
> Infrastructure readiness does not guarantee successful application deployment.
> Infra Preflight 0.2.0 does not execute containers, perform CUDA computations, or load AI models.

---

## 3. Supported Environments

Infra Preflight primarily targets Ubuntu-based environments.

| Environment | Status |
|---|---|
| Native Ubuntu Linux | Target environment |
| Ubuntu on WSL 2 | Target environment |
| Ubuntu virtual machines | Subject to exposed capabilities |
| WSL 1 | Unsuitable for the intended local Docker infrastructure |
| Other Linux distributions | Limited or unverified support |
| Native Windows Python | Unsupported |
| macOS | Unsupported |

The application should be executed from a Linux terminal.

For Windows systems, execute it inside the Ubuntu WSL 2 distribution.

### 3.1 Application Requirements

The diagnostic application requires:

- Python 3.10 or later.
- A Linux environment.
- Access to relevant system information.
- Standard Linux command-line utilities.

Additional utilities may be required for individual diagnostic operations.

| Utility | Purpose |
|---|---|
| `python3` | Application execution |
| `bash` | Repository launcher |
| `git` | Repository cloning and updates |
| `make` | Optional development commands |
| `dpkg-query` | Installed package inspection |
| `dpkg` | Package management diagnostics |
| `findmnt` | Filesystem inspection |
| `docker` | Docker Engine diagnostics |
| `nvidia-smi` | NVIDIA GPU diagnostics |
| `nvidia-ctk` | NVIDIA CDI inspection |
| `wsl.exe` | WSL version discovery |
| `powershell.exe` | Windows resource discovery |

The application can be used to identify missing infrastructure components.

Docker and NVIDIA software do not need to be installed simply to start the diagnostic application.

Missing required components may result in failed, incompatible, or incomplete diagnostic results.

### 3.2 Standard Infrastructure Requirements

The standard workstation configuration defines the following minimum requirements.

| Component | Minimum requirement |
|---|---|
| Operating system | Ubuntu 22.04 |
| Architecture | AMD64 |
| Linux kernel | 5.15 |
| WSL package, when applicable | 2.1.5 |
| Logical CPUs | 8 |
| AVX2 | Required |
| Total RAM | 16 GiB |
| Available RAM | 8 GiB |
| Free storage | 50 GiB |
| Docker Engine | 27.0 |
| Docker API | 1.44 |
| Docker Compose | 2.24 |
| Docker Buildx | Required |
| Cgroups | v2 |
| Docker CPUs | 8 |
| Docker memory | 16 GiB |
| NVIDIA GPUs | 1 |
| GPU memory | 16 GiB |
| Available GPU memory | 8 GiB |
| NVIDIA Container Toolkit | 1.17 |
| NVIDIA container integration | Required |
| Target CUDA | 12.8 |

These values describe the requirements of the supplied workstation configuration.

They are configurable and should be reviewed for each deployment.

---

## 4. Installation and Distribution

Infra Preflight supports several execution methods.

| Method | Recommended use |
|---|---|
| Git repository | Development and regular updates |
| Portable `.pyz` application | Infrastructure diagnostics on target machines |
| Generated release ZIP | Offline distribution |
| Direct source execution | Development and debugging |
| Editable Python installation | Python development environments |

### 4.1 Git Repository

Clone the repository:

```bash
git clone https://github.com/SeregaCodit/infra-preflight.git
```

Enter the project directory:

```bash
cd infra-preflight
```

Build the application:

```bash
python3 -B build.py
```

Verify the version:

```bash
./preflight --version
```

Expected output:

```text
0.2.0
```

Run diagnostics:

```bash
./preflight
```

The repository launcher executes the generated portable application located inside `dist/`.

A fresh Git checkout requires a build before using the launcher.

### 4.2 Portable Application

After a successful build, the portable application is available at:

```text
dist/infra-preflight.pyz
```

The external runtime configuration is available at:

```text
dist/system-check.yaml
```

Copy these two files to the target computer.

Open a terminal in the destination directory and execute:

```bash
python3 infra-preflight.pyz
```

To produce a full report:

```bash
python3 infra-preflight.pyz --log-level 3
```

To select a configuration explicitly:

```bash
python3 infra-preflight.pyz \
    --config system-check.yaml
```

The portable application contains its own Python modules and embedded standard configuration.

An installed Python interpreter is still required.

No additional Python runtime packages are necessary.

### 4.3 Generated Release Archive

The build process generates a versioned archive.

```text
dist/infra-preflight-0.2.0.zip
```

Extract the archive:

```bash
unzip infra-preflight-0.2.0.zip
```

Enter the extracted directory:

```bash
cd infra-preflight-0.2.0
```

Run diagnostics:

```bash
./preflight
```

If execution permissions were lost during extraction:

```bash
bash preflight
```

The generated release archive includes:

- Source code.
- Portable application.
- Automated tests.
- Build utilities.
- Standard configuration.
- Documentation.
- Changelog.

> [!IMPORTANT]
> GitHub's **Code → Download ZIP** downloads the repository sources.
> Run `python3 -B build.py` after extracting that archive.
>
> The ZIP generated by `build.py` already includes the portable application.

### 4.4 Direct Source Execution

The application can run directly from the repository without creating a portable build.

```bash
PYTHONPATH=src \
python3 -B -m infra_preflight \
    --config configs/default.yaml \
    --log-level 3
```

This method is useful when developing or debugging changes.

### 4.5 Optional Python Package Installation

Developers may install Infra Preflight into a virtual environment.

Create the environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install the project:

```bash
python3 -m pip install -e .
```

Execute the installed command:

```bash
infra-preflight --config configs/default.yaml
```

Editable installation may require Python build dependencies.

### 4.6 Artifact Integrity

The build process creates a checksum manifest:

```text
dist/SHA256SUMS
```

Verify generated artifacts:

```bash
cd dist

sha256sum -c SHA256SUMS
```

The manifest includes checksums for:

- The portable application.
- The generated release ZIP.
- The external runtime configuration.

Editing the external configuration changes its checksum.

Rebuilding regenerates the local checksum manifest.

Checksum verification requires a trusted reference manifest when verifying externally distributed artifacts.

---

## 21. Updating the Application

### 21.1 Update a Git Installation

Enter the project directory:

```bash
cd infra-preflight
```

Review local changes:

```bash
git status
```

Download updates:

```bash
git pull --ff-only
```

Rebuild:

```bash
python3 -B build.py
```

Verify the application version:

```bash
./preflight --version
```

Validate the configuration:

```bash
./preflight --validate-config
```

Repeat diagnostics:

```bash
./preflight --log-level 3
```

### 21.2 Update a Portable Installation

For portable installations:

1. Obtain a trusted updated portable application.
2. Review the release notes.
3. Preserve the existing configuration.
4. Replace the portable application.
5. Validate the existing configuration.
6. Review newly introduced requirements.
7. Repeat diagnostics.

### 21.3 Configuration Updates

The build process preserves an existing `dist/system-check.yaml`.

Consequently, updating the application may leave previous configuration values unchanged.

Compare the runtime configuration with the current standard configuration:

```bash
diff -u configs/default.yaml dist/system-check.yaml
```

Review differences before replacing configuration files.

### 21.4 Release History

See [CHANGELOG.md](../CHANGELOG.md) for release information.

---

[Back to documentation](README.md) · [Project home](../README.md)
