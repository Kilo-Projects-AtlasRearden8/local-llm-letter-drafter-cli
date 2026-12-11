# STATUS

## What Was Built

A local-first Python CLI (`letter-draft`) that drafts appeal, complaint, and
request letters through a configurable OpenAI-compatible endpoint (default
Ollama at http://localhost:11434/v1). No API keys, no accounts, nothing leaves
the user's machine except the request to their own endpoint. Drafts are saved
as Markdown files for review before sending. Built by Asdale Dynamics, LLC.

### Files Created

- `idea.md` — Quality-gate problem statement with VERDICT: BUILD
- `pyproject.toml` — Package config with `letter-draft` console script entry point
- `letterdrafter/__init__.py` — Package metadata (__version__ = "1.0.0")
- `letterdrafter/client.py` — Stdlib urllib client for OpenAI-compatible
  `/chat/completions` endpoints (HTTP errors, invalid JSON, empty content handled)
- `letterdrafter/templates.py` — Plain-English prompts for appeal/complaint/request
  (no legal or medical advice)
- `letterdrafter/draft.py` — Draft orchestration: builds Markdown (date, To/From/Re,
  body, signature, disclaimer) and saves to `--output` or prints to terminal
- `letterdrafter/cli.py` — argparse CLI: `list-kinds` and `draft` subcommands;
  `--base-url`, `--model`, `--api-key`, `--temperature`, `--details-file`,
  `--output`; env vars LETTER_DRAFTER_BASE_URL/MODEL/API_KEY
- `tests/test_client.py` — 9 offline tests (mocked endpoint: payload, headers,
  API key, HTTP error, connection error, invalid JSON, error field, no choices,
  empty content)
- `tests/test_templates.py` — 6 offline tests (kinds, tone, field rendering,
  unknown kind, missing fields, braces in details)
- `tests/test_draft.py` — 5 offline tests (markdown fields, file output,
  unknown kind, client failure wrapped)
- `tests/test_cli.py` — 4 offline subprocess smoke tests (--help, list-kinds,
  missing command, missing endpoint)
- `tests/__init__.py` — package marker
- `README.md` — Usage section with copy-paste commands; beginner-friendly,
  step-by-step, with Ollama setup and troubleshooting; credits Asdale Dynamics, LLC
- `LICENSE` — MIT License with exact copyright line:
  "Copyright (c) 2026 Asdale Dynamics, LLC"
- `.gitignore` — Python bytecode, build artifacts, drafts folder
- `STATUS.md` — this file

## How to Run

```bash
# From the project folder
pip install -e . --break-system-packages

# List supported letter kinds
letter-draft list-kinds

# Draft an insurance appeal and save as Markdown
letter-draft draft --kind appeal \
  --recipient "Claims Department, Bright Health Insurance" \
  --sender "Jordan Lee" \
  --subject "Appeal of denied claim #CL-88421 - physical therapy" \
  --details "My doctor prescribed physical therapy after my injury, and the claim was denied as 'not medically necessary.' I am appealing because my doctor's notes document the injury and the need for therapy. I ask that you reverse the denial and approve coverage." \
  --output drafts/appeal.md

# Use another OpenAI-compatible endpoint (Ollama default)
letter-draft draft --kind complaint \
  --base-url http://localhost:11434/v1 --model llama3.2 \
  --recipient "Riverbend Apartments Management Office" \
  --sender "Jordan Lee, Unit 4B" \
  --subject "Request for repair: leaking kitchen faucet" \
  --details "The kitchen faucet has been leaking since Monday. I reported it by text on Tuesday and have not heard back." \
  --output drafts/complaint.md

# Read details from a file
letter-draft draft --kind request --details-file facts.txt --output drafts/request.md

# Print draft to terminal instead of saving
letter-draft draft --kind appeal --recipient "R" --sender "S" --subject "J" --details "D"

# Run tests (offline, mocked endpoint; no keys, no network)
python3 -m unittest discover -s tests -v
# or
pytest -q
```

## Verification Results

- ✅ Package installs successfully (`pip install -e . --break-system-packages`)
- ✅ `letter-draft --help` and `letter-draft list-kinds` work
- ✅ All 23 tests pass offline (`python3 -m unittest discover -s tests -v`)
- ✅ All 23 tests pass under `pytest -q`
- ✅ End-to-end against a real mock localhost endpoint: letters drafted and
  saved to Markdown with correct date, To/From/Re, body, and disclaimer
- ✅ CLI errors return non-zero exit and print `error:` to stderr
- ✅ README has Usage section with copy-paste commands
- ✅ LICENSE has exact required copyright line
- ✅ README credits Asdale Dynamics, LLC
- ✅ No stubs, TODOs, or placeholder content in code
- ✅ No .github/workflows files
- ✅ No secrets, API keys, or personal data in files
- ✅ Git initialized and committed (plain messages, no co-author trailers)
- ✅ Never pushed, no remote repos created

## Known Gaps / Limitations

1. **No built-in model**: Default model `llama3.2` must be available on the
   configured endpoint (Ollama default). The user pulls the model themselves
   (e.g. `ollama pull llama3.2`).
2. **Single endpoint**: No fallback endpoints or model catalog; one
   `--base-url` per run.
3. **Markdown only**: Drafts are saved as Markdown; no PDF or DOCX export.
4. **No address blocks**: Letters use To/From/Re lines rather than full postal
   address blocks; users can add addresses in `--details`.
5. **Temperature fixed per run**: One `--temperature` value per invocation
   (default 0.4).
6. **Education only**: The disclaimer states drafts are not legal or medical
   advice; intended for life-admin and small-business paperwork, not healthcare
   decisions.

These gaps are intentional scope limits to keep the tool small, tested, and
verifiable. The core flow — endpoint → letter → Markdown file — is complete and
functional.
