# When Does Relaxation Geometry Suffice?

> **Boundary notice:** This monograph reports pure theoretical analysis, protocol design, and numerical checks only — not experimental measurements.

*Dynamical Obstructions, Resolvable Dark Modes, and Coherent Costs in Finite-Time Landauer Erasure*

- `paper.pdf` — 37 A4 pages, four vector TikZ figures, linked contents and references.
- `main.tex` — the complete text, proofs, figures and numerical witness data. The only project file needed to typeset it is `citation.bib`.
- `citation.bib` — ten complete, verified bibliographic records.
- `verify.py` — the standalone numerical verifier. It is independent of the TeX build.
- `SHA256SUMS` — SHA-256 digests of these five files, including this README.

## Rebuild offline

Run in this directory with pdfLaTeX and BibTeX. The tested distribution was TeX Live 2025 (pdfTeX 1.40.27), with the New PX and Source Sans Pro fonts, PGF/TikZ, microtype, and the other packages declared in `main.tex`. No external artwork, shell escape, generated input tables or online lookups are needed.

```sh
build() {
  rm -f paper.aux paper.bbl paper.blg paper.log
  pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex &&
  bibtex paper &&
  pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex &&
  pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex
}
build && cp paper.pdf comparison.pdf && build && cmp comparison.pdf paper.pdf
```

The initial pass creates the citation and cross-reference data. Check `paper.log` after the two post-BibTeX passes, and `paper.blg` for BibTeX diagnostics. Two clean builds and two additional pdfLaTeX passes produced byte-identical PDFs on the tested installation. The final logs had no warnings, errors, undefined citations or references, or overfull/underfull boxes. PDF inspection found embedded Type 1 fonts, no image objects and only Flate-compressed streams. Build identity is not promised across different TeX, font or compression-library versions.

```sh
pdfinfo paper.pdf
pdfimages -list paper.pdf
pdffonts paper.pdf
rm -f comparison.pdf paper.aux paper.bbl paper.blg paper.log
```

## Reproduce the numerical checks

Use a fresh Python process with NumPy and SciPy already installed. Tested with Python 3.13.7, NumPy 2.4.6 and SciPy 1.18.1. The verifier sets numerical-library thread limits before importing these packages. Leave Python assertions enabled.

```sh
time python3 -B verify.py
shasum -a 256 -c SHA256SUMS
```

The timed run took 8.03 seconds on the test machine. The expected final lines are:

```text
150 checks including 39 mutant rejections; synthetic only
PASS
```

Lines marked `reject` are successful negative controls. The calculations include independent matrix propagation, grid refinement, integer bounds for the dark-mode tolerance box and reflecting diffusion, and synthetic Monte Carlo tests with seed 26083. Appendix A gives the trial controls, rounded shooting centers and certificate construction. The verifier proposes higher-precision centers by shooting; the printed centers were also checked separately for all 51 endpoint brackets.

## Reading the results

All verification is synthetic. No raw chip or optical-tweezer data were used. The large dark-mode contrast requires eight-state readout in the proposed experiment. Section 7.2 distinguishes the 320-cell geometric reference from the continuous-gap bounds on the optimum. The sign of the double-well optimum minus that reference is unresolved. The serial trap budget is approximately 15–26 days per duration, versus 13–23 minutes per channel for the dot. These are design assumptions, not experimental performance claims.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
