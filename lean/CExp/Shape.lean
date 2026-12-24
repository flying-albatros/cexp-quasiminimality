import CExp.Choice

/-!
# The shape of an existential counterexample

Every subset of `ℂ` defined in `ℂ_exp` by an existential formula has the form `U ∪ N` with `U`
open and `N` countable. (This is the analytic fact that projections of analytic sets are, up to
a countable set, unions of open images of irreducible components. It is not formalized here, so
it enters only as the hypothesis on the shape.)

`witness_iff_frontier` shows that such a set violates the countable/co-countable dichotomy
**iff its open part is nonempty and has uncountable frontier**. So an existential counterexample
to quasiminimality is exactly an exponential-analytic set whose projection has an *uncountable
natural boundary*. The key input is that the complement of a countable set in `ℂ` is
path-connected.
-/

open Set

namespace CExp

/-- If `U ⊆ ℂ` is open, nonempty and has countable frontier, then its complement is countable.
(The complement of the countable frontier is connected, so it cannot be split into the two
disjoint open pieces `U` and `(closure U)ᶜ`.) -/
theorem compl_countable_of_frontier_countable {U : Set ℂ} (hU : IsOpen U) (hne : U.Nonempty)
    (hfr : (frontier U).Countable) : Uᶜ.Countable := by
  have hrank : 1 < Module.rank ℝ ℂ := by rw [Complex.rank_real_complex]; norm_num
  have hconn : IsPreconnected (frontier U)ᶜ :=
    (hfr.isPathConnected_compl_of_one_lt_rank hrank).isConnected.isPreconnected
  have hsub : (frontier U)ᶜ ⊆ U ∪ (closure U)ᶜ := by
    intro z hz
    by_cases hzc : z ∈ closure U
    · left
      by_contra hzU
      exact hz (by rw [hU.frontier_eq]; exact ⟨hzc, hzU⟩)
    · exact Or.inr hzc
  have hdisj : Disjoint U (closure U)ᶜ :=
    Set.disjoint_compl_right_iff_subset.2 subset_closure
  have hmeet : ((frontier U)ᶜ ∩ U).Nonempty := by
    obtain ⟨z, hz⟩ := hne
    refine ⟨z, ?_, hz⟩
    rw [hU.frontier_eq]
    exact fun h => h.2 hz
  have hle : (frontier U)ᶜ ⊆ U :=
    hconn.subset_left_of_subset_union hU isClosed_closure.isOpen_compl hdisj hsub hmeet
  refine hfr.mono ?_
  intro z hz
  by_contra hzf
  exact hz (hle hzf)

/-- **Shape of an existential witness.** Let `U` be open and `N` countable. Then `U ∪ N` is
uncountable and co-uncountable iff `U` is nonempty and its frontier is uncountable. -/
theorem witness_iff_frontier {U N : Set ℂ} (hU : IsOpen U) (hN : N.Countable) :
    (¬ (U ∪ N).Countable ∧ ¬ (U ∪ N)ᶜ.Countable) ↔
      (U.Nonempty ∧ ¬ (frontier U).Countable) := by
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨?_, ?_⟩
    · by_contra hU0
      rw [Set.not_nonempty_iff_eq_empty] at hU0
      exact h1 (by rw [hU0, empty_union]; exact hN)
    · intro hfr
      have hne : U.Nonempty := by
        by_contra hU0
        rw [Set.not_nonempty_iff_eq_empty] at hU0
        exact h1 (by rw [hU0, empty_union]; exact hN)
      exact h2 ((compl_countable_of_frontier_countable hU hne hfr).mono
        (compl_subset_compl.2 subset_union_left))
  · rintro ⟨hne, hfr⟩
    refine ⟨?_, ?_⟩
    · intro h
      exact not_countable_of_interior_nonempty (by rw [hU.interior_eq]; exact hne)
        (h.mono subset_union_left)
    · intro h
      -- `frontier U \ N` lies in the complement of `U ∪ N`
      apply hfr
      have hsub : frontier U ⊆ (U ∪ N)ᶜ ∪ N := by
        intro z hz
        by_cases hzN : z ∈ N
        · exact Or.inr hzN
        · left
          rintro (hzU | hzN')
          · rw [hU.frontier_eq] at hz; exact hz.2 hzU
          · exact hzN hzN'
      exact (h.union hN).mono hsub

/-- In particular, an existentially definable set (of shape `U ∪ N`) whose open part has
countable frontier is countable or co-countable. So to refute quasiminimality with an
existential formula one must produce an uncountable natural boundary. -/
theorem countableOrCocountable_of_frontier_countable {U N : Set ℂ} (hU : IsOpen U)
    (hN : N.Countable) (hfr : (frontier U).Countable) :
    CountableOrCocountable (U ∪ N) := by
  by_contra h
  unfold CountableOrCocountable at h
  push Not at h
  exact ((witness_iff_frontier hU hN).1 h).2 hfr

/-- **Escape lemma.** Let `X ⊆ ℂ × E` be closed (for an existential formula: the zero set of a
system of terms, after Rabinowitsch's trick `h ≠ 0 ↔ ∃ w, h * w = 1` removes inequations). If
`x₀` is not in the projection of `X`, then for every compact `K ⊆ E` all fibres near `x₀` avoid
`K`: solutions over points near `x₀` must lie outside every compact set. -/
theorem escape {E : Type*} [TopologicalSpace E] {X : Set (ℂ × E)} (hX : IsClosed X) {x₀ : ℂ}
    (hx₀ : ∀ y, (x₀, y) ∉ X) {K : Set E} (hK : IsCompact K) :
    ∀ᶠ x in nhds x₀, ∀ y ∈ K, (x, y) ∉ X :=
  hK.eventually_forall_of_forall_eventually fun y _ =>
    Filter.mem_of_superset (hX.isOpen_compl.mem_nhds (hx₀ y)) fun _ hz => hz

/-- **Escape boundary of an existential witness.** Let `X ⊆ ℂ × E` be closed and suppose its
projection `π X` has the shape `U ∪ N` (`U` open, `N` countable) but is neither countable nor
co-countable. Then uncountably many points `x₀` lie in the closure of `π X` but outside it. At
each such point, by `escape`, the solutions over nearby `x` leave every compact set. -/
theorem uncountable_escape_points {E : Type*} [TopologicalSpace E] {X : Set (ℂ × E)}
    {U N : Set ℂ} (hU : IsOpen U) (hN : N.Countable) (hπ : Prod.fst '' X = U ∪ N)
    (hw : ¬ (Prod.fst '' X).Countable ∧ ¬ (Prod.fst '' X)ᶜ.Countable) :
    ¬ (closure (Prod.fst '' X) \ Prod.fst '' X).Countable := by
  rw [hπ] at hw ⊢
  have hfr := ((witness_iff_frontier hU hN).1 hw).2
  intro h
  apply hfr
  have hsub : frontier U ⊆ (closure (U ∪ N) \ (U ∪ N)) ∪ N := by
    intro z hz
    by_cases hzN : z ∈ N
    · exact Or.inr hzN
    · left
      refine ⟨closure_mono subset_union_left (frontier_subset_closure hz), ?_⟩
      rintro (hzU | hzN')
      · rw [hU.frontier_eq] at hz; exact hz.2 hzU
      · exact hzN hzN'
  exact (h.union hN).mono hsub

end CExp
