"""Regression tests for Infra Preflight documentation."""

import re
import unittest

from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_DOCUMENTS = [
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "README.md",
    "SECURITY.md",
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
]


def markdown_lines(text):

    fence = None

    for line in text.splitlines():

        match = re.match(r"^ {0,3}(`{3,}|~{3,})", line)

        if match:

            token = match.group(1)

            if fence is None:

                fence = token

            elif (
                token[0] == fence[0]
                and len(token) >= len(fence)
                and not line.strip()[len(token):].strip()
            ):

                fence = None

            continue

        if fence is None:

            yield line

    if fence is not None:

        raise ValueError("Unclosed Markdown code fence")


def anchors(path):

    result = set()

    for line in markdown_lines(
        path.read_text(encoding="utf-8")
    ):

        match = re.match(r"^#{1,6}\s+(.+)$", line)

        if not match:
            continue

        title = match.group(1).lower().strip()

        title = re.sub(r"[^\w\s-]", "", title)

        result.add(title.replace(" ", "-"))

    return result


class DocumentationTests(unittest.TestCase):

    def test_required_documents_exist(self):

        for filename in REQUIRED_DOCUMENTS:

            with self.subTest(document=filename):

                path = ROOT / filename

                self.assertTrue(path.is_file())

                self.assertGreater(
                    path.stat().st_size,
                    50,
                )

    def test_markdown_code_fences(self):

        for filename in REQUIRED_DOCUMENTS:

            with self.subTest(document=filename):

                text = (
                    ROOT / filename
                ).read_text(encoding="utf-8")

                list(markdown_lines(text))

    def test_relative_links(self):

        for filename in REQUIRED_DOCUMENTS:

            source = ROOT / filename

            text = source.read_text(encoding="utf-8")

            for line in markdown_lines(text):

                for target in re.findall(
                    r"\]\(([^\s)]+)\)",
                    line,
                ):

                    url = urlsplit(target)

                    if url.scheme or url.netloc:
                        continue

                    if url.path.startswith("/"):
                        continue

                    if url.path:

                        path = (
                            source.parent
                            / unquote(url.path)
                        ).resolve()

                    else:

                        path = source

                    with self.subTest(
                        document=filename,
                        link=target,
                    ):

                        self.assertTrue(
                            path.is_relative_to(ROOT),
                            f"Link escapes repository: {target}",
                        )

                        self.assertTrue(
                            path.exists(),
                            f"Missing link target: {target}",
                        )

                        if (
                            url.fragment
                            and path.suffix == ".md"
                            and path.is_file()
                        ):

                            self.assertIn(
                                unquote(url.fragment),
                                anchors(path),
                                f"Missing anchor: {target}",
                            )

    def test_readme_navigation(self):

        text = (
            ROOT / "README.md"
        ).read_text(encoding="utf-8")

        for target in [
            "docs/README.md",
            "docs/installation.md",
            "docs/configuration.md",
            "docs/cli-reference.md",
            "docs/troubleshooting.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
        ]:

            self.assertIn(
                f"]({target})",
                text,
            )

    def test_readme_build_heading(self):

        text = (
            ROOT / "README.md"
        ).read_text(encoding="utf-8")

        self.assertEqual(
            text.count("## Build from Source"),
            1,
        )

    def test_release_documentation_manifest(self):

        builder = (
            ROOT / "build.py"
        ).read_text(encoding="utf-8")

        for filename in REQUIRED_DOCUMENTS:

            with self.subTest(document=filename):

                self.assertIn(
                    f'"{filename}"',
                    builder,
                )


if __name__ == "__main__":

    unittest.main()
