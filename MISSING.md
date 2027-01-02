# What is missing for a proof

> **Zilber's quasiminimality conjecture.** Every subset of ℂ definable with parameters in
> (ℂ; +, ·, exp) is countable or co-countable.

The conjecture is **open**. Nothing in this repository proves or refutes it, or refutes
exponential-algebraic closedness (EAC).

This file is the single list of what still stands between the work here and a proof. Other
files point here instead of keeping their own lists. Every Claude session that proves, refutes
or narrows something must update it (see `CLAUDE.md`). Precise statements of the residue items
are in the notes cited after each item.

**Labels.** [lit] published. [L] checked in Lean. [P] a written-out proof in this repository that
no outside expert has checked. [P, Gal] [P], and it uses Gallinaro's Theorem 8.8 (published; its
use here has not been checked by an expert). [C] open.

## 0. The shape of a proof

Two published theorems reduce the conjecture to statements about exponential equations.
* **Route A (Bays–Kirby 2018).** Show that every free rotund irreducible V ⊆ ℂⁿ × (ℂ^×)ⁿ of
  dimension n, in a family defined over a countable field K and at a parameter generic over K,
  has Zariski-dense exponential points (points (y, e^y) ∈ V). This splits into **existence**
  (EAC) and **density**. This project works on route A.
* **Route B (Wilkie 2024).** Show "no escape" (WACP_N) for every number N of unknowns. This is not
  possible: WACP_N is false for every N ≥ 6 (Theorem NW of `proof_side/WACP_FAILS.md` [P]). It
  holds for N ≤ 2 at paper level. Only a weakened form of the route is left (§4).

Write e := n − dim π₁(V), where π₁ is the projection to ℂⁿ. Known before this project [lit]:
n ≤ 2, e = 0, dim π₁(V) = 1 (with conditions), and V = linear space × variety. New here, at paper
level [P]: products X × W with W a curve (existence and density, every n), every V with
dim π₂(V) = 1, the "real-part regime" for almost every linear position of X, e = 1 and e = 2
outside explicit residues, the test case n = 4, e = 2 for every free X and W with a
generically reduced cone [P, Gal] (§2.4), and existence for n = 5, e = 2 for X a complete
intersection with generically reduced cone and W schön (§2.3).

## 1. The main gaps, in order of importance

