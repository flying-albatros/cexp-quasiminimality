/-
# Toward Zilber's quasiminimality conjecture for `ℂ_exp = (ℂ; +, ·, exp)`

Zilber's conjecture says that every subset of `ℂ` definable with parameters in `(ℂ; +, ·, exp)`
is countable or co-countable. The conjecture is OPEN. This file does not prove it.

It machine-checks the special cases that are known without extra assumptions, plus Boxall's
reduction of one more case to a published analytic theorem:

* `CoCount` (sets that are countable or co-countable) is closed under complement and under
  countable unions and intersections (`CoCount.compl`, `CoCount.iUnion`, `CoCount.iInter`, ...).
* `zeros_countable_or_univ`: an entire function's zero set is countable, or it is all of `ℂ`.
* **Theorem A** `qf_definable_coCount`: every *quantifier-free* definable subset of `ℂ`
  (parameters allowed) is countable or co-countable.
* **Theorem B** `forall_atomic_coCount`: every set `{x | ∀ ȳ, P(x, ȳ) = Q(x, ȳ)}`, for terms
  `P`, `Q` of `ℂ_exp`, is countable or co-countable. It comes from the more general
  `coCount_forall`.
* **Theorem C** `boxall`: every set `{x | ∃ ȳ, P(x, ȳ) = 0}` is countable or co-countable.
  This is Boxall's theorem (Q. J. Math. 2020). It is proved *from the hypothesis*
  `HensonRubelBoxall`: the Henson–Rubel theorem (Trans. AMS 1984, Thm 5.4) in the form Boxall
  states as his Theorem 1.2. That theorem uses Nevanlinna theory, which is not in Mathlib, so
  it is an explicit hypothesis of `boxall` and never an `axiom`.

No `sorry` and no new axioms are used.
-/
import Mathlib

open Set Filter Topology

namespace CexpQM

/-! ## 1. Countable / co-countable subsets of `ℂ` -/

/-- `S ⊆ ℂ` is countable or co-countable. -/
def CoCount (S : Set ℂ) : Prop := S.Countable ∨ Sᶜ.Countable

/-- The dichotomy is not trivial: no subset of `ℂ` is both countable and co-countable. -/
theorem not_countable_and_compl_countable (S : Set ℂ) : ¬ (S.Countable ∧ Sᶜ.Countable) := by
  rintro ⟨h₁, h₂⟩
  apply not_countable_complex
  simpa using h₁.union h₂

theorem CoCount.of_countable {S : Set ℂ} (h : S.Countable) : CoCount S := Or.inl h

theorem coCount_univ : CoCount (univ : Set ℂ) := Or.inr (by simp)

theorem coCount_empty : CoCount (∅ : Set ℂ) := Or.inl countable_empty

theorem CoCount.compl {S : Set ℂ} (h : CoCount S) : CoCount Sᶜ := by
  rcases h with h | h
  · exact Or.inr (by simpa using h)
  · exact Or.inl h

theorem coCount_compl_iff {S : Set ℂ} : CoCount Sᶜ ↔ CoCount S :=
  ⟨fun h => by simpa using h.compl, CoCount.compl⟩

theorem CoCount.iUnion {ι : Sort*} [Countable ι] {S : ι → Set ℂ} (h : ∀ i, CoCount (S i)) :
    CoCount (⋃ i, S i) := by
  by_cases H : ∃ i, (S i)ᶜ.Countable
  · obtain ⟨i, hi⟩ := H
    refine Or.inr (hi.mono ?_)
    rw [compl_iUnion]
    exact iInter_subset _ i
  · push Not at H
    exact Or.inl (countable_iUnion fun i => (h i).resolve_right (H i))

theorem CoCount.iInter {ι : Sort*} [Countable ι] {S : ι → Set ℂ} (h : ∀ i, CoCount (S i)) :
    CoCount (⋂ i, S i) := by
  rw [← coCount_compl_iff, compl_iInter]
  exact CoCount.iUnion fun i => (h i).compl

theorem CoCount.union {S T : Set ℂ} (hS : CoCount S) (hT : CoCount T) : CoCount (S ∪ T) := by
  rw [union_eq_iUnion]
  exact CoCount.iUnion fun b => by cases b <;> assumption

theorem CoCount.inter {S T : Set ℂ} (hS : CoCount S) (hT : CoCount T) : CoCount (S ∩ T) := by
  rw [inter_eq_iInter]
  exact CoCount.iInter fun b => by cases b <;> assumption

