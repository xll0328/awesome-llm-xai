<div align="center">

# Awesome LLM Explainability

**A curated reading list for explainability, interpretability, transparency, and evidence quality in large language models.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Papers](https://img.shields.io/badge/papers-76-2f6f4e)
![Scope](https://img.shields.io/badge/scope-LLM%20XAI%20%7C%20Interpretability%20%7C%20Transparency-24476f)
![Status](https://img.shields.io/badge/status-curated%20evidence%20layer-8a6f2a)

</div>

<p align="center">
  <a href="#quick-start">Quick Start</a> |
  <a href="#reading-paths">Reading Paths</a> |
  <a href="#catalog-labels">Catalog Labels</a> |
  <a href="#data-files">Data</a> |
  <a href="#contributing">Contribute</a>
</p>

This repository is a claim-aware reading map for explainability, interpretability, transparency, and auditability in large language models. It organizes papers by what kind of explanation claim each paper can support and what kind of evidence makes that claim credible.

It is designed for:

- **Survey readers** who want a quick map of LLM XAI subareas and neighboring surveys.
- **Paper authors** who need claim-grounded citations rather than a long undifferentiated bibliography.
- **Benchmark and method builders** who want to see which explanation targets and evidence standards are already covered.
- **Reviewers and auditors** who need to separate plausible explanations from faithful, useful, or intervention-backed explanations.

It is not a leaderboard and it is not a generic LLM bibliography. The full machine-readable list is in [`data/papers.csv`](data/papers.csv). Nearby surveys and scope boundaries are in [`data/overlap_surveys.csv`](data/overlap_surveys.csv).

## Quick Start

| Goal | Start Here | What to Look For |
| --- | --- | --- |
| Understand the field quickly | [Surveys and Scope Boundaries](#surveys-and-scope-boundaries) | Where existing surveys overlap, and why this list is organized by explanation claims. |
| Cite natural-language explanation work | [Rationales and Natural-Language Explanation](#rationales-and-natural-language-explanation) | Faithfulness tests, self-explanation limits, and free-text explanation metrics. |
| Evaluate explanation quality | [Evaluation Protocols](#evaluation-protocols) | Benchmarks, faithfulness protocols, and best-practice evaluation warnings. |
| Study internal model behavior | [Probing Representation and Attribution](#probing-representation-and-attribution) and [Mechanistic and Intrinsic Interpretability](#mechanistic-and-intrinsic-interpretability) | Probes, attribution, circuits, sparse features, activation patching, and localization. |
| Explain RAG, memory, or editing | [Data Memory Retrieval and Editing](#data-memory-retrieval-and-editing) | Data attribution, context attribution, memory, and knowledge-editing evidence. |
| Audit agents or tool-use systems | [Agentic and System-Level Transparency](#agentic-and-system-level-transparency) | Traces, tool attribution, multi-agent accountability, and system-level monitoring. |
| Reuse the catalog programmatically | [Data Files](#data-files) | CSV fields, validation command, and maintenance notes. |

## Catalog Snapshot

| View | Count |
| --- | ---: |
| Total curated entries | 76 |
| Core claim-evidence anchors | 37 |
| Background anchors | 8 |
| Boundary and adjacent anchors | 13 |
| Neighboring surveys | 13 |
| Review methodology papers | 4 |
| Archival entries | 26 |
| Preprint entries | 50 |

## Reading Paths

| If your question is... | Read this path |
| --- | --- |
| "Can I trust a model's verbal rationale?" | Background LLM capabilities -> Rationales and natural-language explanation -> Evaluation protocols. |
| "What evidence makes an explanation faithful rather than just plausible?" | Rationales -> Evaluation protocols -> Probing, representation, and attribution. |
| "How do I connect surface explanations to internal mechanisms?" | Probing and attribution -> Mechanistic and intrinsic interpretability -> Evaluation protocols. |
| "How do I explain retrieved context, memorized data, or model edits?" | Data memory retrieval and editing -> Evaluation protocols -> Human-centered and governance-oriented explainability. |
| "What changes when the LLM is part of an agentic system?" | Background tool-use papers -> Agentic and system-level transparency -> Governance-oriented explainability. |

## Catalog Labels

The list is structured around four catalog questions:

| Axis | Question |
| --- | --- |
| **Explanation target** | What is being explained: output, rationale, representation, circuit, memory, data, tool use, or system behavior? |
| **Evidence grounding** | What supports the explanation: self-report, human judgment, benchmark, probe, attribution, counterfactual, intervention, design, or trace? |
| **Stakeholder** | Who needs the explanation: user, developer, evaluator, auditor, operator, domain expert, or system builder? |
| **Judgment lens** | What is being judged: plausibility, faithfulness, mechanistic validity, utility, benchmarking quality, risk, or coverage? |

Layer labels in [`data/papers.csv`](data/papers.csv):

| Label | Meaning |
| --- | --- |
| `core-anchor` | Direct evidence for a main explanation or evaluation claim. |
| `background-anchor` | Context-setting LLM capability or interface paper. |
| `boundary-anchor` | Adjacent area that changes the explanation object or audit surface. |
| `adjacent-bridge` | Useful bridge paper near the boundary of the list. |
| `overlap-survey` | Nearby survey used for positioning and scope comparison. |
| `methodology` | Review, reporting, or evidence-synthesis methodology. |

## Contents

- [Quick Start](#quick-start)
- [Catalog Snapshot](#catalog-snapshot)
- [Reading Paths](#reading-paths)
- [Catalog Labels](#catalog-labels)
- [Scope](#scope)
- [Background LLM Capabilities](#background-llm-capabilities)
- [Surveys and Scope Boundaries](#surveys-and-scope-boundaries)
- [Rationales and Natural-Language Explanation](#rationales-and-natural-language-explanation)
- [Evaluation Protocols](#evaluation-protocols)
- [Probing Representation and Attribution](#probing-representation-and-attribution)
- [Mechanistic and Intrinsic Interpretability](#mechanistic-and-intrinsic-interpretability)
- [Data Memory Retrieval and Editing](#data-memory-retrieval-and-editing)
- [Agentic and System-Level Transparency](#agentic-and-system-level-transparency)
- [Human-Centered and Governance-Oriented Explainability](#human-centered-and-governance-oriented-explainability)
- [Review Methodology](#review-methodology)
- [Data Files](#data-files)
- [Maintenance Checks](#maintenance-checks)
- [Citation Policy](#citation-policy)
- [Contributing](#contributing)

## Scope

Included:

- Natural-language explanations, rationales, chain-of-thought faithfulness, and verbal traces.
- Evaluation protocols for explanation quality, faithfulness, utility, and auditability.
- Probing, representation analysis, attribution, and perturbation diagnostics.
- Mechanistic interpretability, circuits, sparse features, and intervention-backed evidence.
- Data attribution, retrieval/context attribution, memory, and editing-oriented interpretability.
- Agentic and system-level transparency for tool use, traces, memory, delegation, and monitoring.
- Survey, methodology, and review-protocol papers that help define comparison boundaries.

Out of scope:

- General LLM benchmarks without an explainability, interpretability, transparency, or audit role.
- Generic agent, RAG, or multimodal work unless it changes the explanation object or evidence standard.
- Candidate papers that have not yet passed manual screening.

## Background LLM Capabilities

These are context-setting papers. They are included because they introduce interfaces or artifacts that are often mistaken for explanations.

- [Language Models are Few-Shot Learners](https://proceedings.neurips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html) (`brown2020language_models_few_shot`)
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) (`wei2022chain_of_thought`)
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://openreview.net/forum?id=1PL1NIMMrw) (`wang2023self_consistency`)
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601) (`yao2023tree_of_thoughts`)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) (`lewis2020rag`)
- [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374) (`chen2021codex`)
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://openreview.net/forum?id=WE_vluYUL-X) (`yao2023react`)
- [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) (`schick2023toolformer`)

## Surveys and Scope Boundaries

- [Explainability for Large Language Models: A Survey](https://doi.org/10.1145/3639372) (`survey_llm_explainability_2024`)
- [From Understanding to Utilization: A Survey on Explainability for Large Language Models](https://arxiv.org/abs/2401.12874) (`survey_understanding_utilization_2024`)
- [XAI Meets LLMs: A Survey of the Relation between Explainable AI and Large Language Models](https://arxiv.org/abs/2407.15248) (`survey_xai_meets_llms_2024`)
- [Towards Transparent AI: A Survey on Explainable Large Language Models](https://arxiv.org/abs/2506.21812) (`survey_transparent_ai_2025`)
- [Towards Intrinsic Interpretability of Large Language Models](https://arxiv.org/abs/2604.16042) (`survey_intrinsic_llm_2026`)
- [A Practical Review of Mechanistic Interpretability for Transformer-Based Language Models](https://arxiv.org/abs/2407.02646) (`practical_mechanistic_review_2024`)
- [Augmented Language Models: A Survey](https://arxiv.org/abs/2302.07842) (`augmented_language_models_survey_2023`)
- [Agentic Large Language Models, a Survey](https://arxiv.org/abs/2503.23037) (`agentic_llm_survey_2025`)
- [Explainability and Interpretability of Multilingual Large Language Models](https://aclanthology.org/2025.emnlp-main.1033/) (`resck_multilingual_xai_llm_2025`)
- [Explainable and Interpretable Multimodal Large Language Models](https://arxiv.org/abs/2412.02104) (`dang_mllm_xai_survey_2024`)
- [Large Vision-Language Model Alignment and Misalignment](https://aclanthology.org/2025.findings-emnlp.90/) (`shu_lvlm_alignment_xai_2025`)

## Rationales and Natural-Language Explanation

- [Are Self-Explanations from Large Language Models Faithful?](https://aclanthology.org/2024.findings-acl.19/) (`self_explanations_faithful_2024`)
- [Language Models Don't Always Say What They Think](https://arxiv.org/abs/2305.04388) (`cot_unfaithful_2023`)
- [On Measuring Faithfulness or Self-Consistency of Natural Language Explanations](https://aclanthology.org/2024.acl-long.329/) (`measuring_faithfulness_nle_2024`)
- [Faithfulness Tests for Natural Language Explanations](https://arxiv.org/abs/2305.18029) (`faithfulness_tests_nle_2023`)
- [The Probabilities Also Matter](https://aclanthology.org/2024.acl-short.49/) (`probabilities_matter_2024`)
- [Verbosity Tradeoffs and the Impact of Scale on the Faithfulness of LLM Self-Explanations](https://arxiv.org/abs/2503.13445) (`verbosity_tradeoffs_2025`)
- [Towards Faithful Natural Language Explanations](https://aclanthology.org/2025.emnlp-main.529/) (`faithful_nle_activation_patching_2025`)
- [Explaining Black Box Text Modules in Natural Language with Language Models](https://arxiv.org/abs/2305.09863) (`nl_black_box_text_modules_2023`)

## Evaluation Protocols

- [FaithLM](https://aclanthology.org/2026.eacl-long.177/) (`faithlm_2026`)
- [CogniBench](https://aclanthology.org/2025.acl-long.1046/) (`cognibench_2025`)
- [Attention Consistency for LLMs Explanation](https://aclanthology.org/2025.findings-emnlp.91/) (`attention_consistency_2025`)
- [Understanding Faithfulness and Reasoning of Large Language Models on Plain Biomedical Summaries](https://aclanthology.org/2024.findings-emnlp.578/) (`faithfulness_biomedical_2024`)
- [Towards Best Practices of Activation Patching in Language Models](https://arxiv.org/abs/2309.16042) (`activation_patching_best_practices_2024`)
- [Have Faith in Faithfulness](https://arxiv.org/abs/2403.17806) (`faith_in_faithfulness_2024`)

## Probing Representation and Attribution

- [A Structural Probe for Finding Syntax in Word Representations](https://aclanthology.org/N19-1419/) (`structural_probe_2019`)
- [Representation Engineering](https://arxiv.org/abs/2310.01405) (`representation_engineering_2023`)
- [Language Models Represent Space and Time](https://arxiv.org/abs/2310.02207) (`lm_space_time_2023`)
- [LLMs Know More Than They Show](https://arxiv.org/abs/2410.02707) (`llms_know_more_2024`)
- [Neurons in Large Language Models](https://arxiv.org/abs/2309.04827) (`neurons_llm_2023`)
- [JoPA: Explaining Large Language Model's Generation via Joint Prompt Attribution](https://aclanthology.org/2025.acl-long.1074/) (`jopa_2025`)
- [Analyzing Chain-of-Thought Prompting via Gradient-based Feature Attributions](https://arxiv.org/abs/2307.13339) (`cot_feature_attributions_2023`)

## Mechanistic and Intrinsic Interpretability

- [Interpretability in the Wild](https://arxiv.org/abs/2211.00593) (`interpretability_wild_2022`)
- [Towards Automated Circuit Discovery](https://arxiv.org/abs/2304.14997) (`automated_circuit_discovery_2023`)
- [Does Circuit Analysis Interpretability Scale?](https://arxiv.org/abs/2307.09458) (`circuit_analysis_scale_2023`)
- [Successor Heads](https://arxiv.org/abs/2312.09230) (`successor_heads_2023`)
- [Sparse Autoencoders Find Highly Interpretable Features in Language Models](https://arxiv.org/abs/2309.08600) (`sparse_autoencoders_2023`)
- [Sparse Feature Circuits](https://arxiv.org/abs/2403.19647) (`sparse_feature_circuits_2024`)
- [Weight-Sparse Transformers Have Interpretable Circuits](https://arxiv.org/abs/2511.13653) (`weight_sparse_circuits_2025`)
- [ProSparse](https://aclanthology.org/2025.coling-main.180/) (`prosparse_2025`)
- [AtP*: An Efficient and Scalable Method for Localizing LLM Behaviour to Components](https://arxiv.org/abs/2403.00745) (`atp_star_2024`)

## Data Memory Retrieval and Editing

- [Locating and Editing Factual Associations in GPT](https://arxiv.org/abs/2202.05262) (`rome_2022`)
- [DATE-LM](https://arxiv.org/abs/2507.09424) (`date_lm_2025`)
- [Mechanistic Data Attribution](https://arxiv.org/abs/2601.21996) (`mechanistic_data_attribution_2026`)
- [Improving Contextual Faithfulness of Large Language Models via Retrieval Heads-Induced Optimization](https://aclanthology.org/2025.acl-long.826/) (`improving_contextual_faithfulness_2025`)
- [Attributing Response to Context in RAG](https://arxiv.org/abs/2505.16415) (`context_attribution_rag_2025`)
- [KGRAG-Ex](https://arxiv.org/abs/2507.08443) (`kgrag_ex_2025`)
- [Precision Knowledge Editing](https://arxiv.org/abs/2410.03772) (`precision_knowledge_editing_2024`)
- [Detecting Edit Failures in Large Language Models](https://aclanthology.org/2023.findings-acl.733/) (`detecting_edit_failures_2023`)
- [Understanding and Mitigating Gender Bias in LLMs via Interpretable Neuron Editing](https://arxiv.org/abs/2501.14457) (`gender_bias_neuron_editing_2025`)

## Agentic and System-Level Transparency

- [Interpreting Agentic Systems](https://arxiv.org/abs/2601.17168) (`agentic_systems_2026`)
- [Because We Have LLMs, We Can and Should Pursue Agentic Interpretability](https://arxiv.org/abs/2506.12152) (`because_llms_agentic_interpretability_2025`)
- [Traceability and Accountability in Role-Specialized Multi-Agent LLM Pipelines](https://arxiv.org/abs/2510.07614) (`traceability_multiagent_2025`)
- [MCP-Bench](https://arxiv.org/abs/2508.20453) (`mcpbench_2025`)
- [MultiAgentBench](https://arxiv.org/abs/2503.01935) (`multiagentbench_2025`)
- [TheAgentCompany](https://arxiv.org/abs/2412.14161) (`theagentcompany_2024`)
- [Tau-Bench](https://arxiv.org/abs/2406.12045) (`tau_bench_2024`)
- [R-Judge](https://arxiv.org/abs/2401.10019) (`r_judge_2024`)
- [AgentSHAP](https://arxiv.org/abs/2512.12597) (`agentshap_2025`)
- [Evaluating Very Long-Term Conversational Memory of LLM Agents](https://arxiv.org/abs/2402.17753) (`very_long_term_memory_agents_2024`)

## Human-Centered and Governance-Oriented Explainability

- [Usable XAI](https://arxiv.org/abs/2403.08946) (`usable_xai_2024`)
- [XAI for All](https://arxiv.org/abs/2401.13110) (`xai_for_all_2024`)
- [Mechanistic Interpretability for AI Safety](https://arxiv.org/abs/2404.14082) (`mechanistic_safety_review_2024`)
- [TRiSM for Agentic AI](https://arxiv.org/abs/2506.04133) (`trism_agentic_ai_2025`)

## Review Methodology

- [PRISMA 2020 Statement](https://doi.org/10.1136/bmj.n71) (`prisma_2020_2021`)
- [Performing Systematic Literature Reviews in Software Engineering](https://doi.org/10.1145/1134285.1134500) (`systematic_reviews_se_2006`)
- [Systematic Literature Reviews in Software Engineering](https://doi.org/10.1016/j.infsof.2013.02.002) (`slr_software_engineering_2013`)
- [Analyzing the Past to Prepare for the Future](https://doi.org/10.2307/4132319) (`writing_literature_review_2002`)

## Data Files

| File | Purpose |
| --- | --- |
| [`data/papers.csv`](data/papers.csv) | Curated evidence-layer papers, grouped by layer, category, evidence status, and manuscript role. |
| [`data/overlap_surveys.csv`](data/overlap_surveys.csv) | Nearby surveys and why they do not subsume this claim-evidence framing. |

The CSV is intentionally small and plain. It can be read directly with spreadsheet software, pandas, DuckDB, or any standard CSV parser.

## Maintenance Checks

Run the lightweight catalog validator before sending a pull request or publishing a larger update:

```bash
python3 scripts/validate_catalog.py
```

The validator checks duplicate keys, required columns, year format, evidence status labels, README coverage, and README keys that are not present in the CSV.

## Citation Policy

The list distinguishes claim-supporting evidence from expansion candidates. Candidate papers are not added unless they are manually screened or clearly labeled as context-only boundary items.

If you use this list, please cite the original papers most relevant to your own work. A manuscript-level citation will be added after the associated survey is public.

## Contributing

Contributions should preserve the claim-evidence discipline of the list. See [`CONTRIBUTING.md`](CONTRIBUTING.md).
