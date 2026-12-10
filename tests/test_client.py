"""Tests for the letter-drafting HTTP client (offline, mocked endpoint)."""

from __future__ import annotations

import json
import unittest
from unittest import mock

from letterdrafter.client import LetterClient, LetterClientError

DEFAULT_BASE = "http://localhost:11434/v1"


def _fake_contextmanager(payload, status=200):
    cm = mock.MagicMock()
    cm.__enter__.return_value.read.return_value = json.dumps(
        payload).encode("utf-8")
    cm.__exit__.return_value = False
    return cm


class TestLetterClient(unittest.TestCase):
    def test_draft_posts_correct_payload(self):
        captured = {}

        def fake_open(req, timeout=None):
            captured["req"] = req
            return _fake_contextmanager(
                {"choices": [{"message": {"content": "Dear Claims Department,"}}]}
            )

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2")
            result = client.draft("system text", "user text", temperature=0.7)

        self.assertEqual(result, "Dear Claims Department,")
        req = captured["req"]
        self.assertEqual(req.method, "POST")
        self.assertTrue(req.full_url.endswith("/chat/completions"))
        body = json.loads(req.data)
        self.assertEqual(body["model"], "llama3.2")
        self.assertFalse(body["stream"])
        self.assertEqual(body["messages"][0]["role"], "system")
        self.assertEqual(body["messages"][0]["content"], "system text")
        self.assertEqual(body["messages"][1]["role"], "user")
        self.assertEqual(body["messages"][1]["content"], "user text")
        self.assertEqual(body["temperature"], 0.7)
        self.assertNotIn("Authorization", req.headers)

    def test_draft_sends_api_key_when_configured(self):
        captured = {}

        def fake_open(req, timeout=None):
            captured["req"] = req
            return _fake_contextmanager(
                {"choices": [{"message": {"content": "hi"}}]}
            )

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2",
                                  api_key="sk-test-123")
            client.draft("sys", "user")

        self.assertEqual(captured["req"].headers.get("Authorization"),
                         "Bearer sk-test-123")

    def test_http_error_raises(self):
        import urllib.error

        def fake_open(req, timeout=None):
            raise urllib.error.HTTPError(DEFAULT_BASE, 500, "boom",
                                         hdrs=None, fp=None)

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2")
            with self.assertRaises(LetterClientError):
                client.draft("sys", "user")

    def test_connection_error_raises(self):
        import urllib.error

        def fake_open(req, timeout=None):
            raise urllib.error.URLError("connection refused")

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2")
            with self.assertRaises(LetterClientError):
                client.draft("sys", "user")

    def test_invalid_json_raises(self):
        def fake_open(req, timeout=None):
            cm = mock.MagicMock()
            cm.__enter__.return_value.read.return_value = b"not json{"
            cm.__exit__.return_value = False
            return cm

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2")
            with self.assertRaises(LetterClientError):
                client.draft("sys", "user")

    def test_endpoint_error_field_raises(self):
        def fake_open(req, timeout=None):
            return _fake_contextmanager({"error": "model not found"}, status=404)

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2")
            with self.assertRaises(LetterClientError):
                client.draft("sys", "user")

    def test_no_choices_raises(self):
        def fake_open(req, timeout=None):
            return _fake_contextmanager({}, status=200)

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2")
            with self.assertRaises(LetterClientError):
                client.draft("sys", "user")

    def test_empty_content_raises(self):
        def fake_open(req, timeout=None):
            return _fake_contextmanager({"choices": [{"message": {}}]}, status=200)

        with mock.patch("letterdrafter.client.urllib.request.urlopen",
                        side_effect=fake_open):
            client = LetterClient(DEFAULT_BASE, "llama3.2")
            with self.assertRaises(LetterClientError):
                client.draft("sys", "user")

    def test_defaults(self):
        client = LetterClient(DEFAULT_BASE, "llama3.2")
        self.assertEqual(client.base_url, DEFAULT_BASE)
        self.assertEqual(client.model, "llama3.2")
        self.assertEqual(client.api_key, "")


if __name__ == "__main__":
    unittest.main()
