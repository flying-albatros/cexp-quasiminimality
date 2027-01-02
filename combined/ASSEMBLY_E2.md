# EAC with density for surface fibres (e = 2): the assembled theorems

This note assembles milestone M2 of ROADMAP §7.3, e := n − dim π₁(V) = 2.
* §§1–3: products V = X × W with W a free surface.
* §4: non-products with surface fibres (M2 step 5, from `SURFACE_FIBRES.md`).

It states what is proved at paper level, and it checks the case analysis branch by branch. Every
branch is matched either with a theorem whose hypotheses are verified there, or with an item of
an explicit residue.

**Status.**
* **Theorem M2_P [P].** Let X × W be free and rotund, with W a free surface and X an irreducible
  complete intersection of dimension n − 2. Existence holds as soon as the cone C of X has an
  *existence-good* component, and Zariski density as soon as it has a *density-good* one
  (Definition G₂, §1). The rows marked [Gal] use Gallinaro's Theorem 8.8, as Corollary GG does.
* **Corollary M2g [P] (almost every linear position).** Let W be free and schön, and X₀ free, with
  a generically reduced cone. For almost every g ∈ GL_n(ℂ), the exponential points of (gX₀) × W
  are Zariski dense. Schön can be dropped (Lemma NS, `END_ROUCHE_GENERAL.md` §3(c); Lemma RF
  of `SNC_REAL.md`), since for almost every g the contact directions avoid the finitely many
  rays of the resolution fan Σ̃.
  * For n ≤ 4, gC has no real points for almost every g, and this is Corollary G_Z.
  * For n ≥ 5 the real points of gC are not negligible. There Theorem E₂(a) supplies E_m charts
    at smooth real points, and Theorem Z_m gives density.
* **Corollary M2g_ℝ [P, Gal] (real X).** For X₀ with real coefficients, density holds for almost
  every A ∈ GL_n(ℝ) when C has a real-type component with a smooth real point. The chart is GG at
  a point with ℚ-independent coordinates, and density is Theorem ZI.
* **The residue (§3).** It consists of the products all of whose components are bad. A component
  can be bad only through the listed failures. The most substantial are:
  * density at s = 1 rational coincidences with a rank-one rational kernel, at the real corner
    charts at irrational ξ₀ (Propositions Z_LS₂, Z_LS₂c and Z_LS₂β cover every chart type on rays
    at rational ξ₀, and Proposition Z_LS₂ι cases (α) and (β) on segments at irrational ξ₀, up to
    (ρ), (ρ_c), (D-free) and (D-free⁺));
  * non-curvilinear non-reduced components;
  * (E) failing with first-order data constant along the R-orbits;
  * real-type data at the end of the tangent-cone iteration;
  * degenerate contacts in the real-part regime, and wall contacts at an interior ray of the
    resolution fan Σ̃ (all that is left of non-schön W: Theorem PSR, Propositions TE and TD of
    `SNC_REAL.md`; for n = 4 and X free they give points, by Lemma PIN of `NONSCHON_N4.md`).
    For n = 4, by Theorem H and its corollaries, only, for free X, non-real planes
    and dividing real components in a real hyperplane, hyperbolic with respect to every relevant
    direction (Lemma RH, Corollary H′), non-real components in no real hyperplane with a real
    point ξ having ±ξ ∈ Trop(W), and dividing real components in no real hyperplane outside
    Corollary H₄ (§3a). Components without real points are good for free X.
* **Theorem M2_V [P] (§4), non-products.** The same form, with Definition G₂V: the charts of
  `SURFACE_FIBRES.md` by component type, and a residue (§4.2).
  * The non-product rows add cell charts at transverse K-adic crossings, which need no Kronecker,
    coincidence or (E) condition.
  * They add Theorem E₂_V for rational r, which Lemma Q does not obstruct for a non-product.
  * They lose density at the Kronecker-type charts on components in rational hyperplanes, and at
    the log-scale charts. At end charts, Proposition Z_q (`SURFACE_FIBRES.md` §2b) gives density
    on rational hyperplanes too, for V free.
  * Corollary Mg_V gives density for almost every linear position, every e.
* **What this does not give.** It does not prove Zilber's conjecture. The strata e ≥ 3 are open
  (ROADMAP §7.3, M3), and for e = 2 both residues (§§3, 4.2) are non-empty as lists. They are not
  known to contain any V. Everything here is [P] and needs an independent check.

## 1. Statement

**Notation** (as in `PRODUCTS_SURFACE.md` §1).
* X = {Φ₁ = x₁, Φ₂ = x₂} is an irreducible complete intersection of dimension n − 2, and
  C := Z(F₁, F₂) with F_i := Φ_{i,top}. A *component* is an irreducible component C′ of C.
* W ⊆ (ℂ^×)ⁿ is a free irreducible surface, with Trop(W) a 2-dimensional fan. "Schön" gives
  regular ends at all cones of a unimodular refinement.
* At a real point ξ₀ ∈ C′ where C′ is smooth, L′(ξ₀) is a 2 × n matrix whose rows span the
  conormal of C′. Put:
  * R′(ξ₀) := (row space) ∩ ℝⁿ;
  * s := dim_ℚ(row space ∩ ℚⁿ);
  * (E): L′∘dlog has rank 2 on W;
  * (F): no rational vector in the row space;
  * w*: the coincidence value of a rational coincidence (§3 of `PRODUCTS_SURFACE.md`; Proposition
    BR of `BOUNDARY_EAC.md`).
* *Real type* at ξ₀ means dim R′ = 2. This includes isolated real points of components that are
  not real, where the tangent plane is real; there Lemma E₂τ (`PRODUCTS_SURFACE.md` §2a) also
  applies for n = 4.
* The *types* of a component:
  * **(N)** no real points other than 0;
  * **(S)** a real point that is a smooth point of C;
  * **(S′)** real points, all singular in C, some smooth on C′, with C generically reduced along
    C′;
  * **(T)** real points, all singular on C′;
  * **(M)** C non-reduced along C′.

  Types (S), (S′) and (T) assume C generically reduced along C′.

**Definition G₂ (good components).** A component is *existence-good* (EG) or *density-good*
(DG) if one of its rows below applies at some point. The chart and the density result are named.

