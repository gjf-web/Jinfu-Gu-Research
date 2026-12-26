import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace MarkovPath
open Real
/-- Given linear separation and a higher-order entropy envelope on a
punctured interval, no finite constant can rescue a larger exponent.
No state-space claim is assumed to have been formalized here. -/
theorem obstruction (c K B a k r : ℝ) (hc : 0 < c) (hK : 0 < K)
    (hB : 0 < B) (ha : 0 < a) (hk : 1 < k * a) (hr : 0 < r)
    (I D : ℝ → ℝ)
    (bounds : ∀ t : ℝ, 0 < t → t ≤ r →
      c*t ≤ D t ∧ 0 ≤ I t ∧ I t ≤ B * t ^ k) :
    ¬ ∀ t : ℝ, 0 < t → t ≤ r → D t ≤ K * (I t) ^ a := by
  intro hyp
  let b := k*a-1
  have hb : 0 < b := by unfold b; linarith
  let L := K * B ^ a
  have hL : 0 < L := by unfold L; positivity
  let u := c / (2*L)
  have hu : 0 < u := by unfold u; positivity
  let t := min r (u ^ b⁻¹)
  have ht : 0 < t := lt_min hr (Real.rpow_pos_of_pos hu _)
  have htr : t ≤ r := min_le_left _ _
  have hsmall : t ^ b ≤ u := by
    calc
      _ ≤ (u ^ b⁻¹) ^ b := Real.rpow_le_rpow ht.le (min_le_right _ _) hb.le
      _ = u := by rw [← Real.rpow_mul hu.le, inv_mul_cancel₀ hb.ne', Real.rpow_one]
  obtain ⟨hD,hI,hup⟩ := bounds t ht htr
  have hdec : (t ^ k) ^ a = t ^ b * t := by
    rw [← Real.rpow_mul ht.le, show k*a = b+1 by unfold b; ring,
      Real.rpow_add ht, Real.rpow_one]
  have hhalf : L*u = c/2 := by unfold u; field_simp; ring
  have hh : c*t ≤ c/2*t := by
    calc
      _ ≤ D t := hD
      _ ≤ K * (I t) ^ a := hyp t ht htr
      _ ≤ K * (B*t^k)^a := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hI hup ha.le) hK.le
      _ = L * t^b * t := by rw [Real.mul_rpow hB.le (Real.rpow_nonneg ht.le _), hdec]; unfold L; ring
      _ ≤ L * u * t := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hsmall hL.le) ht.le
      _ = c/2*t := by rw [hhalf]
  nlinarith [mul_pos hc ht]
#print axioms obstruction
end MarkovPath
