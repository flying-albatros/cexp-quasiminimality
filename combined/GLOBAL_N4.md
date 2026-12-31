# A global argument for n = 4, e = 2: the far field, rigid planes, and the test case

**State (for the next session).** For n = 4, X free (any irreducible surface, through the
generic linkage of `NONCI_N4.md`), W free (through the snc compactifications of
`NONSCHON_N4.md` and `SNC_REAL.md`) and C generically reduced, X × W has infinitely many
exponential points (Theorem N4 [P, Gal], §5).
Items 1 and 3 of the residue are empty (Corollary KD₄, Theorem HR), and the D2 planes of items 2
and 5 cannot make up C (Lemma G4). Like every [P] result here, this has not been checked by an
outside expert. §1 assesses the approaches A–E; none of them finishes n = 4 on its own.
* §1.1 identifies the count of order R² in B_R, the mass on C of the tropical current of Trop(W).
  Bad non-real components and planes without (E) carry none of it, and rational planes with (E)
  do. It vanishes on the non-reduced complete intersection of the last example there, which
  still has ≍ R^{5/3} exponential points.
* §2. The relation of Lemma H, paired with all the cycles c_q, gives a bad component a real
  bivector M ≠ 0 whose Hermitian form has one sign on C′ (Proposition HF). With holomorphy, a
  bad component with one generic real point lies in a non-real hyperplane through its tangent
  plane there (Corollary HF₁, Lemma HT, Theorem HQ). The far field goes further. The slices T_v
  of Trop(W) parallel to the tangent plane E of a real branch are balanced graphs, and the
  planes of the nearby rulings are graphs over E. A sign change of their tilt along an arc
  gives a contact unless the first normal Puiseux term is real (Proposition HQ₂). If it is,
  the sign depends on the slice v only through the side of the real normal line on which v
  lies (Proposition HQ₄). Balancing at the rays of E puts the slices with an edge in a given
  direction on both sides, so one of them gives a contact. Hence a bad component has no real
  point (Theorem HR).
* §3 (approach E). Lemma FP: a free surface is fibred by curves in cosets of at most two rational
  2-dimensional subtori, unless it is invariant under a one-dimensional one.
* §4. Theorem KD: on a rigid rational plane with (E) (item 1), the degree of χ gives deg χ
  exponential points on every lattice sheet. It needs no condition at the points of χ̄⁻¹(w*),
  and it finds the points without deciding which of them they tend to. It fails only in the
  frozen tangent case, where the offset has a constant direction tangent at w* to the bad set
  B of χ. Proposition KD₂ treats that case, with Ax's theorem, on polydiscs in coordinates
  adapted to the nearest branch of B. It needs no further condition, so item 1 is empty
  (Corollary KD₄). Corollary KD₃ gives Zariski density there, with a map built on the end of X
  and Ax's theorem. The same proofs work for every n (Corollary KD₅).
* §5: Theorem N4 and what it rests on; the leading count (Corollary KD₁) and Question MP, its
  positivity (the analogue of Gallinaro's Lemma 7.9, true for n = 4 by `POSITIVE_MASS.md`,
  false without reducedness and for n = 5), which Theorem N4 does not need; the next steps, outside
  the hypotheses of Theorem N4.
* §6, numerics: `num/hf_check.py` checks Lemmas TB and HT and Corollary HF₁,
  `num/kd_check.py` Theorem KD and Proposition KD₂ (also under a double cancellation),
  `num/hq2_check.py` the far-field equations of Proposition HQ₂, and `num/hq4_check.py` the
  signs of Proposition HQ₄ that Theorem HR uses.

**The target.** Let X ⊆ ℂ⁴ be an irreducible surface and W ⊆ (ℂ^×)⁴ a free irreducible surface,
with X × W free and rotund. The target is that X × W has infinitely many exponential points. By
the notes this holds unless *every* component of the cone C at infinity is bad (`MISSING.md`
§2.4, `ASSEMBLY_E2.md` §3a). A bad component can be empty (Lemma D2₀, Example HD of
`PRODUCTS_SURFACE.md`), so no argument that treats one component at a time can finish.

Notation is that of `PRODUCTS_SURFACE.md` §2i. F := −Trop(W), with the fan structure of Theorem H,
Γ := F ∩ S³, Ẑ → ℙ(C′) is the normalisation, δ₁ := deg ℙ(C′), Ŝ → Ẑ is the circle bundle, and
F̂(ζ) := Re ζ/|Re ζ|. A is the contact set, P_z := Re(ℂζ) for ζ over z, and c_q is the 1-cycle of
Γ with coefficient W_σ det(σ, q) on σ (step 2 of Corollary H₂). For bivectors,
⟨A, B⟩ := A ∧ B / (e₁ ∧ e₂ ∧ e₃ ∧ e₄), so det(σ, q) = ⟨o_σ, q⟩ for the unit bivector o_σ of σ.

## 1. Assessment

### 1.1 A. Counting

**What is known [lit].**
* For systems of exponential sums on ℂⁿ (finite sums Σ a_λ e^{⟨λ, z⟩}, λ ∈ ℂⁿ), Kazarnovskii
  computes the averaged density of zeros. The density is the mixed Monge–Ampère current of the
  support functions of the Newton polytopes, and its total mass is the *mixed pseudo-volume*.
  * B. Ya. Kazarnovskii, *Newton polyhedra and zeros of systems of exponential sums*, Funct.
    Anal. Appl. 18 (1984).
  * *Action of the complex Monge–Ampère operator on piecewise-linear functions and exponential
    tropical varieties*, Izv. Math. 78:5 (2014) 902–921.
  * *On the action of the complex Monge–Ampère operator on piecewise linear functions*, Funct.
    Anal. Appl. 48:1 (2014) 15–23.
* *On the exponential algebraic geometry* (arXiv:2406.17203) proves that the intersection index
  of n exponential hypersurfaces is the mixed pseudo-volume of their Newton polyhedra (from the
  abstract).
* Gallinaro's Lemma 7.9 (Selecta Math. 29 (2023), paper 49) is the step that matters here. For
  L linear, L × W is rotund iff the stable intersection of the associated polyhedral complexes
  in ℂⁿ is non-empty. Its proof goes through Kazarnovskii's [Kaz14a] Corollary 3.3, Theorem 3.5
  and Proposition 3.1: rotund ⇔ Rado property ⇔ mixed pseudo-volume ≠ 0 ⇔ Monge–Ampère mass
  ≠ 0 ⇔ stable intersection ≠ ∅.
  * The linear equations ⟨λ, z⟩ = 0 of L enter as the exponential sums e^{⟨λ, z⟩} − 1, with
    the segments [0, λ] as their Newton polytopes.
* I know of no counting theorem for exponential sums restricted to a non-linear algebraic
  variety, that is, for f(e^y) on X, or for mixed polynomial–exponential systems.
  * The existence results for such systems use zero estimates or Rouché instead (Brownawell–
    Masser; Mantova–Masser; Aslanyan–Kirby–Mantova, IMRN 2023).
  * Kazarnovskii's own later preprints (arXiv:2510.10301, arXiv:2601.01458) concern exponential
    sums on ℂⁿ.

**Where it breaks.** A polynomial equation Φ(y) = x has zero indicator at the scale of
Kazarnovskii's theory: log|Φ(Rz)|/R → 0. So X enters a count at that scale only through its cone
C. The count of order R² in the ball B_R is then the mass on C of the tropical current of
Trop(W), and each component contributes in its own way.
* *A component that is not a real plane* contributes through its contacts in the relative
  interiors of maximal cones σ. Near Re⁻¹(relint σ) the current is the average over
  θ ∈ ℝ⁴/span σ of [span_ℂ σ + iθ]. A contact on a ruling in span_ℂ σ has θ = 0, so the mass
  comes from the contacts off those rulings, which are the contacts where Theorem E_m applies
  (step 1 of Theorem H).
  * A bad component (item 3) has no such contact, so it contributes 0.
* *A rational real plane* Π_ℂ ⊆ C contributes on iΠ, through its Kronecker sheets: about
  deg χ = deg_Π(F) points near each point of the lattice 2πi(Π ∩ ℤ⁴).
  * This is positive exactly when (E) holds. So the planes of items 2 and 5 contribute 0, and
    those of item 1 do not.
  * Theorem KD and Proposition KD₂ (§4) show that the contribution of an item-1 plane is
    realised (Corollary KD₄).
* *Example.* Let X = {y₁y₂ = 1, y₃y₄ = 1} and W = W₁ × W₂, with W₁ = {(w₁ − 1)(w₂ − 1) = 1} in
  (w₁, w₂) and W₂ the same curve in (w₃, w₄). Then X × W is free and rotund, a product of two
  rotund n = 2 problems.
  * C is the union of the four rational planes {y_a = y_b = 0}, a ∈ {1, 2}, b ∈ {3, 4}, each
    with the constant coincidence value w* = (1, 1), which W omits. Each has deg χ = 1.
  * The roots y_k = 2πik + log(2πik) + o(1) of (e^y − 1)(e^{1/y} − 1) = 1 give ≍ R² exponential
    points in B_R. They are exactly the Kronecker sheets, one per lattice point of each plane.
    So the count of order R² does not vanish here. At each plane the offset (1/y_a, 1/y_b) has a
    moving direction, so Theorem KD applies.
* *Where the leading count does vanish while points exist* (Example CI of `MULT_PLANES.md`).
  Let X = {y₂ = −√2·y₁, y₁³ = y₃² + y₄² + y₃} and W = {w₂ = w₁ + 2, w₄ = w₁ + w₃}.
  * X is a free complete intersection: its top forms y₂ + √2y₁ and y₁³ form a regular sequence,
    so C = Z(y₂ + √2y₁, y₁³) = 3·Π_ℂ with Π = span(e₃, e₄), which is not reduced. W is free,
    schön (a line arrangement complement), and not invariant under any one-dimensional
    subtorus, and X has no rational translation invariance, so X × W is rotund.
  * W is fibred by lines in T_Π-cosets over W′ = {w₂ = w₁ + 2}, so (E) fails and the leading
    count is 0.
  * π(X) is the free line {y₂ = −√2y₁}, and the fibres are the conics
    (y₃ + 1/2)² + y₄² = y₁³ + 1/4. So Proposition D2_B applies: the exponential points are
    Zariski dense.
  * The quotient points are the zeros of e^{−√2y₁} − e^{y₁} − 2, about (1 + √2)T/π with
    |Im y₁| ≤ T. A point with |y| ≤ R has |y₁| ≲ R^{2/3}, and each fibre carries about 0.77·R
    points with |y| ≤ R. So there are ≍ R^{2/3}·R = R^{5/3} = o(R²) exponential points in B_R
    (numerically N(R)/R^{5/3} = 0.50 … 0.53 for R = 100 … 1600, `num/ciex_check.py`).
  * The twisted cubic times a line, X₀ = {y₂ = y₁², y₃ = y₁³}, with the same W, also has
    C = 3·Π_ℂ, (E) failing and ≍ R^{5/3} points, but it is not a complete intersection: its cone
    ideal is (y₁², y₁y₂, y₂² − y₁y₃), with no linear form, so no two forms cut out C.

So rotundity alone does not make the leading count positive: Example CI satisfies every
hypothesis of Theorem N4 except generic reducedness. For linear X the positivity is
Gallinaro's Lemma 7.9. For X with a generically reduced cone it holds for n = 4, not for n = 5
(Question MP, §5). A counting argument would need, besides that positivity, a lower bound for a
count whose leading term can fail to be realised. No such theorem exists for exponential sums
restricted to an algebraic variety. Theorem KD is such a lower bound on one kind of component.

### 1.2 B. Generalising Gallinaro

**How Theorem 8.8 is proved** (checked against arXiv:2203.13767v2, §§6–8).
* Lemma 7.9 and Theorem 7.4 give a cell τ of Trop(W) with Re(L) ∩_st Trop(W) meeting relint τ
  and L × W_τ rotund.
* Lemma 8.4 then gives points of exp(L) near W_τ that tend to O_τ.
* The induction on dim W solves the quotient π_{τ_ℂ}(L) × W_τ/T_τ, which is again free and rotund
  and has a linear first factor. Lemma 8.6, a Rouché argument, lifts from W_τ to W.
* For L defined over ℝ, Theorem 6.16 uses amoebas and Khovanskii's *Fewnomials* instead.

**Where it breaks.** Two things use linearity.
1. *Lemma 7.9.* Rotundity of L × W is translated into positivity of a mixed pseudo-volume because
   L is cut out by exponential sums. For X there is no such translation, by §1.1: rotundity of
   X × W does not imply a non-degenerate contact, and the example of §1.1 has none.
2. *The induction.* It needs the class "linear × variety" to be closed under initial
   degeneration and quotients. For X the initial degeneration at a contact ζ is the affine space
   T_ζC + (next-order constant), which is linear. So after one step one is in Gallinaro's class,
   and that step is exactly what Corollaries FG and GG (`BOUNDARY_EAC.md`) already do. What B
   would add is the choice of a good contact, and that choice is the missing global step itself.

So B reduces to the local charts of the notes and gives nothing global. It is the source of
the [Gal] rows, not of a new argument.

### 1.3 C. Whole-cone topology

**What the notes have.**
* Lemma H gives, on each component C′, the relation δ₁x = Σ_z [b_z] in H₁(S³ ∖ Γ; ℤ), over the
  real points z where (S) fails.
* Corollary H₂ gives a linear function μ(q) = lk(x, c_q) with sμ(p_z) = deg_{P_z}(F).
* Corollary H₆ gives integrality.

**Across components.**
* The relations of different components involve their own classes x_i. Two components share a
  class only if they share a non-real ruling whose great circle misses Γ (Lemma HF₂, §2). The
  components of the complete intersection ℙ(C) meet, but they may meet only at real points or at
  contacts.
* Summing the per-component relations gives Σ_i δ_i x_i = Σ_z [b_z]. When all x_i agree,
  Σ δ_i = d₁d₂ multiplies the common class. This is a consistency condition, not a contradiction:
  each relation holds separately.
* So the literal whole-cone sum gives nothing new.

**What does give something new.** The pairing of the one relation with *all* the cycles c_q at
once, together with the fact that ζ ↦ Re ζ ∧ Im ζ is sesquilinear. This turns positivity of μ
into a sign condition on a Hermitian form over the compact curve ℙ(C′), where holomorphy bites
(§2).

**Where it breaks.** The sign condition is decisive in two cases.
* At a branch at a real point with a real tangent plane and generic Puiseux terms, it makes M
  decomposable (Lemma HT).
* For decomposable M, holomorphy puts C′ in a non-real hyperplane (Corollary HF₁).

It stops at two configurations:
* a component inside such a hyperplane, where the form is non-negative by construction;
* a component all of whose branches at real points are degenerate, where a form of signature
  (2, 2) can be non-negative on the curve.

Both need the local data again (§4).

### 1.4 D. Deformation

**What works.** Isolated zeros of a holomorphic family move continuously and are created or
destroyed only at infinity (multivariable Hurwitz/Rouché). Through free rotund products one can
reach a position where Corollary M2g gives points.

**Where it breaks.** "Infinitely many" is not stable under such a path. The points can all escape
to infinity at the end of the path, and they do so exactly at the degenerate directions.
* The count N_t(R) in a fixed ball satisfies no lower bound uniform in t.
* The only deformation invariants of the count known are the indicator-level densities of §1.1,
  which vanish there.
* Example HD and Lemma D2₀ are this phenomenon: the component carries points for generic
  coincidence data and none at the special value.

So D needs a lower bound for the points that escape along the degenerating directions. That is
the local chart analysis again, along the path, with no global gain. The argument principle on
∂(X ∩ B_R) computes N(R) exactly, as a linking number of exp(∂(X ∩ B_R)) with the closure of W
in a toric variety. But the 3-cycle moves to infinity with R, so it gives no lower bound either.

### 1.5 E. Counterexample-guided

**What is known.** Lemma G4 shows that the D2 planes with r = 2 cannot make up C.

