# Deterministic squeezing thresholds for GKP universal computation and single-vacuum magic

**Read:** `paper.pdf` (38 pages). The complete LaTeX source is `main.tex`, including four vector TikZ figures. `citation.bib` contains the 12 cited works. No external graphics, data files, network requests or shell escape are required.

## Results and scope

The input scale is `s = -10 log10(2v)` dB, with vacuum covariance `I/2`. Larger values mean less displacement noise. A sufficient *input* level is an upper bound on the infimum *required* for the task.

- **Section 9, Theorem 9:** `v <= 1/280` suffices for deterministic Clifford+T simulation with vacuum ports. The required squeezing is at most `10 log10(140) < 21.4613 dB`. The proof tracks shared-arm covariance and continuous residuals, uses distance-five CSS-17, feedback on one live wire and error-correcting 15-to-1 distillation. There are no clean grid endpoints, rejected records or restarts. This is a conservative displacement-only guarantee, not a simulated critical point or a loss threshold.
- **Section 10, Theorems 10a–10b:** preserving the sign of the third Bloch component moves the balanced one-vacuum crossing from about `8.2977` to `5.2016 dB`. The optimality claim fixes the feedback family. The `0.0524 dB` necessary bound concerns unconditional linear single-Bell sources with arbitrarily many input modes, without preparation side information. It is not a general one-vacuum converse.
- **Section 11, Theorems 11a–11b:** at fixed energy, pure envelopes allow collective vacuum extraction. Independent white displacement on every port imposes the physical trace-distance floor `v/(1+v)`.
- **Section 12, Theorems 12a–12b:** two distinct global obstructions at `0 dB` concern actual all-sector measurements and unsigned frame sublattices. General nonlocal virtual decoding with odd multiples of `2π` in stabilizer pairings remains open.

Sections 1–8 give the input and output conventions, the strict-port obstruction, covariance and Bell-source results, comparison experiments and numerical error estimates. In particular the ideal endpoints used for comparison in Section 6.4 are not used in Theorem 9.

## Numerical certificates

Run from this directory with Python 3.10 or newer (standard library only):

```sh
python3 -B verify.py
```

The deterministic checks use integer arithmetic, rational intervals, analytic tails and finite enumeration. `MUT` indicates successful rejection of a deliberately false alternative. The last two lines on success are:

```text
checks=202 mutants=58; integer/rational predicates only
PASS
```

The run exited zero in about 1.23 seconds with Python 3.13.7. The checks include both phase shears, the linear right inverse for zero preparation, positivity of all three Fourier factors before division, and the continuous squeezing optimization. Finite checks complement the proofs; they do not certify the unbounded-depth induction or the physical noise assumptions.

## Build and reproduce

Tested with TeX Live 2025, pdfTeX 1.40.27 and BibTeX. Use a full installation with `newpxtext`, `newpxmath`, `microtype`, `tikz`, `titlesec`, `caption` and `hyperref`. The source disables PDF dates and trailer identifiers. The output name comes from `-jobname=paper`.

```sh
pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex
bibtex paper
pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex
pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex
```

Check `paper.log` after the last pass and `paper.blg` after BibTeX. The final build has no warnings, errors, undefined references or citations, or overfull or underfull boxes. The PDF has no raster images or ASCIIHex streams. Clean up intermediate files with:

```sh
rm -f paper.aux paper.bbl paper.blg paper.log paper.out paper.toc
```

Two independent clean builds produced byte-identical PDFs. To repeat the comparison without changing the supplied PDF, use the same TeX distribution, fonts and package versions:

```sh
set -eu
work=$(mktemp -d)
for name in a b; do
    mkdir "$work/$name"
    cp main.tex citation.bib "$work/$name/"
    (
        cd "$work/$name"
        tex() { pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex; }
        tex > pass1.txt
        bibtex paper > bib.txt
        tex > pass2.txt
        tex > pass3.txt
    )
done
cmp "$work/a/paper.pdf" "$work/b/paper.pdf"
cmp paper.pdf "$work/a/paper.pdf"
rm -rf "$work"
```

Check the five distribution files against `SHA256SUMS` with `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