1. **Chart completeness, the global step (ROADMAP A7).** For every free rotund V at a generic
   parameter, some direction or contact at infinity must carry a non-degenerate chart. This is
   proved class by class, never in general. It cannot be proved one component of the cone at
   infinity at a time: some degenerate components carry no exponential points at all while V
   has many elsewhere (Lemma D2₀, Example HD in `combined/PRODUCTS_SURFACE.md`). A global
   argument is needed that finds *some* good component. For n = 4 it is done when the cone C of
   X is generically reduced, for every irreducible X and every free W (Theorem N4 of
   `combined/GLOBAL_N4.md`, [P, Gal]; X free is part of X × W free).
   * When X is not a complete intersection, the charts are applied to a complete intersection
     Y = X ∪ X^L obtained by generic linkage, at limit points off the residual X^L
     (`combined/NONCI_N4.md`).
   * When W is not schön, they are read on an snc compactification of W, with two new chart
     types: wall contacts at divisors of coset or point type, and node charts at dependent
     corners (`combined/NONSCHON_N4.md`, `combined/SNC_REAL.md`).

   For n = 4 what is left is C not generically reduced (§2.4). There Theorem N4MR of
   `combined/MULT_GLOBAL.md` [P, Gal] (X a free complete intersection, W schön) leaves an
   explicit list of closed conditions, one kind per kind of component, none known to occur at
   every component of one product. For n ≥ 5, for X a complete intersection with C generically
   reduced and W schön, it is done for n = 5 (Corollary STQ₅ of `combined/STRUCTURE_QUOTIENT.md`
   [P]). For n ≥ 6 one configuration is left (Theorem STQ there; §2.3): C = π⁻¹(D) for one fibration
   subspace R of W with 3 ≤ dim R ≤ n − 3 and π(X) dense, and there only two special cases
   (Corollary WWQ of `combined/WEIGHTED_WALLS.md`). The proof is a structure theorem (Theorem STR
   there: all-bad products are one-direction cylinders) and a quotient theorem (Theorems QA and QB
   there: they have points after all). The n = 4 global steps (Theorems H, HR, Lemma G4) do not
   generalise, and the analogue of Lemma G4 is false for every n ≥ 5 (Example SR₅ of
   `combined/GLOBAL_N5.md`).
   * `combined/GLOBAL_N4.md` §1 assesses the global approaches: counting (Kazarnovskii), Gallinaro's
     method, the whole-cone topology, deformation, and a counterexample search. None finishes.
     * The count of order R² is the mass on C of the tropical current of Trop(W). The bad
       components of items 2 and 5 of §2.4 carry none of it, and the rational planes with (E)
       carry deg χ points per lattice point.
     * Its positivity, the analogue of Gallinaro's Lemma 7.9, holds for n = 4 and generically
       reduced C (Corollary MP₄₅ of `combined/POSITIVE_MASS.md`). For a single component it holds
       exactly when (E) does, for every n (Theorem NEX of `combined/PRODUCT_MASS.md`). For n = 5 it
       fails on all of C exactly for the one-direction cylinder configurations, such as Example SR₅.
       It also fails without reducedness, while points still exist: Example CI of
       `combined/MULT_PLANES.md` is a free complete intersection with W schön, C = 3·Π_ℂ, (E)
       failing, leading count 0, and ≍ R^{5/3} exponential points in B_R; at a D2 plane with
       unpinned ends the count is ≫ R^{1+θ} (Proposition UPC of `combined/MULT_UNPINNED.md`).
   * The far field at a real point, with the balancing of Trop(W) in the slices parallel to its
     tangent plane and at the rays of that plane, shows that a non-real component in no real
     hyperplane with a real point gives points (Propositions HQ₂, HQ₄, Theorem HR). With
     Theorem H this empties item 3 of §2.4.
   * The degree of the coincidence character gives Theorem KD (`combined/GLOBAL_N4.md` §4). On a
     rational plane with (E) it finds the points without deciding which point of the fibre they
     tend to. Proposition KD₂ treats a frozen offset on polydiscs adapted to the bad set of χ,
     so item 1 of §2.4 is empty (Corollary KD₄). With Theorem HR and Lemma G4 this gives
     Theorem N4.
   * For n ≥ 5 (`combined/GLOBAL_N5.md`): two distinct minimal fibration subspaces of a free
     surface span ℝⁿ (Lemma FPₙ), so if every component of C is cylindrical, all share one
     direction R and C = π⁻¹(D) (Theorem SR). Such configurations exist for every
     n ≥ 5 with every chart of `combined/ASSEMBLY_E2.md` §1 blind at each single component (Example
     SR₅). In case A with dim R = 2 their points come from the exponential sums on the logarithm of
     the quotient curve: if these had no zeros, the leading function would be harmonic for the
     tropical current of the curve, hence 0 (Theorem QA of `combined/STRUCTURE_QUOTIENT.md`). In
     case B the values omitted by a character cannot catch all quotient points (Theorems OVA, QB
     there). Real components in no rational hyperplane are good or cylindrical (Corollary RTₙ [P]),
     and rational (n − 2)-planes with (E) are good (Corollary RPₙ).
2. **Codimension e ≥ 3 (milestone M3).** Only almost every linear position of X is done
   (Theorems G, G_V; Corollary Mg_V), plus smooth real points with condition (E) [P, Gal]. Omitted
   coincidence values in codimension e ≥ 3 have no chart. A complexity measure that decreases
   along refinements of charts is also missing.
3. **The residues for e = 1 and e = 2** (§2): degenerate configurations, all given by closed
   conditions, none known to occur at every component of a single V.
4. **Density** at some charts (§3).
5. **Independent verification** of the [P] results (§5). Until then none of it is a proof.

