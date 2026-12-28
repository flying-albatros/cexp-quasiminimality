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
  are Zariski dense. *Since then:* schön can be dropped (Lemma NS, `END_ROUCHE_GENERAL.md`
  §3(c)), since for almost every g the contact directions avoid the lower-dimensional cones of a
  log resolution of W.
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
  * degenerate contacts in the real-part regime, and contact directions forced onto a
    lower-dimensional cone of a log resolution (all that is left of non-schön W, by Lemma NS).
    *Since then, for n = 4:* by Theorem H and its corollaries only, for free X, non-real planes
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
| (M), curvilinear, real C′, F₂ real, θ* > 0 | some corner with the sign condition and N(ξ̂) invertible (Theorem E⁺₂; Corollary E⁺₂′) | a simple edge root and (NT) (Corollary Z⁺₂), or a simple edge root and X free (Corollary Z⁺₂′) |
| (M), curvilinear, (c) holds (for m = 2: θ* ≤ 0) | (E) and (F) or a non-exceptional value (Corollary KS₂) [Gal] | (I) at ξ₀ and a simple root w₀ of g (Corollary Z_KS₂) [Gal] |
| (M), non-curvilinear: F₁, F₂ of the same order m ≥ 2 along C′ = Z(S₁, S₂), (TQ), c ≢ 0 | a simple root ω₀ of (#) with Im ω₀ off the image lines of the rays, and the normal projection proper on Trop(W) and injective on some cone (Theorem E⁺⁺₂, Lemma E⁺⁺₂, W schön) | (NT⁺⁺) (Corollary Z⁺⁺₂) |
| (M), non-curvilinear: F₁, F₂ of orders 2 ≤ m₁ < m₂ along C′, (TQ), c₂ ≢ 0 | a simple root line λ₁ of Q₁ and a corner with N^{−1}Im(r₀λ₁) in the open positive quadrant (Proposition UO) | X free (as Corollary Z⁺⁺₂′) |
| (M), non-curvilinear, any orders (also c ≡ 0, or (TQ) failing) | a weight α ∈ (0, 1) whose initial system has a simple root W₀ ≠ 0, and a corner with N^{−1}Im W₀ in the open positive quadrant (Proposition NP) | X free (as Corollary Z⁺⁺₂′) |
| (M), non-curvilinear, weight 0 | a simple root w₀ of the weight-0 system G, (E) for L = ∇S(ξ₀), and (F) or a non-exceptional value (Corollary KS₂⁺) [Gal] | as Corollaries Z_KS₂ and Z_KS₂′ [Gal] |
| (S), (E) failing on an open set of real points of a real-type C′, r = 1 | always (Lemma CYL with Theorem PC) | a good ray of X′ × W′ along which the branch is unramified (U), with Theorem Z_m's hypotheses when the ray is end-type with Re γ₀ ≠ 0 (Proposition Z_CYL); or ramified with a log-Puiseux expansion, except at end-type rays with Re γ₀ ≠ 0 (Proposition Z_CYL′; automatic at rays of type (c1)) |
| same, r ≥ 2, case B | (B2) (Proposition D2_B) | (B2) (Proposition D2_B) |
| same, r ≥ 2, case A | a non-degenerate root of the RO₂ limit system, for instance by Lemma RO (Theorem RO₂) | rational ξ₀, (RO-D) and (RO-w) (Proposition Z_RO₂) |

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
  * *Since then:* (q-deg) shrinks to **(P)**: every ray v₀ ∉ ℝξ₀ in r^⊥ next to a ray off r^⊥
    has the branch of the projection of C′ from [v₀] at the image of ξ₀ real (Lemma E₂π,
    `PRODUCTS_SURFACE.md` §2b). Since R′ = ℝr occurs only on components that are not real, (P)
    says C̄′ ⊆ C′ + ℂv₀ for all these v₀.
  * *Since then:* a real projected branch is a wall (Corollary W₈′, `PRODUCTS_SURFACE.md` §2h),
    so (P) shrinks to **(P′)**: every such v₀ lies on ℝξ₀, or C′ lies in r^⊥ ⊗ ℂ with r = q
    rational, q·y tends to a constant −c′ along the end of X over C′, and e^{−c′} is omitted by
    s^q on the boundary curves Γ_ρ of those zero rays. The ray contacts there are wall contacts
    (Corollary FK1), so no Gallinaro theorem is used. *Since then:* with an omitted value too,
    by Theorem LS_W, unless (ν_W) fails; and in that rational case the rational rows of the
    table (Corollary GG, Theorem LS₂) apply at the real points as well.
* **The real-type rows at an isolated real point**, where C′ is not real near ξ₀ but its tangent
  plane is: for n = 4, Lemma E₂τ gives E_m charts with density by Theorem Z_m, whatever s and w*
  are, and without Gallinaro. The exceptions are ν_I = 0 (a 2-jet shared with the conjugate),
  ν_I on the image of a ray, and every cone meeting T_ℝ. *Since then:* ν_I = 0 is not an
  exception, since the first jet in which the curve and its conjugate differ decides (Lemma
  E₂τ⁺); ν_k on the image of a ray remains only if the next order μ lies on the same line (Lemma
  E₂τ′); and by Lemma E₂π only if the branch projected from that ray is real or the star there
  is flat. So the real-type rows below are needed
  for n = 4 only at components that are real near ξ₀, and in those cases.
  * *Since then:* at such a component they are needed only if no real tangent plane T_ξC′_ℝ
    crosses the relative interior of a maximal cone transversally (Lemma E₂χ) and every non-real
    contact of C′ is degenerate (Corollary W₅, `PRODUCTS_SURFACE.md` §2g). Gallinaro's theorem
    then enters only there.
* In every row that asks for (ν), (ν⁺) with (u-dom) suffices for existence (Theorem LS₂⁺,
  `PRODUCTS_SURFACE.md` §4a). *Since then:* (ν⁺) alone suffices, except at corners with ζ ∉ ℝ
  (Proposition UD), and (ν⁺) holds at generic real points of real-type components for free X,
  and for n = 4 off special directions (Lemma NC).

> **Theorem M2_P [P].** Let V = X × W be free and rotund, with W a free irreducible surface and
> X ⊆ ℂⁿ an irreducible complete intersection of dimension n − 2.
> * (1) If some component of C is existence-good, V has infinitely many exponential points.
> * (2) If some component of C is density-good, the exponential points of V are Zariski dense
>   in V.
>
> Rows marked [Gal] are conditional on Gallinaro's Theorem 8.8. Rows that use Theorem PS, GC or
> E₂(b), or regular ends at all cones, need W schön. *Since then:* Lemma NS
> (`END_ROUCHE_GENERAL.md` §3(c)) replaces schön by an snc compactification W̃. Corners and
> boundary curves are read on W̃, and Lemma Q and Theorem GC hold there. The E_m-type rows need
> only that the contact direction avoids the lower-dimensional cones of W̃'s boundary complex,
> which holds for almost every linear position.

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
  or (F)/w* ∉ B. These are (S1) of `PRODUCTS_SURFACE.md` §6. *Since then, for n = 4:* Lemma W₄
  and Corollary W₄′ (§2f there) push ray contacts into maximal cones and leave only
  Trop(W) meeting Re(C′) only on rays, at degenerate fold points, and the hyperplane and ruling
  cases. *Since then (§2h there):* by Lemma W₆, at a fold the image of Re contains the closed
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
    *Since then:* for n = 4, off (q-deg), Lemma E₂ρ gives E_m charts at the same points, with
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
* **(M) curvilinear.**
  * θ* > 0: Theorem E⁺₂ gives points at a corner with the sign condition, and Corollary Z⁺₂
    density under (NT). Without (NT), Corollary Z⁺₂′ gives density for free X, through the face
    case of Theorem Z_m with intermediate terms (Proposition Z_m′, `DENSITY_EM.md` §5).
  * The blind case: Corollary KS₂ [Gal]. Density is Corollary Z_KS₂, under (I) and at a simple
    root w₀ of g. The KS₂ limit system is a smooth family over ε near A_{w₀}, so Theorem ZI
    applies with L := (g′(w₀)ℓ₁; ℓ₂). Without (I), or at multiple roots, Corollary Z_KS₂′ gives
    density by the limit-set argument of Theorem Z_GK, unless the coincidence is rigid.
  * For m = 2 the two cases are exhaustive (Lemma E⁺₂(d)).
* **(M) non-curvilinear** (both F_i singular along C′).
  * *Same order m with (TQ) and c ≢ 0:* Theorem E⁺⁺₂ (`PRODUCTS_SURFACE.md` §2e). The leading
    system (#) is square and homogeneous at the scale K^{1−1/m}, and Lemma E⁺⁺₂ finds the corner
    by the degree argument, so no sign condition is needed. Density is Corollary Z⁺⁺₂ under
    (NT⁺⁺).
  * *Unequal orders*, (TQ) failing, or c ≡ 0 on C′: no chart. Residue. *Since then:* unequal
    orders with (TQ) and c₂ ≢ 0 are Proposition UO (`PRODUCTS_SURFACE.md` §2e), at a simple root
    line of the lower-order form, with density as in Corollary Z⁺⁺₂′ for free X. More generally,
    Proposition NP covers every weight α ∈ (0, 1) whose initial system has a simple non-zero root,
    which includes c ≡ 0 for m ≥ 3 and (TQ) failing, and Corollary KS₂⁺ [Gal] covers weight 0
    (bounded normal displacement), as Corollary KS₂ does for curvilinear components. Left:
    leading forms with no simple initial root at any weight.

### 2.5 (E) failing (D2)
* Lemma D2: on a real-type component where (E) fails on an open set of real points, one rational
  R serves them, C′ + R_ℂ = C′, W is fibred by free curves in T_R-cosets, and X′ = π(X) is
  ℂ^{n−r} (case A) or a hypersurface (case B).
* r = 1 is Lemma CYL with Theorem PC (existence). Density is Proposition Z_CYL, under (U) at a
  good ray of X′ × W′ (with Theorem Z_m's hypotheses at end-type rays with Re γ₀ ≠ 0), and
  Proposition Z_CYL′ at ramified branches with a log-Puiseux expansion (all rays of type (c1)),
  except end-type rays with Re γ₀ ≠ 0.
* r ≥ 2, case B: Proposition D2_B, with density, under (B2).
* r ≥ 2, case A: Theorem RO₂ at a ray of Trop(W) in R with a horizontal boundary curve. Lemma RO
  gives the root when c̃ is affine with a ∉ ℝ², and Proposition Z_RO₂ gives density at rational
  ξ₀.
* Left: c̃ constant along the orbits (for C′ = R_ℂ, as for n = 4, Lemma D2₀ and Proposition D2₀⁺
  settle existence: no points if e^{−b₀} ∉ W′, infinitely many if e^{−b₀} ∈ W′, up to degenerate
  cases), non-affine c̃ without a root, vertical boundary curves,
  hyperplane fibres in case B, and r = 1 density at ramified end-type rays with Re γ₀ ≠ 0
  (degenerate E_m contacts).

### 2.6 What the check found
* **Gap: density at r = 1 (Lemma CYL).** Theorem PS's table has no density entry there.
  * Lemma CYL transfers existence only, and its remark says that density "is plausible by an
    Ax-type argument" but not claimed.
  * So the D2 row with r = 1 is EG, not DG. It is listed in the residue.
  * *Since then:* Proposition Z_CYL (`PRODUCTS_SURFACE.md` §1). Along a lifted ray,
    e^{y_R} = e^{γ₀𝔪}·(tame). The three cases are separated by growth (Re γ₀ ≠ 0), by frequency
    (γ₀/2πi irrational), and, for a rational slope, by a modified ray curve of rational direction
    with Ax's theorem and freeness of X and W′.
* **Gap: density at KS₂ points.** Closed by Corollary Z_KS₂ (`PRODUCTS_SURFACE.md` §2c), at
  simple roots with (I). Multiple roots of g stay in the residue.
* **Consistency: the rational rank-one rows.** With R = ℝq rational and w* omitted, Lemma Q says
  that q changes sign on no 2-cone, so Theorem E₂(b) is blind there. Theorem PS therefore sends
  this case to LS₂, as the table does. With w* attained, Corollary GG applies. *Since then:* the
  blindness is only at first order. For n = 4, Lemma E₂ρ finds E_m contacts at the cones next to
  the rays in q^⊥, unless (q-deg), and Lemma E₂π with Corollary W₈′ unless (P′).
* **Consistency: types (S′) and (T) need C generically reduced along C′.** Otherwise the component
  is of type (M). Theorem Z_m's (d) is used only there.

## 3. The residue

A product X × W, free and rotund, with W a free surface, can fail to be covered by Theorem M2_P
only if every component of C is bad. A component is bad only through one of these failures.
1. **(N)** degenerate contacts: non-isolated, at non-regular ends, or face contacts without (b),
   (E) or (F)/w* ∉ B. This is (S1). *Since then, for n = 4:* Lemma W₄ (`PRODUCTS_SURFACE.md` §2f)
   pushes a ray contact into a maximal cone, so (E) and w* no longer matter there. By Corollary
   W₄′ a component without real points is bad only if every contact is degenerate. Contacts in
   a maximal cone fail only in the hyperplane and ruling cases. Contacts on a ray fail only at
   a real tangent plane (dim R(ζ) = 2), a degenerate fold (κ = 0), or a star tangent to the
   fold. *Since then:* Lemma W₈ (`PRODUCTS_SURFACE.md` §2h) treats a degenerate ray contact of
   corank one as a wall contact, by Corollary FK1 without Gallinaro: it is bad only if the star
   of the ray lies in R(ζ)^⊥ or R(ζ) is rational with an omitted value; and by Theorem LS_W, a
   log-scale chart at the corner where the omitted value is attained, the latter only if (ν_W)
   fails too. *Since then:* Theorem H (`PRODUCTS_SURFACE.md` §2i) makes these local conditions
   unnecessary for existence, for n = 4. The contacts at non-real points must carry a 1-cycle
   in the circle bundle of C′ (Lemma H), so a component without real points is bad only in the
   real hyperplane case, and so is a non-real component satisfying (S) or a non-dividing real
   component (Corollary H₃). *Since then:* in a real hyperplane the contacts over a ray form an
   arc (Lemma RH), so these components are good for free X (Corollary H′).
2. **(S), (S′)** degenerate sign or invertibility data: L′V_σ singular at every admissible cone,
   or r vanishing on a ray at every real point. For R′ = 0 the first can happen only if a ray of
   Trop(W) lies in ker L′ (Lemma EI, `PRODUCTS_SURFACE.md` §2a). On a real-type component that
   forces C′ + ℂv_ρ = C′, which is the setting of Theorem RO₂. For R′ = ℝr it happens at a
   sign-changing cone σ iff span σ ∩ r^⊥ ⊆ ker L′; for n = 4 that means ξ₀ ∈ span σ.
   *Since then:* for n = 4 a ray where r vanishes is bad only under (q-deg) (Lemma E₂ρ,
   `PRODUCTS_SURFACE.md` §2a), for rational r too. And if r vanishes on no ray, the cones with
   the sign condition have at least two crossing lines, so one of them is invertible (Lemma
   E₂X). So for n = 4 item 2 says: at every real point not of real type, r vanishes on a ray,
   (q-deg) holds, and every cone with the sign condition (at most two) has ξ₀ in its span.
   *Since then:* (P) for (q-deg) (Lemma E₂π, `PRODUCTS_SURFACE.md` §2b): the projection of C′
   from every zero ray v₀ ∉ ℝξ₀ with a neighbour off r^⊥ has a real branch at the image of ξ₀.
   As C′ is not real here, this says C̄′ ⊆ C′ + ℂv₀. *Since then:* (P′) for (P) (Corollary W₈′,
   `PRODUCTS_SURFACE.md` §2h): such a real branch is a wall, so what is left is every such v₀ on
   ℝξ₀, or C′ in a rational hyperplane q^⊥ ⊗ ℂ with q·y tending to a constant along the end of X
   over C′ and that value omitted on the boundary curves. *Since then (Corollary GG₀,
   `PRODUCTS_SURFACE.md` §2i):* with Gallinaro's theorem this item, and item 5, matter only at
   points with s ≥ 1: at a smooth real point with no rational vector in the row space, Corollary
   GG applies under (E), and Lemmas EF and CYL otherwise, whatever dim R.
3. **Rational coincidences with omitted values.** *Since then:* for n = 4, at points that are not
   of real type (cases (α) and (β)), Lemma E₂ρ gives E_m charts with density unless (q-deg). So
   there the sub-items below matter only inside item 2. In real type (case (γ), s = 2) they
   stand, except at isolated real points of non-real components, where Lemma E₂τ gives E_m
   charts unless ν_I degenerates, and Lemma E₂τ⁺ unless ν_k lies on the image of a ray or every
   cone meets T_ℝ; in the first case Lemma E₂π gives them unless the branch projected from the
   ray is real or the star there is flat.
   * ~~(u-dom) failing~~ (*since then* Proposition UD, `PRODUCTS_SURFACE.md` §4a, except at
     corners with ζ ∉ ℝ, and there Proposition UD_c, which also drops (CC)), constant boundary
     data, or degenerate BC₂ data (existence). Failure of
     (ν) alone is Theorem LS₂⁺. ~~(ν⁺) failing~~: *since then* Lemma NC (`PRODUCTS_SURFACE.md` §4a)
     shows that for free X it fails at no point of an open set of real points of a real-type
     component, and for n = 4 at no point off a few special directions. Constant boundary
     data means h_D constant in case (α) and Θ := κe^{−kh_D/λ} constant in case (β)
     (`PRODUCTS_SURFACE.md` §4, Lemma HD; the first version of Theorem LS₂(β) wrongly asked only
     for h_D non-constant, see Example HD there).
     By Lemma HD, case (α) needs n ≥ 5 or D not embedded in O_ρ, and case (β) needs (D-free) to
     fail; for n = 4 and schön W, a neighbouring coincidence curve takes over unless all of them
     have Θ constant, and then they form a chain of cosets whose rays sweep a half-plane of
     Trop(W) (Lemmas HD and DD);
   * density at s = 1 when ker L ∩ ℤⁿ has rank one, which is every s = 1 case for n = 4, at the
     real corner charts at irrational ξ₀. At rational ξ₀ rays suffice: case (α) under (ρ) and the
     real corner charts with t ∉ ℚ (or (ρ_c)) are Proposition Z_LS₂; corner charts with complex
     ζ, which spiral, are Proposition Z_LS₂c; case (β), where the sheets drift, is Proposition
     Z_LS₂β under (D-free) (`PRODUCTS_SURFACE.md` §4d, Lemmas UF and RK). At irrational ξ₀,
     segments along rational approximations give cases (α) and (β) (Proposition Z_LS₂ι, under
     (Seg), (ν₁), (D-free⁺) in case (α)). Left: these conditions failing.
4. **Coincidence values in B** that are attained but exceptional (Proposition BR). At points
   not of real type, Theorem E₂(b) and, for n = 4, Lemma E₂ρ give charts whatever w* is, so
   there this item matters only inside item 2. *Since then:* for s = 1 only fibres over w*
   that are non-reduced along every component, and there Proposition LSᵢ
   (`PRODUCTS_SURFACE.md` §4) gives the chart when h_F is non-constant and (ν⁺) holds; h_F
   constant forces F into a coset (of a 1-dimensional subtorus, for n = 4). For s = 2 only
   positive-dimensional fibres of χ in W are left. Reduced components with h_F non-constant are
   covered by Corollary GG without Gallinaro (Remark GG₁). *Since then:* at a curve F in the
   fibre for s = 2, Proposition BC₂ᵢ (`PRODUCTS_SURFACE.md` §4b) gives the chart where the
   leading direction [g] of log(χ/w*) along F meets the frozen direction [ν], an isolated
   condition; on a rigid rational plane ν ≡ n(ξ₀), so it fails only for [g] constant along F and
   off the arc [n(Π)], or [n] exceptional, or n ≡ 0.
5. **(T)** iterated tangent cones that end in real-type data at first order, and degenerate
   contacts at the last level. *Since then, for n = 4:* Lemma E₂β (`PRODUCTS_SURFACE.md` §2b)
   runs Lemmas E₂X, E₂ρ and E₂τ on each branch of ℙ(C′) at a real point, and the first order on
   singular branches too. So a type (T) component is bad only if every branch at every real point
   has degenerate first-order data, and, for smooth branches, degenerate second-order data.
   Lemma E₂κ adds the second order for singular branches with a real tangent line, and Lemma
   E₂κ⁺ its degenerate case: for m ≥ 2 the first non-silent exponent always exists. Lemma E₂π
   decides zero rays and ray images at every order, for smooth and singular branches, up to a
   real projected half-branch or a flat star; and by Corollary W₈′ a real projected half-branch
   is a wall, unless C′ lies in the real hyperplane H_ρ ⊗ ℂ. By Lemma E₂π′ a flat star gives
   contacts too, unless the star lies in span(ξ₀, v_ρ) or j_b = j₀.
6. **(M)** non-curvilinear non-reduced components whose weighted initial systems have no simple
   root at any weight α ∈ [0, 1), or with weight 0 and (E) or (F)/w* ∉ B failing (*since then*
   only (F) failing with w* ∈ B: under (F), Lemmas EF and CYL replace (E); and there the system
   has the form of `PRODUCTS_SURFACE.md` §3, so the s ≥ 1 rows apply as at a smooth point, the
   remark after Corollary KS₂⁺) (Theorem E⁺⁺₂, Propositions UO and NP and Corollary KS₂⁺ cover
   the rest); non-real reduced normals; sign failures at every corner; the blind case with an
   omitted rational coincidence (a surface LS_S; *since then* only at multiple roots of g, the
   remark after Corollary KS₂); density at KS₂ points at rigid coincidences ((H4) of Theorem
   Z_GK failing). (Density without (NT) or (NT⁺⁺) is Corollaries Z⁺₂′ and Z⁺⁺₂′ for free X, and at
   KS₂ points without (I) or at multiple roots of g it is Corollary Z_KS₂′, by limit sets.)
7. **D2** r = 1 density when every good ray is end-type with Re γ₀ ≠ 0 at a ramified point, or
   ramified without a log-Puiseux expansion (Propositions Z_CYL and Z_CYL′ cover the rest); and
   for r ≥ 2: c̃ constant along the R-orbits (the two-scale core; when C′ = R_ℂ, as for all
   n = 4, Lemma D2₀ shows that C′ then carries no exponential points unless e^{−b₀} ∈ W′, so the
   other components of C must give them; and if e^{−b₀} ∈ W′, Proposition D2₀⁺ gives infinitely
   many, away from its degenerate cases; so for n = 4 only those cases are left, and of them,
   by the remark after Proposition D2₀⁺, only B = 0 at a multiple zero and fibres of T_v-cosets
   in the zero direction; with no zero at the first non-vanishing order C′ is empty),
   non-affine c̃ without a root, vertical boundary curves, hyperplane fibres.
8. ~~**W not schön**, wherever a row uses regular ends~~. *Since then (Lemma NS):* only E_m-type
   contacts whose direction is forced onto a lower-dimensional cone of a log resolution of W.

I know no product in the residue, and I do not show that it is empty. By Corollary M2g it is a
null set in the space of linear positions, for every X₀ with a generically reduced cone and every
free schön W. By Lemma NS this holds for every free surface W, schön or not.

### 3a. The residue for n = 4

This is the first test of ROADMAP §7.3, step 1. For n = 4, X is a surface in ℂ⁴ and C is a cone
over a curve in ℙ³. Several items of §3 shrink.

| Item of §3 | For n = 4 |
|---|---|
| 1. degenerate contacts (type N) | ray contacts are pushed into maximal cones (Lemma W₄); left: Trop(W) meeting Re(C′) only on rays, at degenerate fold points (κ = 0, a star tangent to the fold, or a real tangent plane), and C′ in a hyperplane containing span_ℂ σ or rulings of C′ inside span_ℂ σ (Corollary W₄′). *Since then:* only blocked cones, or contacts on finitely many rays that are all singular, of corank one with κ = 0 and no cubic term, or with a real tangent plane and a real second fundamental form, one of them not removable (Corollary W₆′: folds in any position, cusps and generic real tangent planes push contacts into a neighbouring cone, Lemma W₆). Blocked cones are rulings inside span_ℂ σ, or C′ in a real hyperplane H with every maximal cone of Trop(W) on one side of H_ℝ (Lemma W₇: Re(C′) = H_ℝ, and cones crossing H_ℝ give isolated contacts). *Since then (Lemma W₈):* corank-one ray contacts are wall contacts (Corollary FK1, no Gallinaro), bad only if the star of the ray lies in R(ζ)^⊥ or R(ζ) is rational with an omitted value; rulings then reduce to their contacts on rays with a neighbour off the ruling's plane; and the real hyperplane case is bad only if H_ℝ is rational, with omitted values at every ray of H_ℝ with neighbours on both sides. *Since then (Theorem LS_W):* an omitted value is not an obstruction under the next-order condition (ν_W). *Since then (Theorem H, Lemma H):* the contacts at non-real points must carry a 1-cycle in the circle bundle, so the degenerate ray contacts and the non-removable touching are no obstruction; only the real hyperplane case is left, and it is good unless the hyperplane contains a maximal cone of Trop(W) and, for free X, no ray of the hyperplane with a neighbour off it carries infinitely many contacts (Corollary H′, Theorem LS_W⁺ for the omitted values). *Since then (Lemma RH):* projecting from a ray of the hyperplane shows that its contacts always form an arc at a component without real points, so **type (N) is good for free X** (Corollary H′); for X not free it is bad only in a rational hyperplane crossed by no maximal cone, with an omitted value, c′ constant and (ν_W) failing at every ray of it with a neighbour off it |
| 2. degenerate sign or invertibility data | R′ = 0 does not occur. For R′ = ℝr the invertibility fails at a sign-changing cone σ only if ξ₀ ∈ span σ; a non-real component has finitely many real directions. A ray where r vanishes, r rational or not, is bad only under (q-deg) (Lemma E₂ρ), and then only under (P): the branch of C′ projected from it is real (Lemma E₂π). If r vanishes on no ray, some cone with the sign condition is invertible (Lemma E₂X). So a non-real-type real point is bad only if r vanishes on a ray, (P) holds (for C′, which is not real here: C̄′ ⊆ C′ + ℂv₀ for every zero ray v₀ ∉ ℝξ₀ with a neighbour off r^⊥), and every cone with the sign condition (at most two) has ξ₀ in its span. *Since then (Corollary W₈′):* (P′) for (P): every zero ray with neighbours on both sides of r^⊥ lies on ℝξ₀, or C′ lies in the rational hyperplane r^⊥ ⊗ ℂ with q·y tending to a constant along the end of X over C′ and that value omitted on the boundary curves of those rays. *Since then (Theorem H):* for existence none of this matters at a non-real component unless it lies in a real hyperplane or some real point ξ has ±ξ ∈ Trop(W); the charts here still give density |
| 3. omitted rational coincidences | Off real type (cases (α), (β)) Lemma E₂ρ gives E_m charts with density unless (q-deg), so what follows matters there only inside item 2. In real type it matters only at components that are real near ξ₀, or where ν_k lies on the image of a ray whose star lies in span(ξ₀, v_ρ) or is flat with j_b = j₀, or from which the projected branch is real with C′ in the real hyperplane H_ρ ⊗ ℂ (Lemmas E₂τ, E₂τ⁺, E₂τ′, E₂π, E₂π′ and Corollary W₈′ at isolated real points); at a real component, only if no real tangent plane crosses a relint σ transversally and every non-real contact is degenerate (Lemma E₂χ, Corollary W₅). (ν⁺) never fails off special directions (Lemma NC(b)), and (u-dom) is not needed except at corners with ζ ∉ ℝ (Proposition UD). Case (α) never has h_D constant (Lemma HD(a)). In case (β), Θ is constant only at a coincidence coset (flat star of v_ρ), and then a neighbouring coincidence curve takes over unless all of them form a chain of cosets sweeping a half-plane (Lemma HD, remarks). s = 2 components are rational planes, the rigid case of Theorem BC₂; its degenerate data remain. Density items unchanged. *Since then (Theorem H, Corollaries H₂, H₃, H₄):* for existence only at non-real components with a real point ξ having ±ξ ∈ Trop(W), at dividing real components outside Corollary H₄, or in a real hyperplane |
| 4. coincidence values in B | off real type only inside item 2 (Theorem E₂(b), Lemma E₂ρ); in real type only at components real near ξ₀ with no crossing as in Lemma E₂χ and only degenerate non-real contacts (Corollary W₅), or where ν_k lies on the image of a ray whose star is flat, or from which the projected branch is real with C′ in the real hyperplane H_ρ ⊗ ℂ (Lemmas E₂τ, E₂τ⁺, E₂τ′, E₂π, Corollary W₈′); for s = 1 only non-reduced fibres with h_F constant, where F is a coset of a 1-dimensional subtorus, or (ν⁺) failing there (Proposition LSᵢ, Remark GG₁); for s = 2 positive-dimensional fibres of χ (*since then* only those along which the leading direction of log(χ/w*) is constant and misses the frozen one, Proposition BC₂ᵢ). *Since then (Theorem H, Corollaries H₃, H₄):* for existence only at non-real components failing (S), at dividing real components outside Corollary H₄, or in a real hyperplane |
| 5. (T) | every branch at a real point is non-real; Lemma E₂β gives charts unless every branch has degenerate first-order data (r_B vanishing on a ray, or a real tangent line). Then Lemmas E₂τ⁺, E₂κ⁺ and E₂π decide at every order, smooth or singular: a branch is bad only if every cone meets its real tangent plane, or each of its half-branches has its leading direction on the image of a ray (a zero ray, when r_B vanishes there) from which it projects to a real half-branch, or whose star is flat. For C′ not real a real projection says C̄′ ⊆ C′ + ℂv_ρ. *Since then (Corollary W₈′):* a real projected half-branch is a wall, by Corollary FK1, unless C′ lies in the real hyperplane H_ρ ⊗ ℂ, with a flat star or with H_ρ rational and an omitted value. *And (Lemma E₂π′):* a flat star gives contacts unless it lies in span(ξ₀, v_ρ) or j_b = j₀. *Since then (Theorem H):* for existence only at real points ξ₀ with ±ξ₀ ∈ Trop(W), or with C′ in a real hyperplane |
| 6. (M) | non-curvilinear components at any weight α ∈ (0, 1) with a simple initial root: Propositions UO and NP (for every n); weight 0 and the curvilinear items unchanged |
| 7. D2 | r = 1 is always existence-good (Lemma CYL). For r = 2, C′ = R_ℂ, and the two-scale core is empty if e^{−b₀} ∉ W′ (Lemma D2₀) and has infinitely many points if e^{−b₀} ∈ W′ (Proposition D2₀⁺), up to its degenerate cases. Left: those cases, non-affine c̃ without a root, vertical boundary curves, hyperplane fibres in case B. And not every component can be of this kind (Lemma G4) |
| 8. contacts on lower cones of a log resolution | at components without real points, part of item 1: Corollary W₆′ treats resolution rays like rays of Trop(W) and holds for every free W (`PRODUCTS_SURFACE.md` §2h). *Since then:* Lemma W₈ and Theorem LS_W hold at resolution rays too (on the snc compactification of Lemma NS), at components with or without real points, so this item is part of the degenerate ray contacts of item 1. *Since then:* Theorem H runs on the refined fan, so the item is gone outside the real hyperplane case |

**Where n = 4 stands** (`PRODUCTS_SURFACE.md` §§2a–2i; rewritten after Theorem H and its
corollaries, with the earlier versions in the git history). Let C′ be a component of C along
which C is generically reduced; otherwise it is of type (M), item 6.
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
    under T_{v₀} (Lemmas RL, LIN), and Lemma CYL gives the points (Lemma PL when X maps onto a
    plane modulo ℂv₀).
  * Density: Theorem Z_m at the E_m points, and as for face contacts at the wall points.
* **C′ not real, (S) failing, in no real hyperplane.** Some real point ξ has ±ξ ∈ Trop(W). (In
  a real hyperplane the previous bullet applies, (S) or not.) C′ is bad only if, at every real
  point and every branch, every maximal cone of Trop(W) meets every tangent limit plane (the
  planes P with ξ ∈ P ⊆ Re T, T the tangent plane of the branch; Corollary H₂, any number of
  such points). Near ξ the planes P_z reach a tangent limit plane with both orientations, and
  the linking pairing with a transverse cone is linear and positive. At a branch with T not
  real this means that every cone has ξ in its span or lies in Re T. That forces ±ξ ∈ Trop(W)
  and makes W invariant under the torus T_ξ (Lemma LIN, projecting Trop(W) along ξ), and then X × W
  reduces to a surface times a curve in n = 3, where Theorem PCZ gives the points (Lemma CYL;
  Lemma PL if X maps onto a plane modulo ℂξ). With T real it means span σ ∩ Re T ≠ 0 for every
  maximal cone σ; for rational Re T, W is then fibred by curves in cosets of T_{Re T}. At a smooth
  point with T real and odd first non-real order k (Lemma E₂τ⁺) the planes through ξ in
  Re T + ℝν_k are reached with both orientations too, and Lemma LIN applies again: only even k
  is left there. And for even k the boundary loop of Lemma H at ξ is a thin band that misses
  Γ, so its term vanishes, when Re g₂(p) ≠ 0 and no cone at ξ has its span in Re T + ℝ Re g₂(p)
  (Corollary H₅). If every point where (S) fails is of that kind, Lemma H's relation gives the
  contradiction. *Since then (Corollary H₅⁺):* only edges on the half circle Σ⁻ of
  span(p, Re g₂(p)) through −Re g₂(p) matter; for k ≥ 4 generic third- and fourth-order terms
  make the term vanish there too, and for k = 2 the loop winds once around each such edge. And
  the relation holds over ℤ, so the sum of the boundary classes is divisible by deg ℙ(C′) ≥ 2
  (Corollary H₆).
  At such points the local lemmas (E₂X, E₂ρ, E₂τ, E₂τ⁺, E₂κ⁺, E₂β, E₂π, E₂π′, Corollary W₈′,
  Theorem LS_W) still give charts, except when R_B = ℝr_B with every two-sided zero ray on ℝξ₀
  and every cone with the sign condition containing ξ₀ in its span; when R_B has dimension 2 and
  every cone meets the real tangent plane; or when every half-branch has its leading direction
  on the image of a ray whose star lies in span(ξ₀, v_ρ), or is flat with j_b = j₀, or with C′ in
  a real hyperplane through the ray.
* **C′ real, not dividing (Corollaries H₃, H′).** Good for free X, whatever its real points. Off
  real hyperplanes, conjugation maps a fibre of the circle bundle onto the same great circle with
  the opposite orientation, and the two fibres are joined off the contacts. In one, C′ has no
  exceptional direction.
* **C′ real and dividing.** Good if an isolated real point has a transverse tangent limit plane
  (Corollary H₂). In a real hyperplane, good for free X unless it is hyperbolic with
  respect to every relevant direction (Corollary H′; the light cone with timelike relevant rays,
  the blind spot (B) of Theorem P for curves one dimension up), or a real plane. Otherwise, good
  if every real branch is even with a lift off Trop(W) that is null-homologous in S³ ∖ Γ, and
  every isolated real point satisfies (S) (Corollary H₄).
  Otherwise (an odd real branch, as every real component of odd degree has; a branch whose lifts
  meet Trop(W) or link Γ; an isolated real point with ±ξ ∈ Trop(W)) the real-type rows apply:
  Corollary GG [Gal] for s = 0, the charts of items 3, 4 and 7, Remark GG₁, Theorem GC and
  Theorem BC₂. So do Lemma E₂χ, the non-real contacts (Corollary W₅, Lemma W₈), and the real
  branches of multiplicity m ≥ 2 (Lemmas E₂κ, E₂κ⁺, E₂π, E₂π′, Corollary W₈′). *Since then
  (Corollary RT):* with Gallinaro's theorem, every real component with a real arc in no
  rational hyperplane is good: s = 0 at generic real points, so Corollary GG needs only (E), and
  where (E) fails on an arc Lemma D2 gives r = 1 and Lemma CYL applies. *Since then (Corollary
  RP, Lemma TC):* without Gallinaro, so is every irrational real plane in a rational hyperplane.
* **What a bad component still satisfies.** Steps 1–3 of Theorem H apply to every bad component
  outside a real hyperplane, and step 4 to the fibres it contains. So, for C′ not real, the
  boundary loops at the components of Ẑ_ℝ that fail (S) carry all of the linking of Lemma H:
  ±δ₁ deg_P = Σ (their terms), for every plane P_{z₀} off the contacts. For C′ real and dividing,
  the same holds on each half, with δ₁ replaced by the winding number of that half.

So for n = 4 a generically reduced component is bad only through closed conditions:
* a rational real plane (D2, item 7, s = 2) with a constant coincidence value (the end of X over
  it asymptotic to an affine plane), attained only along curves of χ⁻¹(w*) on which the leading
  direction of log(χ/w*) is constant and misses the frozen directions (Proposition BC₂ᵢ), or
  omitted with the transversality of Theorem BC₂ failing; or without (E). One with (E) and a
  moving value is good by Corollary RP₂ (Ax's theorem, or the LS₂(α) chart at a coincidence
  curve of a character χ^m, where Theorem BC₂(a) degenerates). Every other real component with a
  real arc is good by the real-type rows (Corollary RT; Gallinaro only off rational
  hyperplanes), the irrational planes in a rational hyperplane by Corollary RP (at a coincidence
  fibre made of T_{v₀}-cosets, v₀ in the plane, Lemma TC finds a coincidence curve over ±v₀ in
  case (α) of Theorem LS₂), one without a real arc is good by Corollary H₃, and a non-real plane
  through v₀ with every relevant direction on ℝv₀ makes W invariant under T_{v₀} (Lemma RL);
* or, off real hyperplanes, a non-real component with real points ξ having ±ξ ∈ Trop(W), all of
  whose branches at real points have real tangent planes met by the span of every maximal cone,
  with a degenerate point where (S) fails (Corollary H₅; by Corollary H₅⁺ a cusp, h = 0, k = 2
  with an edge on the half circle Σ⁻, or k ≥ 4 with a vanishing coefficient). With Gallinaro,
  s ≥ 1 at every real point smooth on C (Corollary GG₀: Corollary GG under (E), Lemmas EF and
  CYL otherwise). By Corollary RP₀ (no Gallinaro), s = 1 there only on the degenerate lines of
  Lemma NC(b) (ξ₀ on a ray of Trop(W) up to sign, or in the span of a cone); otherwise s = 2,
  with Re T rational, W fibred by curves in T_{Re T}-cosets and (E) failing at ξ₀.

Gallinaro's theorem is needed only at dividing real components outside Corollary H₄, with s = 0
and none of the charts above, and in Corollary GG₀ at the real points of non-real components. *Since then (Corollary RT):* there it settles them. For a real
component with a real arc in no rational hyperplane, s = 0 at all but countably many points of
an arc; where (E) holds, Corollary GG applies; where it fails on an arc, Lemma D2 gives r = 1,
since r = 2 would make C′ a rational plane, and Lemma CYL applies. In a rational hyperplane and
not a plane, s = 1 at generic real points, and the s = 1 real-type rows apply without
Gallinaro: constant data on an arc would make C′ a plane (Lemma HD(d) and its interior form).
So among real components only planes in a rational hyperplane are left, and by Corollaries RP
and RP₂ (no Gallinaro) only the rational ones with a constant coincidence value or without (E).

> **Lemma G4 (the planes of D2 cannot be all of C) [P].** Let n = 4, X free, W free, and C
> generically reduced. Then the components of C are not all D2 components with r = 2. So if (E)
> fails on an open set of real points at every component, and every component is of real type,
> some component has r = 1, and Lemma CYL gives infinitely many exponential points.

*Proof.* Suppose every component C_i is a D2 component with r = 2, so C_i = (R_i)_ℂ for a rational
plane R_i, minimal as in Lemma D2, and W is fibred by free curves in T_{R_i}-cosets. At a generic
point p of W let ℓ_i(p) be the dlog-tangent line of the fibre through p, so ℓ_i(p) ⊆ (R_i)_ℂ.
* *One plane.* If all R_i are equal, C = (R_1)_ℂ, so d₁d₂ = deg C = 1. Then X is an affine plane
  parallel to (R_1)_ℂ, which lies in a rational hyperplane: X is not free (Lemma D2₀(d)).
* *Two planes meeting in a line.* If R_i ∩ R_j = ℚv, either ℓ_i = ℓ_j generically, and this line
  lies in ℂv, so the fibres are cosets of T_v, against minimality; or dlog T_pW = ℓ_i + ℓ_j lies
  in (R_i + R_j)_ℂ for generic p, and W lies in a coset of the proper subtorus T_{R_i+R_j}.
* *Two transverse planes.* If R_i ∩ R_j = 0, the two fibrations exhibit W as the product W′ × W″
  of two free curves, up to an isogeny adapted to R_i ⊕ R_j.
  * For such a W, (E) fails at a plane R_ℂ only for R = R_i or R = R_j. Indeed dlog T_pW is the
    sum of the tangent lines of W′ and W″, which span the two factors as p moves. So L must kill
    one factor for L∘dlog to have rank ≤ 1.
  * So C = (R_i)_ℂ ∪ (R_j)_ℂ, and d₁d₂ = 2. One equation of X is then linear, so C lies in a
    hyperplane. But (R_i)_ℂ + (R_j)_ℂ = ℂ⁴.
* In every case there is a contradiction. The second statement follows, since for n = 4 a D2
  component has r ∈ {1, 2}. ∎

* So for n = 4 the empty components of Lemma D2₀ never make up all of a generically reduced C.
  Whether the other kinds of bad component can fill C is the rest of the test.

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
