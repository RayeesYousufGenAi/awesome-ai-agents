# AI Revenue OS integration

Awesome AI Agents remains an open-source MIT-licensed collection. This optional bridge makes existing agent candidates discoverable by a separate AI Revenue OS installation; it does not convert the entire catalog into an autonomous business system.

## Quick start

From the root of this repository, using Python 3.11 or newer (no API key or pip installation required for these commands):

```sh
python scripts/revenue_os_bridge.py manifest
python scripts/revenue_os_bridge.py manifest --workflow freelance
python scripts/revenue_os_bridge.py manifest --workflow client-acquisition
python scripts/revenue_os_bridge.py manifest --workflow digital-products
python scripts/revenue_os_bridge.py manifest --workflow customer-success
python scripts/revenue_os_bridge.py manifest --workflow finance
python -m unittest discover -s tests -p test_revenue_os_bridge.py -v
```

The JSON manifest supplies a versioned interface for a private Revenue OS worker to consume: catalog counts, catalog/source SHA-256 digests, source paths, candidate descriptions, operating modes and review flags. The bridge verifies that each curated candidate is present in the catalog and has a local app source file. It does not start agent applications, install dependencies, set credentials, or certify their production readiness.

### Revenue workflows

| Workflow | Examples | Expected outcome |
|---|---|---|
| Freelance (including AI-evaluation opportunities) | Web Researcher, Resume Builder, Code Reviewer, Unit Test Gen | Human-reviewed opportunity research and authorized deliverable support |
| Client acquisition | Website Accessibility Review, SEO Optimizer, Email Personalizer | Evidence-backed review and drafts for authorized outreach |
| Digital products | Product Discovery Synthesis, Product Requirements Gap | Original product development and test planning |
| Customer success | Customer Feedback Theme Map, Support Macro Quality | Reviewed feedback themes and response guidance |
| Finance | Invoice Gen, Invoice Aging Review, local invoice checks | Draft invoices and validated due-month schedules, not verified receipts |

An external Revenue OS worker can pin a reviewed commit of this repository, call the manifest command in a subprocess with limits, and import the JSON. It should verify the returned schema version and use only explicitly authorized adapters for actual model inference or execution. The candidate workflows do not log in to freelance platforms, submit forms, send email, publish products or collect money.

## Credential-free invoice validation

For an actual single-currency invoice CSV, supply the columns `invoice_id,amount,due_date` (ISO YYYY-MM-DD dates), and an explicit three-letter currency code:

```sh
python scripts/revenue_os_bridge.py invoice-check /path/to/verified-invoices.csv --currency INR
```

The command uses the existing `agent_runtime.record_checks` deterministic engine. It checks data format, missing fields, duplicate identifiers, invalid numbers/dates and negative amounts; only if all checks pass does it calculate due-month invoice totals. It does not include duplicate identifier values in its output. Input limit: 20,000 characters and 2,000 records. Handle credit notes or mixed currencies separately. Always reconcile against genuine invoice and payment records. A zero exit code indicates the check ran; inspect `ready_for_review` before using any totals. These amounts are invoiced/due, never money received; `verified_cash_receipts` is deliberately null.

## Licensing and operational boundaries

- Keep existing MIT copyright and permission notices and original contributor credits in any distributed derivative containing substantial code.
- Candidate apps may need individual dependencies and local Ollama or authorized model credentials. Read their source and documentation before integrating them; check license/requirements for dependencies.
- Only use publicly permitted research sources or authorized client data. Respect freelance marketplace requirements, including independent assessments, AI-assistance limits and confidentiality.
- Proposals, invoices and marketing drafts are not approval to send, post, sign, charge or make a financial commitment.
- Keep private prospect, CV, client, invoice, payment and authentication data out of this public repository and GitHub artifact logs.
- Actual payments, project selection, customer conversion, uptime and earnings require a separate configured and deployed Revenue OS system. Nothing in this bridge promises revenue.
