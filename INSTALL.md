# Installation Guide

**Industrial Architecture of Two Emerging Technology Layers: A Six-Axis Comparative Framework for LLM and Quantum Computing Industries**

Version: 1.0 (Full Manuscript)
DOI (reserved): 10.5281/zenodo.25184826

---

## Requirements

- A Markdown editor or viewer (e.g., VS Code, Typora, Obsidian, or any text editor)
- (Optional) A LaTeX distribution for PDF conversion (e.g., TeX Live, MiKTeX)
- (Optional) `pandoc` for Markdown → PDF conversion

---

## Reading the manuscript

No installation required:

```bash
git clone https://github.com/gitdeeper16/QuantumAIConvergence.git
cd QuantumAIConvergence
cat paper/industrial_architecture_llm_quantum_v1.0.md
```

Or open it in your Markdown editor.

---

(Optional) Convert to PDF

```bash
pandoc paper/industrial_architecture_llm_quantum_v1.0.md -o paper/manuscript.pdf \
  --pdf-engine=xelatex \
  --resource-path=.:figures
```

---

(Optional) Verify figures

```bash
ls -la figures/
```

Expected: 9 PNG files (fig01–fig09).

---

What this repository does NOT require

· No Python packages need to be installed.
· No Docker containers need to be built.
· No database or server needs to be set up.
· No .env file needs to be created.

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
