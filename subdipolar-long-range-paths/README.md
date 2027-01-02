# Entropy transport along gapped power-law paths in two dimensions

`paper.pdf` is the typeset 28-page research monograph. `main.tex` contains the complete text, proofs, diagrams, and 8 live-verified references (including the companion preprint). `citation.bib` provides BibTeX entries.

## Scope

- **Theorem A (`alpha > 2`, arbitrary 2D cuts):** For finite open rectangles and rectangular tori with bounded site dimension `d` and two-body power-law envelopes, every state `0 <= sigma_0 <= kappa P_0/g` transported by the exact parallel flow satisfies `|S_A(sigma_v) - S_A(sigma_u)| <= C kappa a(v-u) + log kappa`. Band-mean entropy variation is `<= C a` independently of rank `g`; fixed-rank pure vectors satisfy `<= C g_0 a + log g_0` (including split bands and `alpha = 3`).
- **Theorem B (`2 < alpha <= 5/2`, growing-rank loops):** Compensated two-body gapped loops (`H(0) = H(1)`, uniform `J`, `d <= 4`, `Delta = 1/2`) carry a product pure band vector to entropy `>= c_alpha a^{1+delta}` (`2 < alpha < 5/2`) and `>= c_* a log a` (`alpha = 5/2`).
- **Theorem C (commuting bilinear phases):** Sharp strict threshold `alpha = 5/2` for `U_K = exp(i sum K_{xy} Z_x T_y)` with arbitrary finite local ancillas.
- **Open boundaries:** Static 2D endpoint-gap area law, arbitrary-rank pure-state bounds on `(5/2, 3]`, non-summable endpoint `alpha = 2`, exact-degeneracy two-body counterexamples, pointwise `|d_s S_A|` for split bands, and effective constants remain open. Not formalized in Lean 4.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`44` named falsifications including periodic torus seam checks and depth-4 large-offset `|d_h| >> b` tree rewiring, ~0.66s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
