/-
# Assembly: confinement around all excluded points of all walls

`BADPOINT.md` §§4–5 claim the following. Suppose the speed of `x` is linear on the region
`𝓡_δ`: `|x|` large and, for every wall unit `h_W = x^k e^{l x}` and every excluded value `b`
on that wall, `|h_W(x) − b| ≥ δ`. Then `x` cannot escape to infinity at a finite time.

This file proves that claim, given finitely many excluded points. Each point `p` comes with
its wall exponents `(k p, l p) ∈ ℤ × ℤ` (where `l p ≠ 0`) and its value `b p ≠ 0`. Two distinct
points lie either on walls of different slope, or on the same wall with different values.

The proof is elementary but not short:
* `|h(x) − b| < δ` pins `l·Re x + k·log|x|` to within `1` of `log|b|`. So for `|x|` large, `x`
  lies in the half-planes `|Re x| ≤ |x|/2`, away from the branch cut of `log`.
* There `g(x) = l x + k log x` is a coordinate with `e^g = h` and `g' ≈ l`.
* **Dichotomy.** Two bad points are either within `η = 12δ/min|b|` of each other or at least
  `13η` apart. Different slopes are far apart because `log|x| → ∞`. Different values on
  the same wall are far apart because `e^g` would otherwise be nearly equal at them. The
  same value gives nearness because `g` is nearly the linear map `l·x`.
* So the bad set clusters into `η`-clumps that are `13η` apart. One representative per clump
  gives a `12η`-separated set `S`, and `Confinement.lean` applies with `ε = 2η`.

What this file does *not* prove is the hypothesis itself: linear speed on `𝓡_δ`. That is the
Speed Lemma of `BADPOINT.md` §3, which rests on Lemma G.
-/
import CexpQM.Confinement

open Set Filter Topology Complex

namespace CexpQM

/-! ### Elementary facts about a wall unit `x^k e^{lx}` -/

theorem exp_wall_coord {k l : ℤ} {x : ℂ} (hx : x ≠ 0) :
    exp (l * x + k * log x) = x ^ k * exp (l * x) := by
  rw [exp_add, exp_intCast_mul k (log x), exp_log hx, mul_comm]

theorem norm_bounds_of_near {h b : ℂ} {δ : ℝ} (hδ : δ ≤ ‖b‖ / 2) (hh : ‖h - b‖ < δ) :
    ‖b‖ / 2 ≤ ‖h‖ ∧ ‖h‖ ≤ 2 * ‖b‖ := by
  have h1 := norm_sub_norm_le h b
  have h2 := norm_sub_norm_le b h
  rw [norm_sub_rev] at h2
  constructor <;> linarith [norm_nonneg b]

theorem log_norm_wall {k l : ℤ} {x : ℂ} (hx : x ≠ 0) :
    Real.log ‖x ^ k * exp (l * x)‖ = k * Real.log ‖x‖ + l * x.re := by
  have hxpos : 0 < ‖x‖ := norm_pos_iff.mpr hx
  rw [norm_mul, norm_zpow, Complex.norm_exp, Real.log_mul (by positivity) (by positivity),
    Real.log_zpow, Real.log_exp]
  simp

/-- A bad point pins `l·Re x + k·log|x|` to within `1` of `log|b|`. -/
theorem pin_of_bad {k l : ℤ} {x b : ℂ} {δ : ℝ} (hx : x ≠ 0) (hb : b ≠ 0) (hδ : δ ≤ ‖b‖ / 2)
    (hbad : ‖x ^ k * exp (l * x) - b‖ < δ) :
    |l * x.re + k * Real.log ‖x‖ - Real.log ‖b‖| ≤ 1 := by
  have hbpos : 0 < ‖b‖ := norm_pos_iff.mpr hb
  obtain ⟨h1, h2⟩ := norm_bounds_of_near hδ hbad
  have hpos : 0 < ‖x ^ k * exp (l * x)‖ := lt_of_lt_of_le (by positivity) h1
  have hlog := log_norm_wall (k := k) (l := l) hx
  have hl1 : Real.log (‖b‖ / 2) ≤ Real.log ‖x ^ k * exp (l * x)‖ :=
    Real.log_le_log (by positivity) h1
  have hl2 : Real.log ‖x ^ k * exp (l * x)‖ ≤ Real.log (2 * ‖b‖) := Real.log_le_log hpos h2
  rw [Real.log_div (by positivity) (by norm_num)] at hl1
  rw [Real.log_mul (by norm_num) (by positivity)] at hl2
  have h2l : Real.log 2 < 1 := by
    have := Real.log_two_lt_d9; linarith
  have h2p : 0 < Real.log 2 := Real.log_pos (by norm_num)
  rw [abs_le]; constructor <;> linarith

