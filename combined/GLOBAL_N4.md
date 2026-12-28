# A global argument for n = 4, e = 2: assessment, and the Hermitian form of a bad component

**State (for the next session).** Phase 1, the assessment of the global approaches, is §1. None
of A–E finishes n = 4 as it stands; §1 says where each one breaks. Approach C, the whole-cone
topology, is chosen (§1.6), with Lemma FP from approach E. Phase 2 (its development) is in
progress; see the sections after §1.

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

Both vanish on every bad configuration.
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

**Where it breaks.** The sign condition is a statement about a form of signature (2, 2) or
(1, 1). With signature (1, 1) (M decomposable) holomorphy gives a strong conclusion. With
signature (2, 2) curves close to a positive 2-plane satisfy it, so no contradiction comes from
the form alone (§4).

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
