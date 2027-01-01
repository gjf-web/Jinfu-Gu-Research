# When One Two-Qubit Measurement Suffices: Resets and Local Feedback

**Jinfu Gu** · Review preprint · 1 January 2027 · 32 pages · English

- **Landing page:** https://gjf-web.github.io/Jinfu-Gu-Research/single-measurement-universality/
- **PDF:** [paper.pdf](paper.pdf) (`sha256: 6791f27024ede5aa28428a00c33e7bb77c108c59edc1c70615233fc5037d183e`)
- **LaTeX:** [main.tex](main.tex) · **BibTeX:** [citation.bib](citation.bib)
- **Finite checks:** [checks.zip](checks.zip) (`sha256: a5d23f589a22bc4e66b66cbb70e3f608cb7ee5e259f9f01aaa26d4fbd4aa59ec`, `python3 -I -B verify.py`)

## Research question

Given a single fixed binary two-qubit Lüders measurement and identical pure or maximally mixed fresh qubits, when is adaptive measurement-only computation classically simulable versus universal (assuming BPP ≠ BQP) under zero noise, arbitrarily small unflagged subset resets, strong reset noise, or fixed-effect one-sided local feedback?

## Principal result

Theorem 1 classifies every binary two-qubit Lüders projector stratum into classically simulable (C, full-record adaptive sampler) versus universal (U, uniform BQP simulation; mutually exclusive assuming BPP ≠ BQP) for identical pure or maximally mixed supplies, showing that arbitrarily small positive unflagged subset reset rate λ ∈ (0, λ_0) eliminates precisely the zero-noise absorbing test (even if only the first qubit resets). Theorem 2 proves the sharp separability threshold λ ≥ 2/3 (independent per-qubit rate p_m ≥ 1 − 1/√3), enforcing C across all outputs. Theorem 3 classifies fixed-effect one-sided local feedback on product rays P = P_u ⊗ P_v: outside absorption, C holds iff [P_u, P_v] = 0 and U_Q P_v U_Q^† ∈ {P_v, I − P_v}. Proposition 4 proves the exact complete-bipartite Heisenberg exchange gap min(a, b)/2 for a + b ≥ 3.

## Scope and review status

Applies to a single fixed binary two-qubit Lüders measurement (no ancilla gates, basis changes, or reference frames supplied free) with identical pure or I/2 fresh qubit supplies and adaptive polynomial-time classical feedback (BPP ≠ BQP assumed for mutual exclusion of C and U). The existential reset threshold λ_0 ≪ 10^{-120} and overhead poly(log(1/η)) are unoptimized. The intermediate noise regime λ ∈ (0, 2/3), arbitrary four-dimensional two-qubit feedback, and higher local dimensions remain open. This review preprint has not been externally peer reviewed; AI assistance disclosed; not formalized in Lean 4.

Private companion archive: `open-problems-and-solutions:research/logs/research-decisions/QEMERG27-003-single-measurement-universality/round3`
