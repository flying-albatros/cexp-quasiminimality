/-
# From bad discs in the unit `h` to a separated set in the `x`-plane (slope-0 walls)

In `BADPOINT.md` §4 the bad set is described by a unit `h` lying in a small disc around an
excluded value `b`. The Lean confinement theorem (`Confinement.lean`) wants instead a separated
set `S` in the `x`-plane. This file makes the link for units of the form `h = e^{l x}`, which is
the case `k = 0` of `h = x^k e^{l x}`:

* `|e^{lx} − b| < δ` forces `x` within `(3/2)·δ/(|b||l|)` of the lattice `S_b = (log b + 2πiℤ)/l`;
* that lattice is `2π/|l|`-separated.

Hence: *linear speed whenever `e^{lx}` is `δ`-away from `b` implies no escape.* This is the
confinement theorem stated in the coordinates in which the Speed Lemma is proved. The general
case `k ≠ 0` needs an inverse-function estimate for `x ↦ x^k e^{lx}` and is not done.
-/
import CexpQM.Confinement

open Set Filter Topology Complex

namespace CexpQM

/-- If `e^{lx}` is within `δ ≤ |b|/2` of `b`, then `x` is within `(3/2)δ/(|b||l|)` of a point of
the lattice `(log b + 2πiℤ)/l`. -/
theorem exists_near_lattice_of_exp_near {l b x : ℂ} {δ : ℝ} (hl : l ≠ 0) (hb : b ≠ 0)
    (hδ : δ ≤ ‖b‖ / 2) (hx : ‖exp (l * x) - b‖ < δ) :
    ∃ n : ℤ, ‖x - (log b + n * (2 * Real.pi * I)) / l‖ ≤ (3 / 2) * δ / (‖b‖ * ‖l‖) := by
  have hbpos : 0 < ‖b‖ := norm_pos_iff.mpr hb
  have hlpos : 0 < ‖l‖ := norm_pos_iff.mpr hl
  set z : ℂ := exp (l * x) / b - 1 with hzdef
  have hz : ‖z‖ < δ / ‖b‖ := by
    have : z = (exp (l * x) - b) / b := by rw [hzdef]; field_simp
    rw [this, norm_div]
    exact (div_lt_div_iff_of_pos_right hbpos).mpr hx
  have hz2 : ‖z‖ ≤ 1 / 2 := by
    have : δ / ‖b‖ ≤ 1 / 2 := by rw [div_le_iff₀ hbpos]; linarith
    linarith
  have hw := norm_log_one_add_half_le_self hz2
  have h1z : 1 + z ≠ 0 := by
    intro h
    have : ‖z‖ = 1 := by
      have : z = -1 := by linear_combination h
      rw [this]; simp
    linarith
  have hexp : exp (l * x) = exp (log b + log (1 + z)) := by
    rw [exp_add, exp_log hb, exp_log h1z, hzdef]
    field_simp
    ring
  obtain ⟨n, hn⟩ := exp_eq_exp_iff_exists_int.mp hexp
  refine ⟨n, ?_⟩
  have hxeq : x - (log b + n * (2 * Real.pi * I)) / l = log (1 + z) / l := by
    field_simp
    linear_combination hn
  rw [hxeq, norm_div]
  calc ‖log (1 + z)‖ / ‖l‖ ≤ ((3 / 2) * ‖z‖) / ‖l‖ := by gcongr
    _ ≤ ((3 / 2) * (δ / ‖b‖)) / ‖l‖ := by gcongr
    _ = (3 / 2) * δ / (‖b‖ * ‖l‖) := by field_simp

