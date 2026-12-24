/-
# Exp-generic points (tool (T5) in `N2_WACP.md`)

For every non-zero `P ∈ ℂ[X][Y]`, the entire function `c ↦ P(c, e^c)` is not identically zero:
`z` and `e^z` are algebraically independent functions. Hence, for any countable set of non-zero
`P`, all but countably many `c ∈ ℂ` satisfy `P(c, e^c) ≠ 0` for every such `P`. In other words,
`c` and `e^c` are algebraically independent over any given countable field. This is what lets
Step 1 of the N = 2 reduction pick a cluster value `c` with `trdeg(c, e^c) = 2`.
-/
import CexpQM.Basic

open Set Filter Topology Polynomial

namespace CexpQM

/-- `evalExp P c = P(c, e^c)` for `P = ∑ⱼ pⱼ(X) Yʲ ∈ ℂ[X][Y]`. The outer variable is `Y`. -/
noncomputable def evalExp (P : ℂ[X][X]) (c : ℂ) : ℂ :=
  ∑ j ∈ Finset.range (P.natDegree + 1), (P.coeff j).eval c * Complex.exp c ^ j

theorem differentiable_evalExp (P : ℂ[X][X]) : Differentiable ℂ (evalExp P) := by
  unfold evalExp
  fun_prop

