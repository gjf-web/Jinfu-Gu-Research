# Undecidable light cones at fixed bond dimension in two-dimensional projected entangled-pair unitaries

**Jinfu Gu** · Review preprint · 1 January 2027 · 28 pages · English

- **Landing page:** https://gjf-web.github.io/Jinfu-Gu-Research/pepu-light-cone-undecidability/
- **PDF:** [paper.pdf](paper.pdf) (`sha256: c076ac358926b430954c7df6df5c36e989734052e0f2fb4393ee045eec518b2a`)
- **LaTeX:** [main.tex](main.tex) · **BibTeX:** [citation.bib](citation.bib)
- **Finite checks:** [checks.zip](checks.zip) (`sha256: 8472b809b30a888456254e98cf3ddac5dff3b104d22988eb6c870b4c721d6d41`, `python3 -I -B verify.py`)

## Research question

Given a single two-dimensional translation-invariant tensor over Z[1/5] at fixed bond dimension that is promised unitary on every rectangular torus, can an algorithm decide whether it has a uniform exact light cone, an approximate single-site light cone, an exponential Lieb–Robinson bound, or an eventually vanishing product-probe connected covariance?

## Principal result

Theorem 1 proves that within the promise class of translation-invariant 2D PEPUs over Z[1/5] unitary on every rectangular torus m × n ≥ 1 at fixed sufficient shapes (d, D) = (4, 99) and (2, 109), deciding existence of (i) a uniform exact light-cone radius, (ii) a single-site operator-norm ε-approximation radius for any fixed computable 0 ≤ ε < 1/√2, and (iii) a one-step exponential Lieb–Robinson bound is Σ_2^0-complete, and no algorithm returns any valid bound even promised an exact QCA. Negative instances exhibit single-site flip commutators of norm at least √2 at unbounded distance. Theorem 2 proves every identically prepared product input exhibits uniformly exponentially decaying connected correlations, yet deciding exact vanishing of the connected covariance beyond some uniform distance for a fixed product probe is Σ_2^0-complete.

## Scope and review status

Applies to translation-invariant 2D PEPU tensors over Z[1/5] promised unitary on every rectangular torus m × n ≥ 1 at sufficient shapes (d, D) = (4, 99) and (2, 109) (and padded higher dimensions / d_L ≥ 2). Does not settle decidability of all-torus global unitarity itself, local simpleness, minimal dimensions such as (2, 2), bounded entry precision, approximation thresholds ε ∈ [1/√2, 1), or continuous-time generators. Theorem 2 tests exact vanishing of an exponentially decaying tail, which is operationally moot at finite tolerance. This review preprint has not been externally peer reviewed; AI assistance disclosed; not formalized in Lean 4.

Private companion archive: `open-problems-and-solutions:research/logs/research-decisions/QEMERG27-001-2d-ti-pepu-decidability/round3`