**What generalises.** Its proof generalises to Lemma FP (§3). A free surface is fibred by curves
in cosets of at most two rational planes' tori unless it is T_v-invariant (and then Lemma CYL
gives points). Two such planes force W to be a product of two curves up to isogeny. Items 2 and
5 of the residue, and item 3 at points with s = 2, all force such a fibration. So in an all-bad
C these items use at most two planes (Corollary FP₁).

**What does not.** Item 1 (a constant coincidence value with (E)) forces no fibration. The
natural candidate with all components of item 1 was the example of §1.1 with W not a product:
four rational planes with w* = (1, 1) omitted. Theorem KD (§4) rules it out.
* At each of the four planes the offset (1/y_a, 1/y_b) has a moving direction. So Theorem KD
  gives ≍ R² exponential points at every plane where (E) holds, for any free W.
* By Lemma FP, (E) fails at no more than two of the four planes, unless W is invariant under a
  one-dimensional subtorus, and then Lemma CYL applies.
* So this X gives infinitely many exponential points with every free W. By Corollary KD₄ the
  same holds for offsets of constant direction tangent to the bad set of χ: no plane of item 1
  is bad.

### 1.6 Choice

C, in the form of §2, with Lemma FP from E in §3.
* Every ingredient (Lemma H, Theorem H steps 1–3, Corollary H₂, Lemma L) is [P] in the notes.
* The argument is global on each component.
* It acts on item 3 of the n = 4 residue, the topological item that earlier sessions found the
  most promising, and the one where local lemmas kept exposing new cases (H₅, H₅⁺, H₆).
* A and B are blocked at a precise point (§§1.1–1.2), and D reduces to the local charts.

## 2. The Hermitian form and the far field of a bad component (approach C)

**Setting of this section.** n = 4, W free, and F, Γ, c_q as above. C′ is a component of C
along which C is generically reduced, not real, and in no real hyperplane. *Bad* means, as in
the proof of Theorem H, that neither Theorem E_m (an isolated contact in the relative interior of
a maximal cone, off the special rulings) nor Lemma W₈ (a ray contact) applies.
* Then steps 1–3 of Theorem H hold. They use neither (S) nor the absence of real points.
* So A is a compact finite graph whose cycles are whole fibres, and π(A) is finite.
* Ẑ_ℝ is finite, since C′ is not real, so U := Ẑ ∖ (Ẑ_ℝ ∪ π(A)) is connected and its complement
  is finite.

At each z ∈ Ẑ_ℝ, over a real direction ξ, fix a holomorphic lift ζ_z on a small disc D_z ∋ z,
with ζ_z(z) =: ξ_z ∈ ℝ⁴ and D_z ∖ {z} disjoint from Ẑ_ℝ ∪ π(A). Where (S) holds at z, take the
sign with ξ_z ∉ F. Put b_z := F̂ζ_z(∂D_z). It misses Γ, since the fibres over ∂D_z miss A.

> **Lemma TB (the boundary terms are bivectors through the real point) [P].** For each
> z ∈ Ẑ_ℝ there is u_z ∈ ℝ⁴ with lk(b_z, c_q) = ⟨ξ_z ∧ u_z, q⟩ for every q ∈ ∧²ℝ⁴. Explicitly,
> u_z = |ξ_z|⁻¹ Σ_e n_e W_{σ(e)} v_{σ(e)}, summed over the edges e of Γ at ξ̂_z. Here n_e ∈ ℤ is
> the winding number of b_z around e, σ(e) is the maximal cone containing e, and v_σ ⊥ ξ_z is the
> unit vector with o_σ = ξ̂_z ∧ v_σ. If ξ_z ∉ F, then u_z = 0.

*Proof.*
* **A small ball.** As t → z, F̂ζ_z(t) → ξ̂_z. Shrinking D_z (which does not change [b_z], since
  the fibres over the annulus between two such circles miss A), b_z lies in a small ball B around
  ξ̂_z, in which Γ ∩ B is the union of the arcs of Γ at ξ̂_z (two halves of one arc if ξ_z lies
  in the relative interior of a cone), and is empty if ξ̂_z ∉ Γ.
* **The linking.** b_z bounds a disc Δ ⊆ B, so lk(b_z, c_q) = Δ · c_q = Σ_e (Δ · e) c_q(e), with
  the arcs e oriented away from ξ̂_z. The intersection number n_e := Δ · e does not depend on q.
  * Another disc Δ′ ⊆ B changes every n_e by the same integer, the multiplicity at ξ̂_z of a
    3-chain bounded by Δ − Δ′.
  * That changes u_z by a multiple of Σ_e W_{σ(e)} v_{σ(e)}. This sum is 0 by balancing at the
    ray ξ_z; if ξ_z lies in the relative interior of a cone, the two halves of its arc cancel.
* **The bivector.** c_q(e) = W_σ⟨o_σ, q⟩ for σ = σ(e). Since ξ_z ∈ σ, ξ̂_z ∈ span σ and
  o_σ = ξ̂_z ∧ v_σ. Summing gives the formula. If ξ_z ∉ F, B can be taken disjoint from Γ. ∎

* So each boundary term is a decomposable bivector through its real point. This is the remark in
  `PRODUCTS_SURFACE.md` §2i that a term "vanishes on the planes through ξ", made exact.
* At a point of Corollary H₅⁺(c) (k = 2), n_e = ±1 at the edges on Σ⁻ and 0 elsewhere.
* `num/hf_check.py` (§6.1) computes lk(b_z, c_q) by the Gauss integral and checks this.

> **Proposition HF (the Hermitian form of a bad component) [P].** In the setting of this
> section let M := Σ_{z ∈ Ẑ_ℝ} ξ_z ∧ u_z ∈ ∧²ℝ⁴ and h_M(ζ) := ⟨M, Re ζ ∧ Im ζ⟩ for ζ ∈ ℂ⁴.
> * (a) h_M(ζ) = (i/2)⟨M, ζ ∧ ζ̄⟩ is a Hermitian form, h_M(λζ) = |λ|²h_M(ζ) for λ ∈ ℂ, and h_M
>   vanishes on ℝ⁴.
> * (b) There is ε ∈ {±1} with ε h_M(ζ) = δ₁ |Re ζ ∧ Im ζ| deg_{P_ζ}(F) > 0 for every ζ ≠ 0
>   over U.
> * (c) So ε h_M ≥ 0 on all of C′, and M ≠ 0.

*Proof.*
* **(a)** (a + ib) ∧ (a − ib) = −2i a ∧ b.
* **The relation.** Run steps 2–5 of Lemma H with the discs D_z at the points of Ẑ_ℝ and the
  sections ζ_z. As in the proof of Corollary H₆, the terms of the fibres contained in A vanish,
  and the terms at points with (S) vanish, since b_z then bounds a small disc off Γ. So
  ε₀δ₁x = Σ_z [b_z] in H₁(S³ ∖ Γ; ℤ), for a universal sign ε₀ and x the class of F̂(S_z),
  z ∈ U.
* **Pairing with c_q.** By Lemma TB, ε₀δ₁ lk(x, c_q) = ⟨M, q⟩ for every q.
* **Positivity.** By Lemma L (step 2 of Corollary H₂), s·lk(x, c_{p_z}) = deg_{P_z}(F) for
  z ∈ U, with p_z the unit bivector of P_z oriented as F̂(S_z). Since
  F̂(e^{iθ}ζ) = (cos θ Re ζ − sin θ Im ζ)/|·|, p_z = −Re ζ ∧ Im ζ/|Re ζ ∧ Im ζ|. This gives (b)
  with ε := −ε₀s, and deg_{P_ζ}(F) > 0 by step 3 of Proposition W₆, as P_ζ ∩ F = 0.
* **(c)** U is dense in Ẑ, and h_M is continuous. ∎

* The proposition holds at any number of real points failing (S) and any local type of them. It
  is the relation of Lemma H paired with the six-dimensional space of cycles c_q, combined with
  the positivity of the stable degree.
* It does not use the integrality of Corollary H₆, which pairs the relation with all cycles of
  Γ.

> **Corollary HF₁ (a decomposable boundary bivector) [P].** In the setting of Proposition HF,
> suppose M ∧ M = 0, so M = a ∧ b with E := span(a, b) a real 2-plane. Then there are real
> linear forms α, β with ker α ∩ ker β = E and c ∈ ℂ ∖ ℝ such that C′ lies in the non-real
> hyperplane H := {ζ : β(ζ) = cα(ζ)}. Here α(ζ) := α(Re ζ) + iα(Im ζ). Moreover:
> * (i) H ∩ ℝ⁴ = E, and every real point of C′ lies in E;
> * (ii) at a real point, every branch of C′ with a real tangent plane T has Re T = E;
> * (iii) deg_{P_ζ}(F) = (|M|/δ₁)·w_E(P_ζ) for ζ over U, where w_E(P) := |det(E, P)|.
>
> M is decomposable in particular when at most one z ∈ Ẑ_ℝ has u_z ≠ 0 (for instance if (S) fails
> at exactly one point of Ẑ_ℝ), and when all ξ_z, u_z lie in one real hyperplane.

*Proof.*
1. **The form.** Complete a, b to a basis a, b, c₃, c₄ with ⟨a ∧ b, c₃ ∧ c₄⟩ = 1, and let α, β
   be the coordinate forms of c₃, c₄. Then ⟨a ∧ b, v ∧ w⟩ = α(v)β(w) − α(w)β(v). So
   h_M(ζ) = Im(\overline{α(ζ)} β(ζ)) = |α(ζ)|² Im(β(ζ)/α(ζ)) wherever α(ζ) ≠ 0.
2. **A meromorphic function.** α does not vanish on C′, since ker_ℂ α is a real hyperplane. So
   f := β/α is a meromorphic function on Ẑ, computed with any local holomorphic lift.
3. **f is constant.** Suppose it is not. Then f: Ẑ → ℙ¹ is onto.
   * Only finitely many points of Ẑ have α(ζ) = β(ζ) = 0. Take w with Im w = −ε, off their
     images, and z with f(z) = w. Then α(ζ) ≠ 0 at z, since otherwise f(z) = ∞.
   * So εh_M < 0 at z, against Proposition HF(c).
   * So f ≡ c. If c were real, C′ would lie in the real hyperplane ker_ℂ(β − cα). So c ∉ ℝ.
4. **(i)–(iii).**
   * (i): for v ∈ ℝ⁴, β(v) = cα(v) with α(v), β(v) real forces α(v) = β(v) = 0.
   * (ii): T ⊆ H, since C′ ⊆ H. If T is real, Re T ⊆ H ∩ ℝ⁴ = E, and both are 2-planes.
   * (iii): h_M(ζ) = |M|⟨s_E, Re ζ ∧ Im ζ⟩, with s_E := M/|M|. Proposition HF(b) gives
     deg_{P_ζ}(F) = (|M|/δ₁)|⟨s_E, p_ζ⟩|, and |⟨s_E, p_ζ⟩| = w_E(P_ζ).
5. **The last sentence.** With one term, M = ξ_z ∧ u_z. In ∧²ℝ³ every bivector is decomposable.
   ∎

* On C′ ⊆ H, h_M = Im(c)|α(ζ)|². It vanishes exactly on the rulings of C′ in E_ℂ, which contain
  all the real points.
* The proof uses holomorphy only through the surjectivity of a non-constant meromorphic function
  on a compact Riemann surface. That is where the global information enters: the positivity of
  Proposition HF holds everywhere on ℙ(C′) at once.

> **Lemma HT (the sign of h_M at a real point) [P].** Let M ∈ ∧²ℝ⁴ and ε ∈ {±1}, and let ξ be
> a real direction at which a branch of C′, of multiplicity m ≥ 1, has a real tangent plane T.
> * Take a lift of the branch in Puiseux form: ζ(τ) = ξ + τ^m p + Σ_{j>m} τ^j g_j, with
>   p ∈ Re T ∩ ξ^⊥ and g_j ∈ N ⊗ ℂ, N := (Re T)^⊥. For m = 1 this is the graph form of
>   Corollary H₅.
> * Put φ(v) := ⟨M, ξ ∧ v⟩, extended ℂ-linearly.
>
> If εh_M(ζ(τ)) ≥ 0 for small τ, then:
> * φ(p) = 0, φ(g_j) = 0 for m < j ≤ 2m + 1, and ⟨M, p ∧ g_{m+1}⟩ = 0;
> * if the vectors Re g_j, Im g_j with m < j ≤ 2m + 1 span N, then M ∧ ξ = 0, so M = ξ ∧ m′ for
>   some m′ ∈ ℝ⁴.

*Proof.*
1. **The lift.** A lift of the branch, divided by its ξ-coordinate, is ξ + β(τ) with β valued in
   (ξ^⊥)_ℂ and of order m. T = span_ℂ(ξ, w) for the leading coefficient w of β. As T is real, w
   is a multiple of a real p, and a change of the parameter makes the p-component of β exactly
   τ^m. The rest, γ(τ) := Σ_{j>m} τ^j g_j, is valued in N ⊗ ℂ.
2. **Expansion.** Re ζ ∧ Im ζ = ξ ∧ Im β + p ∧ Im(τ̄^m γ) + Re γ ∧ Im γ, so
   h_M(ζ(τ)) = Im φ(β(τ)) + ⟨M, p ∧ Im(τ̄^m γ)⟩ + ⟨M, Re γ ∧ Im γ⟩.
3. **Orders.** The second term is |τ|^{2m} Im(τψ) + O(|τ|^{2m+2}), with ψ := ⟨M, p ∧ g_{m+1}⟩.
   The third is O(|τ|^{2m+2}). φ(p) is real, as M, ξ and p are. So
   h_M(ζ(τ)) = φ(p) Im(τ^m) + Σ_{m<j≤2m+1} Im(τ^j φ(g_j)) + |τ|^{2m} Im(τψ) + O(|τ|^{2m+2}).
4. **Signs.** On |τ| = r the term of order r^j is a trigonometric polynomial in arg τ with mean
   zero.
   * For m ≤ j ≤ 2m it has the single frequency j. For j = 2m + 1 it has frequencies 2m + 1 and
     1, which differ.
   * A non-zero trigonometric polynomial with mean zero takes negative values, so the first
     non-zero one would give εh_M < 0 for small r.
   * Hence, order by order, φ(p) = 0, φ(g_j) = 0 for m < j ≤ 2m + 1, and ψ = 0.
5. **Spanning.** φ vanishes on ξ (as ξ ∧ ξ = 0), on p and, under the hypothesis, on N. So φ = 0
   on ℝ⁴, that is, M ∧ ξ ∧ v = 0 for every v. Then M ∧ ξ = 0, and M = ξ ∧ m′. ∎

* For a smooth branch (m = 1) the hypothesis of the second bullet fails only if Re g₂, Im g₂,
  Re g₃ and Im g₃ all lie on one line of N. It holds at every point of Corollary H₅⁺(c) (k = 2
  with (Im g₂)^⊥ ≠ 0), and at ±p in H₅⁺(b) for k ≥ 4 ((Re g₃)^⊥ ≠ 0), since Re g₂ = h ≠ 0 there.
* For a cusp (m = 2) it asks that the terms of orders 3, 4 and 5 span N.
* The lemma is local, branch by branch. It does not need (S) to fail at ξ, so it applies at
  every real point of a bad component, crossings included.

> **Theorem HQ (a bad component with a generic real point lies in a non-real hyperplane) [P].**
> Let n = 4, W free, and C′ a component of C along which C is generically reduced, not real and
> in no real hyperplane. Suppose that at some real point ξ a branch of C′, of multiplicity m,
> has a real tangent plane T, and that its Puiseux terms Re g_j, Im g_j, m < j ≤ 2m + 1, span N
> (notation of Lemma HT). Let E := Re T. If C′ is bad, then:
> * (a) the boundary bivector of Proposition HF is M = λ ξ ∧ p, λ ≠ 0: a multiple of the
>   Plücker vector of E;
> * (b) C′ lies in a non-real hyperplane H with H ∩ ℝ⁴ = E;
> * (c) every real point of C′ lies in E, and every branch at a real point with a real tangent
>   plane is tangent to E_ℂ;
> * (d) deg_{P_ζ}(F) = (|λ|/δ₁) w_E(P_ζ) for ζ over U;
> * (e) for every branch at a real point with a real tangent plane, all its Puiseux terms g_j lie
>   on the non-real line H ∩ (N ⊗ ℂ). So Re g_j and Im g_j are independent whenever g_j ≠ 0. For
>   a smooth branch, the first non-real order k is the first j ≥ 2 with g_j ≠ 0, and
>   h = Re g_k ≠ 0.

