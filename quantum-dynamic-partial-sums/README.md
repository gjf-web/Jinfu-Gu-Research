# Optimal Lower Bounds for Dynamic Partial Sums in Quantum Memory

`paper.pdf` is the typeset 17-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and four vector TikZ figures. `citation.bib` contains the eight verified references. No external figure files, network access, or shell escape are needed.

## Scope

- **Theorems T and T^+:** unconditional optimal lower bound `t_u + t_q = Omega(log N)` (and `max{t_u, t_q} = Omega(log N)`) for dynamic `w`-bit `Z_{2^w}` partial sums in the full entangled, controlled-swap quantum cell-probe model with `S = poly(N)` cells of `w = Theta(log N)` qubits, amortized cost, marginal error `1/3`, no query-restoration assumption, and exponential error amplification below threshold.
- **Propositions Z, U, C1–C3:** zero-probe exclusion, matching linear-space reversible binary/packed-tree upper bounds, single-probe pure-state barrier, mixed-state one-step counterexample, and an exact two-phase-cell Bell gadget.
- **Open boundary:** one-bit `F_2` dynamic prefix parity (`Theta(log N / log log N)`) and dynamic Multiphase/OMv lower bounds remain open; Section 14 isolates the exact `O(m + K)` versus `K`-bit budget obstruction in Eq. (6).

## Rebuild

```sh
TZ=UTC SOURCE_DATE_EPOCH=1767225600 pdflatex -interaction=nonstopmode -jobname=paper main.tex
TZ=UTC SOURCE_DATE_EPOCH=1767225600 bibtex paper
TZ=UTC SOURCE_DATE_EPOCH=1767225600 pdflatex -interaction=nonstopmode -jobname=paper main.tex
TZ=UTC SOURCE_DATE_EPOCH=1767225600 pdflatex -interaction=nonstopmode -jobname=paper main.tex
```

Two independent clean builds produce byte-identical `paper.pdf`.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -B verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with:

```text
111 checks; 23 mutant rejections
PASS
```

## Integrity

`SHA256SUMS` covers `main.tex`, `citation.bib`, `paper.pdf`, `checks.zip`, `README.md`, `index.html`, and `record.json`.
