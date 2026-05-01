#!/usr/bin/env python3
"""Validate the public catalog files.

The script is intentionally dependency-free so contributors can run it before a
pull request without setting up a research environment.
"""

from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAPERS_CSV = ROOT / "data" / "papers.csv"
README = ROOT / "README.md"

REQUIRED_COLUMNS = [
    "key",
    "year",
    "layer",
    "category",
    "evidence_status",
    "manuscript_role",
]

KNOWN_LAYERS = {
    "adjacent-bridge",
    "background-anchor",
    "boundary-anchor",
    "core-anchor",
    "foundational-precursor",
    "methodology",
    "overlap-survey",
}

KNOWN_EVIDENCE_STATUS = {
    "archival",
    "preprint",
    "candidate",
    "context-only",
    "under-review",
}

README_KEY_RE = re.compile(r"^-\s+\[.+?\]\(.+?\)\s+\(`([^`]+)`\)", re.MULTILINE)


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def load_rows() -> list[dict[str, str]]:
    if not PAPERS_CSV.exists():
        fail(f"Missing {PAPERS_CSV.relative_to(ROOT)}")

    with PAPERS_CSV.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != REQUIRED_COLUMNS:
            fail(
                "Unexpected CSV header. Expected "
                + ", ".join(REQUIRED_COLUMNS)
                + "; found "
                + ", ".join(reader.fieldnames or [])
            )
        rows = list(reader)

    if not rows:
        fail("papers.csv is empty")
    return rows


def validate_rows(rows: list[dict[str, str]]) -> None:
    keys = [row["key"] for row in rows]
    duplicate_keys = sorted(key for key, count in Counter(keys).items() if count > 1)
    if duplicate_keys:
        fail("Duplicate paper keys: " + ", ".join(duplicate_keys))

    for index, row in enumerate(rows, start=2):
        missing = [name for name in REQUIRED_COLUMNS if not row[name].strip()]
        if missing:
            fail(f"Row {index} has empty fields: {', '.join(missing)}")

        try:
            year = int(row["year"])
        except ValueError:
            fail(f"Row {index} has non-numeric year: {row['year']}")
        if year < 1900 or year > 2100:
            fail(f"Row {index} has out-of-range year: {year}")

        if row["layer"] not in KNOWN_LAYERS:
            fail(f"Row {index} has unknown layer: {row['layer']}")

        if row["evidence_status"] not in KNOWN_EVIDENCE_STATUS:
            fail(f"Row {index} has unknown evidence_status: {row['evidence_status']}")


def validate_readme(rows: list[dict[str, str]]) -> None:
    if not README.exists():
        fail("Missing README.md")

    readme_text = README.read_text(encoding="utf-8")
    readme_keys = set(README_KEY_RE.findall(readme_text))
    csv_keys = {row["key"] for row in rows}

    missing_from_readme = sorted(csv_keys - readme_keys)
    extra_in_readme = sorted(readme_keys - csv_keys)

    if missing_from_readme:
        fail("CSV keys missing from README: " + ", ".join(missing_from_readme))
    if extra_in_readme:
        fail("README keys missing from CSV: " + ", ".join(extra_in_readme))


def print_summary(rows: list[dict[str, str]]) -> None:
    print("Catalog OK")
    print(f"Total entries: {len(rows)}")

    layer_counts = Counter(row["layer"] for row in rows)
    print("Layers:")
    for layer, count in sorted(layer_counts.items()):
        print(f"  {layer}: {count}")

    status_counts = Counter(row["evidence_status"] for row in rows)
    print("Evidence status:")
    for status, count in sorted(status_counts.items()):
        print(f"  {status}: {count}")


def main() -> None:
    rows = load_rows()
    validate_rows(rows)
    validate_readme(rows)
    print_summary(rows)


if __name__ == "__main__":
    main()
