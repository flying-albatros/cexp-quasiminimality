import CExp.QF

/-!
# More targets for refuting quasiminimality: definable choice and open sets

Each theorem below gives a property that would refute Zilber's quasiminimality conjecture
for `ℂ_exp`, so a disproof could aim at any of them. These targets are more flexible than
"define `ℝ`":

* `not_quasiminimal_of_cover`: an abstract counting criterion.
* `not_quasiminimal_of_definable_sqrt`: a definable (with parameters) choice of square root.
* `not_quasiminimal_of_definable_log`: a definable branch of the logarithm.
* `not_quasiminimal_of_fundamental_domain`: a definable fundamental domain for `z ↦ z + c`
  (for example, a definable "floor of the real part").
* `not_quasiminimal_of_open`: a definable subset of `ℂ` such that both it and its complement
  have nonempty interior.
* `not_quasiminimal_of_open₂`: the same for a definable subset of `ℂ²`. Example: the image of
  an exp-term map `ℂ² → ℂ²` with nonempty interior that omits a nonempty open set (a
  "Fatou–Bieberbach phenomenon" for exponential terms).
-/

open FirstOrder FirstOrder.Language FirstOrder.Language.Structure Set

namespace CExp

/-- `ℂ` is uncountable. -/
theorem not_countable_univ : ¬ (univ : Set ℂ).Countable :=
  fun h => not_countable_reals (h.mono (subset_univ _))

/-- **Counting criterion.** Suppose `s` is definable, countably many maps `σ k` move `s` to cover
`ℂ` up to a countable set `N`, and some injective `τ` moves `s` into its complement. Then `s`
is uncountable and co-uncountable, so `ℂ_exp` is not quasiminimal. -/
theorem not_quasiminimal_of_cover {s N : Set ℂ} (hs : (univ : Set ℂ).Definable₁ L s)
    (hN : N.Countable) (σ : ℤ → ℂ → ℂ) (hcover : ∀ z, z ∈ N ∨ ∃ k, ∃ w ∈ s, σ k w = z)
    (τ : ℂ → ℂ) (hτ : Function.Injective τ) (hτs : ∀ w ∈ s, τ w ∉ s) : ¬ Quasiminimal := by
  have hscount : ¬ s.Countable := by
    intro h
    refine not_countable_univ ((hN.union (countable_iUnion fun k => h.image (σ k))).mono ?_)
    intro z _
    rcases hcover z with hz | ⟨k, w, hw, rfl⟩
    · exact Or.inl hz
    · exact Or.inr (mem_iUnion.2 ⟨k, mem_image_of_mem _ hw⟩)
  intro hq
  rcases hq s hs with h | h
  · exact hscount h
  · exact hscount (MapsTo.countable_of_injOn (fun w hw => hτs w hw) hτ.injOn h)

/-! ### Substituting two terms into a definable binary relation -/

/-- Substituting a pair of terms into a definable binary relation gives a definable set. -/
theorem definable₂_subst {A : Set ℂ} {R : Set (ℂ × ℂ)} (hR : A.Definable₂ L R)
    (t₁ t₂ : L[[A]].Term (Fin 1)) :
    A.Definable₁ L {x | (t₁.realize (fun _ => x), t₂.realize (fun _ => x)) ∈ R} := by
  obtain ⟨φ, hφ⟩ := hR
  refine ⟨φ.subst ![t₁, t₂], ?_⟩
  ext v
  have hv : (fun _ : Fin 1 => v 0) = v := funext fun i => by rw [Subsingleton.elim i 0]
  have := congrArg (fun S => (fun i : Fin 2 => (![t₁, t₂] i).realize v) ∈ S) hφ
  simp only [mem_ofPred_eq, Matrix.cons_val_zero, Matrix.cons_val_one] at this
  simp only [mem_ofPred_eq, Formula.Realize, BoundedFormula.realize_subst]
  rw [hv]
  exact Iff.of_eq this

/-- The term `x * x` with parameters. -/
def tSqVar : L[[(univ : Set ℂ)]].Term (Fin 1) :=
  Functions.apply₂ (Sum.inl (Func.mul : L.Functions 2)) (Term.var 0) (Term.var 0)

