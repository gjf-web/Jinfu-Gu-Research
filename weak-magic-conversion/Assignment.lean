import Mathlib
/- A certificate at one output position, with the primary block and the
   auxiliary slots treated as one set of possible senders.  A sender
   marked as active supplies its bit even if that bit is zero. -/
namespace Assignment
open Finset

theorem erase {ι : Type*} [Fintype ι] (on : ι → Prop) [DecidablePred on]
    (unique : ∃! j, on j) (bit outcome : ι → ZMod 2) :
    let e := fun i => if on i then (1 : ZMod 2) else 0
    let old := fun i => e i * bit i
    let v := ∑ i, old i
    (∑ i, e i) = 1 ∧ (∀ i, old i = e i * v) ∧
      (∑ i, outcome i * old i) + (∑ i, (outcome i * e i) * v) = 0 := by
  classical
  obtain ⟨j, hj, only⟩ := unique
  intro e old v
  have hoff (i : ι) (hi : i ≠ j) : e i = 0 := by
    exact if_neg (fun h => hi (only i h))
  have hon : e j = 1 := if_pos hj
  have hv : v = old j := by
    apply Finset.sum_eq_single_of_mem j (mem_univ j)
    intro i _ hi
    simp [old, hoff i hi]
  have he (i : ι) : old i = e i * v := by
    by_cases hi : i = j
    · subst i; rw [hon, one_mul, hv]
    · simp [old, hoff i hi]
  refine ⟨?_, he, ?_⟩
  · rw [Finset.sum_eq_single_of_mem j (mem_univ j) (fun i _ hi => hoff i hi), hon]
  · have eq : (∑ i, outcome i * old i) = (∑ i, (outcome i * e i) * v) :=
      Finset.sum_congr rfl fun i _ => by rw [he i, mul_assoc]
    rw [eq]
    generalize (∑ i, (outcome i * e i) * v) = x
    revert x
    decide
#print axioms erase
end Assignment
