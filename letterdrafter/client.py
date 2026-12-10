"""HTTP client for an OpenAI-compatible chat/completions endpoint."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any


class LetterClientError(RuntimeError):
    """Raised when the letter-drafting endpoint cannot be used."""


class LetterClient:
    def __init__(self, base_url: str, model: str, api_key: str | None = None,
                 timeout: float = 60.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.api_key = api_key or ""
        self.timeout = timeout

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    def draft(self, system_prompt: str, user_prompt: str,
              temperature: float = 0.4) -> str:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
            "temperature": temperature,
        }
        data = json.dumps(payload).encode("utf-8")
        url = f"{self.base_url}/chat/completions"
        request = urllib.request.Request(url, data=data,
                                         headers=self._headers(), method="POST")
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                body = response.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise LetterClientError(
                f"endpoint returned HTTP {exc.code}: {body[:200]}"
            ) from exc
        except urllib.error.URLError as exc:
            raise LetterClientError(f"could not reach endpoint {url}: {exc}") from exc
        try:
            parsed = json.loads(body)
        except json.JSONDecodeError as exc:
            raise LetterClientError(
                f"endpoint returned invalid JSON: {body[:200]}"
            ) from exc
        if "error" in parsed:
            raise LetterClientError(str(parsed["error"])[:200])
        choices = parsed.get("choices")
        if not choices:
            raise LetterClientError("endpoint returned no choices")
        content = choices[0].get("message", {}).get("content", "")
        if not content:
            raise LetterClientError("endpoint returned empty message content")
        return content
