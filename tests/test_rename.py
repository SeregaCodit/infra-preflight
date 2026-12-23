"""Regression tests for Infra Preflight package identity."""

import unittest

from importlib.resources import files
from pathlib import Path

from infra_preflight import __version__
from infra_preflight import config


ROOT = Path(__file__).resolve().parents[1]


class PackageIdentityTests(unittest.TestCase):

    def test_application_version(self):

        self.assertRegex(
            __version__,
            r"^\d+\.\d+\.\d+$",
        )

    def test_standard_configuration_resources_match(self):

        standard = (
            ROOT / "configs" / "default.yaml"
        ).read_text(encoding="utf-8")

        embedded = (
            files("infra_preflight")
            .joinpath("system-check.yaml")
            .read_text(encoding="utf-8")
        )

        self.assertEqual(standard, embedded)

    def test_default_logging_level(self):

        settings = config.load(
            ROOT / "configs" / "default.yaml"
        )

        self.assertEqual(
            settings["logging"]["level"],
            3,
        )

    def test_embedded_logging_level(self):

        settings = config.load()

        self.assertEqual(
            settings["logging"]["level"],
            3,
        )

    def test_configuration_schema(self):

        settings = config.load()

        self.assertEqual(
            settings["version"],
            "2.0",
        )

    def test_distribution_name(self):

        metadata = (
            ROOT / "pyproject.toml"
        ).read_text(encoding="utf-8")

        self.assertIn(
            'name = "infra-preflight"',
            metadata,
        )

    def test_cli_entry_point(self):

        metadata = (
            ROOT / "pyproject.toml"
        ).read_text(encoding="utf-8")

        self.assertIn(
            'infra-preflight = "infra_preflight.cli:main"',
            metadata,
        )

    def test_launcher_application_name(self):

        launcher = (
            ROOT / "preflight"
        ).read_text(encoding="utf-8")

        self.assertIn(
            "infra-preflight.pyz",
            launcher,
        )

    def test_build_application_name(self):

        builder = (
            ROOT / "build.py"
        ).read_text(encoding="utf-8")

        self.assertIn(
            "infra-preflight.pyz",
            builder,
        )

    def test_cli_branding(self):

        cli = (
            ROOT
            / "src"
            / "infra_preflight"
            / "cli.py"
        ).read_text(encoding="utf-8")

        self.assertIn(
            "INFRA PREFLIGHT",
            cli,
        )


if __name__ == "__main__":

    unittest.main()
