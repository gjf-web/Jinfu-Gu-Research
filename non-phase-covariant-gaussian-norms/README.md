# Sharp Schatten Norms of Non-Phase-Covariant Gaussian Channels

`paper.pdf` is the typeset monograph. `main.tex` contains the complete text, proofs, table and four TikZ figures. `citation.bib` contains the four cited preprints. No external figure files, network access or shell escape are needed.

## Reading guide

- **Section 2.2, Theorem G:** a self-contained proof of the sharp multimode additive-noise bound from `r` to `2`. The filtered extremizer, the two spectral orientations and the second variation are treated in (8a)–(8c).
- **Sections 3.1–3.2 and 7.1:** the crossing theorem (9)–(14), optimal splitting, multiplicativity and pure Gaussian endpoint limits. Uniqueness concerns the centered Gaussian pair for an invertible linear part and strict complete positivity. Section 4.3 illustrates why a supremum need not be attained.
- **Sections 3.3–3.4 and 4.2:** global same-side criteria (14a)–(14b) and a coupled example outside the scalar-noise orbit. The quadratic criterion (34) is a separate second-order result.
- **Section 5:** the weighted fourth moment and the noncanonical (4,4,2) Brascamp–Lieb theorem (17)–(20). The only specialized external inequality used is the equal-weight case of Yonglong Li's bosonic Young theorem (arXiv:2612.28990), at zero weight. The positive-weight argument uses (8e), (8f) and (17c).
- **Section 6:** matrix norm convention (21), finiteness, exact Choi corner (26a) and tensor products. Sections 7–10 give quantitative comparisons, entropy results, second-order analysis and the open questions.

## Rebuild

Use pdfLaTeX and BibTeX from a full TeX Live installation. The tested versions are pdfTeX 1.40.27 and BibTeX 0.99d (TeX Live 2025). Run these commands in the directory containing `main.tex`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex
```

The job name sets both the PDF name and the BibTeX auxiliary basename. The final `paper.log` and `paper.blg` are the logs to inspect after references settle. The source omits PDF dates and the trailer identifier. Two clean builds with the same toolchain produced byte-identical output. For a clean rebuild, remove only the generated auxiliaries before repeating the commands:

```sh
rm -f paper.aux paper.bbl paper.blg paper.log paper.out paper.toc
```

## Numerical checks

Run `python3 -B verify.py` with Python 3 and NumPy (tested with Python 3.13.7 and NumPy 2.4.6). The script sets single-thread numerical-library options before importing NumPy and uses fixed seeds. A successful run exits with status 0 and ends with:

```text
142 checks
PASS
```

These are deterministic floating-point diagnostics, not interval certificates. Section 9.5 explains the finite Fock matrix construction, how the quadratic test avoids output truncation, and which tests use trace-tail estimates.

## Integrity

`SHA256SUMS` covers `main.tex`, `citation.bib`, `paper.pdf`, `verify.py` and this README. Verify with `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`.