Route B (§4) survives only in a weakened form.

## 2. Existence: what is left, class by class

### 2.1 Done (nothing missing beyond verification)
* e = 0 [lit]; n ≤ 2 [lit]; V = linear × variety [lit].
* Products X × W with W a free curve, any X of degree ≥ 2, any n: existence and density [P]
  (Theorems PC, PCZ). With Brownawell–Masser: every free rotund V with dim π₂(V) = 1 [P].
* Real-part regime (X has no real directions at infinity), products with W schön or not, for
  almost every linear position of X: existence and density [P] (Theorems W, G, Z_m; Lemma NS).

### 2.2 e = 1: non-products with curve fibres (Theorem M1, `combined/ASSEMBLY_E1.md` §3)
* *Existence* fails only through (N0) ownership (condition (CI′) fails and every otherwise good
  chart is degenerate), or a rational hyperplane in case (R) where Theorem R does not apply.
* *Density* also needs to avoid: (N1) coupled fibres, (N2) the case (NF), (N3) initial
  components of multiplicity ≥ 2, (N4) and (N5) multiple roots, (N6) rational hyperplanes where
  (OP3) or (Q) fails.

### 2.3 e = 2, general n
* **Products X × W, W a free surface** (Theorem M2_P, `combined/ASSEMBLY_E2.md` §3). A product is
  missed only if *every* component of the cone C at infinity is bad, through:
  degenerate contacts; degenerate sign or invertibility data; rational coincidence values
  that are omitted (degenerate boundary data) or exceptional, on rational planes only when the
  coincidence value moves (Corollary KD₅ of `combined/GLOBAL_N4.md`); iterated tangent cones with
  degenerate data; non-reduced components without a simple initial root (M); the D2 cases
  (non-rotund limits with a 2-dimensional rational kernel); contacts forced onto
  lower-dimensional cones of a log resolution of W. For n = 4 and X free the last are no
  obstruction: Lemma WD, Theorem LSD and Lemma PIN of `combined/NONSCHON_N4.md` give points
  there, at boundary divisors of coset or point type and at dependent corners of the
  resolution. What is left of non-schön W in general is the wall contacts at the interior rays
  of the resolution fan Σ̃ (rays inside a 2-cone of Trop(W); the configurations listed after
  Proposition TE of `combined/SNC_REAL.md`).
* **Products for n ≥ 5** (X a complete intersection, C generically reduced, W schön; Theorem Nₙ
  of `combined/GLOBAL_N5.md` [P]). The product is missed only if n ≥ 6, every component of C is
  cylindrical along one minimal fibration subspace R of W, 3 ≤ dim R ≤ n − 3, C = π⁻¹(D), and π(X)
  is dense in ℂⁿ/R_ℂ (Theorem STQ of `combined/STRUCTURE_QUOTIENT.md`). Components on which (E)
  holds give points: real ones by Theorem RC there and Corollary RPₙ, non-real ones because they
  carry mass (Theorem NEX of `combined/PRODUCT_MASS.md`, Theorem NMP of
  `combined/POSITIVE_MASS.md`).
  * *What is known there.* Some weighted cone X_e of X, e > 1, carries mass for the product of the
    fans of the quotient curve and of the fibre curve (Proposition MWC of
    `combined/PRODUCT_MASS.md`). If the mass charges an open cone, there are points (Proposition QC
    of `combined/STRUCTURE_QUOTIENT.md`).
    The same holds if it charges a wall Re y′ = 0 or Re z = 0 off Re y = 0 (Theorem WW of
    `combined/WEIGHTED_WALLS.md`), outside the exception X ⊆ {q·z = P(y′)}, see (i) below.
  * *What is missing* (Question QW of `combined/STRUCTURE_QUOTIENT.md`; Corollary WWQ of
    `combined/WEIGHTED_WALLS.md`): (i) X = {q·z = P(y′), G(y′, z̃) = 0}, z the coordinates along R,
    q rational, P a polynomial of degree ≥ 2, when the top form of G in z̃ is u(y′)g₀(z̃), u without
    usable zeros and g₀ hyperbolic in certain directions (Theorem PHX of `combined/FIXED_BASE.md`
    settles all other G; its §2 says what is needed); in both cases, by Theorem FBM there, a
    component of the cones at infinity of the fibres X_{y′} lies in a fixed hypersurface cone of
    R_ℂ, or the real symmetry (RS) holds; if they lie in a fixed cone, Theorems TLQ of
    `combined/REAL_ZEROS.md` and FHM, ISL of `combined/INTERMEDIATE_SCALES.md` leave only components
    of codimension 2 in R_ℂ that have no real asymptotic direction or depend on y′ only through slow
    terms, and rational exceptions (list in §3 of the latter); (ii) all mass of all X_e on real
    components that lie in {q·y′ = 0} or {q·z = A(y′)}, q rational, so that one of the two equations
    prescribes the value of a character of the quotient curve or of the fibre curve, and the other
    one has to be solved at the same time. All other real components with mass give points (Theorems
    RWD, RWH there). The first case is n = 6, dim R = 3.

  X not a complete intersection, C not generically reduced, and W not schön are not treated for n ≥
  5, except when (Q) alone applies: Theorems QA and QB need none of these hypotheses.