/-- Eventually `|k|·log y + c ≤ y/2`. -/
theorem eventually_log_small (K c : ℝ) :
    ∀ᶠ y in atTop, K * Real.log y + c ≤ y / 2 := by
  have h1 : ∀ᶠ y in atTop, ‖Real.log y‖ ≤ (1 / (4 * (|K| + 1))) * ‖y‖ :=
    Real.isLittleO_log_id_atTop.bound (by positivity)
  have h2 : ∀ᶠ y : ℝ in atTop, 4 * |c| ≤ y := eventually_ge_atTop _
  have h3 : ∀ᶠ y : ℝ in atTop, 0 ≤ y := eventually_ge_atTop _
  filter_upwards [h1, h2, h3] with y hy1 hy2 hy3
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg hy3] at hy1
  have hK : K * Real.log y ≤ |K| * |Real.log y| := by
    rw [← abs_mul]; exact le_abs_self _
  have hK2 : |K| * |Real.log y| ≤ |K| * ((1 / (4 * (|K| + 1))) * y) :=
    mul_le_mul_of_nonneg_left hy1 (abs_nonneg _)
  have hK3 : |K| * ((1 / (4 * (|K| + 1))) * y) ≤ y / 4 := by
    rw [show |K| * ((1 / (4 * (|K| + 1))) * y) = (|K| / (|K| + 1)) * (y / 4) by
      field_simp]
    have : |K| / (|K| + 1) ≤ 1 := by
      rw [div_le_one (by positivity)]; linarith
    nlinarith
  have hc : c ≤ |c| := le_abs_self c
  linarith

/-- Bad points with `|x|` large lie in the half-planes `|Re x| ≤ |x|/2`. -/
theorem eventually_halfplane {k l : ℤ} (hl : l ≠ 0) (c : ℝ) :
    ∀ᶠ R in atTop, ∀ x : ℂ, R ≤ ‖x‖ →
      |l * x.re + k * Real.log ‖x‖ - c| ≤ 1 → |x.re| ≤ ‖x‖ / 2 := by
  have hlog := eventually_log_small (|(k : ℝ)|) (|c| + 1)
  rw [eventually_atTop] at hlog
  obtain ⟨R₀, hR₀⟩ := hlog
  filter_upwards [eventually_ge_atTop (max R₀ 1)] with R hR x hxR hpin
  have hx1 : 1 ≤ ‖x‖ := le_trans (le_trans (le_max_right _ _) hR) hxR
  have hlogpos : 0 ≤ Real.log ‖x‖ := Real.log_nonneg hx1
  have hl1 : (1 : ℝ) ≤ |(l : ℝ)| := by exact_mod_cast Int.one_le_abs hl
  have key : |(l : ℝ) * x.re| ≤ |(k : ℝ)| * Real.log ‖x‖ + |c| + 1 := by
    have e : (l : ℝ) * x.re = (l * x.re + k * Real.log ‖x‖ - c) - k * Real.log ‖x‖ + c := by ring
    rw [e]
    calc |(l * x.re + k * Real.log ‖x‖ - c) - k * Real.log ‖x‖ + c|
        ≤ |l * x.re + k * Real.log ‖x‖ - c| + |(k : ℝ) * Real.log ‖x‖| + |c| := by
          have := abs_add_le ((l * x.re + k * Real.log ‖x‖ - c) - k * Real.log ‖x‖) c
          have := abs_sub (l * x.re + k * Real.log ‖x‖ - c) (k * Real.log ‖x‖)
          linarith
      _ ≤ 1 + |(k : ℝ)| * Real.log ‖x‖ + |c| := by
          rw [abs_mul, abs_of_nonneg hlogpos]; linarith
      _ = |(k : ℝ)| * Real.log ‖x‖ + |c| + 1 := by ring
  have hsmall := hR₀ ‖x‖ (le_trans (le_trans (le_max_left _ _) hR) hxR)
  have : |x.re| ≤ |(l : ℝ) * x.re| := by
    rw [abs_mul]; nlinarith [abs_nonneg x.re]
  linarith

/-- In the half-planes, `log` is `2/|x|`-Lipschitz on the ball of radius `|x|/4` about `x`. -/
theorem norm_log_sub_le_of_halfplane {x y : ℂ} (hx : x ≠ 0) (hre : |x.re| ≤ ‖x‖ / 2)
    (hy : ‖y - x‖ ≤ ‖x‖ / 4) : ‖log y - log x‖ ≤ 2 / ‖x‖ * ‖y - x‖ := by
  have hxpos : 0 < ‖x‖ := norm_pos_iff.mpr hx
  have him : ‖x‖ / 2 ≤ |x.im| := by
    have := Complex.norm_le_abs_re_add_abs_im x; linarith
  set s := Metric.closedBall x (‖x‖ / 4) with hs
  have hmem : ∀ z ∈ s, z ∈ slitPlane ∧ 3 * ‖x‖ / 4 ≤ ‖z‖ := by
    intro z hz
    rw [hs, Metric.mem_closedBall, dist_eq_norm] at hz
    have hzim : |z.im - x.im| ≤ ‖x‖ / 4 := by
      have := RCLike.abs_im_le_norm (z - x)
      simp only [RCLike.im_to_complex, Complex.sub_im] at this
      linarith
    refine ⟨?_, ?_⟩
    · rw [mem_slitPlane_iff]; right
      intro h0
      rw [h0] at hzim
      have : |x.im| ≤ ‖x‖ / 4 := by simpa [abs_sub_comm] using hzim
      linarith
    · have := norm_sub_norm_le x z
      rw [norm_sub_rev] at this
      linarith
  have hderiv : ∀ z ∈ s, HasDerivWithinAt log z⁻¹ s z :=
    fun z hz => (hasDerivAt_log (hmem z hz).1).hasDerivWithinAt
  have hbound : ∀ z ∈ s, ‖z⁻¹‖ ≤ 2 / ‖x‖ := by
    intro z hz
    have hz3 := (hmem z hz).2
    have hzpos : 0 < ‖z‖ := by linarith
    rw [norm_inv, inv_eq_one_div, div_le_div_iff₀ hzpos hxpos]
    linarith
  have hxs : x ∈ s := Metric.mem_closedBall_self (by positivity)
  have hys : y ∈ s := by rw [hs, Metric.mem_closedBall, dist_eq_norm]; exact hy
  exact (convex_closedBall x (‖x‖ / 4)).norm_image_sub_le_of_norm_hasDerivWithin_le
    hderiv hbound hxs hys

