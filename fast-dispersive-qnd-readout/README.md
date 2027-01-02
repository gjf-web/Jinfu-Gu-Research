# Fast dispersive QND readout at fixed bare coupling

> **Boundary notice:** This monograph reports pure theoretical analysis, protocol design, and numerical checks only — not experimental measurements.

Start with **[paper.pdf](paper.pdf)** (34 pages). The monograph contains the model definitions, proofs, numerical error estimates, device inputs, four vector figures, 22 tables and a prospective blind-test protocol. Sections 2–5 distinguish the information floor, the fixed-offset existence theorem, the continuous numerical exclusion and the drive-periodic counterexample. Sections 6–7 test alternative error models. Sections 8–11 give forward calculations on five published parameter sets. Section 12 specifies the experimental test; no raw shot records were accessed.

**[MODEL PREDICTION ON PUBLISHED PARAMETERS]** Published fits are inputs, not independent observations or targets for refitting. Missing quantities are marked `NOT GIVEN` and handled by conditional calculations or abstention. The Dumas pair consists of paper simulation settings, not additional chips. Reproducing a disagreement is an intended test outcome.

## Files

- `main.tex` — complete text, equations, tables and inline TikZ drawings; no external figure files or shell escape.
- `citation.bib` — the five references used by BibTeX.
- `paper.pdf` — typeset monograph, with PDF dates and trailer ID omitted.
- `verify.py` — deterministic numerical calculations and checks.
- `published_devices.md` — unchanged, read-only parameter record. The verifier checks its SHA-256 and uses the transcribed constants in `CARDS` and `FLUX_CARDS`. It does not download papers or parse experimental records.
- `SHA256SUMS` — checksums of these deliverables and this README, excluding the checksum file itself. Run `shasum -a 256 -c SHA256SUMS` here (or `sha256sum -c SHA256SUMS`).

## Numerical reproduction

Run `python3 -B verify.py` from this directory. The reference environment used Python 3.13.7, NumPy 2.4.6 and SciPy 1.18.1 on arm64. The script limits numerical-library threads before import. The timed run took **28.56 s** wall time, returned exit status 0 and ended with:

```text
checks 193
PASS
```

Wall time depends on the machine. The checks include exact rational arithmetic, floating-point calculations with analytical residual estimates, numerical resolution comparisons and negative controls. `PASS` is neither a directed-rounding proof nor an experimental validation.

- `information` and `fluence` test the endpoint conditions. The explicit `assert x + y < 35` covers layer sums of 26.21 and 25.64 ns. The minimum `slope35` is 6.3813863, rounded to 6.38139.
- `reflection_rank`, `rectangle`, `witness` and `boundary` distinguish the fixed-charge proof, whole-domain exclusion, candidate pulses and 239 ns drive-periodic example. `master` separately tests the quantized effective model.
- `weak_cards`, `crossings`, `trials`, `kurilovich` and `bista` implement the publication comparisons. The BM/BS witness cap of 6 versus 10 for BC is a control choice, not hardware. The endpoint stress test uses the common cap of 10.

### Independent fine-step check

The standard run reports the Kurilovich mean-92 excited-input leakage at 576 and 1,152 steps/ns. The following additional calculation repeats those resolutions and adds 2,304 steps/ns without changing the pulse, coupling, cutoff or charge. It is separate from the timed suite.

```sh
python3 -B - <<'PY'
import verify as v
D = v.chip('KU', .25, 32)
c = -v.tau * v.probe(D, 9).half
T = 320
mean = v.pi**2/(2*T*T) + 3/8*((D.k/2)**2 + c*c)
amp = (92/mean)**.5
for steps in (576, 1152, 2304):
    p = v.replay(D, c, D.k, T, amp, steps)
    print(steps, f'{1e6*v.measures(p)[1]:.6f} ppm')
PY
```

Expected values are approximately 0.648331, 0.706206 and 0.720441 ppm. These are discretized closed-carrier predictions, not measured leakage or a formal error interval.

## PDF reproduction

Use pdfLaTeX and BibTeX (tested with TeX Live 2025, pdfTeX 1.40.27 and BibTeX 0.99d). A full TeX Live installation supplies NewTX, Source Sans Pro, microtype, TikZ and the layout packages. Neither Python nor the parameter file is needed to typeset the document.

The following shell block builds twice in fresh temporary directories, checks each final log and compares the PDFs byte for byte. Intermediate files are removed on exit. Run it from the directory containing `main.tex` and `citation.bib`.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf "$work"' EXIT
  for run in a b; do
    mkdir "$work/$run"
    cp main.tex citation.bib "$work/$run/"
    (
      cd "$work/$run"
      typeset_pdf() {
        pdflatex -interaction=nonstopmode -halt-on-error -jobname=paper main.tex > "$1"
      }
      typeset_pdf initial.txt
      bibtex paper
      typeset_pdf resolve.txt
      typeset_pdf final.txt
      if grep -E 'Warning|^!|Overfull|Underfull|Missing character|undefined' paper.log paper.blg; then exit 1; fi
    )
  done
  cmp "$work/a/paper.pdf" "$work/b/paper.pdf"
  cp "$work/a/paper.pdf" paper.pdf
)
```

The first invocation creates citation and cross-reference records; inspect `paper.log` after the last invocation. Identical source, toolchain and fonts are required to reproduce the distributed PDF hash. `pdfimages -list paper.pdf` should list no images; `pdffonts paper.pdf` lists the embedded vector fonts.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
