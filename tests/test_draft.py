"""Tests for letter drafting orchestration."""

from __future__ import annotations

import unittest
from pathlib import Path

from letterdrafter import draft as draft_mod
from letterdrafter.client import LetterClient


class FakeClient:
    def __init__(self, text="DRAFT BODY"):
        self.text = text
        self.calls = []

    def draft(self, system_prompt, user_prompt, temperature=0.4):
        self.calls.append((system_prompt, user_prompt, temperature))
        return self.text


class TestDraftLetter(unittest.TestCase):
    def test_returns_markdown_with_all_fields(self):
        fake = FakeClient()
        result = draft_mod.draft_letter("appeal", "Acme Inc.", "Pat User",
                                        "Denied claim #1",
                                        "I was denied unfairly.", fake)
        self.assertIsInstance(result, str)
        self.assertIn("# Appeal Letter", result)
        self.assertIn("**To:** Acme Inc.", result)
        self.assertIn("**From:** Pat User", result)
        self.assertIn("**Re:** Denied claim #1", result)
        self.assertIn("**Date:**", result)
        self.assertIn("DRAFT BODY", result)
        self.assertIn("Asdale Dynamics, LLC", result)
        self.assertIn("not legal or medical advice", result)
        self.assertEqual(len(fake.calls), 1)
        self.assertIn("appeal", fake.calls[0][1].lower())

    def test_writes_to_output_file(self):
        fake = FakeClient()
        path = draft_mod.draft_letter("complaint", "Recipient", "Sender",
                                      "Subject", "Details", fake,
                                      output_path="drafts/unit-test.md")
        self.assertEqual(Path(path).read_text().count("**To:** Recipient"), 1)
        self.assertEqual(str(path), "drafts/unit-test.md")

    def test_unknown_kind_raises(self):
        fake = FakeClient()
        with self.assertRaises(draft_mod.DraftError):
            draft_mod.draft_letter("novel", "R", "S", "J", "D", fake)

    def test_client_failure_wrapped(self):
        class BoomClient:
            def draft(self, system_prompt, user_prompt, temperature=0.4):
                raise RuntimeError("down")

        with self.assertRaises(draft_mod.DraftError):
            draft_mod.draft_letter("appeal", "R", "S", "J", "D", BoomClient())


if __name__ == "__main__":
    unittest.main()
