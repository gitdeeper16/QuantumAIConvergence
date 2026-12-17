<div align="center">

# Quantum-AI Convergence

### Industrial Architecture of Two Emerging Technology Layers

*A Six-Axis Comparative Framework for LLM and Quantum Computing Industries*

*Comparing two emerging technology layers through structured evidence — not through assumed convergence.*

[![Version](https://img.shields.io/badge/Version-1.0%20Full%20Manuscript-orange)](logs/CHANGELOG.md)
[![Status](https://img.shields.io/badge/Status-manuscript%20complete-brightgreen)](paper/README.md)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25184826-orange)](https://doi.org/10.5281/zenodo.25184826)
[![Figshare](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35314810-blue)](https://doi.org/10.6084/m9.figshare.35314810)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Figures](https://img.shields.io/badge/figures-9-blue)](#figures)
[![Sections](https://img.shields.io/badge/sections-9-blueviolet)](#manuscript)
[![References](https://img.shields.io/badge/references-20-blue)](#citation)
[![Lines](https://img.shields.io/badge/manuscript-759%20lines-blue)](#manuscript)

</div>

---

> [!IMPORTANT]
> **Status (v1.0, full manuscript).** This manuscript applies a six-axis comparative framework to two emerging technology layers — large language models (LLMs) and quantum computing. It develops and uses a two-dimension evidentiary classification (source type A/B/C/M; verification status D/—) and a discipline for bounded negative claims. **Nine figures**, **nine sections**, **twenty references** with DOIs, and a **Claim Registry excerpt** (Appendix A) are included.
>
> **What does not exist yet:** real institutional data, empirical interviews with practitioners, empirical testing of hypotheses H1–H5, generalisation of the six-axis framework to other technology layers, and independent verification of the D-Wave annealing deployments cited in Section 4.3. These are open research opportunities, not commitments.
>
> **Scope:** all conclusions apply to the sources reviewed within the evidence cut-off (14 December 2026) and do not generalise beyond them. See Section 8 (Limitations) in the manuscript.

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Version history](#version-history)
- [Six-axis framework](#six-axis-framework)
- [Evidentiary classification](#evidentiary-classification)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Key findings](#key-findings)
- [Figures](#figures)
- [Methodological choices](#methodological-choices)
- [Open questions](#open-questions)
- [Manuscript](#manuscript)
- [Repository structure](#repository-structure)
- [What this manuscript does not claim](#what-this-manuscript-does-not-claim)
- [Limitations](#limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**Quantum-AI Convergence** studies the *industrial architecture* of two emerging technology layers — large language models (LLMs) and quantum computing — and asks what a structured, evidence-disciplined analysis can and cannot establish about their relationship.

It answers one precise question:

> What does a structured, evidence-disciplined analysis of the industrial architecture of the LLM and quantum computing layers reveal about their respective commercial structures, and what can and cannot be inferred about their relationship?

The framework separates **six analytical axes** that are usually conflated:

- **Actors and market structure:** who operates in the layer, and where value-capture and dependency sit.
- **Value model and revenue sources:** revenue disaggregated by customer type and actor position.
- **Commercial maturity:** assessed through four separable indicators, not a composite score.
- **Principal constraints:** a set of interrelated constraints, not a single "principal" bottleneck.
- **Marketing claims vs. verifiable reality:** specific claims or discourse patterns, paired with the documented reality.
- **Actual customer:** classified by the nature of the purchase (production vs. proof of concept).

It uses a **two-dimension evidentiary classification** that separates *source type* (A: peer-reviewed; B: regulatory filing; C: company announcement; M: market report) from *verification status* (D: independent verification; —: not independently verified).

## Central question

> What does a structured, evidence-disciplined analysis of the industrial architecture of the LLM and quantum computing layers reveal about their respective commercial structures, and what can and cannot be inferred about their relationship?

**Core contribution:** *A six-axis comparative framework with a two-dimension evidentiary classification and a discipline for bounded negative claims.*

- A generic industry analysis asks: *how mature is this industry?*
- **Quantum-AI Convergence** asks: *how mature is this industry, on which axis, on what evidence, and with what bounded negative claim when no evidence is located?*

## Version history

| Version | Adds | Status | DOI |
|---|---|---|---|
| **v1.0 (full)** | Full manuscript: Sections 1–9, References, Appendix A, 9 figures, metadata | **Current** | [10.5281/zenodo.25184826](https://doi.org/10.5281/zenodo.25184826) (reserved) |

## Six-axis framework

The **six-axis framework** is applied independently to each industrial layer before any comparative claim is made.

| Axis | What it describes | Application rule |
|---|---|---|
| **1. Actors and market structure** | Actor layers, value-capture points, dependency relationships | Actors assigned by function in the value chain, not by size |
| **2. Value model and revenue sources** | Revenue disaggregated by customer type and actor position | Revenue not aggregated across actor levels |
| **3. Commercial maturity** | Four separable indicators (paying customers; production deployments; revenue diversification; stable unit economics) | Each indicator reported separately; no composite score |
| **4. Principal constraints** | A set of interrelated constraints | A single "principal" bottleneck identified only when sources converge |
| **5. Marketing claims vs. verifiable reality** | Specific claims or discourse patterns, paired with documented reality | Claims attributed or reclassified as discourse patterns |
| **6. Actual customer** | Customers classified by nature of purchase (production vs. PoC) | Classification requires documentary evidence in both directions |

## Evidentiary classification

**Source type (origin of the source):**

| Code | Source type | What it can establish |
|---|---|---|
| **A** | Peer-reviewed scientific publication | A specific experimental or theoretical result, within the stated conditions |
| **B** | Regulatory filing or formal corporate disclosure | The existence of a reported revenue, contract, or disclosed activity |
| **C** | Company announcement or vendor-reported case | A claim made by the company; not independent verification |
| **M** | Market, industry, or policy report | An estimate or analysis; not experimental evidence of technical performance |

**Verification status (independence of verification):**

| Status | Meaning |
|---|---|
| **D** | Independent verification — a party independent of the claim-maker has directly verified the specific claim |
| **—** | Not independently verified — no independent verification located within the scope of review |

**Rules:**

- A category-M report cannot be cited as experimental evidence of technical performance.
- A category-C announcement cannot be cited as independent verification unless marked **C + D**, with the verifying party named.
- A category-B filing establishes that a revenue or contract was reported; it does not establish that the underlying claim is accurate.
- A category-A paper establishes a result within its stated conditions; independent replication is a separate status (D).
- The presence of an independent source does not mean all aspects of the claim have been verified. D status applies to the specific claim verified.

## Scope

**In scope**

- Two industrial layers: LLM and quantum computing.
- Six analytical axes applied independently to each layer.
- Two-dimension evidentiary classification (A/B/C/M + D/—).
- Bounded negative claims where no source is located.
- Structural (not technological) comparative synthesis.
- Nine figures, twenty primary references with DOIs, Claim Registry excerpt.

**Out of scope**

- Empirical interviews with practitioners.
- Longitudinal quantitative analysis of deployment indicators.
- Empirical testing of hypotheses H1–H5.
- Generalisation of the six-axis framework to other technology layers.
- Independent verification of the D-Wave annealing deployments cited in Section 4.3.

**Deferred to future work**

- Empirical extension (OQ-01).
- Longitudinal quantitative analysis (OQ-02).
- Empirical testing of hypotheses H1–H5 (OQ-03).
- Generalisation of the framework (OQ-04).
- Additional quantum annealing production cases (OQ-05).

## What is measured vs. what is claimed

**Documented in v1.0**

- LLM industry: three actor levels, six dimensions of value control and dependency, four revenue sources, three interrelated constraints, three customer types (Sections 3.1–3.6).
- Quantum computing industry: five hardware modalities, six-level vertical stack, four maturity levels (two achieved or partially achieved; two not achieved), three D-Wave annealing cases (Pattison — B; Ford Otosan — C; BASF — PoC, C), four customer types (Sections 4.1–4.6).
- Comparative synthesis: six structural similarities, three structural differences, three strategic inferences (Sections 5.1–5.2, 6.5).
- Nine figures (fig01–fig09), each referenced in its appropriate section.
- Twenty primary references with DOIs (References).
- Claim Registry excerpt (Appendix A).

**Analytical (computed, not measured)**

- Comparative synthesis (Section 5) — structural, not technological.
- Strategic inferences (Section 6.5) — inferences, not findings of sources.
- Maturity profiles (Section 3.3 for LLM; Section 4.3 for quantum) — profiles across indicators, not composite scores.

**Not claimed**

- That the two layers are converging.
- That a middleware layer is necessary or feasible.
- That quantum computing is commercially mature or commercially immature in any absolute sense.
- That either industry's marketing claims are, in general, accurate or inaccurate.
- That the six-axis framework is the only or best framework for analysing emerging technology industries.
- That any specific trajectory is "good" or "bad" in a deployed system.
- That the hypotheses H1–H5 have been tested empirically.
- That the D-Wave annealing deployments have been independently verified (D status not established).

## Key findings

Across the six axes:

| Axis | LLM layer | Quantum computing layer |
|---|---|---|
| **1. Actors** | 3 actor levels; 6 dimensions of value control and dependency | 5 hardware modalities; 6-level vertical stack |
| **2. Value model** | Revenue across commercial segments (B + C) | Revenue dominated by government/research (C + M); commercial production limited to annealing |
| **3. Maturity** | 4 indicators: 3 documented, 1 open | 4 levels: 2 achieved or partially achieved, 2 not achieved |
| **4. Constraints** | Operational and commercial (reliability; integration; inference economics) | Technical and prerequisite (error correction; execution cost; fabrication; cryogenic packaging; talent) |
| **5. Marketing gap** | Scope of capability (what the model can do vs. reliably does) | Maturity of technology (what it could eventually do vs. currently does) |
| **6. Customer** | Broad commercial base (enterprise, developer, consumer) | Government/research dominated; annealing commercial niche |

### Key observations

| # | Observation | Evidence |
|---|---|---|
| O1 | LLM layer is commercially active with documented production use; stable unit economics at scale remains open | Sections 3.3, 3.4 |
| O2 | Quantum layer is pre-commercial in general-purpose fault-tolerant computing; production use documented only in the annealing domain | Sections 4.3, 4.4 |
| O3 | Structural similarity: capital intensity, dependency concentration, marketing-claims gap | Section 5.2 |
| O4 | Structural difference: constraint nature (operational/commercial vs. technical/prerequisite) and maturity structure (four indicators vs. four levels) | Sections 5.1, 6.4 |
| O5 | Absence of documented, independently verified LLM–quantum integration providing measurable value | Section 5.2, bounded negative claim |
| O6 | D-Wave annealing is a separate case: production use documented, but not generalisable to general-purpose quantum computing | Section 4.3 |

## Figures

All figures are stored in `figures/`. The manuscript contains **9 figures**, referenced via relative paths.

### Figure 1: Six-axis framework

<p align="center">
  <img src="figures/fig01_six_axis_framework.png" alt="Figure 1: Six-axis framework" width="900">
</p>

> **Figure 1.** The six-axis framework applied independently to each industrial layer.

### Figure 2: Evidentiary classification

<p align="center">
  <img src="figures/fig02_evidence_classification.png" alt="Figure 2: Evidentiary classification" width="900">
</p>

> **Figure 2.** Two-dimension evidentiary classification: source type (A/B/C/M) and verification status (D / —).

### Figure 3: LLM industry — three actor levels and six dimensions

<p align="center">
  <img src="figures/fig03_llm_three_levels.png" alt="Figure 3: LLM actor levels and dimensions" width="900">
</p>

> **Figure 3.** LLM industry: three actor levels and six dimensions of value control and dependency.

### Figure 4: LLM industry — three interrelated constraints

<p align="center">
  <img src="figures/fig04_llm_constraints.png" alt="Figure 4: LLM constraints" width="900">
</p>

> **Figure 4.** LLM industry: three interrelated constraints on enterprise deployment.

### Figure 5: Quantum computing — six-level stack and five modalities

<p align="center">
  <img src="figures/fig05_quantum_stack.png" alt="Figure 5: Quantum stack" width="900">
</p>

> **Figure 5.** Quantum computing industry: six-level vertical stack and five hardware modalities.

### Figure 6: Quantum computing — four maturity levels

<p align="center">
  <img src="figures/fig06_quantum_maturity_levels.png" alt="Figure 6: Quantum maturity levels" width="900">
</p>

> **Figure 6.** Quantum computing: four maturity levels reported separately, not collapsed into a composite score.

### Figure 7: D-Wave annealing cases

<p align="center">
  <img src="figures/fig07_dwave_case_separation.png" alt="Figure 7: D-Wave cases" width="900">
</p>

> **Figure 7.** D-Wave annealing cases: separation of production deployment from proof of concept.

### Figure 8: Comparative synthesis

<p align="center">
  <img src="figures/fig08_comparative_matrix.png" alt="Figure 8: Comparative matrix" width="900">
</p>

> **Figure 8.** Comparative synthesis across the six axes.

### Figure 9: Convergence status

<p align="center">
  <img src="figures/fig09_convergence_status.png" alt="Figure 9: Convergence status" width="900">
</p>

> **Figure 9.** Convergence status: hypothesised, not established.

## Methodological choices

**Model**

| Parameter | Value |
|---|---|
| Unit of analysis | Industrial layer (not individual firm) |
| Comparison type | Structural (not technological) |
| Axes | Six, applied independently per layer |
| Evidence classification | Two dimensions: source type (A/B/C/M) + verification status (D/—) |
| Per-claim coding | Yes — each claim coded individually |
| Negative claims | Bounded by scope of review |
| Claim categories | Evidence / Hypothesis / Inference / Research Agenda |

**Evaluation protocol**

| Step | Method |
|---|---|
| Source selection | Publicly accessible; dated and attributed; type-classifiable |
| Evidence cut-off | 14 December 2026 |
| Conflicting sources | Reported, not silently resolved |
| Supersessions | Recorded in the reference entry |
| Comparative synthesis | Structural; axis-by-axis |
| Hypotheses | H1–H5 stated but not tested |
| Reproducibility | 9 figures referenced; 20 references with DOIs; Claim Registry excerpt |

## Open questions

The following are **independent research opportunities**, not commitments.

| ID | Question | Status |
|---|---|---|
| **OQ-01** | Empirical extension: what do practitioners in LLM and quantum industries report about deployment, adoption, and integration? | Open |
| **OQ-02** | Longitudinal quantitative analysis of deployment indicators over time | Open |
| **OQ-03** | Empirical testing of hypotheses H1–H5 | Open |
| **OQ-04** | Generalisation of the six-axis framework to other emerging technology layers | Open |
| **OQ-05** | Additional quantum annealing production cases beyond Pattison, Ford Otosan, BASF | Open |
| **OQ-06** | Quantitative analysis of the six dimensions of value control in the LLM layer | Open |
| **OQ-07** | Role of dependency discovery (automatic vs. declared) in value-chain analysis | Open |
| **OQ-08** | How cross-industry comparisons generalise when layers are at different maturity levels | Open |
| **OQ-09** | Independent verification of the D-Wave annealing deployments | Open |

## Manuscript

A complete manuscript is included in `paper/`:

| File | Description | Size |
|---|---|---|
| `paper/industrial_architecture_llm_quantum_v1.0.md` | Full manuscript (759 lines) | 65 KB |
| `paper/metadata.yml` | Machine-readable metadata (19 sections) | 19 KB |
| `paper/CITATION.cff` | Citation metadata (CFF 1.2.0) | 603 B |
| `paper/README.md` | Manuscript documentation | 1.6 KB |

The manuscript covers:

- Abstract
- 1. Introduction
- 2. Methodology
- 3. LLM Industry Analysis
- 4. Quantum Computing Industry Analysis
- 5. Comparative Synthesis
- 6. Discussion
- 7. Research Agenda
- 8. Limitations
- 9. Conclusion
- References (20 primary sources with DOIs)
- Appendix A — Claim Registry (excerpt)

## Repository structure

```text
Quantum_AI_Convergence/
├── README.md              ← this file
├── AUTHORS.md             ← author and affiliation
├── CONTRIBUTING.md        ← contribution guidelines
├── CODE_OF_CONDUCT.md     ← community standards
├── DEPLOY.md              ← deployment policy
├── INSTALL.md             ← installation guide
├── INVENTORY.md           ← repository inventory
├── LICENSE                ← split license (CC BY 4.0 + MIT)
├── SECURITY.md            ← security policy
├── pyproject.toml         ← package metadata
├── docker-compose.yml     ← empty (manuscript project)
├── .gitignore             ← repo config
├── .gitlab-ci.yml         ← CI verification
├── .pre-commit-config.yaml ← Markdown hooks
├── .readthedocs.yaml      ← ReadTheDocs placeholder
│
├── paper/
│   ├── industrial_architecture_llm_quantum_v1.0.md  ← full manuscript (759 lines)
│   ├── metadata.yml       ← machine-readable metadata (19 sections)
│   ├── CITATION.cff       ← citation metadata (CFF 1.2.0)
│   └── README.md          ← manuscript documentation
│
├── figures/
│   ├── fig01_six_axis_framework.png
│   ├── fig02_evidence_classification.png
│   ├── fig03_llm_three_levels.png
│   ├── fig04_llm_constraints.png
│   ├── fig05_quantum_stack.png
│   ├── fig06_quantum_maturity_levels.png
│   ├── fig07_dwave_case_separation.png
│   ├── fig08_comparative_matrix.png
│   └── fig09_convergence_status.png
│
├── logs/
│   └── CHANGELOG.md       ← version history
│
├── sections/              ← (optional) split section files
├── references/            ← (optional) BibTeX and reference exports
├── drafts/                ← (optional) historical drafts
├── final/                 ← (optional) submission-ready package
└── assets/                ← (optional) auxiliary files
```

What this manuscript does not claim

· ✖ That LLM and quantum computing industries are converging.
· ✖ That a middleware layer is necessary or feasible.
· ✖ That quantum computing is commercially mature, or commercially immature in any absolute sense.
· ✖ That either industry's marketing claims are accurate or inaccurate in general.
· ✖ That the six-axis framework is the only or best framework for analysing emerging technology industries.
· ✖ That the evidence cut-off date (14 December 2026) is a permanent boundary.
· ✖ That the hypotheses H1–H5 are findings.
· ✖ That the bounded negative claims establish absence (they establish that the review did not locate a documented instance within its scope).

Limitations

# Limitation Description
L1 Scope boundary Analysis bounded by evidence cut-off date (14 December 2026)
L2 Evidence limits Some claims rest on category-A sources; others on B, C, M. Strength varies accordingly
L3 Methodology limits An absence of documented evidence does not establish absence of the phenomenon
L4 Comparative limits The comparison is structural, not technological
L5 Quantum layer status Based on industry analysis file at 14 December 2026; bounded by source scope
L6 Search log No complete search log preserved (§8.8)
L7 Hypotheses untested H1–H5 are not tested in this manuscript
L8 Negative claims bounded Bounded negative claims do not establish absence

Citation

If you use this manuscript, please cite it as:

Baladi, S. (2026). Industrial Architecture of Two Emerging Technology Layers: A Six-Axis Comparative Framework for LLM and Quantum Computing Industries (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25184826

<details>
<summary><b>BibTeX</b></summary>

```bibtex
@misc{baladi2026quantumai,
  author    = {Baladi, Samir},
  title     = {Industrial Architecture of Two Emerging Technology Layers: A Six-Axis Comparative Framework for LLM and Quantum Computing Industries},
  year      = {2026},
  version   = {1.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25184826},
  url       = {https://doi.org/10.5281/zenodo.25184826}
}
```

</details>

Author

Samir Baladi — Author and coordinating editor

 
Affiliation Ronin Institute / Rite of Renaissance
Email gitdeeper@gmail.com
ORCID 0009-0003-8903-0029
GitHub gitdeeper16

License

· Documentation and manuscript: CC BY 4.0 (see LICENSE)
· Code (if applicable): MIT

---

<div align="center">

Quantum-AI Convergence v1.0 (Full Manuscript)

Industrial Architecture of Two Emerging Technology Layers

A Six-Axis Comparative Framework for LLM and Quantum Computing Industries

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

DOI: 10.5281/zenodo.25184826 · ORCID: 0009-0003-8903-0029

Manuscript complete. Pending publication.

</div>

---

## Website

Website (primary) https://gitdeeper16.github.io/QuantumAIConvergence/
Website (backup)  https://quantumaiconvergence.netlify.app/

## Mobile reports view

<p align="center">
  <a href="netlify/assets/site-desktop-v1.0.png">
    <img src="netlify/assets/site-preview-v1.0-opt.png" alt="Quantum-AI Convergence v1.0: mobile view" width="320">
  </a>
</p>

<p align="center">
  <em>Quantum-AI Convergence v1.0: manuscript reports on mobile. Select the image to open the full desktop page.</em>
</p>

---
