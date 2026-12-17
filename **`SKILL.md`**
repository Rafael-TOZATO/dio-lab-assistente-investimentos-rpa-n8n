---
name: finance-workflow-rpa-n8n-gemini
description: >
  Extracts authorized or synthetic tabular HTML financial records using Python/BeautifulSoup,
  normalizes monetary values to decimal format, validates a versioned JSON payload (schema_version 1.0),
  supports offline --dry-run simulation and unit testing, and sends payloads via HTTP POST with timeout,
  limited retry, and deterministic idempotency key to an n8n webhook workflow integrated with Google Gemini.
---

# Finance Workflow Skill — RPA, n8n & Gemini

## Purpose
Automates the ingestion, normalization, schema validation, and controlled HTTP delivery of demonstrative or authorized financial records from HTML tables to an **n8n** webhook workflow powered by **Google Gemini** for generating informative messages in Portuguese.

## Strict Safety & Compliance Boundaries
- **No banking access or transactions:** Never accesses bank accounts, executes payments, buys/sells assets, or places financial orders.
- **No investment advice:** Never performs suitability analysis, recommends financial products, or promises returns. All AI outputs must remain strictly informative with explicit disclaimers.
- **Synthetic fixture by default:** `docs/index.html` contains only fictional records. Real data requires authorization, defined purpose, legal basis, data minimization, and privacy controls.
- **No hardcoded secrets:** Never embed real API keys, webhook tokens, or credentials. Use `.env.example` placeholders and the n8n credential vault.

## Supported Agents & Protocols
Follows the open `SKILL.md` standard (YAML frontmatter + Markdown instructions), adaptable across **Claude Code**, **Cursor**, **Codex CLI**, **Gemini CLI**, **VS Code Copilot**, and other compatible agent environments.

## Prerequisites & Environment
- **Local execution / offline simulation:** Python 3.10+, `requests`, `beautifulsoup4` (`pip install -r requirements.txt`).
- **External integration (optional):**
  - Buyer's own **n8n** instance with `n8n/workflow-n8n.json` imported and activated manually.
  - **Google Gemini** credential configured inside the n8n credential vault.
  - `N8N_WEBHOOK_URL` set in the environment (see `.env.example`).

---

## Step-by-Step Operational Workflow

### Step 1: Local Extraction & Normalization
Read authorized HTML records (or the local fixture `docs/index.html`) using `scripts/pipeline.py` and `scripts/run_pipeline.py`:
- Validate required fields: `nome`, `email`, `saldo`, and `perfil`.
- Normalize Brazilian-format monetary strings into decimal strings with two decimal places (`saldo_brl`).

### Step 2: Versioned JSON Payload Generation
Build the structured JSON contract with:
- `schema_version`: `"1.0"`
- `source`: input file path or authorized source identifier
- `mode`: `"demo"` (or authorized operational mode)
- `customers`: list of validated records with stable identifiers

### Step 3: Offline Simulation (`--dry-run`) & Unit Tests
Before any external HTTP call, verify locally:
```bash
python scripts/run_pipeline.py --input-html docs/index.html --dry-run
python -m unittest discover -s tests -v
