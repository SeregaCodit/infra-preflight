# Docker Diagnostics

[Project home](../README.md) · [Documentation](README.md)

Docker Engine, API compatibility, Compose, Buildx, storage and container runtimes.

---

## Contents

- [15. Docker Diagnostics](#15-docker-diagnostics)

---

## 15. Docker Diagnostics

Infra Preflight evaluates Docker infrastructure through local command-line and Docker Engine API information.

The application does not require a local Docker image.

An empty Docker image inventory does not prevent normal infrastructure diagnostics.

### 15.1 Docker CLI

```bash
command -v docker
```

```bash
docker --version
```

### 15.2 Docker Engine

```bash
docker version
```

```bash
docker info
```

A functioning Docker CLI does not guarantee access to Docker Engine.

The current user must have appropriate access to the selected local Docker endpoint.

### 15.3 Docker API

Inspect Docker version information:

```bash
docker version --format '{{json .}}'
```

Relevant values include:

- Docker CLI version.
- Docker Engine version.
- Client API version.
- Server API version.
- Minimum supported server API version.

The effective API version must satisfy the configured requirement.

### 15.4 Docker Compose

```bash
docker compose version
```

```bash
docker compose version --short
```

### 15.5 Docker Buildx

```bash
docker buildx version
```

### 15.6 Docker Resources

Inspect CPU availability:

```bash
docker info --format '{{.NCPU}}'
```

Inspect memory:

```bash
docker info --format '{{.MemTotal}}'
```

Inspect Docker storage:

```bash
docker info --format '{{.DockerRootDir}}'
```

Inspect storage driver:

```bash
docker info --format '{{.Driver}}'
```

Inspect cgroup version:

```bash
docker info --format '{{.CgroupVersion}}'
```

### 15.7 Docker Runtimes

Inspect available runtimes:

```bash
docker info --format \
    '{{range $name, $value := .Runtimes}}{{$name}} {{end}}'
```

Example:

```text
io.containerd.runc.v2 nvidia runc
```

Inspect the default runtime:

```bash
docker info --format '{{.DefaultRuntime}}'
```

A default runtime of `runc` can coexist with a registered NVIDIA runtime.

### 15.8 Docker Permissions

Inspect user identity:

```bash
id
```

Inspect socket permissions:

```bash
ls -l /var/run/docker.sock
```

Inspect the selected Docker context:

```bash
docker context show
```

Inspect the context configuration:

```bash
docker context inspect
```

Docker socket access has significant security implications.

Review access requirements before changing group membership or socket permissions.

### 15.9 Docker Storage

Docker may store its data on a separate filesystem.

Inspect the configured data root:

```bash
docker info --format '{{.DockerRootDir}}'
```

Inspect the corresponding filesystem:

```bash
df -h /var/lib/docker
```

A custom Docker data root may require a different path.

The Docker filesystem should have sufficient capacity for:

- Container images.
- Image layers.
- Writable container layers.
- Volumes.
- Build caches.
- Model downloads.
- Application data.
- Logs.

---

[Back to documentation](README.md) · [Project home](../README.md)