/-- The wall coordinate `g(x) = l x + k log x` moves by nearly `l·(x − y)`. -/
theorem wall_coord_sub_bounds {k l : ℤ} (hl : l ≠ 0) {x y : ℂ} (hx : x ≠ 0)
    (hre : |x.re| ≤ ‖x‖ / 2) (hy : ‖y - x‖ ≤ ‖x‖ / 4) (hk : 4 * |(k : ℝ)| ≤ ‖x‖) :
    ‖(l * x + k * log x) - (l * y + k * log y)‖ ≤ (|(l : ℝ)| + 1) * ‖x - y‖ ∧
      |(l : ℝ)| / 2 * ‖x - y‖ ≤ ‖(l * x + k * log x) - (l * y + k * log y)‖ := by
  have hxpos : 0 < ‖x‖ := norm_pos_iff.mpr hx
  have hl1 : (1 : ℝ) ≤ |(l : ℝ)| := by exact_mod_cast Int.one_le_abs hl
  have hlog := norm_log_sub_le_of_halfplane hx hre hy
  have hkterm : ‖(k : ℂ) * (log x - log y)‖ ≤ 1 / 2 * ‖x - y‖ := by
    rw [norm_mul, ← norm_neg (log x - log y), neg_sub, Complex.norm_intCast]
    rw [norm_sub_rev y x] at hlog
    calc |(k : ℝ)| * ‖log y - log x‖ ≤ |(k : ℝ)| * (2 / ‖x‖ * ‖x - y‖) :=
          mul_le_mul_of_nonneg_left hlog (abs_nonneg _)
      _ = (2 * |(k : ℝ)| / ‖x‖) * ‖x - y‖ := by ring
      _ ≤ 1 / 2 * ‖x - y‖ :=
          mul_le_mul_of_nonneg_right (by rw [div_le_iff₀ hxpos]; linarith) (norm_nonneg _)
  have heq : (l * x + k * log x) - (l * y + k * log y) =
      (l : ℂ) * (x - y) + (k : ℂ) * (log x - log y) := by ring
  have hlterm : ‖(l : ℂ) * (x - y)‖ = |(l : ℝ)| * ‖x - y‖ := by
    rw [norm_mul, Complex.norm_intCast]
  rw [heq]
  constructor
  · calc ‖(l : ℂ) * (x - y) + (k : ℂ) * (log x - log y)‖
        ≤ ‖(l : ℂ) * (x - y)‖ + ‖(k : ℂ) * (log x - log y)‖ := norm_add_le _ _
      _ ≤ (|(l : ℝ)| + 1) * ‖x - y‖ := by rw [hlterm]; nlinarith [norm_nonneg (x - y)]
  · have := norm_sub_norm_le ((l : ℂ) * (x - y)) (-((k : ℂ) * (log x - log y)))
    rw [sub_neg_eq_add, norm_neg, hlterm] at this
    nlinarith [norm_nonneg (x - y)]

theorem eventually_lt_nhdsGT {c : ℝ} (hc : 0 < c) : ∀ᶠ δ in 𝓝[>] (0 : ℝ), δ < c :=
  eventually_of_mem (Ioo_mem_nhdsGT hc) (fun _ h => h.2)

theorem eventually_pos_nhdsGT : ∀ᶠ δ in 𝓝[>] (0 : ℝ), 0 < δ := self_mem_nhdsWithin

