import CExp.Shape

/-!
# Definable injections `ℂ² → ℂ` refute quasiminimality

In a quasiminimal structure, exponential-algebraic closure gives a dimension theory, and a
definable injection `ℂ² → ℂ` would contradict it. Here is the elementary version: such an
injection makes the slices `f(ℂ × {0})` and `f(ℂ × {1})` two disjoint uncountable sets, and the
first is definable. So a definable injection (or "pairing function") `ℂ² → ℂ` is one more concrete
target that would settle the question.
-/

open FirstOrder FirstOrder.Language FirstOrder.Language.Structure Set

namespace CExp

/-- A definable uncountable set that is disjoint from some uncountable set refutes
quasiminimality (its complement contains the second set). -/
theorem not_quasiminimal_of_disjoint {s t : Set ℂ} (hs : (univ : Set ℂ).Definable₁ L s)
    (hsc : ¬ s.Countable) (htc : ¬ t.Countable) (hst : Disjoint s t) : ¬ Quasiminimal := by
  intro hq
  rcases hq s hs with h | h
  · exact hsc h
  · exact htc (h.mono (show t ⊆ sᶜ from fun z hzt hzs => Set.disjoint_left.1 hst hzs hzt))

/-- The range of an injective map `ℂ → ℂ` is uncountable. -/
theorem not_countable_range_of_injective {g : ℂ → ℂ} (hg : Function.Injective g) :
    ¬ (range g).Countable := fun h =>
  not_countable_univ (by
    have := h.preimage hg
    rwa [preimage_range] at this)

/-- **A definable injection `ℂ² → ℂ` refutes quasiminimality.** If `f` is jointly injective and
its graph `{v | f (v 0) (v 1) = v 2} ⊆ ℂ³` is definable with parameters, then `f(ℂ × {0})` is
definable, uncountable, and disjoint from the uncountable set `f(ℂ × {1})`. -/
theorem not_quasiminimal_of_injective₂ (f : ℂ → ℂ → ℂ)
    (hf : ∀ a b a' b', f a b = f a' b' → a = a' ∧ b = b')
    (hG : (univ : Set ℂ).Definable L {v : Fin 3 → ℂ | f (v 0) (v 1) = v 2}) :
    ¬ Quasiminimal := by
  -- the slice `b = 0` of the graph
  have hslice : (univ : Set ℂ).Definable L {v : Fin 3 → ℂ | f (v 0) (v 1) = v 2 ∧ v 1 = 0} := by
    have h0 := (Set.Definable.singleton_of_mem (L := L) (mem_univ (0 : ℂ))).preimage_comp
      (fun _ : Fin 1 => (1 : Fin 3))
    convert hG.inter h0 using 1
    ext v
    simp
  -- its projection to the last coordinate is `f(ℂ × {0})`
  have hs : (univ : Set ℂ).Definable₁ L (range fun a => f a 0) := by
    have h := hslice.image_comp (fun _ : Fin 1 => (2 : Fin 3))
    show (univ : Set ℂ).Definable L {x : Fin 1 → ℂ | x 0 ∈ range fun a => f a 0}
    convert h using 1
    ext w
    constructor
    · rintro ⟨a, ha⟩
      refine ⟨![a, 0, w 0], ⟨by simpa using ha, rfl⟩, ?_⟩
      funext i
      fin_cases i
      rfl
    · rintro ⟨v, ⟨hv, hv1⟩, rfl⟩
      refine ⟨v 0, ?_⟩
      simp only [Function.comp_apply]
      rw [← hv, hv1]
  have inj : ∀ b, Function.Injective fun a => f a b := fun b a a' h => (hf a b a' b h).1
  refine not_quasiminimal_of_disjoint hs (not_countable_range_of_injective (inj 0))
    (not_countable_range_of_injective (inj 1)) ?_
  rw [Set.disjoint_left]
  rintro _ ⟨a, rfl⟩ ⟨a', ha'⟩
  exact zero_ne_one (hf a' 1 a 0 ha').2.symm

end CExp