*Proof.*
* By Proposition HF, εh_M ≥ 0 on C′ and M ≠ 0. By Lemma HT at ξ, M = ξ ∧ m, which is
  decomposable.
* Corollary HF₁ gives H with H ∩ ℝ⁴ = span(ξ, m), and (i)–(iii) there. By (ii) at ξ,
  span(ξ, m) = Re T = E. So M = λξ ∧ p, with λ ≠ 0 since M ≠ 0. This gives (a)–(d).
* (e): the lift ζ(τ) lies in C′ ⊆ H, which is linear, so its Taylor coefficients g_j lie in H.
  They also lie in N ⊗ ℂ.
  * H ∩ (N ⊗ ℂ) is a complex line. It is not real: a real vector in it lies in H ∩ ℝ⁴ = E, and
    E ∩ N = 0.
  * A non-zero γn on a non-real line ℂn has Re(γn), Im(γn) independent. ∎

* **What it says for item 3 of the n = 4 residue** (`MISSING.md` §2.4). There, every real point
  of a bad component has a real tangent plane (Corollary H₂, Lemma LIN). One branch at a real
  point with generic Puiseux terms, smooth or not, is enough to force (a)–(e): the component
  lies in a non-real hyperplane whose real trace E contains all its real points and all their
  tangent planes. This is what the circle bundle gives on its own. Theorem HR below goes
  further by another route, the far field and balancing: a bad component has no real point at
  all, whatever its Puiseux terms.
* With Gallinaro's theorem, (c) and Corollary GG₀ give s ≥ 1 at every smooth real point. So E
  lies in a rational hyperplane, and is rational (s = 2) unless every real point is on a
  degenerate line of Lemma NC(b) (Corollary RP₀). If E is rational, W is fibred by curves in
  T_E-cosets (the remark after Corollary H₂).
* Points of Corollary H₅⁺(c) are exactly the generic points of Lemma HT. So the configurations
  that Corollary H₆ could not decide, sums of meridians at k = 2 points, are all of shape (b),
  and Theorem HR excludes them.

> **Lemma HF₂ (components that share a ruling) [P].** Let C′, C″ be bad components as in
> Proposition HF that share a ruling ℓ = ℂζ₀ which is not real and whose great circle S(Re ℓ)
> misses Γ. Then M′/δ′ = M″/δ″, with δ′, δ″ the degrees of ℙ(C′), ℙ(C″), and the sign
> conventions of Proposition HF taken with the same ε₀ and s.

*Proof.* The fibre over ℓ lies in both circle bundles, with the complex orientation of ℓ, and
it is over U′ and over U″ by the hypotheses on ℓ. So x′ = [F̂(S_ℓ)] = x″. Then
ε₀δ′ lk(x′, c_q) = ⟨M′, q⟩ and ε₀δ″ lk(x″, c_q) = ⟨M″, q⟩ for all q. ∎

* So, for the components of the complete intersection C that are linked through such rulings,
  M_i/δ_i is one bivector. If one of them satisfies Theorem HQ with a plane E, every bivector M_j
  is a multiple of s_E. This is the only cross-component information that the circle bundles
  give: summing the relations over components adds nothing else (§1.3).

**The far field at a real point.** Theorem HQ uses the circle bundle globally. Its conclusion (e)
is local: the normal Puiseux terms of a real branch are not real. Seen from the tangent plane E,
the real planes Re(ℂζ) of the rulings near the real point are graphs over E that tilt in many
directions. The slices of Trop(W) parallel to E are balanced graphs, and a sign change of the
tilt along a suitable arc produces a contact.

> **Proposition HQ₂ (contacts from the slices parallel to a real tangent plane) [P].** Let
> n = 4, W free and not invariant under a one-dimensional subtorus. Let C′ be a component of C
> along which C is generically reduced, not real and in no real hyperplane. Let ξ be a real point
> of C′ and take a branch of C′ at ξ with a real tangent plane T, in the form of Lemma HT:
> ζ(τ) = ξ + τ^m p + γ(τ), γ(τ) = Σ_{j>m} τ^j g_j valued in N ⊗ ℂ, with E := Re T = span(ξ, p)
> and N := E^⊥. Let k be the least j with g_j ≠ 0. Suppose that span σ ∩ E ≠ 0 for every
> maximal cone σ of Trop(W) (otherwise Corollary H₂ gives points). For v ∈ N ∖ 0 put
> T_v := {x ∈ E : (x, v) ∈ Trop(W)}, and write x = x_ξ ξ + x_p p for x ∈ E.
> * (a) T_v is a finite graph, balanced at each vertex with positive weights. If it is not a
>   union of lines parallel to ξ, it has unbounded edges u + ℝ₊r with r_p > 0 and with r_p < 0.
>   The set V of such v is contained in no line of N. If E is rational, V ⊇ π(Trop W) ∖ 0, and
>   for v ∈ π(Trop W) ∖ 0 and every linear form ℓ ≠ 0 on E, T_v has an unbounded edge with
>   ℓ(r) > 0. Here π: ℝ⁴ → N is the projection along E.
> * (b) Let v ∈ N ∖ 0, take a basis (v, w) of N and write γ = γ_v v + γ_w w. Let u + ℝ₊r be an
>   unbounded edge of T_v, and put A_w := Im((r_p − r_ξτ̄^m)γ_w(τ)) and
>   A_v := Im((r_p − r_ξτ̄^m)γ_v(τ)). Near 0, {A_w = 0} ∖ {0} is a finite union of real-analytic
>   half-branches h_j, tangent at 0 to rays θ = θ_j. If, for some j, sin mθ_j ≠ 0 and
>   A_v/Im τ^m > 0 on h_j near 0, then X × W has infinitely many exponential points, by
>   Theorem E_m (step 1 of Theorem H).
> * (c) Let v ∈ V, and let bτ^{k_w} and b_vτ^{k_v} be the leading terms of γ_w and γ_v (neither
>   is ≡ 0). If some θ_* has Im(be^{ik_wθ_*}) = 0, sin mθ_* ≠ 0 and Im(b_ve^{ik_vθ_*}) ≠ 0, then
>   (b) applies.
> * (d) If Re g_k and Im g_k are linearly independent, (c) applies to every v ∈ V.
> * (e) If g_k = cn with c ∈ ℂ and n ∈ N real, let λ be a linear form on N with kernel ℝn, and
>   let c′τ^{k′} be the leading term of λ(γ). If some θ_* has Im(ce^{ikθ_*}) = 0, sin mθ_* ≠ 0
>   and Im(c′e^{ik′θ_*}) ≠ 0, then (c) applies to every v ∈ V ∖ ℝn, and this set is not empty.
> * (f) Suppose γ lies on the complexification of a real-analytic curve κ ⊂ N through 0. Let
>   T₀κ = ℝw, take v ∉ ℝw, and write κ = {sw + F(s)v} with F real, F = f_l s^l + O(s^{l+1}),
>   f_l ≠ 0 and l ≥ 2. Let θ_j be a zero of Im(be^{ik_wθ}) with sin mθ_j ≠ 0, and ε_j the sign
>   of the real number be^{ik_wθ_j}. Then (b) applies to every unbounded edge of T_v with
>   r_p ≠ 0 and r_ξ f_l ε_j^l < 0.

*Proof.* There is such a k, since otherwise the branch lies in T and C′ = T. Write ℝ⁴ = E ⊕ N
and π: ℝ⁴ → N for the projection along E, and use the fan structure of Theorem H. Since every
span σ meets E, π(σ) is 0, a ray or a line for every cone σ.
1. **(a), the graph.** The pieces σ ∩ π⁻¹(v) of T_v are segments or half-lines with directions
   in span σ ∩ E. Their endpoints are the points r ∩ π⁻¹(v) for rays r of Trop(W) off E, and two
   pieces meet at most at such a point, since two cones meet in a face.
   * At the vertex on a ray r, the edges are the pieces of the cones σ′ ∋ r, with edge vectors
     d_{σ′} := n_{σ′/r} − μ_{σ′} r. Here n_{σ′/r} ∈ σ′ is a lattice normal and μ_{σ′} is chosen
     with π(d_{σ′}) = 0, which is possible as π(σ′) is at most a line through π(r) ≠ 0.
     Balancing of Trop(W) at r gives Σ W_{σ′} n_{σ′/r} ∈ ℝr, so Σ W_{σ′} d_{σ′} ∈ ℝr ∩ E = 0.
2. **(a), the edges.** Let G be a non-empty finite graph in a plane, balanced at each vertex with
   positive weights, and ℓ a linear form.
   * At a vertex maximising ℓ, either ℓ vanishes on every edge, or some edge has ℓ > 0. Such an
     edge does not end at a vertex, so it is unbounded.
   * In the first case all vertices on the line {ℓ = max} carry only edges along it. Each such
     vertex has edges in both directions, so these edges cover the whole line, and they share no
     vertex with the rest of G, which is again balanced. Removing them and repeating shows: *if
     no unbounded edge has ℓ > 0, G is a union of lines on which ℓ is constant.*
   * Apply this with ℓ = ±x_p. If T_v is not a union of lines parallel to ξ, it has unbounded
     edges with r_p > 0 and with r_p < 0.
   * Suppose V ⊆ ℝn for a line ℝn of N. A maximal cone σ ⊄ E ⊕ ℝn has π(σ) ⊄ ℝn, so T_v is a
     union of lines parallel to ξ for v ∈ π(σ) ∖ 0, and the piece σ ∩ π⁻¹(v) gives ξ ∈ span σ.
     So every maximal cone has ξ in its span or lies in the hyperplane E ⊕ ℝn. Lemma LIN then
     makes W invariant under a one-dimensional torus, against the hypothesis.
   * *E rational.* Then W is fibred by curves in T_E-cosets over a curve B (the remark after
     Corollary H₂), and π(Trop W) = Trop(B). For v ∈ Trop(B) ∖ 0 take p″ ∈ B over the field of
     Puiseux series with valuation v; p″ is off the finitely many special points of B, which
     have valuation 0. The tropical curve of the fibre W_{p″} lies in T_v. If T_v were a union
     of lines parallel to some d, this curve, which is balanced with rational edges, would have
     all its edges parallel to d. Its Newton polygon would be a segment, so W_{p″} would be a
     union of T_d-cosets. The set of points of B with such a fibre is constructible and contains
     p″, so it contains a dense open subset, and W would be T_d-invariant. The claim on ℓ is
     the statement in italics above.
3. **(b), the planes of the rulings.** Neither γ_v nor γ_w is ≡ 0: otherwise the branch, and so
   C′, would lie in the real hyperplane E ⊕ ℝw or E ⊕ ℝv. Let bτ^{k_w} and b_vτ^{k_v} be their
   leading terms, so k_v, k_w ≥ k > m. For Im τ^m ≠ 0, P_τ := Re(ℂζ(τ)) is the graph of the
   real-linear map L_τ: E → N with L_τ(x) = Im((x_p − x_ξτ̄^m)γ(τ))/Im τ^m. Indeed ω with
   Re ω = x_ξ and Re(ωτ^m) = x_p has Im ω = (x_ξ Re τ^m − x_p)/Im τ^m, and then Re(ωγ(τ)) is
   the stated value.
   * For t ≥ t₀, (u + tr, v) ∈ relint σ for one maximal cone σ: the half-line misses 0, so it
     meets each boundary ray of σ at most once.
   * We need τ and t with L_τ(u + tr) = v, that is B + tA = (Im τ^m)v with
     A := Im((r_p − r_ξτ̄^m)γ) and B := Im((u_p − u_ξτ̄^m)γ). In the basis (v, w), A has the
     coordinates A_v, A_w of the statement, and B has B_v = O(ρ^{k_v}) and B_w = O(ρ^{k_w}),
     where ρ := |τ|.
4. **(b), the half-branches.** Put q := k_w and κ := k_w if r_p ≠ 0, and q := k_w + m and
   κ := k_w − m if r_p = 0. Then A_w(ρe^{iθ}) = ρ^q(c Im(be^{iκθ}) + ρR(ρ, θ)), with c := r_p,
   respectively c := −r_ξ, and R real-analytic, since A_w is a convergent power series in Re τ
   and Im τ with no terms of degree below q. The 2κ zeros θ_j of Im(be^{iκθ}) are simple. By the
   implicit function theorem, near each of them {A_w = 0} is a real-analytic curve
   θ = θ_j(ρ), there are no other zeros for small ρ, and ∂_θA_w ≍ ρ^q there. Put
   h_j := {ρe^{iθ_j(ρ)} : 0 < ρ < ρ₀}. Similarly ∂_θA_v = O(ρ^{q−k_w+k_v}).
5. **(b), the contact.** Fix j as in (b). Along h_j, a(ρ) := A_v(ρe^{iθ_j(ρ)}) is real-analytic
   and not ≡ 0, so a(ρ) ≍ ρ^e for some e, and e ≥ q − k_w + k_v > m + q − k_w, since
   A_v = O(ρ^{q−k_w+k_v}).
   * Put G := (Im τ^m − B_v)A_w + B_wA_v and τ = ρe^{i(θ_j(ρ)+δ)}. Since Im τ^m − B_v ≍ ρ^m,
     G = ±ρ^{m+q}δ(c₁ + o(1)) + O(ρ^{k_w}|a(ρ)|) + O(ρ^{k_v+q}|δ|), with c₁ ≠ 0.
   * So G changes sign between δ = ±δ_ρ, δ_ρ := Kρ^{k_w−m−q}|a(ρ)|, for a large constant K.
     Here δ_ρ ≍ ρ^{e−(m+q−k_w)} → 0. Let τ_ρ be a zero of G with |δ| < δ_ρ.
   * At τ_ρ, A_v = a(ρ) + O(ρ^{q−k_w+k_v}δ_ρ) = a(ρ)(1 + O(ρ^{k_v−m})), so A_v has the sign of
     Im τ_ρ^m. Put t_ρ := (Im τ_ρ^m − B_v)/A_v. Then t_ρ > 0, and t_ρ ≍ ρ^{m−e} → ∞, as e > m.
   * B_v + t_ρA_v = Im τ_ρ^m, and B_w + t_ρA_w = G(τ_ρ)/A_v = 0. So L_{τ_ρ}(u + t_ρ r) = v, that
     is (u + t_ρ r, v) = Re(ω_ρζ(τ_ρ)) for some ω_ρ ∈ ℂ, and it lies in relint σ for ρ small.
   * The rulings ℂζ(τ_ρ) are distinct for distinct ρ. All but finitely many are off the special
     rulings and off span_ℂσ, as C′ is not a plane. C′ lies in no real hyperplane, so step 1 of
     Theorem H, applied to −ω_ρζ(τ_ρ) ∈ C′, gives Theorem E_m.
6. **(c).** By (a), T_v has an unbounded edge with sign r_p = sign(sin mθ_* · Im(b_ve^{ik_vθ_*})).
   Then θ_* is one of the θ_j of step 4, and on h_j, A_v = ρ^{k_v}(r_p Im(b_ve^{ik_vθ_*}) + o(1))
   has the sign of sin mθ_*, that is of Im τ^m.
7. **(d).** V is not empty by (a). For v ∈ V and any w, write g_k = β_v v + β_w w. Then β_w ≠ 0,
   β_v ≠ 0 and β_v/β_w ∉ ℝ, since g_k is not a complex multiple of a real vector. So
   k_v = k_w = k, b = β_w and b_v = β_v. At the 2k zeros θ_j of Im(β_we^{ikθ}) in [0, 2π),
   Im(β_ve^{ikθ_j}) = ±|β_v| sin arg(β_v/β_w) ≠ 0, and since 2k > 2m, sin mθ_j ≠ 0 for one of
   them.
