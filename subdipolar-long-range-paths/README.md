# Entropy transport along gapped power-law paths in two and higher dimensions

`paper.pdf` is the typeset 33-page research monograph (v2, upgrading the 2D v1 release to arbitrary fixed dimension `D >= 2`). `main.tex` contains the complete text, proofs, diagrams, and 9 live-verified references. `citation.bib` provides BibTeX entries.

## Scope

- **Theorem A (`D >= 2`, `alpha > D`, arbitrary cuts):** For finite open boxes and rectangular tori with bounded site dimension `d` and two-body power-law envelopes, every state `0 <= sigma_0 <= kappa P_0/g` transported by the exact parallel flow satisfies `|S_A(sigma_v) - S_A(sigma_u)| <= C kappa a(v-u) + log kappa` (`g`-independent band mean `<= C a`; fixed-rank pure vectors `<= C g_0 a + log g_0`). For all `alpha > D + 1`, pure-state transport recovers `Ca(v-u)` independently of `g`, halving Gong et al.'s `2D + 2` in every `D >= 2`.
- **Relative box isoperimetry (`lem:box-iso`):** Self-contained Shannon-entropy Loomis-Whitney proof with universal constant `1/3` independent of `D` and aspect ratios.
- **Theorem B & Propositions `prop:width` / `prop:remote`:** `D = 2` compensated growing-rank loops give `Omega(a^{1+delta})` on `(2, 5/2)` and `Omega(a log a)` at `5/2`; in `D >= 3`, `prop:width` shows the naive compensated cube has `Theta(R)` spread at `D = 3, alpha = 3`; `prop:remote` yields `Omega(a^{D/(D-1)})` at the non-summable endpoint `alpha = D`.
- **Theorem C (commuting bilinear phases):** Sharp strict cutoff `alpha_phase(D) = max{D, (D+3)/2}` over all cuts (`5/2` in `D = 2`; all summable `alpha > D` in every `D >= 3`), and `(D+3)/2` on coordinate-flat cuts.
- **Open boundaries:** Static `D >= 2` endpoint-gap area law, arbitrary-rank pure bounds on `(5/2, 3]` (`D = 2`) and `(D, D + 1]` (`D >= 3`), `D >= 3` summable counterexamples, non-summable endpoint `alpha = D`, pointwise `|d_s S_A|` for split bands, and effective constants remain open. Not formalized in Lean 4.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`79` named falsifications including 3D box isoperimetry, 3D torus BFS 3-axis seams, and 3D depth-4 large-offset `|d_h| >> b` tree rewiring, ~2.20s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
