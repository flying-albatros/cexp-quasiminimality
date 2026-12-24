/-
# Confinement around a *moving* centre: the tight-gluing estimate

`NGEQ3.md` §7.2 shows that gluing potentials near a positive-dimensional bad stratum fails
unless the local potential matches `log‖W‖` to `O(1/‖W‖)`. `PINNING.md` §6 proposes
the remedy: near a fold the path belongs to a small cluster of nearly colliding solutions, so
centre the confinement potential on the **cluster centre** `c(t)`, which moves.

This file proves the analytic core. Put

  `g(z, s) = log‖z‖ − φ(z − s)·(log‖z‖ − log‖s‖)`,

with `φ` a bump equal to `1` on `‖w‖ ≤ ε` and to `0` on `‖w‖ ≥ 2ε`. Along a path `x(t)` that is
`3ε`-close to a moving centre `c(t)`, the derivative of `t ↦ g(x t, c t)` is bounded by

  `C + C_c + 6εM(C + 2C_c)`,

provided:
* the path has linear speed `‖x'‖ ≤ C‖x‖` *outside the core* `‖x − c‖ ≥ ε` (inside the core
  there is no condition at all);
* the centre has linear speed `‖c'‖ ≤ C_c‖c‖`.

The mismatch `|log‖x‖ − log‖c‖| ≤ 6ε/‖x‖` (`abs_log_norm_sub_le`) is what makes the
gluing tight.
-/
import CexpQM.Confinement

open Set Filter Topology Metric

namespace CexpQM

/-- The moving-centre potential. -/
noncomputable def mcG (φ : ℂ → ℝ) (z s : ℂ) : ℝ :=
  Real.log ‖z‖ - φ (z - s) * (Real.log ‖z‖ - Real.log ‖s‖)

/-- Inside the core the bump is locally constant, so its derivative vanishes. -/
theorem fderiv_bump_eq_zero_of_core {φ : ℂ → ℝ} {ε : ℝ} (hφ1 : ∀ w, ‖w‖ ≤ ε → φ w = 1)
    {w : ℂ} (hw : ‖w‖ < ε) : fderiv ℝ φ w = 0 := by
  have hopen : IsOpen {u : ℂ | ‖u‖ < ε} := isOpen_lt continuous_norm continuous_const
  have hev : φ =ᶠ[𝓝 w] fun _ => (1 : ℝ) := by
    filter_upwards [hopen.mem_nhds hw] with u hu
    exact hφ1 u (le_of_lt hu)
  rw [hev.fderiv_eq]
  exact fderiv_const_apply _