8. **(e).** V ∖ ℝn is not empty by (a). For v ∈ V ∖ ℝn take w := n. Then γ_w has leading term
   cτ^k, and γ_v = λ(γ)/λ(v) has leading term (c′/λ(v))τ^{k′}, with λ(v) real. So the condition
   of (c) is the one stated.
9. **(f).** Here γ_w =: z and γ_v = F(z). On h_j (for the given edge), write z = x + iy and
   r_p − r_ξτ̄^m = α + iβ, with α → r_p ≠ 0 and β = r_ξ Im τ^m. Then A_w = 0 says that
   (α + iβ)z =: R₀ is real, so y = −βx/α and R₀ = x(α² + β²)/α.
   * A_v = Im(R₀F(z)/z) = R₀ Im(z̄F(z))/|z|², and Im(z̄F(z)) = yD(x, y) with D real-analytic,
     D(x, y) = H(x) + O(y²x^{l−2}) and H(x) := xF′(x) − F(x) = (l − 1)f_l x^l(1 + O(x)).
   * Substituting, A_v = −βD(x, y) = −r_ξ Im(τ^m) D(x, y), exactly. Since |y| = O(ρ^m|x|),
     D(x, y) = H(x)(1 + o(1)), and x has the sign ε_j on h_j. So A_v/Im τ^m has the sign of
     −r_ξ f_l ε_j^l, which is positive. ∎

* The proposition is local at one branch. It uses no hypothesis on the other real points or on
  (S). Its global input is the family of slices T_v: what Trop(W) looks like from E. Step 2 needs
  all of them, through Lemma LIN, and uses balancing to supply edges of both signs.
* (b) is an all-orders criterion: it asks only for the sign of A_v along the exact arcs. (c)–(e)
  read it at leading order, where the sign is decided by r_p. (f) is the opposite extreme, the
  case left by (e) at all orders: A_v vanishes at leading order on every arc, and the sign is
  decided by r_ξ and by xF′ − F, which vanishes only for F linear, that is for κ a line.
* With E rational, (a) makes (c) and (f) usable at every v ∈ π(Trop W) ∖ 0. In (f), T_v then
  has an unbounded edge with r_ξ f_l ε_j^l < 0, so (f) fails only if every such edge is parallel
  to ξ. Proposition HQ₄ and Theorem HR settle all these cases at once, by varying the slice
  at a fixed edge direction instead of the edge at a fixed slice.
* (c) applies to v ∈ V ∩ ℝn as well. In (e) that gives a second condition: with w ∉ ℝn, the
  roles of the two coordinates are exchanged, and θ_* is a zero of Im(c′e^{ik′θ}) at which
  Im(ce^{ikθ}) ≠ 0.
* `num/hq2_check.py` (§6.3) solves the equations of steps 3–5 at 60 or 80 digits in the cases
  (c)–(f), for a cusp, and for an edge parallel to ξ.

**The far field when the first normal term is real.** By Proposition HQ₂(d) only branches with
g_k = cn remain. Then the second normal coordinate divided by the first is a holomorphic function
ψ vanishing at 0, and on each arc the sign in HQ₂(b) is the sign of Im ψ times signs that are
known. The slice v enters only through the sign of its coordinate transverse to n.

> **Proposition HQ₄ (the far field when the first normal term is real) [P].** In the setting of
> Proposition HQ₂, let g_k = cn with c ∈ ℂ^× and n ∈ N real. Take n′ ∈ N with (n, n′) a basis
> and write γ = γ₁n + γ₂n′. Then γ₂ ≢ 0, as C′ lies in no real hyperplane; let k′ > k be its
> order. So ψ := γ₂/γ₁ = ψ_dτ^d + O(τ^{d+1}), with d := k′ − k and ψ_d ≠ 0, is holomorphic at 0.
> * For a zero θ_j of Im(ce^{ikθ}), let h_j⁰ be the half-branch of {Im γ₁ = 0} tangent to θ_j,
>   and ε_j the sign of ce^{ikθ_j}. Call θ_j *usable* if sin mθ_j ≠ 0. For usable θ_j and
>   r ∈ E put
>   Λ_j(r, ρ) := r_p Im ψ − (d/k) r_ξ ρ^m sin(mθ_j) Re ψ, at the point of h_j⁰ of modulus ρ.
>   Then Λ_j(r, ρ) = ρ^{e_j}(ℓ_j(r) + O(ρ)) for some e_j ≤ m + d and a linear form ℓ_j ≠ 0
>   on E.
> * For a zero θ′ of Im(ce^{i(k−m)θ}), let h′ be the half-branch of {Im(τ̄^mγ₁) = 0} tangent
>   to θ′. Call θ′ usable if sin mθ′ ≠ 0, and let Z′ ∈ {0, ±1} be the sign of
>   Im(τ̄^mγ₂)/Im(τ^m) on h′ near 0.
>
> Let v = an + a′n′ with a′ ≠ 0, put α := a/a′ and w := n, and let u + ℝ₊r be an unbounded edge
> of T_v.
> * (a) Then γ_v = γ₂/a′ and γ_w = γ₁ − αγ₂, and on {A_w = 0}
>   A_v = R Im ψ/(a′|1 − αψ|²), where R := (r_p − r_ξτ̄^m)γ_w is real.
>   If Im ψ ≡ 0 on a half-branch of {A_w = 0} tangent to a θ with sin mθ ≠ 0, then
>   r ∈ Re(ℂζ(τ)) for every τ on it, and X × W has infinitely many exponential points, by
>   Theorem E_m or Lemma W₈.
> * (b) *The slice enters through sign a′ only.* Let θ_* be a usable θ_j if r_p ≠ 0, a usable θ′
>   if r_p = 0, and h the half-branch of {A_w = 0} tangent to θ_*. Either Im ψ ≡ 0 on h, for
>   every such v, and (a) applies; or there is κ(r, θ_*) ∈ {±1}, not depending on v, such that
>   A_v/Im τ^m has the sign of a′κ(r, θ_*) on h near 0.
> * (c) If r_p ≠ 0 and ℓ_j(r) ≠ 0, then κ(r, θ_j) is the sign of ε_j sin(mθ_j) ℓ_j(r).
>   Moreover ℓ_j(ξ) = 0 if and only if Im ψ vanishes to an order less than m + d on h_j⁰.
> * (d) If r = r_ξξ, the alternative (a) of (b) is Z′ = 0, and otherwise
>   κ(r, θ′) = −sign(r_ξ Z′).

*Proof.* Usable θ_j exist, as in step 7 of Proposition HQ₂: the 2k zeros θ_j are spaced by
π/k < π/m.
1. **(a).** From n′ = (v − an)/a′, γ = (γ₂/a′)v + (γ₁ − αγ₂)n. Where A_w = 0 and τ ≠ 0, R is
   real and γ_w ≠ 0, so A_v = Im(Rγ_v/γ_w) = R Im φ with φ := ψ/(a′(1 − αψ)). Here
   Im(ψ(1 − αψ̄)) = Im ψ, so Im φ = Im ψ/(a′|1 − αψ|²).
   * If Im ψ ≡ 0 on such a half-branch h, then A_v = A_w = 0 there, that is
     Im((r_p − r_ξτ̄^m)γ(τ)) = 0. For Im τ^m ≠ 0 this says r ∈ Re(ℂζ(τ)). Indeed, with
     ω = r_ξ − iy and y := (r_p − r_ξ Re τ^m)/Im τ^m, Re(ωζ) = r_ξ Re ζ + y Im ζ has ξ- and
     p-components r_ξ and r_p. Its N-component is
     (r_ξ Im τ^m Re γ + (r_p − r_ξ Re τ^m) Im γ)/Im τ^m = Im((r_p − r_ξτ̄^m)γ)/Im τ^m.
   * So −ω_τζ(τ), τ ∈ h, are infinitely many non-real points of C′ on distinct rulings, with
     real part −r. Here r ∈ Trop(W), as the limit of (u + tr, v)/t, so r spans a ray of the fan
     or lies in the relative interior of a maximal cone σ. In the first case step 2 of Theorem H
     gives Lemma W₈, since C′ lies in no real hyperplane. In the second, all but finitely many
     of these points are off the special rulings and off span_ℂσ, and step 1 of Theorem H gives
     Theorem E_m.
2. **Two arcs with the same sign of Im ψ.** Let μ := r_p − r_ξτ̄^m. Both Im(μγ₁) and
   Im(μγ₁(1 − αψ)) have leading term ρ^q Im(c″e^{iκθ}) for some c″ ≠ 0, as in step 4 of
   Proposition HQ₂ (κ = k if r_p ≠ 0, κ = k − m if r_p = 0). So for small ρ each vanishes at
   exactly one point of the circle |τ| = ρ near θ_*, at angles θ₀(ρ) and θ_α(ρ); the second is
   that of h. *Claim:* Im ψ(ρe^{iθ₀}) = (1 + O(ρ^d)) Im ψ(ρe^{iθ_α}).
   * Near these points μγ₁ ≠ 0. Put Θ := arg(μγ₁). Then ∂_θΘ = κ + O(ρ), since arg γ₁ has
     θ-derivative k + O(ρ), and arg μ has θ-derivative O(ρ^m) if r_p ≠ 0 and −m if r_p = 0.
   * Im(ψ^j) is Im ψ times a polynomial in Re ψ and Im ψ. So arg(1 − αψ) = Im log(1 − αψ) =
     −g Im ψ, with g = α + O(|ψ|) real-analytic.
   * So Θ(θ_α) − g Im ψ(θ_α) = Θ(θ₀), both being the same multiple of π. By the mean value
     theorem θ_α − θ₀ = g Im ψ(θ_α)/∂_θΘ, at some intermediate angle, and
     Im ψ(θ_α) − Im ψ(θ₀) = (θ_α − θ₀) Re(τψ′), at another. Since Re(τψ′) = O(ρ^d), the claim
     follows.
3. **(b).** By (a), A_v/Im τ^m has on h the sign of sign(R) sign(Im ψ) sign(a′) sign(Im τ^m).
   * R is real on h, and R = r_pcτ^k(1 + o(1)) if r_p ≠ 0, R = −r_ξτ̄^mcτ^k(1 + o(1)) if
     r_p = 0. So its sign is sign(r_p)ε_j, resp. −sign(r_ξ)ε′ with ε′ the sign of
     ce^{i(k−m)θ′}. Im τ^m has the sign of sin mθ_*. Neither depends on v.
   * By step 2, Im ψ on h has the sign of Im ψ(ρe^{iθ₀(ρ)}), which does not depend on v either.
     This is a real-analytic function of ρ, so it vanishes identically or has one sign χ for
     small ρ > 0. In the first case Im ψ ≡ 0 on h for every v, and (a) applies. In the second,
     κ(r, θ_*) := sign(R) χ sign(sin mθ_*) does.
4. **(c).** Let s := r_ξ/r_p, so θ₀(ρ) =: θ_s(ρ) is the zero of Im((1 − sτ̄^m)γ₁) near θ_j, and
   θ_0 (s = 0) is that of h_j⁰.
   * arg(1 − sτ̄^m) = s Im τ^m + O(ρ^{2m}), and θ_s, θ_0 = θ_j + O(ρ). As in step 2,
     θ_s − θ_0 = −(s/k) ρ^m sin(mθ_j) + O(ρ^{m+1}).
   * Re(τψ′) = d Re ψ + O(ρ^{d+1}) at θ_0, and ∂²_θ Im ψ = O(ρ^d). So, by Taylor's formula,
     r_p Im ψ(ρe^{iθ_s}) = Λ_j(r, ρ) + O(ρ^{m+d+1}) = ρ^{e_j}(ℓ_j(r) + o(1)). If ℓ_j(r) ≠ 0,
     this gives χ = sign(ℓ_j(r)/r_p), and κ(r, θ_j) = sign(ε_j sin(mθ_j) ℓ_j(r)).
   * Here Im ψ and Re ψ, restricted to h_j⁰, are real-analytic in ρ. The second is
     ρ^d(Re(ψ_de^{idθ_j}) + O(ρ)), the first ρ^d(Im(ψ_de^{idθ_j}) + O(ρ)). If Im ψ has order
     e < m + d on h_j⁰, then e_j = e and ℓ_j is a non-zero multiple of r_p, so ℓ_j(ξ) = 0.
     Otherwise ψ_de^{idθ_j} is real and non-zero, e_j = m + d, and
     ℓ_j(ξ) = −(d/k) sin(mθ_j) ψ_de^{idθ_j} ≠ 0. So ℓ_j ≠ 0, as stated.
5. **(d).** Here θ₀(ρ) is the angle of h′. On h′, t := τ̄^mγ₁ is real of sign ε′, and
   ψ = τ̄^mγ₂/t, so Im ψ = Im(τ̄^mγ₂)/t. So Im ψ ≡ 0 on h′ if and only if Z′ = 0, and
   otherwise χ = ε′ sign(Im(τ̄^mγ₂)). With step 3,
   κ(r, θ′) = (−sign(r_ξ)ε′)(ε′ sign(Im(τ̄^mγ₂))) sign(sin mθ′) = −sign(r_ξ Z′). ∎

* (b) is what the global argument below uses. (c) and (d) identify κ from the leading terms:
  along each arc the criterion of HQ₂(b) is linear in the edge direction, so no cancellation of
  higher degree occurs. Proposition HQ₂(e) is the case where Im ψ has order d on h_j⁰ (then
  ℓ_j(ξ) = 0), and HQ₂(f) the case Im ψ ≡ 0 there.
* For a fixed slice v the edges that give a contact at θ_j fill the open half-plane
  {a′ε_j sin(mθ_j) ℓ_j > 0}. A single slice need not have an edge there. What forces one is
  balancing in the other direction: at the ray r, over the slices.
* `num/hq4_check.py` (§6.4) checks (b)–(d): over five slices v, with a′ of both signs,
  sign(a′) sign(A_v/Im τ^m) is the predicted κ.

**The stars at the rays of E.** An unbounded edge u + ℝ₊r of a slice T_v lies in a maximal cone
σ ∋ r. Fixing r and letting v vary, the slices that have an edge along r are the directions of
the cones at r, projected to N. Balancing at r makes them sit on both sides of every line
through 0 that does not contain them all, and by Proposition HQ₄(b) the sign of the criterion is
reversed from one side of ℝn to the other.

> **Theorem HR (a bad component has no real point) [P].** Let n = 4, X × W free and rotund,
> and C′ a component of C along which C is generically reduced, which is not real and lies in
> no real hyperplane. If C′ has a real point, X × W has infinitely many exponential points, by
> Theorem E_m, Lemma W₈ or Lemma CYL.
>
> So, with Theorem H, every such component gives exponential points: item 3 of the n = 4
> residue (`MISSING.md` §2.4) is empty.

*Proof.* If W is invariant under a one-dimensional subtorus, Lemma CYL gives the points. Assume
not, suppose that C′ is bad, and let ξ be a real point of C′.
1. **The setting.** Take a branch of C′ at ξ. If its tangent plane T is not real, Corollary H₂
   gives points: its exceptional case makes W invariant under T_ξ (Lemma LIN). So T is real, and
   by Corollary H₂ again span σ ∩ E ≠ 0 for every maximal cone σ, E := Re T. This is the
   setting of Proposition HQ₂, and by its part (d) g_k = cn with n ∈ N real. Use the notation of
   Proposition HQ₄.
2. **Stars.** For r ∈ E ∖ 0 let S_r be the set of v ∈ N ∖ 0 such that T_v has an unbounded
   edge in the direction r. *If S_r ⊄ ℝn, then S_r contains v and v′ with a′_v > 0 > a′_{v′}.*
   * An unbounded edge of T_v along r lies in σ ∩ π⁻¹(v) for a maximal cone σ ⊄ E, and r ∈ σ
     as the limit of (u + tr, v)/t. Conversely, if σ ∋ r is a maximal cone not in E, then
     span σ ∩ E = ℝr, and for v ≠ 0 in π(σ), σ ∩ π⁻¹(v) is a half-line along r. So S_r is the
     union of the sets π(σ) ∖ 0 over the maximal cones σ ∋ r not in E.
   * If r lies in the relative interior of such a σ, then σ is the only one, π(σ) is a line,
     and S_r = π(σ) ∖ 0 contains ±v₀ with v₀ ∉ ℝn.
   * Otherwise r spans a ray of the fan, and π(σ) = ℝ₊π(n_σ) for the lattice normal n_σ of σ
     at r. Balancing at r gives Σ_σ W_σ n_σ ∈ ℝr, so, projecting to N along E,
     Σ_σ W_σ π(n_σ) = 0, the cones in E contributing 0. As S_r ⊄ ℝn, some π(n_σ) has a′ ≠ 0,
     so the coordinate a′ takes both signs on them.
