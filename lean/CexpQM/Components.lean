/-
# Beyond Boxall: one existential quantifier, the "component lemma"

This file supports the new partial result in `PROOF_ATTEMPT.md`. Write `π` for the projection
`(x, y) ↦ x`. For a quantifier-free `ψ(x, y)` and a term `P(x, y)`, the set
`{x | ∃ y, P(x,y) = 0 ∧ ψ(x,y)}` splits as a countable union over the irreducible components
`C` of the curve `P = 0`. So it is countable or co-countable as soon as every non-vertical
component has co-countable projection `π C`. Call that the **component lemma**.

Formalised here:

* `open_eq_empty_or_compl_countable` and `coCount_of_almostOpen`: a topological criterion for a
  set to be countable or co-countable. Countably many "escape points" on the boundary of the
  interior are enough.
* `zeroFree_fibres_finite`: the heart of the component lemma when `P` is polynomial in `x`.
  If `F(x, y) = ∑_{k ≤ ν} c_k(y) xᵏ` with entire `c_k`, and `F` is not of the form `p(x)·g(y)`,
  then only finitely many fibres `F(x, ·)` are zero-free, so the projection of `F = 0` is
  cofinite. This assumes Borel's theorem (1897) on exponentials, stated as the explicit
  hypothesis `BorelTheorem`. The proof is Lagrange interpolation plus Borel.
* `zeroFree_fibres_polyY_countable`: the easy case where `P` is polynomial in `y`.

Not formalised (it needs global complex-analytic geometry, which Mathlib lacks): the
decomposition of an analytic curve into countably many irreducible components, and the
factorisation over the field of meromorphic functions that identifies the components with the
zero sets of the `F` above.
-/
import CexpQM.Basic

open Set Filter Topology Polynomial

namespace CexpQM

/-! ## 1. A topological criterion -/

/-- An open subset of `ℂ` with countable frontier is empty or co-countable, because the
complement of a countable set in `ℂ` is connected. -/
theorem open_eq_empty_or_compl_countable {U : Set ℂ} (hU : IsOpen U)
    (hfr : (frontier U).Countable) : U = ∅ ∨ Uᶜ.Countable := by
  have hconn : IsPreconnected (frontier U)ᶜ :=
    (hfr.isConnected_compl_of_one_lt_rank (by simp [Complex.rank_real_complex])).isPreconnected
  have hcover : (frontier U)ᶜ ⊆ U ∪ (closure U)ᶜ := by
    intro x hx
    by_cases hxU : x ∈ U
    · exact Or.inl hxU
    · right
      intro hxc
      apply hx
      rw [frontier, hU.interior_eq]
      exact ⟨hxc, hxU⟩
  have hdisj : Disjoint U (closure U)ᶜ :=
    Set.disjoint_left.mpr fun x hx hx' => hx' (subset_closure hx)
  rcases hconn.subset_or_subset hU isClosed_closure.isOpen_compl hdisj hcover with h | h
  · right
    refine hfr.mono fun x hx => ?_
    by_contra hxf
    exact hx (h hxf)
  · left
    ext x
    simp only [mem_empty_iff_false, iff_false]
    intro hxU
    have hxf : x ∉ frontier U := fun hf =>
      (hU.inter_frontier_eq.subset ⟨hxU, hf⟩ : x ∈ (∅ : Set ℂ))
    exact h hxf (subset_closure hxU)

/-- **Criterion for countable or co-countable.** Suppose `X` is open apart from a countable set
`S`, and the points of `frontier (interior X)` missing from `X` form a countable set `T` (the
"escape points"). Then `X` is countable or co-countable. -/
theorem coCount_of_almostOpen {X S T : Set ℂ} (hS : S.Countable) (hT : T.Countable)
    (h1 : X \ S ⊆ interior X) (h2 : frontier (interior X) \ X ⊆ T) : CoCount X := by
  have hfr : (frontier (interior X)).Countable := by
    refine (hS.union hT).mono fun x hx => ?_
    by_cases hX : x ∈ X
    · left
      by_contra hxS
      have hint : x ∈ interior X := h1 ⟨hX, hxS⟩
      exact (isOpen_interior.inter_frontier_eq.subset ⟨hint, hx⟩ : x ∈ (∅ : Set ℂ))
    · exact Or.inr (h2 ⟨hx, hX⟩)
  rcases open_eq_empty_or_compl_countable isOpen_interior hfr with h | h
  · left
    refine hS.mono fun x hx => ?_
    by_contra hxS
    have hint := h1 ⟨hx, hxS⟩
    rw [h] at hint
    exact hint
  · exact Or.inr (h.mono (compl_subset_compl.mpr interior_subset))