* **Non-products with surface fibres** (Theorem M2_V, `combined/ASSEMBLY_E2.md` §4.2): the same
  kinds, plus (TRI) or (TR) failing, real type without a transverse crossing, and omitted
  coincidences without (ED).

### 2.4 The test case: products X × W with n = 4 (the current front)
For X and W free, a component C′ of C is known to give exponential points unless it is one of
the following (details: `combined/ASSEMBLY_E2.md` §3a, `combined/PRODUCTS_SURFACE.md` §§2i, 4b).
C is the cone scheme of X, cut out by the top forms of I(X). Items 1, 3 and 5 and the first
bullet of item 2 concern components along which C is generically reduced. The rest of item 2,
and item 4, concern the others, with X a complete intersection and W schön where
`combined/MULT_GLOBAL.md` is cited.
* The charts of Theorem PS are written for complete intersections. For any irreducible X they
  are applied to a generic linkage Y = X ∪ X^L, whose cone is C + C_{X^L}, and only at limit
  points off ℙ(C_{X^L}), where Y = X (Propositions TRX and TRS of `combined/NONCI_N4.md`).
* For W not schön they are read on an snc compactification W̃: Theorem HS, Proposition RPS and
  Theorem N4S of `combined/NONSCHON_N4.md`; Theorem PSR, Proposition TD and Corollary N4R of
  `combined/SNC_REAL.md`.

1. *Empty* for free X. A rational real plane with (E) and a constant coincidence value gives
   ≍ R² points (Theorem KD, Proposition KD₂ and Corollary KD₄ of `combined/GLOBAL_N4.md` §4): the
   degree of χ, on polydiscs adapted to the bad set of χ when the offset is frozen. With a
   moving coincidence value, Corollary RP₂ of `combined/PRODUCTS_SURFACE.md` applies.
