# EAC with density for products with a free surface: the assembled theorem

This note assembles the product half of milestone M2 of ROADMAP §7.3: V = X × W with W a free
surface, so that e := n − dim π₁(V) = 2. It states what is proved at paper level, and it checks
the case analysis branch by branch. Every branch is matched either with a theorem whose
hypotheses are verified there, or with an item of an explicit residue. Non-products with surface
fibres (M2 step 5) are not treated here.

**Status.**
* **Theorem M2_P [P].** Let X × W be free and rotund, with W a free surface and X an irreducible
  complete intersection of dimension n − 2. Existence holds as soon as the cone C of X has an
  *existence-good* component, and Zariski density as soon as it has a *density-good* one
  (Definition G₂, §1). The rows marked [Gal] use Gallinaro's Theorem 8.8, as Corollary GG does.
* **Corollary M2g [P] (almost every linear position).** Let W be free and schön, and X₀ free, with
  a generically reduced cone. For almost every g ∈ GL_n(ℂ), the exponential points of (gX₀) × W
  are Zariski dense.
  * For n ≤ 4, gC has no real points for almost every g, and this is Corollary G_Z.
  * For n ≥ 5 the real points of gC are not negligible. There Theorem E₂(a) supplies E_m charts
    at smooth real points, and Theorem Z_m gives density.
* **Corollary M2g_ℝ [P, Gal] (real X).** For X₀ with real coefficients, density holds for almost
  every A ∈ GL_n(ℝ) when C has a real-type component with a smooth real point. The chart is GG at
  a point with ℚ-independent coordinates, and density is Theorem ZI.
* **The residue (§3).** It consists of the products all of whose components are bad. A component
  can be bad only through the listed failures. The most substantial are:
  * density at s = 1 rational coincidences with a rank-one rational kernel (log-scale and corner
    charts);
  * non-curvilinear non-reduced components;
  * (E) failing with first-order data constant along the R-orbits;
  * real-type data at the end of the tangent-cone iteration;
  * degenerate contacts in the real-part regime, and non-schön W.
* **What this does not give.** It does not prove Zilber's conjecture. Non-products with e = 2, and
  all of e ≥ 3, are open (ROADMAP §7.3, M2 step 5 and M3). The residue is not known to be empty.
  Everything here is [P] and needs an independent check.
* *Since then (`SURFACE_FIBRES.md`, M2 step 5, part 1).* For non-products: Lemma ZR_V (density at
  end charts without (I), unless the component lies in a rational hyperplane), Theorem E₂_V, and
  Corollary Mg_V (density for almost every linear position, every e).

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
* *Real type* at ξ₀ means dim R′ = 2.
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
| (S) or (S′), R′ = 0 | some maximal σ with L′V_σ invertible (Theorem E₂(a), Lemma E₂′) | always (Theorem Z_m) |
| (S) or (S′), R′ = ℝr, r irrational | L′V_σ invertible at a cone with the sign condition, which exists when r vanishes on no ray (Theorem E₂(b), Lemma E₂′) | always (Theorem Z_m) |
| (S), rational R′ = ℝq (s = 1, not real type), w* attained | (E) (Corollary GG) [Gal] | (ZR) (Theorem ZR) |
| (S), as above, w* omitted | (E), (ν), h_D non-constant (Theorem LS₂(α) or (β)) | rank ker L ∩ ℤⁿ ≥ 2 with the analogue of (BC-ND) (Lemma PL, §4d) |
| (S), real type, s = 0 | (E) (Corollary GG) [Gal] | (I) at ξ₀ (Theorem ZI), or (ZR) |
| (S), real type, s ≥ 1, w* attained | (E) (Corollary GG) [Gal] | (ZR) (Theorem ZR) |
| (S), real type, s = 1, w* omitted | (E), (ν), h_D non-constant, W schön (Theorem GC, then LS₂c or LS₂(α)) | rank ker L ∩ ℤⁿ ≥ 2, with (BC-ND) (Lemma PL; LS₂c in case (γ)) |
| (S), real type, s = 2, w* omitted | the transversality conditions of Theorem BC₂ | a sheet plane through ξ₀ and (BC-ND) (Theorem Z_BC₂) |
| (T) | a non-degenerate contact of the tangent-cone quotient Q₁ (Lemma TC), for instance for almost every linear position when Q₁ has no real points | always at the resulting E_m contact (Theorem Z_m) |
| (M), curvilinear, real C′, F₂ real, θ* > 0 | some corner with the sign condition and N(ξ̂) invertible (Theorem E⁺₂; Corollary E⁺₂′) | a simple edge root and (NT) (Corollary Z⁺₂) |
| (M), curvilinear, (c) holds (for m = 2: θ* ≤ 0) | (E) and (F) or a non-exceptional value (Corollary KS₂) [Gal] | (I) at ξ₀ and a simple root w₀ of g (Corollary Z_KS₂) [Gal] |
| (S), (E) failing on an open set of real points of a real-type C′, r = 1 | always (Lemma CYL with Theorem PC) | not claimed (remark after Lemma CYL) |
| same, r ≥ 2, case B | (B2) (Proposition D2_B) | (B2) (Proposition D2_B) |
| same, r ≥ 2, case A | a non-degenerate root of the RO₂ limit system, for instance by Lemma RO (Theorem RO₂) | rational ξ₀, (RO-D) and (RO-w) (Proposition Z_RO₂) |

