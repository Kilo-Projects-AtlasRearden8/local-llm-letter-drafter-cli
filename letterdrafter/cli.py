"""Command-line interface for drafting letters locally."""

from __future__ import annotations

import argparse
import os
import sys
from typing import Sequence

from . import __version__
from .client import LetterClient, LetterClientError
from .draft import DraftError, draft_letter
from .templates import KINDS

DEFAULT_BASE_URL = "http://localhost:11434/v1"
DEFAULT_MODEL = "llama3.2"


def _env(name: str, default: str) -> str:
    return os.environ.get(name, default)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="letter-draft",
        description="Draft appeal, complaint, and request letters locally through "
                    "an OpenAI-compatible endpoint (default Ollama).",
    )
    parser.add_argument("--version", action="version",
                        version=f"letter-draft {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list-kinds", help="List supported letter kinds")
    p_list.set_defaults(func=_cmd_list_kinds)

    p_draft = sub.add_parser("draft", help="Draft one letter and print or save it")
    p_draft.add_argument("--kind", required=True, choices=KINDS,
                         help="Kind of letter: appeal, complaint, or request")
    p_draft.add_argument("--recipient", required=True,
                         help="Who the letter goes to")
    p_draft.add_argument("--sender", required=True,
                         help="Who is sending the letter")
    p_draft.add_argument("--subject", required=True,
                         help="Letter subject line")
    p_draft.add_argument("--details", required=True,
                         help="Facts to include in the letter")
    p_draft.add_argument("--details-file",
                         help="Read details from this file instead of --details")
    p_draft.add_argument("--output",
                         help="Write the Markdown draft to this file "
                              "(default: print to terminal)")
    p_draft.add_argument("--base-url",
                         default=_env("LETTER_DRAFTER_BASE_URL", DEFAULT_BASE_URL),
                         help="Endpoint base URL (default: env "
                              "LETTER_DRAFTER_BASE_URL or "
                              "http://localhost:11434/v1)")
    p_draft.add_argument("--model",
                         default=_env("LETTER_DRAFTER_MODEL", DEFAULT_MODEL),
                         help="Model name (default: env LETTER_DRAFTER_MODEL "
                              "or llama3.2)")
    p_draft.add_argument("--api-key",
                         default=_env("LETTER_DRAFTER_API_KEY", ""),
                         help="API key if the endpoint requires one "
                              "(default: env LETTER_DRAFTER_API_KEY or none)")
    p_draft.add_argument("--temperature", type=float, default=0.4,
                         help="Model temperature (default: 0.4)")
    p_draft.set_defaults(func=_cmd_draft)

    return parser


def _cmd_list_kinds(args: argparse.Namespace) -> int:
    print("Supported letter kinds:")
    for kind in KINDS:
        print(f"  {kind}")
    return 0


def _cmd_draft(args: argparse.Namespace) -> int:
    details = args.details
    if args.details_file:
        try:
            with open(args.details_file, encoding="utf-8") as handle:
                details = handle.read()
        except OSError as exc:
            print(f"error: cannot read {args.details_file}: {exc}",
                  file=sys.stderr)
            return 1
    client = LetterClient(base_url=args.base_url, model=args.model,
                          api_key=args.api_key)
    try:
        result = draft_letter(args.kind, args.recipient, args.sender,
                              args.subject, details, client,
                              output_path=args.output)
    except (DraftError, LetterClientError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.output:
        print(f"Draft saved to {result}")
    else:
        print(result)
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
