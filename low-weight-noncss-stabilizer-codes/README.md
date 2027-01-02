# Low-weight stabilizer codes beyond the CSS setting

*Degree barriers, a weight-five rate bound and exact cyclic distances*

`paper.pdf` is the 32-page A4 monograph. `main.tex` contains the text, proofs and all four vector TikZ figures. `citation.bib` is the BibTeX database. The standalone `verify.py` runs all exact finite checks with standard-library integer and rational arithmetic. `SHA256SUMS` covers these four files and this README.

## Reading guide

- **Sections 1–3:** comparison with prior work, notation, the degree-three barrier (A1), graph cleaning (A2–A3), the common-support bound (5) and simultaneous private elimination (A4).
- **Section 4:** A5, including the degree-four bound without a restriction on the density of `(2,1,1)` sites and the explicit estimate for `q` higher-degree sites.
- **Sections 5–6:** the shadow bound (11) for comparison and the mixed-table lifting condition (12).
- **Section 7:** C2, including a hand check of the column budgets and the limiting rate ceiling `3/11` at weight five. Limiting rate here requires diverging distance, not positive relative distance.
- **Sections 8–10:** translation quotients, exact cyclic physical distance (B), finite examples and open questions.

The comparison table attributes the concurrent bounds to Cao, Yu and Li (`hexagon:2612.11956v1`, 30 December 2026, unrefereed preprint). `2612.29199v2` is cited by identifier only. No external preprint or computation is required for the upper-bound proofs.

## Build offline

Run in this directory with a local TeX installation including pdfLaTeX, BibTeX, `newpxtext`, `newpxmath`, `microtype` and TikZ. No figure files, downloads, Python step or shell-escape option are needed. The reference build used TeX Live 2025, pdfTeX 1.40.27 and the `unsrt` BibTeX style.

```sh
set -e
build() {
  rm -f paper.aux paper.toc paper.bbl paper.blg paper.log paper.out
  pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
  bibtex paper
  pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
  pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
}
build
```

The initial pass collects labels and citations. Check the **final** `paper.log` and `paper.blg`. The reference build had no errors, warnings, undefined references or citations, or overfull or underfull boxes. The PDF contains no raster images or ASCIIHex streams.

To repeat the clean build and compare bytes in the same shell:

```sh
cp paper.pdf paper.first.pdf
build
cmp paper.first.pdf paper.pdf
rm -f paper.first.pdf
```

The source omits PDF dates and the variable trailer ID. Two clean builds and a further pdfLaTeX pass produced identical PDF bytes on the reference installation. Other TeX, font or package versions can change the bytes. After inspecting the logs, remove the build products with `rm -f paper.aux paper.toc paper.bbl paper.blg paper.log paper.out`.

## Check the finite computations

Use Python 3.10 or newer (tested with CPython 3.13.7). The verifier uses only the standard library, with no data files, randomness, network access or solver.

```sh
python3 -B verify.py
```

Expected last two lines:

```text
checks: 23663
PASS
```

The checks include Pauli and rank operations, logical lifts, graph partitions, local four-slot patterns, grouped representations, weight-five partner counts, shadow transforms and exact cyclic distances. The 361 cyclic parameter pairs give counts `37, 132, 42, 118, 10, 22` for distances `2, 3, 4, 5, 6, 7`. Both normalized maxima are `49/25`. Counts refer to parameter pairs, not equivalence classes. These are finite checks, not a substitute for the proofs.

## Integrity

```sh
shasum -a 256 -c SHA256SUMS
```

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
