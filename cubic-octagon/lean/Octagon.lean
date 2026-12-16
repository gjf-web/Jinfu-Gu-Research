import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

noncomputable section
namespace Octagon
open Finset

def edges (t : ℕ) : ℝ := 420 * (t : ℝ) + 12
def vertices (t : ℕ) : ℕ := 280*t + 8
def score (t : ℕ) (a u v : ℝ) :=
  ((edges t - 16)*a + 8*u + 8*v) / edges t

/-- The contribution of each of the three root classes is explicit. -/
theorem count {E : Type} [Fintype E] (t : ℕ) (f : E → ℝ)
    (a u v : ℝ) (r s w : E → ℝ)
    (part : ∀ i, f i = r i*a + s i*u + w i*v)
    (num : ∑ i, r i = edges t-16) (on : ∑ i, s i = 8) (off : ∑ i, w i = 8) :
    (∑ i, f i)/edges t = score t a u v := by
  simp_rw [part, Finset.sum_add_distrib, ← Finset.sum_mul, num, on, off, score]

theorem reduce (t : ℕ) (a u v : ℝ) :
    score t a u v = a + 8*(u+v-2*a)/edges t := by
  have hm : 0 < edges t := by unfold edges; positivity
  unfold score
  field_simp
  ring

/-- The two gates allow new samples. They need not approximate each other. -/
theorem localize {Θ : Type} (a p q : Θ → ℝ) (coarse mid box : Θ → Prop)
    (h0 : ∀ x, ¬ coarse x → a x ≤ 0.8168)
    (h1 : ∀ x, coarse x → a x ≤ p x + 0.000031072)
    (g1 : ∀ x, coarse x → 0.816841 ≤ p x → mid x)
    (h2 : ∀ x, mid x → a x ≤ q x + 0.00000023430)
    (g2 : ∀ x, mid x → 0.8168763 ≤ q x → box x) :
    ∀ x, 0.816876535 ≤ a x → box x := by
  intro x hx
  have hc : coarse x := by by_contra hn; linarith [h0 x hn]
  have hh := g1 x hc (by linarith [h1 x hc])
  exact g2 x hh (by linarith [h2 x hh])

theorem comparison {Θ : Type} (a u v : Θ → ℝ) (box : Θ → Prop)
    (center opt : Θ) (ach : 0.8168765648 ≤ a center)
    (best : ∀ x, a x ≤ a opt)
    (loc : ∀ x, 0.816876535 ≤ a x → box x)
    (joint : ∀ x, box x → a x + 4*(u x + v x - 2*a x) < 0.81686)
    (upper : ∀ x, u x ≤ 1 ∧ v x ≤ 1) :
    score 1 (a opt) (u opt) (v opt) < a opt - 23/300000000 ∧
    ∀ t : ℕ, 262144 ≤ t → ∀ x,
      score t (a x) (u x) (v x) < a opt - 0.00003312/edges t := by
  have lo : 0.8168765648 ≤ a opt := ach.trans (best center)
  constructor
  · have hh := joint opt (loc opt (by linarith))
    unfold score edges
    norm_num
    linarith
  intro t ht x
  have m : 110100492 ≤ edges t := by
    unfold edges
    have h : (262144 : ℝ) ≤ t := by exact_mod_cast ht
    linarith
  have pos : 0 < edges t := by linarith
  rw [reduce]
  rw [lt_sub_iff_add_lt, add_assoc, ← add_div, ← lt_sub_iff_add_lt', div_lt_iff₀ pos]
  by_cases hx : 0.816876535 ≤ a x
  · have hh := joint x (loc x hx)
    have z := mul_nonneg (sub_nonneg.mpr (best x)) (show 0 ≤ edges t - 2 by linarith)
    nlinarith
  · have z := mul_nonneg (show 0 ≤ 0.816876535 - a x by linarith)
          (show 0 ≤ edges t - 16 by linarith)
    have y := mul_nonneg (show 0 ≤ a opt - 0.8168765648 by linarith) pos.le
    nlinarith [(upper x).1, (upper x).2]

theorem witness_size : vertices 262144 = 73400328 ∧ edges 262144 = 110100492 := by
  norm_num [vertices, edges]

end Octagon

namespace Octagon
/-- A continuous gate with a finite nonnegative control net must have a live
    contributing control, even on faces where some weights vanish. -/
theorem live {I : Type} [Fintype I] (f w : I → ℝ) (t : ℝ)
    (pos : ∀ i, 0 ≤ w i) (one : ∑ i, w i = 1)
    (high : t < ∑ i, w i * f i) : ∃ i, 0 < w i ∧ t < f i := by
  by_contra! none
  have h : ∑ i, w i * f i ≤ ∑ i, w i * t := by
    apply Finset.sum_le_sum
    intro i _
    rcases (pos i).eq_or_lt with e | l
    · simp [← e]
    exact mul_le_mul_of_nonneg_left (none i l) l.le
  rw [← Finset.sum_mul, one, one_mul] at h
  exact (not_lt.mpr h) high

/-- Independent optimizers for the tree and the graph. The two extrema only
    enter by their characteristic inequalities. -/
theorem both {Θ : Type} (a u v p q : Θ → ℝ) (coarse mid box : Θ → Prop)
    (h0 : ∀ x, ¬ coarse x → a x ≤ 0.8168)
    (h1 : ∀ x, coarse x → a x ≤ p x + 0.000031072)
    (g1 : ∀ x, coarse x → 0.816841 ≤ p x → mid x)
    (h2 : ∀ x, mid x → a x ≤ q x + 0.00000023430)
    (g2 : ∀ x, mid x → 0.8168763 ≤ q x → box x)
    (joint : ∀ x, box x → a x + 4*(u x + v x - 2*a x) < 0.81686)
    (upper : ∀ x, u x ≤ 1 ∧ v x ≤ 1)
    (center : Θ) (ach : 0.8168765648 ≤ a center) :
    ∀ opt, (∀ x, a x ≤ a opt) →
      score 1 (a opt) (u opt) (v opt) < a opt - 23/300000000 ∧
      ∀ x, score 262144 (a x) (u x) (v x) < a opt - 3/10000000000000 := by
  intro opt best
  obtain ⟨fixed,free⟩ := comparison a u v box center opt ach best
    (localize a p q coarse mid box h0 h1 g1 h2 g2) joint upper
  refine ⟨fixed, fun x => ?_⟩
  exact (free 262144 le_rfl x).trans (by
    apply sub_lt_sub_left
    norm_num [edges])
end Octagon
#print axioms Octagon.count
#print axioms Octagon.reduce
#print axioms Octagon.localize
#print axioms Octagon.comparison
#print axioms Octagon.witness_size
#print axioms Octagon.live
#print axioms Octagon.both
