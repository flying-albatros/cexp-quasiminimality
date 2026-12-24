import Combined.Continuation
import CexpQM.Components

/-!
# The bridge: no escape along generic segments ⇒ co-countable projection

This joins the two sessions' formal work.

* `proof_side/` aims at **no escape** (Wilkie's WACP): along a segment of generic parameters, a
  branch of non-singular solutions of an exponential system cannot run off to infinity.
* `disproof_side/` (`CExp/Shape.lean`) shows that an **existential witness** against
  quasiminimality needs uncountably many *escape points*.

`proj_compl_subset_of_noEscape` makes the connection exact, in the abstract setting of
`Combined.Continuation`. `G` is the set of non-singular solutions and `S ⊇ G` a closed set of
solutions. Suppose that over every point outside a countable set `N` all solutions are
non-singular, and that no lift escapes along segments missing `N`. Then the projection of `G` is
co-countable (or `G` is empty).

For the analytic setting (`S` the closure of one component of non-singular zeros of a square
exponential system, `N` the non-generic points together with the countably many projections of
singular boundary points) see `combined/BRIDGE.md`.
-/

open Set Filter Topology Metric

namespace Combined

variable {Y : Type*} [NormedAddCommGroup Y] [ProperSpace Y]

/-- **No escape off `N`**: the abstract form of WACP along segments that avoid the countable set
`N` of non-generic parameters. -/
def NoEscapeOff (G : Set (ℂ × Y)) (N : Set ℂ) : Prop :=
  ∀ x₀ x₁ : ℂ, segment ℝ x₀ x₁ ∩ N = ∅ → ∀ r ∈ Ioc (0 : ℝ) 1, ∀ γ : ℝ → Y,
    ContinuousOn γ (Ico 0 r) → (∀ t ∈ Ico 0 r, (AffineMap.lineMap x₀ x₁ t, γ t) ∈ G) →
    ¬ Tendsto (fun t => ‖γ t‖) (𝓝[<] r) atTop

/-- **Segment continuation.** Under no escape and no bad points off `N`, the projection of the
good set is closed under continuation along segments missing `N`. -/
theorem mem_proj_of_segment {S G : Set (ℂ × Y)} (hS : IsClosed S) (hGS : G ⊆ S)
    (hloc : LocalGraph S G) {N : Set ℂ} (hbad : ∀ p ∈ S, p.1 ∉ N → p ∈ G)
    (hwacp : NoEscapeOff G N) {x₀ x₁ : ℂ} (hx₀ : x₀ ∈ Prod.fst '' G)
    (hseg : segment ℝ x₀ x₁ ∩ N = ∅) : x₁ ∈ Prod.fst '' G := by
  obtain ⟨p, hp, rfl⟩ := hx₀
  set l : ℝ → ℂ := fun t => AffineMap.lineMap (k := ℝ) p.1 x₁ t with hl_def
  have hl : Continuous l := (AffineMap.lineMap_continuous (R := ℝ) (p := p.1) (q := x₁))
  have hmem : ∀ t ∈ Icc (0 : ℝ) 1, l t ∈ segment ℝ p.1 x₁ := fun t ht => by
    rw [segment_eq_image_lineMap]; exact ⟨t, ht, rfl⟩
  have hbad' : ∀ t ∈ Icc (0 : ℝ) 1, ∀ y, (l t, y) ∈ S → (l t, y) ∈ G := fun t ht y hy =>
    hbad _ hy (fun hN' => (Set.eq_empty_iff_forall_notMem.1 hseg) _ ⟨hmem t ht, hN'⟩)
  have h0 : (l 0, p.2) ∈ G := by simpa [hl_def] using hp
  obtain ⟨γ, -, -, hγG⟩ := lift_exists hl hS hGS hloc hbad' (hwacp p.1 x₁ hseg) h0
  exact ⟨(l 1, γ 1), hγG 1 ⟨zero_le_one, le_rfl⟩, by simp [hl_def]⟩

/-- **The bridge.** No escape along segments missing a countable set `N`, and no bad points off
`N`, force the projection of the non-singular solutions to be co-countable (if non-empty):
its complement lies in `N`. -/
theorem proj_compl_subset_of_noEscape {S G : Set (ℂ × Y)} (hS : IsClosed S) (hGS : G ⊆ S)
    (hloc : LocalGraph S G) {N : Set ℂ} (hN : N.Countable)
    (hbad : ∀ p ∈ S, p.1 ∉ N → p ∈ G) (hwacp : NoEscapeOff G N) (hG : G.Nonempty) :
    (Prod.fst '' G)ᶜ ⊆ N := by
  obtain ⟨g, hg⟩ := hG
  obtain ⟨ε, hε, δ, -, φ, -, -, hφG, -⟩ := hloc g hg
  exact CexpQM.compl_subset_of_segment (c := g.1) hε (fun x hx => ⟨(x, φ x), hφG x hx, rfl⟩) hN
    (fun x₀ hx₀ x₁ hseg => mem_proj_of_segment hS hGS hloc hbad hwacp hx₀ hseg)

/-- Packaged with `CexpQM.CoCount`: the projection is countable or co-countable. -/
theorem coCount_proj_of_noEscape {S G : Set (ℂ × Y)} (hS : IsClosed S) (hGS : G ⊆ S)
    (hloc : LocalGraph S G) {N : Set ℂ} (hN : N.Countable)
    (hbad : ∀ p ∈ S, p.1 ∉ N → p ∈ G) (hwacp : NoEscapeOff G N) :
    CexpQM.CoCount (Prod.fst '' G) := by
  rcases G.eq_empty_or_nonempty with h | h
  · left; simp [h]
  · exact Or.inr (hN.mono (proj_compl_subset_of_noEscape hS hGS hloc hN hbad hwacp h))

end Combined
