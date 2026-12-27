import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring

/- Q43. Arithmetic of the vector Xi in a fixed pair of occupied slots.
   The legs are indexed by some (some i) for main position i, some none
   for carrier 1, and none for carrier 2. All claims are about coordinates
   over ZMod r. No partial trace or von Neumann entropy is formalized. -/

namespace Slots43

abbrev Leg (h : ℕ) := Option (Option (Fin h))
abbrev Input (h r : ℕ) := (Fin h → ZMod r) × ZMod r

variable {h r : ℕ}

/-- The actual physical coordinates, before using the parity identity. -/
def physical (p : Input h r) : Leg h → ZMod r
  | some (some i) => p.1 i + p.2
  | some none => p.2
  | none => (∑ i, p.1 i) + (↑(h + 1 : ℕ) : ZMod r) * p.2

/-- All physical coordinates except the one that is traced out. -/
def retained (lost : Leg h) (p : Input h r) : {j // j ≠ lost} → ZMod r :=
  fun j => physical p j.val

private def signed (j : Leg h) (v : ZMod r) : ZMod r :=
  match j with
  | none => -v
  | some _ => v

private theorem signed_injective (j : Leg h) :
    Function.Injective (signed (r := r) j) := by
  intro x y eq
  cases j <;> simpa [signed] using eq

/-- The second carrier is the sum of the first carrier and all main legs. -/
theorem parity (p : Input h r) :
    physical p none = physical p (some none) + ∑ i : Fin h, physical p (some (some i)) := by
  simp [physical, Finset.sum_add_distrib, nsmul_eq_mul]
  ring

private theorem zero_sum (p : Input h r) :
    ∑ j : Leg h, signed j (physical p j) = 0 := by
  rw [Fintype.sum_option, Fintype.sum_option]
  change -physical p none + (physical p (some none) +
    ∑ i : Fin h, physical p (some (some i))) = 0
  rw [← parity, neg_add_cancel]

/-- Given every surviving coordinate, parity determines the omitted one. -/
theorem recover_omitted (lost : Leg h) {p q : Input h r}
    (eq : retained lost p = retained lost q) :
    physical p lost = physical q lost := by
  have rest :
      ∑ j ∈ Finset.univ.erase lost, signed j (physical p j) =
      ∑ j ∈ Finset.univ.erase lost, signed j (physical q j) := by
    refine Finset.sum_congr rfl ?_
    intro j hj
    exact congrArg (signed j) (congrFun eq ⟨j, (Finset.mem_erase.mp hj).1⟩)
  have hp := zero_sum p
  have hq := zero_sum q
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ lost), rest] at hp
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ lost)] at hq
  exact signed_injective lost (add_left_cancel (hp.trans hq.symm))

/-- No primality or coprimality is needed to recover the full input. -/
theorem retained_injective (lost : Leg h) :
    Function.Injective (retained (r := r) lost) := by
  intro p q eq
  have same (j : Leg h) : physical p j = physical q j := by
    by_cases hj : j = lost
    · subst j
      exact recover_omitted lost eq
    exact congrFun eq ⟨j, hj⟩
  have hz : p.2 = q.2 := same (some none)
  refine Prod.ext (funext fun i => ?_) hz
  have e : p.1 i + p.2 = q.1 i + q.2 := same (some (some i))
  rw [hz] at e
  exact add_right_cancel e

