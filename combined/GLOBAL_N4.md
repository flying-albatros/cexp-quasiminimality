# A global argument for n = 4, e = 2: assessment, and the Hermitian form of a bad component

**State (for the next session).** Phase 1, the assessment, is §1. None of the approaches A–E
finishes n = 4; §1 says where each one breaks. Approach C, the whole-cone topology, was chosen and
developed in §2.
* The relation of Lemma H, paired with all the cycles c_q at once, gives a bad component C′ a
  real bivector M ≠ 0, built from its real points, whose Hermitian form ζ ↦ ⟨M, Re ζ ∧ Im ζ⟩
  has one sign on C′ (Proposition HF).
* Holomorphy on ℙ(C′) turns this into a global constraint. If M is decomposable, C′ lies in a
  non-real hyperplane (Corollary HF₁). One branch at a real point with a real tangent plane and
  generic Puiseux terms, smooth or not, makes M decomposable (Lemma HT). Together these give
  Theorem HQ: such a bad component lies in a non-real hyperplane through that tangent plane.
* §3 adds Lemma FP from approach E: a free surface is fibred by curves in cosets of at most two
  rational 2-dimensional subtori, unless it is invariant under a one-dimensional one.
* §4 says what is left and lists the next steps. `num/hf_check.py` (§5) checks Lemmas TB and HT
  and Corollary HF₁.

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
C, and that count sees two things:
* the mass of the tropical current of Trop(W) on C (the cone over the contacts, weighted by the
  local intersection multiplicity);
* the Kronecker densities on the real locus of C.

Both are carried by the non-degenerate roots of the leading systems, and a bad component has
none: that is what bad means. So on an all-bad C the count at this scale is zero. Two cases show
it concretely.
* *The real-part regime.* Near Re⁻¹(relint σ) the tropical current is the average over
  θ ∈ ℝ⁴/span σ of [span_ℂ σ + iθ]. A bad component has its contacts in relint σ on finitely many
  rulings (steps 1–3 of Theorem H). Those in span_ℂ σ have θ = 0, and the others are finitely
  many rays, so the mass is 0.
* *Points at log scale.* The points that do exist at degenerate components come from boundary
  charts, at |Re y| = O(log |y|). The indicator-level count does not see them.
  * Example: X = {y₁y₂ = 1, y₃y₄ = 1} and W = W₁ × W₂, with W₁ = {(w₁ − 1)(w₂ − 1) = 1} in
    (w₁, w₂) and W₂ the same curve in (w₃, w₄). Then X × W is free and rotund, a product of two
    rotund n = 2 problems.
  * C is the union of the four rational planes {y_a = y_b = 0}, a ∈ {1, 2}, b ∈ {3, 4}, each
    with the constant coincidence value w* = (1, 1), which W omits. So there is no Kronecker
    point and no contact of positive measure.
  * Yet (e^y − 1)(e^{1/y} − 1) = 1 has the roots y_k = 2πik + log(2πik) + o(1). So X × W has
    ≍ R² exponential points in the ball of radius R, all with Re y/|y| → 0.

So a lower bound by a positive intersection number of the indicator data, the analogue of
Lemma 7.9, is false for non-linear X: the leading term can vanish while points exist. A counting
argument would need a zero count that sees the log scale. No such theory exists, and building
one is the whole residue problem in another language.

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
natural candidate with all components of item 1 is the example of §1.1 with W not a product:
four rational planes with w* = (1, 1) omitted.
* Whether the transversality of Theorem BC₂ can fail at all four planes at once was not decided
  here. It needs the boundary curves of W at four characters simultaneously.
* No candidate counterexample was produced, and none is claimed.

### 1.6 Choice

C, in the form of §2, with Lemma FP from E in §3.
* Every ingredient (Lemma H, Theorem H steps 1–3, Corollary H₂, Lemma L) is [P] in the notes.
* The argument is global on each component.
* It acts on item 3 of the n = 4 residue, the topological item that earlier sessions found the
  most promising, and the one where local lemmas kept exposing new cases (H₅, H₅⁺, H₆).
