/-
# Confinement (`BADPOINT.md` §4–5, machine-checked)

**Theorem.** Let `x : [a, r) → ℂ` be a path with `‖x‖ ≥ R`. Let `S ⊂ ℂ` be a set whose points are
pairwise at distance `≥ 6ε`, with `R ≥ 6ε`. Suppose the speed is linear (`‖x'‖ ≤ C‖x‖`) whenever
`x` is at distance `≥ ε` from `S`. Then `x` is bounded on `[a, r)`. In particular it does not escape
to infinity as `t → r⁻`.

Inside the `ε`-discs around `S` *anything* may happen, with arbitrarily large speed. This is the
analytic content of the confinement argument. In the application, `S` is the (separated, for
`|x|` large) set of points `x` with `x^k e^{lx} = b` for one of the finitely many excluded values
`b`. The hypothesis "linear speed off `S`" is the Speed Lemma of `BADPOINT.md` §3, which is
*not* formalised here.

*Proof.* The Lyapunov function `V = G ∘ x` interpolates between `log ‖x‖` and the constant
`log ‖s‖` near each `s ∈ S`, using a smooth bump. Then `|V'| ≤ K` everywhere and
`|V − log ‖x‖| ≤ 1`.
-/
import Mathlib

open Set Filter Topology Metric

namespace CexpQM

