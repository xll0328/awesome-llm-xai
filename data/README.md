# Data Files

This folder contains the structured source files behind the curated list.

## `papers.csv`

Each row is one curated paper.

Columns:

- `key`: BibTeX-style identifier used by the list.
- `year`: publication or preprint year.
- `layer`: role in the list, such as overlap survey, core anchor, boundary anchor, background anchor, or methodology.
- `category`: topic grouping.
- `evidence_status`: archival, preprint, under review, or other status.
- `manuscript_role`: why the paper appears in the list.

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
