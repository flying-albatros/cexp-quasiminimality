/-
# The potential form of no-escape (QWACP ⇒ WACP), and the gluing estimate

`NGEQ3.md` §7 argues that an induction on N must carry a quantitative hypothesis. That
hypothesis is a potential `V` with `|V − log‖W‖| ≤ C₀` whose derivative along solution paths is
bounded. This file proves the two abstract facts used there:

* `bounded_of_potential`: such a potential forces the path to stay bounded on a finite time
  interval. This is QWACP ⇒ WACP, in any normed space.
* `gluing_deriv_bound`: the derivative of a glued potential `φ·V₁ + (1 − φ)·V₂`. The extra term
  is `(V₁ − V₂)·φ'`. This is the "mismatch × transversal speed" term that `NGEQ3.md` §7.2 shows
  must be bounded, and it forces *tight* potentials.
-/
import Mathlib

open Set Filter Topology

namespace CexpQM

/-- **QWACP ⇒ WACP.** A path along which a potential comparable to `log‖·‖` has bounded
right derivative stays bounded on a finite interval. -/
theorem bounded_of_potential {E : Type*} [NormedAddCommGroup E] {x : ℝ → E} {V : E → ℝ}
    {v : ℝ → ℝ} {a r R C₀ K : ℝ}
    (hV : ∀ z, R ≤ ‖z‖ → |V z - Real.log ‖z‖| ≤ C₀)
    (hlarge : ∀ t ∈ Ico a r, R ≤ ‖x t‖) (hR : 0 < R)
    (hcont : ContinuousOn (fun t => V (x t)) (Ico a r))
    (hderiv : ∀ t ∈ Ico a r, HasDerivWithinAt (fun t => V (x t)) (v t) (Ici t) t)
    (hbound : ∀ t ∈ Ico a r, ‖v t‖ ≤ K) :
    ∃ B, ∀ t ∈ Ico a r, ‖x t‖ ≤ B := by
  refine ⟨Real.exp (V (x a) + |K| * (r - a) + C₀), ?_⟩
  intro t ht
  have hseg : ‖V (x t) - V (x a)‖ ≤ K * (t - a) := by
    have h := norm_image_sub_le_of_norm_deriv_right_le_segment (f := fun s => V (x s))
      (f' := v) (a := a) (b := t) (C := K)
      (hcont.mono (Icc_subset_Ico_right ht.2))
      (fun s hs => hderiv s ⟨hs.1, lt_of_lt_of_le hs.2 ht.2.le⟩)
      (fun s hs => hbound s ⟨hs.1, lt_of_lt_of_le hs.2 ht.2.le⟩) t ⟨ht.1, le_rfl⟩
    simpa using h
  have hxpos : 0 < ‖x t‖ := lt_of_lt_of_le hR (hlarge t ht)
  have h1 := hV (x t) (hlarge t ht)
  have h2 : Real.log ‖x t‖ ≤ V (x a) + |K| * (r - a) + C₀ := by
    have e1 := (abs_le.mp h1).1
    have e2 : V (x t) - V (x a) ≤ K * (t - a) := by
      have := le_abs_self (V (x t) - V (x a)); rw [Real.norm_eq_abs] at hseg; linarith
    have e3 : K * (t - a) ≤ |K| * (r - a) := by
      have hta : 0 ≤ t - a := by linarith [ht.1]
      calc K * (t - a) ≤ |K| * (t - a) := mul_le_mul_of_nonneg_right (le_abs_self K) hta
        _ ≤ |K| * (r - a) := mul_le_mul_of_nonneg_left (by linarith [ht.2]) (abs_nonneg K)
    linarith
  calc ‖x t‖ = Real.exp (Real.log ‖x t‖) := (Real.exp_log hxpos).symm
    _ ≤ Real.exp (V (x a) + |K| * (r - a) + C₀) := Real.exp_le_exp.mpr h2

/-- **Gluing estimate.** For `V = φ·V₁ + (1 − φ)·V₂` with `0 ≤ φ ≤ 1`, the derivative is a convex
combination of the derivatives of `V₁` and `V₂`, plus the mismatch term `(V₁ − V₂)·φ'`. -/
theorem gluing_deriv_bound {φ V₁ V₂ φ' v₁ v₂ K M : ℝ} (hφ0 : 0 ≤ φ) (hφ1 : φ ≤ 1)
    (hv₁ : |v₁| ≤ K) (hv₂ : |v₂| ≤ K) (hmis : |(V₁ - V₂) * φ'| ≤ M) :
    |φ' * V₁ + φ * v₁ - φ' * V₂ + (1 - φ) * v₂| ≤ K + M := by
  have e : φ' * V₁ + φ * v₁ - φ' * V₂ + (1 - φ) * v₂ =
      (φ * v₁ + (1 - φ) * v₂) + (V₁ - V₂) * φ' := by ring
  rw [e]
  have h1 : |φ * v₁ + (1 - φ) * v₂| ≤ K := by
    calc |φ * v₁ + (1 - φ) * v₂| ≤ |φ * v₁| + |(1 - φ) * v₂| := abs_add_le _ _
      _ = φ * |v₁| + (1 - φ) * |v₂| := by
          rw [abs_mul, abs_mul, abs_of_nonneg hφ0, abs_of_nonneg (show (0 : ℝ) ≤ 1 - φ by linarith)]
      _ ≤ φ * K + (1 - φ) * K := by
          have : (0 : ℝ) ≤ 1 - φ := by linarith
          gcongr
      _ = K := by ring
  calc |(φ * v₁ + (1 - φ) * v₂) + (V₁ - V₂) * φ'|
      ≤ |φ * v₁ + (1 - φ) * v₂| + |(V₁ - V₂) * φ'| := abs_add_le _ _
    _ ≤ K + M := add_le_add h1 hmis

end CexpQM
