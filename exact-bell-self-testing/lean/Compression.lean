import Mathlib.Data.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic

noncomputable section
open Matrix
open scoped Matrix ComplexConjugate
namespace Compression

variable {D I : Type} [Fintype D] [Fintype I]
abbrev Mat (D : Type) := Matrix D D ℂ

/-- Signed corner independence for any ordered pair of support families. -/
def Independent (P Q : I → Mat D) : Prop :=
  ∀ Z : I → Mat D, (∀ a, P a * Z a * Q a = Z a) → ∑ a, Z a = 0 → ∀ a, Z a = 0

/-- The index J can include every pair of auxiliary basis labels.
    This is uniqueness in the supported affine space, before positivity. -/
theorem slice_iff (P Q : I → Mat D) :
    Independent P Q ↔ ∀ (J : Type) (F G : J → I → Mat D),
      (∀ j a, P a * F j a * Q a = F j a) →
      (∀ j a, P a * G j a * Q a = G j a) →
      (∀ j, ∑ a, F j a = ∑ a, G j a) → F = G := by
  constructor
  · intro h J F G f g eq
    funext j a
    exact sub_eq_zero.mp (h (fun b => F j b - G j b)
      (fun b => by rw [mul_sub, sub_mul, f, g])
      (by rw [Finset.sum_sub_distrib, eq, sub_self]) a)
  · intro h Z hz hs a
    have eq := h Unit (fun _ => Z) (fun _ _ => 0) (fun _ => hz)
      (by simp) (fun _ => by simpa using hs)
    exact congrFun (congrFun eq ()) a

/-- Actual isometry invariance of the second moment, allowing a larger codomain. -/
theorem moment_isometry [DecidableEq D] {K : Type} [Fintype K]
    (V : Matrix K D ℂ) (iso : Vᴴ * V = 1) (A : Mat D) :
    trace ((V * A * Vᴴ) * (V * A * Vᴴ)) = trace (A * A) := by
  rw [show V * A * Vᴴ * (V * A * Vᴴ) = V * (A * A) * Vᴴ by
    simp only [Matrix.mul_assoc, ← Matrix.mul_assoc Vᴴ V, iso, Matrix.one_mul]]
  rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc, iso, Matrix.one_mul]

theorem norm_trace_ne (Z : Mat D) (nz : Z ≠ 0) :
    trace (Z * Zᴴ) ≠ 0 := by
  classical
  obtain ⟨i,j,h⟩ : ∃ i j, Z i j ≠ 0 := by
    by_contra! e
    exact nz (by ext x y; exact e x y)
  have pos : 0 < ∑ x, ∑ y, Complex.normSq (Z x y) :=
    Finset.sum_pos' (fun x _ => Finset.sum_nonneg fun y _ => Complex.normSq_nonneg _)
      ⟨i, Finset.mem_univ i, Finset.sum_pos' (fun y _ => Complex.normSq_nonneg _)
        ⟨j, Finset.mem_univ j, Complex.normSq_pos.mpr h⟩⟩
  intro e
  apply pos.ne'
  simpa [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Complex.re_sum,
    Complex.mul_re, Complex.normSq_apply] using congrArg Complex.re e

/-- This uses a nonzero physical cross block, with its scale already absorbed. -/
theorem cross_attack (A B Z : Mat D) (nz : Z ≠ 0) :
    trace (fromBlocks A Z Zᴴ B * fromBlocks A Z Zᴴ B) ≠
      trace (A*A) + trace (B*B) := by
  have blocks (X Y R S : Mat D) : trace (fromBlocks X Y R S) = trace X + trace S := by
    unfold trace
    rw [Fintype.sum_sum_type]
    rfl
  rw [Matrix.fromBlocks_multiply, blocks, trace_add, trace_add,
    Matrix.trace_mul_comm Zᴴ Z]
  intro e
  apply norm_trace_ne Z nz
  linear_combination (norm := ring) e / 2

theorem diagonal_attack (A H : Mat D) (sym : Hᴴ = H) (nz : H ≠ 0) :
    trace ((A+H)*(A+H)) + trace ((A-H)*(A-H)) ≠ trace (A*A) + trace (A*A) := by
  intro e
  simp only [add_mul, mul_add, sub_mul, mul_sub, trace_add, trace_sub] at e
  apply norm_trace_ne H nz
  rw [sym]
  linear_combination (norm := ring) e / 2

/-- Compression of a projection with a nonprojective corner has nonzero leakage. -/
theorem leakage {K : Type} [Fintype K]
    (V : Matrix K D ℂ) (P : Mat K) (proj : P * P = P)
    (unsharp : (Vᴴ * P * V) * (Vᴴ * P * V) ≠ Vᴴ * P * V) :
    P * V ≠ V * (Vᴴ * P * V) := by
  intro h
  apply unsharp
  calc
    _ = Vᴴ * P * (V * (Vᴴ * P * V)) := Matrix.mul_assoc _ _ _
    _ = Vᴴ * (P * P) * V := by rw [← h]; simp only [Matrix.mul_assoc]
    _ = _ := by rw [proj]
end Compression

namespace Compression
open Matrix
variable {D K : Type} [Fintype D] [DecidableEq D] [Fintype K]
/-- The two encodings of the supported operators need not agree.
    A nonzero invisible corner obstructs equality under *every* such pair. -/
theorem no_repair (A B Z : Mat D) (nz : Z ≠ 0)
    (V W : Matrix K (D ⊕ D) ℂ) (iv : Vᴴ * V = 1) (iw : Wᴴ * W = 1)
    (T : Mat (D ⊕ D)) (ideal : trace (T*T) = trace (A*A) + trace (B*B)) :
    V * fromBlocks A Z Zᴴ B * Vᴴ ≠ W * T * Wᴴ := by
  intro eq
  apply cross_attack A B Z nz
  rw [← moment_isometry V iv, eq, moment_isometry W iw, ideal]
end Compression
#print axioms Compression.slice_iff
#print axioms Compression.moment_isometry
#print axioms Compression.norm_trace_ne
#print axioms Compression.cross_attack
#print axioms Compression.diagonal_attack
#print axioms Compression.leakage
#print axioms Compression.no_repair