/-! ## 2. Zero sets of entire functions -/

/-- A nonzero entire function has countably many zeros. -/
theorem zeros_countable_or_univ {f : ℂ → ℂ} (hf : Differentiable ℂ f) :
    {x | f x = 0}.Countable ∨ {x | f x = 0} = univ := by
  by_cases H : ∃ z₀, ∃ᶠ z in 𝓝[≠] z₀, f z = 0
  · -- the zeros accumulate somewhere, so by the identity theorem `f ≡ 0`
    obtain ⟨z₀, hz₀⟩ := H
    have hf' : AnalyticOnNhd ℂ f univ := fun z _ => hf.analyticAt z
    have := hf'.eqOn_zero_of_preconnected_of_frequently_eq_zero isPreconnected_univ
      (mem_univ z₀) hz₀
    right
    ext x
    simpa using this (mem_univ x)
  · -- otherwise every zero is isolated, so the zero set is discrete, hence countable
    push Not at H
    left
    refine (HereditarilyLindelofSpace.isLindelof _).countable_of_isDiscrete ?_
    rw [isDiscrete_iff_nhdsNE]
    intro z _
    rw [← disjoint_iff, disjoint_principal_right]
    exact H z

theorem coCount_zeros {f : ℂ → ℂ} (hf : Differentiable ℂ f) : CoCount {x | f x = 0} := by
  rcases zeros_countable_or_univ hf with h | h
  · exact Or.inl h
  · rw [h]; exact coCount_univ

/-- **Universally quantified zero sets.** Let `F x y` be entire in `x` for each `y`, and
continuous in `y` (in a separable space) for each `x`. Then `{x | ∀ y, F x y = 0}` is countable
or co-countable. The quantifier over `y` may be restricted to a countable dense set. -/
theorem coCount_forall {Y : Type*} [TopologicalSpace Y] [TopologicalSpace.SeparableSpace Y]
    (F : ℂ → Y → ℂ) (hx : ∀ y, Differentiable ℂ fun x => F x y) (hy : ∀ x, Continuous (F x)) :
    CoCount {x | ∀ y, F x y = 0} := by
  obtain ⟨D, hDc, hDd⟩ := TopologicalSpace.exists_countable_dense Y
  have : Countable D := hDc.to_subtype
  have hEq : {x | ∀ y, F x y = 0} = ⋂ d : D, {x | F x d = 0} := by
    ext x
    simp only [mem_ofPred_eq, mem_iInter, Subtype.forall]
    refine ⟨fun h d _ => h d, fun h => ?_⟩
    have : F x = fun _ => 0 :=
      Continuous.ext_on hDd (hy x) continuous_const (fun d hd => h d hd)
    intro y
    simp [this]
  rw [hEq]
  exact CoCount.iInter fun d => coCount_zeros (hx d)

/-! ## 3. Syntax: terms and formulas of `(ℂ; +, ·, exp)` with parameters -/

/-- Terms of the language `{+, ·, exp}` with constant symbols from `α` and variables from `V`.
These are Boxall's `Σ_A`, where `A` is the set of values of the constants. Formulas with
parameters `b₁, …, bₖ` use `α = Fin k` (or any countable type). -/
inductive ETerm (α V : Type) : Type
  | var : V → ETerm α V
  | const : α → ETerm α V
  | add : ETerm α V → ETerm α V → ETerm α V
  | mul : ETerm α V → ETerm α V → ETerm α V
  | exp : ETerm α V → ETerm α V
  deriving Countable

namespace ETerm

variable {α β V W : Type}

/-- Evaluation of a term in `ℂ_exp`, given values `c` of the constants and `v` of the variables. -/
noncomputable def eval (c : α → ℂ) (v : V → ℂ) : ETerm α V → ℂ
  | var i => v i
  | const a => c a
  | add s t => s.eval c v + t.eval c v
  | mul s t => s.eval c v * t.eval c v
  | exp t => Complex.exp (t.eval c v)

/-- Simultaneous substitution for constants and variables. -/
def subst (fc : α → ETerm β W) (fv : V → ETerm β W) : ETerm α V → ETerm β W
  | var i => fv i
  | const a => fc a
  | add s t => add (s.subst fc fv) (t.subst fc fv)
  | mul s t => mul (s.subst fc fv) (t.subst fc fv)
  | exp t => exp (t.subst fc fv)

