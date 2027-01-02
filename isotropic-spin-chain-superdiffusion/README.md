# Superdiffusion lower bounds for isotropic quantum spin chains

`paper.pdf` is the typeset 30-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and three vector TikZ figures. `citation.bib` contains the 3 live-verified CMP/PRL/PRX references.

## Scope

- **Main Theorem B2+:** unconditional GHD- and TBA-free power lower bounds for infinite-temperature spin transport: `T^{-1} int_0^T V(t) dt >= c T^{6/5}`, negative moment `T^{-1} int_T^{2T} V(t)^{-5/4} dt <= C T^{-3/2}`, Abel integral `>= c T^{1/5}`, natural-density-one `V(t) >= t^{6/5-eps}`, `limsup V(T)/T^{3-sqrt(3)} > 0`, and `limsup T^{sqrt(3)-1} m(T) > 0`, proved via two independent constructions (word-boundary attachment and bounded momentum shift).
- **Universality Theorem (48):** identical B2+ bounds across all fundamental `SU(N)` (`N >= 2`), vector `SO(N)` (`N >= 3`), and harmonic spin-`s` Babujian-Takhtajan chains (`2s >= 1`).
- **Theorem A:** independent spin-1/2 XXX pointwise `V(T) >= c T log T`, low-frequency mass `m(T) >= c / T`, and field-tilted Drude weight `D_Drude(h) >= c h^2 log(1/|h|)`.
- **Theorem B1 & Obstructions:** general finite-range `U(1)` field-comparison inequality, Route A log caps, resonant-band sharpness, finite-moment-matching hard-cutoff counterexamples, and Karamata regular-variation equivalence.
- **Open boundary:** zero-field `D_Drude(0) = 0`, strong hard-cutoff `D_box(T) -> +inf`, uniform pointwise power laws `V(T) >= c T^{1+eps}`, exact KPZ scaling `z = 3/2`, and pointwise central autocorrelation bounds remain open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`120` named mutants killed: `113` non-balance + `7` balance-only, ~3.3s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
