# Research Lineage — Three Projects, One Methodological Commitment

**Date:** 14 December 2026
**Status:** Descriptive document — not a commitment to future work

---

## 1. Purpose

This document records the methodological lineage between three research projects:

1. **CryptoDiversity** (v0.1.0 → v0.8.0, complete)
2. **Resilience Dynamics** (v0.2, published)
3. **Quantum-AI Convergence** (v1.0, manuscript complete)

The three projects share a methodological commitment, not a unified scope.

---

## 2. The Shared Methodological Commitment

All three projects share four commitments:

| Commitment | Description |
|---|---|
| **Structured measurement** | Each project defines explicit measurement dimensions rather than relying on generic "maturity" or "capability" scores. |
| **Evidentiary classification** | Each project distinguishes source types (peer-reviewed, regulatory, vendor, market report) and verification status (independent / not independent). |
| **Bounded negative claims** | Negative claims are stated as "no documented instance was located within the scope of review" — not as "X does not exist." |
| **Explicit separation of Evidence / Hypothesis / Inference / Agenda** | Statements are not combined within a single sentence across these categories. |

---

## 3. Project-by-Project Evolution

### 3.1 CryptoDiversity (v0.1.0 → v0.8.0)

**Research question:** How concentrated are cryptographic assumptions across a software stack, and what is the resulting dependency risk?

**What it contributed:**
- Measurement framework: HHI, Impact, Exposure, ImplImpact.
- Dependency-aware analysis; temporal correlation; migration scheduling (v0.8.0).
- Test suite: 571 tests, 86% statement coverage.

**Scope boundary:** Cryptographic assumptions in software stacks. Not industries, markets, or commercial maturity.

**What it does not provide to later projects:** Data, claims, or specific findings. The methodological pattern is the only inheritance.

**Status:** Complete. No v0.9.0 is planned.

---

### 3.2 Resilience Dynamics (v0.2)

**Research question:** How do functional capabilities degrade and recover under function-level dependency failure?

**What it contributed:**
- Functional capability and recovery dynamics modelling.
- Pre-experiment specification (v0.2).
- An internal v0.1 was reviewed and rejected before deposit; corrections in Appendix B.

**Scope boundary:** Functional capabilities under dependency failure. Not industrial architecture or market dynamics.

**What it does not provide to later projects:** Data or claims. The functional-dependency lens informs Axis 1 of the six-axis framework, but does not supply data.

**Status:** Published (v0.2).

---

### 3.3 Quantum-AI Convergence (v1.0)

**Research question:** What does a structured, evidence-disciplined analysis of the industrial architecture of the LLM and quantum computing layers reveal about their respective commercial structures, and what can and cannot be inferred about their relationship?

**What it contributes:**
- Six-axis comparative framework.
- Evidentiary classification: A/B/C/M source type + D verification status.
- Bounded negative claims (7 in the manuscript).
- Structural (not technological) comparative synthesis.

**Scope boundary:** Industrial architecture of two technology layers. Not cryptographic assumptions or functional recovery.

**What it does not inherit:** No data, claims, or findings from predecessor projects.

**Status:** Manuscript complete (v1.0). DOI reserved: 10.5281/zenodo.25184826.

---

## 4. Continuity and Difference

| Dimension | CryptoDiversity | Resilience Dynamics | Quantum-AI Convergence |
|---|---|---|---|
| **Domain** | Cryptographic assumptions | Functional capability under failure | Industrial architecture of technology layers |
| **Unit of analysis** | Software stack | Function-level dependency | Industry layer |
| **Method** | Structured measurement | Pre-experiment specification | Six-axis comparative framework |
| **Data inheritance** | — | None | None |
| **Claim inheritance** | — | None | None |
| **Methodological inheritance** | — | Yes | Yes |

---

## 5. Open Questions

The following questions are **independent research opportunities**, not commitments.

### From CryptoDiversity (9 questions)
Real institutional data; dependency discovery; probabilities on dependencies; partial implementation failure; dynamic budget; graded margin; multi-resource parallelism; deadline-constrained scheduling; scaling beyond N=18.

### From Quantum-AI Convergence (9 questions — OQ-01 to OQ-09)
Recorded in `metadata.yml` under `open_questions`.

---

## 6. Limits of the Relationship

The three projects are related **only** by:
- **Methodological lineage** — the four commitments in Section 2.
- **Domain adjacency** — each addresses a different dimension of technology risk or architecture.

They are **not** related by:
- Data inheritance
- Claim inheritance
- Shared pre-registration
- Unified research question

**This document describes lineage, not unity.**

---

## 7. Future Work

Any future extension would require:
- An independent research question.
- An independent scope.
- Its own pre-registration where applicable.
- Its own evidence base.
- Its own DOI.

**No specific version, timeline, or release schedule is committed.**

---

## 8. Identifiers

| Project | DOI | Status |
|---|---|---|
| CryptoDiversity (all versions) | 10.5281/zenodo.25034664 | Complete |
| CryptoDiversity v0.8.0 | 10.5281/zenodo.25122296 | Complete |
| Resilience Dynamics v0.2 | 10.5281/zenodo.25125811 | Published |
| Quantum-AI Convergence v1.0 | 10.5281/zenodo.25184826 | Reserved |

---

**End of LINEAGE.md**

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
