# Entanglement-Breaking Depth of Colored-Noise Continuous-Variable Photonic Cluster States

> **Boundary notice:** This monograph reports pure theoretical analysis, protocol design, and numerical checks only — not experimental measurements.

**[MODEL PREDICTION ON SYNTHETIC DESIGN SPECTRA]** The depth calculations use specified mathematical models, not laboratory time series. The proposed blind protocol has not been run. Published platform context is separated from the synthetic parameter choices in §10.

- `paper.pdf` — 30-page monograph with linked contents, proofs, four vector figures and references.
- `main.tex` — complete manuscript, including the TikZ drawings and numerical certificates. No external figures, data files or shell escape are needed.
- `citation.bib` — seven bibliographic entries for BibTeX.
- `verify.py` — offline Python regression checks, rational certificates and the `matched_bins` spectral-mass screen.
- `SHA256SUMS` — digests of the four files above and this README.

A depth unit is **two signed controlled-phase edges**, not a hardware time bin. The EB boundary includes equality. For optimized depths a controller may be chosen separately for each prescribed target. The last non-EB depth need not precede the first EB hit by one cell.

## Where to look

| Pages | Result |
|---|---|
| 2–7 | Clock, shot-noise conventions, open circuit, channel and one-mode area test |
| 8–12 | Spectral certificates, revivals and equal-marginal twins: matched depths `3N` and `2` |
| 13–16 | Reachability, path elimination, all-displacement bounds `≥3N` and `≤8`, pure-chain limit |
| 17–20 | Strict vs bilateral monitor access: `(7,8,9)` vs `(9,11,11)` for matched, identity and free gains |
| 21–24 | Finite-energy grid-state negativity, terminal phase classes and in-line depths `0` vs `3N` |
| 25–29 | Three-cell reversal, loss envelope, optical mapping and preregistration protocol |

## Run the numerical checks

Requires Python 3 and NumPy (tested with Python 3.13.7 and NumPy 2.4.6). From this directory:

```sh
python3 -B verify.py
```

The expected exit status is zero and the final lines are:

```text
107 checks; 19 MUTANT rejections
PASS
```

The rejected alternatives are intentionally incorrect predictions. The path tests and other rational comparisons use `fractions.Fraction`; floating-point quadrature and matrix checks are independent cross-checks. For measured spectral **bin integrals**, see §4.3 for the conventions and limitations of `matched_bins`. Its floating-point guard does not provide outward-rounded interval arithmetic.

### Independent check of the loss envelope (Table 3)

The following optional calculation is separate from the 107 checks. It uses the double sum of Eq. (1) rather than the recurrence, keeping the rational and square-root parts of each margin separate. The positivity argument in §10.1 excludes later revivals. The four entries are ordered by `(signal sign, spectral sign)` as `(+,-), (+,+), (-,-), (-,+)`.

```sh
python3 -B - <<'PY'
from fractions import Fraction as Q

rows = [('.90', '.95', '.500', '.005', (6, 2, 2, 4)),
        ('.85', '.92', '.316', '.010', (5, 2, 2, 3)),
        ('.80', '.90', '.250', '.010', (4, 2, 2, 3)),
        ('.75', '.90', '.500', '.010', (3, 1, 1, 2))]
for *inputs, depths in rows:
    eta, det, v, zeta = map(Q, inputs)
    rho = Q(7, 8)
    for (s, c), d in zip([(1,-1), (1,1), (-1,-1), (-1,1)], depths):
        def lag(h):
            if h == 0:
                return v + 1/det - 1 + 5*zeta
            r = rho**h if c == 1 else -rho*(h == 1)
            return v*r/2 - 2*zeta*(h == 1)

        def sign(D):
            # m_D = x + y sqrt(eta)
            a = [-2*eta**D, Q(0)]
            for i in range(D):
                for j in range(D):
                    k, odd = divmod(i+j, 2)
                    a[odd] += s**odd * eta**k * lag(abs(i-j))
            x, y = a
            if x*y >= 0:
                return (x+y > 0) - (x+y < 0)
            b = x*x - eta*y*y
            return ((x > 0) - (x < 0)) * ((b > 0) - (b < 0))

        assert sign(d) < 0 and sign(d+1) >= 0
    print(inputs, depths)
PY
```

## Rebuild and compare

Use a full TeX Live installation with pdfLaTeX and BibTeX. The reference build uses TeX Live 2025, pdfTeX 1.40.27 and BibTeX 0.99d, including New PX, Source Sans Pro, Inconsolata, TikZ and `microtype`. Byte comparison assumes the same engines, fonts, packages and settings. Dates and the PDF trailer identifier are omitted. The build below runs two independent clean compilations in temporary directories, checks the final logs and compares both outputs with the supplied PDF. Only the final pass has all references and citation labels loaded.

```sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for n in 1 2; do
    mkdir "$tmp/$n"
    cp main.tex citation.bib "$tmp/$n/"
    (
        cd "$tmp/$n"
        latex_pass() { pdflatex -halt-on-error -interaction=nonstopmode -jobname=paper main.tex; }
        latex_pass > first.txt
        bibtex paper > bibtex.txt
        latex_pass > second.txt
        latex_pass > final.txt
        if grep -E 'Warning|^!|Overfull|Underfull|Missing character|undefined|Error:' paper.log paper.blg; then
            exit 1
        fi
    )
done
cmp "$tmp/1/paper.pdf" "$tmp/2/paper.pdf"
cmp "$tmp/1/paper.pdf" paper.pdf
```

To generate a new PDF instead of comparing against the supplied one, replace the final `cmp` with `cp "$tmp/1/paper.pdf" paper.pdf`. The distribution checksums can be checked with `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`.

## Public Archive Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
