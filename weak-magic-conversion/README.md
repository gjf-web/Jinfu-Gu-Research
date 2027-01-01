# How many copies of a fixed pure magic block can a weak pure source yield under adaptive stabilizer operations, and what happens when the target also becomes weak?

弱魔态到纯非稳定子块的最优渐近转换率、CS/CCZ 可加性与整数阶梯律

**[Weak magic conversion: regularized measurement entropy and an integer staircase](https://gjf-web.github.io/Jinfu-Gu-Research/weak-magic-conversion/)**

Jinfu Gu · Research monograph preprint (30 A4 pp.)

[Read the PDF](https://gjf-web.github.io/Jinfu-Gu-Research/papers/weak-magic-conversion.pdf) · [Verification checks](checks.zip) · [Cite this preprint](https://gjf-web.github.io/Jinfu-Gu-Research/weak-magic-conversion/#cite) · [BibTeX](citation.bib) · [Machine-readable record](record.json)

First displayed 2026-12-27 · Updated 2027-01-02 (UTC+8) · [Public edition history](https://gjf-web.github.io/Jinfu-Gu-Research/timeline/#weak-magic-conversion)

## Result

For any fixed pure m-qubit nonstabilizer target Phi, the optimal conversion rate divided by h(p) tends uniformly in the source phase to 1/s_1(Phi), where s_1 is the regularized minimum Shannon entropy in a common Pauli basis (proven via AGSP right-continuity). We establish exact joint-basis additivity at orders 1, 2, and infinity for arbitrary products of pure qubits, CS, and CCZ states (coefficients 2/3 for CS and 1/2 for CCZ). For simultaneously moving qubit targets (p, q) -> (0, 0), the rescaled rate obeys an integer-staircase law floor(rho)/rho with jump discontinuities at integers d >= 2, paired with a matching tower-free simultaneous finite-length window 1 << np <= L^{1/16}.

## Scope

Pure i.i.d. inputs under adaptive stabilizer operations with no catalyst and unrestricted Clifford/table workspace. Theorem A and B extend the December 2026 single-qubit note (preserved alongside its historical Assignment.lean base) to arbitrary fixed pure m-qubit targets and CS/CCZ products; Theorem C establishes the moving-target integer staircase and simultaneous finite window. The critical strip K = dL + O(1), the d = 1 left gap L <= K < L + 100 log L, fixed non-weak pairs such as R(|T> -> |H>), general entangled-block additivity, and a polynomial-time construction for the signed two-lift allocation (Lemma 5) remain open.

## Historical base file

`Assignment.lean` is retained unchanged from the preliminary December 2026 single-qubit edition. The revised 30-page monograph is verified analytically and with `checks.zip` (`verify.py`, 68/68 zero-float named mutants, `PASS`).

[Theorem statements](https://gjf-web.github.io/Jinfu-Gu-Research/theorems/#weak-magic-conversion) · [Problem sources and related literature](https://gjf-web.github.io/Jinfu-Gu-Research/sources/#weak-magic-conversion) · [Browse research questions](https://gjf-web.github.io/Jinfu-Gu-Research/questions/)
