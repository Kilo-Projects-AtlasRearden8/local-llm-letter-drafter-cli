# Letter Drafter CLI

Draft appeal, complaint, and request letters locally, through a configurable
OpenAI-compatible endpoint (default Ollama). No API keys, no accounts, nothing
leaves your machine. Drafts are saved as Markdown files you can review, edit,
and send yourself. Built by Asdale Dynamics, LLC.

## Usage

Install from this folder:

```bash
pip install -e . --break-system-packages
```

Or install normally:

```bash
pip install .
```

List the supported letter kinds:

```bash
letter-draft list-kinds
```

Draft an insurance appeal:

```bash
letter-draft draft --kind appeal \
  --recipient "Claims Department, Bright Health Insurance" \
  --sender "Jordan Lee" \
  --subject "Appeal of denied claim #CL-88421 - physical therapy" \
  --details "My doctor prescribed physical therapy after my injury, and the claim was denied as 'not medically necessary.' I am appealing because my doctor's notes document the injury and the need for therapy. I ask that you reverse the denial and approve coverage." \
  --output drafts/appeal.md
```

Draft a complaint to a landlord:

```bash
letter-draft draft --kind complaint \
  --recipient "Riverbend Apartments Management Office" \
  --sender "Jordan Lee, Unit 4B" \
  --subject "Request for repair: leaking kitchen faucet" \
  --details "The kitchen faucet has been leaking since Monday. I reported it by text on Tuesday and have not heard back. The leak is dripping into the cabinet and I am worried about water damage and mold." \
  --output drafts/complaint.md
```

Draft a refund request:

```bash
letter-draft draft --kind request \
  --recipient "Customer Service, Moonlight Books" \
  --sender "Jordan Lee" \
  --subject "Refund request for order #MK-9921" \
  --details "I ordered a paperback on November 1 and it arrived with a cracked spine. The return window is 30 days. I request a full refund of $14.99 to my original payment method." \
  --output drafts/request.md
```

Read details from a file instead of typing them:

```bash
letter-draft draft --kind appeal \
  --recipient "Claims Department" \
  --sender "Jordan Lee" \
  --subject "Appeal of denied claim #CL-88421" \
  --details-file facts.txt \
  --output drafts/appeal.md
```

Point the tool at another OpenAI-compatible endpoint (Ollama is the default):

```bash
letter-draft draft --kind appeal \
  --base-url http://localhost:11434/v1 \
  --model llama3.2 \
  --recipient "Claims Department" \
  --sender "Jordan Lee" \
  --subject "Appeal of denied claim #CL-88421" \
  --details "My claim was denied. I am appealing the decision."
```

Configure with environment variables:

```bash
export LETTER_DRAFTER_BASE_URL=http://localhost:11434/v1
export LETTER_DRAFTER_MODEL=llama3.2
export LETTER_DRAFTER_API_KEY=
letter-draft draft --kind complaint --recipient "Acme Corp" --sender "Jordan Lee" \
  --subject "Billing dispute" --details "I was charged twice for one invoice."
```

Run the automated tests:

```bash
python3 -m unittest discover -s tests -v
```

Where drafts live

The tool never stores anything for you. With `--output` the Markdown draft is
written to the file path you choose (the folder is created if needed). Without
`--output`, the draft is printed to the terminal. Nothing is sent over the
network except the request to the endpoint you configure.

## About

Built by Asdale Dynamics, LLC (Indiana, formed October 2026) - beginner-friendly
AI education, books, and practical local-first tools. Plain English, step by
step, never condescending. Part of the same approach found in *The Massive AI
Manual* and at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
