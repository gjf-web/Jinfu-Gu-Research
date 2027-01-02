# What survives static photon loss? Recovery, Bell readout and joint simulation in passive optics

`paper.pdf` is the typeset 50-page Letter monograph. `main.tex` contains the complete text, proofs, tables, and four vector TikZ figures. `citation.bib` contains the 14 live-verified references with full author lists and DOIs.

## Scope

- **Common-phase separation (J3-J5):** identical occupation tables separate exponential unrestricted recovery `exp[Omega(1/delta)]` from `Theta(delta^{-2})` recovery after one common random sign per address set, while every fixed passive two-port Bell reader chosen after the code still requires `exp[Omega(1/delta)]` photons with high probability.
- **Multiport compatibility (F3, F5-F9):** exact `Z[omega]` three-service splits, 12 rational root brackets from `e_g = (3 - sqrt(5))/2`, and the `F7` anti-converse (reversed 2:1 Fourier tritter fails three-service accounting yet admits an exact joint POVM).
- **Threshold closure & planar memory (I, G, S1-S3):** `e_mem = 1/2` for models `I` and `G`, plus an explicit 8-substep open-boundary planar patch memory with relative-path distance `L` and certified exponential decay.
- **Open boundaries:** loss threshold of fully static strict dual-rail networks (`d = h = 0`) in `[e_g, 1/2]`, unrestricted joint measurability for `F6`, non-vacuum program sources / online adaptivity beyond `J5`, and universal FT beyond planar memory remain open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -B verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output matches `verification.txt` (`checks: 10008`, `94` hostile mutants rejected, `PASS`, ~2.4s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