@[simp] theorem realize_tSqVar (v : Fin 1 → ℂ) : tSqVar.realize v = v 0 * v 0 := rfl

@[simp] theorem realize_var0 (v : Fin 1 → ℂ) :
    (Term.var 0 : L[[(univ : Set ℂ)]].Term (Fin 1)).realize v = v 0 := rfl

theorem definable_ne_zero : (univ : Set ℂ).Definable₁ L {z : ℂ | z ≠ 0} := by
  have h := (Set.Definable.singleton_of_mem (L := L) (mem_univ (0 : ℂ))).compl
  show (univ : Set ℂ).Definable L {x : Fin 1 → ℂ | x 0 ∈ {z : ℂ | z ≠ 0}}
  convert h using 1
  ext v
  simp

/-! ### Definable choice of square roots -/

/-- **A definable square-root function refutes quasiminimality.** If `s₀` picks a square root
of every complex number and its graph is definable with parameters, then
`{z ≠ 0 | s₀ (z²) = z}` contains exactly one of `z` and `-z` for each `z ≠ 0`. So it is
uncountable and co-uncountable. -/
theorem not_quasiminimal_of_definable_sqrt (s₀ : ℂ → ℂ) (hs₀ : ∀ z, s₀ z ^ 2 = z)
    (hdef : (univ : Set ℂ).Definable₂ L {p : ℂ × ℂ | p.2 = s₀ p.1}) : ¬ Quasiminimal := by
  set A : Set ℂ := {z | z ≠ 0 ∧ s₀ (z * z) = z} with hA
  have hAdef : (univ : Set ℂ).Definable₁ L A := by
    have h2 := definable₂_subst hdef tSqVar (Term.var 0)
    have h := Definable.inter definable_ne_zero h2
    show (univ : Set ℂ).Definable L {x : Fin 1 → ℂ | x 0 ∈ A}
    convert h using 1
    ext v
    simp only [hA, mem_ofPred_eq, mem_inter_iff, realize_tSqVar, realize_var0]
    exact ⟨fun ⟨h1, h2⟩ => ⟨h1, h2.symm⟩, fun ⟨h1, h2⟩ => ⟨h1, h2.symm⟩⟩
  have key : ∀ z : ℂ, s₀ (z * z) = z ∨ s₀ (z * z) = -z := by
    intro z
    have h := hs₀ (z * z)
    have : (s₀ (z * z) - z) * (s₀ (z * z) + z) = 0 := by rw [← sub_eq_zero] at h; linear_combination h
    rcases mul_eq_zero.1 this with h1 | h1
    · left; linear_combination h1
    · right; linear_combination h1
  refine not_quasiminimal_of_cover hAdef (countable_singleton (0 : ℂ))
    (fun k => if k = 0 then id else Neg.neg) ?_ Neg.neg neg_injective ?_
  · intro z
    by_cases hz : z = 0
    · exact Or.inl hz
    right
    rcases key z with h | h
    · exact ⟨0, z, ⟨hz, h⟩, by simp⟩
    · refine ⟨1, -z, ⟨neg_ne_zero.2 hz, ?_⟩, by simp⟩
      rw [neg_mul_neg, h]
  · rintro w ⟨hw0, hw⟩ ⟨_, hw'⟩
    rw [neg_mul_neg, hw] at hw'
    exact hw0 (by linear_combination hw' / 2)

/-! ### Definable branches of the logarithm -/

/-- The term `exp x` with parameters (from `CExp.Basic`, restated for the variable). -/
theorem realize_tExpVar' (v : Fin 1 → ℂ) : tExpVar.realize v = Complex.exp (v 0) := rfl

/-- **A definable branch of the logarithm refutes quasiminimality.** If `ℓ` is a right inverse
of `exp` on `ℂˣ` with definable graph, then `{z | ℓ (exp z) = z}` is a fundamental domain for
`z ↦ z + 2πi`. So it is uncountable and co-uncountable. -/
theorem not_quasiminimal_of_definable_log (ℓ : ℂ → ℂ)
    (hℓ : ∀ w, w ≠ 0 → Complex.exp (ℓ w) = w)
    (hdef : (univ : Set ℂ).Definable₂ L {p : ℂ × ℂ | p.2 = ℓ p.1}) : ¬ Quasiminimal := by
  set A : Set ℂ := {z | ℓ (Complex.exp z) = z} with hA
  have hAdef : (univ : Set ℂ).Definable₁ L A := by
    have h := definable₂_subst hdef tExpVar (Term.var 0)
    convert h using 1
    ext v
    simp only [hA, mem_ofPred_eq, realize_tExpVar', realize_var0]
    exact eq_comm
  set p : ℂ := 2 * Real.pi * Complex.I
  refine not_quasiminimal_of_cover hAdef countable_empty (fun k z => z + k * p) ?_
    (fun z => z + p) (add_left_injective p) ?_
  · intro z
    right
    have h := hℓ (Complex.exp z) (Complex.exp_ne_zero z)
    obtain ⟨n, hn⟩ := Complex.exp_eq_exp_iff_exists_int.1 h
    refine ⟨-n, ℓ (Complex.exp z), ?_, ?_⟩
    · show ℓ (Complex.exp (ℓ (Complex.exp z))) = ℓ (Complex.exp z)
      rw [h]
    · rw [hn]; push_cast; ring
  · intro w hw hw'
    simp only [hA, mem_ofPred_eq] at hw hw'
    have : Complex.exp (w + p) = Complex.exp w := by
      rw [Complex.exp_add]
      simp [p, Complex.exp_two_pi_mul_I]
    rw [this, hw] at hw'
    have hp : p ≠ 0 := by simp [p, Real.pi_ne_zero, Complex.I_ne_zero]
    exact hp (by linear_combination -hw')

/-! ### Definable fundamental domains for translations -/

/-- **A definable fundamental domain for a translation refutes quasiminimality.** If `A` is
definable, every `z` has a translate `z + n c` in `A`, and `A` is disjoint from `A + c`, then
`A` is uncountable and co-uncountable. (For `c = 1` an example would be a definable strip
`{0 ≤ Re z < 1}`, i.e. a definable floor of the real part.) -/
theorem not_quasiminimal_of_fundamental_domain {A : Set ℂ} (c : ℂ)
    (hA : (univ : Set ℂ).Definable₁ L A) (hcov : ∀ z, ∃ n : ℤ, z + n * c ∈ A)
    (hdisj : ∀ w ∈ A, w + c ∉ A) : ¬ Quasiminimal := by
  refine not_quasiminimal_of_cover hA countable_empty (fun k z => z - k * c) ?_
    (fun z => z + c) (add_left_injective c) hdisj
  intro z
  obtain ⟨n, hn⟩ := hcov z
  exact Or.inr ⟨n, z + n * c, hn, by ring⟩

/-! ### Open sets -/

theorem sigmoid_injective : Function.Injective (fun t : ℝ => t / (1 + |t|)) := by
  intro a b hab
  have key : ∀ t : ℝ, t = (t / (1 + |t|)) / (1 - |t / (1 + |t|)|) := by
    intro t
    have h1 : (0 : ℝ) < 1 + |t| := by positivity
    rw [abs_div, abs_of_pos h1]
    field_simp
    ring
  rw [key a, key b]
  simp only at hab
  rw [hab]

theorem abs_sigmoid_lt_one (t : ℝ) : |t / (1 + |t|)| < 1 := by
  have h1 : (0 : ℝ) < 1 + |t| := by positivity
  rw [abs_div, abs_of_pos h1, div_lt_one h1]
  linarith

/-- A set with nonempty interior in `ℂ` is uncountable. -/
theorem not_countable_of_interior_nonempty {s : Set ℂ} (h : (interior s).Nonempty) :
    ¬ s.Countable := by
  obtain ⟨z, hz⟩ := h
  obtain ⟨r, hr, hball⟩ := Metric.isOpen_iff.1 isOpen_interior z hz
  refine not_countable_of_injective (fun t : ℝ => z + ((r / 2 * (t / (1 + |t|)) : ℝ) : ℂ))
    ?_ ?_
  · intro a b hab
    have h := Complex.ofReal_injective (add_left_cancel hab)
    have hr2 : r / 2 ≠ 0 := by positivity
    exact sigmoid_injective (mul_left_cancel₀ hr2 h)
  · intro t
    apply interior_subset
    apply hball
    rw [Metric.mem_ball, dist_eq_norm, add_sub_cancel_left, Complex.norm_real, Real.norm_eq_abs,
      abs_mul, abs_of_pos (by positivity : (0 : ℝ) < r / 2)]
    have := abs_sigmoid_lt_one t
    nlinarith

/-- **Open-set target.** If a definable subset of `ℂ` and its complement both have nonempty
interior, then `ℂ_exp` is not quasiminimal. -/
theorem not_quasiminimal_of_open {s : Set ℂ} (hs : (univ : Set ℂ).Definable₁ L s)
    (h1 : (interior s).Nonempty) (h2 : (interior sᶜ).Nonempty) : ¬ Quasiminimal :=
  fun hq => (hq s hs).elim (not_countable_of_interior_nonempty h1)
    (not_countable_of_interior_nonempty h2)

/-- The affine term `x ↦ p + x * d` with parameters. -/
def tAffine (p d : ℂ) : L[[(univ : Set ℂ)]].Term (Fin 1) :=
  Functions.apply₂ (Sum.inl (Func.add : L.Functions 2))
    (Constants.term (L.con (⟨p, mem_univ p⟩ : (univ : Set ℂ))))
    (Functions.apply₂ (Sum.inl (Func.mul : L.Functions 2)) (Term.var 0)
      (Constants.term (L.con (⟨d, mem_univ d⟩ : (univ : Set ℂ)))))

@[simp] theorem realize_tAffine (p d : ℂ) (v : Fin 1 → ℂ) :
    (tAffine p d).realize v = p + v 0 * d := rfl

/-- **Open-set target in `ℂ²`** (the Fatou–Bieberbach form). If a definable subset of `ℂ²` and
its complement both have nonempty interior, then `ℂ_exp` is not quasiminimal. Proof: restrict
to the complex line through an interior point of each. For example this applies to the image
`{F(u, v)}` of an exp-term map `F : ℂ² → ℂ²` with nonvanishing Jacobian somewhere, if that image
omits a nonempty open set. -/
theorem not_quasiminimal_of_open₂ {X : Set (ℂ × ℂ)} (hX : (univ : Set ℂ).Definable₂ L X)
    (h1 : (interior X).Nonempty) (h2 : (interior Xᶜ).Nonempty) : ¬ Quasiminimal := by
  obtain ⟨p, hp⟩ := h1
  obtain ⟨q, hq⟩ := h2
  obtain ⟨r, hr, hballp⟩ := Metric.isOpen_iff.1 isOpen_interior p hp
  obtain ⟨r', hr', hballq⟩ := Metric.isOpen_iff.1 isOpen_interior q hq
  -- the line `a ↦ p + a (q - p)`
  set S : Set ℂ := {a | (p.1 + a * (q.1 - p.1), p.2 + a * (q.2 - p.2)) ∈ X} with hS
  have hSdef : (univ : Set ℂ).Definable₁ L S := by
    have h := definable₂_subst hX (tAffine p.1 (q.1 - p.1)) (tAffine p.2 (q.2 - p.2))
    convert h using 1
    ext a
    simp [hS]
  have hpq : p ≠ q := by
    rintro rfl
    exact (interior_subset hq) (interior_subset hp)
  have hd : 0 < ‖q - p‖ := norm_pos_iff.2 (sub_ne_zero.2 hpq.symm)
  -- the line point at parameter `a` is at distance `‖a‖ * ‖q - p‖` from `p`
  have hline : ∀ a : ℂ, dist ((p.1 + a * (q.1 - p.1), p.2 + a * (q.2 - p.2)) : ℂ × ℂ) p =
      ‖a‖ * ‖q - p‖ := by
    intro a
    rw [dist_eq_norm, Prod.norm_def, Prod.norm_def]
    simp only [Prod.fst_sub, Prod.snd_sub, add_sub_cancel_left, norm_mul]
    rw [mul_max_of_nonneg _ _ (norm_nonneg a)]
  have hline' : ∀ a : ℂ, dist ((p.1 + a * (q.1 - p.1), p.2 + a * (q.2 - p.2)) : ℂ × ℂ) q =
      ‖a - 1‖ * ‖q - p‖ := by
    intro a
    rw [dist_eq_norm, Prod.norm_def, Prod.norm_def]
    simp only [Prod.fst_sub, Prod.snd_sub]
    have e1 : p.1 + a * (q.1 - p.1) - q.1 = (a - 1) * (q.1 - p.1) := by ring
    have e2 : p.2 + a * (q.2 - p.2) - q.2 = (a - 1) * (q.2 - p.2) := by ring
    rw [e1, e2, norm_mul, norm_mul, mul_max_of_nonneg _ _ (norm_nonneg _)]
  refine not_quasiminimal_of_open hSdef ?_ ?_
  · refine ⟨0, mem_interior.2 ⟨Metric.ball 0 (r / ‖q - p‖), ?_, Metric.isOpen_ball,
      Metric.mem_ball_self (by positivity)⟩⟩
    intro a ha
    rw [Metric.mem_ball, dist_zero_right] at ha
    show (p.1 + a * (q.1 - p.1), p.2 + a * (q.2 - p.2)) ∈ X
    apply interior_subset
    apply hballp
    rw [Metric.mem_ball, hline]
    rwa [lt_div_iff₀ hd] at ha
  · refine ⟨1, mem_interior.2 ⟨Metric.ball 1 (r' / ‖q - p‖), ?_, Metric.isOpen_ball,
      Metric.mem_ball_self (by positivity)⟩⟩
    intro a ha
    rw [Metric.mem_ball, dist_eq_norm] at ha
    have := interior_subset (hballq (show _ ∈ Metric.ball q r' by
      rw [Metric.mem_ball, hline']
      rwa [lt_div_iff₀ hd] at ha))
    exact this

/-! ### Quantifiers over countable sets cannot break the dichotomy -/

theorem CountableOrCocountable.iUnion {ι : Type*} [Countable ι] {s : ι → Set ℂ}
    (hs : ∀ i, CountableOrCocountable (s i)) : CountableOrCocountable (⋃ i, s i) := by
  have h := (CountableOrCocountable.iInter (fun i => (hs i).compl)).compl
  rwa [compl_iInter, show (fun i => (s i)ᶜᶜ) = s from funext fun i => compl_compl _] at h

/-- **Countable quantifiers preserve the dichotomy.** If `{x | φ x c}` is countable or
co-countable for each `c` in a countable set `D`, then so are `{x | ∃ c ∈ D, φ x c}` and
`{x | ∀ c ∈ D, φ x c}`. `ℤ`, `ℚ` (with its order, by Lagrange's four-square theorem) and `ℚ(i)`
are all definable in `ℂ_exp`. So quantifying over them, i.e. all the arithmetic that `ℂ_exp`
interprets, cannot by itself produce a counterexample. A witness needs a quantifier that ranges
over an uncountable set in an essential way. -/
theorem countableOrCocountable_quantify_countable {D : Set ℂ} (hD : D.Countable)
    {φ : ℂ → ℂ → Prop} (h : ∀ c ∈ D, CountableOrCocountable {x | φ x c}) :
    CountableOrCocountable {x | ∃ c ∈ D, φ x c} ∧
      CountableOrCocountable {x | ∀ c ∈ D, φ x c} := by
  have : Countable D := hD.to_subtype
  constructor
  · have e : {x | ∃ c ∈ D, φ x c} = ⋃ c : D, {x | φ x c.1} := by ext x; simp
    rw [e]
    exact CountableOrCocountable.iUnion fun c => h c.1 c.2
  · have e : {x | ∀ c ∈ D, φ x c} = ⋂ c : D, {x | φ x c.1} := by ext x; simp
    rw [e]
    exact CountableOrCocountable.iInter fun c => h c.1 c.2

end CExp