/-- `|log a − log b| ≤ |a − b| / min a b` for `a, b > 0`. -/
theorem abs_log_sub_log_le_div_min {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    |Real.log a - Real.log b| ≤ |a - b| / min a b := by
  rcases le_total a b with hab | hab
  · have h1 : Real.log (b / a) ≤ b / a - 1 := Real.log_le_sub_one_of_pos (div_pos hb ha)
    rw [Real.log_div hb.ne' ha.ne'] at h1
    have h2 : b / a - 1 = (b - a) / a := by rw [sub_div, div_self ha.ne']
    rw [min_eq_left hab, abs_sub_comm (Real.log a), abs_sub_comm a,
      abs_of_nonneg (sub_nonneg.mpr (Real.log_le_log ha hab)), abs_of_nonneg (sub_nonneg.mpr hab)]
    linarith
  · have h1 : Real.log (a / b) ≤ a / b - 1 := Real.log_le_sub_one_of_pos (div_pos ha hb)
    rw [Real.log_div ha.ne' hb.ne'] at h1
    have h2 : a / b - 1 = (a - b) / b := by rw [sub_div, div_self hb.ne']
    rw [min_eq_right hab, abs_of_nonneg (sub_nonneg.mpr (Real.log_le_log hb hab)),
      abs_of_nonneg (sub_nonneg.mpr hab)]
    linarith

/-- Near a point `s` with `‖z − s‖ < 3ε ≤ ‖z‖ / 2`, `log ‖z‖` and `log ‖s‖` differ by `≤ 6ε/‖z‖`. -/
theorem abs_log_norm_sub_le {z s : ℂ} {ε : ℝ} (hz : 6 * ε ≤ ‖z‖) (hzs : ‖z - s‖ < 3 * ε) :
    |Real.log ‖z‖ - Real.log ‖s‖| ≤ 6 * ε / ‖z‖ := by
  have hε : 0 < ε := by
    have := norm_nonneg (z - s)
    linarith
  have hzpos : 0 < ‖z‖ := by linarith
  have hdiff : |‖z‖ - ‖s‖| ≤ ‖z - s‖ := abs_norm_sub_norm_le z s
  have hs : ‖z‖ / 2 ≤ ‖s‖ := by
    have := (abs_le.mp hdiff).2
    linarith
  have hspos : 0 < ‖s‖ := by linarith
  have hmin : ‖z‖ / 2 ≤ min ‖z‖ ‖s‖ := le_min (by linarith) hs
  calc |Real.log ‖z‖ - Real.log ‖s‖| ≤ |‖z‖ - ‖s‖| / min ‖z‖ ‖s‖ :=
        abs_log_sub_log_le_div_min hzpos hspos
    _ ≤ (3 * ε) / (‖z‖ / 2) := by
        gcongr
        linarith
    _ = 6 * ε / ‖z‖ := by field_simp; ring

/-- `log ‖·‖` is differentiable at `z ≠ 0`, with derivative of norm `≤ ‖z‖⁻¹`. -/
theorem exists_hasFDerivAt_log_norm {z : ℂ} (hz : z ≠ 0) :
    ∃ L' : ℂ →L[ℝ] ℝ, HasFDerivAt (fun w : ℂ => Real.log ‖w‖) L' z ∧ ‖L'‖ ≤ ‖z‖⁻¹ := by
  have hn : DifferentiableAt ℝ (fun w : ℂ => ‖w‖) z :=
    (contDiffAt_norm ℝ hz (n := 1)).differentiableAt (by norm_num)
  have hpos : ‖z‖ ≠ 0 := norm_ne_zero_iff.mpr hz
  refine ⟨‖z‖⁻¹ • fderiv ℝ (fun w : ℂ => ‖w‖) z, hn.hasFDerivAt.log hpos, ?_⟩
  have h1 : ‖fderiv ℝ (fun w : ℂ => ‖w‖) z‖ ≤ 1 := by
    simpa using norm_fderiv_le_of_lipschitz ℝ (f := fun w : ℂ => ‖w‖) (x₀ := z)
      lipschitzWith_one_norm
  rw [norm_smul, norm_inv, norm_norm]
  calc ‖z‖⁻¹ * ‖fderiv ℝ (fun w : ℂ => ‖w‖) z‖ ≤ ‖z‖⁻¹ * 1 := by gcongr
    _ = ‖z‖⁻¹ := mul_one _

/-- The Lyapunov function: `log ‖z‖`, flattened to `log ‖s‖` near each `s ∈ S`. -/
noncomputable def confG (S : Set ℂ) (ε : ℝ) (φ : ℂ → ℝ) (z : ℂ) : ℝ := by
  classical
  exact if h : ∃ s ∈ S, ‖z - s‖ < 3 * ε then
    Real.log ‖z‖ - φ (z - h.choose) * (Real.log ‖z‖ - Real.log ‖h.choose‖)
  else Real.log ‖z‖

section Props

variable {S : Set ℂ} {ε M : ℝ} {φ : ℂ → ℝ}

theorem confG_eq_local (hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 6 * ε ≤ ‖s - s'‖) {s₀ z : ℂ}
    (hs₀ : s₀ ∈ S) (hz : ‖z - s₀‖ < 3 * ε) :
    confG S ε φ z = Real.log ‖z‖ - φ (z - s₀) * (Real.log ‖z‖ - Real.log ‖s₀‖) := by
  classical
  have h : ∃ s ∈ S, ‖z - s‖ < 3 * ε := ⟨s₀, hs₀, hz⟩
  have hc := h.choose_spec
  have heq : h.choose = s₀ := by
    by_contra hne
    have h6 := hsep _ hc.1 _ hs₀ hne
    have htri : ‖h.choose - s₀‖ ≤ ‖z - s₀‖ + ‖z - h.choose‖ := by
      calc ‖h.choose - s₀‖ = ‖(z - s₀) - (z - h.choose)‖ := by congr 1; ring
        _ ≤ ‖z - s₀‖ + ‖z - h.choose‖ := norm_sub_le _ _
    linarith [hc.2]
  unfold confG
  rw [dite_eq_left_of_eq_true (eq_true h), heq]

theorem confG_eq_log (hφ0 : ∀ w, 2 * ε ≤ ‖w‖ → φ w = 0) {z : ℂ}
    (hz : ∀ s ∈ S, 2 * ε ≤ ‖z - s‖) : confG S ε φ z = Real.log ‖z‖ := by
  classical
  unfold confG
  split_ifs with h
  · rw [hφ0 _ (hz _ h.choose_spec.1)]
    ring
  · rfl

theorem abs_confG_sub_log_le (hφnn : ∀ w, 0 ≤ φ w) (hφle : ∀ w, φ w ≤ 1) {z : ℂ}
    (hz : 6 * ε ≤ ‖z‖) : |confG S ε φ z - Real.log ‖z‖| ≤ 1 := by
  classical
  have hε : 0 ≤ ε ∨ ε < 0 := le_or_gt 0 ε
  unfold confG
  split_ifs with h
  · have hc := h.choose_spec
    have hlog := abs_log_norm_sub_le hz hc.2
    have hzpos : 0 < ‖z‖ := by
      rcases hε with hε | hε
      · have := norm_nonneg (z - h.choose)
        linarith [hc.2]
      · have := norm_nonneg (z - h.choose)
        linarith [hc.2]
    have hratio : 6 * ε / ‖z‖ ≤ 1 := by rw [div_le_one hzpos]; exact hz
    rw [show Real.log ‖z‖ - φ (z - h.choose) * (Real.log ‖z‖ - Real.log ‖h.choose‖)
        - Real.log ‖z‖ = -(φ (z - h.choose) * (Real.log ‖z‖ - Real.log ‖h.choose‖)) by ring,
      abs_neg, abs_mul, abs_of_nonneg (hφnn _)]
    calc φ (z - h.choose) * |Real.log ‖z‖ - Real.log ‖h.choose‖|
        ≤ 1 * |Real.log ‖z‖ - Real.log ‖h.choose‖| := by gcongr; exact hφle _
      _ ≤ 1 := by linarith
  · simp

/-- **Derivative of the Lyapunov function.** At `‖z‖ ≥ 6ε` it is differentiable, with
derivative of norm `≤ (2 + 6εM)/‖z‖`, and with derivative `0` within `ε` of `S`. -/
theorem confG_hasFDerivAt (hε : 0 < ε) (hM : 0 ≤ M)
    (hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 6 * ε ≤ ‖s - s'‖)
    (hφdiff : Differentiable ℝ φ) (hφ1 : ∀ w, ‖w‖ ≤ ε → φ w = 1)
    (hφ0 : ∀ w, 2 * ε ≤ ‖w‖ → φ w = 0) (hφnn : ∀ w, 0 ≤ φ w) (hφle : ∀ w, φ w ≤ 1)
    (hφM : ∀ w, ‖w‖ ≤ 3 * ε → ‖fderiv ℝ φ w‖ ≤ M) {z : ℂ} (hz : 6 * ε ≤ ‖z‖) :
    ∃ G' : ℂ →L[ℝ] ℝ, HasFDerivAt (confG S ε φ) G' z ∧ ‖G'‖ ≤ (2 + 6 * ε * M) / ‖z‖ ∧
      ((∃ s ∈ S, ‖z - s‖ < ε) → G' = 0) := by
  have hzpos : 0 < ‖z‖ := by linarith
  have hz0 : z ≠ 0 := norm_pos_iff.mp hzpos
  have hbound_pos : 0 ≤ (2 + 6 * ε * M) / ‖z‖ := by positivity
  by_cases hA : ∃ s₀ ∈ S, ‖z - s₀‖ < 3 * ε
  · obtain ⟨s₀, hs₀, hzs₀⟩ := hA
    -- near `z`, `confG` agrees with the local formula
    have hopen : IsOpen {w : ℂ | ‖w - s₀‖ < 3 * ε} :=
      isOpen_lt (continuous_norm.comp (continuous_id.sub continuous_const)) continuous_const
    have hev : confG S ε φ =ᶠ[𝓝 z]
        fun w => Real.log ‖w‖ - φ (w - s₀) * (Real.log ‖w‖ - Real.log ‖s₀‖) := by
      filter_upwards [hopen.mem_nhds hzs₀] with w hw
      exact confG_eq_local hsep hs₀ hw
    by_cases hA1 : ‖z - s₀‖ < ε
    · -- flat region: `confG` is locally constant
      have hopen1 : IsOpen {w : ℂ | ‖w - s₀‖ < ε} :=
        isOpen_lt (continuous_norm.comp (continuous_id.sub continuous_const)) continuous_const
      have hev1 : confG S ε φ =ᶠ[𝓝 z] fun _ => Real.log ‖s₀‖ := by
        filter_upwards [hev, hopen1.mem_nhds hA1] with w hw hw1
        rw [hw, hφ1 _ (le_of_lt hw1)]
        ring
      refine ⟨0, (hasFDerivAt_const _ _).congr_of_eventuallyEq hev1, by simpa using hbound_pos,
        fun _ => rfl⟩
    · obtain ⟨L', hL', hL'b⟩ := exists_hasFDerivAt_log_norm hz0
      have hΦ : HasFDerivAt (fun w => φ (w - s₀)) (fderiv ℝ φ (z - s₀)) z := by
        have h1 := (hφdiff (z - s₀)).hasFDerivAt
        have h2 : HasFDerivAt (fun w : ℂ => w - s₀) (ContinuousLinearMap.id ℝ ℂ) z :=
          (hasFDerivAt_id z).sub_const s₀
        have h3 := h1.comp z h2
        rwa [ContinuousLinearMap.comp_id] at h3
      have hH := hL'.sub (hΦ.mul (hL'.sub_const (Real.log ‖s₀‖)))
      refine ⟨_, hH.congr_of_eventuallyEq hev, ?_, ?_⟩
      · have hΦb : ‖fderiv ℝ φ (z - s₀)‖ ≤ M := hφM _ hzs₀.le
        have hlog : |Real.log ‖z‖ - Real.log ‖s₀‖| ≤ 6 * ε / ‖z‖ := abs_log_norm_sub_le hz hzs₀
        have hφz : |φ (z - s₀)| ≤ 1 := by
          rw [abs_of_nonneg (hφnn _)]; exact hφle _
        calc ‖L' - (φ (z - s₀) • L' + (Real.log ‖z‖ - Real.log ‖s₀‖) • fderiv ℝ φ (z - s₀))‖
            ≤ ‖L'‖ + (‖φ (z - s₀) • L'‖ +
                ‖(Real.log ‖z‖ - Real.log ‖s₀‖) • fderiv ℝ φ (z - s₀)‖) := by
              refine (norm_sub_le _ _).trans ?_
              gcongr
              exact norm_add_le _ _
          _ = ‖L'‖ + (|φ (z - s₀)| * ‖L'‖ +
                |Real.log ‖z‖ - Real.log ‖s₀‖| * ‖fderiv ℝ φ (z - s₀)‖) := by
              rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs]
          _ ≤ ‖z‖⁻¹ + (1 * ‖z‖⁻¹ + (6 * ε / ‖z‖) * M) := by
              gcongr
          _ = (2 + 6 * ε * M) / ‖z‖ := by field_simp; ring
      · rintro ⟨s, hs, hzs⟩
        exfalso
        have heq : s = s₀ := by
          by_contra hne
          have h6 := hsep _ hs _ hs₀ hne
          have htri : ‖s - s₀‖ ≤ ‖z - s₀‖ + ‖z - s‖ := by
            calc ‖s - s₀‖ = ‖(z - s₀) - (z - s)‖ := by congr 1; ring
              _ ≤ ‖z - s₀‖ + ‖z - s‖ := norm_sub_le _ _
          linarith
        rw [heq] at hzs
        exact hA1 hzs
  · -- far from `S`: `confG = log ‖·‖` on a neighbourhood
    push Not at hA
    have hev : confG S ε φ =ᶠ[𝓝 z] fun w => Real.log ‖w‖ := by
      filter_upwards [ball_mem_nhds z hε] with w hw
      apply confG_eq_log hφ0
      intro s hs
      have h3 := hA s hs
      have hwz : ‖w - z‖ < ε := by simpa [dist_eq_norm] using hw
      have htri : ‖z - s‖ ≤ ‖w - z‖ + ‖w - s‖ := by
        calc ‖z - s‖ = ‖(w - s) - (w - z)‖ := by congr 1; ring
          _ ≤ ‖w - s‖ + ‖w - z‖ := norm_sub_le _ _
          _ = ‖w - z‖ + ‖w - s‖ := add_comm _ _
      linarith
    obtain ⟨L', hL', hL'b⟩ := exists_hasFDerivAt_log_norm hz0
    refine ⟨L', hL'.congr_of_eventuallyEq hev, ?_, ?_⟩
    · calc ‖L'‖ ≤ ‖z‖⁻¹ := hL'b
        _ ≤ (2 + 6 * ε * M) / ‖z‖ := by
          rw [inv_eq_one_div]
          gcongr
          nlinarith
    · rintro ⟨s, hs, hzs⟩
      exfalso
      linarith [hA s hs]

