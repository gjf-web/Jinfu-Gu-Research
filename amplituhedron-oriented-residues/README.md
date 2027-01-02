# Oriented residues and finite cut data for loop amplituhedra

`paper.pdf` is the typeset 40-page A4 monograph. `main.tex` contains the complete text, proofs, and figures. `citation.bib` lists the verified bibliography.

## Scope

- Constructs canonical forms directly via oriented residues (signed multiplicity differences across ordered normals).
- Establishes four-point three-loop uniqueness from opposite-edge cuts via positive charts and a `570 x 36` compressed simple-normal-crossing corner matrix.
- Proves four-point four-loop opposite-edge cuts miss seven directions even under dihedral symmetry, loop symmetry, and divisorial logarithmicity, supplying seven explicit rational forms and two nonsingular restriction matrices.
- Open boundary: all-loop cut completeness and general higher-point classifications remain open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, offline). Expected output ends with `PASS` (`18,602` checks, `128` mutants rejected).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