theorem eval_subst (fc : α → ETerm β W) (fv : V → ETerm β W) (c : β → ℂ) (v : W → ℂ)
    (t : ETerm α V) :
    (t.subst fc fv).eval c v = t.eval (fun a => (fc a).eval c v) (fun i => (fv i).eval c v) := by
  induction t with
  | var i => rfl
  | const a => rfl
  | add s t hs ht => simp [subst, eval, hs, ht]
  | mul s t hs ht => simp [subst, eval, hs, ht]
  | exp t ht => simp [subst, eval, ht]

/-- Every term defines an entire function of its (finitely many) variables. -/
theorem differentiable_eval [Fintype V] (c : α → ℂ) (t : ETerm α V) :
    Differentiable ℂ fun v : V → ℂ => t.eval c v := by
  induction t with
  | var i => exact differentiable_apply i
  | const a => exact differentiable_const _
  | add s t hs ht => exact hs.add ht
  | mul s t hs ht => exact hs.mul ht
  | exp t ht => exact ht.cexp

end ETerm

/-- First-order formulas of `(ℂ; +, ·, exp)` with constants from `α`, in de Bruijn style:
`EFormula α n` has free variables `Fin n`. -/
inductive EFormula (α : Type) : ℕ → Type
  | eq {n : ℕ} : ETerm α (Fin n) → ETerm α (Fin n) → EFormula α n
  | falsum {n : ℕ} : EFormula α n
  | not {n : ℕ} : EFormula α n → EFormula α n
  | and {n : ℕ} : EFormula α n → EFormula α n → EFormula α n
  | or {n : ℕ} : EFormula α n → EFormula α n → EFormula α n
  | ex {n : ℕ} : EFormula α (n + 1) → EFormula α n
  | all {n : ℕ} : EFormula α (n + 1) → EFormula α n

namespace EFormula

variable {α : Type}

/-- Satisfaction in `ℂ_exp`. A quantifier binds the new variable `0`. -/
def Realize (c : α → ℂ) : {n : ℕ} → EFormula α n → (Fin n → ℂ) → Prop
  | _, eq s t, v => s.eval c v = t.eval c v
  | _, falsum, _ => False
  | _, not φ, v => ¬ Realize c φ v
  | _, and φ ψ, v => Realize c φ v ∧ Realize c ψ v
  | _, or φ ψ, v => Realize c φ v ∨ Realize c ψ v
  | _, ex φ, v => ∃ x : ℂ, Realize c φ (Fin.cons x v)
  | _, all φ, v => ∀ x : ℂ, Realize c φ (Fin.cons x v)

/-- Quantifier-free formulas. -/
def IsQF : {n : ℕ} → EFormula α n → Prop
  | _, eq _ _ => True
  | _, falsum => True
  | _, not φ => IsQF φ
  | _, and φ ψ => IsQF φ ∧ IsQF ψ
  | _, or φ ψ => IsQF φ ∧ IsQF ψ
  | _, ex _ => False
  | _, all _ => False

/-- The subset of `ℂ` defined by a formula in one free variable, with constants `c`. -/
def definedSet (c : α → ℂ) (φ : EFormula α 1) : Set ℂ := {x | Realize c φ ![x]}

end EFormula

/-! ## 4. Theorem A: quantifier-free definable sets -/

open EFormula in
/-- A quantifier-free formula, pulled back along an entire map `g : ℂ → ℂⁿ`, defines a countable
or co-countable set. -/
theorem qf_pullback_coCount {α : Type} (c : α → ℂ) :
    ∀ {n : ℕ} (φ : EFormula α n), φ.IsQF →
      ∀ g : ℂ → (Fin n → ℂ), Differentiable ℂ g → CoCount {x | φ.Realize c (g x)} := by
  intro n φ
  induction φ with
  | eq s t =>
    intro _ g hg
    have hs := (s.differentiable_eval c).comp hg
    have ht := (t.differentiable_eval c).comp hg
    have : {x | (EFormula.eq s t).Realize c (g x)}
        = {x | (fun x => s.eval c (g x) - t.eval c (g x)) x = 0} := by
      ext x; simp [Realize, sub_eq_zero]
    rw [this]
    exact coCount_zeros (hs.sub ht)
  | falsum =>
    intro _ g _
    simpa [Realize] using coCount_empty
  | not φ ih =>
    intro hφ g hg
    have := (ih hφ g hg).compl
    simpa [Realize, compl_ofPred] using this
  | and φ ψ ihφ ihψ =>
    intro h g hg
    have := (ihφ h.1 g hg).inter (ihψ h.2 g hg)
    simpa [Realize, ofPred_and] using this
  | or φ ψ ihφ ihψ =>
    intro h g hg
    have := (ihφ h.1 g hg).union (ihψ h.2 g hg)
    simpa [Realize, ofPred_or] using this
  | ex φ _ => intro h; exact h.elim
  | all φ _ => intro h; exact h.elim

