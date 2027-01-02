# When Does Cold Arrive?

*Clock-Entropy Pricing, Multi-Stage Bounds, and Single-Lane Delivery Windows in Autonomous Quantum Absorption Refrigerators*

`paper.pdf` is a 39-page A4 monograph. The question is how much cooling a departing load retains when the machine stays in contact with a cold bath. Equal drive heat, equal gross budget, and equal marginal entropy production are different comparisons.

## Contents

- `main.tex` contains the full argument, four original TikZ figures, and the integer witnesses. No generated figure files, data sets, or external proof documents are needed.
- `citation.bib` contains the eleven cited references. Full bibliographic entries (including arXiv IDs) are stored in `citation.bib`.
- `verify.py` is a standalone offline check. It contains its own coefficients and does not parse the manuscript or PDF.
- `SHA256SUMS` covers the PDF, both typesetting inputs, the verifier, and this README.

## Rebuild offline

Run in this directory with a local TeX installation. The reference build used TeX Live 2025, pdfTeX 1.40.27, BibTeX 0.99d, the `unsrt` style, and the packages named in the preamble, including TikZ, `newpxtext`, `newpxmath`, Source Sans Pro, Inconsolata, and `microtype`. No shell escape is needed.

```sh
set -eu
build() {
    rm -f paper.aux paper.bbl paper.blg paper.log paper.out
    texpass() {
        pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
            -file-line-error -jobname=paper main.tex
    }
    texpass
    bibtex paper
    texpass
    texpass
}
build
sha256sum -c SHA256SUMS
build
sha256sum -c SHA256SUMS
```

The first pass creates the citation list. The two passes after BibTeX resolve the bibliography and cross-references. Inspect the **final** `paper.log` and `paper.blg`. The source suppresses variable PDF dates, trailer IDs, and file metadata. Byte identity is tested with the same engine, fonts, and packages; other installations may typeset differently. On systems without `sha256sum`, use `shasum -a 256 -c SHA256SUMS`.

For optional inspection, `pdfinfo paper.pdf` reports the page size and count; `pdfimages -list paper.pdf` should have no image rows. After checking, remove auxiliary files with `rm -f paper.aux paper.bbl paper.blg paper.log paper.out`.

## Verify the calculations

```sh
python3 -B verify.py
```

The tested environment was Python 3.13.7, NumPy 2.4.6, and SciPy 1.18.1. The script sets thread limits before importing the numerical libraries. A local run took 26.64 seconds, rejected all 68 injected faults, exited with status zero, and ended with `PASS`. Runtime depends on the machine. The certificates can be checked without a semidefinite solver or a search for witnesses.

The first part uses integers, rational arithmetic, and outward enclosures. It checks the timing and cost thresholds, the storage and path certificates, the thermal chamber, and the paid operating boxes. The later numerical part tests full-state dynamics, finite baths with memory, and the marked-event covariance calculation. These checks do not establish an infinite-bath limit, a global optimum over memory-bearing controls, or a chip calibration.

## Reading the signal estimates

In the single-lane design, only **1.62%** of cooling is delivered. At the mean interval of 7.958 microseconds, the ideal late-versus-early comparison needs **44,877 shots per arm (0.357 s)**. Accounting for correlations and 3% symmetric readout error gives **55,219 per arm (0.439 s, about 0.44 s)**. The ideal comparison with unpaid Poisson delivery at equal gross budget instead needs **2,730,687 per arm**. These are five-standard-error planning estimates, not acquisition guarantees. See pages 30–33 for the assumptions, the separate narrow four-state tolerances, and the hardware limitations.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
