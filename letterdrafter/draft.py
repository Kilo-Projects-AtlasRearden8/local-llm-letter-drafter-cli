"""Orchestrate drafting a letter and saving it as Markdown."""

from __future__ import annotations

import datetime
from pathlib import Path

from .client import LetterClient
from .templates import KINDS, SYSTEM_PROMPT, render


class DraftError(RuntimeError):
    """Raised when a letter cannot be drafted or saved."""


def build_letter(kind: str, recipient: str, sender: str, subject: str,
                 letter_text: str) -> str:
    today = datetime.date.today().isoformat()
    lines = [
        f"# {kind.capitalize()} Letter",
        "",
        f"**Date:** {today}",
        f"**To:** {recipient}",
        f"**From:** {sender}",
        f"**Re:** {subject}",
        "",
        letter_text.strip(),
        "",
        "---",
        "",
        "*Drafted locally with Letter Drafter (Asdale Dynamics, LLC). "
        "Review before sending; this is not legal or medical advice.*",
    ]
    return "\n".join(lines) + "\n"


def draft_letter(kind: str, recipient: str, sender: str, subject: str,
                 details: str, client: LetterClient,
                 output_path: str | None = None) -> str | Path:
    if kind not in KINDS:
        raise DraftError(f"unknown letter kind: {kind!r}")
    user_prompt = render(kind, recipient=recipient, sender=sender,
                         subject=subject, details=details)
    try:
        letter_text = client.draft(SYSTEM_PROMPT, user_prompt)
    except Exception as exc:
        raise DraftError(f"endpoint failed: {exc}") from exc
    markdown = build_letter(kind, recipient, sender, subject, letter_text)
    if output_path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(markdown, encoding="utf-8")
        return path
    return markdown