/-- **Theorem A.** Every quantifier-free definable subset of `ℂ` (with arbitrary complex
parameters `c`) in `(ℂ; +, ·, exp)` is countable or co-countable. -/
theorem qf_definable_coCount {α : Type} (c : α → ℂ) (φ : EFormula α 1) (hφ : φ.IsQF) :
    CoCount (φ.definedSet c) := by
  have hg : Differentiable ℂ fun x : ℂ => (![x] : Fin 1 → ℂ) := by
    rw [differentiable_pi]
    intro i
    fin_cases i
    simp
  exact qf_pullback_coCount c φ hφ _ hg

/-! ## 5. Theorem B: `∀ȳ (P = Q)` -/

theorem differentiable_cons {m : ℕ} (y : Fin m → ℂ) :
    Differentiable ℂ fun x : ℂ => (Fin.cons x y : Fin (m + 1) → ℂ) := by
  rw [differentiable_pi]
  intro i
  refine Fin.cases ?_ (fun j => ?_) i
  · simp
  · simp

theorem continuous_cons {m : ℕ} (x : ℂ) :
    Continuous fun y : Fin m → ℂ => (Fin.cons x y : Fin (m + 1) → ℂ) := by
  rw [continuous_pi_iff]
  intro i
  refine Fin.cases ?_ (fun j => ?_) i
  · simpa using continuous_const
  · simpa using continuous_apply j

/-- **Theorem B.** For terms `P(x, ȳ)` and `Q(x, ȳ)` of `ℂ_exp` with arbitrary parameters, the
set defined by `∀ ȳ (P(x, ȳ) = Q(x, ȳ))` is countable or co-countable. -/
theorem forall_atomic_coCount {α : Type} (c : α → ℂ) {m : ℕ} (P Q : ETerm α (Fin (m + 1))) :
    CoCount {x | ∀ y : Fin m → ℂ, P.eval c (Fin.cons x y) = Q.eval c (Fin.cons x y)} := by
  have := coCount_forall (Y := Fin m → ℂ)
    (fun x y => P.eval c (Fin.cons x y) - Q.eval c (Fin.cons x y))
    (fun y => ((P.differentiable_eval c).comp (differentiable_cons y)).sub
      ((Q.differentiable_eval c).comp (differentiable_cons y)))
    (fun x => ((P.differentiable_eval c).continuous.comp (continuous_cons x)).sub
      ((Q.differentiable_eval c).continuous.comp (continuous_cons x)))
  simpa [sub_eq_zero] using this

/-! ## 6. Theorem C (Boxall), from the Henson–Rubel theorem -/

/-- **The Henson–Rubel theorem, in Boxall's form** (Henson–Rubel, Trans. AMS 282 (1984),
Thm 5.4; Boxall, Q. J. Math. 71 (2020), Thm 1.2). If a term `t ∈ Σ_A` in `m` variables defines a
zero-free function on `ℂᵐ`, then `t = k · exp(s)` for some term `s ∈ Σ_A` (the same constants)
and some complex number `k`.

This is a published theorem whose proof uses Nevanlinna theory, which Mathlib lacks. Here it
is a `Prop` used as an explicit hypothesis. It is not asserted. -/
def HensonRubelBoxall : Prop :=
  ∀ (β : Type) (c : β → ℂ) (m : ℕ) (t : ETerm β (Fin m)),
    (∀ y, t.eval c y ≠ 0) →
      ∃ (s : ETerm β (Fin m)) (k : ℂ), ∀ y, t.eval c y = k * Complex.exp (s.eval c y)

section Boxall

variable {α : Type} {m : ℕ}

/-- Turn the free variable `x` (variable `0`) of `P(x, ȳ)` into a new constant `none`. -/
def freezeFirst (P : ETerm α (Fin (m + 1))) : ETerm (Option α) (Fin m) :=
  P.subst (fun a => .const (some a)) (Fin.cases (.const none) (fun j => .var j))

/-- Turn the constant `none` back into the variable `0`. -/
def thawFirst (s : ETerm (Option α) (Fin m)) : ETerm α (Fin (m + 1)) :=
  s.subst (fun o => Option.elim o (.var 0) (fun a => .const a)) (fun j => .var j.succ)

