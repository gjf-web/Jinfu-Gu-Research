# Restoration Thresholds, Optimal Catalytic Error Curves, and Dense Single-Address Oracle Separations for Quantum Catalytic Logspace

`paper.pdf` is the 35-page A4 monograph. The guide on page 2 links to the main results. Sections 9–10 prove the dense single-address separation; Section 11 treats the separate streaming-interface result. The oracle separations are not claims about unrelativized complexity classes.

## Files

- `main.tex` contains the complete text, proofs, circuit template and four inline vector TikZ figures. No external artwork, data or generated TeX fragments are needed.
- `citation.bib` is the BibTeX database. It includes the four cited records with full verified author lists, titles, and venue/arXiv metadata.
- `verify.py` is the standalone finite-check program. It is not part of the typesetting process.
- `SHA256SUMS` covers these three files, `paper.pdf` and this README.

## Offline build and reproducibility

Run the following in this directory with a full TeX Live installation. The tested toolchain was TeX Live 2025, pdfTeX 1.40.27 and BibTeX 0.99d, with TeX Gyre text fonts, New TX mathematics and PGF/TikZ. No shell escape is needed. The job name sets the output to `paper.pdf` without renaming the source.

```sh
set -eu
clean_aux() {
  rm -f paper.aux paper.bbl paper.blg paper.log paper.out
}
typeset() {
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
}
build() {
  clean_aux
  typeset
  bibtex paper
  typeset
  typeset
}
build
cp paper.pdf first-build.pdf
build
cmp first-build.pdf paper.pdf
rm first-build.pdf
```

The initial pass creates the citation and cross-reference database; the two passes after BibTeX resolve it. Inspect the **final** `paper.log` and `paper.blg` before `clean_aux`. Two clean builds produced identical bytes, as did successive settled pdfLaTeX passes. The source omits variable PDF dates and trailer identifiers. Byte reproducibility assumes the same engine, packages, fonts and job name.

Optional inspection with Poppler: `pdfinfo paper.pdf` reports 35 A4 pages, `pdfimages -list paper.pdf` has no image rows, and `pdffonts paper.pdf` lists embedded Type 1 fonts. The PDF contains no ASCIIHex streams. The final TeX and BibTeX runs had no errors, warnings, unresolved references or citations, or overfull/underfull boxes.

## Finite checks and integrity

Use Python 3 with NumPy installed locally (tested with Python 3.13.7 and NumPy 2.4.6). The program needs no input files, random samples, solver or network connection.

```sh
python3 -B verify.py
shasum -a 256 -c SHA256SUMS
```

The program completed in under one second on the build host. Its last two lines are:

```text
606 checks (including adversarial mutants)
PASS
```

The checks exercise channel identities, resource bounds, exact circuit replay, adaptive query differences, Walsh counts, integer repairs and record accounting. They are finite consistency tests, not proofs of the asymptotic bounds or the infinite oracle construction.
