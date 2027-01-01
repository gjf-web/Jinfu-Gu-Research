# Inelastic scattering without repeated multiplication in the untilted Bose–Hubbard chain

**Jinfu Gu** · Review preprint · 2 January 2027 · 37 pages · English

- **PDF:** [paper.pdf](paper.pdf) (`sha256: 9bed0299fbfb092f747032ae748e308bcb8609694452b216872a6661be601720`)
- **LaTeX:** [main.tex](main.tex) · [citation.bib](citation.bib)
- **Finite checks:** [checks.zip](checks.zip) (`sha256: 02586e1b13cbcace784a3f5fb2f29b2c1078f8c4601b8d8255c533619d605d80`, `python3 -I -B verify.py`)

## Research question

When two isolated seeds scatter on the first slow clock of an untilted one-dimensional Bose–Hubbard chain in an alternating background of empty and triply occupied sites, can they ignite a repeating inelastic multiplication cascade, and which exact freezing, nucleation, and untruncated prefix laws hold before fixed-coupling thermal avalanches set in?

## Main results

Within the first slow clock s = J²t/U of the unbounded untilted Bose–Hubbard chain on an alternating {0, 3} background, two opposite-sign single-occupation seeds realize an exact ten-class closed scattering sector supporting an inelastic exit 2 × 1 → 4 × 1 + 1 × 4 (positive almost everywhere on an explicit continuum overlap, proved via completeness-free Cayley–Herglotz boundary uniqueness) while strictly capping repeated multiplication at N₄ ≤ 1, N₂ = 0, and N₁ = 2 + 2N₄. Equal-sign seeds map to free fermions with determinantal full counting statistics and spatial entanglement growth liminf S_phys/s ≥ 3/π. A cyclotomic Galois filter proves that a mixed {0, 3} word is stationary on the first slow clock if and only if every maximal run of threes has odd length, complemented by closed-form two-rail double-three tunneling and sparse multi-site Poisson nucleation. Finally, an ice-buffer conditional deletion bound (H_guard) on unbounded Fock space yields an untruncated prefix trace-distance law for s = o(ε^{−1/3}) (Airy edge ε^{−3/13}) with ε = J/U.

## Scope and limitations

Applies to the one-dimensional unbounded-occupation untilted Bose–Hubbard chain on the first slow clock s = J²t/U (ε = J/U → 0), primarily on alternating {0, 3} and {0, 1, 3, 4} sectors, with SSH doublon and spin-1 dipole control models. Fixed-coupling (ε > 0) thermodynamic-limit avalanches, typical-background SLIOM memory lifetimes, three-seed access to 144 → 225, remaining mixed-sign channels and dark bound states in G, full double-three branching fractions, 2D/tilted-BH/Rydberg extensions, optimality of s = o(ε^{−1/3}), and experimental three-body-loss calibration remain explicitly open. This review preprint has not been externally peer reviewed; AI assistance disclosed; not formalized in Lean 4.

## Proof and verification status

Self-contained 37-page A4 English review preprint with four vector TikZ figures, 22 numbered equations, 11 verified references, and deterministic offline verification (checks.zip, 10.86s PASS, 91/91 named controls/mutants; --large 67.66s PASS). This review preprint has not been externally peer reviewed; not formalized in Lean 4.

## Related literature

- Experimental baseline: [arXiv:2502.02959](https://doi.org/10.1126/sciadv.adv3255) — Observation of slow relaxation due to Hilbert space fragmentation in strongly interacting Bose–Hubbard chains (Honda et al., Sci. Adv. 11, eadv3255, 2025)
- Prior work: [arXiv:2505.09346](https://doi.org/10.1103/fysk-w1vs) — Tunable Hilbert space fragmentation and extended critical regime (Lisiecki et al., Phys. Rev. B 112, 195116, 2025)
- Experimental baseline: [arXiv:2404.14896](https://doi.org/10.1038/s41586-024-08188-0) — Observation of Hilbert space fragmentation and fractonic excitations in 2D (Adler et al., Nature 636, 80–85, 2024)
- Prior work: [arXiv:2608.31165](https://arxiv.org/abs/2608.31165) — Efficient search for excitable zero-modes in constrained systems (Desaules, 2026)
- Prior work: [10.1103/PhysRevB.101.125126](https://doi.org/10.1103/PhysRevB.101.125126) — Statistical localization: From strong fragmentation to strong edge modes (Rakovszky et al., Phys. Rev. B 101, 125126, 2020)
- Related open problem: [OpenRSI](https://openrsi.foundation/openrsi-physics/commons/p/PC-004276/) — PC-4276: Robustness of quantum fragmentation under spatially dense constraint-relaxing perturbations (OpenRSI Physics Commons)
- Related open problem: [OpenRSI](https://openrsi.foundation/openrsi-physics/commons/p/PC-003768/) — PC-3768: Analytical proof of weak Hilbert space fragmentation above critical filling in finite-d dipole-conserving chains (OpenRSI Physics Commons)