3. **No star off ℝn.** Let r_p ≠ 0 and S_r ⊄ ℝn, and take a usable θ_j. By Proposition
   HQ₄(b), either (a) of HQ₄ applies, at some v ∈ S_r ∖ ℝn, or one of the slices v, v′ of step 2
   has a′κ(r, θ_j) > 0, and Proposition HQ₂(b) applies to it and its edge along r. Both give
   points. So S_r ⊆ ℝn for every r ∈ E with r_p ≠ 0.
4. **Conclusion.** For v ∈ N ∖ ℝn, every unbounded edge of T_v is therefore parallel to ξ. By
   Proposition HQ₂(a), T_v is a union of lines parallel to ξ. So V ⊆ ℝn, against HQ₂(a), whose
   proof uses Lemma LIN and that W is not invariant under a one-dimensional subtorus.
5. **The last sentence.** Without real points (S) holds, and Theorem H applies. ∎

* **What it uses.** The far field at one real point (Propositions HQ₂ and HQ₄(b)), Corollary
  H₂, Lemma LIN and Lemma CYL. It uses neither (S) nor the Hermitian form of Proposition HF,
  and no condition on the Puiseux terms: HQ₂(d) treats a first normal term that is not a
  multiple of a real vector, HQ₄(b) one that is. Its global input is the balancing of
  Trop(W) twice: in the slices T_v, through Proposition HQ₂(a) and Lemma LIN, and at the rays
  r ⊆ E, through the stars S_r.
* So Theorem HQ, the leading-term analysis of HQ₂(c)–(f) and HQ₄(c)–(d), and Corollaries
  H₅–H₆ of `PRODUCTS_SURFACE.md` are not needed for item 3. They describe the arcs and the
  boundary loops in more detail.
* `num/hq4_check.py` shows the mechanism: at a fixed arc and edge, the slices with a′ > 0 and
  a′ < 0 have opposite signs, and the contact is solved at the slices with the positive one.

## 3. Fibration planes (approach E)

Several items of the residue force W to be fibred by curves in cosets of a 2-dimensional
torus T_R. A free surface admits few such fibrations. This generalises the proof of Lemma G4.

> **Lemma FP (a surface has at most two fibration planes) [P].** Let W ⊆ (ℂ^×)⁴ be a free
> irreducible surface that is not invariant under any one-dimensional subtorus. Let 𝓡(W) be the
> set of rational 2-planes R ⊆ ℝ⁴ such that W is fibred by curves in cosets of T_R, that is, the
> closure B_R of the image of W in (ℂ^×)⁴/T_R is a curve. Then |𝓡(W)| ≤ 2.
> * If 𝓡(W) = {R₁, R₂}, then R₁ ∩ R₂ = 0, the map ψ: (ℂ^×)⁴ → (ℂ^×)⁴/T_{R₁} × (ℂ^×)⁴/T_{R₂} is
>   an isogeny, and W is a component of ψ⁻¹(B_{R₁} × B_{R₂}), with B_{R₁}, B_{R₂} free curves.
>   So W is a product of two free curves up to isogeny.

*Proof.*
1. **The fibre lines.** For R ∈ 𝓡(W) and generic p ∈ W, put ℓ_R(p) := dlog T_pW ∩ R_ℂ. It
   contains the dlog-tangent of the fibre through p, so it is not 0. It is not 2-dimensional
   either: dlog T_pW ⊆ R_ℂ for generic p would make every character s^m with m ⊥ R constant on
   W, so W would lie in a coset of T_R. So ℓ_R(p) is a line.
2. **Two planes meeting in a line.** Let R₁ ∩ R₂ = ℝv, with v rational.
   * If ℓ_{R₁}(p) = ℓ_{R₂}(p) for generic p, this line lies in ℂv. Then the fibres of
     W → B_{R₁} are curves whose dlog-tangent is ℂv everywhere, that is, cosets of T_v. So W is
     T_v-invariant, which is excluded.
   * Otherwise dlog T_pW = ℓ_{R₁}(p) + ℓ_{R₂}(p) ⊆ (R₁ + R₂)_ℂ for generic p. As in step 1, W then
     lies in a coset of the 3-dimensional torus T_{R₁+R₂}, against freeness.
3. **Two transverse planes.** Let R₁ ∩ R₂ = 0. Then R₁ ⊕ R₂ = ℝ⁴ and ψ is a surjective
   homomorphism with finite kernel T_{R₁} ∩ T_{R₂}.
   * ψ(W) ⊆ B₁ × B₂, with B_i := B_{R_i}. As ψ is finite, ψ(W) is 2-dimensional, so its closure
     is the irreducible surface B₁ × B₂. Hence W is a component of ψ⁻¹(B₁ × B₂).
   * If B₁ lay in a coset of a proper subtorus, so would W. So the B_i are free.
4. **No third plane.** Let R₁, R₂, R₃ ∈ 𝓡(W) be distinct. By step 2 any two are transverse.
   * Then dlog T_pW = ℓ₁(p) ⊕ ℓ₂(p), with ℓ_i := ℓ_{R_i}.
   * dψ₂ maps (R₁)_ℂ isomorphically onto the Lie algebra of (ℂ^×)⁴/T_{R₂}, and ℓ₁(p) onto the
     dlog-tangent of B₂ at ψ₂(p). So ℓ₁(p) depends only on ψ₂(p), and likewise ℓ₂(p) only on
     ψ₁(p). By step 3, (ψ₁(p), ψ₂(p)) runs over a dense subset of B₁ × B₂.
   * As R₃ meets R₁ and R₂ in 0, (R₃)_ℂ is the graph of a linear isomorphism
     φ: (R₁)_ℂ → (R₂)_ℂ. ℓ₃(p) ≠ 0 means φ(ℓ₁(p)) = ℓ₂(p).
   * Both sides then depend on independent points of B₂ and B₁, so both are constant. A curve
     with constant dlog-tangent lies in a coset of a one-dimensional subtorus, against step 3. ∎

> **Corollary FP₁ (the planes forced by the residue, n = 4) [P].** Let n = 4, X × W free and
> rotund, and W free. If W is invariant under a one-dimensional subtorus T_v, Lemma CYL gives
> infinitely many exponential points. Otherwise every plane in the following list lies in
> 𝓡(W), so the list has at most two members:
> * (a) every rational plane R such that R_ℂ is a component of C at which (E) fails on an open
>   set of real points: items 2 and 5 of `MISSING.md` §2.4, and the D2 planes with r = 2;
> * (b) every rational plane Re T_ξ, for a real point ξ of a non-real component, smooth on C,
>   with T_ξ real and span σ ∩ Re T_ξ ≠ 0 for every maximal cone σ of Trop(W). These are the
>   points with s = 2 of item 3.
>
> If the list has two members R₁, R₂, then R₁ ⊕ R₂ = ℝ⁴ and W is a product of two free curves
> up to isogeny. In every case all the real points of type (b), on all components of C, lie in
> at most two rational planes.

*Proof.*
* (a) Lemma D2 gives a rational R′ ⊆ R with W fibred by curves in T_{R′}-cosets. A curve in a
  coset of a one-dimensional torus is the coset, so r = 1 would make W T_{R′}-invariant. So
  R′ = R.
* (b) The projection along Re T_ξ maps every cone to a ray, a line or 0. So the closure of the
  image of W has a tropicalisation of dimension at most one, and is a curve (Bieri–Groves; a
  point would put W in a coset of T_{Re T_ξ}), as in the remark after Corollary H₂.
* The rest is Lemma FP, and ξ ∈ Re T_ξ. ∎

* For (a) this is Lemma G4's first two cases. Lemma G4's degree argument then excludes C being
  the union of the planes of (a).
* By Theorem HR a non-real component in no real hyperplane with a real point gives points, so
  list (b) matters only for non-real components that lie in a real hyperplane.

## 4. The degree of the coincidence character (item 1)

Item 1 of the residue is a rational real plane Π with (E) whose coincidence value is constant.
The charts of `PRODUCTS_SURFACE.md` §4b treat it one point of the fibre χ̄⁻¹(w*) at a time
(Corollary GG, Theorem BC₂, Proposition BC₂ᵢ), and each needs a condition at its point: étale,
a moving leading direction, a transversality. This section replaces them by one argument over
the whole fibre. It uses only that χ̄ is proper of degree deg χ ≥ 1, and it finds the points
without deciding which point of χ̄⁻¹(w*) they tend to.

**Setting.** n = 4 and W ⊆ (ℂ^×)⁴ is a free surface. Π ⊆ ℝ⁴ is a rational 2-plane and Π_ℂ is a
component of C along which C is generically reduced.
* *Coordinates.* Change coordinates by GL₄(ℤ), which respects exp, freeness and rotundity, so
  that e₁, e₂ span Π ∩ ℤ⁴. Write y = (u, v) and s = (s′, s″), with u, s′ the first two
  coordinates. Then χ := s″: W → (ℂ^×)² is the coincidence character of `PRODUCTS_SURFACE.md`
  §4b, with q₁, q₂ = e₃*, e₄*.
* *(E)* says that χ is dominant. Put d := deg χ ≥ 1, the number of points of W in a generic
  coset of T_Π.
* *The end.* Let Θ ⊆ ℙ(Π_ℂ) be a compact set that avoids the finitely many points where ℙ(C) is
  singular or not reduced. Put U_Θ := {u : [u] ∈ Θ, |u| > R₀}.
  * For R₀ large, X contains the graph of a holomorphic map z: U_Θ → ℂ², that is, the points
    (u, z(u)).
  * Moreover z = Σ_{m≥0} z_m, with z_m homogeneous of degree −m. So z(u) − z₀(u) = O(|u|⁻¹) and
    Dz(u) = O(|u|⁻¹).
  * This holds because the closure of X in ℙ⁴ meets the hyperplane at infinity in a scheme that
    is reduced and smooth at the points of Θ. So the closure of X is smooth there, and the
    projection to the u-plane, compactified to ℙ², is a local isomorphism there.
* *The rigid case* is the case where z₀ is constant (item 1). Then w* := e^{z₀} is the
  coincidence value.
  * z − z₀ ≢ 0: otherwise X contains an open subset of the affine plane v = z₀, so it equals
    that plane, and X is not free.
  * Let j ≥ 1 be least with z_j ≢ 0. We call z_j the *offset*. Then
    z(u) − z₀ = z_j(u) + O(|u|^{−j−1}) and, by Cauchy's estimates on discs of radius ≍ |u|,
    Dz(u) = O(|u|^{−j−1}).
* *The bad set.* Let W̄ ⊇ W be a projective compactification on which χ extends to a morphism
  χ̄: W̄ → (ℙ¹)², for instance the closure of the graph of χ.
  * χ̄ is proper and dominant, hence surjective, and generically finite of degree d.
  * Let B ⊆ (ℂ^×)² be the set of w such that χ̄⁻¹(w) is not d points of W at each of which W is
    smooth and χ is étale. B is the union of χ̄(W̄ ∖ W), χ̄(Sing W), the image of the
    ramification of χ, and the finitely many values with infinite fibre, so it is a proper
    Zariski-closed set.
  * Over (ℂ^×)² ∖ B, χ is a d-sheeted covering map.
* *The tangent cone.* Let Λ ⊆ ℂ² be the tangent cone at 0 of the germ of {t : w*e^t ∈ B}. It is
  empty if w* ∉ B, and otherwise a finite union of complex lines, or {0}.

> **Theorem KD (Kronecker sheets from the degree of χ) [P].** In this setting, in the rigid
> case, suppose that for some real ξ ∈ Π with [ξ] ∈ Θ the offset satisfies z_j(ξ) ≠ 0 and
> z_j(ξ) ∉ Λ. Then there are an open cone K ⊆ Π around ξ and k₀ with the following
> property. For every k ∈ ℤ² ∩ K with |k| ≥ k₀, X × W has d exponential points y = (u, z(u)),
> one in each sheet of χ over a ball about w*e^{z(2πik) − z₀}, with u = 2πik + O(log|k|).
> * Each exponential point arises from at most 9 pairs (k, sheet). So the number of exponential
>   points with |y| ≤ R is at least c·d·R² for some c > 0, and these points tend to infinity.
> * If Θ contains a real arc, the hypothesis fails at all its real points only in the **frozen
>   tangent case**: z_j = νφ for a constant vector ν ∈ Λ ∖ 0 and a scalar function φ.

*Proof.* Norms are max norms. "Log" is the principal branch, and C₁, C₂, … are constants
independent of k.
1. **Targets.**
   * Since z_j(iξ) = i^{−j}z_j(ξ) and Λ is a union of complex lines, z_j(iξ) ∉ Λ.
   * Choose a closed cone K ∋ ξ in Π, with [η] ∈ Θ for η ∈ K, and δ > 0, such that z_j(iη) lies
     outside the conic neighbourhood Λ_δ := {t : dist(t, Λ) < δ|t|} for η ∈ K ∖ 0.
   * For k ∈ K ∩ ℤ² put t_k := z(2πik) − z₀ = z_j(2πik) + O(|k|^{−j−1}). By homogeneity t_k lies
     outside Λ_{δ/2}, and |t_k| ≍ |k|^{−j}, for |k| large.
2. **Distance to B.** Let G be the germ of {t : w*e^t ∈ B} at 0.
   * Every sequence g_n ∈ G ∖ 0 tending to 0 has its limit directions g_n/|g_n| in Λ.
   * So there are c, ρ > 0 with dist(t, G) ≥ c|t| for |t| < ρ and t ∉ Λ_{δ/2}. Otherwise there
     would be t_n → 0 outside Λ_{δ/2} and g_n ∈ G with |t_n − g_n| = o(|t_n|), and the
     directions of g_n would accumulate outside Λ.
   * Hence r_k := dist(t_k, G) ≥ C₁|k|^{−j}. (If w* ∉ B, then r_k is bounded below.)
3. **Sheets.** Let D_k be the ball of radius r_k/2 about t_k.
   * For |k| large, t ↦ w*e^t is injective on D_k and its image misses B.
   * So χ⁻¹(w*e^{D_k}) is a disjoint union of d open sets Ω_{k,1}, …, Ω_{k,d} ⊆ W. Let
     σ_{k,l}: D_k → Ω_{k,l} be the biholomorphism with χ(σ_{k,l}(t)) = w*e^t.
4. **Size of s′ on the sheets.**
   * Embed W̄ in ℙᴺ × (ℙ¹)² through the closure of W in ℙ⁴, with s_i = x_i/x₀. Put
     g_i := |x_i|²/‖x‖². Then W̄ ∖ W = ⋃_i {g_i = 0}, since W is closed in (ℂ^×)⁴.
   * χ̄ is Lipschitz on the compact W̄, and χ̄(W̄ ∖ W) meets the torus only inside B. So
     dist(s, W̄ ∖ W) ≥ C₂r_k for s ∈ Ω_{k,l}.
   * The Łojasiewicz inequality for the semialgebraic g_i on the compact W̄ gives
     g_i(s) ≥ C₃ r_k^N. Hence |log|s_i|| ≤ C₄ log|k| on Ω_{k,l}.
   * Let λ_{k,l} := Log s′ ∘ σ_{k,l}, continued from its principal value at t_k over the ball
     D_k. Its real part log|s′| is at most C₄ log|k| in absolute value. By the Borel–Carathéodory
     inequality, applied to each component,
     |λ_{k,l} − λ_{k,l}(t_k)| ≤ C₅ log|k| on the ball of radius r_k/4. By Cauchy's estimate,
     |Dλ_{k,l}| ≤ C₆ log|k|/r_k on the ball of radius r_k/8.
