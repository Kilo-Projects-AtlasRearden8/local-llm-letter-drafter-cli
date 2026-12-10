"""Prompts and templates for each supported letter kind."""

from __future__ import annotations

KINDS = ("appeal", "complaint", "request")

SYSTEM_PROMPT = (
    "You are a helpful assistant that writes professional, plain-English letters "
    "for people who have never written one before. Use short sentences and a "
    "polite, warm tone. Never give legal or medical advice, and never tell the "
    "user what they are legally entitled to. Output only the letter in Markdown: "
    "a date line, To / From / Re lines, the body, and a signature block. Use "
    "bracketed placeholders only for facts the user did not supply."
)

USER_PROMPTS = {
    "appeal": (
        "Write a formal appeal letter using these facts:\n"
        "Recipient: {recipient}\n"
        "Sender: {sender}\n"
        "Subject: {subject}\n"
        "Details to include: {details}\n\n"
        "The letter should: state the decision being appealed; explain why the "
        "decision is wrong or unfair; list the evidence the sender has; and ask "
        "for a specific outcome and a written reply by a date."
    ),
    "complaint": (
        "Write a formal complaint letter using these facts:\n"
        "Recipient: {recipient}\n"
        "Sender: {sender}\n"
        "Subject: {subject}\n"
        "Details to include: {details}\n\n"
        "The letter should: describe what happened and when; explain how it "
        "affected the sender; mention any prior attempts to resolve it; and ask "
        "for a specific resolution and a written reply by a date."
    ),
    "request": (
        "Write a formal request letter using these facts:\n"
        "Recipient: {recipient}\n"
        "Sender: {sender}\n"
        "Subject: {subject}\n"
        "Details to include: {details}\n\n"
        "The letter should: state what the sender is requesting and why; provide "
        "any supporting details; make it easy for the recipient to say yes; and "
        "ask for a written reply by a date."
    ),
}


def render(kind: str, **fields: str) -> str:
    if kind not in USER_PROMPTS:
        raise ValueError(f"unknown letter kind: {kind!r}")
    for name in ("recipient", "sender", "subject", "details"):
        if not fields.get(name):
            raise ValueError(f"missing field: {name}")
    prompt = USER_PROMPTS[kind]
    for name, value in fields.items():
        prompt = prompt.replace("{" + name + "}", value)
    return prompt