/-- `p(x)·e^{-x} → 0` as `x → +∞` along the reals, for any complex polynomial `p`. -/
theorem tendsto_poly_mul_exp_neg (p : ℂ[X]) :
    Tendsto (fun x : ℝ => p.eval (x : ℂ) * Complex.exp (-(x : ℂ))) atTop (𝓝 0) := by
  have h : ∀ x : ℝ, p.eval (x : ℂ) * Complex.exp (-(x : ℂ)) =
      ∑ i ∈ Finset.range (p.natDegree + 1),
        p.coeff i * (((x ^ i * Real.exp (-x) : ℝ)) : ℂ) := by
    intro x
    rw [eval_eq_sum_range, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    push_cast
    ring
  simp_rw [h]
  rw [show (0 : ℂ) = ∑ i ∈ Finset.range (p.natDegree + 1), p.coeff i * ((0 : ℝ) : ℂ) by simp]
  refine tendsto_finsetSum _ fun i _ => tendsto_const_nhds.mul ?_
  exact (Complex.continuous_ofReal.tendsto 0).comp (Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero i)

/-- **`z` and `e^z` are algebraically independent:** for `P ≠ 0`, the function `c ↦ P(c, e^c)`
is not identically zero. -/
theorem evalExp_not_identically_zero {P : ℂ[X][X]} (hP : P ≠ 0) : ¬ ∀ c, evalExp P c = 0 := by
  intro hzero
  obtain ⟨J, hJ⟩ : ∃ J, J = P.natDegree := ⟨_, rfl⟩
  obtain ⟨pJ, hpJdef⟩ : ∃ pJ, pJ = P.coeff J := ⟨_, rfl⟩
  have hpJ : pJ ≠ 0 := by
    rw [hpJdef, hJ]
    exact leadingCoeff_ne_zero.mpr hP
  -- `g x = ∑_{j<J} pⱼ(x) e^{(j-J)x}`
  let g : ℝ → ℂ := fun x =>
    ∑ j ∈ Finset.range J, (P.coeff j).eval (x : ℂ) * Complex.exp (((j : ℂ) - J) * x)
  have hid : ∀ x : ℝ, pJ.eval (x : ℂ) = - g x := by
    intro x
    have h0 := hzero x
    unfold evalExp at h0
    rw [← hJ, Finset.sum_range_succ, ← hpJdef] at h0
    have hexpJ : Complex.exp (x : ℂ) ^ J ≠ 0 := pow_ne_zero _ (Complex.exp_ne_zero _)
    have hsplit : ∀ j : ℕ, Complex.exp (x : ℂ) ^ j
        = Complex.exp (x : ℂ) ^ J * Complex.exp (((j : ℂ) - J) * x) := by
      intro j
      rw [← Complex.exp_natCast_mul, ← Complex.exp_natCast_mul, ← Complex.exp_add]
      congr 1
      ring
    have h1 : (∑ j ∈ Finset.range J, (P.coeff j).eval (x : ℂ) * Complex.exp (x : ℂ) ^ j)
        = Complex.exp (x : ℂ) ^ J * g x := by
      simp only [g, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [hsplit j]
      ring
    rw [h1] at h0
    have h2 : Complex.exp (x : ℂ) ^ J * (g x + pJ.eval (x : ℂ)) = 0 := by
      rw [mul_add, ← h0]
      ring
    have h3 := (mul_eq_zero.mp h2).resolve_left hexpJ
    linear_combination h3
  -- `g x → 0`
  have hg : Tendsto g atTop (𝓝 0) := by
    rw [show (0 : ℂ) = ∑ j ∈ Finset.range J, (0 : ℂ) by simp]
    refine tendsto_finsetSum _ fun j hj => ?_
    have hjJ : j < J := Finset.mem_range.mp hj
    refine squeeze_zero_norm' ?_ ((tendsto_poly_mul_exp_neg (P.coeff j)).norm.trans (by simp))
    filter_upwards [eventually_ge_atTop (0 : ℝ)] with x hx
    rw [norm_mul, norm_mul]
    gcongr
    rw [Complex.norm_exp, Complex.norm_exp]
    apply Real.exp_le_exp.mpr
    have : ((((j : ℂ) - J) * x).re) = ((j : ℝ) - J) * x := by simp
    rw [this]
    have hneg : (-(x : ℂ)).re = -x := by simp
    rw [hneg]
    have hjJ' : (j : ℝ) - J ≤ -1 := by
      have : (j : ℝ) + 1 ≤ J := by exact_mod_cast hjJ
      linarith
    nlinarith
  -- hence `pJ(x) → 0`, impossible for a non-zero polynomial
  have hpJlim : Tendsto (fun x : ℝ => pJ.eval (x : ℂ)) atTop (𝓝 0) := by
    have := hg.neg
    simp only [neg_zero] at this
    exact this.congr fun x => (hid x).symm
  by_cases hdeg : 0 < degree pJ
  · have hinf := pJ.tendsto_norm_atTop hdeg (z := fun x : ℝ => (x : ℂ))
      (by simpa using tendsto_abs_atTop_atTop)
    exact not_tendsto_atTop_of_tendsto_nhds hpJlim.norm hinf
  · have hc : pJ = C (pJ.coeff 0) := eq_C_of_degree_le_zero (not_lt.mp hdeg)
    have hc0 : pJ.coeff 0 ≠ 0 := by
      intro h
      apply hpJ
      rw [hc, h, C_0]
    have hconst : Tendsto (fun x : ℝ => pJ.eval (x : ℂ)) atTop (𝓝 (pJ.coeff 0)) := by
      rw [hc]
      simp
    exact hc0 (tendsto_nhds_unique hconst hpJlim)

/-- The set where some `P` from a countable family of non-zero polynomials has `P(c, e^c) = 0`
is countable. -/
theorem countable_expSpecial {S : Set ℂ[X][X]} (hS : S.Countable) (h0 : ∀ P ∈ S, P ≠ 0) :
    {c : ℂ | ∃ P ∈ S, evalExp P c = 0}.Countable := by
  have : {c : ℂ | ∃ P ∈ S, evalExp P c = 0} = ⋃ P ∈ S, {c | evalExp P c = 0} := by
    ext c
    simp
  rw [this]
  refine hS.biUnion fun P hP => ?_
  rcases zeros_countable_or_univ (differentiable_evalExp P) with h | h
  · exact h
  · exfalso
    apply evalExp_not_identically_zero (h0 P hP)
    intro c
    have : c ∈ {c | evalExp P c = 0} := h ▸ mem_univ c
    exact this

/-- **Exp-generic points exist in every uncountable set.** If `K ⊆ ℂ` is uncountable and `S` is
a countable family of non-zero polynomials, some `c ∈ K` has `P(c, e^c) ≠ 0` for all `P ∈ S`. -/
theorem exists_expGeneric {K : Set ℂ} (hK : ¬ K.Countable) {S : Set ℂ[X][X]}
    (hS : S.Countable) (h0 : ∀ P ∈ S, P ≠ 0) :
    ∃ c ∈ K, ∀ P ∈ S, evalExp P c ≠ 0 := by
  by_contra hall
  push Not at hall
  apply hK
  refine (countable_expSpecial hS h0).mono fun c hc => ?_
  obtain ⟨P, hP, hPc⟩ := hall c hc
  exact ⟨P, hP, hPc⟩

end CexpQM
