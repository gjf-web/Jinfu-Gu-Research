import Mathlib

/- State-dependent stability of the last step of Q75. All estimates below are
   imposed only on vectors reachable by short words. -/
namespace RobustOdd

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {d : ℕ} (D : Fin d → V →L[ℝ] V)

inductive Reach (x : V) : ℕ → V → Prop
  | root : Reach x 0 x
  | step {k : ℕ} {v : V} (i : Fin d) : Reach x k v → Reach x (k+1) (D i v)

lemma halfGap (ho : Odd d) (k : ℕ) :
    1/2 ≤ |1 + (d:ℝ)/2 - (k:ℝ)| := by
  obtain ⟨p, hp⟩ := ho
  rcases le_or_gt k (p+1) with hk | hk
  · have ht : (k : ℝ) ≤ (p:ℝ)+1 := by exact_mod_cast hk
    rw [hp]
    push_cast
    exact le_trans (by linarith) (le_abs_self _)
  · have ht : (p : ℝ)+2 ≤ (k : ℝ) := by exact_mod_cast (show p+2 ≤ k by omega)
    rw [hp]
    push_cast
    exact le_trans (by linarith) (neg_le_abs _)

lemma oneStep (ho : Odd d) (s : Finset (Fin d)) (v : V) (E M : ℝ)
    (he : 0 ≤ E) (hm : 0 ≤ M)
    (hT : ‖(∑ j, D j v) - (1+(d:ℝ)/2) • v‖ ≤ d*E)
    (hin : ∀ i ∈ s, ‖D i v - v‖ ≤ E)
    (hout : ∀ i ∉ s, ‖D i v‖ ≤ M) :
    ‖v‖ ≤ 4*(d:ℝ)*E + 2*d*M := by
  have hsum : ‖(∑ j, D j v) - (s.card : ℝ) • v‖ ≤ d*(E+M) := by
    have hn : ∑ j : Fin d, (if j ∈ s then v else (0:V)) = (s.card : ℝ) • v := by
      rw [← Finset.sum_filter]
      simp [Nat.cast_smul_eq_nsmul]
    rw [← hn, ← Finset.sum_sub_distrib]
    refine le_trans (norm_sum_le _ _) ?_
    have hf : ∀ i : Fin d, ‖D i v - (if i ∈ s then v else 0)‖ ≤ E+M := by
      intro i
      split_ifs with hi
      · linarith [hin i hi]
      · rw [sub_zero]
        linarith [hout i hi]
    simpa [mul_add] using (Finset.sum_le_sum (s := (Finset.univ : Finset (Fin d)))
      (fun i _ => hf i))
  have hu := norm_sub_le ((∑ j, D j v) - (s.card : ℝ) • v)
      ((∑ j, D j v) - (1+(d:ℝ)/2) • v)
  rw [sub_sub_sub_cancel_left, ← sub_smul, norm_smul, Real.norm_eq_abs] at hu
  linarith [mul_le_mul_of_nonneg_right (halfGap ho s.card) (norm_nonneg v)]

/-- Extend the constraints already imposed on the current vector. -/
lemma preserve {H e : ℝ} (i j : Fin d) (v : V)
    (hi : ‖D i v - v‖ ≤ e)
    (bound : ∀ l w, ‖D l w‖ ≤ d * ‖w‖ ∧ ‖D l w - w‖ ≤ d * ‖w‖)
    (prop : ‖D i (D j (D i v)) - D j (D i v)‖ ≤ (d+2:ℝ)*H)
    :
    ‖D i (D j v) - D j v‖ ≤ (d+2:ℝ)*H + d^2*e := by
  have hd0 : (0:ℝ) ≤ d := by positivity
  let y := v - D i v
  have hy : ‖y‖ ≤ e := by simpa [y, norm_sub_rev] using hi
  have h1 := (bound j y).1.trans (mul_le_mul_of_nonneg_left hy hd0)
  have h2 := (bound i (D j y)).2.trans (mul_le_mul_of_nonneg_left h1 hd0)
  have decom : D i (D j v) - D j v =
      (D i (D j (D i v)) - D j (D i v)) + (D i (D j y) - D j y) := by
    simp only [y, map_sub]
    abel
  rw [decom]
  refine (norm_add_le _ _).trans (add_le_add prop ?_)
  simpa only [pow_two, mul_assoc] using h2

/-- A norm estimate on words of distinct indices, even when taking adjoints
    is not continuous for the state-dependent seminorm used to get the inputs. -/
