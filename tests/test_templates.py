"""Tests for letter templates."""

from __future__ import annotations

import unittest

from letterdrafter.templates import KINDS, SYSTEM_PROMPT, render


class TestTemplates(unittest.TestCase):
    def test_kinds(self):
        self.assertEqual(KINDS, ("appeal", "complaint", "request"))

    def test_system_prompt_tone(self):
        self.assertIn("plain-English", SYSTEM_PROMPT)
        self.assertIn("legal or medical advice", SYSTEM_PROMPT)

    def test_render_includes_all_fields(self):
        prompt = render("complaint", recipient="R", sender="S",
                        subject="J", details="D")
        for field in ("R", "S", "J", "D"):
            self.assertIn(field, prompt)

    def test_unknown_kind_raises(self):
        with self.assertRaises(ValueError):
            render("novel", recipient="R", sender="S", subject="J", details="D")

    def test_missing_fields_raise(self):
        with self.assertRaises(ValueError):
            render("request", recipient="R", sender="S", subject="J")

    def test_details_with_braces_are_safe(self):
        prompt = render("appeal", recipient="R", sender="S", subject="J",
                        details="claim #123{} and {code}")
        self.assertIn("claim #123{} and {code}", prompt)


if __name__ == "__main__":
    unittest.main()