* (b), (E), (F), B and the face charts are those of `FACE_KRONECKER.md` and `BOUNDARY_EAC.md`.
* (I), (ZR) and (N) are those of `DENSITY_IRRATIONAL.md`.
* (ν), h_D, (BC-ND), (NT), (B2), (RO-D) and (RO-w) are those of `PRODUCTS_SURFACE.md`.

> **Theorem M2_P [P].** Let V = X × W be free and rotund, with W a free irreducible surface and
> X ⊆ ℂⁿ an irreducible complete intersection of dimension n − 2.
> * (1) If some component of C is existence-good, V has infinitely many exponential points.
> * (2) If some component of C is density-good, the exponential points of V are Zariski dense
>   in V.
>
> Rows marked [Gal] are conditional on Gallinaro's Theorem 8.8. Rows that use Theorem PS, GC or
> E₂(b), or regular ends at all cones, need W schön.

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
  or (F)/w* ∉ B. These are (S1) of `PRODUCTS_SURFACE.md` §6.

### 2.3 Smooth real points of C (type S)
* Theorem PS (§4c) lists one chart for every value of (R, s, real type, w* attained or omitted).
  The table rows are those of Theorem PS, with density added.
  * Rows E₂(a), E₂(b): E_m charts, density by Z_m.
  * Rows GG: Kronecker charts [Gal], density by ZI under (I) and ZR under (ZR).
  * Row LS₂(α)/(β), (T2) case: density only through Lemma PL, when ker L ∩ ℤⁿ has rank ≥ 2.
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
    density under (NT).
  * The blind case: Corollary KS₂ [Gal]. Density is Corollary Z_KS₂, under (I) and at a simple
    root w₀ of g. The KS₂ limit system is a smooth family over ε near A_{w₀}, so Theorem ZI
    applies with L := (g′(w₀)ℓ₁; ℓ₂).
  * For m = 2 the two cases are exhaustive (Lemma E⁺₂(d)).
* **(M) non-curvilinear** (both F_i singular along C′): no chart. Residue.

### 2.5 (E) failing (D2)
* Lemma D2: on a real-type component where (E) fails on an open set of real points, one rational
  R serves them, C′ + R_ℂ = C′, W is fibred by free curves in T_R-cosets, and X′ = π(X) is
  ℂ^{n−r} (case A) or a hypersurface (case B).
* r = 1 is Lemma CYL with Theorem PC (existence; density as in the remark after Lemma CYL, not
  claimed).