/-! ## 2. Borel's theorem and families polynomial in `x` -/

/-- **Borel's theorem** (É. Borel, 1897), in its zero-free form: if entire zero-free functions
`f₁, …, fₙ` are pairwise non-proportional, then they are linearly independent over `ℂ`. Writing
`fᵢ = e^{hᵢ}` gives the classical form: if `hᵢ - hⱼ` is non-constant for `i ≠ j`, the `e^{hᵢ}`
are linearly independent. It is a classical theorem (proved with Nevanlinna theory or Wronskian
estimates), not yet in Mathlib, so it is an explicit hypothesis below. -/
def BorelTheorem : Prop :=
  ∀ (n : ℕ) (f : Fin n → ℂ → ℂ), (∀ i, Differentiable ℂ (f i)) → (∀ i y, f i y ≠ 0) →
    (∀ i j, i ≠ j → ¬ ∃ a : ℂ, ∀ y, f i y = a * f j y) →
    ∀ w : Fin n → ℂ, (∀ y, ∑ i, w i * f i y = 0) → ∀ i, w i = 0

section PolyFamily

variable {ν : ℕ} (c : Fin (ν + 1) → ℂ → ℂ)

/-- `polyFam c x y = ∑_{k ≤ ν} c_k(y) xᵏ`: polynomial of degree `≤ ν` in `x`. -/
def polyFam (x y : ℂ) : ℂ := ∑ k : Fin (ν + 1), c k y * x ^ (k : ℕ)

/-- The polynomial in `x` obtained by freezing `y`. -/
noncomputable def polyAt (y : ℂ) : ℂ[X] := ∑ k : Fin (ν + 1), C (c k y) * X ^ (k : ℕ)

theorem eval_polyAt (x y : ℂ) : (polyAt c y).eval x = polyFam c x y := by
  simp [polyAt, polyFam, eval_finsetSum]

/-- Lagrange interpolation in `x`, uniformly in `y`: for `ν + 1` distinct nodes, each fibre
`F(x, ·)` is a fixed linear combination of the fibres over the nodes. -/
theorem polyFam_interp (v : Fin (ν + 1) → ℂ) (hv : Function.Injective v) (x : ℂ) :
    ∃ L : Fin (ν + 1) → ℂ, ∀ y, polyFam c x y = ∑ i, L i * polyFam c (v i) y := by
  refine ⟨fun i => (Lagrange.basis Finset.univ v i).eval x, fun y => ?_⟩
  have hinj : Set.InjOn v (Finset.univ : Finset (Fin (ν + 1))) := hv.injOn
  have hdeg : (polyAt c y).degree < (Finset.univ : Finset (Fin (ν + 1))).card := by
    simpa [polyAt] using degree_sum_fin_lt (fun k : Fin (ν + 1) => c k y)
  have key := congrArg (Polynomial.eval x) (Lagrange.eq_interpolate hinj hdeg)
  rw [← eval_polyAt, key]
  simp [Lagrange.interpolate_apply, eval_finsetSum, eval_polyAt, mul_comm]

