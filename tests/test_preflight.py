import json
import unittest

from unittest.mock import patch

from hermes_preflight import config
from hermes_preflight import docker
from hermes_preflight.common import (
    Report,
    architecture,
    ge,
    version,
)


class TestVersions(unittest.TestCase):

    def test_epoch(self):

        self.assertEqual(
            version("5:28.1.1-1~ubuntu.20.04~focal"),
            "28.1.1"
        )

    def test_kernel(self):

        self.assertEqual(
            version("6.8.0-163-generic"),
            "6.8.0"
        )

    def test_compare(self):

        self.assertTrue(ge("2.10", "2.9"))
        self.assertTrue(ge("27.0", "27.0.0"))
        self.assertFalse(ge("6.8", "7.0"))

    def test_architecture(self):

        self.assertEqual(
            architecture("amd64"),
            "x86_64"
        )


class TestConfig(unittest.TestCase):

    def test_default(self):

        settings = config.load()

        self.assertEqual(settings["version"], "2.0")

    def test_duplicate(self):

        with self.assertRaises(ValueError):

            config.parse("key: 1\nkey: 2")

    def test_invalid_indentation(self):

        with self.assertRaises(ValueError):

            config.parse("item:\n   value: 5")

    def test_nested(self):

        settings = config.parse(
            "gpu:\n  required: true\n  count: 1"
        )

        self.assertTrue(settings["gpu"]["required"])


class TestReport(unittest.TestCase):

    def test_deduplication(self):

        report = Report()

        for _ in range(3):

            report.add(
                "ERROR", "GPU", "DRIVER", "Driver missing"
            )

        self.assertEqual(len(report.events), 1)
        self.assertEqual(report.result(), ("FAILED", 1))

    def test_incomplete(self):

        report = Report()

        report.add(
            "SKIPPED", "GPU", "GPU_CHECK", "Not tested"
        )

        self.assertEqual(
            report.result(),
            ("INCOMPLETE", 4)
        )

    def test_priority(self):

        report = Report()

        report.add("WARN", "GPU", "A", "Warning")
        report.add("ERROR", "GPU", "B", "Error")
        report.add(
            "INCOMPATIBLE", "GPU", "C", "Incompatible"
        )

        self.assertEqual(
            report.result(),
            ("INCOMPATIBLE", 2)
        )


class TestDocker(unittest.TestCase):

    @patch("hermes_preflight.docker.storage")
    @patch("hermes_preflight.docker.endpoint")
    @patch("hermes_preflight.docker.shutil.which")
    @patch("hermes_preflight.docker.run")
    def test_read_only_commands(
        self,
        command,
        which,
        endpoint,
        storage
    ):

        which.return_value = "/usr/bin/docker"
        endpoint.return_value = "unix:///var/run/docker.sock"

        def fake_run(arguments, **kwargs):

            operation = arguments[3]

            if operation == "version":

                return 0, json.dumps({
                    "Client": {
                        "Version": "28.1.1",
                        "ApiVersion": "1.49"
                    },
                    "Server": {
                        "Version": "28.1.1",
                        "ApiVersion": "1.49",
                        "MinAPIVersion": "1.24"
                    }
                }), ""

            if operation == "info":

                return (
                    0,
                    "Ubuntu|linux|x86_64|20|67250384896|"
                    "overlay2|2|/var/lib/docker|runc|runc nvidia",
                    ""
                )

            if operation == "compose":
                return 0, "2.35.1", ""

            if operation == "buildx":
                return 0, "buildx v0.23.0", ""

            self.fail(f"Unexpected operation {operation}")

        command.side_effect = fake_run

        report = Report()

        context = {
            "passive": False,
            "wsl": False,
        }

        docker.check(config.load(), report, context)

        self.assertTrue(context["docker_connected"])

        self.assertEqual(
            report.facts["docker_api"],
            "1.49"
        )

        self.assertEqual(
            report.facts["docker_api_max"],
            "1.49"
        )

        self.assertEqual(
            report.facts["docker_api_min"],
            "1.24"
        )

        self.assertIn("nvidia", context["runtimes"])

        for call in command.call_args_list:

            self.assertIn(
                call.args[0][3],
                {"version", "info", "compose", "buildx"}
            )

    @patch("hermes_preflight.docker.endpoint")
    @patch("hermes_preflight.docker.shutil.which")
    @patch("hermes_preflight.docker.run")
    def test_reject_remote(self, run, which, endpoint):

        which.return_value = "/usr/bin/docker"
        endpoint.return_value = "ssh://remote"

        report = Report()

        docker.check(
            config.load(),
            report,
            {"passive": False}
        )

        run.assert_not_called()

        self.assertEqual(report.result(), ("FAILED", 1))


if __name__ == "__main__":
    unittest.main()