5. **The fixed point.** Let D″_k be the closed ball of radius r_k/(log|k|)² about t_k.
   * On D″_k, λ_{k,l} differs from λ_{k,l}(t_k) by at most 2C₆/log|k|. So |Im λ_{k,l}| < 3π/2
     there, and |λ_{k,l}| ≤ C₇ log|k|.
   * Put Φ(t) := z(2πik + λ_{k,l}(t)) − z₀ for t ∈ D″_k. The point 2πik + λ_{k,l}(t) lies in U_Θ.
   * |Φ(t) − t_k| ≤ sup|Dz|·|λ_{k,l}(t)| ≤ C₈|k|^{−j−1}log|k|. This is less than the radius
     r_k/(log|k|)² of D″_k for |k| large, since r_k ≥ C₁|k|^{−j}.
   * So Φ maps the closed ball D″_k continuously into itself, and Brouwer's theorem gives a fixed
     point t*.
   * Put s := σ_{k,l}(t*) ∈ W and u := 2πik + λ_{k,l}(t*). Then e^u = s′ and
     e^{z(u)} = w*e^{Φ(t*)} = w*e^{t*} = χ(s) = s″. So y := (u, z(u)) lies in X and e^y = s ∈ W.
6. **Counting.**
   * For fixed k the d points s are distinct, since the sheets are disjoint.
   * An exponential point y determines k̂ := (u − Log s′)/2πi ∈ ℤ². By step 5,
     |Im λ_{k,l}(t*) − Im Log s′| < 5π/2 componentwise, so k − k̂ ∈ {−1, 0, 1}².
   * Given k, the sheet l is determined by s. So y arises from at most 9 pairs (k, l).
   * The lattice points of K with |k| ≤ R/7 number ≍ R², and their points have |y| ≤ R for R
     large.
7. **The last sentence.**
   * If [z_j] is not constant on ℙ(Π_ℂ), it is non-constant on every real arc of Θ, by the
     identity theorem.
   * The real points where z_j vanishes or [z_j] is one of the finitely many lines of Λ are then
     isolated, so some real ξ ∈ Θ satisfies the hypothesis.
   * If [z_j] ≡ [ν] is constant, the hypothesis holds at every ξ unless ν ∈ Λ. ∎

* **What it replaces.** In the rigid case, at a plane with (E), it needs no condition at any
  point of χ̄⁻¹(w*), and it does not need W schön.
  * The étale condition of Theorem BC₂(a) is not needed.
  * The leading-direction conditions of Theorem BC₂(b) and Proposition BC₂ᵢ are not needed.
  * The coincidence value may be omitted or attained.
  * The only condition is on the direction of the offset at w*.
* **The frozen tangent case.** Proposition KD₂ removes the condition on the direction of the
  offset, with polydiscs adapted to the bad set of χ. So on a rigid plane with (E) no condition
  is left (Corollary KD₄).
* **The non-rigid case.** If z₀ is not constant and e^{z₀(ξ)} ∉ B for some real ξ ∈ Θ, the same
  proof applies with t_k := z(2πik) − z₀(ξ), and r_k is bounded below. This is Corollary GG at
  s = 2 again.
* **The leading count.** The theorem realises, on the cone K, the count of order R² that the
  plane carries: deg χ = deg_Π(F) points per lattice point (§1.1).
* **Example and check** (`num/kd_check.py`, §6.2). X is a product of hyperbolas, as in
  `num/bc2i_check.py`, and Π = span(e₂, e₄).
  * W = {w₁ = e^a(1 + w₂²), w₃ = e^c w₄(1 + w₂)}, so χ = (w₁, w₃) has degree 2.
  * w* = (e^a, e^c) is omitted. Its only preimage is the boundary point P = {w₂ = 0, w₄ = 1}.
  * At P, f = log(χ/w*) ≈ (w₂², w₄ − 1 + w₂) is not étale. So Theorem BC₂(a) does not apply at
    the only point of the fibre, and no earlier chart covers this plane.
  * Here Λ = {t₁ = 0}, and the offset z₁(u) = (ε₁/u₁, ε₂/u₂) is never on it. Theorem KD predicts
    two points on every sheet, and Newton's method finds exactly two on each.

**The frozen tangent case.** Here the targets t_k approach 0 along ν, tangentially to B. A ball
about t_k that misses B is then too small for step 5. A polydisc is not, if it is taken in
coordinates adapted to the branch of B nearest to t_k. Along the branch the error of step 5 is
the derivative of the offset times log|k|, that is |k|^{−j−1} log|k|. Across it the error is
the derivative of the distance to the branch times log|k|, which is that distance times
O(log|k|/|k|). The fully degenerate case, where the targets lie on B, does not occur for free
X, by Ax's theorem.

> **Proposition KD₂ (the frozen tangent case) [P].** In the setting of Theorem KD, in the rigid
> case, let X be free and the offset frozen: z_j = νφ with ν ∈ Λ ∖ 0. Then the conclusion of
> Theorem KD holds, with polydiscs in place of the balls. There are an open cone K ⊆ Π around
> a real ξ ∈ Θ and k₀ with the following property. For every k ∈ ℤ² ∩ K with |k| ≥ k₀, X × W
> has d exponential points y = (u, z(u)), one in each sheet of χ over w*e^{Q_k} for a
> neighbourhood Q_k of t_k := z(2πik) − z₀, with u = 2πik + O(log|k|). Each exponential point
> arises from at most 9 pairs (k, sheet).
> * *Notation.* Write t = aν + bμ in linear coordinates, and A(u) := a(z(u) − z₀), so that
>   A = φ + O(|u|^{−j−1}). Each branch of G tangent to ν is {b = g(a)}, for a Puiseux series g
>   of order > 1 or g ≡ 0. Over a sector of the a-plane these branches are the graphs of
>   finitely many holomorphic determinations g₁, …, g_N.
> * The *vertical distances* D_l(u) := b(z(u) − z₀) − g_l(A(u)) are holomorphic where A(u)
>   lies in that sector, and none is identically 0. Let e_l be the order of D_l: its leading
>   term is homogeneous of degree −e_l.

*Proof.* As for Theorem KD, with these changes. C₁, C₂, … are constants independent of k.
1. **D_l ≢ 0.**
   * Otherwise z(u) − z₀ ∈ G for u in an open set, so e^{z(u)} ∈ B̄ there. By analytic
     continuation this holds on U_Θ, which is connected for Θ connected.
   * Let Z be the Zariski closure of the projection of X to the v-plane. U_Θ gives an open
     subset of X, so z has generic rank dim Z there.
   * If dim Z = 2, z(U_Θ) has interior and does not lie in a curve.
   * If dim Z = 1, exp maps an open subset of Z into the curve B̄, hence all of Z, by analytic
     continuation. Then Ax's theorem (Ax–Lindemann; Ax 1971) shows that the smallest rational
     affine subspace c + L_ℂ containing Z has exp(c + L_ℂ) ⊆ B̄, so dim L ≤ 1.
   * In both remaining cases X lies in the rational affine hyperplane {v ∈ c + L_ℂ} (or in an
     affine plane), against freeness.
2. **Sizes.** A homogeneous holomorphic function that vanishes at the points 2πiη for η in an
   open set of real directions vanishes identically, because iℝ² is totally real in ℂ².
   * Choose a real ξ ∈ Θ at which φ and the leading terms of all D_l are non-zero.
   * Choose the closed cone K about ξ so narrow that they stay non-zero on K ∖ 0, and the
     values a_k := A(2πik) lie in the sector of the g_l.
   * Then, for k ∈ K and |k| large, |a_k| ≍ |k|^{−j} and |D_l(2πik)| ≍ |k|^{−e_l}.
   * By Cauchy's estimates on balls of radius ≍ |k|, |∇A| ≤ C₁|k|^{−j−1} and
     |∇D_l| ≤ C₁|k|^{−e_l−1} on the ball of radius |k|/C₁ about 2πik.
   * The branches of G not tangent to ν, and the point 0, are at distance ≍ |k|^{−j} from t_k,
     as in step 2 of Theorem KD.
3. **The adapted polydisc.** Fix k, and let i be an index with |D_i(2πik)| = min_l |D_l(2πik)|.
   * Put δ := b − g_i(a), a holomorphic coordinate on {|a − a_k| < |a_k|/2}, and
     δ_k := D_i(2πik), the δ-coordinate of t_k. For c > 0 small let Q_k be the polydisc
     |a − a_k| < c|a_k|, |δ − δ_k| < c|δ_k| in the coordinates (a, δ).
   * Q_k misses the branch {δ = 0} of G, as |δ| ≥ (1 − c)|δ_k| on it.
   * It misses the other branches tangent to ν. For l ≠ i, g_i − g_l is βa^{m′}(1 + O(|a|^{1/p}))
     with β ≠ 0. So on Q_k, (g_i − g_l)(a) differs from (g_i − g_l)(a_k) = D_l(2πik) − δ_k by at
     most C₂c|D_l(2πik) − δ_k| ≤ 2C₂c|D_l(2πik)|, the last because |δ_k| ≤ |D_l(2πik)|. Hence
     |b − g_l(a)| = |δ + (g_i − g_l)(a)| ≥ (1 − c − 2C₂c)|D_l(2πik)| ≥ |δ_k|/2.
   * Its diameter is O(c|k|^{−j}), so for c small it misses the other branches and 0.
   * So dist(Q_k, G) ≥ C₃|k|^{−E}, with E := max(j, e₁, …, e_N). Steps 3 and 4 of Theorem KD
     apply to Q_k in place of the ball, since Q_k is simply connected and t ↦ w*e^t is injective
     on it. They give d sheets σ_{k,l}, and λ_{k,l} := Log s′ ∘ σ_{k,l} with
     |λ_{k,l} − λ_{k,l}(t_k)| ≤ C₄ log|k|, |∂_aλ_{k,l}| ≤ C₄ log|k|/(c|a_k|) and
     |∂_δλ_{k,l}| ≤ C₄ log|k|/(c|δ_k|) on the polydisc of a quarter of the radii, by
     Borel–Carathéodory and Cauchy in each of the variables a, δ.
4. **The fixed point.**
   * Let P_k be the closed polydisc of radii c|a_k|/(log|k|)² and c|δ_k|/(log|k|)² about t_k in
     the coordinates (a, δ). On it λ_{k,l} varies by O(1/log|k|), so |λ_{k,l}| ≤ C₅ log|k|.
   * Put Φ(t) := z(2πik + λ_{k,l}(t)) − z₀ for t ∈ P_k, as in Theorem KD. Since
     δ = b − g_i(a), the coordinates of Φ(t) are A(2πik + λ_{k,l}(t)) and D_i(2πik + λ_{k,l}(t)).
   * By step 2, |A(2πik + λ) − a_k| ≤ C₆|k|^{−j−1} log|k|. This is less than c|a_k|/(log|k|)².
   * Also |D_i(2πik + λ) − δ_k| ≤ C₆|k|^{−e_i−1} log|k|. This is less than c|δ_k|/(log|k|)²,
     because |δ_k| ≍ |k|^{−e_i}.
   * So Φ maps P_k into itself, and Brouwer's theorem gives a fixed point. Steps 5 and 6 of
     Theorem KD conclude as before. ∎

* **Why linear coordinates do not suffice.** Let j′ be the order of b(z − z₀). In the
  coordinates (a, b) the error of step 5 across ν is |k|^{−j′−1} log|k|. The distance of t_k to
  a branch {b = g(a)} of order m is |k|^{−e}. If the leading terms of b(z − z₀) and of
  g(A) cancel, and so does the next order (j′ = jm and e ≥ j′ + 1), the error is the larger
  of the two. In the coordinates (a, δ) the error across the branch is the derivative of D
  itself, so no cancellation matters.
* **What it replaces.** On a rigid rational plane with (E), Theorem KD and Proposition KD₂ need
  no condition at the points of χ̄⁻¹(w*) and none on the offset (Corollary KD₄). Corollary GG,
  Theorem BC₂ and Proposition BC₂ᵢ are not needed there.
* **Example and check** (`num/kd_check.py`, Parts 4 and 5).
  * Part 4. X = {(y₁ − a)(y₂ − b)² = ε₁, (y₃ − c)(y₄ + τy₂ − d) = ε₂}, with the W of the
    example above. The offset is z₁ = (0, ε₂/(u₂ + τu₁)). Its direction is [0 : 1], which lies
    on Λ = {t₁ = 0}, so Theorem KD does not apply. The branch {t₁ = 0} is a line, and e = 2.
    Newton's method finds exactly two points per sheet, 544 on 272 sheets.
  * Part 5, a double cancellation. W₅ = {w₁ = e^a(1 + w₂ + κ(w₄ − 1)²), w₃ = e^c w₄(1 + w₂)},
    with deg χ = 3. X₅ is the graph y₃ = c + ε₂/(y₄ − d),
    y₁ = a + κ(y₃ − c)² + κ(y₃ − c)³ + ε₁/(y₂ − b)⁴ over (y₂, y₄), a free complete
    intersection. The boundary curve {w₂ = 0} gives the branch Γ = {t₁ = g(t₂)} of G, with
    g(t) = log(1 + κ(e^t − 1)²) = κt² + κt³ + O(t⁴). So j = 1, j′ = jm = 2 and e = 4.
  * Newton's method finds exactly three points per sheet, 816 on 272 sheets. On the sheet
    through the boundary point (w₂, w₄) = (0, 1), w₂ ≈ D(2πik) ≍ |k|⁻⁴. This is far below the
    error |k|⁻³ log|k| of linear coordinates.

> **Corollary KD₄ (rigid rational planes are good) [P].** Let n = 4, X free and W free, and let
> Π_ℂ be a component of C along which C is generically reduced, with Π a rational plane. Suppose
> (E) holds at Π and the coincidence value is constant on Π (the rigid case, item 1 of
> `MISSING.md` §2.4). Then there is c > 0 such that X × W has at least cR² exponential points
> y with |y| ≤ R, for all large R.

*Proof.* Take for Θ a connected compact neighbourhood in ℙ(Π_ℂ) of a real arc, avoiding the
finitely many points where ℙ(C) is singular or not reduced. If the offset is not frozen,
Theorem KD applies at a real point of Θ, by its last sentence. If it is frozen, Proposition
KD₂ applies. In both cases the count of step 6 of Theorem KD gives the bound. ∎

* So item 1 of the n = 4 residue is empty for free X. With Corollary RP₂ for a moving
  coincidence value, every rational plane with (E) along which C is generically reduced gives
  exponential points (for any irreducible X; Corollary RP₂ is applied through the linkage of
  `NONCI_N4.md`, Theorem KD and Corollary KD₄ to X itself; for every free W by Proposition RPS
  of `NONSCHON_N4.md`).

**Density.** Route A needs Zariski-dense exponential points. On a rigid plane they follow from
the points of Theorem KD and Proposition KD₂, once these are written as the integer values of
one holomorphic map. The map is built on the end of X rather than on W, so no inverse of the
offset is needed, and Ax's theorem uses the rank of the offset map, whatever it is.

> **Corollary KD₃ (density on a rational plane with (E)) [P].** In the setting of Theorem KD,
> let X be free, and suppose that the case is rigid, or that e^{z₀(ξ)} ∉ B for some real
> ξ ∈ Θ. Then the exponential points of X × W are Zariski dense in X × W.