/-- Uniform (u,z) gives uniform surviving physical coordinates for every r > 0. -/
theorem retained_bijective [NeZero r] (lost : Leg h) :
    Function.Bijective (retained (r := r) lost) := by
  refine (Fintype.bijective_iff_injective_and_card _).mpr ⟨retained_injective lost, ?_⟩
  have count : Fintype.card {j // j ≠ lost} = h + 1 := by
    rw [Fintype.card_subtype_compl (fun j => j = lost)]
    simp [Leg]
  rw [Fintype.card_prod, Fintype.card_fun, Fintype.card_fun, count, Fintype.card_fin, pow_succ]

/-- With u fixed, equality on the traced-out coordinate forces z = z'.
    Only the second-carrier case uses coprimality. -/
theorem lock_z (cop : Nat.Coprime (h + 1) r) (u : Fin h → ZMod r) (lost : Leg h) :
    Function.Injective (fun z : ZMod r => physical (u,z) lost) := by
  intro z w eq
  cases lost with
  | none =>
    have unit := (ZMod.isUnit_iff_coprime (h + 1) r).mpr cop
    exact unit.mul_right_inj.mp (add_left_cancel eq)
  | some leg =>
    cases leg with
    | none => exact eq
    | some i => exact add_left_cancel eq

/-- The rank rounding rule of the construction supplies this coprimality. -/
theorem lock_z_of_rank (rank : r % (h + 1) = 1) (u : Fin h → ZMod r) (lost : Leg h) :
    Function.Injective (fun z : ZMod r => physical (u,z) lost) := by
  apply lock_z
  rw [Nat.coprime_iff_gcd_eq_one, Nat.gcd_rec, rank, Nat.gcd_one_left]

/-- The coordinates of all references and one main input, needed for insertion. -/
theorem references_and_target (i : Fin h) :
    Function.Bijective (fun p : Input h r => (p.1, physical p (some (some i)))) := by
  constructor
  · intro p q eq
    have hu := congrArg Prod.fst eq
    change p.1 = q.1 at hu
    have hz : p.1 i + p.2 = q.1 i + q.2 := congrArg Prod.snd eq
    rw [hu] at hz
    exact Prod.ext hu (add_left_cancel hz)
  · rintro ⟨u,v⟩
    exact ⟨(u,v-u i), Prod.ext rfl (add_sub_cancel _ _)⟩

/-- Count the pairs of basis summands contributing to a matrix entry after
    identifying the labels on the discarded systems. The common squared
    amplitude r^(-(h+1)) is left out of this integer count. -/
def pairCount {P K D : Type} [Fintype P] [DecidableEq K] [DecidableEq D]
    (keep : P → K) (discard : P → D) (x y : K) : ℕ :=
  Fintype.card {b : P × P //
    keep b.1 = x ∧ keep b.2 = y ∧ discard b.1 = discard b.2}

private theorem pairCount_eq {P K D : Type} [Fintype P] [DecidableEq K] [DecidableEq D]
    {keep : P → K} {discard : P → D} (hk : Function.Bijective keep)
    (hd : Function.Injective discard) (x y : K) :
    pairCount keep discard x y = if x = y then 1 else 0 := by
  unfold pairCount
  by_cases he : x = y
  · rw [if_pos he]
    subst y
    obtain ⟨u, hu⟩ := hk.surjective x
    apply Fintype.card_eq_one_iff.mpr
    refine ⟨⟨(u,u),hu,hu,rfl⟩, ?_⟩
    rintro ⟨⟨p,q⟩,hp,hq,_⟩
    exact Subtype.ext (Prod.ext (hk.injective (hp.trans hu.symm))
      (hk.injective (hq.trans hu.symm)))
  · rw [if_neg he]
    apply Fintype.card_eq_zero_iff.mpr
    constructor
    rintro ⟨⟨p,q⟩,hp,hq,eq⟩
    exact he (hp.symm.trans ((congrArg keep (hd eq)).trans hq))

/-- Discard all references and one physical leg. Each diagonal entry of the
    remaining physical coordinates receives one pair and the others none. -/
theorem physical_pair_count [NeZero r] (cop : Nat.Coprime (h + 1) r)
    (lost : Leg h) (x y : {j // j ≠ lost} → ZMod r) :
    pairCount (retained lost) (fun p => (p.1, physical p lost)) x y =
      if x = y then 1 else 0 := by
  refine pairCount_eq (retained_bijective lost) ?_ x y
  rintro ⟨u,z⟩ ⟨v,w⟩ eq
  change (u, physical (u,z) lost) = (v, physical (v,w) lost) at eq
  obtain ⟨hu, hz⟩ := Prod.mk.inj eq
  subst v
  exact Prod.ext rfl (lock_z cop u lost hz)

/-- Keep all references and one target, the marginal used for insertion.
    Discard the carriers and all other main legs. This count needs no
    coprimality hypothesis. -/
theorem target_pair_count [NeZero r] (i : Fin h) (x y : Input h r) :
    pairCount (fun p => (p.1, physical p (some (some i))))
      (retained (some (some i))) x y = if x = y then 1 else 0 := by
  exact pairCount_eq (references_and_target i) (retained_injective _) x y

#print axioms parity
#print axioms recover_omitted
#print axioms retained_injective
#print axioms retained_bijective
#print axioms lock_z
#print axioms lock_z_of_rank
#print axioms references_and_target
#print axioms physical_pair_count
#print axioms target_pair_count

end Slots43