| Type, data | EG if (chart) | DG if (density) |
|---|---|---|
| (N) | a contact on a maximal cone, isolated, at a regular end (Theorem E_m, via Corollary W′); or a face contact with (b), (E) on Γ_τ, and (F) or w* ∉ B (Corollary FG) [Gal] | E_m contact: always (Theorem Z_m, X free). FG contact: (I) or (ZR) (Theorems ZI, ZR) |
| any type, real points allowed | a contact on a maximal cone, isolated, at a regular end (Theorem E_m); for n = 4 also a ray contact, not a multiple of a real vector, with non-degenerate fold data (Corollary W₅ of `PRODUCTS_SURFACE.md` §2g) | always (Theorem Z_m, X free) |
| (S) or (S′), R′ = 0 | some maximal σ with L′V_σ invertible (Theorem E₂(a), Lemma E₂′) | always (Theorem Z_m) |
| (S) or (S′), R′ = ℝr, r irrational (rational r: see below the table) | L′V_σ invertible at a cone with the sign condition, which exists when r vanishes on no ray (Theorem E₂(b), Lemma E₂′); or, for n = 4, r vanishing on a ray and (q-deg) failing (Lemma E₂ρ), or (P′) failing (Lemma E₂π, Corollary W₈′) | always (Theorem Z_m) |
| (S), rational R′ = ℝq (s = 1, not real type), w* attained | (E) (Corollary GG); without Gallinaro when the remaining row is non-constant on a component of the fibre over w* where χ is submersive (Remark GG₁ of `BOUNDARY_EAC.md`) | (ZR) (Theorem ZR) |
| (S), as above, w* omitted | (E), (ν), h_D non-constant, in (β) after normalising κ ≡ 1, that is, Θ non-constant (Theorem LS₂(α) or (β); Lemma HD) | rank ker L ∩ ℤⁿ ≥ 2 with the analogue of (BC-ND) (Lemma PL, §4d); or ξ₀ rational, case (α) and (ρ) on one ray (Proposition Z_LS₂); or ξ₀ rational, case (β) and (D-free), X free (Proposition Z_LS₂β); or ξ₀ rational at an LS₂c corner with ζ ∉ ℝ (Proposition Z_LS₂c); or ξ₀ irrational, X free, case (β) with (D-free) or case (α) with (Seg), (ν₁), (D-free⁺) (Proposition Z_LS₂ι) |
| (S), real type, s = 0 | (E) (Corollary GG) [Gal] | (I) at ξ₀ (Theorem ZI), or (ZR) |
| (S), real type, n = 4, any s and w* | T(ξ₀) := T_{ξ₀}C′_ℝ meets the relative interior of a maximal cone σ, with ξ₀ ∉ span σ and the crossing transverse along C′_ℝ, (χ) (Lemma E₂χ of `PRODUCTS_SURFACE.md` §2g) | always (Theorem Z_m, X free) |
| (S), real type, s ≥ 1, w* attained | (E) (Corollary GG); without Gallinaro for s = 2, and for s = 1 under the condition of Remark GG₁ | (ZR) (Theorem ZR) |
| (S), real type, s = 1, w* omitted | (E), (ν), h_D non-constant, automatic for n = 4 and schön W by Lemma HD(a) (Theorem GC, then LS₂c or LS₂(α); for non-schön W on an snc compactification, Lemma NS) | rank ker L ∩ ℤⁿ ≥ 2, with (BC-ND) (Lemma PL; LS₂c in case (γ)); or ξ₀ rational and, on one ray, t ∉ ℚ or (ρ_c) at LS₂c, or (ρ) at LS₂(α) (Proposition Z_LS₂) |
| (S), real type, s = 2, w* omitted | the transversality conditions of Theorem BC₂ | a sheet plane through ξ₀ and (BC-ND) (Theorem Z_BC₂) |
| (T) | a non-degenerate contact of the tangent-cone quotient Q₁ (Lemma TC), for instance for almost every linear position when Q₁ has no real points | always at the resulting E_m contact (Theorem Z_m) |
| (M), real C′, a branch b of weight α ∈ (0, 1) (Lemma BI of `BRANCHES_M.md`; X irreducible) | a corner σ, regular or snc, with N_σ invertible and N_σ^{−1}Im Ω_b in the open positive quadrant (Theorem BP); by Lemma HL and Corollary BPB such a corner exists unless (B1) or (B2) of `BRANCHES_M.md` §9 | (NT_b) (Corollary ZB(a)), or X free (Corollary ZB(b)) |
| (M), as above, Im Ω_b on a ray half-line | a non-zero transverse Puiseux term of exponent > max(0, 2α − 1) and a star that is not S-flat (Proposition SO); curvilinear with F₂ real: α > 1/2, H_b ≠ 0 and r non-zero on a neighbour (Proposition SO₂) | not treated |
| (M), curvilinear, real C′, F₂ real, θ* > 0 | some corner with the sign condition and N(ξ̂) invertible (Theorem E⁺₂; Corollary E⁺₂′) | an edge root, simple or not, and (NT) (Corollary Z⁺₂), or X free (Corollary Z⁺₂′), via Corollary ZB |
| (M), curvilinear, r = ∇F₂ not real up to a scalar | a rotated leading vector off the ray half-lines, which holds unless arg(εω_b) ∈ {φ_ρ} for every ε ∈ R_b (Corollary NRN(b), Theorem BP) | as in the first row |
| (M), non-curvilinear: F₁, F₂ of the same order m ≥ 2 along C′ = Z(S₁, S₂), (TQ), c ≢ 0 | a root ω₀ of (#), isolated (automatic under (TQ)) of any multiplicity, with Im ω₀ off the image half-lines of the rays, and the normal projection proper on Trop(W) and injective on some cone (Theorem E⁺⁺₂, Lemma E⁺⁺₂, Proposition IR, Lemma HL; W schön) | (NT⁺⁺) (Corollary Z⁺⁺₂), or X free (Corollary Z⁺⁺₂′), at roots of any multiplicity (Corollary ZB) |
| (M), non-curvilinear: F₁, F₂ of orders 2 ≤ m₁ < m₂ along C′, (TQ), c₂ ≢ 0 | an isolated root line λ₁ of Q₁ and a corner with N^{−1}Im(r₀λ₁) in the open positive quadrant (Proposition UO, Proposition IR(b)) | X free (as Corollary Z⁺⁺₂′) |
| (M), non-curvilinear, any orders (also c ≡ 0, or (TQ) failing) | a weight α ∈ (0, 1) whose initial system has an isolated root W₀ ≠ 0 of any multiplicity, and a corner with N^{−1}Im W₀ in the open positive quadrant (Proposition NP, Lemma BIR); without an isolated root, the first row | X free (as Corollary Z⁺⁺₂′) |
| (M), weight ≤ 0 (curvilinear with (c), or non-curvilinear weight 0) | a branch of weight ≤ 0 with (E) and (F) or a non-exceptional value (Theorem B0, which contains Corollaries KS₂ and KS₂⁺ at roots of any multiplicity) [Gal] | (I) at ξ₀ and a simple root w₀ of g (Corollary Z_KS₂) [Gal]; otherwise Corollary Z_KS₂′, not re-proved on a branch |
| (M), weight ≤ 0, C′ in a rational hyperplane, s = 1, w*_b omitted | (ν_b), automatic when e₁ < 1, for instance at a root of g of multiplicity μ ≥ 2 with n₀ ≠ 0 and q ∉ ℂ∇F₂ (Lemma KSB); then Theorem GC and Proposition LSB | not treated |
| (S), (E) failing on an open set of real points of a real-type C′, r = 1 | always (Lemma CYL with Theorem PC) | a good ray of X′ × W′ along which the branch is unramified (U), with Theorem Z_m's hypotheses when the ray is end-type with Re γ₀ ≠ 0 (Proposition Z_CYL); or ramified with a log-Puiseux expansion, except at end-type rays with Re γ₀ ≠ 0 (Proposition Z_CYL′; automatic at rays of type (c1)) |
| same, r ≥ 2, case B | (B2) (Proposition D2_B), or dim π(C) ≤ n − r − 2 (Theorem QB) | (B2) (Proposition D2_B) |
| same, r ≥ 2, case A | a non-degenerate root of the RO₂ limit system, for instance by Lemma RO (Theorem RO₂); or r = 2 and a sheet of X over ℂⁿ/R_ℂ of growth e > 1, for instance if π(C) is not dense (Theorem QA) | rational ξ₀, (RO-D) and (RO-w) (Proposition Z_RO₂) |

* (b), (E), (F), B and the face charts are those of `FACE_KRONECKER.md` and `BOUNDARY_EAC.md`.
* (I), (ZR) and (N) are those of `DENSITY_IRRATIONAL.md`.
* (ν), h_D, (BC-ND), (NT), (B2), (RO-D) and (RO-w) are those of `PRODUCTS_SURFACE.md`.
* **The row R′ = ℝr also holds for rational r**, at every non-real-type point (s = 1). Neither
  Theorem E₂(b) nor Lemma E₂ρ (`PRODUCTS_SURFACE.md` §2a) uses irrationality, and both give E_m
  charts with density by Theorem Z_m, whatever w* is.
  * With w* omitted only the E₂ρ alternative can apply, since Lemma Q forbids strict sign changes.
    Then the rays in q^⊥ carry every sign change. So for n = 4 the LS₂(α), (β) row is needed
    only under (q-deg), or with L′V_σ singular at every cone with the sign condition.
  * With w* attained, this gives a chart without Gallinaro's theorem.
  * (q-deg): r kills the second fundamental form of C′ at ξ₀ (a flex of ℙ(C′), or r^⊥ ⊗ ℂ its
    osculating plane), or every ray in r^⊥ next to a ray off r^⊥ is a null direction of the form
    q of Lemma E₂ρ or lies on ℝξ₀.
  * (q-deg) shrinks to **(P)**: every ray v₀ ∉ ℝξ₀ in r^⊥ next to a ray off r^⊥
    has the branch of the projection of C′ from [v₀] at the image of ξ₀ real (Lemma E₂π,
    `PRODUCTS_SURFACE.md` §2b). Since R′ = ℝr occurs only on components that are not real, (P)
    says C̄′ ⊆ C′ + ℂv₀ for all these v₀.
  * A real projected branch is a wall (Corollary W₈′, `PRODUCTS_SURFACE.md` §2h),
    so (P) shrinks to **(P′)**: every such v₀ lies on ℝξ₀, or C′ lies in r^⊥ ⊗ ℂ with r = q
    rational, q·y tends to a constant −c′ along the end of X over C′, and e^{−c′} is omitted by
    s^q on the boundary curves Γ_ρ of those zero rays. The ray contacts there are wall contacts
    (Corollary FK1), so no Gallinaro theorem is used. With an omitted value too,
    by Theorem LS_W, unless (ν_W) fails; and in that rational case the rational rows of the
    table (Corollary GG, Theorem LS₂) apply at the real points as well.
* **The real-type rows at an isolated real point**, where C′ is not real near ξ₀ but its tangent
  plane is: for n = 4, Lemma E₂τ gives E_m charts with density by Theorem Z_m, whatever s and w*
  are, and without Gallinaro. The exceptions are ν_I = 0 (a 2-jet shared with the conjugate),
  ν_I on the image of a ray, and every cone meeting T_ℝ. Of these, ν_I = 0 is not an
  exception, since the first jet in which the curve and its conjugate differ decides (Lemma
  E₂τ⁺); ν_k on the image of a ray remains only if the next order μ lies on the same line (Lemma
  E₂τ′); and by Lemma E₂π only if the branch projected from that ray is real or the star there
  is flat. So the real-type rows below are needed
  for n = 4 only at components that are real near ξ₀, and in those cases.
  * At such a component they are needed only if no real tangent plane T_ξC′_ℝ
    crosses the relative interior of a maximal cone transversally (Lemma E₂χ) and every non-real
    contact of C′ is degenerate (Corollary W₅, `PRODUCTS_SURFACE.md` §2g). Gallinaro's theorem
    then enters only there.
* In every row that asks for (ν), (ν⁺) with (u-dom) suffices for existence (Theorem LS₂⁺,
  `PRODUCTS_SURFACE.md` §4a); (ν⁺) alone suffices, except at corners with ζ ∉ ℝ
  (Proposition UD), and (ν⁺) holds at generic real points of real-type components for free X,
  and for n = 4 off special directions (Lemma NC).

> **Theorem M2_P [P].** Let V = X × W be free and rotund, with W a free irreducible surface and
> X ⊆ ℂⁿ an irreducible complete intersection of dimension n − 2.
> * (1) If some component of C is existence-good, V has infinitely many exponential points.
> * (2) If some component of C is density-good, the exponential points of V are Zariski dense
>   in V.
>
> Rows marked [Gal] are conditional on Gallinaro's Theorem 8.8. The rows that use Theorem PS
> hold for every free W, with corners, boundary curves and coincidence divisors read on an snc
> compactification W̃ (Theorem PSR, Lemma QR, Theorem GCR and Proposition TD of `SNC_REAL.md`).
> The E_m-type rows, Theorem E₂(b) and regular ends hold with Trop(W) given the fan structure
> Σ̃ of W̃ (Lemma RF, Proposition TE there). At the finitely many interior rays of Σ̃ they have
> the exceptions listed after Proposition TE, which almost every linear position avoids.

*Proof.* Each row is the cited result; §2 checks the hypotheses branch by branch. Density at one
chart suffices: a polynomial that vanishes at all exponential points vanishes at those of the
chart, hence on V. ∎

> **Corollary M2g (almost every linear position) [P].** Let W ⊆ (ℂ^×)ⁿ be a free schön surface,
> and X₀ = {Φ = x} ⊆ ℂⁿ a free irreducible complete intersection of dimension n − 2 whose cone C
> is generically reduced. For almost every g ∈ GL_n(ℂ), with gX₀ free, the exponential points
> of (gX₀) × W are Zariski dense.

*Proof.*
1. **Cosets.** Write GL_n(ℂ) as the union of the cosets GL_n(ℝ)·g. The property "gC has no real
   points" is constant on each coset, since A(gC) ∩ ℝⁿ = A(gC ∩ ℝⁿ) for real A. By Fubini over
   this fibration, it suffices to show that almost every element of almost every coset is good.
2. **Cosets without real points.** Corollary G_Z (`DENSITY_EM.md`) gives density for almost
   every A ∈ GL_n(ℝ), applied to the cone gC.
3. **n ≤ 4: real points are negligible.** Consider the incidence
   {(g, [ξ]) ∈ GL_n(ℂ) × ℝP^{n−1} : g^{−1}ξ ∈ C}.
   * For fixed [ξ] the condition has real codimension 4 in GL_n(ℂ), since C has complex
     codimension 2. So the incidence has real dimension 2n² − 4 + (n − 1).
   * This is < 2n² for n ≤ 4. So the g with gC ∩ ℝⁿ ≠ {0} form a null set, and step 2 covers
     almost every g.
4. **n ≥ 5 with real points: Theorem E₂(a).**
   * For almost every g, g·C_reg meets ℝⁿ transversally, in real dimension 2(n − 2) − n = n − 4,
     and g·Sing C meets it in dimension ≤ 2(n − 3) − n = n − 6. So the generic real points of gC
     are smooth points of gC, as soon as g·C_reg has real points at all.
   * *Added in the check of `SURFACE_FIBRES.md` §4.* That g·C_reg has real points whenever gC
     has non-zero ones, for almost every g, needs an argument: it is Lemma RP there (a
     rank-one perturbation makes a nearby regular point real, so the exceptional set of g is
     semialgebraic with empty interior). Lemma RP also makes the next item precise.
   * At a smooth real point the row space is a complex 2-plane in (ξ₀^⊥)_ℂ, by Euler. The planes
     that meet ℝⁿ have real codimension n − 4 ≥ 1 in the space of such planes, and varying g
     moves the row space through all of them. So for almost every g the real points with
     R(ξ₀) ≠ 0 form a proper subset of the real locus, and R(ξ₀) = 0 at its generic points.
   * For almost every A ∈ GL_n(ℝ) some maximal cone σ has L(ξ₀)V_σ invertible.
   * Theorem E₂(a) gives an isolated E_m contact with Re ω in the open negative orthant. Theorem
     Z_m applies: (d) holds because C is reduced at ξ₀, and (e) because gX₀ is free. ∎

* The freeness of gX₀ fails only on a countable union of proper subvarieties of GL_n(ℂ), as for
  Corollary G_Z.
* At a K-generic parameter of a Bays–Kirby family, "almost every g" can be replaced by the
  Zariski-open conditions that the proof uses, exactly as in the transfer remark after
  Corollary G_Z. These are regularity of the end, isolatedness, invertibility of L(ξ₀)V_σ, and
  R(ξ₀) = 0.
  * What is not Zariski-open is whether gC has real points. That is a semi-algebraic condition.
    Both of its outcomes are covered.

> **Corollary M2g_ℝ (real X) [P, Gal].** Let W be free and schön, and X₀ free with real
> coefficients. Suppose C has a real-type component C′ along which it is generically reduced, so
> that the generic real points of C′ are smooth points of C. Then for almost every A ∈ GL_n(ℝ),
> with AX₀ free, the exponential points of (AX₀) × W are Zariski dense.

*Proof.*
* For almost every A, the generic real points ξ₀ of AC′ have ℚ-independent coordinates. This is
  (I), and it implies (F) (`DENSITY_IRRATIONAL.md`, Lemma 1).
* (E) holds for almost every A. It says dlog(T_sW) ∩ A·ker L(ξ₀) = 0 at generic s. Since
  ker L(ξ₀) is the complexification of a real (n − 2)-space in real type, a generic real A makes
  it meet the complex 2-plane dlog(T_sW) only in 0. So (E) fails only on a proper closed subset
  of GL_n(ℝ).
* Corollary GG gives the chart, and Theorem ZI gives density. ∎

## 2. The case analysis, checked

### 2.1 Freeness and rotundity
* V = X × W free means X additively free and W free (not in a coset of a proper subtorus).
* Rotundity is a real condition for surfaces (Proposition RS). It fails exactly for cylinders
  X + R = X with W fibred over a curve in exp(R) cosets. Then Lemma CYL reduces to a smaller
  product when W is R-invariant.
* Neither existence chart uses rotundity directly. It enters through (E) and through the cases
  of Lemma D2.

### 2.2 Components without real points (type N)
* Corollary W′ (ROADMAP §4.4): Theorem W needs only a cone of pure dimension n − 2 without real
  points. So it gives contacts at such a component even when other components have real points.
* A contact on a maximal cone that is isolated, at a regular end, is Theorem E_m. Density is
  Theorem Z_m: (c) is the isolated root, (d) holds because C is generically reduced along the
  component, and (e) holds because X is free.
* A contact on a lower face is Corollary FG, under (b), (E) on Γ_τ, and (F) or w* ∉ B. Density
  there is Theorem ZI under (I) and Theorem ZR under (ZR).
* Left: non-isolated contacts, contacts at non-regular ends, and face contacts failing (b), (E)
  or (F)/w* ∉ B. These are (S1) of `PRODUCTS_SURFACE.md` §2. For n = 4, Lemma W₄
  and Corollary W₄′ (§2f there) push ray contacts into maximal cones and leave only
  Trop(W) meeting Re(C′) only on rays, at degenerate fold points, and the hyperplane and ruling
  cases. By Lemma W₆ (§2h there), at a fold the image of Re contains the closed
  half-space of its tangent hyperplane, and at a cusp or a generic real tangent plane it is a
  neighbourhood, so such ray contacts push contacts into a neighbouring cone. Corollary W₆′
  leaves only blocked cones, or contacts on finitely many rays that are all singular, of corank
  one with κ = 0 and no cubic term, or with a real tangent plane and a real second fundamental
  form, with one touching not removable (Proposition W₆, a variant of Theorem A).

### 2.3 Smooth real points of C (type S)
* Theorem PS (§4c) lists one chart for every value of (R, s, real type, w* attained or omitted).
  The table rows are those of Theorem PS, with density added.
  * Rows E₂(a), E₂(b): E_m charts, density by Z_m.
  * Rows GG: Kronecker charts [Gal], density by ZI under (I) and ZR under (ZR).
  * Row LS₂(α)/(β), (T2) case: density only through Lemma PL, when ker L ∩ ℤⁿ has rank ≥ 2.
    For n = 4, off (q-deg), Lemma E₂ρ gives E_m charts at the same points, with
    density by Theorem Z_m; and off (P′), Lemma E₂π and Corollary W₈′.
  * Row GC, case (γ): Theorem GC gives a good corner (LS₂c) or case (α). Density only through
    Lemma PL with a rank-2 rational kernel.
  * Row BC₂: density by Theorem Z_BC₂.
* **The (I) remark.** In real type with s = 0, Corollary GG holds at every smooth real point with
  (E). (I) holds at generic real points of C′ unless C′_ℝ lies in a rational hyperplane. In that
  case q vanishes on C′, so s ≥ 1 at every real point.
* (E) failing at every smooth real point is §2.5.

### 2.4 Real points singular in C (types S′, T, M)
* **(S′)** Lemma E₂′ is Lemma E₂ with the component's own equations. The contacts it produces
  fill a maximal totally real piece of C′, so they avoid the other components, and Theorem Z_m
  applies.
* **(T)** Lemma TC: a non-degenerate contact of the tangent-cone quotient Q₁ deforms to a contact
  of C′. Theorem W in the quotient gives one for almost every linear position when Q₁ has no real
  points. Otherwise the argument iterates, and it ends either at a cone without real points or
  at real-type data at first order.
* **(M), the branches** (`BRANCHES_M.md` §1). Near a generic real point of C′, X is the union of
  m_{C′} Puiseux graphs over C′ (Lemma BI), each with a weight α_b < 1 and a leading vector
  Ω_b. This replaces the initial systems below: their roots are the leading vectors of branches,
  and every isolated root is one (Lemma BIR).
  * α_b > 0: Theorem BP gives points at every corner with N_σ^{−1}Im Ω_b in the open quadrant,
    and Corollary ZB gives density under (NT_b), or for free X. Such a corner exists unless the
    projection is improper or every rotated Im(εΩ_b) lies on the image half-line of a ray
    (Lemma HL, Corollary BPB); then Propositions SO and SO₂ decide at the second order.
  * α_b ≤ 0: Theorem B0 [Gal] on the branch equation of Lemma NF, and at an omitted rational
    coincidence Proposition LSB, with first coincidence exponent e₁ ∈ (0, 1].
* **(M) curvilinear.**
  * θ* > 0: Theorem E⁺₂ gives points at a corner with the sign condition, and Corollary Z⁺₂
    density under (NT). Without (NT), Corollary Z⁺₂′ gives density for free X, through the face
    case of Theorem Z_m with intermediate terms (Proposition Z_m′, `DENSITY_EM.md` §5). Both hold
    at multiple edge roots (Corollary ZB). A non-real reduced normal is covered by Theorem BP
    unless the arguments of the edge roots satisfy the identity of Corollary NRN(b).
  * The blind case: Corollary KS₂ [Gal], and at roots of any multiplicity Theorem B0. Density is
    Corollary Z_KS₂, under (I) and at a simple root w₀ of g. The KS₂ limit system is a smooth
    family over ε near A_{w₀}, so Theorem ZI applies with L := (g′(w₀)ℓ₁; ℓ₂). Without (I), or at
    multiple roots, Corollary Z_KS₂′ gives density by the limit-set argument of Theorem Z_GK,
    unless the coincidence is rigid. With an omitted rational coincidence at a root of
    multiplicity μ ≥ 2 and n₀ ≠ 0, the branches drift at exponent 1/μ (Lemma KSB), and
    Proposition LSB applies without a next-order condition when q ∉ ℂ∇F₂.
  * For m = 2 the two cases are exhaustive (Lemma E⁺₂(d)).
* **(M) non-curvilinear** (both F_i singular along C′).
  * *Same order m with (TQ) and c ≢ 0:* Theorem E⁺⁺₂ (`PRODUCTS_SURFACE.md` §2e). The leading
    system (#) is square and homogeneous at the scale K^{1−1/m}, and Lemma E⁺⁺₂ finds the corner
    by the degree argument, so no sign condition is needed. Under (TQ) every root of (#) is
    isolated, and simplicity is not needed (Proposition IR). Density is Corollary Z⁺⁺₂ under
    (NT⁺⁺), at roots of any multiplicity (Corollary ZB).
  * *Unequal orders*, (TQ) failing, or c ≡ 0 on C′. Unequal orders with (TQ) and c₂ ≢ 0 are
    Proposition UO (`PRODUCTS_SURFACE.md` §2e), at an isolated root line of the lower-order form,
    with density as in Corollary Z⁺⁺₂′ for free X. More generally, Proposition NP covers every
    weight α ∈ (0, 1) whose initial system has an isolated non-zero root, and Corollary KS₂⁺
    [Gal] covers weight 0 at isolated roots of G (Proposition IR). Without an isolated root at
    any weight, the branches of the first bullet take over (Theorems BP and B0).

### 2.5 (E) failing (D2)
* Lemma D2: on a real-type component where (E) fails on an open set of real points, one rational
  R serves them, C′ + R_ℂ = C′, W is fibred by free curves in T_R-cosets, and X′ = π(X) is
  ℂ^{n−r} (case A) or a hypersurface (case B).
* r = 1 is Lemma CYL with Theorem PC (existence). Density is Proposition Z_CYL, under (U) at a
  good ray of X′ × W′ (with Theorem Z_m's hypotheses at end-type rays with Re γ₀ ≠ 0), and
  Proposition Z_CYL′ at ramified branches with a log-Puiseux expansion (all rays of type (c1)),
  except end-type rays with Re γ₀ ≠ 0.
* r ≥ 2, case B: Proposition D2_B, with density, under (B2); existence without (B2) if
  dim π(C) ≤ n − r − 2 (Theorem QB of `STRUCTURE_QUOTIENT.md`).
* r = 2, case A: existence if some sheet of X over ℂⁿ/R_ℂ grows faster than linearly, for instance
  if π(C) is not dense (Theorem QA there).
* r ≥ 2, case A: Theorem RO₂ at a divisor E of an snc compactification with v_E ∈ R, horizontal
  over W′; such an E always exists (Lemma OD and Proposition TD of `SNC_REAL.md`). Lemma RO
  gives the root when c̃ is affine with a ∉ ℝ², and Proposition Z_RO₂ gives density at rational
  ξ₀.
* Left: c̃ constant along the orbits (for C′ = R_ℂ, as for n = 4, Lemma D2₀ and Proposition D2₀⁺
  settle existence: no points if e^{−b₀} ∉ W′, infinitely many if e^{−b₀} ∈ W′, up to degenerate
  cases), non-affine c̃ without a root, both only where Theorems QA and QB do not apply (r ≥ 3 in
  case A, or π(C) too large because of other components), and r = 1 density at ramified end-type
  rays with Re γ₀ ≠ 0 (degenerate E_m contacts).

### 2.6 What the check found
* **Density at r = 1 (Lemma CYL).** Theorem PS's table has no density entry there, since Lemma
  CYL transfers existence only.
  * Proposition Z_CYL (`PRODUCTS_SURFACE.md` §1) gives the density, except in the cases of §3
    item 7. Along a lifted ray,
    e^{y_R} = e^{γ₀𝔪}·(tame). The three cases are separated by growth (Re γ₀ ≠ 0), by frequency
    (γ₀/2πi irrational), and, for a rational slope, by a modified ray curve of rational direction
    with Ax's theorem and freeness of X and W′.
* **Density at KS₂ points.** Corollary Z_KS₂ (`PRODUCTS_SURFACE.md` §2c), at simple roots with
  (I); Corollary Z_KS₂′ without (I) and at multiple roots of g (§3 item 6).
* **Consistency: the rational rank-one rows.** With R = ℝq rational and w* omitted, Lemma Q says
  that q changes sign on no 2-cone, so Theorem E₂(b) is blind there. Theorem PS therefore sends
  this case to LS₂, as the table does. With w* attained, Corollary GG applies. The
  blindness is only at first order. For n = 4, Lemma E₂ρ finds E_m contacts at the cones next to
  the rays in q^⊥, unless (q-deg), and Lemma E₂π with Corollary W₈′ unless (P′).
* **Consistency: types (S′) and (T) need C generically reduced along C′.** Otherwise the component
  is of type (M). Theorem Z_m's (d) is used only there.

## 3. The residue

A product X × W, free and rotund, with W a free surface, can fail to be covered by Theorem M2_P
only if every component of C is bad. A component is bad only through one of these failures; §3a
says how far each is narrowed for n = 4.
1. **(N)** degenerate contacts: non-isolated, at non-regular ends, or face contacts without (b),
   (E) or (F)/w* ∉ B. This is (S1) of `PRODUCTS_SURFACE.md` §2. Contacts on the lower cones of
   a log resolution of W count here. On the snc compactification of Lemma NS, Corollary W₆′
   holds at resolution rays as at rays of Trop(W), Lemma W₈ holds per boundary divisor, also
   when its boundary curve is a coset (Lemma WD of `NONSCHON_N4.md`), and Theorem LS_W holds at
   independent corners; at a dependent corner (a node of the boundary over one ray) Theorem LSD
   there replaces it. For n = 4 and X free none of these is an obstruction (Lemma PIN there).
2. **(S), (S′)** degenerate sign or invertibility data: L′V_σ singular at every admissible cone,
   or r vanishing on a ray at every real point. For R′ = 0 the first can happen only if a ray of
   Trop(W) lies in ker L′ (Lemma EI, `PRODUCTS_SURFACE.md` §2a). On a real-type component that
   forces C′ + ℂv_ρ = C′, which is the setting of Theorem RO₂. For R′ = ℝr it happens at a
   sign-changing cone σ iff span σ ∩ r^⊥ ⊆ ker L′. With Gallinaro's theorem (Corollary GG₀,
   `PRODUCTS_SURFACE.md` §2i) this item and item 5 matter only at points with s ≥ 1: at a smooth
   real point with no rational vector in the row space, Corollary GG applies under (E), and
   Lemmas EF and CYL otherwise, whatever dim R. At a single smooth real point, the invertibility
   of L′V_σ can be replaced by (Iso_σ): ξ is isolated in C ∩ (ξ + span_ℂσ) (Lemma E₂ᶠ of
   `GLOBAL_N5.md`; Theorem E_m needs only an isolated root). On an open set of real points the
   two conditions agree, so this matters at the real points of non-real components. For n = 5
   and R′ = 0, (S) at a point needs ±ξ on a ray of Trop(W) whose deletion disconnects the graph
   of rays and maximal cones (Corollary E₂ᶠ₅ there).
3. **Rational coincidences with omitted values** (real type; the charts of Theorem LS₂ and its
   variants, `PRODUCTS_SURFACE.md` §4).
   * Existence: Proposition UD (§4a there), and at corners with ζ ∉ ℝ Proposition UD_c, give the
     chart unless (CC) fails, the boundary data are constant, or the BC₂ data degenerate. On a
     rational plane with (E) and a constant coincidence value nothing is left for free X, for
     every n (Corollary KD₅ of `GLOBAL_N4.md`). Failure
     of (ν) alone is Theorem LS₂⁺. For free X, (ν⁺) fails at no point of an open set of real
     points of a real-type component (Lemma NC). Constant boundary data means h_D constant in
     case (α) and Θ := κe^{−kh_D/λ} constant in case (β) (Lemma HD). Case (α) then needs n ≥ 5
     or D not embedded in O_ρ, and case (β) needs (D-free) to fail.
   * Density at s = 1 when ker L ∩ ℤⁿ has rank one. At rational ξ₀ rays suffice: case (α) under
     (ρ) and the real corner charts with t ∉ ℚ (or (ρ_c)) are Proposition Z_LS₂; corner charts
     with complex ζ, which spiral, are Proposition Z_LS₂c; case (β), where the sheets drift, is
     Proposition Z_LS₂β under (D-free) (§4d there, Lemmas UF and RK). At irrational ξ₀, segments
     along rational approximations give cases (α) and (β) (Proposition Z_LS₂ι, under (Seg), (ν₁),
     and (D-free⁺) in case (α)). Left: these conditions failing, and the real corner charts at
     irrational ξ₀.
4. **Coincidence values in B** that are attained but exceptional (Proposition BR). At points not
   of real type Theorem E₂(b) gives charts whatever w* is, so there this item matters only inside
   item 2.
   * s = 1: only fibres over w* that are non-reduced along every component are left. There
     Proposition LSᵢ (`PRODUCTS_SURFACE.md` §4) gives the chart when h_F is non-constant and (ν⁺)
     holds; h_F constant forces F into a coset of a subtorus. Reduced components with h_F
     non-constant are Corollary GG without Gallinaro (Remark GG₁).
   * s = 2: only curves F in positive-dimensional fibres of χ in W are left. Proposition BC₂ᵢ
     (§4b there) gives the chart where the leading direction [g] of log(χ/w*) along F meets the
     frozen direction [ν], an isolated condition. On a rational plane with a constant coincidence
     value nothing is left for free X, for every n (Corollary KD₅ of `GLOBAL_N4.md`), and a moving
     value is Corollary RP₂ for n = 4 and Corollary RPₙ of `GLOBAL_N5.md` for every n. A component
     with s = 2 on an open set of real points is such a plane (the remark after Corollary KD₅).
5. **(T)** iterated tangent cones that end in real-type data at first order, and degenerate
   contacts at the last level.
6. **(M)** real non-reduced components that are not rational planes, where every branch at
   infinity is blind (`BRANCHES_M.md` §9): either every branch of weight ≤ 0 lies over a
   rational hyperplane with a constant coincidence value w*_b, attained with only non-reduced
   fibre components or omitted with e₁ = 1 and (ν_b) failing (at a multiple root of g this needs
   n₀ = 0 or q ∈ ℂ∇F₂); or all branches have positive weight and, along an arc, the normal
   projection is improper or injective on no maximal cone, or every rotated leading vector lies
   on the image half-line of a ray and Proposition SO (and SO₂ in the curvilinear real case)
   fails there. Non-real reduced normals leave only the argument identity of Corollary NRN(b).
   Weight 0 with (F) failing and w* ∈ B is as before (under (F), Lemmas EF and CYL replace (E);
   the branch equation then has the form of `PRODUCTS_SURFACE.md` §3, and the s ≥ 1 rows apply,
   by Lemma NF and Corollary RTB). Density at KS₂ points at rigid coincidences ((H4) of Theorem
   Z_GK failing), and at the points of Propositions SO, SO₂ and LSB, is open. Density at the
   points of Theorem BP is Corollary ZB, under (NT_b) or for free X; at KS₂ points without (I)
   or at multiple roots of g it is Corollary Z_KS₂′, by limit sets.
7. **D2** r = 1 density when every good ray is end-type with Re γ₀ ≠ 0 at a ramified point, or
   ramified without a log-Puiseux expansion (Propositions Z_CYL and Z_CYL′ cover the rest). For
   r ≥ 2: c̃ constant along the R-orbits (the two-scale core, Lemma D2₀, Proposition D2₀⁺ and,
   at non-reduced planes, Corollary PN₁ of `MULT_PLANES.md`), non-affine c̃ without a root, and the
   density of line fibres in case B with a constant rational direction (for every free W,
   Proposition TD of `SNC_REAL.md`). Existence holds in case A with r = 2 when π(C) is not dense,
   and in case B when dim π(C) ≤ n − r − 2 (Theorems QA, QB of `STRUCTURE_QUOTIENT.md`). For n ≥ 5
   (`GLOBAL_N5.md` §§2–4): the cylinder directions are minimal fibration subspaces, two of which
   span ℝⁿ (Lemma FPₙ); if every component is a cylinder they share one R and C = π⁻¹(D) (Theorem
   SR), which happens with every chart of §1 blind (Example SR₅); then Theorems QA and QB give
   points, except in case A with r ≥ 3, which is left (Question QW of `STRUCTURE_QUOTIENT.md`).

I know no product in the residue, and I do not show that it is empty. By Corollary M2g it is a
null set in the space of linear positions, for every X₀ with a generically reduced cone and every
free schön W. By Lemma NS this holds for every free surface W, schön or not.

### 3a. The residue for n = 4

For n = 4, X is a surface in ℂ⁴ and C is a cone over a curve in ℙ³. The results are in
`PRODUCTS_SURFACE.md` §§2a–2i and 4. Theorem H (§2i there) is global on C′ and does most of the
work: for existence, the local items 2–5 matter only at a component with a real point ξ such that
±ξ ∈ Trop(W), at a dividing real component outside Corollary H₄, or in a real hyperplane.

| Item of §3 | For n = 4 |
|---|---|
| 1. (N) | Good for free X (Theorem H, Lemma RH, Corollary H′). The contacts at non-real points carry a 1-cycle in the circle bundle of C′ (Lemma H), and in a real hyperplane they form an arc over a ray (Lemma RH). For X not free, bad only in a rational hyperplane crossed by no maximal cone of Trop(W), with an omitted value, c′ constant and (ν_W) failing at every ray of it with a neighbour off it |
| 2. sign or invertibility data | R′ = 0 does not occur. A point not of real type is bad only if r vanishes on a ray, with (q-deg) (Lemma E₂ρ) and (P′): every zero ray with neighbours on both sides of r^⊥ lies on ℝξ₀, or C′ lies in the rational hyperplane r^⊥ ⊗ ℂ with q·y tending to a constant along the end of X over C′ and that value omitted on the boundary curves (Lemma E₂π, Corollary W₈′); and every cone with the sign condition (at most two, Lemma E₂X) has ξ₀ in its span |
| 3. omitted rational coincidences | Off real type, Lemma E₂ρ gives E_m charts with density unless (q-deg), so this matters only inside item 2. In real type: (ν⁺) fails only on the special directions of Lemma NC(b); (u-dom) is needed only at corners with ζ ∉ ℝ (Proposition UD); case (α) never has h_D constant, and some corner or coincidence divisor of an snc compactification always carries a chart, for every free W (Theorem GCR of `SNC_REAL.md`); in case (β), Θ is constant only at a coincidence coset, and then a neighbouring coincidence curve takes over unless all of them form a chain of cosets sweeping a half-plane of Trop(W) (Lemmas HD, DD). At isolated real points of non-real components, Lemmas E₂τ, E₂τ⁺, E₂τ′, E₂π, E₂π′ and Corollary W₈′ give charts unless ν_k lies on the image of a ray whose star lies in span(ξ₀, v_ρ) or is flat with j_b = j₀, or from which the projected branch is real with C′ in H_ρ ⊗ ℂ. At real components, Lemma E₂χ and Corollary W₅ give them unless no real tangent plane crosses a relint σ transversally and every non-real contact is degenerate. s = 2 components are rational planes, the rigid case of Theorem BC₂ |
| 4. coincidence values in B | Off real type only inside item 2. In real type as in item 3 for the places; then for s = 1 only non-reduced fibres where F is a coset of a 1-dimensional subtorus, or (ν⁺) failing (Proposition LSᵢ, Remark GG₁); for s = 2 only curves of χ⁻¹(w*) along which the leading direction of log(χ/w*) is constant and misses the frozen one (Proposition BC₂ᵢ); at a rational plane none for free X (Corollary KD₄ of `GLOBAL_N4.md` §4 for a constant coincidence value, Corollary RP₂ for a moving one) |
| 5. (T) | Every branch at a real point is non-real. Lemma E₂β gives charts unless every branch has degenerate first-order data (r_B vanishing on a ray, or a real tangent line). Lemmas E₂τ⁺, E₂κ⁺, E₂π, E₂π′ and Corollary W₈′ then decide at every order, smooth or singular: a branch is bad only if every cone meets its real tangent plane, or each of its half-branches has its leading direction on the image of a ray whose star lies in span(ξ₀, v_ρ), or is flat with j_b = j₀, or from which it projects to a real half-branch with C′ in H_ρ ⊗ ℂ |
| 6. (M) | At a real non-reduced component that is not a rational plane, every branch of positive weight gives points unless its rotated leading vectors lie on ray half-lines (Theorem BP, Lemma HL, Corollary BPB) and the second order fails (Propositions SO, SO₂); every branch of weight ≤ 0 gives points unless C′ lies in a rational hyperplane with a constant w*_b and (A1) or (A2) of `BRANCHES_M.md` §9 (Theorem B0, Corollary RTB, Proposition LSB, Lemma KSB). Simplicity of roots is never needed (Proposition IR). Rational planes as in §3. Non-real components, and real ones without a real arc, are good outside blind arcs of ray contacts at every multiplicity (Theorems HM, HRM, Corollary HM₁ of `MULT_GLOBAL.md`: a ray contact splits into m roots, one of which leaves the face on the corner side by balancing); rational planes with (E) are good unless every branch of X over the plane is of kinds (R1)–(R3) (Theorem KDM there) |
| 7. D2 | r = 1 is existence-good (Lemma CYL). For r = 2, C′ = R_ℂ. Reduced along C′ (y′ pinned): the two-scale core is empty if e^{−b₀} ∉ W′ (Lemma D2₀) and infinite if e^{−b₀} ∈ W′ (Proposition D2₀⁺, at a zero of any order: Corollary PN₁ of `MULT_PLANES.md`), outside fibres of T_v-cosets in the zero direction. Non-reduced along C′: on the pinned sheets the same holds sheet by sheet (Proposition PN, Corollary PN₁ there), and a moving pinned value gives points when e^{β₀} meets W′ at a non-real direction (Proposition PN₂ there); on the unpinned sheets (y′ ≍ \|z\|^θ, 0 < θ < 1) the plane is good, with ≫ R^{1+θ} points, unless (U1)–(U3) of Corollary UP₄ or (T5) of Proposition UP_ℝ fail (`MULT_UNPINNED.md`). The unpinned sheets matter only if their leading coefficients have constant direction (Corollary QU of `STRUCTURE_QUOTIENT.md`). Left: those cases, and non-affine c̃ without a root, for every free W (Proposition TD of `SNC_REAL.md`). Not every component is of this kind when C is generically reduced (Lemma G4); a cone made of D2 planes is C = m·Π_ℂ, m = deg X ≥ 2 (Lemma G4m of `MULT_PLANES.md`), and then X × W has points (Corollary QM₄ of `STRUCTURE_QUOTIENT.md`) |

**Where n = 4 stands.** Let C′ be a component of C along which C is generically reduced;
otherwise it is of type (M), item 6, and is treated at the end of this subsection.
* **The condition (S).** Call a real branch of ℙ(C′) even if it lifts to a closed curve in S³
  (an isolated real point always does). C′ satisfies (S) if every real branch is even and has a
  lift that misses Trop(W); at an isolated real point ξ this means ξ ∉ Trop(W) or
  −ξ ∉ Trop(W). Components without real points satisfy (S). Call a real C′ dividing if its real
  locus divides its normalisation into two halves.
* **C′ not real, under (S) (Theorem H, Corollary H′).** C′ gives exponential points, by Theorem
  E_m or Lemma W₈ and without Gallinaro, unless it lies in a real hyperplane H ⊗ ℂ.
  * The proof is global on C′. The contacts at non-real points must carry a 1-cycle in the circle
    bundle (Lemma H). An infinite contact set over one ray makes the projection from the ray
    real, and its contacts are walls (Lemma W₈). Otherwise the cycle is a fibre over a planar
    ruling, along which Lemma H forces contacts in a neighbouring cone.
  * **The real hyperplane case (Lemma RH, Corollary H′).** Projecting C′ from a real direction v
    of H gives an arc of non-real contacts over ±v, unless v is *exceptional*: C′ a plane
    through v, or C′ real with every real line through [v] meeting ℙ(C′) in real points only
    (then C′ is dividing). On an arc over a ray of H with a neighbour off H, Lemma W₈ applies,
    or Theorem LS_W⁺ for free X; at a point where a maximal cone crosses H, Theorem E_m. So C′
    is good, for free X, unless every such *relevant* direction is exceptional. Relevant
    directions exist for free W. Neither (S) nor the real points enter.
  * So a component without real points is good for free X, and a non-real one with real points
    is bad in a real hyperplane only if it is a plane through a real v₀ with every relevant
    direction on ℝv₀. Then the slice of Trop(W) by {φ = 1}, projected along v₀, is a compact
    balanced graph, so it has no edges: every cone off H has v₀ in its span, W is invariant
    under T_{v₀} (Lemmas RL, LIN), and Lemma CYL gives the points (Lemma AH when X maps onto a
    plane modulo ℂv₀).
  * Density: Theorem Z_m at the E_m points, and as for face contacts at the wall points.
* **C′ not real, (S) failing, in no real hyperplane.** Some real point ξ has ±ξ ∈ Trop(W). (In
  a real hyperplane the previous bullet applies, (S) or not.) C′ is bad only if, at every real
  point and every branch, every maximal cone of Trop(W) meets every tangent limit plane (the
  planes P with ξ ∈ P ⊆ Re T, T the tangent plane of the branch; Corollary H₂, any number of
  such points). Near ξ the planes P_z reach a tangent limit plane with both orientations, and
  the linking pairing with a transverse cone is linear and positive.
  * At a branch with T not real this means that every cone has ξ in its span or lies in Re T.
    That forces ±ξ ∈ Trop(W) and makes W invariant under the torus T_ξ (Lemma LIN, projecting
    Trop(W) along ξ), and then X × W reduces to a surface times a curve in n = 3, where Theorem
    PCZ gives the points (Lemma CYL; Lemma AH if X maps onto a plane modulo ℂξ).
  * With T real it means span σ ∩ Re T ≠ 0 for every maximal cone σ; for rational Re T, W is
    then fibred by curves in cosets of T_{Re T}. At a smooth point with T real and odd first
    non-real order k (Lemma E₂τ⁺) the planes through ξ in Re T + ℝν_k are reached with both
    orientations too, and Lemma LIN applies again: only even k is left there.
  * For even k the boundary loop of Lemma H at ξ is a thin band. Its term vanishes when
    Re g₂(p) ≠ 0 and no edge of Γ lies on the half circle Σ⁻ of span(p, Re g₂(p)) through
    −Re g₂(p) (Corollaries H₅, H₅⁺); for k ≥ 4 generic third- and fourth-order terms make it
    vanish there too, and for k = 2 the loop winds once around each such edge. If every point
    where (S) fails is of that kind, Lemma H's relation gives a contradiction. The relation holds
    over ℤ, so the sum of the boundary classes is divisible by deg ℙ(C′) ≥ 2 (Corollary H₆).
  * At such points the local lemmas (E₂X, E₂ρ, E₂τ, E₂τ⁺, E₂κ⁺, E₂β, E₂π, E₂π′, Corollary W₈′,
    Theorem LS_W) still give charts, except when R_B = ℝr_B with every two-sided zero ray on ℝξ₀
    and every cone with the sign condition containing ξ₀ in its span; when R_B has dimension 2
    and every cone meets the real tangent plane; or when every half-branch has its leading
    direction on the image of a ray whose star lies in span(ξ₀, v_ρ), or is flat with
    j_b = j₀, or with C′ in a real hyperplane through the ray.
* **C′ real, not dividing (Corollaries H₃, H′).** Good for free X, whatever its real points. Off
  real hyperplanes, conjugation maps a fibre of the circle bundle onto the same great circle with
  the opposite orientation, and the two fibres are joined off the contacts. In one, C′ has no
  exceptional direction.
* **C′ real and dividing.** Good if an isolated real point has a transverse tangent limit plane
  (Corollary H₂). In a real hyperplane, good for free X unless it is hyperbolic with respect to
  every relevant direction (Corollary H′; the light cone with timelike relevant rays, the blind
  spot (B) of Theorem P for curves one dimension up), or a real plane. Otherwise, good if every
  real branch is even with a lift off Trop(W) that is null-homologous in S³ ∖ Γ, and every
  isolated real point satisfies (S) (Corollary H₄). In the remaining cases (an odd real branch,
  as every real component of odd degree has; a branch whose lifts meet Trop(W) or link Γ; an
  isolated real point with ±ξ ∈ Trop(W)):
  * The real-type rows apply: Corollary GG [Gal] for s = 0, the charts of items 3, 4 and 7,
    Remark GG₁, Theorem GC and Theorem BC₂; so do Lemma E₂χ, the non-real contacts (Corollary
    W₅, Lemma W₈) and the real branches of multiplicity m ≥ 2 (Lemmas E₂κ, E₂κ⁺, E₂π, E₂π′,
    Corollary W₈′).
  * With Gallinaro's theorem, a real component with a real arc in no rational hyperplane is good
    (Corollary RT): s = 0 at all but countably many points of an arc; where (E) holds Corollary
    GG applies, and where it fails on an arc Lemma D2 gives r = 1 (r = 2 would make C′ a rational
    plane) and Lemma CYL applies.
  * In a rational hyperplane and not a plane, s = 1 at generic real points, and the s = 1
    real-type rows apply without Gallinaro: constant data on an arc would make C′ a plane (Lemma
    HD(d) and its interior form).
  * Without Gallinaro, an irrational real plane in a rational hyperplane is good (Corollary RP:
    at a coincidence fibre made of T_{v₀}-cosets, v₀ in the plane, Lemma FC finds a coincidence
    curve over ±v₀ in case (α) of Theorem LS₂), and so is a rational one with (E) and a moving
    coincidence value (Corollary RP₂: Ax's theorem, or the LS₂(α) chart at a coincidence curve of
    a character χ^m, where Theorem BC₂(a) degenerates).
* **The global constraint** (`GLOBAL_N4.md` §2). The relation of Lemma H, paired with all the
  cycles c_q, makes the Hermitian form ζ ↦ ⟨M, Re ζ ∧ Im ζ⟩ of the boundary bivector M have one
  sign on a bad C′ (Proposition HF).
  * One branch at a real point, with a real tangent plane T and generic Puiseux terms, then puts
    C′ in a non-real hyperplane H with H ∩ ℝ⁴ = Re T (Lemma HT, Corollary HF₁, Theorem HQ).
  * The far field at a real point decides without the Hermitian form. Seen from E := Re T, the
    planes of the nearby rulings meet a balanced slice of Trop(W) parallel to E in a contact,
    and Theorem E_m applies, unless the first normal Puiseux term is a multiple of a real
    vector n (Proposition HQ₂). If it is, the sign of the criterion depends on the slice only
    through its side of ℝn (Proposition HQ₄), and balancing at the rays of E gives slices with
    an edge in the same direction on both sides. So a non-real C′ in no real hyperplane with a
    real point is good (Theorem HR), and with Theorem H every non-real C′ in no real hyperplane
    is good.
  * At most two rational planes occur as the D2 planes of items 2 and 5, over all components,
    unless W is invariant under a one-dimensional torus (Lemma FP, Corollary FP₁).
* **Rigid rational planes** (`GLOBAL_N4.md` §4). On a rational real plane with (E) and a
  constant coincidence value w*, Theorem KD gives deg χ exponential points on every lattice
  sheet, with no condition at the points of χ̄⁻¹(w*). It fails only in the frozen tangent case:
  the first non-zero term of the offset of X from the affine plane has a constant direction,
  tangent at w* to the set B over which χ is not a covering by points of W. Proposition KD₂
  gives the points there too, on polydiscs in coordinates adapted to the nearest branch of B.
  So a rigid rational plane with (E) is good for free X (Corollary KD₄).
* **What a bad component still satisfies.** Steps 1–3 of Theorem H apply to every bad component
  outside a real hyperplane, and step 4 to the fibres it contains. Such a component is real, by
  Theorem HR. If it is dividing, the boundary loops at the components of Ẑ_ℝ that fail (S) carry
  all of the linking of Lemma H on each half: ±w deg_P = Σ (their terms), w the winding number
  of that half, for every plane P_{z₀} off the contacts.

So for n = 4 (X free, W free) a component along which C is generically reduced is bad only if
it is a rational real plane without (E): a D2 plane of items 2 and 5 of `MISSING.md` §2.4.
Non-real components off real hyperplanes are good (Theorem HR of `GLOBAL_N4.md`, with Theorem
H), and so are rational planes with (E) (Corollary KD₄ there and Corollary RP₂).
* This analysis is written for a complete intersection and schön W. For any irreducible X it
  holds through a generic linkage Y = X ∪ X^L (Proposition TRX of `NONCI_N4.md`, whose table
  checks each statement used).
* For W not schön it holds on an snc compactification W̃: Theorem N4S of `NONSCHON_N4.md` for
  the non-real components, the real non-dividing ones and the rational planes, and Corollary
  N4R of `SNC_REAL.md` for the real components with a real arc. Proposition TRS of
  `NONCI_N4.md` combines the two.

With Lemma G4 this gives Theorem N4 of `GLOBAL_N4.md` [P, Gal]: if C is generically reduced,
X × W has infinitely many exponential points.

Gallinaro's theorem is used only in Corollary RT, at real components with a real arc in no
rational hyperplane, and in Corollary GG₀, at the real points of non-real components. Theorem
HR of `GLOBAL_N4.md` treats non-real components without it.

> **Lemma G4 (the planes of D2 cannot be all of C) [P].** Let n = 4, X ⊆ ℂ⁴ an irreducible free
> surface (not necessarily a complete intersection), W free, and C, the cone scheme of X,
> generically reduced. Then the components of C are not all D2 components with r = 2. So if (E)
> fails on an open set of real points at every component, and every component is of real type,
> some component has r = 1, and Lemma CYL gives infinitely many exponential points.

*Proof.* Suppose every component C_i is a D2 component with r = 2, so C_i = (R_i)_ℂ for a rational
plane R_i, minimal as in Lemma D2, and W is fibred by free curves in T_{R_i}-cosets. At a generic
point p of W let ℓ_i(p) be the dlog-tangent line of the fibre through p, so ℓ_i(p) ⊆ (R_i)_ℂ. By
Lemma CSX of `NONCI_N4.md`, ℙ(C) = X̄ ∩ H_∞ as schemes, so the degrees of its components, with
their multiplicities, add up to deg X̄.
* *One plane.* If all R_i are equal, ℙ(C) is the line ℙ((R₁)_ℂ) with multiplicity 1, so
  deg X̄ = 1 and X̄ is a plane (a non-degenerate irreducible k-fold in ℙ^m has degree
  ≥ m − k + 1; Harris, *Algebraic geometry, a first course*, Corollary 18.12). So X is an affine
  plane parallel to (R₁)_ℂ, which lies in a rational hyperplane: X is not free.
* *Two planes meeting in a line.* If R_i ∩ R_j = ℚv, either ℓ_i = ℓ_j generically, and this line
  lies in ℂv, so the fibres are cosets of T_v, against minimality; or dlog T_pW = ℓ_i + ℓ_j lies
  in (R_i + R_j)_ℂ for generic p, and W lies in a coset of the proper subtorus T_{R_i+R_j}.
* *Two transverse planes.* If R_i ∩ R_j = 0, the two fibrations exhibit W as the product W′ × W″
  of two free curves, up to an isogeny adapted to R_i ⊕ R_j.
  * For such a W, (E) fails at a plane R_ℂ only for R = R_i or R = R_j. Indeed dlog T_pW is the
    sum of the tangent lines of W′ and W″, which span the two factors as p moves. So L must kill
    one factor for L∘dlog to have rank ≤ 1.
  * So ℙ(C)_red is the union of the two disjoint lines ℙ((R_i)_ℂ) and ℙ((R_j)_ℂ). That is
    impossible: X̄ ∩ H_∞ is connected, by the Enriques–Severi–Zariski argument on the
    normalisation (Hartshorne III, Exercise 11.3; `NONCI_N4.md` §4).
    Equivalently, deg X̄ = 2 puts X̄ in a hyperplane, so ℙ(C) would lie in a plane of ℙ³, while
    the two lines span ℙ³.
* In every case there is a contradiction. The second statement follows, since for n = 4 a D2
  component has r ∈ {1, 2}. ∎

* So for n = 4 the empty components of Lemma D2₀ never make up all of a generically reduced C.
  By Theorem HR and Corollary KD₄ of `GLOBAL_N4.md` there are no other bad components along
  which C is generically reduced (X free, W free; through Propositions TRX and TRS of
  `NONCI_N4.md` when X is not a complete intersection or W is not schön). So the test case
  holds for generically reduced C (Theorem N4 there).

**Components of multiplicity m ≥ 2.**
* *Non-real and real non-dividing components* (`MULT_GLOBAL.md`). Theorem E_m needs only an
  isolated root (Lemma EM). At a ray contact the root splits into m roots, one of which reaches
  the corner side by balancing (Proposition BS, Corollary BS₂, Proposition BW). So these
  components are good unless some ray of Trop(W) carries a blind arc of their contacts
  (Theorems HM, HRM, Corollary HM₁).
* *Rational planes with (E)* (`MULT_GLOBAL.md`). The end of X is m branches with Puiseux
  exponents < 1, and the plane is good unless every branch is degenerate in one of three ways
  (Theorem KDM, with Propositions KE and KO).
* *Real components with a real arc that are not rational planes* (`BRANCHES_M.md`). The branches
  of X at infinity (Lemma BI) give points by Theorem BP, Theorem B0 [Gal] or Proposition LSB,
  outside (A1), (A2), (B1), (B2) of its §9.
* *Rational planes without (E)* (`MULT_PLANES.md`, `MULT_UNPINNED.md`). Pinned sheets give points
  by Corollary PN₁ and Proposition PN₂, unpinned sheets by Corollary UP₄ and Proposition UP_ℝ,
  outside their degenerate cases, and by Corollary QU of `STRUCTURE_QUOTIENT.md` when the leading
  coefficient has no constant direction. A cone made of such planes is a single plane C = m·Π_ℂ with
  m = deg X ≥ 2 (Lemma G4m), and then X × W has points (Corollary QM₄ there).

Theorem N4MR of `MULT_GLOBAL.md` [P, Gal] puts these together, for X a free complete
intersection and W schön: X × W has infinitely many exponential points unless every component of C
is in one of these residues, and not all are planes without (E), with an explicit list.

### 3b. The residue for n ≥ 5

For n ≥ 5, X a complete intersection with generically reduced cone and W schön, Theorem Nₙ of
`GLOBAL_N5.md` [P] narrows §3: a product without infinitely many exponential points has every
component cylindrical (item 7 with r ≥ 2). Real components with (E) are good for free X (Theorem RC
of `STRUCTURE_QUOTIENT.md`, Corollary RPₙ); this settles items 3 and 4 at s = 1 through the whole
fibre of the coincidence character. Non-real ones with (E) are good if they carry tropical mass
(Theorem NMP of `POSITIVE_MASS.md`), which is always so (Theorem PM there for n ≤ 5, Theorem NEX of
`PRODUCT_MASS.md` for every n). One R serves all components and C = π⁻¹(D) (Theorem STR of
`STRUCTURE_QUOTIENT.md`). The quotient theorems QA and QB there settle this configuration in case A
with dim R = 2 and in case B. So:
* for n = 5 nothing is left (Corollary STQ₅ of `STRUCTURE_QUOTIENT.md`);
* for n ≥ 6 a product is missed only if C = π⁻¹(D) with π(X) dense and 3 ≤ dim R ≤ n − 3 (Theorem
  STQ there), and X ⊆ {q·z = P(y′)} with the conditions of Theorem PHX of `FIXED_BASE.md` and
  Corollaries RZP of `REAL_ZEROS.md` and MZP of `INTERMEDIATE_SCALES.md`, or all weighted cones X_e
  have their mass on real components in {q·y′ = 0} or {q·z = A(y′)}, q rational (Corollary WWQ of
  `WEIGHTED_WALLS.md`, Question QW).

## 4. Non-products with surface fibres (Theorem M2_V)

The charts are those of `SURFACE_FIBRES.md`. Notation as there: Σ is the fibre fan, T(ζ₀) the
K-adic tropical surface at a real direction, T₁(ξ₀) the limit fibre, m and m₀ the degrees of
Lemma X₂, and (TRI), (TRI*), (TR), (ED) and (ν_V) the conditions of its §§1, 5 and 6.
* The component types (N), (S), (S′), (T) and (M) are those of §1, defined from C alone.
* Every row is attached to one component and asks for conditions at generic points of it. Since
  existence and density are global conclusions, one good component suffices, as for products.

**Definition G₂V (good components of a non-product).**

| Type, data | EG if (chart) | DG if (density) |
|---|---|---|
| (N) | a regular contact on a maximal cone σ of Σ with (TRI) along σ (Theorem KGER, through Corollary W′); or a face contact with the conditions of Theorem FK_V or Corollary FG_K [Gal] | KGER contact: (TRI*) (Corollary Z_KV′: Lemma ZR_V off rational hyperplanes, Proposition Z_q on them). Face contact: (I) or (ZR) (Theorem ZI_FK) |
| (S) or (S′), R = 0 | a maximal σ with L′V_σ invertible and (TRI) along σ (Theorem E₂_V(a), Lemma E₂′_V) | (TRI*) (Corollary Z_KV′) |
| (S) or (S′), R = ℝr, r rational or not | a maximal σ with the sign condition, L′V_σ invertible and (TRI) (Theorem E₂_V(b), Lemma E₂′_V) | as in the row above |
| (S), real type, a transverse K-adic crossing (for instance m > m₀ with the conditions of Lemma X₂, or T₁(ξ₀) = ∅) | (TR) at ζ₀ (cell chart, Corollary EK_e) | (TR) on an open set of real points, and C′ in no rational hyperplane (Theorem ZI_KK at a point with (I)) |
| (S), a K-adic crossing a with La = 0, transverse or not (a = 0 when T₁(ξ₀) ≠ ∅) | (E) on a 2-dimensional component of in_a(𝒞), and (F) or w* ∉ B (Corollaries GG_K, GG) [Gal] | (I) at ξ₀ (Theorem ZI_KK), or (ZR) |
| (S), (ED), coincidence value omitted on T₁(ξ₀) | the conditions of the product row, with W := T₁(ξ₀) and (ν_V) for (ν) (Theorem CC_ED: LS₂(α), LS₂(β), GC with LS₂c, BC₂) | not claimed |
| (T) | a non-degenerate contact of the tangent-cone quotient with π_*Σ, and (TRI) (Lemma TC_V) | (TRI*) (Corollary Z_KV′) |
| (M), curvilinear, θ* > 0 | some corner σ with the sign condition, N(ξ̂) invertible and (TRI*) at real points (Proposition E⁺₂_V) | a simple edge root and (NT) (Corollary Z⁺₂_V) |
| (M), curvilinear, (c) (for m = 2: θ* ≤ 0) | a transverse crossing of ker(∇S; ∇F₂) with T(ζ₀) and (TR) (Corollary KS₂_V(1)); or the conditions of Corollary KS₂_V(2) [Gal] | (I) at ξ₀ and a simple root w₀ of g (Corollary KS₂_V) |
| (M), non-curvilinear, same order m, (TQ), c ≢ 0 | as for products, with Σ for Trop(W) and (TRI*) at the real points used (Proposition E⁺⁺₂_V, `PRODUCTS_SURFACE.md` §2e) | (NT⁺⁺) (Corollary Z⁺⁺₂_V) |
| (S), (E) failing at every non-transverse crossing, no transverse crossing | not claimed (§7b of `SURFACE_FIBRES.md`) | not claimed |

> **Theorem M2_V [P].** Let V ⊆ ℂⁿ × (ℂ^×)ⁿ be free, rotund and irreducible, satisfying (CI) with
> fibres of dimension 2, and not a product.
> * (1) If some component of C is existence-good in the sense of Definition G₂V, V has infinitely
>   many exponential points.
> * (2) If some component of C is density-good, the exponential points of V are Zariski dense in
>   V.
>
> Rows marked [Gal] are conditional on Gallinaro's Theorem 8.8.

*Proof.* Each row is the cited result of `SURFACE_FIBRES.md`, of `FIBRE_FAN.md` or of
`CURVE_FIBRES.md` §7b; §4.1 checks the hypotheses. Density at one chart suffices, as for Theorem
M2_P. ∎

* **Generic position.** Corollary Mg_V gives density for almost every complex linear position of
  the additive coordinates, for every e, under (CI), a generically reduced cone and (TRI*). In
  the language of Definition G₂V, almost every linear position makes some component DG through the
  first two rows.

### 4.1 The case analysis, checked

* **(N).** Corollary W′ gives a contact of the component with Σ, by Theorem W (Σ is balanced of
  dimension 2, and C′ has none but trivial real points).
  * At a regular contact on a maximal cone with (TRI), Theorem KGER applies: the X-part has the
    isolated root, and the fibre part an isolated zero.
  * Lemma ZR_V(1) shows that a generic point of the contact manifold avoids the bad sets. So
    (TRI) and (TRI*) are needed only on a dense set of the component, as stated.
  * Face contacts are Theorem FK_V and Corollary FG_K. Their density is Theorem ZI_FK.
  * Left: degenerate contacts (non-isolated, or on faces without FK_V's conditions), and (TRI)
    failing on the whole contact manifold.
* **(S), (S′), R ≤ 1.** Theorem E₂_V and Lemma E₂′_V use only C′ and Σ, then KGER at a generic
  contact.
  * Rational r is allowed. For a product, Lemma Q makes this row empty when the coincidence value
    of r is omitted; for a non-product it does not, since Σ is not the fan of the limit fibre.
  * Density at the end charts needs only (TRI*). Lemma ZR_V(3) gives it off rational
    hyperplanes. If C′ ⊆ q^⊥, every end chart on C′ is an aligned resonance (Lemma ZR_V(4)), and
    Proposition Z_q gives density there: the tie between leading terms lies on one edge, in the
    direction qV, and freeness excludes it.
* **(S), real type.** The crossings of ker G with T(ζ₀) are the points a with Ga = 0.
  * Lemma X₂ gives one away from 0 when m > m₀, under (i), (ii) and (i₀). At generic ξ₀ it is
    transverse, unless the Gauss map of C′_ℝ is degenerate relative to a cell of T(ζ₀).
  * At a transverse crossing the cell chart needs nothing beyond (TR).
  * At a non-transverse one, the limit problem is ker L × in_a(𝒞), and Corollary GG_K applies
    under (E) and (F) or w* ∉ B.
  * (I) holds at points of a dense subset of C′_ℝ when C′ lies in no rational hyperplane. So the
    density column of these rows reduces, off rational hyperplanes, to the persistence of the
    chart on an open set.
* **(S), omitted coincidences.** Under (ED) the K-adic structure at ξ₀ is that of the product with
  W := T₁(ξ₀). Theorem CC_ED transfers the product rows, with the coupling in (ν_V).
  * Without (ED) the K-adic surface may change at the scale of the chart. Then either m > m₀, and
    the cell-chart row applies, or the case is in the residue.
* **(T).** Lemma TC_V: the tangent-cone quotient and its contacts with π_*Σ are data of C′ and Σ.
* **(M), curvilinear.** The dichotomy θ* > 0 / θ* ≤ 0 for m = 2 is Lemma E⁺₂(d), which concerns X
  alone.
  * Proposition E⁺₂_V and Corollary KS₂_V cover the two cases, each with its own conditions.
  * The blind case gains cell charts at transverse crossings, with no Gallinaro theorem.
* **(M), non-curvilinear** of equal order: Proposition E⁺⁺₂_V. The drift α = O(log K) enters only
  the error O(|α|K^{−θ}), with θ = 1 − 1/m ≥ 1/2.
* **(M), non-curvilinear** otherwise, and **D2** with only non-transverse crossings: no chart
  (residue).

### 4.2 The residue for non-products

A non-product V as in Theorem M2_V can fail to be covered only if every component of C is bad. A
component is bad only through one of these failures.
1. **(N)** degenerate contacts, or (TRI) failing on the whole contact manifold; face contacts
   without the conditions of FK_V or FG_K.
2. **(S), (S′)** degenerate sign or invertibility data, as for products (item 2 of §3), or (TRI)
   failing along every admissible cone.
3. **(S), real type** with no transverse crossing, because (i), (ii) or (i₀) of Lemma X₂ fail or
   m = m₀, and at every non-transverse crossing:
   * (E) fails (D2 for non-products); or
   * the coincidence value is in B; or
   * it is omitted and (ED) fails, or (ν_V) fails or the product's conditions fail.
4. **(T)** as for products (item 5 of §3).
5. **(M)** (TRI*) failing at the real points; the product's failures (item 6 of §3) with Σ for
   Trop(W); density without (NT) or (NT⁺⁺), or at multiple roots.
6. **Density** at the cell and GG_K charts on components in rational hyperplanes (the rational
   real type), and at the log-scale charts of Theorem CC_ED. At end charts the aligned resonances
   of Lemma ZR_V(4) are Proposition Z_q.
7. **(TR) or (TRI) failing** at the generic points used, or a non-schön limit fibre where Theorem
   CC_ED is needed.

I know no non-product in the residue, and I do not show that it is empty. By Corollary Mg_V it is
a null set in the space of linear positions, for every V with (CI), a generically reduced cone and
(TRI*).

## 5. Where to go next

* **Non-products with surface fibres** (M2 step 5). The K-adic charts of `CURVE_FIBRES.md` for
  curve fibres (GKK, KC, E⁺_V, LS_V, Theorem R) have surface analogues: Theorem FK_V and Corollary
  GG_K exist; the rest of steps 1–4 must be redone with the fibre surface varying. That is where
  most of the remaining work for e = 2 lies.
  * *Done in `SURFACE_FIBRES.md`, parts 1–4, and assembled in §4 above (Theorem M2_V).* What is
    left is §4.2 and `SURFACE_FIBRES.md` §9.
  * The main targets for non-products are omitted coincidences without (ED), through the
    coincidence curve (the heuristic after Theorem CC_ED), the D2 charts through Theorem FK_V, and
    density on components in rational hyperplanes. At end charts that is Proposition Z_q; at the
    Kronecker-type charts it is open.
* **The residue items 3 and 7** are the first targets on the product side. They are density at
  s = 1 log-scale points at the real corner charts at irrational ξ₀ (rays at rational ξ₀ and
  segments at irrational ξ₀ do the rest: Propositions Z_LS₂, Z_LS₂c, Z_LS₂β and Z_LS₂ι), and the
  two-scale core of D2.