*Proof.* In the rigid case put w* := e^{z₀} and t(u) := z(u) − z₀. Otherwise fix such a ξ, put
w* := e^{z₀(ξ)} and t(u) := z(u) − z₀(ξ), and use, in place of Theorem KD, the fixed points of
its remark on the non-rigid case, for a cone K so narrow that e^{z₀(η)} ∉ B for η ∈ K; there
r_k is bounded below. Let r be the generic rank of t. Then r ≥ 1, since a constant z would put
an open subset of X, hence X, in an affine plane.
1. **A simply connected end.** Take ξ, K and k₀ as in Theorem KD, or as in Proposition KD₂ if
   the offset is frozen. Fix η₀ ∈ ℝ² ∖ ℝξ, and for ε > 0 small and R large put
   U₀ := {2πiλ(ξ + wη₀) : λ, w ∈ ℂ, |arg λ| < ε, |λ| > R, |w| < ε}.
   * U₀ is the biholomorphic image of a product of two simply connected sets, so it is simply
     connected. It contains 2πik for k in an open cone K′ ⊆ K around ξ with |k| large, together
     with the ball of radius ε|k|/C about 2πik.
   * w*e^{t(U₀)} misses B. In the non-rigid case z(u) = z₀([u]) + O(|u|^{−1}), and [u] stays
     near [ξ] for ε small. In the rigid case t(U₀) misses G: without frozen offset,
     t(u) = z_j(u) + O(|u|^{−j−1}) stays at an angle ≥ c > 0 from Λ; with frozen offset every
     D_l is non-zero on U₀, since its leading term is non-zero at 2πiξ and homogeneous, and the
     other branches of G, and 0, are avoided as in step 2 of Proposition KD₂.
   * So u ↦ w*e^{t(u)} maps U₀ into (ℂ^×)² ∖ B, over which χ is a d-sheeted covering. As U₀ is
     simply connected, there are holomorphic σ₁, …, σ_d: U₀ → W with χ(σ_l(u)) = w*e^{t(u)}.
     Fix a branch L_l of Log s′ ∘ σ_l on U₀.
2. **The map.** Put 𝔪_l(u) := (u − L_l(u))/2πi. For u ∈ U₀, y(u) := (u, z(u)) lies in X, and
   e^{z(u)} = w*e^{t(u)} = χ(σ_l(u)), the second component of σ_l(u). So y(u) is an exponential
   point with e^{y(u)} = σ_l(u) exactly when 𝔪_l(u) ∈ ℤ².
   * 𝔪_l is definable in ℝ_{an,exp}. z has a semialgebraic graph over the semialgebraic set U₀,
     exp is applied to the bounded t(u), and the graph of σ_l is a connected component of a
     definable set. Im L_l is bounded on U₀. A definable map from a definable connected and
     simply connected set to S¹, here s′/|s′|, has a bounded lift. Along the curves of a
     definable family its winding is bounded by the number of monotone pieces, which is
     uniformly bounded, and finitely many cells of a cell decomposition cover U₀.
   * |Re L_l| = |log|s′|| = O(log|u|), by the Łojasiewicz bound of step 4 of Theorem KD. So
     |𝔪_l(u)| ≤ C₁|u| on U₀.
3. **Many integer values.** For k ∈ K′ ∩ ℤ² with |k| ≥ k₀, the d exponential points of Theorem
   KD (or of Proposition KD₂) have u = 2πik + O(log|k|) ∈ U₀. Each lies on some sheet σ_l,
   since σ₁(u), …, σ_d(u) are all the points of χ⁻¹(w*e^{t(u)}).
   * Choose l so that ≳ T² of them, with |k| ≤ T, lie on σ_l. Each exponential point arises
     from at most 9 pairs (k, sheet).
   * Near such a point L_l differs from λ_{k,l′} ∘ t by a constant. So |DL_l| = O(log|k|/|k|),
     by the derivative bounds of step 4 of Theorem KD (in the non-rigid case with r_k bounded
     below), or of step 3 of Proposition KD₂ with
     |∂A| = O(|k|^{−j−1}) and |∂D_i| = O(|k|^{−e_i−1}). So D𝔪_l = (I − DL_l)/2πi is invertible,
     and the point is isolated in its fibre of 𝔪_l.
   * By o-minimality the fibres of 𝔪_l have at most N₀ isolated points each. So the set M of
     values of 𝔪_l at these points has #(M ∩ [−C₁T, C₁T]²) ≳ T².
4. **Counting.** Let G ∈ ℂ[y, s^{±1}] vanish at all exponential points, and put
   Ψ(u) := G(y(u), σ_l(u)), holomorphic and definable on U₀. As in step 2 of Lemma PL of
   `PRODUCTS_SURFACE.md`, if Ψ ≢ 0 then A := 𝔪_l(Ψ⁻¹(0)) ∩ ℝ² is definable of dimension ≤ 1, so
   #(A ∩ ℤ² ∩ [−T, T]²) = O(T). But A ⊇ M, against step 3. So Ψ ≡ 0.
5. **Ax.** Take an open U₁ ⊆ U₀ on which t has constant rank r and connected fibres, and put
   𝒮 := {(y(u), σ_l(u)) : u ∈ U₁}. Then G vanishes on 𝒮, and it is enough that 𝒮 is Zariski
   dense in X × W, which has dimension 4.
   * f := v − z₀ is a pair of polynomials in y, and on 𝒮, f = t(u) and e^f = s″/w*, a pair of
     characters in s.
   * f₁, f₂ are ℚ-linearly independent modulo constants on U₁: a relation m·t ≡ c would put an
     open subset of X, hence X, in the rational affine hyperplane {m·v = c + m·z₀}.
   * As functions of u, f has rank r. Ax's theorem with the rank term (*On Schanuel's
     conjectures*, Thm 3) gives tr.deg ℂ(f, e^f) ≥ 2 + r on 𝒮.
   * f, e^f and s are constant along the fibres of t in U₁: σ_l(u) lies in the finite set
     χ⁻¹(w*e^{t(u)}), which is constant on a fibre, and the fibre is connected. If r = 1, some
     u_i is not constant on a generic fibre, so it is transcendental over the functions constant
     on the fibres (restrict an algebraic relation to a generic fibre).
   * So tr.deg ℂ(y, s)|_𝒮 ≥ (2 + r) + (2 − r) = 4, and the Zariski closure of 𝒮 is X × W. ∎

* It uses neither (E) beyond d ≥ 1 nor condition (PL3) of Lemma PL. The rank of the offset
  enters only through Ax's theorem, and freeness of X replaces it when the rank is 1.
* With a moving coincidence value (Corollary RP₂), the second case covers step 3 of that proof
  (w*(Π) Zariski dense) and case (i) of its step 4 unless the coset E_κ lies in B. Left without
  density there: E_κ ⊆ B in case (i), and case (ii), the chart of Theorem LS₂(α).
* In the hyperbola examples of §1.1 and §4, and in the examples of `num/kd_check.py`, the
  exponential points are therefore Zariski dense.

> **Corollary KD₅ (rigid rational planes for every n) [P].** Let n ≥ 4, X ⊆ ℂⁿ a free
> irreducible variety of dimension n − 2, and W ⊆ (ℂ^×)ⁿ a free surface. Let Π ⊆ ℝⁿ be a
> rational (n − 2)-plane such that Π_ℂ is a component of C along which C is generically
> reduced. Suppose that (E) holds at Π, that is, χ := (s^{q₁}, s^{q₂}) is dominant on W for a
> basis q₁, q₂ of Π^⊥ ∩ ℤⁿ, and that the coincidence value is constant on Π. Then there is
> c > 0 such that X × W has at least cR^{n−2} exponential points y with |y| ≤ R, for all large R,
> and they are Zariski dense in X × W.

*Proof.* The proofs of Theorem KD, Proposition KD₂ and Corollary KD₄ use n = 4 only through
the dimension of Π. Change coordinates by GL_n(ℤ) so that e₁, …, e_{n−2} span Π ∩ ℤⁿ, and write
y = (u, v) and s = (s′, s″), with u, s′ the first n − 2 coordinates, so that χ = s″.
* Θ is a compact connected neighbourhood in ℙ(Π_ℂ) ≅ ℙ^{n−3} of a real point, avoiding the
  proper Zariski-closed set where ℙ(C) is singular or not reduced. The end of X over U_Θ is
  again the graph of z = Σ z_m, by the same argument.
* The unknown t of the fixed point stays in ℂ², since χ takes values in (ℂ^×)². So the bad set
  B, the germ G and its tangent cone Λ, the sheets, the Łojasiewicz bound, Borel–Carathéodory,
  the adapted polydisc and Brouwer's theorem are as before. Only λ_{k,l} = Log s′ ∘ σ_{k,l} now
  has n − 2 components, still of size O(log|k|), and |Dz| = O(|u|^{−j−1}) as before.
* The lattice points k range over ℤ^{n−2} ∩ K. In step 6 of Theorem KD, k − k̂ ∈ {−1, 0, 1}^{n−2},
  so each exponential point arises from at most 3^{n−2} pairs (k, sheet), and the lattice points
  of K with |k| ≤ R/7 number ≍ R^{n−2}.
* Where the proofs choose a real ξ off finitely many directions, the directions to avoid are now
  the real points of a proper analytic subset of Θ. A homogeneous holomorphic function that
  vanishes at 2πiη for η in an open set of real directions vanishes identically, as iℝ^{n−2} is
  totally real in ℂ^{n−2}. In the last sentence of Theorem KD, if [z_j] is not constant, the ξ
  with z_j(ξ) = 0 or [z_j(ξ)] ∈ ℙ(Λ) form such a subset.
* Step 1 of Proposition KD₂ is unchanged. Z is the closure of the projection of X to the
  v-plane ℂ², and if some D_l ≡ 0, Ax's theorem puts X in a rational affine hyperplane.
* Density, as in Corollary KD₃. 𝔪_l now takes values in ℂ^{n−2}. In step 4 the set A is
  definable of dimension ≤ n − 3, as a complex hypersurface contains no open subset of ℝ^{n−2},
  so a cell decomposition gives O(T^{n−3}) lattice points on it, against ≳ T^{n−2} in M. In
  step 5 the fibres of t have dimension n − 2 − r, and tr.deg ≥ (2 + r) + (n − 2 − r) = n. ∎

* **Where it applies.** For n ≥ 5, let C′ be a real component (C̄′ = C′) with s = 2 on a
  non-empty open subset U of the smooth part of its real locus, which is a real manifold of
  dimension n − 2. The row space of L(ξ) is rational for ξ ∈ U, and it varies continuously.
  A connected countable metric space is a point, so it is locally constant on U. Hence so is
  the tangent plane, and C′ is a rational plane. So at a component with s = 2 and a constant
  coincidence value, the omitted and the exceptional coincidence values of items 3 and 4 of
  `ASSEMBLY_E2.md` §3 are left for no free X.
* **What does not generalise here.** Theorem HR and Lemma G4. The analogue of Lemma G4 is false
  for every n ≥ 5: there are free rotund products whose cone consists of cylinders over one
  fibration subspace, with every chart of `ASSEMBLY_E2.md` §1 blind (Example SR₅ of
  `GLOBAL_N5.md`). A moving coincidence value does generalise: Corollary RPₙ there replaces
  Lemma NC(b) in the last step of Corollary RP₂ by Lemma NC(c).

## 5. The test case n = 4, and what is left

> **Theorem N4 (the test case n = 4, e = 2, for a generically reduced cone) [P, Gal].** Let
> X ⊆ ℂ⁴ and W ⊆ (ℂ^×)⁴ be irreducible surfaces, with X × W free and rotund (so X and W are
> free). Suppose that the cone C of X at infinity, the scheme of the ideal of top forms of I(X),
> is generically reduced. Then X × W has infinitely many exponential points.

*Proof.* Suppose not. Then every component of C is bad. By the classification of `MISSING.md`
§2.4 (`ASSEMBLY_E2.md` §3a, with Theorem M2_P), every component is then of items 1–5 there.
The classification is written for X a complete intersection and W schön.
* If X is not a complete intersection, it is applied to a generic linkage Y = X ∪ X^L, at limit
  points off the residual, where Y = X (Proposition TRX of `NONCI_N4.md`).
* If W is not schön, it is read on an snc compactification of W: Theorems HS and N4S and
  Proposition RPS of `NONSCHON_N4.md`, Theorem PSR and Corollary N4R of `SNC_REAL.md`, and
  Proposition TRS of `NONCI_N4.md` for both changes at once.

Then:
* Item 4 consists of non-reduced components, and C is generically reduced.
* Item 3 is empty, by Theorem HR with Theorem H, and by Lemma CYL when W is invariant under a
  one-dimensional subtorus.
* Item 1 is empty, by Corollary KD₄.
* So every component is a rational real plane at which (E) fails: a D2 component, of items 2
  and 5. If one of them has r = 1, W is invariant under a one-dimensional subtorus, and Lemma
  CYL gives the points. Otherwise all of them have r = 2, against Lemma G4. ∎

* **What it rests on.**
  * The classification of §2.4: the charts of `PRODUCTS_SURFACE.md` and their assembly in
    Theorem M2_P. Gallinaro's Theorem 8.8 enters only through Corollary RT (Corollary N4R(a) of
    `SNC_REAL.md` for non-schön W), at real components with a real arc in no rational
    hyperplane; hence the label Gal.
  * For X not a complete intersection, the linkage of `NONCI_N4.md` (Lemmas CSX, LCI, GL, SX,
    MV, BLX and Propositions TRX, TRS). For W not schön, the snc charts of `NONSCHON_N4.md`
    (Lemmas SK, WD, PIN, Theorem LSD, Proposition WL, Theorem HS, Proposition RPS) and of
    `SNC_REAL.md` (Lemmas RF, QR, Theorems GCR, PSR, Proposition TD).
  * The global steps: Theorem H and Corollary H′ (`PRODUCTS_SURFACE.md` §2i), Theorem HR (§2),
    Corollary KD₄ (§4) and Lemma G4 (`ASSEMBLY_E2.md` §3).
  * All of these are [P]: written out here, and not checked by an outside expert. So Theorem N4
    is a claim to be checked, not a result of the literature.
* **The hypotheses.** The charts (Theorem PS) are written for X a complete intersection and W
  schön. For any irreducible X they are applied to a generic linkage Y = X ∪ X^L, and every
  chart that the proof uses has its limit point off ℙ(C_{X^L}), so it gives points of X
  (`NONCI_N4.md` §5); this needs C generically reduced (Remark NL there). For any free W they
  hold on an snc compactification, with two new chart types: wall contacts at divisors of coset
  or point type, and node charts at dependent corners (`NONSCHON_N4.md`, `SNC_REAL.md`).
  Freeness of X and generic reducedness of C are also used in the global steps (Theorem HR,
  Corollary KD₄, Lemma G4).
  * Freeness of X is part of the freeness of X × W. In Bays–Kirby (Definition 7.1; EAC is
    their Definition 10.3), V is free if no relation Σ r_jx_j = c with r ∈ ℤⁿ ∖ 0 holds on
    π₁(V) and none of the form Π y_j^{r_j} = c on π₂(V).
  * Without the first condition EAC would fail at once. For X = {y₄ = 0, y₃ = y₁² + y₂²} and
    W = {s₄ = 1 + s₁, s₃ = 1 + s₂}, the variety X × W is rotund: for a rational Q of dimension
    1, 2 or 3 the images of X and W modulo Q have total dimension at least 3, 2 or 1 (W is a
    product of two free curves, fibred only over span(e₁, e₄) and span(e₂, e₃)). But an
    exponential point would have s₄ = e^{y₄} = 1, so s₁ = 0. So the cases with X not free that
    `PRODUCTS_SURFACE.md` treats (Theorem H, Corollary H′) lie outside EAC.
* **Density.** For X a complete intersection and W schön, Theorem N4_Z of `DENSITY_N4.md` gives
  Zariski density, except when W is invariant under a one-dimensional subtorus and Propositions
  Z_CYL, Z_CYL′ fail, or when every component is a plane without (E) or planar-walled. Its proof
  follows the component types: Theorem ZI [Gal] at real-type components in no rational
  hyperplane, Corollaries ZS₁ and ZG at real-type components in a rational hyperplane (the
  charts of Corollaries RP, RP₀ and Lemma FC), Corollary ZP at rational planes with (E), and
  Theorem Z_m and Proposition ZW at the end points of Theorems H, HR and Corollaries H₃, H′.

**The leading count.** Components of the two kinds that carry the count of order R² (§1.1)
give points. The bad ones carry nothing.