end Props

/-- **Confinement theorem.** A path with linear speed away from an `ε`-neighbourhood of a
`6ε`-separated set `S` (and arbitrary behaviour inside it) stays bounded on `[a, r)`. -/
theorem bounded_of_linear_speed_off_separated {x x' : ℝ → ℂ} {a r C ε R : ℝ} {S : Set ℂ}
    (hε : 0 < ε) (hC : 0 ≤ C) (hR : 6 * ε ≤ R)
    (hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 6 * ε ≤ ‖s - s'‖)
    (hcont : ContinuousOn x (Ico a r))
    (hderiv : ∀ t ∈ Ico a r, HasDerivWithinAt x (x' t) (Ici t) t)
    (hlarge : ∀ t ∈ Ico a r, R ≤ ‖x t‖)
    (hspeed : ∀ t ∈ Ico a r, (∀ s ∈ S, ε ≤ ‖x t - s‖) → ‖x' t‖ ≤ C * ‖x t‖) :
    ∃ B, ∀ t ∈ Ico a r, ‖x t‖ ≤ B := by
  -- the bump function
  let f : ContDiffBump (0 : ℂ) := ⟨ε, 2 * ε, hε, by linarith⟩
  have hφdiff : Differentiable ℝ (f : ℂ → ℝ) := (f.contDiff (n := 1)).differentiable (by norm_num)
  have hφ1 : ∀ w : ℂ, ‖w‖ ≤ ε → f w = 1 := fun w hw =>
    f.one_of_mem_closedBall (by simpa [mem_closedBall, dist_eq_norm] using hw)
  have hφ0 : ∀ w : ℂ, 2 * ε ≤ ‖w‖ → f w = 0 := fun w hw =>
    f.zero_of_le_dist (by simpa [dist_eq_norm] using hw)
  have hφnn : ∀ w : ℂ, 0 ≤ f w := fun w => f.nonneg
  have hφle : ∀ w : ℂ, f w ≤ 1 := fun w => f.le_one
  obtain ⟨M₀, hM₀⟩ := (isCompact_closedBall (0 : ℂ) (3 * ε)).exists_bound_of_continuousOn
    (((f.contDiff (n := 1)).continuous_fderiv (by norm_num)).continuousOn)
  set M := max M₀ 0
  have hM : 0 ≤ M := le_max_right _ _
  have hφM : ∀ w : ℂ, ‖w‖ ≤ 3 * ε → ‖fderiv ℝ (f : ℂ → ℝ) w‖ ≤ M := fun w hw =>
    (hM₀ w (by simpa [mem_closedBall, dist_eq_norm] using hw)).trans (le_max_left _ _)
  set G := confG S ε (f : ℂ → ℝ)
  set K := (2 + 6 * ε * M) * C
  have hK : 0 ≤ K := by positivity
  -- derivative data along the path
  have hdata : ∀ t ∈ Ico a r, ∃ G' : ℂ →L[ℝ] ℝ, HasFDerivAt G G' (x t) ∧
      ‖G'‖ ≤ (2 + 6 * ε * M) / ‖x t‖ ∧ ((∃ s ∈ S, ‖x t - s‖ < ε) → G' = 0) :=
    fun t ht => confG_hasFDerivAt hε hM hsep hφdiff hφ1 hφ0 hφnn hφle hφM
      ((hR.trans (hlarge t ht)))
  have hVderiv : ∀ t, ∃ v : ℝ, t ∈ Ico a r →
      (HasDerivWithinAt (fun s => G (x s)) v (Ici t) t ∧ ‖v‖ ≤ K) := by
    intro t
    by_cases ht : t ∈ Ico a r
    · obtain ⟨G', hG', hG'b, hG'0⟩ := hdata t ht
      refine ⟨G' (x' t), fun _ => ⟨hG'.comp_hasDerivWithinAt t (hderiv t ht), ?_⟩⟩
      have hxpos : 0 < ‖x t‖ := lt_of_lt_of_le (by linarith) (hlarge t ht)
      by_cases hgood : ∀ s ∈ S, ε ≤ ‖x t - s‖
      · calc ‖G' (x' t)‖ ≤ ‖G'‖ * ‖x' t‖ := G'.le_opNorm _
          _ ≤ ((2 + 6 * ε * M) / ‖x t‖) * (C * ‖x t‖) := by
              gcongr
              exact hspeed t ht hgood
          _ = K := by simp only [K]; field_simp
      · push Not at hgood
        rw [hG'0 hgood]
        simpa using hK
    · exact ⟨0, fun h => absurd h ht⟩
  choose v hv using hVderiv
  -- `V` is continuous on `[a, r)`
  have hVcont : ContinuousOn (fun s => G (x s)) (Ico a r) := by
    intro t ht
    obtain ⟨G', hG', -, -⟩ := hdata t ht
    exact hG'.continuousAt.comp_continuousWithinAt (hcont t ht)
  refine ⟨Real.exp (G (x a) + K * (r - a) + 1), fun t ht => ?_⟩
  have hsub : Icc a t ⊆ Ico a r := fun s hs => ⟨hs.1, lt_of_le_of_lt hs.2 ht.2⟩
  have hsub' : Ico a t ⊆ Ico a r := Ico_subset_Ico_right ht.2.le
  have hmv := norm_image_sub_le_of_norm_deriv_right_le_segment (hVcont.mono hsub)
    (fun s hs => (hv s (hsub' hs)).1) (fun s hs => (hv s (hsub' hs)).2) t ⟨ht.1, le_rfl⟩
  have hxpos : 0 < ‖x t‖ := lt_of_lt_of_le (by linarith) (hlarge t ht)
  have hclose := abs_confG_sub_log_le (S := S) hφnn hφle (hR.trans (hlarge t ht))
  have h1 : G (x t) - G (x a) ≤ K * (t - a) := by
    have := (abs_le.mp (by simpa [Real.norm_eq_abs] using hmv)).2
    linarith
  have h2 : K * (t - a) ≤ K * (r - a) := by
    gcongr
    exact ht.2.le
  have h3 : Real.log ‖x t‖ ≤ G (x a) + K * (r - a) + 1 := by
    have := (abs_le.mp hclose).1
    linarith
  calc ‖x t‖ = Real.exp (Real.log ‖x t‖) := (Real.exp_log hxpos).symm
    _ ≤ Real.exp (G (x a) + K * (r - a) + 1) := Real.exp_le_exp.mpr h3

/-- **Confinement theorem, escape form.** -/
theorem not_tendsto_of_linear_speed_off_separated {x x' : ℝ → ℂ} {a r C ε R : ℝ} {S : Set ℂ}
    (har : a < r) (hε : 0 < ε) (hC : 0 ≤ C) (hR : 6 * ε ≤ R)
    (hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 6 * ε ≤ ‖s - s'‖)
    (hcont : ContinuousOn x (Ico a r))
    (hderiv : ∀ t ∈ Ico a r, HasDerivWithinAt x (x' t) (Ici t) t)
    (hlarge : ∀ t ∈ Ico a r, R ≤ ‖x t‖)
    (hspeed : ∀ t ∈ Ico a r, (∀ s ∈ S, ε ≤ ‖x t - s‖) → ‖x' t‖ ≤ C * ‖x t‖) :
    ¬ Tendsto (fun t => ‖x t‖) (𝓝[<] r) atTop := by
  obtain ⟨B, hB⟩ := bounded_of_linear_speed_off_separated hε hC hR hsep hcont hderiv hlarge hspeed
  intro htend
  have hev : ∀ᶠ t in 𝓝[<] r, B + 1 ≤ ‖x t‖ := htend.eventually (eventually_ge_atTop (B + 1))
  have hmem : ∀ᶠ t in 𝓝[<] r, t ∈ Ioo a r := Ioo_mem_nhdsLT har
  obtain ⟨t, h1, h2⟩ := (hev.and hmem).exists
  have := hB t ⟨h2.1.le, h2.2⟩
  linarith

end CexpQM
