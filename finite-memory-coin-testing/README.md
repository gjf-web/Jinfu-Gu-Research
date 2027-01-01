# Finite-memory quantum coin testing: readout windows and sharp error bounds

**Jinfu Gu** · Review preprint · 2 January 2027 · 31 pages · English

- **PDF:** [paper.pdf](paper.pdf) (`sha256: 24a6564b6d21aaad01c88559cd7adefcb5a6a01d2886227acfd1551c42c35b08`)
- **LaTeX:** [main.tex](main.tex) · [citation.bib](citation.bib)
- **Finite checks:** [checks.zip](checks.zip) (`sha256: b3970fd69662ed3f8d20286de7b0b38ecb064ce3957b83fe7198c0bcf3132b5c`, `python3 -I -B verify.py`)

## Research question

How small can the worst-case equal-prior error of a D-dimensional time-homogeneous quantum memory testing two known-bias i.i.d. coins be when readout is required at every integer time in [n, 2n] (or on the infinite tail t ≥ n) versus at a single time n, including absorbing decisions, unital rules, and exact qubit leading constants?

## Main results

Theorem 1 proves that for three levels and every fixed interior pair of coins, both the window error P_e(n, 3) and the infinite-tail error P_e^{tail}(n, 3) equal Θ_p(log n / n) (exact exponent α_3 = 1), using a shared intermediate level for bidirectional correction. Theorem 2 establishes the exact logarithmic order P_e^{pt,Abs(a)}(n, D) ≍ P_e^{Abs(a)}(n, D) ≍ n^{-(a−1)}(log n)^a for every absorbing class 2 ≤ a ≤ D − 1 (positive floor for a ≤ 1), and bounds unrestricted window risk by c n^{-(D−1)} ≤ P_e(n, D) ≤ C n^{-(D−2)}(log n)^{D−1} for all D ≥ 3 (hence D − 2 ≤ α_D ≤ D − 1 and lim α_D/D = 1). Theorem 3 determines the unital single-time exponent P_e^{pt,U}(n, D) ≍ n^{-⌊D/2⌋}, proves a general CPTP polynomial floor P_e^{pt}(n, D) ≥ c n^{-m_♯} with m_♯ = D^2(D^2 − 1) − 4(D − 1)^2 (reducing D = 3 from 72 to 56), and shows strict separation between non-unital and unital designs for D ≥ 5. Theorem 4 computes exact full-CPTP qubit leading constants uniformly for p_i ∈ [κ, 1 − κ] and N = nd^2 → ∞: (√H/4 + o(1))√(log N / N) on both [n, 2n] and t ≥ n (where unequal relaxation rates r_* ≠ 1 strictly beat r = 1 even for symmetric coins), versus π^2(V_0 + V_1)/(8N) + o(N^{-1}) at a single time.

## Scope and limitations

Applies to i.i.d. binary hypothesis testing with known interior biases 0 < p_0 < p_1 < 1, equal priors, and time-homogeneous finite-dimensional CPTP update rules (redesign permitted with n, not with readout time). Constants in Theorems 1–3 are non-uniform as d = p_1 − p_0 → 0 (Theorem 4 is uniform on [κ, 1 − κ]). Open regimes include exact α_D inside [D − 2, D − 1] for D ≥ 4, tightening m_♯ toward O(D) (and Pt(n, 3) inside [1, 56]), the exact leading constant of Theorem 1, and the exact N = Θ(1) risk curve. This review preprint has not been externally peer reviewed; AI assistance disclosed; not formalized in Lean 4.

## Proof and verification status

Self-contained 31-page US-letter English review preprint with two vector TikZ figures and deterministic offline exact-rational verification (checks.zip, 1.29s PASS, 99/99 distinct mutants rejected: 52 core, 47 extended). This review preprint has not been externally peer reviewed; not formalized in Lean 4.

## Related literature

- Prior work: [10.1214/aoms/1177696959](https://doi.org/10.1214/aoms/1177696959) — Learning with finite memory (Hellman & Cover, Ann. Math. Statist. 41(3), 765–782, 1970)
- Prior work: [10.1109/TIT.1986.1057234](https://doi.org/10.1109/TIT.1986.1057234) — Estimating a probability using finite memory (Leighton & Rivest, IEEE Trans. Inf. Theory 32(6), 733–742, 1986)
- Prior work: [arXiv:1610.03543](https://arxiv.org/abs/1610.03543) — Finite-state quantum automata testing biased coins (Kindler & O'Donnell, ICALP 2017)
- Prior work: [10.5281/zenodo.25633647](https://doi.org/10.5281/zenodo.25633647) — Testing a coin with one qubit of memory: vanishing error and a polynomial lower bound (DFR, Zenodo, Dec 2026)