> **Corollary KD₁ (where the leading count sits, n = 4) [P].** Let n = 4, X free, W free and C
> generically reduced, with X × W rotund. Say that a component C′
> of C *carries leading count* if
> * C′ = Π_ℂ for a rational plane Π at which (E) holds, or
> * C′ is not a real plane and has a contact ζ off its special rulings, with Re ζ ∈ relint σ for
>   a maximal cone σ of Trop(W) and ζ on no ruling in span_ℂ σ.
>
> The components of items 2 and 5 of the residue carry no leading count. If some component
> carries leading count, X × W has infinitely many exponential points.

*Proof.*
* **Items 2 and 5.** These components are rational planes at which (E) fails (Corollary FP₁(a)).
* **A component that carries leading count** is therefore not in items 2 or 5. Items 1 and 3
  are empty (Corollary KD₄, Theorem HR), and it is not in item 4, since C is generically
  reduced. So by the classification of `MISSING.md` §2.4 (through Propositions TRX and TRS of
  `NONCI_N4.md` if X is not a complete intersection or W is not schön) it gives exponential
  points. ∎

For X a complete intersection and W schön, Corollary STR₄ of `STRUCTURE_QUOTIENT.md` proves
Theorem N4 without Gallinaro's theorem, so with label [P].

Theorem N4 does not need the following positivity, which finds the points through the leading
count.

> **Question MP (positivity of the leading count) [P].** Let n = 4, let X × W be free and
> rotund with W not invariant under a one-dimensional subtorus, and let C be generically
> reduced. Does some component of C carry leading count? *Yes*: Corollary MP₄₅ of
> `POSITIVE_MASS.md`. The analogue for n = 5 is false: in Example SR₅ of `GLOBAL_N5.md`, C is
> reduced and consists of nine rational 3-planes without (E), so the leading count is 0 at every
> component.

* **What the mass sees.** For n ≤ 5 the leading count of a component vanishes exactly when (E)
  fails on it, that is, when it is cylindrical along a fibration subspace of W (Theorem PM of
  `POSITIVE_MASS.md`). For n = 5 all components have leading count 0 iff C = π⁻¹(D) for one
  fibration plane R (Corollary MP₄₅).

* For linear X the corresponding positivity, of the mixed pseudo-volume, is Gallinaro's
  Lemma 7.9 (§1.2).
* Without reducedness the answer is no: in the last example of §1.1 (a free complete
  intersection with W schön), C = 3·Π_ℂ with (E) failing, and X × W still has ≍ R^{5/3}
  exponential points. For a D2 plane with unpinned ends the count is ≫ R^{1+θ}, θ ∈ (0, 1), from
  two lattice indices at the scales R and R^θ (Proposition UPC of `MULT_UNPINNED.md`).
* Lemma G4 answers it when every component is a rational plane: the planes of items 2 and 5
  cannot make up a generically reduced C, so some plane has (E). Without reducedness they make
  up C only as C = m·Π_ℂ, m ≥ 2 (Lemma G4m of `MULT_PLANES.md`).

**The residue after this note.** Items 1 and 3 of `MISSING.md` §2.4 are empty (Corollary KD₄,
Theorem HR). Items 2 and 5 occur, and can carry no points (Lemma D2₀), but they cannot make up C
(Lemma G4). Item 4 consists of the components along which C is not reduced; Theorem N4MR of
`MULT_GLOBAL.md` reduces them, for X a free complete intersection and W schön, to an explicit
residue.
* The proof of Theorem HR uses the far field at one real point and the balancing of Trop(W),
  in the slices parallel to the tangent plane and at the rays of that plane. The Hermitian form
  of Proposition HF and the conditions of Lemma HT and Corollary H₆ were not needed in the end.
* The proof of Proposition KD₂ uses the degree of χ and polydiscs adapted to the bad set of χ.
  The double cancellation that the linear coordinates seemed to require does not matter.

**Next steps.**
1. C not generically reduced (item 4). Theorem N4MR of `MULT_GLOBAL.md` leaves closed conditions
   at each kind of component: blind arcs of ray contacts at non-real ones, (A1)–(B2) of
   `BRANCHES_M.md` at real ones, degenerate branches (R1)–(R3) at rational planes with (E), and
   degenerate sheets at D2 planes (if all components are such planes there are points, Corollary QM₄
   of `STRUCTURE_QUOTIENT.md`). Each needs a next-order argument; none is known to occur at every
   component of one product. For X not a complete intersection, the linkage of `NONCI_N4.md` still
   works along non-reduced components at which ℙ(C) is generically a local complete intersection;
   along the others (for instance a first-order neighbourhood of a line) no complete intersection
   containing X separates X from its residual (Remark NL there).
2. Density for n = 4: the planar-walled components of Theorem N4_Z (`DENSITY_N4.md`), where a
   wall arc has its imaginary parts in a rational plane P and the canonical sheets lie in lattice
   planes parallel to P. Either a version of Lemma PL's (PL3) for these sheets, or another chart
   at such a component (a ray of Trop(W) inside the rational hyperplane). The model case is a
   rational quadric cone definite on a rational hyperplane. Density at the charts for X not a
   complete intersection, W not schön, or C not generically reduced is not treated.
3. n ≥ 5: see `GLOBAL_N5.md`. The far field of Theorem HR does not transfer (for n ≥ 5 a
   branch through a real point generically has no contacts near it, and the linking argument of
   Corollary H₂ has no analogue); Lemma E₂ᶠ there uses the whole family of rulings at a real
   point instead. Lemma G4 is replaced by Theorem SR there and Theorems QA, QB of
   `STRUCTURE_QUOTIENT.md`,
   Corollary RP₂ by Corollary RPₙ, and the s = 0 case of Corollary RT by Corollary RTₙ. Rigid
   rational (n − 2)-planes are done (Corollary KD₅). The residue is Theorem Nₙ there: empty
   for n = 5; for n ≥ 6 exceptional cones, and cylinder configurations in case A with dim R ≥ 3. For
   density, Lemma TS and Proposition ZS of `DENSITY_N4.md` need their analogue for
   (n − 2)-dimensional cones in an affine lattice of rank n − 1.

## 6. Numerical checks

### 6.1 `num/hf_check.py` (output `num/hf_check.out`)

**Part 1, Lemma TB.**
* *The fan.* F = L₁ × L₂, the product of two tropical lines in the coordinate planes (1, 2) and
  (3, 4): nine cones, weight 1. The real point is ξ = e₁, with tangent plane span(e₁, e₂).
* *The loop.* The boundary loop is that of a k = 2 branch, ζ(t) = ξ + te₂ + t²g₂ + t³g₃ with
  Re g₂ along e₃ + e₄, so the edge towards −e₃ − e₄ lies on the half circle Σ⁻.
* *Global computation.* lk(b, c_q) is computed globally: stereographic projection, polygons, and
  the exact Gauss integral of pairs of segments.
* *Local computation.* The winding numbers at the three edges at ξ̂ are computed as signed
  crossings with a cone over the loop. They are (0, 0, 1), as Corollary H₅⁺(c) predicts.
* *Comparison.* For four random q, the global linking numbers agree with ⟨ξ ∧ u, q⟩ to six
  digits. For q = ξ ∧ v both vanish.

**Part 2, Lemma HT and Corollary HF₁.**
* *Local.* On small circles |t| = r around ξ, h_M takes both signs:
  * for M of rank 4, at order r;
  * for M = ξ ∧ m with m generic, at order r³ (the term ψ of Lemma HT).

  For M = ξ ∧ p it has one sign, at order r⁴.
* *A cusp* (m = 2): ζ(t) = ξ + t²p + t³g₃ + t⁴g₄ + t⁵g₅. Here h_M takes both signs at order r²
  for M of rank 4 and at order r⁵ for M = ξ ∧ m, the term ψ = ⟨M, p ∧ g₃⟩ of Lemma HT. For
  M = ξ ∧ p it has one sign, at order r⁶.
* *Global.* On the cone over the rational curve [ζ(t)], which lies in no hyperplane, h_{ξ∧p}
  takes both signs. With g₂, g₃ on one non-real line ℂn_c of N ⊗ ℂ the curve lies in the
  non-real hyperplane span_ℂ(ξ, p, n_c). There h_{ξ∧p} = |g(t)/n_c|² det_N(Re n_c, Im n_c) ≥ 0,
  to 10⁻¹⁰.

### 6.2 `num/kd_check.py` (output `num/kd_check.out`)

The example of §4: X = {(y₁ − a)(y₂ − b) = ε₁, (y₃ − c)(y₄ − d) = ε₂} with a = 0.3, b = 0.5,
c = −0.4, d = 0.7, ε₁ = 1.3 + 0.4i and ε₂ = 0.8 − 0.6i, and W = {w₁ = e^a(1 + w₂²),
w₃ = e^c w₄(1 + w₂)}. The unknowns are (w₂, w₄), with y₂ = Log w₂ + 2πik₂ and
y₄ = Log w₄ + 2πik₄. Newton's method runs at 60 digits, started at the predicted points
w₂ = ±(ε₁/2πik₂)^{1/2}, w₄ = 1/(1 + w₂).
* *Part 1.* For seven sheets (k₂, k₄), from (10, 7) to (10¹², −3·10¹¹), there are two distinct
  points on each sheet, with |Im Log w₂| < π. Their residuals in the equations of X and of W are
  at most 8·10⁻⁵⁰.
  * w₂(2πik₂/ε₁)^{1/2} → ±1, with error 7·10⁻¹⁴ at k₂ = 10¹².
  * w₄ → 1, and Re y₂ = log|w₂| → −∞. So e^y tends to the boundary point P, at log scale.
* *Part 2.* On all 272 sheets of the box 200 ≤ k₂ ≤ 215, −40 ≤ k₄ ≤ 40 (step 5) there are
  exactly 544 distinct points, two per sheet, as Theorem KD predicts with deg χ = 2.
* *Part 3.* Along the points, det Df/|w₂| → 2, so det Df → 0. The points tend to the non-étale
  point P, where Theorem BC₂(a) does not apply.
* *Part 4,* Proposition KD₂. X = {(y₁ − a)(y₂ − b)² = ε₁, (y₃ − c)(y₄ + τy₂ − d) = ε₂}, with
  τ = 0.5 + 0.3i and the same W. The offset is frozen along [0 : 1] ∈ Λ, so Theorem KD does not
  apply, and Proposition KD₂ does, with e = j′ = 2 and a line as branch.
  * For six sheets from (10, 7) to (10⁹, −2·10⁹) there are two points each, with
    w₂·2πik₂/ε₁^{1/2} → ±1 (error 3·10⁻¹⁰ at k₂ = 10⁹) and residuals at most 2·10⁻⁴³.
  * On the 272 sheets 300 ≤ k₂ ≤ 315, −40 ≤ k₄ ≤ 40 (step 5) there are exactly 544 points.
* *Part 5,* Proposition KD₂ under a double cancellation, at 120 digits. X₅ and W₅ are those of
  the example after Proposition KD₂, with κ = 0.9 + 0.2i: j = 1, j′ = jm = 2 and e = 4, so the
  linear coordinates of §4 would need e < 3. Newton's method is started at the boundary sheet
  (w₂, w₄) = (D(2πik), e^{t₂}) and at the two regular points of χ⁻¹(w*), the roots of
  κw₄² − κw₄ − 1 with w₂ = −κ(w₄ − 1)².
  * For six sheets from (10, 7) to (10⁸, −5·10⁷) there are three distinct points each, with
    |Im Log w₂| < π and residuals at most 5·10⁻¹¹³.
  * On the boundary sheet |w₂/D(2πik) − 1| → 0 (1.8·10⁻⁷ at (10⁸, −5·10⁷)), and
    |w₂| = 2.4·10⁻³⁵ there, against |k|⁻³ log|k| = 1.3·10⁻²³. So the point lies at distance
    ≍ |k|⁻⁴ from Γ, well inside the error of linear coordinates, as the adapted polydisc allows.
  * On the 272 sheets 300 ≤ k₂ ≤ 315, 240 ≤ k₄ ≤ 320 (step 5) there are exactly 816 points,
    three per sheet, as deg χ = 3 predicts.

### 6.3 `num/hq2_check.py` (output `num/hq2_check.out`)

Steps 4–5 of Proposition HQ₂, at 80 digits, for branches ζ(τ) = e₁ + τ^m e₂ + γ(τ) with
γ = γ_v v + γ_w w. For an edge u + ℝ₊r and a zero θ_j, the half-branch h_j of {A_w = 0} is found
by bisection for ρ = 10⁻¹, …, 10⁻⁴, then the zero of G next to it, then t_ρ, and
L_τ(u + t_ρr) = v is checked. Each line reports the sign of A_v/Im τ^m on h_j and t_ρρ^{e−m},
with e the order of A_v on h_j.
* *(d):* m = 1, g₂ = (1 + 0.3i, −0.4 + 0.9i), v = (0.6, 1), w = (1, −0.3), at all four zeros,
  with the sign of r_p chosen as in step 6.
* *(e):* m = 1, g₂ = (0.7 + 0.4i)n and n′-coordinate (−0.3 + 0.8i)τ⁴ + …, v = (0.6, 1), w = n,
  at all four zeros; and (c) at v = n for the same branch.
* *(e) at a cusp:* m = 2, k = 3, k′ = 5.
* *(f):* γ_w = z := (0.7 + 0.4i)τ² + (0.1 + 0.2i)τ³ and γ_v = 1.3z² − 0.6z³, so γ lies on the
  complexified real curve κ = {sw + (1.3s² − 0.6s³)v}; at all four zeros and for both signs of
  r_ξ.
* *(b) for edges parallel to ξ* (r_p = 0), in case (d), on the two arcs tangent to the zeros of
  Im(be^{iθ}).
* In every run the sign of A_v/Im τ^m on h_j is the predicted one, t_ρ has that sign, and
  t_ρρ^{e−m} converges, so |t_ρ| grows like ρ^{m−e}. Where the sign is −, the zero of G gives
  t_ρ < 0, so this arc gives no contact with that edge, as (b) says. In (f) the sign is −sign r_ξ
  at every arc, since f₂ = 1.3 > 0 and l = 2. The residuals are at most 10⁻⁶⁷.

### 6.4 `num/hq4_check.py` (output `num/hq4_check.out`)

Parts (b)–(d) of Proposition HQ₄, at 80 digits. For an edge direction r and a usable zero, the
half-branch of {A_w = 0} is found as in §6.3 for ρ = 10⁻², …, 10⁻⁵, at five slices
v = an + a′n′ (basis (v, n)): (a, a′) = (0.6, 1), (−1.5, 1), (2, 1), (0.3, −1), (−2, −1). The
script records κ := sign(a′) sign(A_v/Im τ^m) and compares it with sign(ε_j sin(mθ_j) Λ_j(r, ρ))
for r_p ≠ 0, with Λ_j evaluated on h_j⁰ at ρ = 10⁻¹², and with −sign(r_ξZ′) for r = ±ξ. Where
sign(A_v/Im τ^m) = +, the contact of Proposition HQ₂(b) is solved and checked.
* *E1:* m = 1, γ₁ = u², ψ = 1.3u² + 0.9iu³ with u = (0.7 + 0.4i)^{1/2}τ. Here Im ψ has order
  m + d = 3 on h_j⁰ for j even, so ℓ_j has both coordinates non-zero, and Im ψ ≡ 0 for j odd.
* *E2:* m = 2, k = 3, γ₁ = u³, ψ = 0.8u − 1.1iu² with u = (0.5 − 0.9i)^{1/3}τ. At the usable
  zero with u real, Im ψ has order 2 < m + d = 3, a case beyond Proposition HQ₂(e).
* *E3:* m = 1, γ₁ = iτ², γ₂ = γ₁⁴, a real normal curve with l = 4, at which the leading-order
  conditions of Proposition HQ₂(f) fail for one sign of a′ at every arc.
* For every arc and edge, κ is the same at all five slices and all four ρ, and equals the
  predicted sign: 20 pairs in E1, 28 in E2, 20 in E3. So slices on opposite sides of ℝn always
  have opposite signs, as Theorem HR uses. The 672 contacts solved have residuals at most
  10⁻⁴⁵.
