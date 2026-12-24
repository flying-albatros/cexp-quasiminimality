import Mathlib

/-!
# The complex exponential field `ℂ_exp = (ℂ; +, ·, exp)` and quasiminimality

We set up `ℂ_exp` as a first-order structure (Mathlib's `FirstOrder.Language` library) and
state Zilber's quasiminimality property. Everything here works towards *refuting*
quasiminimality:

* `not_quasiminimal_iff`: refuting quasiminimality means exhibiting one definable
  (with parameters) set which is uncountable and co-uncountable.
* `int_definable`: `ℤ` is `∅`-definable, by `∀ y, exp y = 1 → exp (x*y) = 1`.
* `not_minimal`: consequently `ℂ_exp` is **not minimal** (unconditionally): `ℤ` is
  definable, infinite and co-infinite. Countable/co-countable is the best one can hope for.
* `not_quasiminimal_of_definable_reals`, `..._imagAxis`, `..._unitCircle`,
  `..._upperHalfPlane`, `..._unitDisc`, `..._conj`: if any of `ℝ`, `iℝ`, `S¹`, the upper
  half-plane, the open unit disc, or the graph of complex conjugation is definable
  (with parameters), then `ℂ_exp` is not quasiminimal.
-/

open FirstOrder FirstOrder.Language FirstOrder.Language.Structure Set

namespace CExp

/-- Function symbols of the language of exponential rings `{0, 1, -, exp, +, ·}`. -/
inductive Func : ℕ → Type
  | zero : Func 0
  | one : Func 0
  | neg : Func 1
  | exp : Func 1
  | add : Func 2
  | mul : Func 2

/-- The (countable, purely functional) language of exponential rings. -/
abbrev L : Language := ⟨Func, fun _ => Empty⟩

/-- Interpretation of the function symbols in `ℂ`. -/
noncomputable def interp : ∀ {n}, Func n → (Fin n → ℂ) → ℂ
  | _, .zero, _ => 0
  | _, .one, _ => 1
  | _, .neg, v => -v 0
  | _, .exp, v => Complex.exp (v 0)
  | _, .add, v => v 0 + v 1
  | _, .mul, v => v 0 * v 1

/-- `ℂ_exp` as an `L`-structure. -/
noncomputable instance : L.Structure ℂ where
  funMap := interp
  RelMap := fun r => Empty.elim r

/-- **Quasiminimality** of `ℂ_exp`: every subset of `ℂ` definable with parameters
is countable or co-countable. (Zilber's conjecture asserts this.) -/
def Quasiminimal : Prop :=
  ∀ s : Set ℂ, (univ : Set ℂ).Definable₁ L s → s.Countable ∨ sᶜ.Countable

/-- **Minimality**: every subset of `ℂ` definable with parameters is finite or cofinite. -/
def Minimal : Prop :=
  ∀ s : Set ℂ, (univ : Set ℂ).Definable₁ L s → s.Finite ∨ sᶜ.Finite

/-- Refuting quasiminimality amounts to exhibiting a single definable set that is
uncountable and co-uncountable. -/
theorem not_quasiminimal_iff :
    ¬ Quasiminimal ↔
      ∃ s : Set ℂ, (univ : Set ℂ).Definable₁ L s ∧ ¬ s.Countable ∧ ¬ sᶜ.Countable := by
  simp only [Quasiminimal, not_forall, not_or, exists_prop]

/-! ### Some syntax -/

section Syntax

variable {α : Type*} {n : ℕ}

/-- The term `exp t`. -/
def tExp (t : L.Term α) : L.Term α := Functions.apply₁ (Func.exp : L.Functions 1) t
/-- The term `t * s`. -/
def tMul (t s : L.Term α) : L.Term α := Functions.apply₂ (Func.mul : L.Functions 2) t s
/-- The term `1`. -/
def tOne : L.Term α := Constants.term (Func.one : L.Constants)

@[simp] theorem realize_tExp (t : L.Term α) (v : α → ℂ) :
    (tExp t).realize v = Complex.exp (t.realize v) := rfl
@[simp] theorem realize_tMul (t s : L.Term α) (v : α → ℂ) :
    (tMul t s).realize v = t.realize v * s.realize v := rfl
@[simp] theorem realize_tOne (v : α → ℂ) : (tOne : L.Term α).realize v = 1 := rfl

end Syntax

/-! ### Uncountability helpers -/

/-- A set containing the image of an injective map from `ℝ` is uncountable. -/
theorem not_countable_of_injective {s : Set ℂ} (f : ℝ → ℂ) (hf : Function.Injective f)
    (hs : ∀ t, f t ∈ s) : ¬ s.Countable := by
  intro h
  have : (univ : Set ℝ).Countable :=
    MapsTo.countable_of_injOn (fun t _ => hs t) hf.injOn h
  exact Cardinal.not_countable_real this

theorem not_countable_reals : ¬ {z : ℂ | z.im = 0}.Countable :=
  not_countable_of_injective (fun t : ℝ => (t : ℂ)) Complex.ofReal_injective (by simp)

theorem not_countable_compl_reals : ¬ {z : ℂ | z.im = 0}ᶜ.Countable :=
  not_countable_of_injective (fun t : ℝ => (t : ℂ) + Complex.I)
    (fun a b h => by simpa using congrArg Complex.re h) (by simp)

/-! ### `ℤ` is definable without parameters, so `ℂ_exp` is not minimal -/

/-- The formula `∀ y, exp y = 1 → exp (x * y) = 1`, in the free variable `x`. -/
def intFormula : L.Formula (Fin 1) :=
  ∀' ((tExp (&0) =' tOne) ⟹ (tExp (tMul (Term.var (Sum.inl 0)) (&0)) =' tOne))

theorem mem_range_intCast_iff (x : ℂ) :
    x ∈ range (Int.cast : ℤ → ℂ) ↔
      ∀ y : ℂ, Complex.exp y = 1 → Complex.exp (x * y) = 1 := by
  constructor
  · rintro ⟨m, rfl⟩ y hy
    obtain ⟨k, rfl⟩ := Complex.exp_eq_one_iff.1 hy
    refine Complex.exp_eq_one_iff.2 ⟨m * k, ?_⟩
    push_cast; ring
  · intro h
    have h1 := h (2 * Real.pi * Complex.I)
      (Complex.exp_eq_one_iff.2 ⟨1, by push_cast; ring⟩)
    obtain ⟨m, hm⟩ := Complex.exp_eq_one_iff.1 h1
    refine ⟨m, ?_⟩
    have hne : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := by
      simp [Real.pi_ne_zero, Complex.I_ne_zero]
    apply mul_right_cancel₀ hne
    linear_combination -hm

/-- `ℤ ⊆ ℂ` is definable in `ℂ_exp` without parameters. -/
theorem int_definable : (∅ : Set ℂ).Definable₁ L (range (Int.cast : ℤ → ℂ)) := by
  rw [Definable₁, empty_definable_iff]
  refine ⟨intFormula, ?_⟩
  ext v
  simp only [Set.mem_ofPred_eq, intFormula, Formula.Realize,
    BoundedFormula.realize_all, BoundedFormula.realize_imp, BoundedFormula.realize_bdEqual,
    realize_tExp, realize_tMul, realize_tOne, Term.realize_var, Sum.elim_inl]
  rw [mem_range_intCast_iff]
  simp [Fin.snoc]

/-- **`ℂ_exp` is not minimal** (unconditionally): `ℤ` is definable, infinite and co-infinite.
So quasiminimality (countable/co-countable) is the strongest tameness one could hope for. -/
theorem not_minimal : ¬ Minimal := by
  intro h
  rcases h _ (int_definable.mono (empty_subset _)) with h | h
  · exact infinite_range_of_injective Int.cast_injective h
  · refine not_countable_compl_reals (h.countable.mono ?_)
    rintro z hz ⟨m, rfl⟩
    simp at hz

/-! ### Closure of definability under substitution of terms -/

/-- Preimages of definable sets under term functions (with parameters) are definable. -/
theorem definable₁_preimage_term {A : Set ℂ} {s : Set ℂ} (hs : A.Definable₁ L s)
    (t : L[[A]].Term (Fin 1)) :
    A.Definable₁ L {x | t.realize (fun _ => x) ∈ s} := by
  obtain ⟨φ, hφ⟩ := hs
  refine ⟨φ.subst (fun _ => t), ?_⟩
  ext v
  have hv : (fun _ : Fin 1 => v 0) = v := funext fun i => by rw [Subsingleton.elim i 0]
  have := congrArg (fun S => (fun _ : Fin 1 => t.realize v) ∈ S) hφ
  simp only [Set.mem_ofPred_eq] at this
  simp only [Set.mem_ofPred_eq, Formula.Realize, BoundedFormula.realize_subst]
  rw [hv]
  exact Iff.of_eq this

/-- Diagonal substitution: from a definable binary relation to a definable unary one. -/
theorem definable₂_diag {A : Set ℂ} {R : Set (ℂ × ℂ)} (hR : A.Definable₂ L R) :
    A.Definable₁ L {x | (x, x) ∈ R} := by
  obtain ⟨φ, hφ⟩ := hR
  refine ⟨φ.subst (fun _ => Term.var 0), ?_⟩
  ext v
  have := congrArg (fun S => (fun _ : Fin 2 => v 0) ∈ S) hφ
  simp only [Set.mem_ofPred_eq] at this
  simp only [Set.mem_ofPred_eq, Formula.Realize, BoundedFormula.realize_subst,
    Term.realize_var]
  exact Iff.of_eq this

/-! ### Candidate witnesses: each one would refute quasiminimality -/

/-- If `ℝ` is definable (with parameters) in `ℂ_exp`, then `ℂ_exp` is not quasiminimal. -/
theorem not_quasiminimal_of_definable_reals
    (h : (univ : Set ℂ).Definable₁ L {z : ℂ | z.im = 0}) : ¬ Quasiminimal :=
  fun hq => (hq _ h).elim not_countable_reals not_countable_compl_reals

/-- A term with the parameter `c`: the map `x ↦ c * x`. -/
def tConstMul (c : ℂ) : L[[(univ : Set ℂ)]].Term (Fin 1) :=
  Functions.apply₂ (Sum.inl (Func.mul : L.Functions 2))
    (Constants.term (L.con (⟨c, mem_univ c⟩ : (univ : Set ℂ)))) (Term.var 0)

@[simp] theorem realize_tConstMul (c : ℂ) (v : Fin 1 → ℂ) :
    (tConstMul c).realize v = c * v 0 := rfl

/-- The term `exp x` in the language with parameters. -/
def tExpVar : L[[(univ : Set ℂ)]].Term (Fin 1) :=
  Functions.apply₁ (Sum.inl (Func.exp : L.Functions 1)) (Term.var 0)

@[simp] theorem realize_tExpVar (v : Fin 1 → ℂ) :
    tExpVar.realize v = Complex.exp (v 0) := rfl

/-- If the imaginary axis `iℝ` is definable, then so is `ℝ = -i·(iℝ)`. -/
theorem definable_reals_of_imagAxis
    (h : (univ : Set ℂ).Definable₁ L {z : ℂ | z.re = 0}) :
    (univ : Set ℂ).Definable₁ L {z : ℂ | z.im = 0} := by
  have := definable₁_preimage_term h (tConstMul Complex.I)
  convert this using 1
  ext z
  simp

/-- If the unit circle `S¹` is definable, then so is `iℝ = exp⁻¹(S¹)`. -/
theorem definable_imagAxis_of_unitCircle
    (h : (univ : Set ℂ).Definable₁ L {z : ℂ | ‖z‖ = 1}) :
    (univ : Set ℂ).Definable₁ L {z : ℂ | z.re = 0} := by
  have := definable₁_preimage_term h tExpVar
  convert this using 1
  ext z
  simp [Complex.norm_exp]

theorem not_quasiminimal_of_definable_imagAxis
    (h : (univ : Set ℂ).Definable₁ L {z : ℂ | z.re = 0}) : ¬ Quasiminimal :=
  not_quasiminimal_of_definable_reals (definable_reals_of_imagAxis h)

theorem not_quasiminimal_of_definable_unitCircle
    (h : (univ : Set ℂ).Definable₁ L {z : ℂ | ‖z‖ = 1}) : ¬ Quasiminimal :=
  not_quasiminimal_of_definable_imagAxis (definable_imagAxis_of_unitCircle h)

/-- If the graph of complex conjugation is definable, then so is `ℝ` (its fixed points). -/
theorem not_quasiminimal_of_definable_conj
    (h : (univ : Set ℂ).Definable₂ L {p : ℂ × ℂ | p.2 = (starRingEnd ℂ) p.1}) :
    ¬ Quasiminimal := by
  apply not_quasiminimal_of_definable_reals
  convert definable₂_diag h using 1
  ext z
  simp only [mem_ofPred_eq]
  constructor
  · intro hz; exact (Complex.conj_eq_iff_im.2 hz).symm
  · intro hz; exact Complex.conj_eq_iff_im.1 hz.symm

/-- If the open upper half-plane is definable, then `ℂ_exp` is not quasiminimal. -/
theorem not_quasiminimal_of_definable_upperHalfPlane
    (h : (univ : Set ℂ).Definable₁ L {z : ℂ | 0 < z.im}) : ¬ Quasiminimal := by
  intro hq
  rcases hq _ h with h' | h'
  · exact not_countable_of_injective (fun t : ℝ => (t : ℂ) + Complex.I)
      (fun a b h => by simpa using congrArg Complex.re h) (by simp) h'
  · exact not_countable_of_injective (fun t : ℝ => (t : ℂ))
      Complex.ofReal_injective (by simp) h'

/-- If the open unit disc is definable, then `ℂ_exp` is not quasiminimal. -/
theorem not_quasiminimal_of_definable_unitDisc
    (h : (univ : Set ℂ).Definable₁ L {z : ℂ | ‖z‖ < 1}) : ¬ Quasiminimal := by
  intro hq
  rcases hq _ h with h' | h'
  · -- the disc contains the injective image `t ↦ (1/2) * exp(i t)`, restricted... simpler:
    -- it contains `{t / (2 * (1 + |t|)) : t ∈ ℝ}`, the image of an injective map.
    refine not_countable_of_injective (fun t : ℝ => ((t / (1 + |t|) / 2 : ℝ) : ℂ)) ?_ ?_ h'
    · intro a b hab
      have hab : a / (1 + |a|) = b / (1 + |b|) := by
        have := Complex.ofReal_injective hab
        linarith
      have key : ∀ t : ℝ, t = (t / (1 + |t|)) / (1 - |t / (1 + |t|)|) := by
        intro t
        have h1 : (0 : ℝ) < 1 + |t| := by positivity
        rw [abs_div, abs_of_pos h1]
        field_simp
        ring
      rw [key a, key b, hab]
    · intro t
      simp only [mem_ofPred_eq, Complex.norm_real, Real.norm_eq_abs]
      have h1 : (0 : ℝ) < 1 + |t| := by positivity
      rw [abs_div, abs_div, abs_of_pos h1, abs_two, div_div,
        div_lt_one (by positivity)]
      nlinarith [abs_nonneg t]
  · refine not_countable_of_injective (fun t : ℝ => (t : ℂ) + 2 * Complex.I)
      (fun a b h => by simpa using congrArg Complex.re h) ?_ h'
    intro t
    simp only [mem_compl_iff, mem_ofPred_eq, not_lt]
    calc (1 : ℝ) ≤ |((t : ℂ) + 2 * Complex.I).im| := by simp
      _ ≤ ‖(t : ℂ) + 2 * Complex.I‖ := Complex.abs_im_le_norm _

end CExp
