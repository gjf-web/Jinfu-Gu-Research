# Premodular classification of regular mixed-state topological order

`paper.pdf` is the typeset 44-page A4 monograph. `main.tex` contains the complete text, proofs, appendices, and four vector TikZ figures. `citation.bib` lists key live-verified references (full 32-entry bibliography in `main.tex`).

## Scope

- **Theorem 1.2 & Eq. (17L):** exact three-way iff classification of regular non-chiral unitary Drinfeld-center fixed points `tau_SN(M; W)` on the unmarked plane, separating ordinary preparation (`K -> W`), whole-layer recovery (`core_br(W) ~= core_br(K)`), and exact bounded-range independent-gate recovery (`W ~= K`).
- **Four reusable proof pillars:** weighted commuting path-reset heat bath (`Thm. 3.1`), two-route snake-compactness functor extraction (`Thm. 4.1`), unweighted four-port CP sewing + real-Gram CPTP disk replacements (`Lem. 5.2`, `Eq. 13a`), and spiral-seam annular character-table transfer (`Eq. 17a`).
- **Concrete witnesses:** explicit trivalent `D4:200` vs `Q8:2` wall matrices (306/640 nonzero defect tables, zero mismatches across 41,943,040 cut-edge phase checks) and a 2D qutrit-Bell example with `0 < xi_M < inf` defeating rotated Petz at every finite width.
- **Explicit open boundaries:** non-chiral exact fixed points only; chiral phases, SETs, approximate independent recovery, and fixed-point reduction for arbitrary finite-Markov-length states are not assumed or proved. Not formalized in Lean 4.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`183` named counterchecks: `30` sanity + `153` sharp, ~10.8s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
