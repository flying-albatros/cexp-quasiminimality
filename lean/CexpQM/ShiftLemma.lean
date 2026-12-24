/-
# The shift lemma: the algebraic core of the Speed Lemma (`BADPOINT.md` §3(a))

Write `F = Σ c_{α,ν} x^α E^ν` with `E = e^x`, and let `𝔡 = x·d/dx`. Then
`𝔡(x^α E^ν) = (α + ν x)·x^α E^ν`. So the coefficient of `x^α E^ν` in `𝔡F` is

  `d(α, ν) = α·c(α, ν) + ν·c(α − 1, ν)`.

In a region where `|x^α E^ν| = exp(αL + νX)`, with `L = log|x| > 0` and `X = Re x`, suppose
`F` has a unique dominant monomial `p*`, which is not the constant monomial. Then `𝔡F` has a
monomial at least as large as `p*` with nonzero coefficient. If `ν* ≠ 0`, then
`p* + (1, 0)` is the *unique* dominant monomial of `𝔡F`, with coefficient `ν*·c(p*)`.

That is exactly the case analysis of `BADPOINT.md` §3(a). Here it is proved for arbitrary
finitely or infinitely supported coefficient functions on `ℝ × ℝ`.
-/
import Mathlib

namespace CexpQM

/-- The coefficient function of `𝔡F`. -/
def shiftDeriv (c : ℝ × ℝ → ℂ) (q : ℝ × ℝ) : ℂ := q.1 * c q + q.2 * c (q - (1, 0))

/-- The weight `αL + νX` of the monomial `x^α E^ν`. -/
def wt (L X : ℝ) (q : ℝ × ℝ) : ℝ := q.1 * L + q.2 * X

theorem wt_add_one (L X : ℝ) (q : ℝ × ℝ) : wt L X (q + (1, 0)) = wt L X q + L := by
  simp [wt]; ring

theorem wt_sub_one (L X : ℝ) (q : ℝ × ℝ) : wt L X (q - (1, 0)) = wt L X q - L := by
  simp [wt]; ring

/-- **Shift lemma, existence.** If `p` is the unique dominant monomial of `F` and is not
constant, then `𝔡F` has a nonzero coefficient at a monomial of weight at least `wt p`. -/
theorem shift_lemma {c : ℝ × ℝ → ℂ} {L X : ℝ} (hL : 0 < L) {p : ℝ × ℝ} (hp : c p ≠ 0)
    (hp0 : p ≠ 0) (hmax : ∀ q, c q ≠ 0 → q ≠ p → wt L X q < wt L X p) :
    ∃ q, shiftDeriv c q ≠ 0 ∧ wt L X p ≤ wt L X q := by
  by_cases hν : p.2 = 0
  · -- `ν* = 0`: the coefficient at `p` itself is `α*·c(p) ≠ 0`.
    have hα : p.1 ≠ 0 := by
      intro hα; exact hp0 (Prod.ext hα hν)
    refine ⟨p, ?_, le_rfl⟩
    simp only [shiftDeriv, hν, Complex.ofReal_zero, zero_mul, add_zero]
    exact mul_ne_zero (by exact_mod_cast hα) hp
  · -- `ν* ≠ 0`: the coefficient at `p + (1,0)` is `ν*·c(p) ≠ 0`.
    refine ⟨p + (1, 0), ?_, by rw [wt_add_one]; linarith⟩
    have hc : c (p + (1, 0)) = 0 := by
      by_contra h
      have hne : p + (1, 0) ≠ p := by
        intro h'; have := congrArg Prod.fst h'; simp at this
      have := hmax _ h hne
      rw [wt_add_one] at this; linarith
    simp only [shiftDeriv, hc, mul_zero, zero_add, add_sub_cancel_right]
    exact mul_ne_zero (by simpa using hν) hp

/-- **Shift lemma, uniqueness.** If moreover `ν* ≠ 0`, then `p + (1,0)` strictly dominates
every other monomial of `𝔡F`. So `|𝔡F| ≈ |ν* c*|·|x|·|m*|` in the region. -/
theorem shift_lemma_unique {c : ℝ × ℝ → ℂ} {L X : ℝ} (hL : 0 < L) {p : ℝ × ℝ}
    (hmax : ∀ q, c q ≠ 0 → q ≠ p → wt L X q < wt L X p) :
    ∀ q, shiftDeriv c q ≠ 0 → q ≠ p + (1, 0) → wt L X q < wt L X (p + (1, 0)) := by
  intro q hq hne
  rw [wt_add_one]
  by_cases hcq : c q = 0
  · -- then `c(q − (1,0)) ≠ 0`
    have hc' : c (q - (1, 0)) ≠ 0 := by
      intro h; apply hq; simp [shiftDeriv, hcq, h]
    have hne' : q - (1, 0) ≠ p := by
      intro h; apply hne; rw [← h]; simp
    have := hmax _ hc' hne'
    rw [wt_sub_one] at this; linarith
  · by_cases hqp : q = p
    · rw [hqp]; linarith
    · have := hmax q hcq hqp; linarith

/-- **Speed bound from domination.** If `|F_t| ≤ C₁·M` and `|𝔡F| ≥ c₂·M` with `c₂ > 0`, then
`|x'| = |x|·|F_t|/|𝔡F| ≤ (C₁/c₂)·|x|`. -/
theorem speed_of_domination {x Ft dF M C₁ c₂ : ℝ} (hx : 0 ≤ x) (hM : 0 < M) (hc₂ : 0 < c₂)
    (hFt : |Ft| ≤ C₁ * M) (hdF : c₂ * M ≤ |dF|) :
    x * |Ft| / |dF| ≤ C₁ / c₂ * x := by
  have hdFpos : 0 < |dF| := lt_of_lt_of_le (by positivity) hdF
  rw [div_le_iff₀ hdFpos]
  have h1 : x * |Ft| ≤ x * (C₁ * M) := mul_le_mul_of_nonneg_left hFt hx
  have h2 : C₁ / c₂ * x * (c₂ * M) = x * (C₁ * M) := by field_simp
  have hC₁ : 0 ≤ C₁ := by
    have := abs_nonneg Ft
    by_contra h; push Not at h; nlinarith
  have h3 : C₁ / c₂ * x * (c₂ * M) ≤ C₁ / c₂ * x * |dF| :=
    mul_le_mul_of_nonneg_left hdF (by positivity)
  linarith

end CexpQM