/-- If `ν + 1` distinct fibres are all proportional to one fibre, then `F` is separable. -/
theorem sep_of_class (v : Fin (ν + 1) → ℂ) (hv : Function.Injective v) (x₀ : ℂ)
    (lam : Fin (ν + 1) → ℂ) (hlam : ∀ i y, polyFam c (v i) y = lam i * polyFam c x₀ y) :
    ∃ p g : ℂ → ℂ, ∀ x y, polyFam c x y = p x * g y := by
  choose L hL using polyFam_interp c v hv
  refine ⟨fun x => ∑ i, L x i * lam i, polyFam c x₀, fun x y => ?_⟩
  rw [hL x y, Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [hlam, mul_assoc]

theorem differentiable_polyFam (hc : ∀ k, Differentiable ℂ (c k)) (x : ℂ) :
    Differentiable ℂ fun y => polyFam c x y := by
  unfold polyFam
  fun_prop

/-- `ν + 2` distinct zero-free fibres that are pairwise non-proportional contradict Borel's
theorem. -/
theorem borel_contra (hB : BorelTheorem) (hc : ∀ k, Differentiable ℂ (c k))
    (w : Fin (ν + 2) → ℂ) (hw : Function.Injective w) (hzf : ∀ i y, polyFam c (w i) y ≠ 0)
    (hne : ∀ i j, i ≠ j → ¬ ∃ a : ℂ, ∀ y, polyFam c (w i) y = a * polyFam c (w j) y) :
    False := by
  obtain ⟨L, hL⟩ := polyFam_interp c (w ∘ Fin.castSucc)
    (hw.comp (Fin.castSucc_injective _)) (w (Fin.last _))
  let a : Fin (ν + 2) → ℂ := Fin.lastCases (-1) (fun i => L i)
  have h := hB (ν + 2) (fun i y => polyFam c (w i) y)
    (fun i => differentiable_polyFam c hc (w i)) hzf hne a (fun y => ?_) (Fin.last _)
  · simp [a] at h
  · rw [Fin.sum_univ_castSucc]
    simp only [a, Fin.lastCases_castSucc, Fin.lastCases_last, Function.comp_apply] at hL ⊢
    rw [hL y]
    ring

/-- **Component lemma, polynomial-in-`x` case.** Let `F(x, y) = ∑_{k ≤ ν} c_k(y) xᵏ` with entire
`c_k`, and assume `F` is not of the form `p(x)·g(y)`. Then for all but finitely many `x`, the
fibre `F(x, ·)` has a zero. Hence the projection of `{F = 0}` to the `x`-axis is cofinite.
The proof shows there are at most `ν + 1` proportionality classes of zero-free fibres, each with
at most `ν` members. -/
theorem zeroFree_fibres_finite (hB : BorelTheorem) (hc : ∀ k, Differentiable ℂ (c k))
    (hsep : ¬ ∃ p g : ℂ → ℂ, ∀ x y, polyFam c x y = p x * g y) :
    {x | ∀ y, polyFam c x y ≠ 0}.Finite := by
  set E := {x | ∀ y, polyFam c x y ≠ 0} with hE
  by_contra hinf
  have hInf : Infinite E := Set.infinite_coe_iff.mpr hinf
  -- proportionality of fibres is an equivalence relation on `E`
  let r : Setoid E :=
    { r := fun x x' => ∃ a : ℂ, ∀ y, polyFam c x y = a * polyFam c x' y
      iseqv :=
        { refl := fun x => ⟨1, fun y => by simp⟩
          symm := by
            rintro x x' ⟨a, ha⟩
            have ha0 : a ≠ 0 := by
              rintro rfl
              exact x.2 0 (by simpa using ha 0)
            exact ⟨a⁻¹, fun y => by rw [ha y, ← mul_assoc, inv_mul_cancel₀ ha0, one_mul]⟩
          trans := by
            rintro x x' x'' ⟨a, ha⟩ ⟨b, hb⟩
            exact ⟨a * b, fun y => by rw [ha y, hb y, mul_assoc]⟩ } }
  by_cases hQ : Finite (Quotient r)
  · -- finitely many classes, so some class is infinite
    have : ∃ q : Quotient r, Infinite {e : E // Quotient.mk r e = q} := by
      by_contra hall
      push Not at hall
      have hfin : ∀ q : Quotient r, Finite {e : E // Quotient.mk r e = q} := hall
      have : Finite E := Finite.of_equiv _ (Equiv.sigmaFiberEquiv (Quotient.mk r))
      exact hInf.not_finite this
    obtain ⟨q, hq⟩ := this
    let emb := Infinite.natEmbedding {e : E // Quotient.mk r e = q}
    let v : Fin (ν + 1) → ℂ := fun i => ((emb i).1 : ℂ)
    have hv : Function.Injective v := by
      intro i j hij
      have : emb i = emb j := Subtype.ext (Subtype.ext hij)
      exact Fin.ext (emb.injective this)
    apply hsep
    -- every `v i` is proportional to the representative of `q`
    have hrel : ∀ i : Fin (ν + 1), r (emb i).1 q.out := by
      intro i
      apply Quotient.exact
      rw [(emb i).2, Quotient.out_eq]
    choose lam hlam using hrel
    exact sep_of_class c v hv (q.out : ℂ) lam (fun i y => hlam i y)
  · -- infinitely many classes: pick `ν + 2` pairwise non-proportional zero-free fibres
    have hQinf : Infinite (Quotient r) := not_finite_iff_infinite.mp hQ
    let emb := Infinite.natEmbedding (Quotient r)
    let w : Fin (ν + 2) → ℂ := fun i => ((emb i).out : ℂ)
    have hne : ∀ i j, i ≠ j → ¬ ∃ a : ℂ, ∀ y, polyFam c (w i) y = a * polyFam c (w j) y := by
      intro i j hij ha
      have : emb i = emb j := by
        rw [← Quotient.out_eq (emb i), ← Quotient.out_eq (emb j)]
        exact Quotient.sound ha
      exact hij (Fin.ext (emb.injective this))
    have hw : Function.Injective w := by
      intro i j hij
      by_contra hne'
      exact hne i j hne' ⟨1, fun y => by simp [hij]⟩
    exact borel_contra c hB hc w hw (fun i y => (emb i).out.2 y) hne

/-- The projection of `{F = 0}` to the `x`-axis is cofinite. -/
theorem proj_cofinite (hB : BorelTheorem) (hc : ∀ k, Differentiable ℂ (c k))
    (hsep : ¬ ∃ p g : ℂ → ℂ, ∀ x y, polyFam c x y = p x * g y) :
    {x | ∃ y, polyFam c x y = 0}ᶜ.Finite := by
  refine (zeroFree_fibres_finite c hB hc hsep).subset fun x hx => ?_
  simp only [mem_compl_iff, mem_ofPred_eq, not_exists] at hx
  exact hx

end PolyFamily

/-! ## 3. Families polynomial in `y` -/

/-- **Component lemma, polynomial-in-`y` case.** If `G(x, y) = ∑_{k ≤ ν+1} b_k(x) yᵏ` with entire
`b_k`, and some `b_k` with `k ≥ 1` is not identically zero, then only countably many fibres
`G(x, ·)` are zero-free. A non-constant polynomial over `ℂ` has a root. -/
theorem zeroFree_fibres_polyY_countable {ν : ℕ} (b : Fin (ν + 2) → ℂ → ℂ)
    (hb : ∀ k, Differentiable ℂ (b k)) (k₀ : Fin (ν + 2)) (hk₀ : k₀ ≠ 0)
    (hnz : ∃ x, b k₀ x ≠ 0) :
    {x | ∀ y, (∑ k : Fin (ν + 2), b k x * y ^ (k : ℕ)) ≠ 0}.Countable := by
  have hsub : {x | ∀ y, (∑ k : Fin (ν + 2), b k x * y ^ (k : ℕ)) ≠ 0} ⊆ {x | b k₀ x = 0} := by
    intro x hx
    by_contra hbx
    let p : ℂ[X] := ∑ k : Fin (ν + 2), C (b k x) * X ^ (k : ℕ)
    have hcoeff : p.coeff k₀ = b k₀ x := by
      simp only [p, finsetSum_coeff]
      rw [Finset.sum_eq_single k₀]
      · simp
      · intro k _ hk
        have : (k₀ : ℕ) ≠ k := fun h => hk (Fin.ext h.symm)
        simp [coeff_C_mul, coeff_X_pow, this]
      · simp
    have hdeg : 0 < p.degree := by
      have hne : p.coeff k₀ ≠ 0 := by rw [hcoeff]; exact hbx
      have h1 : ((k₀ : ℕ) : WithBot ℕ) ≤ p.degree := le_degree_of_ne_zero hne
      have h2 : (0 : WithBot ℕ) < ((k₀ : ℕ) : WithBot ℕ) := by
        have : 0 < (k₀ : ℕ) := Nat.pos_of_ne_zero (fun h => hk₀ (Fin.ext h))
        exact_mod_cast this
      exact lt_of_lt_of_le h2 h1
    obtain ⟨z, hz⟩ := Complex.exists_root hdeg
    apply hx z
    have := hz.eq_zero
    simpa [p, eval_finsetSum] using this
  refine Set.Countable.mono hsub ?_
  rcases zeros_countable_or_univ (hb k₀) with h | h
  · exact h
  · exfalso
    obtain ⟨x, hx⟩ := hnz
    have : x ∈ {x | b k₀ x = 0} := h ▸ mem_univ x
    exact hx this

end CexpQM

namespace CexpQM

/-! ## 4. Continuation along generic segments

This is the geometric step that turns a "no escape along generic segments" theorem (Wilkie's
WACP, proved by Wilkie for one equation) into the component lemma. Let `U = π C` be the
projection of a component. Suppose every point `x₁` reachable from `U` by a segment avoiding a
fixed countable set `N` lies in `U`. Then `U` is co-countable. -/

/-- For a fixed direction `d` that is not parallel to `c - x₁`, each point `n ≠ x₁` lies on the
segment `[c + s•d, x₁]` for at most one real `s`. -/
theorem segment_param_unique {c x₁ d n : ℂ} (hd : (starRingEnd ℂ d * (c - x₁)).im ≠ 0)
    (hn : n ≠ x₁) {s₁ s₂ : ℝ} (h₁ : n ∈ segment ℝ (c + (s₁ : ℂ) * d) x₁)
    (h₂ : n ∈ segment ℝ (c + (s₂ : ℂ) * d) x₁) : s₁ = s₂ := by
  obtain ⟨a₁, b₁, ha₁, hb₁, hab₁, e₁⟩ := h₁
  obtain ⟨a₂, b₂, ha₂, hb₂, hab₂, e₂⟩ := h₂
  simp only [Complex.real_smul] at e₁ e₂
  -- `n - x₁ = a • (c - x₁ + s • d)`
  have f₁ : n - x₁ = (a₁ : ℂ) * (c - x₁ + (s₁ : ℂ) * d) := by
    rw [← e₁, show (b₁ : ℂ) = 1 - a₁ by rw [show b₁ = 1 - a₁ by linarith]; push_cast; ring]; ring
  have f₂ : n - x₁ = (a₂ : ℂ) * (c - x₁ + (s₂ : ℂ) * d) := by
    rw [← e₂, show (b₂ : ℂ) = 1 - a₂ by rw [show b₂ = 1 - a₂ by linarith]; push_cast; ring]; ring
  set D := starRingEnd ℂ d with hD
  have key : ∀ (a s : ℝ), (D * ((a : ℂ) * (c - x₁ + (s : ℂ) * d))).im
      = a * (D * (c - x₁)).im := by
    intro a s
    have hdd : (D * d).im = 0 := by
      rw [hD, mul_comm, Complex.mul_conj]; simp
    have : D * ((a : ℂ) * (c - x₁ + (s : ℂ) * d)) = (a : ℂ) * (D * (c - x₁)) + (a * s : ℝ) * (D * d) := by
      push_cast; ring
    rw [this, Complex.add_im, Complex.im_ofReal_mul, Complex.im_ofReal_mul, hdd, mul_zero,
      add_zero]
  have ha : a₁ = a₂ := by
    have h1 := key a₁ s₁
    have h2 := key a₂ s₂
    rw [← f₁] at h1
    rw [← f₂] at h2
    have := h1.symm.trans h2
    exact mul_right_cancel₀ hd this
  subst ha
  have ha0 : (a₁ : ℂ) ≠ 0 := by
    intro h0
    apply hn
    have := f₁
    rw [h0, zero_mul, sub_eq_zero] at this
    exact this
  have hdne : d ≠ 0 := by
    rintro rfl
    simp [hD] at hd
  have := f₁.symm.trans f₂
  have h3 : (s₁ : ℂ) * d = (s₂ : ℂ) * d := by
    have := mul_left_cancel₀ ha0 this
    linear_combination this
  exact_mod_cast mul_right_cancel₀ hdne h3

/-- **Segment-continuation criterion.** Let `U ⊆ ℂ` contain an open ball and let `N` be
countable. Suppose `U` is closed under continuation along segments avoiding `N`: for `x₀ ∈ U`,
if the segment `[x₀, x₁]` misses `N` then `x₁ ∈ U`. Then `Uᶜ ⊆ N`, so `U` is co-countable. -/
theorem compl_subset_of_segment {U N : Set ℂ} {c : ℂ} {ε : ℝ} (hε : 0 < ε)
    (hball : Metric.ball c ε ⊆ U) (hN : N.Countable)
    (hcont : ∀ x₀ ∈ U, ∀ x₁, segment ℝ x₀ x₁ ∩ N = ∅ → x₁ ∈ U) : Uᶜ ⊆ N := by
  intro x₁ hx₁U
  by_contra hx₁N
  apply hx₁U
  have hcx : c ≠ x₁ := fun h => hx₁U (h ▸ hball (Metric.mem_ball_self hε))
  -- choose a direction `d` (`1` or `I`) not parallel to `c - x₁`
  obtain ⟨d, hd, hdn⟩ : ∃ d : ℂ, (starRingEnd ℂ d * (c - x₁)).im ≠ 0 ∧ ‖d‖ = 1 := by
    by_cases him : (c - x₁).im = 0
    · refine ⟨Complex.I, ?_, by simp⟩
      have hre : (c - x₁).re ≠ 0 := by
        intro hre
        exact hcx (sub_eq_zero.mp (Complex.ext hre him))
      intro h
      apply hre
      simp [Complex.conj_I] at h
      simp only [Complex.sub_re]
      linarith
    · exact ⟨1, by simpa using him, by simp⟩
  -- the bad parameters `s` (the segment from `c + s•d` hits `N`) form a countable set
  set bad := {s : ℝ | ∃ n ∈ N, n ∈ segment ℝ (c + (s : ℂ) * d) x₁} with hbad
  have hbadc : bad.Countable := by
    have : bad ⊆ ⋃ n ∈ N, {s : ℝ | n ∈ segment ℝ (c + (s : ℂ) * d) x₁} := by
      intro s ⟨n, hn, hs⟩
      exact mem_biUnion hn hs
    refine Set.Countable.mono this (hN.biUnion fun n hn => ?_)
    have hnx : n ≠ x₁ := fun h => hx₁N (h ▸ hn)
    refine Set.Subsingleton.countable fun s₁ hs₁ s₂ hs₂ => ?_
    exact segment_param_unique hd hnx hs₁ hs₂
  -- the interval `(-ε, ε)` is uncountable, so it contains a good parameter
  have hunc : ¬ (Set.Ioo (-ε) ε).Countable := by
    rw [← Cardinal.le_aleph0_iff_set_countable, Cardinal.mk_Ioo_real (by linarith)]
    exact Cardinal.aleph0_lt_continuum.not_ge
  obtain ⟨s, hsI, hsg⟩ : ∃ s ∈ Set.Ioo (-ε) ε, s ∉ bad := by
    by_contra hall
    push Not at hall
    exact hunc (hbadc.mono hall)
  have hx₀ : c + (s : ℂ) * d ∈ U := by
    apply hball
    rw [Metric.mem_ball, dist_eq_norm, add_sub_cancel_left, norm_mul, hdn, mul_one,
      Complex.norm_real, Real.norm_eq_abs, abs_lt]
    exact hsI
  refine hcont _ hx₀ x₁ ?_
  ext n
  simp only [mem_inter_iff, mem_empty_iff_false, iff_false, not_and]
  intro hseg hnN
  exact hsg ⟨n, hnN, hseg⟩

/-- Packaged: under the hypotheses of `compl_subset_of_segment`, `U` is countable or
co-countable (indeed co-countable). -/
theorem coCount_of_segment {U N : Set ℂ} {c : ℂ} {ε : ℝ} (hε : 0 < ε)
    (hball : Metric.ball c ε ⊆ U) (hN : N.Countable)
    (hcont : ∀ x₀ ∈ U, ∀ x₁, segment ℝ x₀ x₁ ∩ N = ∅ → x₁ ∈ U) : CoCount U :=
  Or.inr (hN.mono (compl_subset_of_segment hε hball hN hcont))

end CexpQM
