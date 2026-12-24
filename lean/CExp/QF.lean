import CExp.Basic

/-!
# Where a counterexample to quasiminimality cannot live

Any proof that `ℂ_exp` is *not* quasiminimal must exhibit a formula defining an uncountable,
co-uncountable set. This file proves (unconditionally) that such a formula cannot be
quantifier-free, nor of the form `∀ ȳ, t₁(x, ȳ) = t₂(x, ȳ)`:

* `differentiable_realize`: every term (with parameters) is an entire function of `x`.
* `countableOrCocountable_zeros`: the zero set of an entire function is countable or everything
  (isolated zeros + identity theorem + second countability).
* `countableOrCocountable_of_isQF`: every quantifier-free definable subset of `ℂ` is countable
  or co-countable.
* `countableOrCocountable_forall_eq`: every set `{x | ∀ ȳ, t₁(x,ȳ) = t₂(x,ȳ)}` is countable or
  co-countable.

(The case `∃ ȳ, t(x, ȳ) = 0` is also known to be countable/co-countable, by Boxall, 2016,
using Henson–Rubel's Nevanlinna-theoretic result; that is not formalized here.)
-/

open FirstOrder FirstOrder.Language FirstOrder.Language.Structure Set Filter Topology

namespace CExp

/-- A subset of `ℂ` is countable or co-countable. -/
def CountableOrCocountable (s : Set ℂ) : Prop := s.Countable ∨ sᶜ.Countable

namespace CountableOrCocountable

theorem compl {s : Set ℂ} (h : CountableOrCocountable s) : CountableOrCocountable sᶜ := by
  rcases h with h | h
  · right; simpa using h
  · left; exact h

theorem union {s t : Set ℂ} (hs : CountableOrCocountable s) (ht : CountableOrCocountable t) :
    CountableOrCocountable (s ∪ t) := by
  rcases hs with hs | hs
  · rcases ht with ht | ht
    · left; exact hs.union ht
    · right; exact ht.mono (compl_subset_compl.2 subset_union_right)
  · right; exact hs.mono (compl_subset_compl.2 subset_union_left)

theorem iInter {ι : Type*} [Countable ι] {s : ι → Set ℂ}
    (hs : ∀ i, CountableOrCocountable (s i)) : CountableOrCocountable (⋂ i, s i) := by
  by_cases h : ∃ i, (s i).Countable
  · obtain ⟨i, hi⟩ := h
    left; exact hi.mono (iInter_subset _ i)
  · push Not at h
    right
    rw [compl_iInter]
    exact countable_iUnion fun i => (hs i).resolve_left (h i)

end CountableOrCocountable

/-- Every term of `L[[A]]` defines an entire function, when each variable is assigned an
entire function of `x`. -/
theorem differentiable_realize {A : Set ℂ} {β : Type*} (t : L[[A]].Term β) (w : ℂ → β → ℂ)
    (hw : ∀ b, Differentiable ℂ (fun x => w x b)) :
    Differentiable ℂ (fun x => t.realize (w x)) := by
  induction t with
  | var b => exact hw b
  | func f ts ih =>
    rcases f with f | c
    · cases f with
      | zero => exact differentiable_const _
      | one => exact differentiable_const _
      | neg =>
        show Differentiable ℂ fun x => -((ts 0).realize (w x))
        exact (ih 0).neg
      | exp =>
        show Differentiable ℂ fun x => Complex.exp ((ts 0).realize (w x))
        exact (ih 0).cexp
      | add =>
        show Differentiable ℂ fun x => (ts 0).realize (w x) + (ts 1).realize (w x)
        exact (ih 0).add (ih 1)
      | mul =>
        show Differentiable ℂ fun x => (ts 0).realize (w x) * (ts 1).realize (w x)
        exact (ih 0).mul (ih 1)
    · rename_i l
      cases l with
      | zero =>
        have : (fun x => (Term.func (Sum.inr c) ts : L[[A]].Term β).realize (w x)) =
            fun _ => funMap (L := L[[A]]) (Sum.inr c) (finZeroElim : Fin 0 → ℂ) := by
          funext x
          simp only [Term.realize]
          congr 1
          funext i
          exact i.elim0
        rw [this]
        exact differentiable_const _
      | succ l => exact PEmpty.elim c

/-- Term functions are also jointly continuous in all variables. -/
theorem continuous_realize {A : Set ℂ} {β : Type*} {X : Type*} [TopologicalSpace X]
    (t : L[[A]].Term β) (w : X → β → ℂ) (hw : ∀ b, Continuous (fun x => w x b)) :
    Continuous (fun x => t.realize (w x)) := by
  induction t with
  | var b => exact hw b
  | func f ts ih =>
    rcases f with f | c
    · cases f with
      | zero => exact continuous_const
      | one => exact continuous_const
      | neg =>
        show Continuous fun x => -((ts 0).realize (w x))
        exact (ih 0).neg
      | exp =>
        show Continuous fun x => Complex.exp ((ts 0).realize (w x))
        exact Complex.continuous_exp.comp (ih 0)
      | add =>
        show Continuous fun x => (ts 0).realize (w x) + (ts 1).realize (w x)
        exact (ih 0).add (ih 1)
      | mul =>
        show Continuous fun x => (ts 0).realize (w x) * (ts 1).realize (w x)
        exact (ih 0).mul (ih 1)
    · rename_i l
      cases l with
      | zero =>
        have : (fun x => (Term.func (Sum.inr c) ts : L[[A]].Term β).realize (w x)) =
            fun _ => funMap (L := L[[A]]) (Sum.inr c) (finZeroElim : Fin 0 → ℂ) := by
          funext x
          simp only [Term.realize]
          congr 1
          funext i
          exact i.elim0
        rw [this]
        exact continuous_const
      | succ l => exact PEmpty.elim c

/-- The zero set of an entire function is countable, or all of `ℂ`. -/
theorem countableOrCocountable_zeros {g : ℂ → ℂ} (hg : Differentiable ℂ g) :
    CountableOrCocountable {x | g x = 0} := by
  by_cases h : ∀ x, g x = 0
  · right
    simp [h]
  · left
    push Not at h
    obtain ⟨x₀, hx₀⟩ := h
    have han : AnalyticOnNhd ℂ g univ := fun z _ => hg.analyticAt z
    have hdisc : DiscreteTopology {x | g x = 0} := by
      rw [discreteTopology_subtype_iff]
      intro z _
      rcases (han z trivial).eventually_eq_zero_or_eventually_ne_zero with h1 | h1
      · exfalso
        exact hx₀ (han.eqOn_zero_of_preconnected_of_eventuallyEq_zero isPreconnected_univ
          (mem_univ z) h1 (mem_univ x₀))
      · rw [inf_principal_eq_bot]
        filter_upwards [h1] with x hx
        exact hx
    have : Countable {x | g x = 0} := TopologicalSpace.separableSpace_iff_countable.1 inferInstance
    exact Set.countable_coe_iff.1 this

/-- **Quantifier-free definable sets are countable or co-countable.** Any witness to the failure
of quasiminimality must therefore involve quantifiers. -/
theorem countableOrCocountable_of_isQF {A : Set ℂ} {n : ℕ}
    {φ : L[[A]].BoundedFormula (Fin 1) n} (hφ : φ.IsQF) (xs : Fin n → ℂ) :
    CountableOrCocountable {x | φ.Realize (fun _ => x) xs} := by
  induction hφ with
  | falsum =>
    left
    simp [BoundedFormula.Realize]
  | of_isAtomic h =>
    cases h with
    | equal t₁ t₂ =>
      have hw : ∀ b, Differentiable ℂ (fun x : ℂ => Sum.elim (fun _ : Fin 1 => x) xs b) := by
        rintro (b | b)
        · exact differentiable_id
        · exact differentiable_const _
      have := countableOrCocountable_zeros
        ((differentiable_realize t₁ _ hw).sub (differentiable_realize t₂ _ hw))
      convert this using 2
      ext x
      simp [sub_eq_zero]
    | rel R ts =>
      rcases R with R | R
      · exact R.elim
      · exact R.elim
  | imp h₁ h₂ ih₁ ih₂ =>
    have := ih₁.compl.union ih₂
    convert this using 2
    ext x
    simp [imp_iff_not_or]

/-- Corollary in the language of `Quasiminimal`: if `s` is defined (with parameters) by a
quantifier-free formula, then `s` is countable or co-countable. -/
theorem countable_or_cocountable_of_qf_definable {A : Set ℂ} {s : Set ℂ}
    (φ : L[[A]].Formula (Fin 1)) (hφ : φ.IsQF)
    (hs : {x : Fin 1 → ℂ | x 0 ∈ s} = Set.ofPred φ.Realize) :
    s.Countable ∨ sᶜ.Countable := by
  have hset : s = {x | BoundedFormula.Realize φ (fun _ => x) default} := by
    ext x
    have := congrArg (fun S => (fun _ : Fin 1 => x) ∈ S) hs
    simp only [Set.mem_ofPred_eq, Formula.Realize] at this
    show x ∈ s ↔ BoundedFormula.Realize φ (fun _ => x) default
    exact Iff.of_eq (this.trans (congrArg _ (Subsingleton.elim _ _)))
  rw [hset]
  exact countableOrCocountable_of_isQF hφ default

/-- **Universal-atomic definable sets are countable or co-countable**:
`{x | ∀ ȳ, t₁(x, ȳ) = t₂(x, ȳ)}` is the countable intersection, over a countable dense set of
`ȳ`, of zero sets of entire functions of `x`. -/
theorem countableOrCocountable_forall_eq {A : Set ℂ} {m : ℕ}
    (t₁ t₂ : L[[A]].Term (Fin 1 ⊕ Fin m)) :
    CountableOrCocountable
      {x | ∀ ys : Fin m → ℂ, t₁.realize (Sum.elim (fun _ => x) ys) =
        t₂.realize (Sum.elim (fun _ => x) ys)} := by
  obtain ⟨D, hDc, hDd⟩ := TopologicalSpace.exists_countable_dense (Fin m → ℂ)
  have : Countable D := hDc.to_subtype
  have key : {x | ∀ ys : Fin m → ℂ, t₁.realize (Sum.elim (fun _ => x) ys) =
        t₂.realize (Sum.elim (fun _ => x) ys)} =
      ⋂ q : D, {x | t₁.realize (Sum.elim (fun _ => x) q.1) -
        t₂.realize (Sum.elim (fun _ => x) q.1) = 0} := by
    ext x
    simp only [mem_ofPred_eq, mem_iInter, sub_eq_zero]
    constructor
    · intro h q
      exact h q.1
    · intro h ys
      -- the two sides are continuous in `ys` and agree on the dense set `D`
      have hcont : ∀ t : L[[A]].Term (Fin 1 ⊕ Fin m),
          Continuous fun ys : Fin m → ℂ => t.realize (Sum.elim (fun _ => x) ys) := by
        intro t
        refine continuous_realize t (fun ys => Sum.elim (fun _ => x) ys) ?_
        rintro (b | b)
        · exact continuous_const
        · exact continuous_apply b
      have heq : EqOn (fun ys : Fin m → ℂ => t₁.realize (Sum.elim (fun _ => x) ys))
          (fun ys => t₂.realize (Sum.elim (fun _ => x) ys)) D := fun q hq => h ⟨q, hq⟩
      exact congrFun ((hcont t₁).ext_on hDd (hcont t₂) heq) ys
  rw [key]
  refine CountableOrCocountable.iInter fun q => countableOrCocountable_zeros ?_
  have hw : ∀ b, Differentiable ℂ (fun x : ℂ => Sum.elim (fun _ : Fin 1 => x) q.1 b) := by
    rintro (b | b)
    · exact differentiable_id
    · exact differentiable_const _
  exact (differentiable_realize t₁ _ hw).sub (differentiable_realize t₂ _ hw)

end CExp
