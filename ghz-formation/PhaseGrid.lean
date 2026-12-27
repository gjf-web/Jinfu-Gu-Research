import Mathlib

/- Integer comparisons for the W-state phase grid after clearing denominators.
   The identification of this expression with a squared norm is analytical. -/
namespace PhaseGrid

def mass (n t : ℕ) : ℕ :=
  t * 8^n * ∑ j ∈ Finset.range (n + 1),
    (if t ∣ j then n.choose j * 12^(n-j) else 0)

def below (n t b : ℕ) : Prop :=
  1000 * mass n t < b * 9^n * 12^n
instance (n t b : ℕ) : Decidable (below n t b) := by unfold below; infer_instance

set_option maxRecDepth 10000 in
set_option maxHeartbeats 1500000 in
theorem starts : below 8 2 934 ∧ below 12 4 997 ∧ below 18 8 961 ∧
    below 24 16 948 ∧ below 32 32 739 := by decide +kernel

theorem previous : (9:ℕ)^11 < 4*8^11 ∧ (9:ℕ)^17 < 8*8^17 ∧
    (9:ℕ)^23 < 16*8^23 := by decide

theorem tail_step (t : ℕ) (ht : 32 ≤ t) :
    (t+1) * 8 * (12^(t+1)+1) < t*9*12*(12^t+1) := by
  have h : (t+1)*8 < t*9 := by omega
  have v := Nat.mul_lt_mul_of_pos_right h (show 0 < 12^(t+1)+1 by positivity)
  rw [pow_succ] at v
  exact v.trans_le (by nlinarith)

#print axioms starts
#print axioms previous
#print axioms tail_step
end PhaseGrid
