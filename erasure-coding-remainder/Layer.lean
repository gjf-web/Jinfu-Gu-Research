import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Quantum100
open scoped RealInnerProductSpace
open Finset
/- Abstract finite-dimensional form of the variance step.
U,V are random vectors in L². f,g are second moments. m is the squared
norm of the mean of U. eps bounds the raw cross term. -/
theorem variance_pair (f g m V B e r u v t δ : ℝ)
    (hr : r ≤ 1) (ht : 0 ≤ t)
    (hm : m ≤ (1 - δ) * f) (hh : 0 ≤ V)
    (hnorm : B = 1 - f - g + 2 * e) (he : e ≤ u)
    (hcenter : B = t + (f-m) + V + 2 * v)
    (hcov : -r * ((f - m) + V) ≤ 2 * v) :
    (1 + (1-r)*δ)*f ≤ 1 - g + 2 * u := by
  have q := mul_nonneg (sub_nonneg.mpr hr)
      (show 0 ≤ f - m + V - δ * f by linarith)
  linarith only [q, ht, hnorm, he, hcenter, hcov]

#print axioms variance_pair

section Charging
variable {α : Type*}

/-- Layer-cake identity for any nonnegative decreasing loss profile
with a finite cutoff. The cumulative weights are those *after* rounding. -/
def cumMass (s : Finset α) (u : α → ℝ) (i : α → ℕ) (k : ℕ) : ℝ :=
  ∑ a ∈ s, if i a ≤ k then u a else 0

lemma tail_diff (g : ℕ → ℝ) (n j : ℕ) (hj : j ≤ n) (hn : g n = 0) :
    g j = ∑ k ∈ range n, if j ≤ k then (g k - g (k+1)) else 0 := by
  induction n generalizing g with
  | zero =>
    have : j = 0 := by omega
    simp [this, hn]
  | succ n ih =>
    by_cases e : j = n+1
    · rw [e, hn, eq_comm]
      exact sum_eq_zero (fun k hk => if_neg (by have := mem_range.mp hk; omega))
    have le : j ≤ n := by omega
    have h := ih (fun k => g k - g n) le (sub_self _)
    simp only [sub_sub_sub_cancel_right] at h
    rw [sum_range_succ, if_pos le, hn, ← h]
    ring

lemma expand_layer (s : Finset α) (u : α → ℝ) (i : α → ℕ)
    (g : ℕ → ℝ) (n : ℕ) (hn : g n = 0) (hi : ∀ a ∈ s, i a ≤ n) :
    ∑ a ∈ s, u a * g (i a) =
    ∑ k ∈ range n, cumMass s u i k * (g k - g (k+1)) := by
  simp only [cumMass, sum_mul]
  rw [sum_comm (s := range n)]
  refine sum_congr rfl ?_
  intro a ha
  rw [tail_diff g n (i a) (hi a ha) hn, mul_sum]
  refine sum_congr rfl ?_
  intro k _
  split <;> simp

theorem charge {β : Type*} (s : Finset α) (t : Finset β)
    (u : α → ℝ) (v : β → ℝ) (i : α → ℕ) (j : β → ℕ)
    (f e : α → ℝ) (g : ℕ → ℝ) (n : ℕ) (a : ℝ)
    (hu : ∀ x ∈ s, 0 ≤ u x)
    (hi : ∀ x ∈ s, i x ≤ n) (hj : ∀ y ∈ t, j y ≤ n)
    (hn : g n = 0) (hg : ∀ k < n, g (k+1) ≤ g k)
    (pair : ∀ x ∈ s, f x ≤ a * g (i x) + e x)
    (dom : ∀ k < n, a * cumMass s u i k ≤ cumMass t v j k) :
    ∑ x ∈ s, u x * f x ≤
      (∑ y ∈ t, v y * g (j y)) + ∑ x ∈ s, u x * e x := by
  calc
    _ ≤ ∑ x ∈ s, u x * (a * g (i x) + e x) :=
      sum_le_sum (fun x hx => mul_le_mul_of_nonneg_left (pair x hx) (hu x hx))
    _ = a * (∑ x ∈ s, u x * g (i x)) + ∑ x ∈ s, u x * e x := by
      rw [mul_sum, ← sum_add_distrib]
      exact sum_congr rfl (fun x _ => by ring)
    _ ≤ _ := by
      apply add_le_add_right
      rw [expand_layer s u i g n hn hi, expand_layer t v j g n hn hj, mul_sum]
      refine sum_le_sum ?_
      intro k hk
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (dom k (mem_range.mp hk))
        (sub_nonneg.mpr (hg k (mem_range.mp hk)))

end Charging

#print axioms charge
/-- Rounding from t=1,...,T to floor(r*t) incurs the prefix factor 1/r.
The last index T is allowed also when T=0. -/
lemma floor_count (T k : ℕ) (r : ℝ) (hr : 0 ≤ r) :
    r * ((range T).filter (fun t : ℕ => ⌊r * ((t : ℝ)+1)⌋₊ ≤ k)).card ≤ (k : ℝ)+1 := by
  let S := (range T).filter (fun t : ℕ => ⌊r * ((t : ℝ)+1)⌋₊ ≤ k)
  change r * S.card ≤ (k : ℝ)+1
  by_cases h : S.Nonempty
  · let m := S.max' h
    have hm : m ∈ S := max'_mem _ _
    have hak : ⌊r * ((m:ℝ)+1)⌋₊ < k+1 := Nat.lt_succ_of_le (mem_filter.mp hm).2
    have hx := (Nat.floor_lt (mul_nonneg hr (show 0 ≤ (m:ℝ)+1 by positivity))).mp hak
    have hc : S.card ≤ m+1 := by
      have g : S ⊆ range (m+1) :=
        fun i hi => mem_range.mpr (Nat.lt_succ_of_le (le_max' _ i hi))
      simpa using card_le_card g
    have h' : (S.card : ℝ) ≤ (m : ℝ) + 1 := by exact_mod_cast hc
    push_cast at hx
    exact (mul_le_mul_of_nonneg_left h' hr).trans hx.le
  · rw [not_nonempty_iff_eq_empty.mp h]
    simp
    positivity

#print axioms floor_count
end Quantum100