* A and B are blocked at a precise point (§§1.1–1.2), and D reduces to the local charts.

## 2. The Hermitian form of a bad component (approach C)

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
* `num/hf_check.py` (§5) computes lk(b_z, c_q) by the Gauss integral and checks this.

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
  point with generic Puiseux terms, smooth or not, is enough to force (a)–(e). So either every
  branch at every real point is degenerate in the sense of Lemma HT, or the component lies in a
  non-real hyperplane whose real trace E contains all its real points and all their tangent
  planes.
* With Gallinaro's theorem, (c) and Corollary GG₀ give s ≥ 1 at every smooth real point. So E
  lies in a rational hyperplane, and is rational (s = 2) unless every real point is on a
  degenerate line of Lemma NC(b) (Corollary RP₀). If E is rational, W is fibred by curves in
  T_E-cosets (the remark after Corollary H₂).
* Points of Corollary H₅⁺(c) are exactly the generic points of Lemma HT. So the configurations
  that Corollary H₆ could not decide, sums of meridians at k = 2 points, are all of shape (b).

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
* Together with Theorem HQ, under Gallinaro's theorem: a bad item-3 component with a generic real
  point of type (b) lies in a non-real hyperplane H with H ∩ ℝ⁴ ∈ {R₁, R₂}. If two components
  are of this kind with different planes, W is a product of two curves.

## 4. What is left, and where approach C stops

**Item 3 after this note.** Let C′ be a bad non-real component in no real hyperplane, with real
points (all with real tangent planes, by Corollary H₂ and Lemma LIN). Then one of the following
holds.
* **(α) No generic real point.** At every real point, every branch, of multiplicity m say, has
  its Puiseux terms Re g_j, Im g_j, m < j ≤ 2m + 1, on one line of N. This is a closed condition
  at each branch. The linear constraints of Lemma HT on M still hold at every branch.
* **(β) The hyperplane configuration** of Theorem HQ.
  * C′ lies in a non-real hyperplane H, and E = H ∩ ℝ⁴ contains every real point and every real
    tangent plane.
  * M = λ s_E, and the stable degree of F on the planes P_ζ is that of the plane E with weight
    |λ|/δ₁.
  * With Gallinaro's theorem E is rational, and W is fibred by curves in T_E-cosets (and E is one
    of the at most two planes of Corollary FP₁), unless every real point is on a degenerate line
    of Lemma NC(b).

**Where C stops.**
* Proposition HF uses the relation of Lemma H only through the cycles c_q, plus positivity. In
  case (β) both are satisfied by construction: h_M = Im(c)|α(ζ)|² ≥ 0 on H. So the topology of
  the circle bundle gives no contradiction there. What is left is a question about the
  coincidence data at the real points of a hyperplane section, which is the local chart analysis
  again: D2 with r = 2 at points of a non-real component, and the boundary charts.
* The integral relation of Corollary H₆, which pairs with all cycles of Γ and not just the
  c_q, was not used, and might still constrain (β).
* In case (α), Lemma HT only gives linear conditions on M at each branch. A rank-4 M is not
  excluded by them, because a form of signature (2, 2) can be non-negative on a curve (for
  instance on curves close to a positive 2-plane).

**Next steps.**
1. Case (β) with E rational: W fibred over a curve B ⊆ (ℂ^×)⁴/T_E, and π(C′) a non-real line in
   ℂ⁴/E_ℂ. Write the leading system at a contact of π(X) × B. The data have the form of
   Proposition D2₀⁺, but at a non-real component, where the coincidence value moves with the
   non-real line.
2. In case (α), push Lemma HT to higher orders. The term of order 2m + 2 has frequency 0 and
   can be positive, so the next conditions are inequalities, not equations.
3. Use the full integral relation (Corollary H₆) in case (β), where every term is a sum of
   meridians at edges in the plane E's star.
4. Item 1 (constant coincidence values) is untouched by §§2–3. The example of §1.1 is the
   natural test: decide whether Theorem BC₂ can fail at all four planes for a W that is not a
   product.

## 5. Numerical check (`num/hf_check.py`, output `num/hf_check.out`)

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
