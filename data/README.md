# Data Files

This folder contains the structured source files behind the curated list.

The CSV files are meant to be easy to inspect in GitHub, spreadsheet tools, or
small scripts. They are not a replacement for reading the papers; they record
why each paper belongs in this claim-evidence map.

## `papers.csv`

Each row is one curated paper.

Columns:

- `key`: BibTeX-style identifier used by the list.
- `year`: publication or preprint year.
- `layer`: role in the list, such as overlap survey, core anchor, boundary anchor, background anchor, or methodology.
- `category`: topic grouping.
- `evidence_status`: archival, preprint, under review, or other status.
- `manuscript_role`: why the paper appears in the list.

Layer labels:

| Label | Meaning |
| --- | --- |
| `core-anchor` | Direct evidence for a main LLM XAI claim. |
| `background-anchor` | Context-setting LLM capability or interface paper. |
| `boundary-anchor` | Adjacent work that changes the explanation target or audit surface. |
| `adjacent-bridge` | Bridge paper near the edge of the catalog. |
| `overlap-survey` | Nearby survey used for scope comparison. |
| `methodology` | Review, reporting, or evidence-synthesis method. |
| `foundational-precursor` | Earlier method that remains important for the LLM-era discussion. |

## `overlap_surveys.csv`

Nearby surveys and boundary papers used to clarify scope.

Columns:

- `key_or_short_name`: identifier.
- `year`: publication or preprint year.
- `source`: venue, archive, or source family.
- `center_of_gravity`: what the neighboring survey is mainly about.
- `overlap_with_this_survey`: low, medium, or high.
- `why_not_subsuming_this_survey`: why the current claim-evidence framing is still distinct.
- `status`: archival, preprint, under review, or related status.

## Validation

From the repository root:

```bash
python3 scripts/validate_catalog.py
```

The validator checks required columns, duplicate keys, known label values, year
format, and consistency between `papers.csv` and the README paper list.
