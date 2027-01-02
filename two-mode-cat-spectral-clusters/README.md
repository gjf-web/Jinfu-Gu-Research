# Spectral spaces and slow logical clusters in two-mode dissipative cat qubits

- `main.pdf` — 31-page monograph with three vector figures and a navigable outline.
- `main.tex` — self-contained pdfLaTeX source, including all TikZ drawings and references.
- `verify.py` — standalone Python standard-library checks: identities, 540 rational branch cases, contour tests, 90 computational mutations, four reporting guards, and six finite diagnostics.
- `SHA256SUMS` — checksums of the three files above and this index.

The full trace-class counterexample and counting bound are in §3. The local estimates and resonance obstruction are in §§6–7; the odd spectral cluster and operational bias are in §8. The sharp fixed-buffer, zero-Kerr exponent remains open. The small matrices in §10 do not certify infinite-dimensional spectra.

## Reproduce

Run in this directory with a full TeX Live installation and Python 3. The reference build used TeX Live 2025 (pdfTeX 1.40.27) and Python 3.13.7. PDF hashes depend on the TeX engine, packages and fonts.

```sh
set -eu
python3 -B verify.py
export SOURCE_DATE_EPOCH=0 FORCE_SOURCE_DATE=1
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
first=$(sha256sum main.pdf)
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
test "$first" = "$(sha256sum main.pdf)"
sha256sum -c SHA256SUMS
```

The verifier prints `REJECT` for deliberately incorrect variants and ends with `PASS` on success. It requires no data files or network access.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
