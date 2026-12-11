# Letter Drafter CLI

Draft appeal, complaint, and request letters locally, through a configurable
OpenAI-compatible endpoint (default Ollama). No API keys, no accounts, nothing
leaves your machine except the request you send to your own endpoint. Drafts
are saved as Markdown files you can review, edit, and send yourself.

Built by Asdale Dynamics, LLC — beginner-friendly AI education, books, and
practical local-first tools. Plain English, step by step, never condescending.

## Who this is for

You need to write a formal letter — an insurance appeal, a maintenance request
to your landlord, a billing dispute, a refund request — and you're staring at a
blank page. Maybe you've copied a generic web template that doesn't fit your
situation, or you've considered paying someone to write it for you. This tool
drafts the letter for you using a local LLM (Ollama by default), keeps your
details on your machine, and gives you a Markdown draft you can polish before
sending.

It is not legal or medical advice. Always review a draft before you send it.

## Get started

### 1. Install the tool

From this folder:

```bash
pip install -e . --break-system-packages
```

Or install normally:

```bash
pip install .
```

This creates the `letter-draft` command.

### 2. Have an endpoint ready (Ollama by default)

The tool talks to an OpenAI-compatible chat endpoint. Ollama is the default,
running at `http://localhost:11434/v1`.

If you don't have Ollama yet, install it from https://ollama.com, then pull a
model:

```bash
ollama pull llama3.2
```

Start Ollama (it usually runs automatically after install), then confirm it's
reachable:

```bash
curl http://localhost:11434/v1/models
```

You can point the tool at any OpenAI-compatible endpoint with `--base-url`.

### 3. List the supported letter kinds

```bash
letter-draft list-kinds
```

Output:

```
Supported letter kinds:
  appeal
  complaint
  request
```

### 4. Draft a letter

Supply who it's to, who it's from, the subject, and the facts you want
included. The tool asks the local model to write a polite, plain-English
letter and saves it as Markdown.

Insurance appeal (saved to a file):

```bash
letter-draft draft --kind appeal \
  --recipient "Claims Department, Bright Health Insurance" \
  --sender "Jordan Lee" \
  --subject "Appeal of denied claim #CL-88421 - physical therapy" \
  --details "My doctor prescribed physical therapy after my injury, and the claim was denied as 'not medically necessary.' I am appealing because my doctor's notes document the injury and the need for therapy. I ask that you reverse the denial and approve coverage." \
  --output drafts/appeal.md
```

Complaint to a landlord:

```bash
letter-draft draft --kind complaint \
  --recipient "Riverbend Apartments Management Office" \
  --sender "Jordan Lee, Unit 4B" \
  --subject "Request for repair: leaking kitchen faucet" \
  --details "The kitchen faucet has been leaking since Monday. I reported it by text on Tuesday and have not heard back. The leak is dripping into the cabinet and I am worried about water damage and mold." \
  --output drafts/complaint.md
```

Refund request:

```bash
letter-draft draft --kind request \
  --recipient "Customer Service, Moonlight Books" \
  --sender "Jordan Lee" \
  --subject "Refund request for order #MK-9921" \
  --details "I ordered a paperback on November 1 and it arrived with a cracked spine. The return window is 30 days. I request a full refund of $14.99 to my original payment method." \
  --output drafts/request.md
```

Read the facts from a file instead of typing them:

```bash
letter-draft draft --kind appeal \
  --recipient "Claims Department" \
  --sender "Jordan Lee" \
  --subject "Appeal of denied claim #CL-88421" \
  --details-file facts.txt \
  --output drafts/appeal.md
```

Print the draft to the terminal instead of saving it (omit `--output`):

```bash
letter-draft draft --kind complaint --recipient "Acme Corp" --sender "Jordan Lee" \
  --subject "Billing dispute" --details "I was charged twice for one invoice."
```

### 5. Use a different endpoint or model

Ollama is the default, but the tool works with any OpenAI-compatible endpoint:

```bash
letter-draft draft --kind appeal \
  --base-url http://localhost:11434/v1 \
  --model llama3.2 \
  --recipient "Claims Department" \
  --sender "Jordan Lee" \
  --subject "Appeal of denied claim #CL-88421" \
  --details "My claim was denied. I am appealing the decision."
```

Set defaults with environment variables so you don't have to repeat them:

```bash
export LETTER_DRAFTER_BASE_URL=http://localhost:11434/v1
export LETTER_DRAFTER_MODEL=llama3.2
export LETTER_DRAFTER_API_KEY=
```

`LETTER_DRAFTER_API_KEY` is only needed if your endpoint requires one. Leave it
empty for Ollama.

## Run the automated tests

```bash
python3 -m unittest discover -s tests -v
```

Or with pytest:

```bash
pytest -q
```

The tests run fully offline against a mocked endpoint — no API keys and no
network calls.

## Where drafts live

The tool never stores anything for you. With `--output` the Markdown draft is
written to the file path you choose (the folder is created if it doesn't exist).
Without `--output`, the draft is printed to the terminal. Nothing is sent over
the network except the request to the endpoint you configure.

## Troubleshooting

**`error: could not reach endpoint ...`**
Make sure Ollama (or your endpoint) is running and reachable at the
`--base-url` you gave. For Ollama, `ollama serve` starts it, and
`curl http://localhost:11434/v1/models` should list your models.

**`error: endpoint returned HTTP 404: model not found`**
Pull the model first, e.g. `ollama pull llama3.2`, or use `--model` to name a
model you already have.

**`error: endpoint returned invalid JSON`**
Confirm `--base-url` points at the `/v1` chat endpoint of an OpenAI-compatible
server, not Ollama's raw API (use `.../v1`, not `.../api`).

**The letter sounds too formal or too casual**
Adjust `--temperature` (default `0.4`). Lower values are more deterministic;
higher values are more creative.

## About

Built by Asdale Dynamics, LLC (Indiana, formed October 2026) — beginner-friendly
AI education, books, and practical local-first tools. Plain English, step by
step, never condescending. Part of the same approach found in *The Massive AI
Manual* and at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
