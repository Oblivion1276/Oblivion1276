import Mathlib

/- Candidate elementary lemmas only; not checked in the authoring runtime.
   No claim about the continuum Yang–Mills problem. -/
namespace YangMillsTemporal

theorem relative_transport {G : Type*} [Group G] (a b s t : G) :
    (s * a * t⁻¹) * (s * b * t⁻¹)⁻¹ = s * (a * b⁻¹) * s⁻¹ := by
  group

-- A conjugation-invariant observable (e.g. a matrix trace) sees the same loop.
theorem observable_invariant {G R : Type*} [Group G] (f : G → R)
    (hf : ∀ s w, f (s * w * s⁻¹) = f w) (a b s t : G) :
    f ((s * a * t⁻¹) * (s * b * t⁻¹)⁻¹) = f (a * b⁻¹) := by
  rw [relative_transport, hf]

-- Pointwise support lemma for a nonnegative spectral weight.
-- The analytic extension to measures is a separate theorem in the paper.
theorem positive_weight_iff (m w : ℝ) (hm : 0 < m) :
    0 < m * w ↔ 0 < w := by
  constructor
  · intro hp
    by_contra hn
    have hw : w ≤ 0 := le_of_not_gt hn
    have hz : m * w ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (le_of_lt hm) hw
    exact (not_lt_of_ge hz) hp
  · intro hw
    exact mul_pos hm hw

theorem echo_weight_positive (lam d : ℝ) (hl : 0 ≤ lam) (hd : 0 ≤ d) :
    0 < 1 + lam * d := by
  have h := mul_nonneg hl hd
  linarith

theorem echo_support (lam d w : ℝ) (hl : 0 ≤ lam) (hd : 0 ≤ d) :
    0 < (1 + lam * d) * w ↔ 0 < w :=
  positive_weight_iff _ _ (echo_weight_positive lam d hl hd)

-- A stable two-mode stiffness matrix has positive determinant.
theorem stable_stiffness_det (k m2 : ℝ) (hk : 0 < k) (hm : 0 < m2) :
    0 < k * (k + m2) - k * k := by
  have h := mul_pos hk hm
  nlinarith
end YangMillsTemporal