/-- **Tight-gluing estimate for a moving centre.** -/
theorem mcG_hasDerivWithinAt_bound {φ : ℂ → ℝ} {ε M C Cc : ℝ} {x c : ℝ → ℂ} {x' c' : ℂ}
    {t : ℝ} (hε : 0 < ε) (hM : 0 ≤ M) (hC : 0 ≤ C) (hCc : 0 ≤ Cc)
    (hφdiff : Differentiable ℝ φ) (hφ1 : ∀ w, ‖w‖ ≤ ε → φ w = 1)
    (hφnn : ∀ w, 0 ≤ φ w) (hφle : ∀ w, φ w ≤ 1)
    (hφM : ∀ w, ‖w‖ ≤ 3 * ε → ‖fderiv ℝ φ w‖ ≤ M)
    (hx : HasDerivWithinAt x x' (Ici t) t) (hc : HasDerivWithinAt c c' (Ici t) t)
    (hnear : ‖x t - c t‖ < 3 * ε) (hlarge : 6 * ε ≤ ‖x t‖)
    (hspeed : ε ≤ ‖x t - c t‖ → ‖x'‖ ≤ C * ‖x t‖) (hcspeed : ‖c'‖ ≤ Cc * ‖c t‖) :
    ∃ v : ℝ, HasDerivWithinAt (fun τ => mcG φ (x τ) (c τ)) v (Ici t) t ∧
      |v| ≤ C + Cc + 6 * ε * M * (C + 2 * Cc) := by
  set z := x t
  set s := c t
  have hzpos : 0 < ‖z‖ := by linarith
  have hz0 : z ≠ 0 := norm_pos_iff.mp hzpos
  have hs_lower : 3 * ε ≤ ‖s‖ := by
    have := norm_sub_norm_le z s
    linarith
  have hspos : 0 < ‖s‖ := by linarith
  have hs0 : s ≠ 0 := norm_pos_iff.mp hspos
  have hs_upper : ‖s‖ ≤ 2 * ‖z‖ := by
    have := norm_sub_norm_le s z
    rw [norm_sub_rev] at this
    linarith
  obtain ⟨Lz, hLz, hLzb⟩ := exists_hasFDerivAt_log_norm hz0
  obtain ⟨Ls, hLs, hLsb⟩ := exists_hasFDerivAt_log_norm hs0
  -- derivatives of the three pieces along `t`
  have dz : HasDerivWithinAt (fun τ => Real.log ‖x τ‖) (Lz x') (Ici t) t :=
    hLz.comp_hasDerivWithinAt t hx
  have ds : HasDerivWithinAt (fun τ => Real.log ‖c τ‖) (Ls c') (Ici t) t :=
    hLs.comp_hasDerivWithinAt t hc
  have dφ : HasDerivWithinAt (fun τ => φ (x τ - c τ)) (fderiv ℝ φ (z - s) (x' - c')) (Ici t) t :=
    (hφdiff (z - s)).hasFDerivAt.comp_hasDerivWithinAt t (hx.sub hc)
  have dall := dz.sub (dφ.mul (dz.sub ds))
  set Δ := Real.log ‖z‖ - Real.log ‖s‖ with hΔ
  have hfun : (fun τ => mcG φ (x τ) (c τ)) = ((fun τ => Real.log ‖x τ‖) -
      (fun τ => φ (x τ - c τ)) * ((fun τ => Real.log ‖x τ‖) - fun τ => Real.log ‖c τ‖)) := by
    funext τ; simp [mcG]
  rw [← hfun] at dall
  have dall' : HasDerivWithinAt (fun τ => mcG φ (x τ) (c τ))
      ((1 - φ (z - s)) * Lz x' + φ (z - s) * Ls c' - fderiv ℝ φ (z - s) (x' - c') * Δ)
      (Ici t) t := by
    refine dall.congr_deriv ?_
    simp only [Pi.sub_apply, z, s, Δ]; ring
  refine ⟨_, dall', ?_⟩
  -- bound the derivative
  have hΔb : |Δ| ≤ 6 * ε / ‖z‖ := abs_log_norm_sub_le hlarge hnear
  have hφz0 : 0 ≤ φ (z - s) := hφnn _
  have hφz1 : φ (z - s) ≤ 1 := hφle _
  have hLsc : |Ls c'| ≤ Cc := by
    have h1 : ‖Ls c'‖ ≤ ‖Ls‖ * ‖c'‖ := Ls.le_opNorm c'
    have h2 : ‖Ls‖ * ‖c'‖ ≤ ‖s‖⁻¹ * (Cc * ‖s‖) :=
      mul_le_mul hLsb hcspeed (norm_nonneg _) (by positivity)
    have h3 : ‖s‖⁻¹ * (Cc * ‖s‖) = Cc := by field_simp
    rw [Real.norm_eq_abs] at h1; linarith
  by_cases hcore : ‖z - s‖ < ε
  · -- core: `φ = 1` and `Dφ = 0`
    have h1 : φ (z - s) = 1 := hφ1 _ hcore.le
    have h2 : fderiv ℝ φ (z - s) = 0 := fderiv_bump_eq_zero_of_core hφ1 hcore
    rw [h1, h2]
    simp only [sub_self, zero_mul, zero_add, one_mul, zero_apply, sub_zero]
    have : 0 ≤ 6 * ε * M * (C + 2 * Cc) := by positivity
    linarith
  · -- outside the core: linear speed of the path
    push Not at hcore
    have hx'b := hspeed hcore
    have hLzx : |Lz x'| ≤ C := by
      have h1 : ‖Lz x'‖ ≤ ‖Lz‖ * ‖x'‖ := Lz.le_opNorm x'
      have h2 : ‖Lz‖ * ‖x'‖ ≤ ‖z‖⁻¹ * (C * ‖z‖) :=
        mul_le_mul hLzb hx'b (norm_nonneg _) (by positivity)
      have h3 : ‖z‖⁻¹ * (C * ‖z‖) = C := by field_simp
      rw [Real.norm_eq_abs] at h1; linarith
    have hDφ : |fderiv ℝ φ (z - s) (x' - c')| ≤ M * (C * ‖z‖ + Cc * ‖s‖) := by
      have h1 := (fderiv ℝ φ (z - s)).le_opNorm (x' - c')
      have h2 : ‖x' - c'‖ ≤ C * ‖z‖ + Cc * ‖s‖ := by
        have := norm_sub_le x' c'; linarith
      have h3 : ‖fderiv ℝ φ (z - s)‖ ≤ M := hφM _ hnear.le
      rw [Real.norm_eq_abs] at h1
      calc |fderiv ℝ φ (z - s) (x' - c')| ≤ ‖fderiv ℝ φ (z - s)‖ * ‖x' - c'‖ := h1
        _ ≤ M * (C * ‖z‖ + Cc * ‖s‖) := mul_le_mul h3 h2 (norm_nonneg _) hM
    have hprod : |fderiv ℝ φ (z - s) (x' - c') * Δ| ≤ 6 * ε * M * (C + 2 * Cc) := by
      rw [abs_mul]
      calc |fderiv ℝ φ (z - s) (x' - c')| * |Δ|
          ≤ (M * (C * ‖z‖ + Cc * ‖s‖)) * (6 * ε / ‖z‖) :=
            mul_le_mul hDφ hΔb (abs_nonneg _) (by positivity)
        _ = 6 * ε * M * (C + Cc * (‖s‖ / ‖z‖)) := by field_simp
        _ ≤ 6 * ε * M * (C + 2 * Cc) := by
            have : ‖s‖ / ‖z‖ ≤ 2 := by rw [div_le_iff₀ hzpos]; linarith
            have : Cc * (‖s‖ / ‖z‖) ≤ Cc * 2 := mul_le_mul_of_nonneg_left this hCc
            have h6 : 0 ≤ 6 * ε * M := by positivity
            nlinarith
    have hA : |(1 - φ (z - s)) * Lz x'| ≤ C := by
      rw [abs_mul, abs_of_nonneg (by linarith)]
      calc (1 - φ (z - s)) * |Lz x'| ≤ 1 * C :=
            mul_le_mul (by linarith) hLzx (abs_nonneg _) zero_le_one
        _ = C := one_mul C
    have hB : |φ (z - s) * Ls c'| ≤ Cc := by
      rw [abs_mul, abs_of_nonneg hφz0]
      calc φ (z - s) * |Ls c'| ≤ 1 * Cc := mul_le_mul hφz1 hLsc (abs_nonneg _) zero_le_one
        _ = Cc := one_mul Cc
    calc |(1 - φ (z - s)) * Lz x' + φ (z - s) * Ls c' - fderiv ℝ φ (z - s) (x' - c') * Δ|
        ≤ |(1 - φ (z - s)) * Lz x'| + |φ (z - s) * Ls c'| +
            |fderiv ℝ φ (z - s) (x' - c') * Δ| := by
          have := abs_sub ((1 - φ (z - s)) * Lz x' + φ (z - s) * Ls c')
            (fderiv ℝ φ (z - s) (x' - c') * Δ)
          have := abs_add_le ((1 - φ (z - s)) * Lz x') (φ (z - s) * Ls c')
          linarith
      _ ≤ C + Cc + 6 * ε * M * (C + 2 * Cc) := by linarith

/-- The moving-centre potential is within `1` of `log‖x‖`, so it is a valid potential in the
sense of `bounded_of_potential`. -/
theorem abs_mcG_sub_log_le {φ : ℂ → ℝ} {ε : ℝ} (hφnn : ∀ w, 0 ≤ φ w) (hφle : ∀ w, φ w ≤ 1)
    {z s : ℂ} (hz : 6 * ε ≤ ‖z‖) (hzs : ‖z - s‖ < 3 * ε) :
    |mcG φ z s - Real.log ‖z‖| ≤ 6 * ε / ‖z‖ := by
  have hlog := abs_log_norm_sub_le hz hzs
  unfold mcG
  rw [show Real.log ‖z‖ - φ (z - s) * (Real.log ‖z‖ - Real.log ‖s‖) - Real.log ‖z‖ =
      -(φ (z - s) * (Real.log ‖z‖ - Real.log ‖s‖)) by ring, abs_neg, abs_mul,
    abs_of_nonneg (hφnn _)]
  calc φ (z - s) * |Real.log ‖z‖ - Real.log ‖s‖| ≤ 1 * (6 * ε / ‖z‖) :=
        mul_le_mul (hφle _) hlog (abs_nonneg _) zero_le_one
    _ = 6 * ε / ‖z‖ := one_mul _

end CexpQM