2. **A rational real plane where (E) fails** (W fibred by curves in cosets of the plane's torus).
   * *Generically reduced along the plane:* the quotient y′ is pinned (Lemma D2₀), and the
     two-scale core of Proposition D2₀⁺ is left only with the fibre a union of torus cosets in
     the zero direction. The order of the zero does not matter, by the Weierstrass preparation
     theorem (Corollary PN₁ of `combined/MULT_PLANES.md`). (With no zero at the first
     non-vanishing order the component is empty, which is allowed but not enough on its own.)
   * *Not reduced along the plane:* the ends of X over good directions are pinned and unpinned
     sheets. Pinned sheets carry Lemma D2₀ and Proposition D2₀⁺ sheet by sheet (Proposition PN,
     Corollary PN₁ there), and a moving pinned value gives points when e^{β₀} meets W′ at a
     non-real direction (Proposition PN₂ there). Unpinned sheets (y′ ≍ |z|^θ, 0 < θ < 1) give points
     if their leading coefficient has no constant direction (Corollary QU of
     `combined/STRUCTURE_QUOTIENT.md`), and otherwise ≫ R^{1+θ} points outside degenerate cases: the
     quotient condition is one equation with a free lattice index (Corollary UP₄, Propositions UP,
     UP_ℝ, UPC of `combined/MULT_UNPINNED.md`). Left: unpinned sheets of constant direction with
     (U1)–(U3) or (T5) failing at every puncture, and the degenerate cases of PN₁, PN₂.
   * *A cone made of such planes* is C = m·Π_ℂ for one plane, m = deg X ≥ 2 (Lemma G4m of
     `combined/MULT_PLANES.md`; no complete-intersection or reducedness hypothesis). It
     always gives points (Corollary QM₄ of `combined/STRUCTURE_QUOTIENT.md`).
3. *Empty.* A non-real component in no real hyperplane gives points: by Theorem H if it has no
   real point, by Theorem HR of `combined/GLOBAL_N4.md` if it has one (the far field at a real
   point, with the balancing of Trop(W) in the slices parallel to the tangent plane and at the
   rays of that plane), and by Lemma CYL if W is invariant under a one-dimensional subtorus.
4. **Other components of multiplicity m ≥ 2 (M).**
   * *Non-real, or real without a real arc* (`combined/MULT_GLOBAL.md`): good unless some ray of
     Trop(W) carries a blind arc of their contacts (C′ not curvilinear, the next-order invariant
     a ≡ 0 on C′, the exceptions (E1)–(E3) of Corollary BS₂, or (E2) at m = 2 with an omitted
     constant value, Proposition BW), by Theorems HM, HRM and Corollary HM₁. Theorem E_m needs
     only an isolated root (Lemma EM).
   * *Real with a real arc, not a rational plane* (`combined/BRANCHES_M.md`): near a generic
     real direction X is a union of branches, Puiseux graphs over C′ of weight α_b < 1 (Lemma
     BI). A branch of positive weight gives points at every corner where N_σ^{−1}Im Ω_b lies in
     the open quadrant (Theorem BP): no simple, or even isolated, initial root is needed. A
     branch of weight ≤ 0 gives points by Theorem B0 [Gal], or at an omitted rational
     coincidence by Proposition LSB. Left, as closed identities along an arc of C′_ℝ, (A1)–(A2)
     (every branch of weight ≤ 0 with a constant coincidence value and a degenerate next order)
     or (B1)–(B2) (every branch of positive weight blind: an improper normal projection, or
     every rotated leading vector on a ray half-line with the second order failing,
     Propositions SO, SO₂); §9 there.
   * *Rational planes with (E)* (`combined/MULT_GLOBAL.md`): the end of X is m branches with
     Puiseux exponents < 1, and the plane is good unless every branch is of kinds (R1)–(R3) of
     Theorem KDM (a bounded branch with moving coincidence value in the bad set of χ, an escaping
     branch with real direction on the image of a ray, an oscillating branch in the frozen
     rank-one case).
5. **The rest of D2** (for every free W, Proposition TD of `combined/SNC_REAL.md`): non-affine
   first-order data without a root (on pinned sheets: moving pinned values whose exponential
   misses W′ at every non-real direction, Proposition PN₂ of `combined/MULT_PLANES.md`). When all of
   C is one such plane there are always points (Corollary QM₄). A divisor in R horizontal over the
   quotient curve always exists on a suitable snc compactification (Lemma OD of
   `combined/SNC_REAL.md`).

Where n = 4 stands. By Theorem N4 of `combined/GLOBAL_N4.md` [P, Gal], X × W has infinitely
many exponential points when X and W are free and C is generically reduced: items 1 and 3 are
empty, and the planes of items 2 and 5 cannot make up C (Lemma G4, with deg X̄ or the
connectedness of X̄ ∩ H_∞ in place of a product of degrees). Items 2 and 5 still occur, as
components that may carry no points.
* X need not be a complete intersection. Generic linkage gives a complete intersection
  Y = X ∪ X^L whose charts see only X off the finite set ℙ(C) ∩ ℙ(C_{X^L}). No chart that the
  proof needs sits at a point of that set, not even where ℙ(C) is not a local complete
  intersection (`combined/NONCI_N4.md`, Lemmas GL, SX, MV, BLX and Proposition TRX).
* W need not be schön. Theorems H and HR, Theorem KD, Corollary RP₂ and Lemma G4 do not use
  schönness. The ray lemmas hold on an snc compactification, with Lemma WD at divisors of coset
  or point type and Theorem LSD at dependent corners (Theorem N4S, Lemma PIN of
  `combined/NONSCHON_N4.md`). The real-type rows hold there too, Theorem GCR replacing Theorem
  GC (Theorem PSR and Corollary N4R of `combined/SNC_REAL.md`). Proposition TRS of
  `combined/NONCI_N4.md` checks that the two changes combine.

Density. For X a free complete intersection and W schön, with C generically reduced, the
exponential points are Zariski dense (Theorem N4_Z of `combined/DENSITY_N4.md` [P, Gal]) except
possibly when W is invariant under a one-dimensional subtorus and Propositions Z_CYL and Z_CYL′
fail at every good ray, or when every component is a plane without (E) or *planar-walled*: not of
real type, in a rational hyperplane crossed by no cone of Trop(W) at a non-exceptional
direction, with the imaginary parts of every wall arc in a rational plane (§3).

What is left for n = 4: C not generically reduced. For X a free complete intersection and W
schön, Theorem N4MR of `combined/MULT_GLOBAL.md` [P, Gal] says that X × W has infinitely many
exponential points unless some component is not a rational plane without (E), and every component is
a reduced D2 plane or in the residue of items 2 (non-reduced planes) and 4 above.

The non-reduced charts have not been combined with the linkage of `combined/NONCI_N4.md` or the
snc charts for non-schön W. (X not free does not arise: freeness of X × W, in the sense of
Bays–Kirby's Definition 7.1, includes it.)

## 3. Density: what is left

Density holds at every non-degenerate chart for which existence is proved [P] (Theorems Z_m, ZI,
Z_GK, ZR, ZI_K, ZI_KK, PCZ and others), except:
* aligned resonances in rank ≥ 2 (failures of Theorem ZR);
* K-adic rays failing (ND), reduced to the genericity condition (OP3) and the non-vanishing (Q);
  the LS_V′ (iii)/(iv) charts;
* Rouché charts at initial components of multiplicity ≥ 2, except the (M) end charts of
  products: Corollary ZB of `combined/BRANCHES_M.md` gives density at every point of Theorem BP
  under (NT_b), or for free X, so Corollaries Z⁺⁺₂ and Z⁺⁺₂′ hold at isolated roots of any
  multiplicity;
* E⁺-type charts whose edge polynomial has only multiple roots, except Theorem E⁺₂ for products,
  where Corollaries Z⁺₂ and Z⁺₂′ hold at multiple edge roots (Corollary ZB);
* the (M) charts on branches of `combined/BRANCHES_M.md` (Propositions SO and SO₂, Theorem B0
  and Proposition LSB), and the global charts at components of multiplicity ≥ 2 of
  `combined/MULT_GLOBAL.md` (Lemma EM, Corollary BS₂, Propositions BW, KE, KO; Corollary KD₃
  holds on the bounded branches of a rational plane outside (R1));
* at non-reduced D2 planes: the points of Propositions UP, UP_ℝ, UPC of
  `combined/MULT_UNPINNED.md` (not attempted), and in case B the line fibres of
  `combined/MULT_PLANES.md` §3 with varying direction without (DV), or with a constant rational
  direction, where over each quotient point the exponential points lie on finitely many lines;
* s = 1 log-scale points at isolated real points of components that are not of real type (real
  corner charts at an irrational ξ₀, and (D-free), (Seg), (ν₁) failing). On components of real
  type these charts are density-good for n = 4 (Corollary ZS₁ of `combined/DENSITY_N4.md`: the
  direction moves in an open set, and Lemma TS replaces the ray and segment counts), and
  Theorem N4_Z does not need them at isolated real points;
* non-products: the Kronecker-type and log-scale charts on components in rational hyperplanes;
  end charts for e ≥ 3 in degenerate face cases;
* n = 4: arcs of wall contacts (Lemma W₈, Theorem LS_W⁺) whose imaginary parts lie in a rational
  plane, as for every ray at a rational quadric cone definite on a rational hyperplane: the
  canonical sheets then lie in finitely many lattice planes, the (PL3) question of Lemma PL
  (Proposition ZW and the planar-walled components of Theorem N4_Z, `combined/DENSITY_N4.md`).
  The other n = 4 charts that Theorem N4 can end at, for X a complete intersection and W schön,
  are density-good: Theorem E_m (Theorem Z_m); wall arcs with a rational relation of rank ≤ 1
  (Proposition ZW, through Theorem ZI or the thin-slab count of Lemma TS and Proposition ZS);
  the charts of Corollaries RP, RP₀ and Lemma FC on components of real type (Corollaries ZS₁ and
  ZG); every rational plane with (E) for free X, including the coset case of Corollary RP₂ with
  E_κ ⊆ B (Proposition CS, Corollary ZP). On rational planes with (E) density also holds for
  every n when the coincidence value is constant or leaves the bad set somewhere (Corollaries
  KD₃ and KD₅ of `combined/GLOBAL_N4.md`); for n ≥ 5 the moving values of Corollary RPₙ of
  `combined/GLOBAL_N5.md` that stay in the bad set of χ are open;
* n ≥ 5: the points of Theorems QA and QB of `combined/STRUCTURE_QUOTIENT.md` (QA does not locate
  them; QB finds infinitely many, not a dense set), and the chart at a puncture of the quotient
  curve (Proposition D2_A of `combined/GLOBAL_N5.md`); the points of Lemma E₂ᶠ there are Zariski
  dense whenever Theorem Z_m applies;
* the new charts for X not a complete intersection or W not schön (`combined/NONCI_N4.md`,
  `combined/NONSCHON_N4.md`, `combined/SNC_REAL.md`): Lemma WD, Lemma PIN and Theorem LSD, and
  the transfer of the density theorems through the linkage;
* everything not yet shown to exist (§2).

## 4. Route B (weakened form)

WACP_N for every N, the hypothesis of Wilkie's criterion, is false (Theorem NW and Corollary NW1 of
`proof_side/WACP_FAILS.md` [P]). This does not refute quasiminimality. What is left:
* **No escape in almost every direction** [C]: Question WG of `proof_side/WACP_FAILS.md` §7. For a
  good segment λ, a new generic coordinate a and a system f, are the directions ω for which some
  branch of f escapes along (λ, a + tω) a meagre set? A positive answer for all f and all
  countable K implies the conjecture (Proposition RW there [P]). The case m = 0 alone gives the
  Bridge for f (Proposition WB there [P]). Nothing is proved for non-triangular f with N ≥ 3
  unknowns.
* WACP_N for N = 3, 4, 5 [C] (Question NE there). It would extend the fragments that come through
  the Bridge, not prove the conjecture. Linear speed, the tool for N = 2, fails for every N ≥ 3
  (Theorem SP there [P]).
* The Reduction Lemma in its staged case, needed only on the direct Bridge route [C].

## 5. What must be checked by someone else

Every [P] result. In order of how much rests on it:
1. Theorem W and the sheet argument (Lemma T, `combined/GOOD_FANS.md` §§5b–5c); Theorems GER and
   E_m (`combined/END_ROUCHE_GENERAL.md`).
2. Theorem GK with Proposition C2; Theorem BG and Proposition BR, the use of Gallinaro's theorem
   (`combined/BOUNDARY_EAC.md`); Theorems FK and FG.
3. The density theorems Z_m, ZI, ZR.
4. Theorems PC and PCZ; Theorem PS and the surface charts; the K-adic charts of
   `combined/CURVE_FIBRES.md`; the n = 4 global argument (Lemma H, Theorem H and its corollaries,
   `combined/PRODUCTS_SURFACE.md` §2i; Theorem HR with Propositions HQ₂ and HQ₄, which empty
   item 3 of §2.4, Proposition KD₂ and Corollary KD₄, which empty item 1, and Theorem N4,
   `combined/GLOBAL_N4.md` §§2, 4, 5). For X not a complete intersection, the linkage of
   `combined/NONCI_N4.md` (Lemma GL and Propositions TRX, TRS with their tables). For W not
   schön, Lemmas SK, WD, PIN, Theorem LSD and Theorem HS of `combined/NONSCHON_N4.md`, and
   Lemma QR and Theorem GCR of `combined/SNC_REAL.md`. For C not generically reduced, Theorem BP
   and Lemma BI of `combined/BRANCHES_M.md`; Lemmas EM, ME, Proposition BS, Corollary BS₂,
   Theorems HM, HRM, KDM and N4MR of `combined/MULT_GLOBAL.md`; Lemma G4m, Proposition PN,
   Corollary PN₁, Proposition PN₂ and Theorem NR of `combined/MULT_PLANES.md`; Proposition UP
   and Corollary UP₄ of `combined/MULT_UNPINNED.md`. For n ≥ 5, Lemma FPₙ, Theorem SR,
   Proposition D2_A with Lemmas REG and FT, Lemma E₂ᶠ, Corollaries RTₙ, RPₙ and Theorem Nₙ
   (`combined/GLOBAL_N5.md`), and all of `combined/POSITIVE_MASS.md`, above all Lemmas SMP and HI,
   Propositions NRP, FF and PF, and Theorem LSₙ; Theorems RIG and WPF of `combined/PRODUCT_MASS.md`
   (steps 3–6 of the first; in the second the limits Z_β at a real point, and the use of
   Kalkbrener–Sturmfels' theorem), on which Theorem NEX rests; Lemma LVW, Theorem WW (the change of
   N in case (II), and step 3) and Theorems RWD (cases (β) and 2(b)) and RWH of
   `combined/WEIGHTED_WALLS.md`; Theorem PHX of `combined/FIXED_BASE.md` (step (a2), and step 1 of
   (c)), and Theorem FBM there (steps 3–5); Lemmas TRP (step 3) and TRI and Theorem TLQ (the re-use
   of the proof of Theorem QA) of `combined/REAL_ZEROS.md`; Lemma CRO (the same) and Theorem ISL
   (case (b)) of `combined/INTERMEDIATE_SCALES.md`; and, in `combined/STRUCTURE_QUOTIENT.md`, Lemmas
   AS and LOC and Theorem RC, then the quotient theorems: Lemma LBT and Theorem QA (the Wronskian
   bound and the use of Lemma SMP), and Theorem OVA (the case division, and van der Waerden's
   theorem in cases I–III) with Theorem QB.
5. On route B: Theorem NW of `proof_side/WACP_FAILS.md`, which refutes the hypothesis of a published
   criterion (first Lemma ST, one stage of the escaping path, then the choice of integers in §5);
   Propositions RW and JT; and `proof_side/LEMMA_G.md` §4 (a specialist's check).

Also to confirm with an expert: that the classes "hypersurface × free curve" for n ≥ 3 are new
(ROADMAP §1).

## 6. The transfer to Bays–Kirby's generic fibres

Route A needs the results above at a parameter generic over K, for every V in a K-definable
family (Bays–Kirby, Thm 11.6). The non-degeneracy conditions used are Zariski-open, so they hold
at a generic parameter as soon as they hold for one member; the real sign conditions are handled
in the real-part regime by C = −C (ROADMAP §6). What is missing is the families in which some
condition fails identically, which are exactly the residues of §2 and §3.
