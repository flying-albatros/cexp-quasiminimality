/-
# Pinning ⇒ no escape (the topological core of `PINNING.md`)

Suppose a continuous path stays, at every time, within `ε` of some point of a set `S` whose
points are `3ε`-separated. Then it stays within `ε` of **one** point of `S` for all time. In
particular it is bounded, and cannot escape to infinity at a finite time.

`PINNING.md` argues that the exact conservation laws `G = 2πi n` along a solution path force
this situation: the path's residues are pinned near the common zeros of leading
coefficients. No speed estimate is needed for this step, only continuity.

The proof uses the intermediate value theorem on the connected interval `[a, r)`. The function
`t ↦ ‖x t − s₀‖` starts below `ε` and can never take a value in `[ε, 2ε]`.
-/
import Mathlib

open Set Filter Topology

namespace CexpQM

/-- **Pinned paths stay near one point.** -/
theorem stays_near_one_point {E : Type*} [NormedAddCommGroup E] {x : ℝ → E} {a r ε : ℝ}
    {S : Set E} (har : a < r)
    (hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 3 * ε ≤ ‖s - s'‖)
    (hcont : ContinuousOn x (Ico a r))
    (hpin : ∀ t ∈ Ico a r, ∃ s ∈ S, ‖x t - s‖ < ε) :
    ∃ s ∈ S, ∀ t ∈ Ico a r, ‖x t - s‖ < ε := by
  have ha : a ∈ Ico a r := ⟨le_rfl, har⟩
  obtain ⟨s₀, hs₀S, hs₀⟩ := hpin a ha
  refine ⟨s₀, hs₀S, ?_⟩
  -- the distance to `s₀` never lies in `[ε, 2ε]`
  have hgap : ∀ t ∈ Ico a r, ‖x t - s₀‖ < ε ∨ 2 * ε < ‖x t - s₀‖ := by
    intro t ht
    obtain ⟨s, hsS, hs⟩ := hpin t ht
    by_cases hss : s = s₀
    · left; rw [← hss]; exact hs
    · right
      have h1 := hsep s hsS s₀ hs₀S hss
      have h2 : ‖s - s₀‖ ≤ ‖s - x t‖ + ‖x t - s₀‖ := norm_sub_le_norm_sub_add_norm_sub _ _ _
      rw [norm_sub_rev s (x t)] at h2
      linarith
  have hε : 0 < ε := lt_of_le_of_lt (norm_nonneg _) hs₀
  intro t ht
  rcases hgap t ht with h | h
  · exact h
  · exfalso
    -- intermediate value theorem on the connected set `[a, r)`
    have hg : ContinuousOn (fun s => ‖x s - s₀‖) (Ico a r) :=
      (hcont.sub continuousOn_const).norm
    have hivt := isPreconnected_Ico.intermediate_value ha ht hg
    have hmid : (3 / 2) * ε ∈ Icc (‖x a - s₀‖) (‖x t - s₀‖) := ⟨by linarith, by linarith⟩
    obtain ⟨t', ht', heq⟩ := hivt hmid
    simp only at heq
    rcases hgap t' ht' with h' | h'
    · rw [heq] at h'; linarith
    · rw [heq] at h'; linarith

/-- **Pinning ⇒ no escape.** -/
theorem not_tendsto_of_pinned {E : Type*} [NormedAddCommGroup E] {x : ℝ → E} {a r ε : ℝ}
    {S : Set E} (har : a < r)
    (hsep : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → 3 * ε ≤ ‖s - s'‖)
    (hcont : ContinuousOn x (Ico a r))
    (hpin : ∀ t ∈ Ico a r, ∃ s ∈ S, ‖x t - s‖ < ε) :
    ¬ Tendsto (fun t => ‖x t‖) (𝓝[<] r) atTop := by
  obtain ⟨s, _, hs⟩ := stays_near_one_point har hsep hcont hpin
  intro htend
  have hev : ∀ᶠ t in 𝓝[<] r, ‖s‖ + ε + 1 ≤ ‖x t‖ :=
    htend.eventually (eventually_ge_atTop _)
  have hmem : ∀ᶠ t in 𝓝[<] r, t ∈ Ioo a r := Ioo_mem_nhdsLT har
  obtain ⟨t, h1, h2⟩ := (hev.and hmem).exists
  have h3 := hs t ⟨h2.1.le, h2.2⟩
  have h4 : ‖x t‖ ≤ ‖x t - s‖ + ‖s‖ := by
    have := norm_add_le (x t - s) s; simpa using this
  linarith

end CexpQM
