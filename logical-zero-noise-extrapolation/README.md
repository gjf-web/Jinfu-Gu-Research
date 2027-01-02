# Logical zero-noise extrapolation

**Critical Noise-Scaling Boundaries, Lacunary Extrapolation, and Calibration Cost for Logical Zero-Noise Extrapolation on Quantum Error-Correcting Codes**

`paper.pdf` is the 35-page A4 monograph. `main.tex` contains all proofs, tables and four vector figures. `citation.bib` supplies the four references. No external graphics, data files, downloads or shell-escape steps are required.

## Check the distributed files

Run in this directory, before rebuilding:

```sh
shasum -a 256 -c SHA256SUMS
python3 -B verify.py
```

The verifier needs Python 3, NumPy 2.x, SciPy (`special`) and a local GCC- or Clang-compatible `cc` with C99 and shared-library support. It sets numerical thread limits before importing NumPy, fixes the random streams and compiles its embedded C kernel in a temporary subdirectory here. The directory must be writable and permit loading the compiled library. No quantum simulator or matching package is required.

The reference run used Python 3.13.7, NumPy 2.4.6 and SciPy 1.18.1. It took 20.299 seconds of wall time on the build host and ended with:

```text
456 individually enforced checks, including adversarial controls
PASS
```

Runtime depends on the processor and memory bandwidth. Seeded samples and last-place floating-point results can depend on the numerical environment. The checks complement the mathematical proofs; they do not certify a thermodynamic limit or a hardware result.

## Typeset offline

Use a full TeX Live installation with pdfLaTeX, BibTeX, NewTX, Source Sans Pro, Inconsolata, microtype, TikZ and PGFPlots (compatibility level 1.18). The manuscript uses `unsrt.bst`.

```sh
pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
```

Inspect `paper.log` and `paper.blg` after the final pass. `pdfinfo paper.pdf` reports the page count and media size; `pdfimages -list paper.pdf` should have no image rows. Remove intermediates with `rm -f paper.aux paper.bbl paper.blg paper.log paper.out paper.toc`. Rebuilding may change the PDF hash through timestamps, document identifiers or font versions. The manifest identifies the distributed files.

## Reproduction guide

- **Foundations:** `basic`, `extensions`, `obstruction` and `scaling` check finite risks, integer allocation, majority and tree scaling, and estimator bounds. Theorems specify the hypotheses needed beyond these examples.
- **Figure 1:** `surface`, `birth` and `island` give the frozen curves, cutoffs, marked zeros and gain intervals. The blue traces also sample the same integer curves at `h = j/20` for `j = 1,...,40`: use the full check matrix from `lattice`, `full_weights` and `full_decoder`, evaluate with `eval_A`, and apply `narrow` to the quadratic contrast as a function of `p` on `[1/100,11/100]`. The point at zero span is the limiting curvature boundary, not a feasible design.
- **Figure 2:** `matched5` evaluates the six signed contrasts at exact rational settings. The line segments connect witnesses only. The chart uses a log abscissa and a signed logarithmic ordinate, labeled in the original units.
- **Finite-size and circuit tests:** `paired7` and `rbim` compare full-cut contractions with exact small-code controls. `comparison` checks propagation, the complete distance-three history calculation, pilots and independent validation. Figure 3 transcribes `cert-map` rows in increasing span order. Distance scaling has one decision per baseline; its repeated grid cells are not independent. `continuum` uses a separate confidence family.
- **Figure 4:** for each rational `H = j/40`, `j = 4,...,40`, set `b = 1+H`. Use `sum(map(abs, weights(nodes)))` on the endpoints and on the midpoint triple. Use `lac(nodes,4)` in place of `weights` on the endpoints and on the triple with inner node `(4/5)*(b**5-1)/(b**4-1)` (use `Fraction(4,5)` for exact arithmetic). Plot the absolute sums and squared full-to-lacunary ratios. `test_lac` checks the moment, extremal and collapse identities.
- **Inference:** `power` sums binomial probabilities rather than simulating detection power. `calibrate` checks the bracket, grouped budgets and four localization paths. The calibration bounds are sufficient costs, not estimates of a minimal laboratory budget.

Decimals are rounded for presentation. Rational sign certificates, high-precision bisection, binary64 contractions, Monte Carlo confidence statements and the proposed experiment have different evidentiary scope.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
