"""Offline smoke tests for the CLI (subprocess, no network)."""

from __future__ import annotations

import subprocess
import sys
import unittest


class TestCLI(unittest.TestCase):
    def test_help(self):
        result = subprocess.run(
            [sys.executable, "-m", "letterdrafter.cli", "--help"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("draft", result.stdout)
        self.assertIn("list-kinds", result.stdout)
        self.assertIn("Ollama", result.stdout)

    def test_list_kinds(self):
        result = subprocess.run(
            [sys.executable, "-m", "letterdrafter.cli", "list-kinds"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0)
        for kind in ("appeal", "complaint", "request"):
            self.assertIn(kind, result.stdout)

    def test_missing_command_fails(self):
        result = subprocess.run(
            [sys.executable, "-m", "letterdrafter.cli"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)

    def test_draft_missing_endpoint_fails_offline(self):
        result = subprocess.run(
            [sys.executable, "-m", "letterdrafter.cli", "draft",
             "--kind", "appeal", "--recipient", "R", "--sender", "S",
             "--subject", "J", "--details", "D",
             "--base-url", "http://127.0.0.1:1/discard"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("error:", result.stderr)


if __name__ == "__main__":
    unittest.main()