* r ≥ 2, case B: Proposition D2_B, with density, under (B2).
* r ≥ 2, case A: Theorem RO₂ at a ray of Trop(W) in R with a horizontal boundary curve. Lemma RO
  gives the root when c̃ is affine with a ∉ ℝ², and Proposition Z_RO₂ gives density at rational
  ξ₀.
* Left: c̃ constant along the orbits, non-affine c̃ without a root, vertical boundary curves,
  hyperplane fibres in case B, and r = 1 density.

### 2.6 What the check found
* **Gap: density at r = 1 (Lemma CYL).** Theorem PS's table has no density entry there.
  * Lemma CYL transfers existence only, and its remark says that density "is plausible by an
    Ax-type argument" but not claimed.
  * So the D2 row with r = 1 is EG, not DG. It is listed in the residue.
* **Gap: density at KS₂ points.** Closed by Corollary Z_KS₂ (`PRODUCTS_SURFACE.md` §2c), at
  simple roots with (I). Multiple roots of g stay in the residue.
* **Consistency: the rational rank-one rows.** With R = ℝq rational and w* omitted, Lemma Q says
  that q changes sign on no 2-cone, so Theorem E₂(b) is blind there. Theorem PS therefore sends
  this case to LS₂, as the table does. With w* attained, Corollary GG applies.
* **Consistency: types (S′) and (T) need C generically reduced along C′.** Otherwise the component
  is of type (M). Theorem Z_m's (d) is used only there.

## 3. The residue

A product X × W, free and rotund, with W a free surface, can fail to be covered by Theorem M2_P
only if every component of C is bad. A component is bad only through one of these failures.
1. **(N)** degenerate contacts: non-isolated, at non-regular ends, or face contacts without (b),
   (E) or (F)/w* ∉ B. This is (S1).
2. **(S), (S′)** degenerate sign or invertibility data: L′V_σ singular at every admissible cone,
   or r vanishing on a ray at every real point.
3. **Rational coincidences with omitted values:**
   * (ν) failing, h_D constant, or degenerate BC₂ data (existence);
   * density at s = 1 when ker L ∩ ℤⁿ has rank one. This is every s = 1 case for n = 4. Only rays
     of sheets are available there at log scale, and LS₂c planes spiral.
4. **Coincidence values in B** that are attained but exceptional (Proposition BR).
5. **(T)** iterated tangent cones that end in real-type data at first order, and degenerate
   contacts at the last level.
6. **(M)** non-curvilinear non-reduced components; non-real reduced normals; sign failures at
   every corner; the blind case with an omitted rational coincidence (a surface LS_S); density
   without (NT), and at KS₂ points without (I) or at multiple roots of g.
7. **D2** r = 1 density; and for r ≥ 2: c̃ constant along the R-orbits (the two-scale core),
   non-affine c̃ without a root, vertical boundary curves, hyperplane fibres.
8. **W not schön**, wherever a row uses regular ends.

I know no product in the residue, and I do not show that it is empty. By Corollary M2g it is a
null set in the space of linear positions, for every X₀ with a generically reduced cone and every
free schön W.

## 4. Where to go next

* **Non-products with surface fibres** (M2 step 5). The K-adic charts of `CURVE_FIBRES.md` for
  curve fibres (GKK, KC, E⁺_V, LS_V, Theorem R) have surface analogues: Theorem FK_V and Corollary
  GG_K exist; the rest of steps 1–4 must be redone with the fibre surface varying. That is where
  most of the remaining work for e = 2 lies.
  * *Part 1 is `SURFACE_FIBRES.md`:* the real-part regime and the end charts reached from smooth
    real points, with density (Lemma ZR_V, Theorem E₂_V, Lemmas E₂′_V and TC_V, Corollary Mg_V).
    What is left is listed in its §6.
* **The residue items 3 and 7** are the first targets on the product side. They are density at
  s = 1 log-scale points, and the two-scale core of D2.
