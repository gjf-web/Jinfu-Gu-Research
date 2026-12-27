import Scrooge.Quantum100.ActivationFull

noncomputable section
open scoped Matrix ComplexOrder
open Finset
namespace Q79.Wire
set_option synthInstance.maxSize 8192
set_option maxHeartbeats 1400000

/-- Inverse Pauli-coordinate expansion of a trace-one Hermitian matrix. -/
def qubitOf (v : Bloch) : QubitMatrix :=
  !![⟨(1 + v 2)/2, 0⟩, ⟨v 0/2, -(v 1/2)⟩;
     ⟨v 0/2, v 1/2⟩, ⟨(1 - v 2)/2, 0⟩]

lemma recover {A : QubitMatrix} (h : A.PosSemidef) (t : A.trace = 1) :
    qubitOf (coordinates A) = A := by
  have z (i j : Fin 2) := h.isHermitian.apply i j
  have a := congrArg Complex.re (z 0 1)
  have b := congrArg Complex.im (z 0 1)
  have c := congrArg Complex.im (z 0 0)
  have d := congrArg Complex.im (z 1 1)
  have e := congrArg Complex.re t
  simp [Complex.star_def,Matrix.trace,Fin.sum_univ_two] at a b c d e
  have vec (x y w : ℝ) : ![x,y,w] 2 = w := rfl
  ext i j
  apply Complex.ext
  all_goals fin_cases i <;> fin_cases j <;>
    simp only [coordinates, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Fin.sum_univ_two] <;>
    norm_num [vec,qubitOf,coordinates,px,py,pz, Matrix.trace, Matrix.mul_apply, Fin.sum_univ_two,
      Complex.mul_re, Complex.mul_im] <;> linarith

lemma purity (v : Bloch) :
    ((qubitOf v * qubitOf v).trace).re = (1 + ∑ i, (v i)^2) / 2 := by
  norm_num [qubitOf, Matrix.trace, Matrix.mul_apply, Fin.sum_univ_two,
    Fin.sum_univ_three, Complex.mul_re]
  ring

def PureQ (A : QubitMatrix) :=
  A.PosSemidef ∧ A.trace = 1 ∧ A*A = A ∧ ∀ i, (coordinates A i)^2 ≠ 1

lemma pure_coordinates {A : QubitMatrix} (h : PureQ A) : PureMagic (coordinates A) := by
  obtain ⟨p,t,q,m⟩ := h
  have e := purity (coordinates A)
  rw [recover p t,q,t,Complex.one_re] at e
  have b : ∑ i, (coordinates A i)^2 = 1 := by linarith
  refine ⟨b,fun i => ?_⟩
  have l : (coordinates A i)^2 ≤ 1 := by
    exact (single_le_sum (f := fun j => (coordinates A j)^2)
      (fun _ _ => sq_nonneg _) (mem_univ i)).trans b.le
  have a := l.lt_of_ne (m i)
  nlinarith [sq_abs (coordinates A i)]

lemma distance (x y : Bloch) :
    qubitDistance (qubitOf x) (qubitOf y) =
      Real.sqrt (∑ i, (x i - y i)^2) / 2 := by
  let r := Real.sqrt (∑ i, (x i - y i)^2) / 2
  have hr : 0 ≤ r := by unfold r; positivity
  have hs : r^2 = (∑ i, (x i - y i)^2) / 4 := by
    unfold r
    rw [div_pow, Real.sq_sqrt (sum_nonneg fun _ _ => sq_nonneg _)]
    norm_num
  have hp := bell_psd_scale (Matrix.PosSemidef.one : (1 : QubitMatrix).PosSemidef) hr
  have hsq : ((r : ℂ) • (1 : QubitMatrix)) ^ 2 =
      (qubitOf x - qubitOf y)ᴴ * (qubitOf x - qubitOf y) := by
    rw [sq, Matrix.smul_mul, Matrix.mul_smul, smul_smul, ← sq, ← Complex.ofReal_pow,
      hs, Matrix.one_mul]
    ext i j
    apply Complex.ext
    all_goals fin_cases i <;> fin_cases j <;>
      simp only [Matrix.smul_apply,smul_eq_mul,Complex.mul_re,Complex.mul_im,
        Complex.ofReal_re,Complex.ofReal_im] <;>
      norm_num [qubitOf, Matrix.conjTranspose_apply, Complex.star_def,
        Matrix.mul_apply, Matrix.one_apply, Fin.sum_univ_two, Fin.sum_univ_three,
        Complex.mul_re,Complex.mul_im] <;> ring
  rw [qubitDistance, ← hp.eq_sqrt_of_sq_eq _ hsq, Matrix.trace_smul, Matrix.trace_one]
  simp [r]

variable {J : Type} [Fintype J] [DecidableEq J]

def TraceBound (a : Op J) (S : Region J) :=
  Mixed a ∧ Populated a S ∧
    ∀ A, PureQ A → ∃ δ : ℝ, 0 < δ ∧
      ∀ B : QubitMatrix, B.PosSemidef → B.trace = 1 →
        Forward a S (coordinates B) → δ ≤ qubitDistance A B

theorem trace_blocked {a : Op J} {S : Region J} (b : IsBound a S) : TraceBound a S := by
  refine ⟨b.1,b.2.1,fun A h => ?_⟩
  obtain ⟨δ,d,k⟩ := b.2.2 _ (pure_coordinates h)
  refine ⟨δ/2,by positivity,fun B p t f => ?_⟩
  obtain ⟨i,l⟩ := k _ f
  have e := distance (coordinates A) (coordinates B)
  rw [recover h.1 h.2.1,recover p t] at e
  rw [e]
  apply div_le_div_of_nonneg_right _ (by norm_num)
  refine l.trans ?_
  rw [← Real.sqrt_sq_eq_abs]
  exact Real.sqrt_le_sqrt (single_le_sum (f := fun j => (coordinates A j - coordinates B j)^2)
    (fun _ _ => sq_nonneg _) (mem_univ i))

/-- One metric on both sides of the separation. Neither resource depends on ε. -/
theorem fixed_pair_trace :
    TraceBound site8.ρ spinWords ∧ PureQ hadamardPlus ∧
    ∃ (I : Type) (_ : Fintype I) (_ : Nonempty I) (_ : DecidableEq I)
      (s : Stack I) (S : Region I), Built site8 165888 s ∧ Layout 165888 s S ∧
      let σ := bellSigma (s.P 76897)
      TraceBound σ (both S tailWords) ∧ JointSuccess (phiProjector I) s.A σ := by
  obtain ⟨a,m,p,t,q,I,f,e,d,s,S,b,l,h,j⟩ := fixed_pair
  refine ⟨trace_blocked a,⟨p,t,q,fun i => ?_⟩,I,f,e,d,s,S,b,l,trace_blocked h,j⟩
  have u := m.2 i
  have v := pow_lt_pow_left₀ u (abs_nonneg _) (by decide : (2:ℕ) ≠ 0)
  rw [sq_abs,one_pow] at v
  exact v.ne

#print axioms recover
#print axioms pure_coordinates
#print axioms distance
#print axioms trace_blocked
#print axioms fixed_pair_trace
end Q79.Wire