/-- Real arithmetic behind case 1 (walls of different slopes). -/
theorem slope_bound (lp lq kp kq Lx Ly rx ry cp cq : ℝ)
    (hu : |lp * rx + kp * Lx - cp| ≤ 1) (hu' : |lq * ry + kq * Ly - cq| ≤ 1)
    (hr : |rx - ry| ≤ 1) (hL : |Lx - Ly| ≤ 1) :
    |(kp * lq - kq * lp) * Lx| ≤
      |lq| + |lp| + |lq| * |cp| + |lp| * |cq| + |lp| * |lq| + |lp| * |kq| := by
  have hid : (kp * lq - kq * lp) * Lx = lq * (lp * rx + kp * Lx - cp) -
      lp * (lq * ry + kq * Ly - cq) + lq * cp - lp * cq - lp * lq * (rx - ry) -
      lp * kq * (Lx - Ly) := by ring
  have b1 : |lq * (lp * rx + kp * Lx - cp)| ≤ |lq| := by
    rw [abs_mul]; simpa using mul_le_mul_of_nonneg_left hu (abs_nonneg lq)
  have b2 : |lp * (lq * ry + kq * Ly - cq)| ≤ |lp| := by
    rw [abs_mul]; simpa using mul_le_mul_of_nonneg_left hu' (abs_nonneg lp)
  have b3 : |lq * cp| ≤ |lq| * |cp| := le_of_eq (abs_mul _ _)
  have b4 : |lp * cq| ≤ |lp| * |cq| := le_of_eq (abs_mul _ _)
  have b5 : |lp * lq * (rx - ry)| ≤ |lp| * |lq| := by
    rw [abs_mul, abs_mul]
    simpa using mul_le_mul_of_nonneg_left hr (mul_nonneg (abs_nonneg lp) (abs_nonneg lq))
  have b6 : |lp * kq * (Lx - Ly)| ≤ |lp| * |kq| := by
    rw [abs_mul, abs_mul]
    simpa using mul_le_mul_of_nonneg_left hL (mul_nonneg (abs_nonneg lp) (abs_nonneg kq))
  rw [hid]
  have e1 := abs_le.mp b1; have e2 := abs_le.mp b2; have e3 := abs_le.mp b3
  have e4 := abs_le.mp b4; have e5 := abs_le.mp b5; have e6 := abs_le.mp b6
  rw [abs_le]; constructor <;> linarith

/-- **Case 1.** Bad points of walls with different slopes are never within distance `1`,
once `|x|` is large. -/
theorem eventually_far_of_slope_ne {kp lp kq lq : ℤ} {bp bq : ℂ} (hbp : bp ≠ 0) (hbq : bq ≠ 0)
    (hslope : kp * lq ≠ kq * lp) :
    ∀ᶠ R in atTop, ∀ x y : ℂ, ∀ δ : ℝ, δ ≤ ‖bp‖ / 2 → δ ≤ ‖bq‖ / 2 → R ≤ ‖x‖ → R ≤ ‖y‖ →
      ‖x ^ kp * exp (lp * x) - bp‖ < δ → ‖y ^ kq * exp (lq * y) - bq‖ < δ →
      1 < ‖x - y‖ := by
  set M : ℝ := |(lq : ℝ)| + |(lp : ℝ)| + |(lq : ℝ)| * |Real.log ‖bp‖| +
    |(lp : ℝ)| * |Real.log ‖bq‖| + |(lp : ℝ)| * |(lq : ℝ)| + |(lp : ℝ)| * |(kq : ℝ)|
  filter_upwards [eventually_ge_atTop (1 : ℝ), eventually_ge_atTop (Real.exp (M + 1))]
    with R hR1 hRM
  intro x y δ hδp hδq hxR hyR hxbad hybad
  by_contra hxy
  push Not at hxy
  have hx1 : 1 ≤ ‖x‖ := le_trans hR1 hxR
  have hy1 : 1 ≤ ‖y‖ := le_trans hR1 hyR
  have hx0 : x ≠ 0 := by intro h; rw [h, norm_zero] at hx1; linarith
  have hy0 : y ≠ 0 := by intro h; rw [h, norm_zero] at hy1; linarith
  have hpinx := pin_of_bad hx0 hbp hδp hxbad
  have hpiny := pin_of_bad hy0 hbq hδq hybad
  have hLx0 : 0 ≤ Real.log ‖x‖ := Real.log_nonneg hx1
  have hdre : |x.re - y.re| ≤ 1 := by
    have := Complex.abs_re_le_norm (x - y); rw [Complex.sub_re] at this; linarith
  have hdL : |Real.log ‖x‖ - Real.log ‖y‖| ≤ 1 := by
    have h1 := abs_log_sub_log_le_div_min (by linarith : 0 < ‖x‖) (by linarith : 0 < ‖y‖)
    have h2 : |‖x‖ - ‖y‖| ≤ ‖x - y‖ := abs_norm_sub_norm_le x y
    have h4 : |‖x‖ - ‖y‖| / min ‖x‖ ‖y‖ ≤ |‖x‖ - ‖y‖| :=
      div_le_self (abs_nonneg _) (le_min hx1 hy1)
    linarith
  have hbound := slope_bound (lp : ℝ) lq kp kq _ _ _ _ _ _ hpinx hpiny hdre hdL
  have hD1 : (1 : ℝ) ≤ |(kp : ℝ) * lq - kq * lp| := by
    have : (kp * lq - kq * lp : ℤ) ≠ 0 := sub_ne_zero.mpr hslope
    have := Int.one_le_abs this
    exact_mod_cast this
  have hLM : Real.log ‖x‖ ≤ M := by
    rw [abs_mul, abs_of_nonneg hLx0] at hbound
    have : 1 * Real.log ‖x‖ ≤ |(kp : ℝ) * lq - kq * lp| * Real.log ‖x‖ :=
      mul_le_mul_of_nonneg_right hD1 hLx0
    linarith
  have hLR : M + 1 ≤ Real.log ‖x‖ := by
    rw [← Real.log_exp (M + 1)]
    exact Real.log_le_log (Real.exp_pos _) (le_trans hRM hxR)
  linarith

/-- On one wall, `h(x) = h(y)·e^Δ` for the coordinate difference `Δ`. -/
theorem wall_ratio {k l : ℤ} {x y : ℂ} (hx : x ≠ 0) (hy : y ≠ 0) :
    x ^ k * exp (l * x) =
      (y ^ k * exp (l * y)) * exp ((l * x + k * log x) - (l * y + k * log y)) := by
  rw [← exp_wall_coord hx, ← exp_wall_coord hy, ← exp_add]; congr 1; ring

/-- **Case 2.** On one wall, bad points of different values `b ≠ b'` force
`|b − b'| ≤ 2δ + 4|b'|·|Δ|`. -/
theorem value_gap {k l : ℤ} {x y b b' : ℂ} {δ : ℝ} (hx : x ≠ 0) (hy : y ≠ 0)
    (hδ : δ ≤ ‖b'‖ / 2)
    (hΔ : ‖(l * x + k * log x) - (l * y + k * log y)‖ ≤ 1)
    (hxbad : ‖x ^ k * exp (l * x) - b‖ < δ) (hybad : ‖y ^ k * exp (l * y) - b'‖ < δ) :
    ‖b - b'‖ ≤ 2 * δ + 4 * ‖b'‖ * ‖(l * x + k * log x) - (l * y + k * log y)‖ := by
  set Δ := (l * x + k * log x) - (l * y + k * log y)
  set hy' := y ^ k * exp (l * y)
  obtain ⟨_, hyb2⟩ := norm_bounds_of_near hδ hybad
  have hdiff : ‖x ^ k * exp (l * x) - hy'‖ ≤ 4 * ‖b'‖ * ‖Δ‖ := by
    rw [wall_ratio hx hy, show hy' * exp Δ - hy' = hy' * (exp Δ - 1) by ring, norm_mul]
    have := norm_exp_sub_one_le hΔ
    calc ‖hy'‖ * ‖exp Δ - 1‖ ≤ (2 * ‖b'‖) * (2 * ‖Δ‖) := by gcongr
      _ = 4 * ‖b'‖ * ‖Δ‖ := by ring
  have h1 := norm_sub_le_norm_sub_add_norm_sub b (x ^ k * exp (l * x)) b'
  have h2 := norm_sub_le_norm_sub_add_norm_sub (x ^ k * exp (l * x)) hy' b'
  rw [norm_sub_rev b (x ^ k * exp (l * x))] at h1
  linarith

/-- **Case 3.** On one wall, two bad points of the same value with `|Δ| ≤ 1/4` satisfy
`|Δ| ≤ 6δ/|b|`. -/
theorem same_value_close {k l : ℤ} {x y b : ℂ} {δ : ℝ} (hx : x ≠ 0) (hy : y ≠ 0)
    (hb : b ≠ 0) (hδ : δ ≤ ‖b‖ / 8)
    (hΔ : ‖(l * x + k * log x) - (l * y + k * log y)‖ ≤ 1 / 4)
    (hxbad : ‖x ^ k * exp (l * x) - b‖ < δ) (hybad : ‖y ^ k * exp (l * y) - b‖ < δ) :
    ‖(l * x + k * log x) - (l * y + k * log y)‖ ≤ 6 * δ / ‖b‖ := by
  have hbpos : 0 < ‖b‖ := norm_pos_iff.mpr hb
  set Δ := (l * x + k * log x) - (l * y + k * log y)
  set hx' := x ^ k * exp (l * x)
  set hy' := y ^ k * exp (l * y)
  obtain ⟨hyb1, _⟩ := norm_bounds_of_near (by linarith) hybad
  have hhy0 : hy' ≠ 0 := by intro h; rw [h, norm_zero] at hyb1; linarith
  set z := hx' / hy' - 1 with hz
  have hzeq : z = (hx' - hy') / hy' := by rw [hz]; field_simp
  have hnum : ‖hx' - hy'‖ < 2 * δ := by
    have := norm_sub_le_norm_sub_add_norm_sub hx' b hy'
    rw [norm_sub_rev b] at this
    linarith
  have hzle : ‖z‖ ≤ 4 * δ / ‖b‖ := by
    rw [hzeq, norm_div, div_le_div_iff₀ (by linarith) hbpos]
    have hδ0 : 0 ≤ δ := le_trans (norm_nonneg _) hxbad.le
    have e1 := mul_le_mul_of_nonneg_right hnum.le hbpos.le
    have e2 : 2 * δ * ‖b‖ ≤ 4 * δ * ‖hy'‖ := by nlinarith
    linarith
  have hz2 : ‖z‖ ≤ 1 / 2 := by
    have : 4 * δ / ‖b‖ ≤ 1 / 2 := by rw [div_le_iff₀ hbpos]; linarith
    linarith
  have hexpΔ : exp Δ = 1 + z := by
    have hratio : hx' = hy' * exp Δ := wall_ratio hx hy
    rw [hz, hratio]; field_simp; ring
  have him : |Δ.im| ≤ 1 / 4 := le_trans (Complex.abs_im_le_norm Δ) hΔ
  have hlogΔ : log (1 + z) = Δ := by
    rw [← hexpΔ]
    apply log_exp
    · have := Real.pi_gt_three; have := (abs_le.mp him).1; linarith
    · have := Real.pi_gt_three; have := (abs_le.mp him).2; linarith
  rw [← hlogΔ]
  calc ‖log (1 + z)‖ ≤ 3 / 2 * ‖z‖ := norm_log_one_add_half_le_self hz2
    _ ≤ 3 / 2 * (4 * δ / ‖b‖) := by gcongr
    _ = 6 * δ / ‖b‖ := by ring

/-- **Dichotomy for one pair of excluded points.** Two bad points are either `Kδ`-close or at
least `13Kδ` apart. -/
theorem dichotomy_pair {kp lp kq lq : ℤ} {bp bq : ℂ} (hlp : lp ≠ 0)
    (hbp : bp ≠ 0) (hbq : bq ≠ 0) {K : ℝ} (hK : 0 < K) (hKp : 12 / ‖bp‖ ≤ K)
    (hcase : kp * lq ≠ kq * lp ∨ (kp = kq ∧ lp = lq ∧ bp ≠ bq) ∨
      (kp = kq ∧ lp = lq ∧ bp = bq)) :
    ∀ᶠ δ in 𝓝[>] 0, ∀ᶠ R in atTop, ∀ x y : ℂ, R ≤ ‖x‖ → R ≤ ‖y‖ →
      ‖x ^ kp * exp (lp * x) - bp‖ < δ → ‖y ^ kq * exp (lq * y) - bq‖ < δ →
      ‖x - y‖ < 13 * (K * δ) → ‖x - y‖ ≤ K * δ := by
  have hbpp : 0 < ‖bp‖ := norm_pos_iff.mpr hbp
  have hbqp : 0 < ‖bq‖ := norm_pos_iff.mpr hbq
  set A : ℝ := |(lp : ℝ)| + 1 with hA
  have hApos : 0 < A := by positivity
  have hl1 : (1 : ℝ) ≤ |(lp : ℝ)| := by exact_mod_cast Int.one_le_abs hlp
  -- smallness of `δ` common to all cases
  have hsmall : ∀ᶠ δ in 𝓝[>] (0 : ℝ), 0 < δ ∧ δ ≤ ‖bp‖ / 8 ∧ δ ≤ ‖bq‖ / 8 ∧
      A * (13 * (K * δ)) ≤ 1 / 4 := by
    filter_upwards [eventually_pos_nhdsGT, eventually_lt_nhdsGT (by positivity : 0 < ‖bp‖ / 8),
      eventually_lt_nhdsGT (by positivity : 0 < ‖bq‖ / 8),
      eventually_lt_nhdsGT (by positivity : 0 < 1 / (4 * A * 13 * K))]
      with δ hδ hδp hδq hδA
    refine ⟨hδ, hδp.le, hδq.le, ?_⟩
    rw [lt_div_iff₀ (by positivity)] at hδA
    nlinarith
  have hA13 : ∀ δ : ℝ, 0 < δ → A * (13 * (K * δ)) ≤ 1 / 4 → 13 * (K * δ) ≤ 1 / 4 := by
    intro δ hδ h
    have : 13 * (K * δ) ≤ A * (13 * (K * δ)) := by
      have : 0 ≤ 13 * (K * δ) := by positivity
      nlinarith
    linarith
  rcases hcase with hslope | ⟨rfl, rfl, hne⟩ | ⟨rfl, rfl, rfl⟩
  · -- Case 1: different slopes.
    filter_upwards [hsmall] with δ ⟨hδ, hδp, hδq, hδA⟩
    filter_upwards [eventually_far_of_slope_ne (lp := lp) (lq := lq) hbp hbq hslope]
      with R hR
    intro x y hxR hyR hxbad hybad hxy
    have := hR x y δ (by linarith) (by linarith) hxR hyR hxbad hybad
    have := hA13 δ hδ hδA
    linarith
  all_goals
    -- Cases 2 and 3: the same wall. Common estimates on `Δ`.
    have hR : ∀ᶠ R in atTop, ∀ x y : ℂ, R ≤ ‖x‖ →
        ‖x ^ kp * exp (lp * x) - bp‖ < ‖bp‖ / 2 → ‖x - y‖ ≤ 1 / 4 →
        x ≠ 0 ∧ y ≠ 0 ∧
        ‖((lp : ℂ) * x + kp * log x) - (lp * y + kp * log y)‖ ≤ A * ‖x - y‖ ∧
        |(lp : ℝ)| / 2 * ‖x - y‖ ≤ ‖((lp : ℂ) * x + kp * log x) - (lp * y + kp * log y)‖ := by
      filter_upwards [eventually_ge_atTop (4 : ℝ), eventually_ge_atTop (4 * |(kp : ℝ)|),
        eventually_halfplane hlp (k := kp) (Real.log ‖bp‖)] with R hR4 hRk hRhalf
      intro x y hxR hxbad hxy
      have hx0 : x ≠ 0 := by intro h; rw [h, norm_zero] at hxR; linarith
      have hy0 : y ≠ 0 := by
        intro h; rw [h, sub_zero] at hxy; linarith
      have hpinx := pin_of_bad hx0 hbp le_rfl hxbad
      have hre := hRhalf x hxR hpinx
      have hyx : ‖y - x‖ ≤ ‖x‖ / 4 := by rw [norm_sub_rev]; linarith
      obtain ⟨h1, h2⟩ := wall_coord_sub_bounds hlp hx0 hre hyx (by linarith)
      exact ⟨hx0, hy0, h1, h2⟩
  · -- Case 2: same wall, different values.
    set D2 : ℝ := 2 + 4 * ‖bq‖ * A * 13 * K with hD2
    have hD2pos : 0 < D2 := by positivity
    have hgap : 0 < ‖bp - bq‖ / D2 := div_pos (norm_pos_iff.mpr (sub_ne_zero.mpr hne)) hD2pos
    filter_upwards [hsmall, eventually_lt_nhdsGT hgap] with δ ⟨hδ, hδp, hδq, hδA⟩ hδg
    filter_upwards [hR] with R hR
    intro x y hxR _ hxbad hybad hxy
    have h13 := hA13 δ hδ hδA
    obtain ⟨hx0, hy0, hup, _⟩ := hR x y hxR (by linarith) (by linarith)
    have hΔ : ‖((lp : ℂ) * x + kp * log x) - (lp * y + kp * log y)‖ ≤ A * (13 * (K * δ)) :=
      le_trans hup (by gcongr)
    have hgap' := value_gap hx0 hy0 (by linarith) (by linarith) hxbad hybad
    have : 4 * ‖bq‖ * ‖((lp : ℂ) * x + kp * log x) - (lp * y + kp * log y)‖ ≤
        4 * ‖bq‖ * (A * (13 * (K * δ))) := by gcongr
    rw [lt_div_iff₀ hD2pos] at hδg
    exfalso
    have : δ * D2 = 2 * δ + 4 * ‖bq‖ * (A * (13 * (K * δ))) := by rw [hD2]; ring
    linarith
  · -- Case 3: the same excluded point.
    filter_upwards [hsmall] with δ ⟨hδ, hδp, hδq, hδA⟩
    filter_upwards [hR] with R hR
    intro x y hxR _ hxbad hybad hxy
    have h13 := hA13 δ hδ hδA
    obtain ⟨hx0, hy0, hup, hlo⟩ := hR x y hxR (by linarith) (by linarith)
    have hΔ : ‖((lp : ℂ) * x + kp * log x) - (lp * y + kp * log y)‖ ≤ 1 / 4 :=
      le_trans hup (le_trans (by gcongr) hδA)
    have hclose := same_value_close hx0 hy0 hbp hδp hΔ hxbad hybad
    have : 1 / 2 * ‖x - y‖ ≤ |(lp : ℝ)| / 2 * ‖x - y‖ := by gcongr
    calc ‖x - y‖ ≤ 12 * δ / ‖bp‖ := by
          have : 12 * δ / ‖bp‖ = 2 * (6 * δ / ‖bp‖) := by ring
          linarith
      _ = (12 / ‖bp‖) * δ := by ring
      _ ≤ K * δ := by gcongr

/-- A positive lower bound for finitely many nonzero values. -/
theorem exists_pos_le_norm {ι : Type*} [Finite ι] (b : ι → ℂ) (hb : ∀ p, b p ≠ 0) :
    ∃ m : ℝ, 0 < m ∧ ∀ p, m ≤ ‖b p‖ := by
  by_cases hι : Nonempty ι
  · obtain ⟨p₀, hp₀⟩ := Finite.exists_min (fun p => ‖b p‖)
    exact ⟨‖b p₀‖, norm_pos_iff.mpr (hb p₀), hp₀⟩
  · exact ⟨1, one_pos, fun p => absurd ⟨p⟩ hι⟩

/-- **Assembly theorem (`BADPOINT.md` §§4–5).** Take finitely many excluded points `p`, each on
a wall `h_p(x) = x^{k p} e^{l p · x}` with value `b p`. Suppose distinct points lie on walls of
different slope, or on the same wall with different values. Then for every small `δ > 0` the
following holds. If a path has linear speed whenever `|x|` is large and `|h_p(x) − b p| ≥ δ`
for every `p`, then it does not escape to infinity at a finite time. -/
theorem not_tendsto_of_linear_speed_off_walls {ι : Type*} [Finite ι] (k l : ι → ℤ) (b : ι → ℂ)
    (hl : ∀ p, l p ≠ 0) (hb : ∀ p, b p ≠ 0)
    (hwall : ∀ p q, p ≠ q → k p * l q ≠ k q * l p ∨ (k p = k q ∧ l p = l q ∧ b p ≠ b q)) :
    ∀ᶠ δ in 𝓝[>] 0, ∀ (x x' : ℝ → ℂ) (a r C R : ℝ), a < r → 0 ≤ C →
      ContinuousOn x (Ico a r) →
      (∀ t ∈ Ico a r, HasDerivWithinAt x (x' t) (Ici t) t) →
      (∀ t ∈ Ico a r, R ≤ ‖x t‖ → (∀ p, δ ≤ ‖x t ^ k p * exp (l p * x t) - b p‖) →
        ‖x' t‖ ≤ C * ‖x t‖) →
      ¬ Tendsto (fun t => ‖x t‖) (𝓝[<] r) atTop := by
  obtain ⟨m, hm, hmb⟩ := exists_pos_le_norm b hb
  set K : ℝ := 12 / m with hKdef
  have hK : 0 < K := by positivity
  have hKp : ∀ p, 12 / ‖b p‖ ≤ K := fun p =>
    div_le_div_of_nonneg_left (by norm_num) hm (hmb p)
  have hcase : ∀ p q, k p * l q ≠ k q * l p ∨ (k p = k q ∧ l p = l q ∧ b p ≠ b q) ∨
      (k p = k q ∧ l p = l q ∧ b p = b q) := by
    intro p q
    by_cases hpq : p = q
    · subst hpq; exact Or.inr (Or.inr ⟨rfl, rfl, rfl⟩)
    · rcases hwall p q hpq with h | h
      · exact Or.inl h
      · exact Or.inr (Or.inl h)
  have hall : ∀ᶠ δ in 𝓝[>] (0 : ℝ), ∀ pq : ι × ι, ∀ᶠ R in atTop, ∀ x y : ℂ, R ≤ ‖x‖ →
      R ≤ ‖y‖ → ‖x ^ k pq.1 * exp (l pq.1 * x) - b pq.1‖ < δ →
      ‖y ^ k pq.2 * exp (l pq.2 * y) - b pq.2‖ < δ →
      ‖x - y‖ < 13 * (K * δ) → ‖x - y‖ ≤ K * δ :=
    eventually_all.2 fun pq => dichotomy_pair (hl pq.1) (hb pq.1) (hb pq.2) hK (hKp pq.1)
      (hcase pq.1 pq.2)
  filter_upwards [hall, eventually_pos_nhdsGT] with δ hδ hδpos
  intro x x' a r C R har hC hcont hderiv hspeed htend
  have hKδ : 0 < K * δ := by positivity
  -- a common radius `R'` for all pairs
  obtain ⟨R', hR'dich, hR'big⟩ :=
    ((eventually_all.2 hδ).and (eventually_ge_atTop (max R (12 * (K * δ))))).exists
  have hRR' : R ≤ R' := le_trans (le_max_left _ _) hR'big
  have h12R' : 12 * (K * δ) ≤ R' := le_trans (le_max_right _ _) hR'big
  -- the path is eventually beyond `R'`
  have hev : ∀ᶠ t in 𝓝[<] r, R' ≤ ‖x t‖ := htend.eventually (eventually_ge_atTop R')
  obtain ⟨a', ha'r, ha'sub⟩ := mem_nhdsLT_iff_exists_Ioo_subset.mp hev
  set c := max a a' with hc
  have hcr : c < r := max_lt har ha'r
  set a₁ := (c + r) / 2 with ha₁
  have hca₁ : c < a₁ := by rw [ha₁]; linarith
  have ha₁r : a₁ < r := by rw [ha₁]; linarith
  have hsubI : Ico a₁ r ⊆ Ico a r := fun t ht =>
    ⟨le_trans (le_trans (le_max_left _ _) hca₁.le) ht.1, ht.2⟩
  have hlarge : ∀ t ∈ Ico a₁ r, R' ≤ ‖x t‖ := fun t ht =>
    ha'sub ⟨lt_of_le_of_lt (le_max_right a a') (lt_of_lt_of_le hca₁ ht.1), ht.2⟩
  -- the bad set and its clumps
  set Bad : Set ℂ := {z | R' ≤ ‖z‖ ∧ ∃ p, ‖z ^ k p * exp (l p * z) - b p‖ < δ} with hBad
  have hdich : ∀ z ∈ Bad, ∀ w ∈ Bad, ‖z - w‖ < 13 * (K * δ) → ‖z - w‖ ≤ K * δ := by
    rintro z ⟨hzR, p, hp⟩ w ⟨hwR, q, hq⟩ hzw
    exact hR'dich (p, q) z w hzR hwR hp hq hzw
  let st : Setoid Bad :=
    { r := fun z w => ‖(z : ℂ) - w‖ ≤ K * δ
      iseqv :=
        { refl := fun z => by simp only [sub_self, norm_zero]; exact hKδ.le
          symm := fun {z w} h => by rwa [norm_sub_rev]
          trans := fun {z w u} h1 h2 => by
            apply hdich z z.2 u u.2
            calc ‖(z : ℂ) - u‖ ≤ ‖(z : ℂ) - w‖ + ‖(w : ℂ) - u‖ := norm_sub_le_norm_sub_add_norm_sub _ _ _
              _ ≤ K * δ + K * δ := add_le_add h1 h2
              _ < 13 * (K * δ) := by linarith } }
  set S : Set ℂ := Set.range (fun c : Quotient st => ((Quotient.out c : Bad) : ℂ)) with hS
  have hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 6 * (2 * (K * δ)) ≤ ‖s - s'‖ := by
    rintro s ⟨c₁, rfl⟩ s' ⟨c₂, rfl⟩ hne
    by_contra hlt
    push Not at hlt
    have hle : ‖((Quotient.out c₁ : Bad) : ℂ) - (Quotient.out c₂ : Bad)‖ ≤ K * δ :=
      hdich _ (Quotient.out c₁).2 _ (Quotient.out c₂).2 (by linarith)
    have : c₁ = c₂ := Quotient.out_equiv_out.mp hle
    exact hne (by rw [this])
  have hspeed' : ∀ t ∈ Ico a₁ r, (∀ s ∈ S, 2 * (K * δ) ≤ ‖x t - s‖) →
      ‖x' t‖ ≤ C * ‖x t‖ := by
    intro t ht hfar
    apply hspeed t (hsubI ht) (le_trans hRR' (hlarge t ht))
    intro p
    by_contra hlt
    push Not at hlt
    have hmem : x t ∈ Bad := ⟨hlarge t ht, p, hlt⟩
    have hrep := Quotient.mk_out (s := st) (⟨x t, hmem⟩ : Bad)
    have hrep' : ‖((Quotient.out (⟦⟨x t, hmem⟩⟧ : Quotient st) : Bad) : ℂ) - x t‖ ≤ K * δ :=
      hrep
    have := hfar _ ⟨(⟦⟨x t, hmem⟩⟧ : Quotient st), rfl⟩
    rw [norm_sub_rev] at this
    linarith
  exact not_tendsto_of_linear_speed_off_separated ha₁r (by positivity) hC (by linarith) hsep
    (hcont.mono hsubI) (fun t ht => hderiv t (hsubI ht)) hlarge hspeed' htend

end CexpQM
