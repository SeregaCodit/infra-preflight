"""Offline release builder for Infra Preflight."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

from pathlib import Path


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

DIST.mkdir(exist_ok=True)

sys.path.insert(0, str(SRC))

from infra_preflight import __version__
from infra_preflight.config import load


DEFAULT = ROOT / "configs/default.yaml"

ENV = dict(os.environ)

ENV["PYTHONDONTWRITEBYTECODE"] = "1"
ENV["PYTHONPATH"] = str(SRC)


def execute(*args):

    subprocess.run(
        list(args),
        cwd=ROOT,
        env=ENV,
        check=True
    )


def checksum(path):

    return hashlib.sha256(path.read_bytes()).hexdigest()


print("[BUILD] Validating configuration", flush=True)

load(DEFAULT)

if (ROOT / "system-check.yaml").exists():

    load(ROOT / "system-check.yaml")

print("[BUILD] Running unit tests", flush=True)

execute(
    sys.executable,
    "-B",
    "-m",
    "unittest",
    "discover",
    "-s",
    "tests",
    "-v"
)

with tempfile.TemporaryDirectory(
    prefix="preflight-build-",
    dir=ROOT
) as temporary:

    stage = Path(temporary)

    pyz = stage / "infra-preflight.pyz"

    archive = stage / f"infra-preflight-{__version__}.zip"

    config = stage / "system-check.yaml"

    shutil.copy2(DEFAULT, config)

    print("[BUILD] Creating portable application", flush=True)

    with zipfile.ZipFile(
        pyz,
        "w",
        compression=zipfile.ZIP_DEFLATED
    ) as output:

        output.writestr(
            "__main__.py",
            "from infra_preflight.cli import main\n"
            "raise SystemExit(main())\n"
        )

        for path in sorted(SRC.rglob("*")):

            if not path.is_file():
                continue

            if "__pycache__" in path.parts:
                continue

            if path.suffix not in (".py", ".json", ".yaml"):
                continue

            if path.name == "system-check.yaml":
                continue

            output.write(
                path,
                path.relative_to(SRC).as_posix()
            )

        output.write(
            DEFAULT,
            "infra_preflight/system-check.yaml"
        )

    def portable(*args):

        return subprocess.run(
            [
                sys.executable,
                "-I",
                "-B",
                "-S",
                str(pyz),
                *args
            ],
            cwd=stage,
            capture_output=True,
            text=True,
            check=True
        ).stdout

    if portable("--version").strip() != __version__:

        raise RuntimeError("Portable version check failed")

    portable("--validate-config")

    result = json.loads(
        portable("--explain", "APPARMOR", "--format", "json")
    )

    if "guidance" not in result:

        raise RuntimeError("Guidance validation failed")

    print("[BUILD] Portable validation passed", flush=True)

    prefix = f"infra-preflight-{__version__}"

    with zipfile.ZipFile(
        archive,
        "w",
        compression=zipfile.ZIP_DEFLATED
    ) as output:

        for name in [
            "README.md",
            "CHANGELOG.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "LICENSE",
            "Makefile",
            "build.py",
            "preflight",
            "pyproject.toml",
            ".gitignore",
        ]:

            path = ROOT / name

            if path.is_file():
                output.write(path, f"{prefix}/{name}")

        # Include the reviewed documentation files.
        # Personal Markdown files are excluded.
        for name in [
            "docs/README.md",
            "docs/architecture.md",
            "docs/automation.md",
            "docs/cli-reference.md",
            "docs/configuration.md",
            "docs/development.md",
            "docs/diagnostics.md",
            "docs/docker.md",
            "docs/installation.md",
            "docs/nvidia.md",
            "docs/references.md",
            "docs/roadmap.md",
            "docs/security.md",
            "docs/troubleshooting.md",
            "docs/wsl.md",
        ]:

            path = ROOT / name

            if not path.is_file():

                raise FileNotFoundError(
                    f"Required documentation missing: {name}"
                )

            output.write(path, f"{prefix}/{name}")

        for folder in [SRC, ROOT / "tests"]:

            for path in sorted(folder.rglob("*")):

                if not path.is_file():
                    continue

                if "__pycache__" in path.parts:
                    continue

                if path.suffix not in (".py", ".json", ".yaml"):
                    continue

                relative = path.relative_to(ROOT).as_posix()

                if relative == "src/infra_preflight/system-check.yaml":

                    output.write(DEFAULT, f"{prefix}/{relative}")

                else:

                    output.write(path, f"{prefix}/{relative}")

        output.write(
            DEFAULT,
            f"{prefix}/configs/default.yaml"
        )

        output.write(
            DEFAULT,
            f"{prefix}/system-check.yaml"
        )

        output.write(
            config,
            f"{prefix}/dist/system-check.yaml"
        )

        output.write(
            pyz,
            f"{prefix}/dist/infra-preflight.pyz"
        )

    with zipfile.ZipFile(archive) as release:

        if release.testzip() is not None:

            raise RuntimeError("ZIP integrity verification failed")

    os.replace(pyz, DIST / pyz.name)
    os.replace(archive, DIST / archive.name)

    external = DIST / "system-check.yaml"

    if not external.exists():

        shutil.copy2(DEFAULT, external)

    else:

        print("[BUILD] Existing runtime YAML preserved")

    with (DIST / "SHA256SUMS").open(
        "w",
        encoding="utf-8"
    ) as sums:

        for path in [
            DIST / pyz.name,
            DIST / archive.name,
            external,
        ]:

            sums.write(
                f"{checksum(path)}  {path.name}\n"
            )

print()
print("[SUCCESS] Build completed")

print(f"Version: {__version__}")
print(f"Portable: {DIST / 'infra-preflight.pyz'}")
print(f"Archive: {DIST / archive.name}")
