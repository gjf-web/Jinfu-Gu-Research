# Remote quantum hitting on explicit cubic expanders

`paper.pdf` is the typeset 42-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and four vector TikZ figures. `citation.bib` contains the 8 live-verified references.

## Scope

- **Main theorem (Theorem A):** explicit deterministic, strictly growing, unweighted simple undirected cubic graphs (even `n >= 320`, `N = 2^{Theta(n)}`, `O(n^2)`-bit-op local row oracle) with two-sided normalized spectral gap `Delta_abs >= 1/640000` (and a degree-8 variant with `Delta_abs >= 1/400`), `O(n)` uncolored exit-oracle-free quantum identification (prob `>= 2/3`), linear-time unmarked CTQW/DTQW hitting (prob `>= 1/576`), and `Omega(q^{n/640})` classical query lower bound under uniform vertex relabeling (even given the abstract graph, `s`, `t`, entrance zone `C_s`, and exit tests).
- **Companion results:** `o(1)` linear-window peak separation on the matched unregulated quartic twin `N` (Theorem B), bounded-multiplicity vertex-transitive `(VT)` and Fejer window `(W)` barriers, `SL_2`/`q=2` Cayley tests, `B1`/`B2`/BBBV/PST/`G box K_3` transfer, and a self-contained elementary Kloosterman-refinement proof of integral quaternion equidistribution (Appendix A).
- **Boundary:** canonical non-normal Cayley graphs, general vertex-transitive and Ramanujan expanders with unbounded multiplicities, a universal spectral-gap-only query lower-bound method, and optimal constants/exponents remain open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`387` checks including `36` hostile mutants rejected, ~9.3s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
