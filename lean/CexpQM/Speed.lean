/-
# The speed criterion (see `LOCKING.md`, §1)

A solution path that escapes to infinity as `t → r⁻`, with `r` finite, must move superlinearly
fast. If `‖γ'‖ ≤ K‖γ‖ + ε` on `[a, r)`, Grönwall's inequality bounds `γ` on `[a, r)`, so
`‖γ(t)‖ ↛ ∞`. This turns WACP into a question about the *speed* of the path, which is what the
N = 1 proof and the Pinning Lemma in `LOCKING.md` exploit.
-/
import Mathlib

open Set Filter Topology

namespace CexpQM

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- **Speed criterion, quantitative form.** If the speed of `γ` grows at most linearly in `‖γ‖`
on `[a, r)`, then `γ` is bounded on `[a, r)` by an explicit Grönwall bound. -/
theorem norm_le_of_linear_speed {γ γ' : ℝ → E} {a r K ε : ℝ} (hK : 0 ≤ K) (hε : 0 ≤ ε)
    (hcont : ContinuousOn γ (Ico a r))
    (hderiv : ∀ t ∈ Ico a r, HasDerivWithinAt γ (γ' t) (Ici t) t)
    (hspeed : ∀ t ∈ Ico a r, ‖γ' t‖ ≤ K * ‖γ t‖ + ε) :
    ∀ t ∈ Ico a r, ‖γ t‖ ≤ gronwallBound ‖γ a‖ K ε (r - a) := by
  intro t ht
  have hsub : Icc a t ⊆ Ico a r := fun s hs => ⟨hs.1, lt_of_le_of_lt hs.2 ht.2⟩
  have hsub' : Ico a t ⊆ Ico a r := Ico_subset_Ico_right ht.2.le
  have key := norm_le_gronwallBound_of_norm_deriv_right_le (hcont.mono hsub)
    (fun s hs => hderiv s (hsub' hs)) le_rfl (fun s hs => hspeed s (hsub' hs)) t
    ⟨ht.1, le_rfl⟩
  refine key.trans (gronwallBound_mono (norm_nonneg _) hε hK ?_)
  linarith [ht.2]

/-- **Speed criterion.** A path with at most linear speed does not escape to infinity at a finite
time `r`. -/
theorem not_tendsto_atTop_of_linear_speed {γ γ' : ℝ → E} {a r K ε : ℝ} (har : a < r)
    (hK : 0 ≤ K) (hε : 0 ≤ ε)
    (hcont : ContinuousOn γ (Ico a r))
    (hderiv : ∀ t ∈ Ico a r, HasDerivWithinAt γ (γ' t) (Ici t) t)
    (hspeed : ∀ t ∈ Ico a r, ‖γ' t‖ ≤ K * ‖γ t‖ + ε) :
    ¬ Tendsto (fun t => ‖γ t‖) (𝓝[<] r) atTop := by
  intro htend
  set B := gronwallBound ‖γ a‖ K ε (r - a)
  have hev : ∀ᶠ t in 𝓝[<] r, B + 1 ≤ ‖γ t‖ := htend.eventually (eventually_ge_atTop (B + 1))
  have hmem : ∀ᶠ t in 𝓝[<] r, t ∈ Ioo a r := Ioo_mem_nhdsLT har
  obtain ⟨t, h1, h2⟩ := (hev.and hmem).exists
  have := norm_le_of_linear_speed hK hε hcont hderiv hspeed t ⟨h2.1.le, h2.2⟩
  linarith

end CexpQM
