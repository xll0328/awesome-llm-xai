# Contributing

This repository is curated around explanation claims rather than around paper popularity.

## Suggesting a Paper

The fastest path is to open a paper suggestion issue and fill in the template. A good suggestion explains not only that a paper is related to LLMs, but also what explanation claim the paper can support.

Before adding or suggesting a paper, please record:

- Paper title and year.
- Stable URL or DOI.
- Why it belongs in LLM explainability, interpretability, transparency, or auditability.
- Explanation target: output, rationale, representation, circuit, memory/data, agent workflow, or system behavior.
- Evidence grounding: self-report, human judgment, benchmark, probing, attribution, counterfactual, causal intervention, intrinsic design, or system trace.
- Stakeholder: end user, developer, evaluator, safety/governance team, operator, system builder, or domain expert.
- Judgment lens: plausibility, faithfulness, mechanistic validity, utility, benchmarking, risk/auditability, or coverage.

Do not add a paper only because it is about LLMs. General capability, agent, RAG, or multimodal papers should be included only when they change the explanation object or the evidence standard.

Candidate papers should be labeled as candidates until someone verifies the full text and explains how the paper supports a taxonomy cell.

## Pull Request Checklist

Before opening a pull request:

- Add the paper to `data/papers.csv`.
- Add the paper to the appropriate README section.
- Keep the README entry title short and link to a stable landing page, DOI, ACL Anthology page, OpenReview page, or arXiv page.
- Run `python3 scripts/validate_catalog.py` from the repository root.
- Mention whether the paper is archival, preprint, candidate, or context-only.

## Style

- Prefer precise claim-evidence wording over broad praise.
- Keep categories stable unless a new category is clearly needed.
- Do not add candidate papers to the main list unless they are labeled and screened.
- Do not add manuscript-only notes, private review strategy, or unpublished internal material.