/-- The lattice `(log b + 2πiℤ)/l` is `2π/|l|`-separated. -/
theorem lattice_separated {l b : ℂ} (hl : l ≠ 0) {n m : ℤ} (hnm : n ≠ m) :
    2 * Real.pi / ‖l‖ ≤
      ‖(log b + n * (2 * Real.pi * I)) / l - (log b + m * (2 * Real.pi * I)) / l‖ := by
  have hlpos : 0 < ‖l‖ := norm_pos_iff.mpr hl
  have heq : (log b + n * (2 * Real.pi * I)) / l - (log b + m * (2 * Real.pi * I)) / l =
      ((n - m : ℤ) : ℂ) * (2 * Real.pi * I) / l := by
    push_cast; field_simp; ring
  rw [heq, norm_div, norm_mul]
  have hI : ‖(2 * Real.pi * I : ℂ)‖ = 2 * Real.pi := by
    rw [norm_mul, norm_I, mul_one, norm_mul, Complex.norm_ofNat, Complex.norm_real,
      Real.norm_eq_abs, abs_of_pos Real.pi_pos]
  rw [hI]
  have hk : (1 : ℝ) ≤ ‖((n - m : ℤ) : ℂ)‖ := by
    rw [Complex.norm_intCast]
    have : n - m ≠ 0 := sub_ne_zero.mpr hnm
    exact_mod_cast Int.one_le_abs this
  rw [div_le_div_iff_of_pos_right hlpos]
  nlinarith [Real.pi_pos]

/-- **Confinement in `h`-coordinates (slope-0 wall).** Suppose the speed of `x` is linear
whenever `e^{lx}` stays `δ`-away from `b`, where `δ` is small compared with `|b|`. Then `x` does
not escape to infinity at the finite time `r`. -/
theorem not_tendsto_of_linear_speed_off_exp_disc {x x' : ℝ → ℂ} {a r C δ R : ℝ} {l b : ℂ}
    (har : a < r) (hl : l ≠ 0) (hb : b ≠ 0) (hδ : 0 < δ) (hδb : δ ≤ Real.pi * ‖b‖ / 9)
    (hC : 0 ≤ C) (hR : 18 * δ / (‖b‖ * ‖l‖) ≤ R)
    (hcont : ContinuousOn x (Ico a r))
    (hderiv : ∀ t ∈ Ico a r, HasDerivWithinAt x (x' t) (Ici t) t)
    (hlarge : ∀ t ∈ Ico a r, R ≤ ‖x t‖)
    (hspeed : ∀ t ∈ Ico a r, δ ≤ ‖exp (l * x t) - b‖ → ‖x' t‖ ≤ C * ‖x t‖) :
    ¬ Tendsto (fun t => ‖x t‖) (𝓝[<] r) atTop := by
  have hbpos : 0 < ‖b‖ := norm_pos_iff.mpr hb
  have hlpos : 0 < ‖l‖ := norm_pos_iff.mpr hl
  set ε : ℝ := (3 / 2) * δ / (‖b‖ * ‖l‖) with hεdef
  have hε : 0 < ε := by positivity
  set S : Set ℂ := {s | ∃ n : ℤ, s = (log b + n * (2 * Real.pi * I)) / l}
  have hδb2 : δ ≤ ‖b‖ / 2 := by
    have : Real.pi ≤ 4 := Real.pi_le_four
    have : Real.pi * ‖b‖ / 9 ≤ ‖b‖ / 2 := by
      rw [div_le_div_iff₀ (by norm_num) (by norm_num)]; nlinarith
    linarith
  -- separation `6·(2ε) ≤ 2π/|l|`
  have hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 6 * (2 * ε) ≤ ‖s - s'‖ := by
    rintro s ⟨n, rfl⟩ s' ⟨m, rfl⟩ hss'
    have hnm : n ≠ m := by rintro rfl; exact hss' rfl
    refine le_trans ?_ (lattice_separated (b := b) hl hnm)
    rw [hεdef]
    rw [show 6 * (2 * ((3 / 2) * δ / (‖b‖ * ‖l‖))) = (18 * δ / ‖b‖) / ‖l‖ by field_simp; ring]
    gcongr
    rw [div_le_iff₀ hbpos]
    linarith
  refine not_tendsto_of_linear_speed_off_separated (ε := 2 * ε) (R := R) (S := S) har
    (by positivity) hC (by
      have : 6 * (2 * ε) = 18 * δ / (‖b‖ * ‖l‖) := by rw [hεdef]; ring
      linarith) hsep hcont hderiv hlarge ?_
  intro t ht hfar
  apply hspeed t ht
  by_contra hnear
  push Not at hnear
  obtain ⟨n, hn⟩ := exists_near_lattice_of_exp_near hl hb hδb2 hnear
  have := hfar _ ⟨n, rfl⟩
  linarith

end CexpQM
