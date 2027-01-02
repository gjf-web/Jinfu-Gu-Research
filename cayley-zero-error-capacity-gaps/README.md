# All-field gaps for zero-error capacity on connected Cayley graphs

- `main.tex` — standalone English monograph, with inline bibliography and three TikZ figures.
- `main.pdf` — 36-page typeset edition. Sections 2–6 prove Theorem Q; §7 covers the distance intervals and projective test; §§8–10 give Theorem B and the small examples; §§11–13 treat the spectrum and open questions.
- `verify.py` — deterministic finite checks, Python 3.10+ standard library only. A successful run rejects 100 named mutations (95 proof-step tests and five sanity checks: B16, C03, C04, C07, P08) and ends in `PASS`. The tests supplement, not replace, the proofs.
- `SHA256SUMS` — digests of these four files.

## Reproduce

Run in the package directory. The reference build uses pdfTeX 1.40.27 (TeX Live 2025) with New PX and TikZ. Exact bytes depend on the engine, packages and fonts. No external figures, bibliography processor, data downloads or random seeds are needed.

```sh
set -eu
sha256sum -c SHA256SUMS
python3 -B verify.py
export SOURCE_DATE_EPOCH=0 FORCE_SOURCE_DATE=1
for d in rebuild-1 rebuild-2; do
  mkdir "$d"
  cp main.tex "$d/"
  (cd "$d"
   pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex > pass1.log
   pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex > pass2.log
   if grep -Ei 'warning:|overfull|underfull|missing character|^!' main.log; then exit 1; fi)
done
cmp rebuild-1/main.pdf rebuild-2/main.pdf
cmp main.pdf rebuild-1/main.pdf
sha256sum main.pdf rebuild-1/main.pdf rebuild-2/main.pdf
```

Use fresh build directories. The first pass populates cross-references and the contents; the log check applies to the resolved second pass. On systems without `sha256sum`, use `shasum -a 256` instead.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
