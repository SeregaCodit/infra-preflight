"""Regression tests for Hermes Preflight 0.2.0."""

import copy
import unittest

from unittest.mock import patch

from hermes_preflight import config
from hermes_preflight.common import Report
from hermes_preflight.compatibility import (
    kernel_baselines,
    cuda_baselines,
)
from hermes_preflight.environment import decode_windows
from hermes_preflight.reporting import comparisons, summary
from hermes_preflight.security import evaluate


class ReleaseTests(unittest.TestCase):

    def test_schema(self):

        settings = config.load()

        self.assertEqual(settings["version"], "2.0")

    def test_matrices(self):

        self.assertEqual(kernel_baselines()["26.04"], "7.0")
        self.assertEqual(cuda_baselines()[12][1], "528.33")

    def test_windows_decode(self):

        text = "WSL version: 3.0.5.0"

        self.assertEqual(
            decode_windows(text.encode("utf-16-le")),
            text
        )

    def test_security_warning(self):

        report = Report()

        evaluate(report, "apparmor", "warning", False, "Disabled")

        self.assertEqual(report.result()[1], 3)

    def test_security_info(self):

        report = Report()

        evaluate(report, "apparmor", "info", False, "Disabled")

        self.assertEqual(report.result()[1], 0)

    def test_security_error(self):

        report = Report()

        evaluate(report, "apparmor", "error", False, "Disabled")

        self.assertEqual(report.result()[1], 1)

    def test_security_missing(self):

        report = Report()

        evaluate(report, "seccomp", "error", None, "Unknown")

        self.assertEqual(report.result()[1], 4)

    def test_comparison(self):

        report = Report()

        report.fact("host_cpu", 20)

        settings = config.load()

        settings["cpu"]["min_threads"] = 8

        rows = comparisons(report, settings)

        row = next(
            item for item in rows
            if item["name"] == "Logical CPUs"
        )

        self.assertEqual(row["status"], "PASS")

    def test_statistics(self):

        report = Report()

        report.add("WARN", "GPU", "TEST", "Test warning")

        data = summary(report, config.load())

        self.assertEqual(data["statistics"]["WARN"], 1)

        self.assertEqual(
            data["deployment_status"],
            "REVIEW_REQUIRED"
        )

    def test_legacy_migration(self):

        settings = copy.deepcopy(config.load())

        settings["version"] = "1.0"

        settings.pop("security")
        settings.pop("wsl")
        settings["logging"].pop("color")

        result = config.migrate(settings)

        self.assertEqual(result["version"], "2.0")

        self.assertEqual(
            result["security"]["apparmor"],
            "warning"
        )
