/-
# The logarithm is not algebraic (used in `BADPOINT.md`, the "no cancellation" step)

If `P ≠ 0` in `ℂ[X][Y]` and `a ≠ 0`, then `w ↦ P(e^w, a·w + d)` vanishes only on a countable set.
Equivalently, in the coordinate `h = e^w`: no algebraic function of `h` equals `a·log h + d` with
`a ≠ 0` on any open set. This is the fact that rules out every non-rational cancellation in the
leading term of the speed equation, in Lemma L of `LOCKING.md` and the Speed Lemma of `BADPOINT.md`.
-/
import CexpQM.ExpGeneric

open Set Polynomial Polynomial.Bivariate

namespace CexpQM

/-- `evalExp` is bivariate evaluation at `(c, e^c)`. -/
theorem evalExp_eq_evalEval (P : ℂ[X][X]) (c : ℂ) :
    evalExp P c = evalEval c (Complex.exp c) P := by
  unfold evalExp evalEval
  rw [eval_eq_sum_range (p := P), eval_finsetSum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp

/-- Composition with `a X + d`, `a ≠ 0`, is injective. -/
theorem compRingHom_affine_injective {a d : ℂ} (ha : a ≠ 0) :
    Function.Injective (compRingHom (C a * X + C d)) := by
  rw [injective_iff_map_eq_zero]
  intro p hp
  have hp' : p.comp (C a * X + C d) = 0 := hp
  rcases comp_eq_zero_iff.mp hp' with h | ⟨_, h⟩
  · exact h
  · exfalso
    have h1 := congrArg (fun q => q.coeff 1) h
    simp at h1
    exact ha h1

/-- **The logarithm is transcendental.** For `P ≠ 0` and `a ≠ 0`, the zeros of
`w ↦ P(e^w, a w + d)` form a countable set. -/
theorem countable_zeros_exp_affine {P : ℂ[X][X]} (hP : P ≠ 0) {a d : ℂ} (ha : a ≠ 0) :
    {w : ℂ | evalEval (Complex.exp w) (a * w + d) P = 0}.Countable := by
  set Q : ℂ[X][X] := (swap P).map (compRingHom (C a * X + C d)) with hQdef
  have hQ : Q ≠ 0 := by
    intro h0
    have hs : swap P = 0 :=
      (map_injective _ (compRingHom_affine_injective (d := d) ha))
        (by rw [← hQdef, h0, Polynomial.map_zero])
    exact hP (by simpa using congrArg swap hs)
  have hval : ∀ w, evalExp Q w = evalEval (Complex.exp w) (a * w + d) P := by
    intro w
    rw [evalExp_eq_evalEval, hQdef]
    have h1 : evalEval w (Complex.exp w) ((swap P).map (compRingHom (C a * X + C d))) =
        evalEval (a * w + d) (Complex.exp w) (swap P) := by
      unfold evalEval
      rw [eval_map, eval₂_eq_sum_range, eval_eq_sum_range (p := swap P), eval_finsetSum,
        eval_finsetSum]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp [eval_comp]
    rw [h1, ← coe_aevalAeval_eq_evalEval, ← coe_aevalAeval_eq_evalEval, aevalAeval_swap]
  have hset : {w : ℂ | evalEval (Complex.exp w) (a * w + d) P = 0} = {w | evalExp Q w = 0} := by
    ext w
    simp [hval]
  rw [hset]
  rcases zeros_countable_or_univ (differentiable_evalExp Q) with h | h
  · exact h
  · exfalso
    apply evalExp_not_identically_zero hQ
    intro c
    have : c ∈ {c | evalExp Q c = 0} := h ▸ mem_univ c
    exact this

/-- **No algebraic function is `a·log + d` with `a ≠ 0`.** If `P(e^w, a w + d) = 0` for all `w`
in a nonempty open set and `P ≠ 0`, then `a = 0`. -/
theorem eq_zero_of_algebraic_affine_log {P : ℂ[X][X]} (hP : P ≠ 0) {a d : ℂ} {U : Set ℂ}
    (hU : IsOpen U) (hne : U.Nonempty)
    (hzero : ∀ w ∈ U, evalEval (Complex.exp w) (a * w + d) P = 0) : a = 0 := by
  by_contra ha
  have hc := (countable_zeros_exp_affine hP ha).mono (fun w hw => hzero w hw)
  have hd := hc.dense_compl ℝ
  obtain ⟨w, hwU, hwc⟩ := hd.inter_open_nonempty U hU hne
  exact hwc hwU

end CexpQM
