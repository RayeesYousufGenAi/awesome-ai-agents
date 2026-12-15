"""Read-only catalog bridge for AI Revenue OS; no accounts or model keys required."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/RayeesYousufGenAi/awesome-ai-agents"
SCHEMA_VERSION = 1
# Candidate selection is based on checked-in README/source capabilities, not production certification.
# Each row: slug, candidate use, integration mode.
WORKFLOWS = {
    "freelance": (
        ("web-researcher", "Summarize permitted public project information; verify sources and eligibility", "reviewed-model-output"),
        ("resume-builder", "Draft materials from approved, accurate profile facts", "reviewed-model-output"),
        ("code-reviewer", "Review permitted client code; honor assignment AI policies", "reviewed-model-output"),
        ("unit-test-gen", "Draft tests for authorized software deliverables", "reviewed-model-output"),
    ),
    "client-acquisition": (
        ("web-researcher", "Summarize authorized public business research", "reviewed-model-output"),
        ("website-accessibility-review", "Review supplied HTML and observed issues; not a conformity certificate", "reviewed-model-output"),
        ("seo-optimizer", "Draft metadata from supplied content; no ranking guarantees", "reviewed-model-output"),
        ("email-personalizer", "Prepare a truthful personalized draft; no automatic sending", "reviewed-model-output"),
        ("email-writer", "Draft correspondence for review", "reviewed-model-output"),
        ("sales-handoff-review", "Check confirmed commitments against delivery requirements", "reviewed-model-output"),
    ),
    "digital-products": (
        ("product-discovery-synthesis", "Synthesize genuine user interview notes", "reviewed-model-output"),
        ("product-requirements-gap", "Review requirements and missing acceptance criteria", "reviewed-model-output"),
        ("code-reviewer", "Review original product code", "reviewed-model-output"),
        ("unit-test-gen", "Prepare candidate test cases before actual test execution", "reviewed-model-output"),
        ("seo-optimizer", "Draft product-page metadata", "reviewed-model-output"),
    ),
    "customer-success": (
        ("customer-feedback-theme-map", "Group supplied feedback into evidence-backed themes", "reviewed-model-output"),
        ("support-macro-quality", "Review draft response macros", "reviewed-model-output"),
        ("sales-handoff-review", "Review project handoff evidence", "reviewed-model-output"),
    ),
    "finance": (
        ("invoice-gen", "Prepare draft invoice items from verified work logs; validate arithmetic separately", "reviewed-model-output"),
        ("invoice-aging-review", "Review supplied invoice due dates", "reviewed-model-output"),
        ("invoice-csv-duplicate-identifiers", "Detect duplicated invoice identifiers", "headless-local-check"),
        ("invoice-csv-monthly-totals", "Summarize validated invoice amounts by due month, not cash receipts", "headless-local-check"),
        ("data-analyst", "Review explicitly authorized business data", "reviewed-model-output"),
    ),
}


def load_catalog(root: Path) -> tuple[dict, str]:
    raw = (root / "docs" / "catalog.json").read_bytes()
    rows = json.loads(raw)
    if not isinstance(rows, list):
        raise ValueError("Catalog must be a JSON list")
    by_slug = {}
    for item in rows:
        if not isinstance(item, dict):
            raise ValueError("Catalog entries must be objects")
        slug = item.get("slug")
        name = item.get("name")
        if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", slug):
            raise ValueError("Invalid catalog slug")
        if slug in by_slug:
            raise ValueError(f"Duplicate catalog slug: {slug}")
        if not isinstance(name, str) or not name.strip() or not isinstance(item.get("source"), bool):
            raise ValueError(f"Invalid catalog entry: {slug}")
        by_slug[slug] = item
    return by_slug, hashlib.sha256(raw).hexdigest()


def build_manifest(root: Path = ROOT, workflow: str | None = None) -> dict:
    """Verify curated agent paths and return a machine-readable candidate manifest."""
    root = root.resolve()
    if workflow is not None and workflow not in WORKFLOWS:
        raise ValueError("Unknown workflow")
    indexed, catalog_digest = load_catalog(root)
    selected = (workflow,) if workflow else tuple(WORKFLOWS)
    flows = {}
    unique = set()
    for key in selected:
        candidates = []
        for slug, use, mode in WORKFLOWS[key]:
            row = indexed.get(slug)
            relative = Path("agents") / slug / "app.py"
            path = (root / relative).resolve()
            if not row or row["source"] is not True or not path.is_relative_to(root) or not path.is_file():
                raise ValueError(f"Curated candidate unavailable: {slug}")
            unique.add(slug)
            candidates.append({
                "slug": slug,
                "name": row["name"],
                "candidate_use": use,
                "mode": mode,
                "source_path": relative.as_posix(),
                "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "documentation_path": f"agents/{slug}/README.md",
                "review_required": True,
                "production_certified": False,
                "automatically_executed": False,
            })
        flows[key] = candidates
    return {
        "schema_version": SCHEMA_VERSION,
        "repository": REPOSITORY,
        "license": "MIT",
        "attribution": "Awesome AI Agents, curated by Rayees Yousuf; preserve original author and contributor notices.",
        "catalog_sha256": catalog_digest,
        "catalog_entry_count": len(indexed),
        "catalog_source_count": sum(item["source"] is True for item in indexed.values()),
        "unique_curated_candidates": len(unique),
        "workflows": flows,
        "integration_note": "Candidate registry only. No agent is imported or started by manifest generation.",
    }


def invoice_check(text: str, currency: str) -> dict:
    """Use the existing local record-check engine; block totals until input checks pass."""
    if not isinstance(currency, str) or not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("Provide an explicit three-letter uppercase currency code")
    if not isinstance(text, str) or len(text) > 20000:
        raise ValueError("CSV must be text of at most 20,000 characters")
    # Use only the checked-in local runtime, never user-supplied Python modules.
    from agent_runtime.record_checks import analyze

    fields = ["invoice_id", "amount", "due_date"]

    def check(mode: str) -> dict:
        return analyze({"fields": fields, "mode": mode}, text)

    missing = check("missing-fields")["missing"]
    duplicates = check("duplicate-identifiers")["counts"]
    # Suppress identifier values; an aggregate count is sufficient for triage.
    invalid_numbers = check("invalid-numbers")["invalid_rows"]
    invalid_dates = check("date-validation")["invalid_rows"]
    negative_amount_rows = check("negative-values")["rows"]
    row_count = sum(1 for _ in csv.DictReader(io.StringIO(text), strict=True))
    ready = bool(row_count) and not any(
        (any(missing.values()), duplicates, invalid_numbers, invalid_dates, negative_amount_rows)
    )
    result = {
        "schema_version": SCHEMA_VERSION,
        "currency": currency,
        "row_count": row_count,
        "missing_field_counts": missing,
        "duplicate_identifier_groups": len(duplicates),
        "duplicate_identifier_excess_rows": sum(n - 1 for n in duplicates.values()),
        "invalid_number_rows": invalid_numbers,
        "invalid_date_rows": invalid_dates,
        "negative_amount_rows": negative_amount_rows,
        "ready_for_review": ready,
        "due_month_invoice_amounts": None,
        "verified_cash_receipts": None,
        "note": "Invoice schedule only; amounts are not payments or revenue received. Use a single known currency and independently reconcile payments.",
    }
    if ready:
        result["due_month_invoice_amounts"] = check("monthly-totals")["totals"]
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    manifest = subs.add_parser("manifest", help="Export verified candidate metadata as JSON")
    manifest.add_argument("--workflow", choices=tuple(WORKFLOWS))
    invoices = subs.add_parser("invoice-check", help="Validate a local invoice CSV using the existing record engine")
    invoices.add_argument("csv_file", type=Path)
    invoices.add_argument("--currency", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "manifest":
            result = build_manifest(workflow=args.workflow)
        else:
            with args.csv_file.open("r", encoding="utf-8-sig") as stream:
                text = stream.read(20001)
            result = invoice_check(text, args.currency)
    except (OSError, ValueError, csv.Error) as error:
        print(json.dumps({"error": type(error).__name__, "message": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    # Direct invocation from scripts/ needs the repository on the Python import path.
    sys.path.insert(0, str(ROOT))
    raise SystemExit(main())
