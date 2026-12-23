import unittest

from hermes_preflight.config import load
from hermes_preflight.common import Report
from hermes_preflight.guidance import (
    CATALOG,
    enrich,
    explain,
)


class GuidanceTests(unittest.TestCase):

    def test_apparmor(self):

        data = explain(
            "APPARMOR",
            {"wsl": True, "apparmor": "N"},
            load()
        )

        self.assertIn("WSL", data["recommendation"])
        self.assertIn("Disabled", data["detected"])

    def test_memory_requirement(self):

        settings = load()

        settings["memory"]["min_total_gib"] = 16

        data = explain(
            "MemTotal",
            {"MemTotal_gib": 11.54},
            settings
        )

        self.assertEqual(data["detected"], "11.54 GiB")
        self.assertEqual(data["expected"], "At least 16 GiB")
        self.assertEqual(
            data["configuration"],
            "memory.min_total_gib"
        )

    def test_nvidia_wsl(self):

        data = explain(
            "NVIDIA_DRIVER_UNAVAILABLE",
            {"wsl": True},
            load()
        )

        self.assertIn(
            "Do not install a Linux GPU driver",
            data["recommendation"]
        )

    def test_missing_toolkit(self):

        data = explain(
            "nvidia_container_toolkit_UNKNOWN",
            {},
            load()
        )

        self.assertEqual(
            data["package"],
            "nvidia-container-toolkit"
        )

    def test_json_guidance(self):

        report = Report()

        report.add(
            "WARN",
            "SECURITY",
            "APPARMOR",
            "AppArmor disabled"
        )

        enrich(report, load())

        self.assertIn("guidance", report.events[0])

        self.assertIn(
            "recommendation",
            report.events[0]["guidance"]
        )

    def test_fallback(self):

        data = explain("UNKNOWN_TEST", {}, load())

        self.assertIn("recommendation", data)
        self.assertIn("checks", data)

    def test_catalog(self):

        for code, entry in CATALOG.items():

            with self.subTest(code=code):

                self.assertTrue(entry["meaning"])
                self.assertTrue(entry["impact"])
                self.assertTrue(entry["checks"])
                self.assertTrue(entry["recommendation"])

    def test_status_preserved(self):

        report = Report()

        report.add(
            "INCOMPATIBLE",
            "MEMORY",
            "MemTotal",
            "Insufficient RAM"
        )

        before = report.result()

        enrich(report, load())

        self.assertEqual(before, report.result())
