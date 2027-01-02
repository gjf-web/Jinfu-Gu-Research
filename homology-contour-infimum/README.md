# The homology infimum for contour deformations

`paper.pdf` is the typeset 25-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and four vector TikZ figures. `citation.bib` contains the five verified references. No external figure files, network access, or shell escape are needed.

## Scope

- **Theorem 1 (Universal homology infimum, `n >= 2`):** for any single-valued holomorphic top form `omega` on a connected Liouville complex manifold of complex dimension `n >= 2` and any absolutely integrable, properly embedded oriented middle-dimensional cycle `C_0`, `inf_{M in [C_0]} int_M |omega| = |int_{C_0} omega|`, using smooth proper embeddings (ends may stay fixed; topology need not).
- **Refutation of Lawrence & Yamauchi (PRD 110, 014508, 2024; arXiv:2311.13002v2) §VII:** real two-frame witness with complex-tangent degeneration disproves exterior-product domination; rational certificate at `beta = 12i/5` separates product bound `(1/16)^N` from unrestricted infimum `|2 pi I_0(beta)|^N` for `N >= 2`.
- **Complementary results:** sharp `n = 1` Gaussian counterexample, quantitative Harnack/Jensen phase-interpolation bound, exact rotor-ring zero localization (Theorem 2), and positive analytic graph plus polynomial-bit evaluator and coupling sampler for the tilted quartic double well despite a strict thimble gap (Theorem 3).
- **Boundary:** non-constructive; gives no genus/multiplicity bound, fixed-topology optimality, or general `n >= 2` sampling algorithm.

## Rebuild

```sh
TZ=UTC SOURCE_DATE_EPOCH=1767225600 pdflatex -interaction=nonstopmode main.tex
TZ=UTC SOURCE_DATE_EPOCH=1767225600 bibtex main
TZ=UTC SOURCE_DATE_EPOCH=1767225600 pdflatex -interaction=nonstopmode main.tex
TZ=UTC SOURCE_DATE_EPOCH=1767225600 pdflatex -interaction=nonstopmode main.tex
```

Two independent clean builds produce byte-identical `paper.pdf`.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with:

```text
TOTAL: 308 distinct checks; 79 explicit mutants rejected
PASS
```

## Integrity

`SHA256SUMS` covers `main.tex`, `citation.bib`, `paper.pdf`, `checks.zip`, `README.md`, `index.html`, and `record.json`.
