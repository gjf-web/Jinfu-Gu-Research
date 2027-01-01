# Exact Critical Depth and General Cover-Dilution Obstructions for Regular MaxCut QAOA

Jinfu Gu · Review preprint · 2 January 2027 · `Quantum computing` · OQP A45

**What is the exact critical depth for the regular MaxCut QAOA fixed-angle and free-angle conjectures, and when does a local cycle defeat free reoptimization?**

For general d >= 3 and arbitrary depth p, strict negativity of a local cycle defect on the full tree maximizer set is necessary and sufficient for a uniform free-angle reoptimization failure via connected cover dilution. For simple cubic graphs, the exact critical depth is p_c = 4: p <= 3 holds (with bipartite girth >= 8 equality characterization at p = 3), while at p = 4 zero-binary64 exact-integer interval certification (SHIFT = 55) refutes the fixed-angle benchmark on a 288-vertex graph (gap > 23/300,000,000) and refutes unrestricted reoptimization uniformly across an infinite 9,528h-vertex connected cover family (gap > 2.31e-9).

- [Full PDF](paper.pdf) (`sha256: 9b6a293fcc0005e2cb95315818fe3203d16d34d482ea0ec9b7f45020b655791b`)
- [LaTeX source](main.tex)
- [Exact-integer verification suite (`checks.zip`)](checks.zip) (`sha256: ccbe40930741f26ca7c832a211ea1c62a302b14f453c01283e517d7ab045d711`)
- [Lean 4.19.0 audit (`lean-audit.zip`)](lean/lean-audit.zip) (`6 modules, 64 declarations, AUDIT_DIFF_ZERO_OK, sha256: 012cbbfb751412e6722f828ca456740322eef85d44ff83ff1f7c110ad796c793`)
- [BibTeX](citation.bib) · [Record JSON](record.json)

## Earlier editions consolidated here
- [cubic-octagon](../cubic-octagon/) — *A single octagon defeats two tree benchmarks for cubic MaxCut QAOA* (15 Dec 2026) and companion G_34 note (15 Dec 2026). Preserved permanently with original PDFs, `lean/Octagon.lean`, and version evidence.

*This review preprint has not been externally peer reviewed.*