theorem obstruction (x : V) (H : ℝ) (hH : 0 ≤ H) (hd : 3 ≤ d) (ho : Odd d)
    (bound : ∀ l w, ‖D l w‖ ≤ d * ‖w‖ ∧ ‖D l w - w‖ ≤ d * ‖w‖)
    (idem : ∀ k v, k < d → Reach D x k v →
      ∀ i, ‖D i (D i v) - D i v‖ ≤ H)
    (prop : ∀ k v, k < d → Reach D x k v → ∀ i j, i ≠ j →
      ‖D i (D j (D i v)) - D j (D i v)‖ ≤ (d+2:ℝ)*H)
    (total : ∀ k v, 0 < k → k ≤ d → Reach D x k v →
      ‖(∑ j, D j v) - (1+(d:ℝ)/2) • v‖ ≤ d*H) (i : Fin d) :
    ‖D i x‖ ≤ 4*(d:ℝ)*(2*d)^d*((3*(d:ℝ)^2)^d*H) := by
  classical
  let R := 3*(d:ℝ)^2
  let E := R^d*H
  have hd' : (3:ℝ) ≤ d := by exact_mod_cast hd
  have hd0 : (0:ℝ) ≤ d := by positivity
  have hR : 1 ≤ R := by dsimp [R]; nlinarith
  have he : 0 ≤ E := by dsimp [E]; positivity
  have hm (k : ℕ) : H ≤ R^k*H := le_mul_of_one_le_left hH (one_le_pow₀ hR)
  have aux : ∀ n : ℕ, ∀ s : Finset (Fin d), ∀ v : V,
      s.card + n = d → 0 < s.card → Reach D x s.card v →
      (∀ j ∈ s, ‖D j v - v‖ ≤ R^s.card*H) →
      ‖v‖ + 4*d*E ≤ 4*d*(2*(d:ℝ))^(n+1)*E := by
    intro n
    induction n with
    | zero =>
      intro s v hs hk hr hin
      have hc : s.card = d := by omega
      have hu : s = Finset.univ := Finset.eq_univ_of_card s (by simpa using hc)
      have ht := (total s.card v hk (by omega) hr).trans
        (mul_le_mul_of_nonneg_left (hm d) hd0)
      have hout : ∀ j ∉ s, ‖D j v‖ ≤ 0 := by simp [hu]
      have h := oneStep D ho s v E 0 he le_rfl ht
        (fun j hj => by simpa [hc,E] using hin j hj) hout
      rw [pow_one]
      nlinarith [mul_nonneg (show 0 ≤ (d:ℝ)-1 by linarith) (mul_nonneg hd0 he)]
    | succ n ih =>
      intro s v hs hk hr hin
      let M := 4*d*(2*(d:ℝ))^(n+1)*E - 4*d*E
      have hM : 0 ≤ M := by
        have hp := one_le_pow₀ (show 1 ≤ 2*(d:ℝ) by linarith) (n := n+1)
        unfold M
        nlinarith [mul_nonneg (sub_nonneg.mpr hp) (mul_nonneg hd0 he)]
      have hout : ∀ j ∉ s, ‖D j v‖ ≤ M := by
        intro j hj
        have hjc : (insert j s).card = s.card + 1 := by simp [hj]
        have hjr : Reach D x (insert j s).card (D j v) := by
          rw [hjc]
          exact .step j hr
        apply le_sub_iff_add_le.mpr
        apply ih (insert j s) (D j v) (by omega) (by omega) hjr
        intro l hl
        rw [hjc]
        rcases Finset.mem_insert.mp hl with rfl | hl
        · exact (idem _ _ (by omega) hr _).trans (hm _)
        · have ht := preserve D l j v (hin l hl) bound
            (prop _ _ (by omega) hr l j (by rintro rfl; contradiction))
          apply ht.trans
          have hk' := hm s.card
          rw [pow_succ]
          have hp : (d:ℝ)+2 ≤ 2*(d:ℝ)^2 := by nlinarith
          change _ ≤ R^s.card*(3*(d:ℝ)^2)*H
          nlinarith [mul_le_mul_of_nonneg_left hk' (show 0 ≤ (d:ℝ)+2 by positivity),
            mul_le_mul_of_nonneg_right hp (hH.trans hk')]
      have ht := (total s.card v hk (by omega) hr).trans
        (mul_le_mul_of_nonneg_left (hm d) hd0)
      have hi : R^s.card*H ≤ E :=
        mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hR (by omega : s.card ≤ d)) hH
      have h := oneStep D ho s v E M he hM ht (fun j hj => (hin j hj).trans hi) hout
      unfold M at h
      rw [pow_succ _ (n+1)]
      nlinarith [mul_nonneg (show 0 ≤ (d:ℝ)-1 by linarith) (mul_nonneg hd0 he)]
  have hs : ({i} : Finset (Fin d)).card = 1 := by simp
  have h := aux (d-1) {i} (D i x) (by omega) (by omega)
    (by rw [hs]; exact .step i .root) (by
      intro j hj
      obtain rfl := Finset.mem_singleton.mp hj
      exact (idem 0 x (by omega) .root _).trans (hm _))
  rw [Nat.sub_add_cancel (by omega : 1 ≤ d)] at h
  rw [show (3*(d:ℝ)^2)^d*H = E from rfl]
  linarith [mul_nonneg hd0 he]

end RobustOdd

#print axioms RobustOdd.obstruction
