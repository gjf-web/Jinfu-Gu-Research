# Lean 4 Verification Archive — `three-player-phase-repetition`

- **Audit level**: Lean 4.19.0 verified (explicit analytic interfaces)（`逻辑无误、仅剩标准形式与策略空间分析接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j1 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `6` `.lean` source file(s) · `196` theorem/definition declaration(s)
- **Synced date**: `2027-01-01`
- **Upstream full archive**: `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/three-player-phase-repetition`

## Checked Scope and Limits

Lean 4.19.0 double-replay audit (6 modules, 196 declarations, zero `sorry`, standard axioms only) verifies:

- `PhaseModel.lean` (25): integer-cycle character equivalence `eq:factor ↔ eq:character` via Baer divisibility of `AddCircle (1 : ℝ)`.
- `WalkReduction.lean` (41): unique stack reduction `reduce`, closure rules (`eq:replace`), nonadjacent block-pair erasure (`erase_block_pair`), block encodings, and balanced-block phase-one contradiction.
- `CopyingAndClosure.lean` (13): `StandardFormPairing` interface for Haagerup's standard form, `lem:copy`, `eq:thin`, `root_removal`, `low_order_binom_tail`, `rect_completion_params`, and `theorem_A_dichotomy`.
- `AbelianSum.lean` (16): roots-of-unity orthogonality (`eq:amp`), exact cyclic & full-group binomial identities (`eq:binom`, `eq:full`), GHZ classical `≤ 3/4` vs quantum factorization, and `theorem_B_dichotomy`.
- `Hexagon.lean` (60): Appendix A complete verification — local word reductions (`eq:words`), exact angles (`eq:angles`), general complex Hilbert-space antiperiodic 6-cycle DFT bound `3√3`, gauge equivalence (`eq:gauge`), Gram matrix (`eq:gram`), partial-transpose involution (`‖D^{-1/2} W^τ D^{-1/2}‖ = 1`), `Tr D = 7/8`, and dual optimality certificate (`eq:dual`).
- `GeneralTests.lean` (41): Appendix B index-two obstruction (`eq:index`), explicit `2k` and wildcard `⊥` lifts, Cauchy–Schwarz non-perfect-play bound (`16 ≤ 3 * 4`), `lem:collision` core, `eq:collisionpower`, `A_5` abelianization triviality, and exact `G_{A_5}` length-4 fiber histogram (`32 / 12 / 2`) giving `κ_4 = 31/32` (`eq:groupbound`).

Infinite-dimensional von Neumann algebra standard form, Hilbert-space strategy spaces, and empirical-type large deviations remain explicitly isolated as typed Lean structures or theorem hypotheses (zero custom postulates).

## Bundle Contents (`lean-audit.zip`)

- `PhaseModel.lean`, `WalkReduction.lean`, `CopyingAndClosure.lean`, `AbelianSum.lean`, `Hexagon.lean`, `GeneralTests.lean`
- `audit.py` — self-contained double-replay Lean 4.19.0 verifier
- `audit.log` — full `#print axioms` verification log ending in `AUDIT_DIFF_ZERO_OK`
- `audit_report.md` — concise human-readable audit report
- `SHA256SUMS` — SHA-256 checksums for all bundle files
