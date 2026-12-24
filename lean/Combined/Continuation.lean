import Mathlib

/-!
# Path continuation through non-singular solutions

This file is the topological core of the **bridge** in `combined/BRIDGE.md`: it turns a
*no-escape* statement (Wilkie's WACP, the target of `proof_side/`) into a statement about
*projections* (the shape of an existential witness, the target of `disproof_side/`).

Setting. `S ⊆ X × Y` is a closed set (the solutions of a system `f(x, w) = 0`), and `G ⊆ S` is a
set of "good" points (non-singular solutions, `det ∂f/∂w ≠ 0`). Near a good point, `S` is the
graph of a continuous function (`LocalGraph`); for an analytic system this is the implicit
function theorem.

**Main theorem (`lift_exists`).** Let `l : ℝ → X` be continuous and start a lift at a good point
over `l 0`. Suppose
* there are no bad points over `l [0, 1]` (every point of `S` over the path is good), and
* no lift through good points over `l [0, r)` tends to infinity as `t → r⁻` (no escape).

Then the lift exists on all of `[0, 1]`.
-/

open Set Filter Topology Metric

namespace Combined

variable {X Y : Type*} [MetricSpace X] [NormedAddCommGroup Y]

/-- Near each good point, the solution set is the graph of a continuous function, whose
points are all good. -/
def LocalGraph (S G : Set (X × Y)) : Prop :=
  ∀ g ∈ G, ∃ ε > 0, ∃ δ > 0, ∃ φ : X → Y, ContinuousOn φ (ball g.1 ε) ∧ φ g.1 = g.2 ∧
    (∀ x ∈ ball g.1 ε, (x, φ x) ∈ G) ∧
    (∀ x ∈ ball g.1 ε, ∀ y ∈ ball g.2 δ, (x, y) ∈ S → y = φ x)

/-- A lift of the path `l` through `G` on `[0, T]`, starting at `y₀`. -/
def HasLift (l : ℝ → X) (G : Set (X × Y)) (y₀ : Y) (T : ℝ) : Prop :=
  ∃ γ : ℝ → Y, ContinuousOn γ (Icc 0 T) ∧ γ 0 = y₀ ∧ ∀ t ∈ Icc 0 T, (l t, γ t) ∈ G

/-- Local capture: near a time `t₀`, the path stays in the chart of the graph `φ`, and `φ` stays
close to its value at `l t₀`. -/
lemma local_capture {l : ℝ → X} (hl : Continuous l) {t₀ ε δ : ℝ} {y : Y} {φ : X → Y}
    (hε : 0 < ε) (hδ : 0 < δ) (hφ : ContinuousOn φ (ball (l t₀) ε)) (hφ0 : φ (l t₀) = y) :
    ∃ η > 0, ∀ t, |t - t₀| < η → l t ∈ ball (l t₀) ε ∧ φ (l t) ∈ ball y δ := by
  have hcφ : ContinuousAt φ (l t₀) := hφ.continuousAt (isOpen_ball.mem_nhds (mem_ball_self hε))
  have hc : ContinuousAt (fun t => φ (l t)) t₀ := hcφ.comp hl.continuousAt
  have h1 : ∀ᶠ t in 𝓝 t₀, l t ∈ ball (l t₀) ε :=
    hl.continuousAt.eventually (isOpen_ball.mem_nhds (mem_ball_self hε))
  have h2 : ∀ᶠ t in 𝓝 t₀, φ (l t) ∈ ball y δ := by
    have := hc.eventually (isOpen_ball.mem_nhds (mem_ball_self hδ (x := φ (l t₀))))
    simpa [hφ0] using this
  obtain ⟨η, hη, hsub⟩ := Metric.eventually_nhds_iff.1 (h1.and h2)
  exact ⟨η, hη, fun t ht => hsub (by rwa [Real.dist_eq])⟩

/-- `φ ∘ l` is continuous on the time window given by `local_capture`. -/
lemma continuousOn_comp_window {l : ℝ → X} (hl : Continuous l) {t₀ ε η : ℝ} {φ : X → Y}
    (hφ : ContinuousOn φ (ball (l t₀) ε))
    (hcap : ∀ t, |t - t₀| < η → l t ∈ ball (l t₀) ε) :
    ContinuousOn (fun t => φ (l t)) {t | |t - t₀| < η} :=
  hφ.comp hl.continuousOn (fun t ht => hcap t ht)

lemma abs_sub_lt_of_mem_Icc {a b t t₀ η : ℝ} (ht : t ∈ Icc a b) (ha : t₀ - η < a)
    (hb : b < t₀ + η) : |t - t₀| < η := by
  rw [abs_lt]; constructor <;> linarith [ht.1, ht.2]

/-- **Uniqueness of lifts.** Two lifts on `[a, b]` that agree at `a`, the first through good
points and the second through `S`, agree on `[a, b]`. -/
lemma lift_unique {l : ℝ → X} (hl : Continuous l) {S G : Set (X × Y)} (hGS : G ⊆ S)
    (hloc : LocalGraph S G)
    {a b : ℝ} {γ₁ γ₂ : ℝ → Y} (h₁ : ContinuousOn γ₁ (Icc a b)) (h₂ : ContinuousOn γ₂ (Icc a b))
    (hG₁ : ∀ t ∈ Icc a b, (l t, γ₁ t) ∈ G) (hS₂ : ∀ t ∈ Icc a b, (l t, γ₂ t) ∈ S)
    (h0 : γ₁ a = γ₂ a) : EqOn γ₁ γ₂ (Icc a b) := by
  intro t ht
  have hclosed : IsClosed ({t | γ₁ t = γ₂ t} ∩ Icc a b) := by
    have := (h₁.prodMk h₂).preimage_isClosed_of_isClosed isClosed_Icc isClosed_diagonal
    convert this using 1
    ext s; simp [and_comm]
  refine hclosed.Icc_subset_of_forall_mem_nhdsWithin h0 (fun x hx => ?_) ht
  obtain ⟨hxeq, hxa, hxb⟩ := hx
  have hxeq' : γ₁ x = γ₂ x := hxeq
  obtain ⟨ε, hε, δ, hδ, φ, hφc, hφ0, -, huniq⟩ := hloc _ (hG₁ x ⟨hxa, hxb.le⟩)
  obtain ⟨η, hη, hcap⟩ := local_capture (t₀ := x) hl hε hδ hφc hφ0
  have hIcc : Icc a b ∈ 𝓝[>] x := mem_of_superset (Ioo_mem_nhdsGT hxb)
    (fun t ht => ⟨hxa.trans ht.1.le, ht.2.le⟩)
  have e1 : ∀ᶠ t in 𝓝[>] x, γ₁ t ∈ ball (γ₁ x) δ :=
    ((h₁ x ⟨hxa, hxb.le⟩).mono_of_mem_nhdsWithin hIcc).eventually
      (isOpen_ball.mem_nhds (mem_ball_self hδ))
  have e2 : ∀ᶠ t in 𝓝[>] x, γ₂ t ∈ ball (γ₂ x) δ :=
    ((h₂ x ⟨hxa, hxb.le⟩).mono_of_mem_nhdsWithin hIcc).eventually
      (isOpen_ball.mem_nhds (mem_ball_self hδ))
  have e3 : ∀ᶠ t in 𝓝[>] x, |t - x| < η := by
    have : ∀ᶠ t in 𝓝 x, |t - x| < η := by
      filter_upwards [Metric.ball_mem_nhds x hη] with t ht
      rwa [mem_ball, Real.dist_eq] at ht
    exact nhdsWithin_le_nhds this
  filter_upwards [e1, e2, e3, hIcc] with t ht1 ht2 ht3 ht4
  have hlt := (hcap t ht3).1
  rw [← hxeq'] at ht2
  have g1 : γ₁ t = φ (l t) := huniq _ hlt _ ht1 (hGS (hG₁ t ht4))
  have g2 : γ₂ t = φ (l t) := huniq _ hlt _ ht2 (hS₂ t ht4)
  exact g1.trans g2.symm

omit [MetricSpace X] in
/-- Lifts restrict to shorter intervals. -/
lemma HasLift.mono {l : ℝ → X} {G : Set (X × Y)} {y₀ : Y} {T T' : ℝ} (h : HasLift l G y₀ T)
    (hT : T' ≤ T) : HasLift l G y₀ T' := by
  obtain ⟨γ, hc, h0, hG⟩ := h
  exact ⟨γ, hc.mono (Icc_subset_Icc_right hT), h0,
    fun t ht => hG t (Icc_subset_Icc_right hT ht)⟩

/-- **Extension past an endpoint.** A lift on `[0, T]` extends to `[0, T']` for some `T' > T`. -/
lemma HasLift.extend {l : ℝ → X} (hl : Continuous l) {S G : Set (X × Y)}
    (hloc : LocalGraph S G) {y₀ : Y} {T : ℝ} (hT : 0 ≤ T) (h : HasLift l G y₀ T) :
    ∃ T' > T, HasLift l G y₀ T' := by
  obtain ⟨γ, hc, h0, hG⟩ := h
  obtain ⟨ε, hε, δ, hδ, φ, hφc, hφ0, hφG, -⟩ := hloc _ (hG T ⟨hT, le_rfl⟩)
  obtain ⟨η, hη, hcap⟩ := local_capture (t₀ := T) hl hε hδ hφc hφ0
  set T' := T + η / 2 with hT'
  have hTT' : T < T' := by linarith
  set γ' : ℝ → Y := fun t => if t ≤ T then γ t else φ (l t) with hγ'
  have hwin : ∀ t ∈ Icc T T', |t - T| < η := fun t ht =>
    abs_sub_lt_of_mem_Icc ht (by linarith) (by linarith)
  have hφl : ContinuousOn (fun t => φ (l t)) (Icc T T') :=
    (continuousOn_comp_window hl hφc (fun t ht => (hcap t ht).1)).mono hwin
  have hc1 : ContinuousOn γ' (Icc 0 T) :=
    hc.congr (fun t ht => by simp [hγ', ht.2])
  have hc2 : ContinuousOn γ' (Icc T T') := by
    refine hφl.congr (fun t ht => ?_)
    by_cases htT : t ≤ T
    · have : t = T := le_antisymm htT ht.1
      subst this; simp [hγ', hφ0]
    · simp [hγ', htT]
  refine ⟨T', hTT', γ', ?_, ?_, ?_⟩
  · have := hc1.union_of_isClosed hc2 isClosed_Icc isClosed_Icc
    rwa [Icc_union_Icc_eq_Icc hT hTT'.le] at this
  · simp [hγ', hT, h0]
  · intro t ht
    by_cases htT : t ≤ T
    · simpa [hγ', htT] using hG t ⟨ht.1, htT⟩
    · simp only [hγ', htT, ite_false]
      exact hφG _ (hcap t (hwin t ⟨(not_le.1 htT).le, ht.2⟩)).1

/-- **Gluing.** If there are lifts on every `[0, T']` with `T' < T`, there is one lift on `[0, T)`. -/
lemma glue {l : ℝ → X} (hl : Continuous l) {S G : Set (X × Y)} (hGS : G ⊆ S)
    (hloc : LocalGraph S G) {y₀ : Y} {T : ℝ}
    (h : ∀ T' ∈ Ico 0 T, HasLift l G y₀ T') :
    ∃ Γ : ℝ → Y, ContinuousOn Γ (Ico 0 T) ∧ Γ 0 = y₀ ∧ ∀ t ∈ Ico 0 T, (l t, Γ t) ∈ G := by
  classical
  let Γ : ℝ → Y := fun t => if ht : t ∈ Ico 0 T then (h t ht).choose t else y₀
  have hΓeq : ∀ t (ht : t ∈ Ico 0 T), Γ t = (h t ht).choose t := fun t ht => dif_pos ht
  -- any lift on `[0, T']` agrees with `Γ` there
  have hagree : ∀ T' ∈ Ico 0 T, ∀ γ : ℝ → Y, ContinuousOn γ (Icc 0 T') → γ 0 = y₀ →
      (∀ t ∈ Icc 0 T', (l t, γ t) ∈ G) → EqOn Γ γ (Icc 0 T') := by
    intro T' hT' γ hc h0 hG t ht
    have htT : t ∈ Ico 0 T := ⟨ht.1, lt_of_le_of_lt ht.2 hT'.2⟩
    obtain ⟨hc', h0', hG'⟩ := (h t htT).choose_spec
    have := lift_unique hl hGS hloc hc' (hc.mono (Icc_subset_Icc_right ht.2)) hG'
      (fun s hs => hGS (hG s (Icc_subset_Icc_right ht.2 hs))) (h0'.trans h0.symm)
      (right_mem_Icc.2 ht.1)
    rw [hΓeq t htT]; exact this
  refine ⟨Γ, ?_, ?_, ?_⟩
  · intro t ht
    obtain ⟨T', htT', hT'T⟩ := exists_between ht.2
    obtain ⟨γ, hc, h0, hG⟩ := h T' ⟨ht.1.trans htT'.le, hT'T⟩
    have heq := hagree T' ⟨ht.1.trans htT'.le, hT'T⟩ γ hc h0 hG
    have hnhds : Icc 0 T' ∈ 𝓝[Ico 0 T] t :=
      mem_nhdsWithin.2 ⟨Iio T', isOpen_Iio, htT', fun s hs => ⟨hs.2.1, hs.1.le⟩⟩
    have hcw : ContinuousWithinAt γ (Ico 0 T) t :=
      (hc t ⟨ht.1, htT'.le⟩).mono_of_mem_nhdsWithin hnhds
    exact hcw.congr_of_eventuallyEq (mem_of_superset hnhds (fun s hs => heq hs))
      (heq ⟨ht.1, htT'.le⟩)
  · by_cases hT : 0 < T
    · have h0T : (0 : ℝ) ∈ Ico 0 T := ⟨le_rfl, hT⟩
      rw [hΓeq 0 h0T]; exact (h 0 h0T).choose_spec.2.1
    · have h0T : (0 : ℝ) ∉ Ico 0 T := fun h' => hT h'.2
      exact dif_neg h0T
  · intro t ht
    have := (h t ht).choose_spec.2.2 t (right_mem_Icc.2 ht.1)
    rw [hΓeq t ht]; exact this

variable [ProperSpace Y]

/-- **The limit step.** A lift on `[0, T)` that does not escape to infinity, with no bad point
over `l T`, extends to a lift on `[0, T]`. -/
lemma limit_step {l : ℝ → X} (hl : Continuous l) {S G : Set (X × Y)} (hS : IsClosed S)
    (hGS : G ⊆ S) (hloc : LocalGraph S G) {T : ℝ} (hT : 0 < T)
    (hbad : ∀ y, (l T, y) ∈ S → (l T, y) ∈ G) {y₀ : Y} {Γ : ℝ → Y}
    (hΓc : ContinuousOn Γ (Ico 0 T)) (hΓ0 : Γ 0 = y₀) (hΓG : ∀ t ∈ Ico 0 T, (l t, Γ t) ∈ G)
    (hnoesc : ¬ Tendsto (fun t => ‖Γ t‖) (𝓝[<] T) atTop) : HasLift l G y₀ T := by
  -- a bounded cluster value `y⋆` of `Γ` at `T⁻`
  have hfreq : ∃ M : ℝ, ∃ᶠ t in 𝓝[<] T, Γ t ∈ closedBall (0 : Y) M := by
    by_contra hcon
    push Not at hcon
    apply hnoesc
    rw [Filter.tendsto_atTop]
    intro M
    filter_upwards [(hcon M)] with t ht
    simp only [mem_closedBall, dist_zero_right, not_le] at ht
    exact ht.le
  obtain ⟨M, hM⟩ := hfreq
  obtain ⟨ystar, -, hclus⟩ := (isCompact_closedBall (0 : Y) M).exists_mapClusterPt_of_frequently hM
  rw [mapClusterPt_iff_frequently] at hclus
  have hIoo : Ioo 0 T ∈ 𝓝[<] T := Ioo_mem_nhdsLT hT
  have hlT : Tendsto l (𝓝[<] T) (𝓝 (l T)) := hl.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
  -- the cluster value is a solution, hence a good point
  have hmemS : (l T, ystar) ∈ S := by
    by_contra hnot
    have hopen : Sᶜ ∈ 𝓝 (l T, ystar) := hS.isOpen_compl.mem_nhds hnot
    obtain ⟨u, hu, v, hv, huv⟩ := mem_nhds_prod_iff.1 hopen
    have hfr := (hclus v hv).and_eventually ((hlT.eventually hu).and hIoo)
    obtain ⟨t, htv, htu, ht0⟩ := hfr.exists
    exact huv ⟨htu, htv⟩ (hGS (hΓG t ⟨ht0.1.le, ht0.2⟩))
  have hgood := hbad _ hmemS
  obtain ⟨ε, hε, δ, hδ, φ, hφc, hφ0, hφG, huniq⟩ := hloc _ hgood
  obtain ⟨η, hη, hcap⟩ := local_capture (t₀ := T) hl hε (half_pos hδ) hφc hφ0
  -- a time `t₁` close to `T` where `Γ` is close to `y⋆`
  have hwinev : ∀ᶠ t in 𝓝[<] T, T - η < t := by
    have : ∀ᶠ t in 𝓝 T, T - η < t := lt_mem_nhds (by linarith)
    exact nhdsWithin_le_nhds this
  obtain ⟨t₁, ht₁b, ht₁w, ht₁0⟩ :=
    ((hclus _ (ball_mem_nhds ystar (half_pos hδ))).and_eventually (hwinev.and hIoo)).exists
  have hwin : ∀ t ∈ Icc t₁ T, |t - T| < η := fun t ht =>
    abs_sub_lt_of_mem_Icc ht ht₁w (by linarith)
  have hφl : ContinuousOn (fun t => φ (l t)) (Icc t₁ T) :=
    (continuousOn_comp_window hl hφc (fun t ht => (hcap t ht).1)).mono hwin
  -- on `[t₁, T)`, `Γ` is the graph branch `φ ∘ l`
  have hbranch : ∀ T' ∈ Icc t₁ T, T' < T → EqOn Γ (fun t => φ (l t)) (Icc t₁ T') := by
    intro T' hT' hT'T
    have hsub : Icc t₁ T' ⊆ Ico 0 T := fun s hs => ⟨ht₁0.1.le.trans hs.1, hs.2.trans_lt hT'T⟩
    have hsubw : Icc t₁ T' ⊆ Icc t₁ T := Icc_subset_Icc_right hT'.2
    have hclosed : IsClosed ({t | Γ t = φ (l t)} ∩ Icc t₁ T') := by
      have := ((hΓc.mono hsub).prodMk (hφl.mono hsubw)).preimage_isClosed_of_isClosed isClosed_Icc
        isClosed_diagonal
      convert this using 1
      ext s; simp [and_comm]
    refine hclosed.Icc_subset_of_forall_mem_nhdsWithin ?_ ?_
    · show Γ t₁ = φ (l t₁)
      refine huniq _ (hcap t₁ (hwin t₁ ⟨le_rfl, ht₁0.2.le⟩)).1 _ ?_ (hGS (hΓG t₁ ⟨ht₁0.1.le, ht₁0.2⟩))
      exact ball_subset_ball (half_le_self hδ.le) ht₁b
    · intro x hx
      obtain ⟨hxeq, hxa, hxb⟩ := hx
      have hxeq' : Γ x = φ (l x) := hxeq
      have hxT : x ∈ Ico 0 T := hsub ⟨hxa, hxb.le⟩
      have hxnear : Γ x ∈ ball ystar (δ / 2) := by
        rw [hxeq']; exact (hcap x (hwin x ⟨hxa, hxb.le.trans hT'.2⟩)).2
      have hIco : Ico 0 T ∈ 𝓝[>] x := mem_of_superset (Ioo_mem_nhdsGT hxT.2)
        (fun s hs => ⟨hxT.1.trans hs.1.le, hs.2⟩)
      have hIcc : Icc t₁ T' ∈ 𝓝[>] x := mem_of_superset (Ioo_mem_nhdsGT hxb)
        (fun s hs => ⟨hxa.trans hs.1.le, hs.2.le⟩)
      have e1 : ∀ᶠ t in 𝓝[>] x, Γ t ∈ ball (Γ x) (δ / 2) :=
        ((hΓc x hxT).mono_of_mem_nhdsWithin hIco).eventually
          (isOpen_ball.mem_nhds (mem_ball_self (half_pos hδ)))
      filter_upwards [e1, hIcc, hIco] with t ht1 ht2 ht3
      have hball : Γ t ∈ ball ystar δ := by
        have h1 := mem_ball.1 ht1; have h2 := mem_ball.1 hxnear
        have h3 : dist (Γ t) ystar ≤ dist (Γ t) (Γ x) + dist (Γ x) ystar := dist_triangle _ _ _
        rw [mem_ball]; linarith
      exact huniq _ (hcap t (hwin t (hsubw ht2))).1 _ hball (hGS (hΓG t ht3))
  -- assemble the lift on `[0, T]`
  set γ : ℝ → Y := fun t => if t < T then Γ t else φ (l t) with hγ
  have hγbranch : ∀ t ∈ Icc t₁ T, γ t = φ (l t) := by
    intro t ht
    by_cases htT : t < T
    · simp only [hγ, htT, if_true]; exact hbranch t ht htT ⟨ht.1, le_rfl⟩
    · simp [hγ, htT]
  refine ⟨γ, ?_, ?_, ?_⟩
  · intro t ht
    by_cases htT : t < T
    · have hnhds : Ico 0 T ∈ 𝓝[Icc 0 T] t :=
        mem_nhdsWithin.2 ⟨Iio T, isOpen_Iio, htT, fun s hs => ⟨hs.2.1, hs.1⟩⟩
      have hcw : ContinuousWithinAt Γ (Icc 0 T) t :=
        (hΓc t ⟨ht.1, htT⟩).mono_of_mem_nhdsWithin hnhds
      refine hcw.congr_of_eventuallyEq (mem_of_superset hnhds (fun s hs => ?_)) (by simp [hγ, htT])
      simp [hγ, hs.2]
    · have htT' : t = T := le_antisymm ht.2 (not_lt.1 htT)
      subst htT'
      have hnhds : Icc t₁ t ∈ 𝓝[Icc 0 t] t :=
        mem_nhdsWithin.2 ⟨Ioi t₁, isOpen_Ioi, ht₁0.2, fun s hs => ⟨hs.1.le, hs.2.2⟩⟩
      have hcw : ContinuousWithinAt (fun s => φ (l s)) (Icc 0 t) t :=
        (hφl t ⟨ht₁0.2.le, le_rfl⟩).mono_of_mem_nhdsWithin hnhds
      exact hcw.congr_of_eventuallyEq (mem_of_superset hnhds (fun s hs => hγbranch s hs))
        (hγbranch t ⟨ht₁0.2.le, le_rfl⟩)
  · simp [hγ, hT, hΓ0]
  · intro t ht
    by_cases htT : t < T
    · simpa [hγ, htT] using hΓG t ⟨ht.1, htT⟩
    · have htT' : t = T := le_antisymm ht.2 (not_lt.1 htT)
      subst htT'
      simp only [hγ, lt_irrefl, ite_false]
      exact hφG _ (mem_ball_self hε)

/-- **Path continuation (main theorem).** If no lift escapes to infinity and there are no bad
points over the path, a lift started at a good point exists on the whole of `[0, 1]`. -/
theorem lift_exists {l : ℝ → X} (hl : Continuous l) {S G : Set (X × Y)} (hS : IsClosed S)
    (hGS : G ⊆ S) (hloc : LocalGraph S G)
    (hbad : ∀ t ∈ Icc (0 : ℝ) 1, ∀ y, (l t, y) ∈ S → (l t, y) ∈ G)
    (hnoesc : ∀ r ∈ Ioc (0 : ℝ) 1, ∀ γ : ℝ → Y, ContinuousOn γ (Ico 0 r) →
      (∀ t ∈ Ico 0 r, (l t, γ t) ∈ G) → ¬ Tendsto (fun t => ‖γ t‖) (𝓝[<] r) atTop)
    {y₀ : Y} (h₀ : (l 0, y₀) ∈ G) : HasLift l G y₀ 1 := by
  classical
  set A : Set ℝ := {T | T ∈ Icc (0 : ℝ) 1 ∧ HasLift l G y₀ T} with hA
  have h0A : (0 : ℝ) ∈ A := ⟨⟨le_rfl, zero_le_one⟩, fun _ => y₀, continuousOn_const, rfl,
    fun t ht => by rw [show t = 0 from le_antisymm ht.2 ht.1]; exact h₀⟩
  have hbdd : BddAbove A := ⟨1, fun T hT => hT.1.2⟩
  set Tstar := sSup A with hTstar
  have hT0 : 0 ≤ Tstar := le_csSup hbdd h0A
  have hT1 : Tstar ≤ 1 := csSup_le ⟨0, h0A⟩ (fun T hT => hT.1.2)
  -- every time before `Tstar` has a lift
  have hbefore : ∀ T' ∈ Ico 0 Tstar, HasLift l G y₀ T' := by
    intro T' hT'
    obtain ⟨T'', hT''A, hlt⟩ := exists_lt_of_lt_csSup ⟨0, h0A⟩ hT'.2
    exact hT''A.2.mono hlt.le
  -- `Tstar` itself has a lift
  have hstar : HasLift l G y₀ Tstar := by
    rcases hT0.eq_or_lt with h | h
    · rw [← h]; exact h0A.2
    · obtain ⟨Γ, hΓc, hΓ0, hΓG⟩ := glue hl hGS hloc hbefore
      exact limit_step hl hS hGS hloc h (hbad Tstar ⟨hT0, hT1⟩) hΓc hΓ0 hΓG
        (hnoesc Tstar ⟨h, hT1⟩ Γ hΓc hΓG)
  -- and `Tstar = 1`
  rcases hT1.eq_or_lt with h | h
  · rwa [h] at hstar
  · exfalso
    obtain ⟨T', hT', hlift⟩ := hstar.extend hl hloc hT0
    have hmem : min T' 1 ∈ A := ⟨⟨hT0.trans (le_min hT'.le h.le), min_le_right _ _⟩,
      hlift.mono (min_le_left _ _)⟩
    have := le_csSup hbdd hmem
    have : Tstar < min T' 1 := lt_min hT' h
    linarith

end Combined
