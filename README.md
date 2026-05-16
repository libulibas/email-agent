# email-agent

Reads a Gmail inbox, drafts replies, and flags important emails.

## Installation

```bash
pip install -r requirements.txt
cp .env.example .env
```

## Usage

```bash
python email_agent.py
```

Provide an OAuth `token.json` with gmail.modify scope (Google Cloud console + OAuth consent).
## Model

`claude-sonnet-4-20250514` (Anthropic Python SDK).

## License

MIT