theorem eval_freezeFirst (c : α → ℂ) (P : ETerm α (Fin (m + 1))) (x : ℂ) (y : Fin m → ℂ) :
    (freezeFirst P).eval (fun o => Option.elim o x c) y = P.eval c (Fin.cons x y) := by
  rw [freezeFirst, ETerm.eval_subst]
  congr 1
  funext i
  refine Fin.cases ?_ (fun j => ?_) i <;> simp [ETerm.eval]

theorem eval_thawFirst (c : α → ℂ) (s : ETerm (Option α) (Fin m)) (x : ℂ) (y : Fin m → ℂ) :
    (thawFirst s).eval c (Fin.cons x y) = s.eval (fun o => Option.elim o x c) y := by
  rw [thawFirst, ETerm.eval_subst]
  congr 1
  funext o
  cases o <;> simp [ETerm.eval]

/-- **Theorem C (Boxall 2020, Theorem 1.3), assuming the Henson–Rubel theorem.** For any term
`P(x, ȳ)` of `ℂ_exp` (constants from a countable type, which covers all formulas with
parameters), the set defined by `∃ ȳ (P(x, ȳ) = 0)` is countable or co-countable. -/
theorem boxall (hHR : HensonRubelBoxall) [Countable α] (c : α → ℂ)
    (P : ETerm α (Fin (m + 1))) :
    CoCount {x | ∃ y : Fin m → ℂ, P.eval c (Fin.cons x y) = 0} := by
  -- notation: `p x y = P(x, ȳ)`, `q Q x y = Q(x, ȳ)`
  set p : ℂ → (Fin m → ℂ) → ℂ := fun x y => P.eval c (Fin.cons x y) with hp
  let q : ETerm α (Fin (m + 1)) → ℂ → (Fin m → ℂ) → ℂ := fun Q x y => Q.eval c (Fin.cons x y)
  -- The complement is a countable union, over terms `Q`, of the sets where
  -- `P(x,0) ≠ 0` and `∀ ȳ, P(x,ȳ) · e^{Q(x,0)} - P(x,0) · e^{Q(x,ȳ)} = 0`.
  have hcompl : {x | ∃ y, p x y = 0}ᶜ =
      ⋃ Q : ETerm α (Fin (m + 1)),
        ({x | p x 0 = 0}ᶜ ∩
          {x | ∀ y, p x y * Complex.exp (q Q x 0) - p x 0 * Complex.exp (q Q x y) = 0}) := by
    ext x
    simp only [mem_compl_iff, mem_ofPred_eq, not_exists, mem_iUnion, mem_inter_iff]
    constructor
    · intro hx
      -- Apply Henson–Rubel to the zero-free term `P(x, ·)`, with `x` frozen as a constant.
      obtain ⟨s, k, hs⟩ := hHR (Option α) (fun o => Option.elim o x c) m (freezeFirst P)
        (fun y => by rw [eval_freezeFirst]; exact hx y)
      refine ⟨thawFirst s, hx 0, fun y => ?_⟩
      have h1 := hs y
      have h0 := hs 0
      rw [eval_freezeFirst] at h1 h0
      simp only [q, eval_thawFirst]
      rw [hp]
      simp only
      rw [h1, h0]
      ring
    · rintro ⟨Q, h0, hQ⟩ y hy
      have := hQ y
      rw [hy, zero_mul, zero_sub, neg_eq_zero, mul_eq_zero] at this
      rcases this with h | h
      · exact h0 h
      · exact Complex.exp_ne_zero _ h
  rw [← coCount_compl_iff, hcompl]
  refine CoCount.iUnion fun Q => CoCount.inter ?_ ?_
  · exact (coCount_zeros ((P.differentiable_eval c).comp (differentiable_cons 0))).compl
  · refine coCount_forall (Y := Fin m → ℂ) _ (fun y => ?_) (fun x => ?_)
    · have dP := fun y : Fin m → ℂ => (P.differentiable_eval c).comp (differentiable_cons y)
      have dQ := fun y : Fin m → ℂ => (Q.differentiable_eval c).comp (differentiable_cons y)
      exact ((dP y).mul (dQ 0).cexp).sub ((dP 0).mul (dQ y).cexp)
    · have cP := (P.differentiable_eval c).continuous.comp (continuous_cons (m := m) x)
      have cQ := (Q.differentiable_eval c).continuous.comp (continuous_cons (m := m) x)
      exact (cP.mul continuous_const).sub (continuous_const.mul cQ.cexp)

end Boxall

end CexpQM
