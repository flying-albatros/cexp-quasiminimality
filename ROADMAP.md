# Quasiminimality of ℂ_exp: the arguments, simplified, and the road to a full proof

This is the entry point to the project. It states the goal and gives the arguments that matter,
in their simplest form. It then lists what is still missing for a full proof, in the order in
which to attack it. The detailed notes hold the full proofs, the numerics and the dead ends;
Appendix B maps this document to them.

**Status labels.** ~~Nothing here is refereed.~~ One referee pass has been made
(**[`REVIEW.md`](REVIEW.md)**). It checked the proofs, the Lean code, the literature and the
numerics, repaired what it could and downgraded what it could not. Nothing has been refereed by
an outside specialist.

| Label | Meaning |
|---|---|
| **[lit]** | Published |
| **[L]** | Machine-checked in Lean 4: no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound` only |
| **[P]** | Written-out paper proof in this project, not refereed by an outside specialist. Where `REVIEW.md` checked it, the entry cites the review item |
| **[P*]** | Paper proof resting on Lemma T (§4.4), which still needs an independent check. *After the review, no result carries this label: Lemma T was checked and repaired (REVIEW.md #A1)* |
| **[C]** | Open: a conjecture or a missing step |
| **[N]** | Numerical evidence only |

**Bottom line.**
* Zilber's conjecture is still **open**.
* **Route A (existence).** One large class is settled on paper: products X × W with W schön, in
  the "real-part regime", for almost every linear position of X (Theorem G, §4). *Since then:*
  schön can be dropped (Lemma NS, `combined/END_ROUCHE_GENERAL.md` §3(c)): a log resolution has
  regular ends at the cones of its boundary complex, which cover Trop(W).
  * *Review:* the newest step, Lemma T, has now been checked. Its incidence count was wrong and
    has been repaired, and the sweep needed one extra argument (REVIEW.md #A1–#A2).
  * The repaired proof does not use dim X ≤ n/2. So weak RI (Theorem W) is now [P] in every
    codimension (#A3), and Theorem G applies to every dim X with C_X ∩ iℝⁿ = {0}.
  * Zariski density: the general argument, Proposition Z of `END_ROUCHE_GENERAL.md`, is valid
    only in the case σ = 0 (#A7). *New since the review:* Theorem Z_m (`combined/DENSITY_EM.md`)
    proves density at every end of Theorem E_m when X is free, for every dim W. So Theorem G now
    gives Zariski-dense exponential points (Corollary G_Z). This needs an independent check.
    Density for non-products is still open.
  * Products with a curve are settled outside explicit residual cases (§5). *Then
    (`combined/PRODUCTS_CURVE.md`, Theorem PC) [P]:* every irreducible hypersurface of degree ≥ 2
    times every free curve has infinitely many exponential points, so the residual cases are
    gone. *Newest (`combined/DENSITY_CURVE.md`, Theorem PCZ) [P]:* these exponential points are
    also **Zariski dense**. So for this class (X irreducible of degree ≥ 2, W a free curve) the
    conclusion of Zilber's conjecture holds at paper level: existence and density. The new
    density argument needs only one ray of lattice points carrying infinitely many exponential
    points (Lemma RR, a resultant in the ray parameter with log u as a variable; Lemma A, Ax's
    theorem on the ray curve).
    * With d = 1 (Corollary PCZ₁) and Brownawell–Masser, this settles **every free rotund V with
      dim π₂(V) = 1**, in every n. Such a V is π₁-dominant or a product X × W with W a curve.
  * *Products with a surface (`combined/PRODUCTS_SURFACE.md`) [P].* In the imaginary regime every
    smooth real point of C gives a chart, under non-degeneracy conditions listed in one table
    (Theorem PS). The key steps are:
    * Theorem E₂: off real type, pushing the direction off a real point gives an end chart, by
      Gordan's alternative and connectivity of Trop(W). Where r vanishes on a ray, Lemma E₂ρ
      decides at second order, for n = 4 and for rational r too, and Lemma E₂π, projecting from
      the ray, at every order, up to a real projected branch or a flat star;
    * Lemma E₂χ (n = 4): in real type, where a real tangent plane crosses the relative interior
      of a cone of Trop(W), contacts in the real-part regime give E_m charts, without
      Gallinaro's theorem;
    * Theorem GC: in real type, a good corner always exists, so there is no D·D < 0 obstruction;
    * Theorem BC₂: two rational characters.

    Still open for surfaces: no smooth real point (degenerate real-part contacts, or all real
    points singular), the listed non-degeneracy conditions, non-schön W, and density at the
    log-scale and boundary charts. *Since then:* non-schön W is Lemma NS. Density at the boundary
    charts is Theorem Z_BC₂ and Proposition Z_RO₂, and on rays of the s = 1 log-scale charts it
    is Proposition Z_LS₂, with Propositions Z_LS₂c and Z_LS₂β for spiralling corners and
    drifting sheets, and Proposition Z_LS₂ι for segments at irrational ξ₀. What is left is listed
    in `combined/ASSEMBLY_E2.md` §3.
  * *New since the review:* non-products in the real-part regime have exponential points for
    a.e. linear position too (Theorem G_V, `combined/FIBRE_FAN.md`). This needs K-adic boundary
    coordinates (Theorem KGER), the complete-intersection hypothesis (CI) and a regularity
    condition (TRI). Density is open there.
  * *New since the review:* degenerate contact, the residual class of the real-part regime, is
    handled on lower faces in the dense case (Theorem FK, `combined/FACE_KRONECKER.md`). On walls
    everything except a rank-1 rational coincidence is handled (Corollary FK1). In any
    codimension, rational contact sets are handled when a linear map Λ has full real rank
    (Corollary FK2). ~~What remains is a real-rank-deficient residue, as for products with a
    curve.~~
  * *Newer:* the boundary problem left by Theorems FK and GK is exponential-algebraic closedness
    for "linear space × variety", the case Gallinaro proved (Selecta Math. 2023, Thm 8.8)
    (`combined/BOUNDARY_EAC.md`).
    * So degenerate contact (A4) and real directions at infinity (A6) give exponential points
      whenever the boundary data are rotund (h étale somewhere) and additively free (no
      rational vector in the row space of Λ). Otherwise one coincidence condition decides.
    * The real-rank-deficient residue, the subspace lemma and GK3's isolatedness are no longer
      needed for existence.
    * What is left of A4/A6: non-rotund boundary data and rational coincidences. Density of
      these points is open.
    * *Then (`BOUNDARY_EAC.md` §8):* A4 and A6 are closed as mechanisms.
      * The limit problems are "affine × variety". The isolatedness of the contact is part of
        rotundity, and (CI) is dropped.
      * The leftover cases are degenerate next-order limits, merged into chart completeness
        (A7), which is now the only open existence step of route A.
  * *Density (`combined/DENSITY_IRRATIONAL.md`, Theorem ZI):* exponential points are Zariski
    dense at every non-degenerate chart whose direction has ℚ-linearly independent imaginary
    part. This covers real directions of any V (complex X included), face contacts and
    maximal-cone contacts. Resonant directions of real type are covered by Theorem Z_GK. Open:
    other resonant directions, and non-products in the real-part regime.
  * *Resonant directions (Theorem ZR) and chart completeness (`combined/CHART_COMPLETENESS.md`).*
    * Density holds at resonant directions under an Ax–Schanuel criterion. Its failures are
      degenerate for density.
    * For products with a curve, the residual cases of Theorem P are reduced to a doubly
      degenerate class (Theorems RA, LS, P⁺). This uses the first logarithmic-scale chart.
    * *Then (Theorems E⁺ and Q₂, `CHART_COMPLETENESS.md` §§2.5–2.6):* a Newton-polygon step at
      multiple real factors handles most singular real zeros. Products of a **quadric** with a
      free curve are settled completely (existence; for n ≥ 3 apparently a new class, to be
      confirmed by an expert).
    * *Then (Theorems LS⁺, P⁺⁺ and Q₃, §§2.7–2.9):* the log-scale chart works at every contact
      order, and every smooth real zero of Φ_d gives points. Products of a **cubic** with a free
      curve are settled too (existence).
    * *Then (`combined/PRODUCTS_CURVE.md`, Theorem PC):* **all products of a hypersurface with a
      free curve have exponential points** (existence, every degree).
      * If the real zero set of Φ_d has dimension ≤ n − 2, Theorem E applies. Otherwise a real
        factor with smooth real zeros gives points: through Lemma S, through E⁺, or through two
        new charts, a singular Kronecker chart and a singular log-scale chart with a two-scale
        Newton polygon.
      * For n ≥ 3 this class seems to be outside the literature (an expert should confirm).
      * ~~Density for it, and A7 for general V, remain open.~~ *Then
        (`combined/DENSITY_CURVE.md`, Theorem PCZ):* density holds too, in every case. One good
        ray suffices: Lemma RR turns vanishing at the integer points of a ray into vanishing on
        an analytic ray curve, and Lemma A (Ax's theorem) makes every ray curve Zariski dense.
        A7 for general V remains open.
    * *Then (`combined/PRODUCTS_SURFACE.md`), surfaces, first step:*
      * Rotundity is no longer automatic (Proposition RS).
      * An inventory of what the existing charts give (Theorem PS₀).
      * An omitted coincidence value becomes the value of the character on a whole boundary curve
        D (Lemma B).
      * A log-scale chart at D (Theorem LS₂) covers cases (α) and (β). In (β) the lattice sheets
        drift like log K to absorb a logarithmic term; this is checked numerically to K = 10³⁰.
        *Correction (later):* (β) needs the function Θ := κe^{−kh_D/λ} on D to be non-constant,
        not just h_D in some coordinate. Lemma HD says when Θ is constant, and Example HD
        (`combined/num/hd_check.py`) shows that the chart then has points only where an
        arithmetic condition holds.
      * The new obstruction is case (γ), the real type (all of n = 3). There the balance needs a
        corner of D and a sign condition, the 2-dimensional analogue of E_m's orthant condition.
        **Surfaces are not settled.**
      * *Then (same note, §4a): the corner chart, Theorem LS₂c [P].*
        * At a regular corner of D, the second row fixes log u₂ as a complex linear function of
          log u₁. Under the corner condition (CC), every sheet near Kξ₀ gives an exponential point,
          with no Kronecker condition. In case (γ), (CC) is the sign condition
          (r·v_ρ)(r·v_{ρ′}) < 0.
        * The points run along the irrational direction v_* ∈ relint σ with r·v_* = 0.
        * The balancing identity Σ m_j v_{ρ_j} = −(D·D)v_ρ gives a working corner whenever
          D·D ≥ 0 (Corollary BC; for example, planes).
        * Checked numerically for n = 3 and n = 4 to K = 10³⁰.
        * Open: D·D < 0 with every corner failing, and a global argument.
    * Chart completeness in general (A7) remains the core open problem.
  * *Non-product density (Theorem ZI_K, `DENSITY_IRRATIONAL.md` §5b):* density at non-degenerate
    maximal-cone K-adic charts. So at every non-degenerate chart for which existence is proved,
    density now holds outside aligned resonances.
  * *Non-products with curve fibres, and K-adic charts (`combined/CURVE_FIBRES.md`) [P].* When
    the fibre coefficients have different y-degrees, the limit fibre is replaced by a K-adic
    tropical curve or variety of the fibre.
    * This gives existence for curve fibres under (TR°), outside a small residue
      (Theorem PC_V), with density at irrational directions and along rays satisfying (ND).
    * (TR°) is the weak form from §7f of that note: no schön condition, admissible systems of
      equations, and non-orthogonality in place of freeness (Theorem TR°).
    * (CI) is not needed (§7g, Theorem CI_K). It survives only at Rouché charts and multiple
      roots, and only when another component of the zero set also dominates X.
    * For e ≥ 2 it gives cell charts and Theorem KC_e; it also gives non-product face charts
      (Theorem FK_V, `FACE_KRONECKER.md` §6).
    * §7.0 has a table of the status of every class.
  * *Milestones M1 and M2 assembled [P].* `combined/ASSEMBLY_E1.md` (Theorem M1) covers
    dim π₁(V) ≥ n − 1. `combined/ASSEMBLY_E2.md` covers e = 2: Theorem M2_P for products with a
    free surface and Theorem M2_V for non-products with surface fibres (from
    `combined/SURFACE_FIBRES.md`).
    * Each is a table of existence-good and density-good components of the cone C_X, with an
      explicit residue of degenerate cases. No V is known to lie in a residue, and none is shown
      to be empty.
    * For almost every complex linear position of X, density holds for every fibre dimension
      under (CI), a generically reduced cone and TRI* (Corollary Mg_V). Lemma ZR_V removes the
      irrationality condition at non-product end charts off rational hyperplanes, and for e = 2
      Proposition Z_q covers the end charts on rational hyperplanes. So the old statement
      "density for non-products is open" now holds only at aligned resonances of Kronecker-type
      and log-scale charts, at end charts for e ≥ 3 in degenerate face cases, and at degenerate
      charts.
    * The strata e ≥ 3 (M3) are open beyond generic linear position.
* **Route B (no escape).** WACP for two unknowns rested on three unrefereed steps (§8).
  *Review:* each has now been checked once, with small repairs (REVIEW.md #B1–#B5). So WACP₂ is
  [P]. A specialist's check of `LEMMA_G.md` §4 is still advisable.
* §7 gives the status by class and regime (§7.0), the open steps of both routes (§7.1–7.2), and
  the milestones toward a proof (§7.3). M1 (dim π₁(V) ≥ n − 1) and M2 (surfaces) are assembled
  with explicit residues. Since some degenerate components carry no exponential points at all,
  the next step is a global one: showing that some component of C_X always has a good chart,
  first for products with n = 4. General V (M3) and independent verification follow.

---

## 1. The goal and the two reductions

> **Zilber's quasiminimality conjecture.** Every subset of ℂ definable with parameters in
> ℂ_exp = (ℂ; +, ·, exp) is countable or co-countable.

Two published theorems reduce it to statements about systems of exponential equations.

**Route A: existence (Bays–Kirby, ANT 2018). [lit]**
* **Thm 1.5.** Quasiminimality follows from **exponential-algebraic closedness (EAC)**: every
  free rotund irreducible V ⊆ ℂⁿ × (ℂ^×)ⁿ of dimension n has Zariski-dense exponential points
  y, meaning points with (y, e^y) ∈ V.
* **Thm 11.6.** It is enough to have this for components of fibres V_α of K-definable families,
  for one countable ecl-closed field K, at parameters α that are generic over K ("generic
  Γ-closedness").
* **Thm 11.9.** It is also enough to have it for all but countably many V.
* **Known [lit]:**
  * n = 1;
  * dim π₁(V) = n (Brownawell–Masser; Zariski density: Aslanyan–Kirby–Mantova, IMRN 2023,
    Thm 5.1);
  * dim π₁(V) = 1 without vertical projections (Mantova–Masser);
  * V = L × W with L linear (Gallinaro; his Theorem 8.8 needs only *additive* freeness and
    rotundity, and `combined/BOUNDARY_EAC.md` uses it for the boundary problems of route A);
  * all of n = 2, from these together.

  Here π₁ is the projection to ℂⁿ. Essentially everything with n ≥ 3 and 2 ≤ dim π₁(V) ≤ n − 1
  is open.

**Route B: no escape (Wilkie, Model Theory 3, 2024). [lit]** Quasiminimality follows from
**WACP_N for every N**:
* Let λ: [0, 1] → ℂⁿ be a generic segment.
* Let w: [0, r) → ℂ^N, with r ≤ 1, be a continuous branch of *non-singular* solutions of an
  exponential-polynomial system f(λ(t), w) = 0 of N equations.
* Then w(t) does not tend to ∞ as t → r.

Wilkie proved N = 1, and sketched "diagonal" systems.

*Review note (REVIEW.md #F1).* "Generic" is over a countable real-closed field K that Wilkie fixes
once. For definable sets with arbitrary parameters, WACP is needed over every such K, or over
one K that contains the parameters. The Bridge (§8) uses it in that form.

Route A asks that solutions **exist**, and route B that they **do not escape**. Both are
governed by the same asymptotics: solutions leave compact sets only through the *ends* of the
varieties involved, where initial (tropical) systems take over. Either route suffices on its
own.

## 2. Notation

* **Varieties.** V ⊆ ℂⁿ × (ℂ^×)ⁿ, X := closure of π₁(V), and k := dim X. A *product* is
  V = X × W, with W ⊆ (ℂ^×)ⁿ of dimension n − k.
* **Asymptotic cone.** C_X ⊆ ℂⁿ is the asymptotic cone of X, a complex algebraic cone of
  dimension k. For X = {Φ = x} it is Z(Φ_top), when that has dimension k.
* **Tropical fan.** Trop(W) ⊆ ℝⁿ is the tropical fan of W, of codimension k. "Fan" below always
  means a balanced rational fan with positive weights.
* **Ends.** An *end* of W is a maximal cone σ of a unimodular fan structure on Trop(W). It is
  *regular* if the closure of W in the toric variety is smooth and transverse to the orbit O_σ
  at some point of it. If W is schön, every end is regular (Tevelev, Hacking). Linear spaces and
  generic complete intersections are schön.
* **Good fans.** A fan Σ of codimension k is **good** if Re(C) ∩ Σ ≠ {0} for every complex
  algebraic cone C ⊆ ℂⁿ of pure dimension k with C ∩ iℝⁿ = {0}. Here Re(C) := {Re ζ : ζ ∈ C}.
  Since C is a complex cone, C ∩ iℝⁿ = {0} is the same as C ∩ ℝⁿ = {0}: "C has no real points".

## 3. The organising dichotomy

Let y_j be exponential points of V with |y_j| → ∞. Every limit ζ of y_j/|y_j| lies in C_X.

* **Imaginary regime: C_X ∩ iℝⁿ ≠ {0}.**
  * X has real directions at infinity. When k > n/2 this is the typical case: the real points
    of C_X have expected dimension 2k − n > 0, and they exist, for instance, if all degrees are
    odd.
  * Exponential points can be found near y ≈ 2πiKξ₀ with e^y in a *compact* part of the fibre.
    They are produced by **Kronecker density** of the lattice sheets (§5).
* **Real-part regime: C_X ∩ iℝⁿ = {0}.**
  * This is the generic case when k ≤ n/2. It also occurs, on open sets, for larger k; for
    example {z₁² + ⋯ + z_n² = 0} has no real points.
  * Here |Re y_j| ≍ |y_j|, so e^{y_j} runs to the boundary of the fibre. For products,
    Re ζ ∈ Trop(W).
  * Exponential points are produced by the **End–Rouché** mechanism (§4). Existence becomes a
    question of real algebraic geometry: does Re(C_X) meet Trop(W)?

Every V is in exactly one regime. So route A splits into four parts:
* the mechanism in each regime;
* a non-degenerate starting point for the mechanism;
* Zariski density;
* the transfer to Bays–Kirby's generic fibres (§6).

## 4. Route A, real-part regime

### 4.1 The existence engine: End–Rouché [P]

> **Theorem E (End–Rouché, products).** Let W be irreducible of dimension m, with a regular end
> along σ = cone(v₁, …, v_m), and write v·ω := Σ ω_i v_i. Let X = {Φ₁ = x₁, …, Φ_m = x_m} ⊆ ℂⁿ.
> Suppose that for some θ ∈ ℝⁿ the top-form system
>
>   Φ_top(v·ω + 2πiθ) = 0,   ω ∈ ℂ^m,
>
> has an **isolated** root ω₀ with Re ω₀ in ~~an open orthant~~ the open negative orthant, or
> the open positive one. Then X × W has infinitely many exponential points, for every x.
>
> *Revised in review, REVIEW.md #A4: a mixed-sign orthant does not suffice, because then
> Re(v·ω₀) ∉ ±σ and the end chart does not apply. `END_ROUCHE_GENERAL.md` states it correctly.*

*Proof.*
* **Parametrise exp⁻¹(W) near the end.**
  * Complete v₁, …, v_m to a basis of ℤⁿ. In the adapted toric coordinates (u, τ), with u = 0
    on the orbit, transversality makes the closure of W a graph τ = g(u) near the end.
  * So exp⁻¹(W) contains y(w, k) = v·w + E·log g(e^w) + 2πik, for k ∈ ℤⁿ and Re w ≪ 0, where E
    is the matrix of the added basis vectors.
* **Fix the sign.** The system is homogeneous, so (ω, θ) ↦ (−ω, −θ) maps roots to roots. Take
  Re ω₀ < 0.
* **Rescale.** Put w = Kω and k = round(Kθ). Then log g is bounded, and
  K^{−d_j}(Φ_j(y) − x_j) = Φ_{j,top}(v·ω + 2πiθ) + O(1/K), uniformly near ω₀.
* **Apply Rouché.** Multivariable Rouché gives a root ω_K → ω₀ for each large K. The points
  y_K ≈ K(v·ω₀ + 2πiθ) are distinct exponential points. ∎

* **General V.** The same proof works with a leading system that couples Φ_top with the initial
  forms of the fibre equations along σ (Theorem GER).
* **Numerics [N].** Test case: W the 4-dimensional linear space of a corank-3 matroid in
  (ℂ^×)⁷, and X cut out by four random quadrics.
  * Newton's method was started at the predicted points, with the sheet k held fixed. All 27
    runs with K ≥ 32 converged, with independent residual ≤ 10⁻⁵⁶.
  * |y − Kζ₀| ≈ 5.5 at K = 128, as the proof predicts.
  * The failures were all at K ≤ 16, before the asymptotic regime.

### 4.2 Where the points must be: Lemma O [P]

> **Lemma O.** Let C_X ∩ iℝⁿ = {0}. If exponential points y_j of X × W tend to ∞, the limit
> directions of Re y_j lie in Re(C_X) ∩ Trop(W). Hence if Re(C_X) ∩ Trop(W) = {0}, X × W has
> only finitely many exponential points.

*Proof.*
* The directions of y_j accumulate in C_X, where Re ζ ≠ 0.
* Re y_j = Log|e^{y_j}| lies in the amoeba of W, whose directions at infinity lie in Trop(W)
  (Bergman, Bieri–Groves).
* If no sequence escapes, the exponential points form a compact analytic subset of ℂⁿ, hence a
  finite set. ∎

So for products in this regime, **infinitely many exponential points ⟺ Re(C_X) meets Trop(W)**.
Lemma O gives ⟹. Theorem E gives ⟸ when the contact is non-degenerate. This leads to:

> **Conjecture RI.** Let C be a k-dimensional complex cone without real points, and W
> irreducible of dimension n − k, not in a coset of a proper subtorus.
> * *Weak form:* Re(C) ∩ Trop(W) ≠ {0}; that is, Trop(W) is good.
> * *Strong form:* Re(C) meets the relative interior of a maximal cone of Trop(W).

A counterexample to weak RI with C = C_X and X × W free and rotund would give only finitely many
exponential points (Lemma O). That refutes EAC, though not by itself quasiminimality.

### 4.3 From contact to exponential points [P]

> **Lemma W⇒I.** Let Σ be good of codimension k, and C as above. Then for almost every
> A ∈ GL_n(ℝ), AC has an **isolated contact** with Σ: a point ζ with Re ζ in the relative interior
> of a maximal cone σ, isolated in AC ∩ (ζ + span_ℂ σ). The same holds for any fixed refinement
> of the fan structure.

*Proof.*
* **Finiteness.** For a.e. A, AC ∩ span_ℂ σ = {0} for every maximal σ. So the projection
  AC → ℂⁿ/span_ℂ σ is finite, and every contact point is isolated in its fibre.
* **Transversality.** (A, ζ) ↦ A·Re ζ is a submersion on GL_n(ℝ) × (each stratum of C ∖ 0),
  because Re ζ ≠ 0 there. So for a.e. A, the map A·Re(·) is transverse to every open face of Σ.
* **Push into a maximal cone.** Goodness gives some contact. Near a contact on a face τ,
  transversality makes A·Re(·) open modulo span τ. So the contact can be moved into the relative
  interior of an adjacent maximal cone.
* **Refinements.** Compose A with maps that preserve span σ and fix a complement. These leave the
  projection unchanged and move the contact off the walls of a refinement inside σ. Fubini over
  such maps finishes the proof. ∎

> **Theorem G (generic EAC for products).** Let W be schön of dimension n − k with Trop(W) good,
> and let Φ = (Φ₁, …, Φ_{n−k}) with Z(Φ_top) of pure dimension k and without real points. Then:
> * for almost every A ∈ GL_n(ℝ) and every x, {y : Φ(A⁻¹y) = x} × W has infinitely many
>   exponential points;
> * the top-form tuples for which the argument fails form a relatively closed semialgebraic set
>   with empty interior.

*Proof.* Lemma W⇒I gives an isolated contact ζ₀ ∈ AC with Re ζ₀ = Σ a_i v_i and all a_i > 0.
Then ω₀ = a and θ = Im ζ₀/2π satisfy Theorem E, at an end that is regular because W is
schön. ∎

*Since then [P]:* schön can be dropped (Lemma NS, `combined/END_ROUCHE_GENERAL.md` §3(c)). A log
resolution of a tropical compactification has regular ends at the m-dimensional cones σ_I of
its boundary complex, which cover Trop(W). For a.e. A the contact direction lies in the relative
interior of one of them, and Theorem E_m does not need σ_I unimodular.

**With density: Corollary G_Z [P]** (new since the review; `combined/DENSITY_EM.md`). Suppose
also that Z(Φ_top) is generically reduced. Then for a.e. A, and every x for which
{y : Φ(A⁻¹y) = x} is irreducible and free, the exponential points are **Zariski dense**.
* *Proof idea.* First move the isolated contact to a simple root (Lemma 8 there). Then suppose
  a polynomial vanishes at all the exponential points of the end.
* Either one term of its expansion in the end coordinates dominates. Then an algebraic function
  is exponentially small at the lattice points of a cone, which is impossible.
* Or several terms tie. Then a frequency-separation lemma and the functional
  Lindemann–Weierstrass theorem produce a rational affine relation on X, which freeness excludes
  (Theorem Z_m).

### 4.4 Weak RI for every fan ~~[P*]~~ [P]

> **Theorem W.** Let 1 ≤ k ≤ ~~n/2~~ n − 1. Every fan F ⊆ ℝⁿ of codimension k is good.
> * k = 1: elementary.
> * k = 2, n ≥ 4: [P]. Also proved independently by a topological argument (Theorem A: Hopf
>   fibres and linking).
> * ~~k ≥ 3: [P*].~~ 3 ≤ k ≤ n − 2: [P], by the sweep below.
> * k = n − 1: [P], by Theorem RB (§4.5).
>
> *Revised in review, REVIEW.md #A1–#A3.* Lemma T was checked; its incidence count was wrong and
> has been repaired (#A1). The sweep needed an extra argument at its exceptional sets (#A2). After
> the repairs no step uses k ≤ n/2, so the range extends to k ≤ n − 2 (#A3). The range
> n/2 < k ≤ n − 2 is new in review and, like the rest of the sweep, needs an independent check.

**Corollary W′ (components without real points) [P], new.** Theorem W asks only that the cone
have pure dimension k and no real points. So it applies to each irreducible component C′ of C_X
with C′ ∩ ℝⁿ = {0}, even when other components of C_X have real points.
* The contact charts are local at the contact. It can be taken at a generic point of C′, off the
  other components. So at such a C′ everything proved in the real-part regime applies:
  * Lemma W⇒I and Theorem G (almost every linear position);
  * Theorems E_m and KGER at non-degenerate contacts;
  * Theorems FK and FK_V and Corollary FG at face contacts;
  * Theorems Z_m and ZI_K for density.
* So the two regimes of §3 can be taken component by component. The imaginary-regime charts are
  needed only when every component of C_X has real points.
* For e = 1 more is true: a component whose real points have dimension ≤ n − 2 has contacts
  (`CURVE_FIBRES.md`, Corollary E_V′, from Lemma D(b)). For e ≥ 2 the analogue for components
  whose real locus is small but non-empty is open, because the maximum principle in the proof of
  Theorem W fails at the real points, where Re ζ = 0. *Since then [P], n = 4, e = 2:* Corollary
  H₀ (`combined/PRODUCTS_SURFACE.md` §2i) gives such contacts at a non-real component whose
  real points have lifts off the fan, and at a real component whose real locus does not divide
  its normalisation. In the Hopf argument the real points become boundary loops of a punctured
  base, and these loops are null; at a real component conjugation reverses the great circles.
  The condition cannot be dropped.

**Two reductions.**
* Re(AC) = A·Re(C) for real A.
* Re(C) is closed, since Re is proper on C.

So contact for a dense set of A gives contact for all A, and it suffices to treat almost every
AC.

**Base case k = 1.**
* C is a finite union of lines ℂζ. Each Re(ℂζ) = span(Re ζ, Im ζ) is a real 2-plane P, because
  ζ is not a multiple of a real vector.
* A codimension-1 fan is a tropical hypersurface Y(Δ).
* Suppose P ∖ 0 missed Y(Δ). Being connected, it would lie in a single normal cone of Δ.
* A linear subspace inside a normal cone lies in the lineality space (Δ − Δ)^⊥ ⊆ Y(Δ).
  Contradiction. ∎

**Induction step k − 1 → k: the sweep.** Fix C and a generic A.
1. **The swept fan is good.**
   * Pick a generic w ∈ ℚⁿ and let π: ℝⁿ → ℝⁿ/ℝw. Then π_*F is a fan of codimension k − 1 in
     ℝ^{n−1}, so it is good by induction; here ~~2(k − 1) ≤ n − 1~~ k − 1 ≤ (n − 1) − 2 (review,
     #A3).
   * Pull-backs of good fans are good (*cylinder lemma*). If π_ℂ is not finite on C, or π_ℂ(C)
     has real points, then Re(C) already meets ker π. Otherwise apply goodness to π_ℂ(C).
   * So Σ′ := F + ℝw is good, of codimension k − 1. Its maximal cones are the *sheets* σ + ℝw,
     for σ maximal in F.
2. **A current on the contact set (Proposition C).** Let S be a weak limit of
   [AC] ∧ (T_{Σ′} ∗ ρ_ε), where T_{Σ′} is the tropical current of Σ′ pulled back by Re. Then S is
   a **non-zero** positive closed current of bidimension (1, 1), supported in AC ∩ Re⁻¹(Σ′).
   * *Non-zero:* slice C by a generic hyperplane M. Lemma W⇒I gives an isolated contact of
     A(C ∩ M) with Σ′.
   * At that contact, the map (projection, linear form with kernel AM) is finite on AC. This
     bounds the mass of S from below.
3. **Sheet functions.**
   * For σ maximal in F, let s_σ be linear with s_σ = 0 on span σ and s_σ(w) = 1. Put
     u_σ := |s_σ∘Re|, a psh function.
   * Split S = Σ_σ S_σ into sheet currents.
   * Lemma T, applied sheet by sheet, gives
     μ := Σ_σ dd^c(u_σ S_σ) = 2κ Σ_σ m_σ · (a positive measure on AC ∩ Re⁻¹(relint σ)).

     So **μ ≥ 0, and μ is carried by Re⁻¹(F)**. The reasons:
     * *Inside a sheet.* S_σ is an average of holomorphic curves on which s_σ∘Re is harmonic.
       So only the crease s_σ = 0 contributes, and it lies over σ ⊆ F.
     * *At a face τ + ℝw.* The s_σ glue to one piecewise-linear function. Its tropical divisor
       weight is −s(Σ_σ m_σ v_σ) = 0, because F is balanced at τ.
     * *Where sheets cross.* Each sheet current is closed on its own there.
     * *Exceptional sets* carry no mass.

       *Revised in review, REVIEW.md #A2.* This is not "as in Lemma T": the S_σ are not closed,
       so Chern–Levine–Nirenberg does not apply to them. Instead, group the sheets through each
       point by their preimage in F. Each group is closed, and its u_σ are nearly constant. This
       bounds μ by Cr^k on small balls, and a covering argument shows that μ has no part on the
       exceptional set.
   * Likewise μ_r := Σ_σ dd^c(max(u_σ, r) S_σ) ≥ 0.
4. **Maximum principle.** Suppose Re(AC) ∩ F = {0}.
   * Then μ = 0. ~~Lemma N rules out mass at the origin.~~ The grouping argument of #A2 rules
     out mass at the origin. Lemma N needs a closed current.
   * Each u_σ ≥ c|ζ| on supp S_σ.
   * Lemma J then gives S = 0, contradicting step 2. ∎

   **Lemma J.** If T is a positive closed current, φ is a continuous psh function that is an
   exhaustion on supp T, and dd^c φ ∧ T = 0, then T = 0. Its integration-by-parts proof uses only
   μ = 0, μ_r ≥ 0 and the exhaustion property, so it applies to the sheet currents.
   *Checked in review (REVIEW.md #A2′), including the boundary terms at faces.*

**Lemma T, the one new step ~~[P*]~~ [P] (checked and repaired in review, REVIEW.md #A1).**
For a.e. A, every weak limit S as above, and every φ that is a difference of convex
piecewise-linear functions (affine on the cells of a refinement of Σ′):

  S ∧ dd^c(φ∘Re) = κ Σ_τ c_τ(φ) · 1_{Re⁻¹(relint τ)} · (π_τ|_{AC})^*Θ_k.

Here:
* τ runs over the codimension-1 cells;
* c_τ(φ) is the weight of the tropical divisor div(φ|_{Σ′}) on τ;
* π_τ: ℂⁿ → ℂⁿ/span_ℂ(τ − τ) ≅ ℂ^k;
* Θ_k is the lattice-normalised Lebesgue measure on iℝ^k;
* κ > 0 is a universal constant.

In words: S ∧ dd^c(φ∘Re) is the tropical divisor of φ, lifted to AC.

*Proof sketch.*
* **Off an exceptional set E, the computation is local.**
  * Over the interior of a maximal cell, S is woven from holomorphic curves on which φ∘Re is
    pluriharmonic, so nothing contributes there.
  * Over relint τ, π_τ is a local biholomorphism of AC. This reduces the formula to the
    one-dimensional identity T_Γ ∧ dd^c(ψ∘Re) = κ(div ψ)Θ_k, for the balanced one-dimensional
    fan Γ = star(τ). That identity is the one-dimensional case of Babaee's formula.
* **E carries no mass.** E consists of the points over cells of codimension ≥ 2, the singular
  points, and the critical points of the projections.
  * For a.e. A, dim_ℝ E ≤ k − 1, by an incidence count.

    *Revised in review, REVIEW.md #A1.* The count as first written was wrong. At points η with
    Re η ∈ T_ηC, for example points with a complexified-real tangent space, non-biholomorphy
    imposes no condition at all. These points form a set of dimension ≤ 2k − 1: otherwise the
    flow x + iy ↦ x + isy would stay in C, and s → 0 would give a real point of C. With this
    bound the corrected count still gives dim_ℝ E ≤ k − 1.
  * S has mass ≤ Cr^{k+1} on r-balls. Chern–Levine–Nirenberg bounds S ∧ dd^c(φ_i∘Re) by Cr^k
    there.
  * E is covered by O(r^{1−k}) such balls, so it carries no mass.

~~*To check:* the incidence count and the no-mass estimate. So far each has been checked once,
and only in the range 2k ≤ n.~~ *Checked in review (REVIEW.md #A1).* The incidence count has
been repaired as above. The no-mass estimate is correct as written. Neither uses 2k ≤ n. An
independent check by a specialist is still advisable.

**Evidence that Theorem W is right.**
* At k = 2 the sweep reproves Theorem A, whose topological proof is entirely different.
* The topological analogue of RI is false. The argument uses the complex structure in exactly
  three places: finite projections, pluriharmonicity on leaves, and plurisubharmonicity.
* Numerical searches for counterexamples (k = 2, n = 4, 5, about 300 random fans) found none
  [N].

**Proved without Lemma T [P].** Weak RI also holds for:
* every codimension-2 fan, when n ≥ 4 (Theorem A);
* tropical complete intersections, both generic (Theorem MA, any k) and tropically proper;
* Bergman fans of "principal-reducible" matroids.

### 4.5 Real-part regime: status

* **Products with dim X ≤ n/2.**
  * *Done:*
    * Lemma O and Theorem E reduce existence to contact;
    * Theorem W ~~[P*]~~ [P] (review, #A1–#A2) gives contact for every C;
    * Theorem G gives infinitely many exponential points for almost every linear position of X,
      for every schön W.
  * *Missing: degenerate contact.* These are cones whose every contact with Trop(W) is on a
    lower face or is non-isolated.
    * They form a semialgebraic set with empty interior. But it is a *real* set, so a K-generic
      parameter can lie in it (§6).
    * A version of Theorem E for such contacts would settle products {Φ = x} × W with W schön in
      this regime, for every Φ.
    * *New after the review (`combined/FACE_KRONECKER.md`) [P]:* such a version for contacts on
      lower faces.
      * **Theorem FK.** A contact on a face τ of codimension r, non-degenerate at next order,
        reduces to a Kronecker problem on the r-dimensional boundary variety W̄ ∩ O_τ.
      * **Corollary FK′.** The dense case (k ≥ r + 1, contact set not tangent to a rational
        hyperplane) always has solutions once a log-map on W̄ ∩ O_τ is étale somewhere.
      * **Corollary FK1.** On walls (r = 1), everything but a rank-1 rational coincidence is
        settled. This is the analogue of K2.
      * **Corollary FK2.** In any codimension, rational contact sets need no condition when Λ
        has full real rank and Γ_τ has a non-degenerate end. What matters is co-compactness, not
        density.
      * **Corollary FK3.** Real-rank-deficient Λ is handled by GENERAL_V's amoeba–plane Lemma
        H_e (fully real) or by an end sign condition (mixed). What remains is exactly the open
        part of the real case of Theorem GK, so A4 and A6 are one problem.
      * ~~*Left:* rational contact sets, faces of codimension ≥ k, non-isolated contacts.~~
      * **Corollary FG** (`combined/BOUNDARY_EAC.md`) [P, conditional on Gallinaro's Theorem
        8.8]. FK's Kronecker condition is exponential-algebraic closedness for ker Λ × Γ_τ.
        It holds when h is étale somewhere on Γ_τ (rotundity) and the row space of Λ contains
        no rational vector (additive freeness), whatever the real rank of Λ. When the row
        space has rational vectors, one coincidence condition decides (Proposition BR). This
        contains FK′, FK1, FK2 and FK3(a), and covers faces of codimension ≥ k when contacts
        exist there.
      * *Left:* non-rotund boundary data (h nowhere étale), rational coincidences,
        non-isolated contacts.
  * ~~*Missing: Zariski density* when dim W ≥ 2. Theorem G gives infinitely many exponential
    points, not Zariski-dense ones (§6; review, #A7).~~ *Done after the review [P]:* Theorem
    Z_m and Corollary G_Z (`DENSITY_EM.md`) give Zariski density whenever Theorem E_m applies
    and X is free.
* **Products with dim X > n/2.**
  * *Done:*
    * dim X = n − 1: Re(C) meets every line (Theorem RB), so Re(C) = ℝⁿ and every fan is met.
      This is consistent with §5.
    * Generic complete-intersection W (Theorem MA, any k).
    * *Added in review (REVIEW.md #A3), [P]:* general fans with n/2 < k ≤ n − 2. The repaired
      exceptional-set count does not use 2k ≤ n, so Theorem W, and with it Theorem G, holds in
      this range too. It needs an independent check.
  * ~~*Missing:* general fans with n/2 < k ≤ n − 2. The sweep may extend, but its exceptional-set
    count must be redone for 2k > n.~~
  * *Missing:* degenerate contact, as for dim X ≤ n/2. Density: Corollary G_Z.
* **Non-products.**
  * *Missing:* Lemma O and RI for the *fibre fan*, the tropical variety of the fibres V_y over
    generic y ∈ X, together with the strata where it jumps.
  * Theorem GER already supplies the mechanism, once a non-degenerate root of the coupled
    leading system is known.
  * *New after the review (`combined/FIBRE_FAN.md`) [P]:*
    * **Theorem KGER.** GER's bounded ansatz is not enough: when the fibre coefficients have
      different y-degrees, the boundary coordinates drift like K^v, and some coordinates sit on
      the logarithmic scale. GER with K-adic boundary coordinates handles this.
    * **Theorem G_V.** The fibre fan is Σ = Trop(V_y) for generic y. Theorem W gives the contact,
      for every codimension. Assume the complete-intersection hypothesis, a generically reduced
      C_X without real points, and a tropical regularity condition at infinity (TRI). Then
      V_A := {(Ay, s)} has infinitely many exponential points for a.e. A.
    * In the real-part regime the sign condition is free, since C_X = −C_X. So the residual
      class there is degenerate contact, as for products.
  * *Still missing:* density for non-products, and the necessity direction (Lemma O for the fibre
    fan), which needs care where fibre coefficients become exponentially small.
  * *Curve fibres, both regimes* (`combined/CURVE_FIBRES.md`) [P]. For dim π₁(V) = n − 1 the
    product theory transfers, with the K-adic tropical curve of the fibre in place of W.
    * Theorem E_V: dim Z_ℝ(Φ_d) ≤ n − 2 gives points through Lemma D(b) and KGER, for the given
      V; no Theorem W or "a.e. A" is needed.
    * Theorem KC: smooth real directions of real type give points, through K-adic Kronecker charts.
    * Theorem PC_V: the assembly. The only residual case is (R).

## 5. Route A, imaginary regime: Kronecker [P]

Take X = {Φ = x}, a hypersurface of degree d ≥ 2, and W a free curve. Let ξ₀ ∈ ℝⁿ be a smooth
real zero of Φ_d, and put:
* ℓ := ∇Φ_d(ξ₀) and c := Φ_{d−1}(ξ₀);
* H := the closure of ℓ·ℤⁿ;
* h := ℓ·log s, on the universal cover of W.

**Linearisation.** Consider the far sheets y = 2πip + log s, with p ∈ ℤⁿ at bounded distance
from Kξ₀. Taylor expansion and Euler's identity ℓ·ξ₀ = 0 reduce the equation to

  h + c + 2πi ℓ·p = O(1/K).

> **Theorem K.** If h takes a value in −c − 2πiH, then {Φ = x} × W has exponential points y with
> y/K → 2πiξ₀, for every x and every large K.

*Proof.* Choose the sheet p by Kronecker approximation in H, uniformly in K. Then apply Rouché
to the non-constant function h. ∎

* **Dense case (K1): ℓ·ℤⁿ is not discrete.** Then H contains a real line, and a line lemma shows
  that h meets every real line. So Theorem K always applies.
* **Rational case (K2): ℓ = μq with q ∈ ℤⁿ.** Theorem K applies iff the character s^q takes the
  value e^{−c/μ} on W.
* **Products with a curve (Theorems P and P′).** For X irreducible, the exponential points of
  {Φ = x} × W are Zariski dense, except in two explicit residual cases:
  * (A) Φ_d vanishes at the valuation vector of every puncture of W;
  * (B₀) Φ_d is, up to a scalar, a real polynomial that is hyperbolic in the puncture
    directions, its simple factors are rational linear forms q·y, and Φ_{d−1} satisfies a
    coincidence condition on each q^⊥.

  The proof combines Theorem E at the punctures with Kronecker at the real zeros.
* **General V (Theorem GK).** Near 2πiKξ₀, V looks like the tangent data of X at infinity times
  the *limit fibre* T₁(ξ₀), and the same argument runs on T₁(ξ₀).
  * For curve fibres (dim π₁(V) = n − 1), the product theory carries over in both regimes.
  * The dense case (GK2) needs dim π₁(V) ≥ (n + 1)/2.
  * A real case (GK3) needs tropical transversality conditions and an isolatedness condition.
    The isolatedness condition is not proved in general.
  * *Update (`combined/BOUNDARY_EAC.md`, Corollary GG) [P, conditional on Gallinaro's
    Theorem 8.8].* For every e, GK's condition on T₁(ξ₀) is exponential-algebraic closedness for
    ker L × T₁(ξ₀). So it holds when L∘dlog is étale somewhere on T₁(ξ₀) and the row space of L
    contains no rational vector, and otherwise up to one coincidence condition. GK3's
    transversality and isolatedness conditions are not needed.

## 6. Route A: density, transfer, and what is left

* **Density [P].**
  * The points from Theorem E exist at every lattice point k of an open cone. They are
    exponentially close to an algebraic family ỹ(k) ∈ X.
  * Suppose a function vanishes on a proper subvariety containing them. Then an algebraic
    function of k is exponentially small at every lattice point of an open cone. That forces it
    to vanish identically, which is a contradiction.
  * This is written out for W a curve (Theorem Z_E), with a Kronecker analogue (Z_K). It is not
    written out for dim W ≥ 2.
  * *Review, REVIEW.md #A7:* the general density statement, Proposition Z of
    `END_ROUCHE_GENERAL.md` §4, is proved only at m = 0. For an end of dimension m ≥ 1 its limit
    directions fill a set of dimension ≤ n − m − 1, too small for its counting argument. So for
    dim W ≥ 2 density is open, not just unwritten. A count of limit directions alone does not
    suffice. The natural candidate is the exponential closeness used in Theorem Z_E.
  * *New, `combined/DENSITY_EM.md` [P]:* Theorem Z_m carries out the Z_E argument at ends of
    every dimension m.
    * When one term dominates (one vertex of the Newton polyhedron of the vanishing polynomial),
      the argument is Z_E's.
    * When terms tie, a frequency-separation lemma and the functional Lindemann–Weierstrass
      theorem reduce non-density to a rational affine relation on X, which freeness excludes.
    * For products, density is therefore no longer a separate obstacle: at a K-generic parameter
      it holds wherever E_m applies.
    * Still open: density for non-products (GER), in the imaginary regime with dim W ≥ 2, and
      for non-reduced top forms.
  * *New, `combined/DENSITY_IRRATIONAL.md` [P]:* **Theorem ZI.**
    * At a non-degenerate chart whose direction has ℚ-linearly independent imaginary part, the
      exponential points are Zariski dense. This holds for real directions of any V, face
      contacts and maximal-cone contacts.
    * Mechanism: parametrise V near infinity by ε = 1/K. Irrationality makes the twists
      e^{i·Im ζ₀/ε} dense in the compact torus, so the exponential points accumulate on a
      maximal totally real submanifold of the limit problem. The ε-coefficients of a vanishing
      polynomial then vanish identically.
    * This settles density in the imaginary regime with dim W ≥ 2, and for FK points, at
      irrational directions.
    * **Theorem Z_GK** handles rational real directions of real type, via Lemma AX.
    * Still open: resonant directions outside Z_GK, and non-products in the real-part regime.
    * *Then Theorem ZR* (same note, §5): density at resonant directions under an Ax–Schanuel
      criterion. Its failures (aligned resonances) are degenerate charts for density, moved to
      A7. So **at non-degenerate charts, density is open only for non-products.**
* **Transfer to Bays–Kirby [P].**
  * At a K-generic parameter, every Zariski-open condition above holds as soon as it holds on
    the generic fibre. These are: regularity of the end, isolatedness of the root, and the
    non-vanishing conditions.
  * The **real sign condition**, Re ω₀ in an open orthant, does not transfer: a K-generic
    parameter can be real.
  * So route A comes down to two residual classes.
  * *Post-review refinement* (`FIBRE_FAN.md` §5, `FACE_KRONECKER.md` §2d):
    * In the real-part regime the sign condition is free, because C_X = −C_X: any contact in
      ±relint σ can be used. So "real loci" occur only in the imaginary regime.
    * In the real-part regime the only residue is degenerate contact. Theorem FK and its
      corollaries reduce it to the same Kronecker problem as residual class 2.
* **Residual class 1: degenerate families [C].** At the generic fibre, no regular end has a
  leading system with an isolated root.
  * Example: Φ = y₁y₂y₃ with W a line. There the solutions come from next-order terms.
  * This needs the full set of **asymptotic charts**: the exponential scale (ends), the
    logarithmic scale Re y = q·log|y|, and the bounded scale.
  * *Chart completeness* would say that for free rotund V, some chart has a non-degenerate
    leading system.
  * These charts are the walls and corners of route B's Lemma G (§8).
  * *Post-review:* one part of this class is settled at next order. When contacts exist only on
    lower faces, the overdetermined leading system along the face becomes a square Kronecker
    problem on the boundary variety (Theorem FK). What is left of the class:
    * ends that are not regular;
    * non-isolated contacts;
    * failures of TRI for non-products;
    * leading systems that vanish identically, as in the example above.
* **Residual class 2: real loci [C].** All leading roots are purely imaginary.
  * Examples: L × W with L real, and y·e^y = 1.
  * Here Kronecker density must take over, through **a uniform Kronecker lemma**. This is done
    for products with a curve (§5) and open in general.
  * *Post-review:* the residue of degenerate contact (class 1, real-part regime) is the same
    problem, with the limit fibre T₁(ξ₀) replaced by the boundary variety W̄ ∩ O_τ. Concretely:
    find γ on an r-dimensional variety Γ with Λ·log γ + c ∈ −2πi·closure(Λℤ^N).
    * Settled when the subgroup is co-compact (Λ of full real rank, with a non-degenerate end).
    * Settled in the fully real case under Lemma H_e's transversality condition.
    * Settled in mixed real rank under an end sign condition.
    * ~~Open: mixed real rank without the sign condition, failures of transversality,
      isolatedness, and rational coincidences.~~
    * *Update (`combined/BOUNDARY_EAC.md`).* This problem is exponential-algebraic closedness for
      ker Λ × Γ, a linear space times a variety, which Gallinaro proved. It is settled when
      (E) Λ∘dlog is étale somewhere on Γ (equivalently, ker Λ × Γ is rotund) and (F) the row
      space of Λ contains no rational vector. Without (F), one coincidence condition decides
      (Proposition BR).
    * Open: (E) failing on every component (non-rotund boundary data), and coincidence values
      in the exceptional closed set. At a K-generic parameter the coincidence value is the
      exponential of algebraic data, so Zariski genericity alone does not exclude it.
    * *Closed as a mechanism (`BOUNDARY_EAC.md` §8).* These open cases are degenerate
      next-order limits. They now belong to residual class 1 (chart completeness, A7). Along
      real-type families, coincidences can persist only rigidly (Lemma AX). (CI) is removed
      (Proposition C2).

## 7. The next steps to a full proof

*Rewritten in full. This version replaces the earlier plans and their nested updates; their
history is in `SYNTHESIS.md` and the git log. The labels A1–A9 and B1–B9 are kept, because
other notes cite them. §7.3 was updated again after milestone M2.*

**What would count as a proof.** Either route suffices on its own.
* **Route A** needs this: for every free rotund V in a K-definable family, and every parameter α
  generic over K, the exponential points of V_α are Zariski dense (Bays–Kirby, Thm 11.6). That
  splits into existence (EAC) and density.
* **Route B** needs WACP_N for every N (Wilkie).
* Here [P] marks paper-level proofs written in this project that nobody else has checked, [lit]
  marks published results, and [C] marks open problems. A [P] result is not yet a proof.
* Several [P] results use published theorems: Gallinaro's Theorem 8.8 (EAC for "linear space ×
  variety"), Ax's theorem, Sturmfels–Tevelev, and the o-minimality of ℝ_{an,exp}.

### 7.0 Where route A stands

Write e := n − dim π₁(V). The *real-part regime* is C_X ∩ iℝⁿ = {0}; the *imaginary regime* is
the case where X has real directions at infinity.

| Class | Existence, real-part regime | Existence, imaginary regime | Density |
|---|---|---|---|
| e = 0 (π₁ dominant) | [lit] Brownawell–Masser | [lit] Brownawell–Masser | [lit] Aslanyan–Kirby–Mantova, Thm 5.1 |
| Products X × W, W a free curve | [P] Theorem E at a puncture (Lemma D(b), Corollary D′) | [P] Theorem PC, every degree (`PRODUCTS_CURVE.md`) | [P] Theorem PCZ (`DENSITY_CURVE.md`) |
| Non-products with curve fibres (e = 1) | [P] Corollary E_V′ at every end-type component of C_X, under TRI and ¬(NF), in either regime (`CURVE_FIBRES.md` §6) | [P] Theorem PC_V, under (TR°), outside a small residue of the case (R) and the case (NF) (`CURVE_FIBRES.md` §§2–7h); no schön condition (Theorem TR°) and no (CI) at non-degenerate charts (Theorem CI_K) | [P] at every density-good component of C_X (Theorem M1, `ASSEMBLY_E1.md`): end type with no irrationality condition (Lemma ZR_E), real type irrational (Corollary ZC), E⁺-type factors at simple edge roots (Theorem Z_E⁺), rational hyperplanes under (OP3) and (Q) (Corollary DR) |
| Products, W a surface | [P] Theorem G for almost every linear position of X and schön W; lower faces by Theorem FK and Corollary FG (FG uses Gallinaro); in both regimes at every component of C_X without real points (Corollary W′) | [P] Theorem PS at every smooth real point of C, under listed non-degeneracy conditions; its GG cases use Gallinaro only when s = 0 (Remark GG₁ of `combined/BOUNDARY_EAC.md`) (`PRODUCTS_SURFACE.md`). At real points singular in C: Lemmas E₂′ and TC (§2b); at curvilinear non-reduced real components, Theorem E⁺₂ under one sign condition at a corner, or Corollary KS₂ in the blind case (Gallinaro) (§2c); with (E) failing and dim R ≥ 2, Proposition D2_B or Theorem RO₂ (§2d); for n = 4, at real components, E_m charts without Gallinaro where a real tangent plane crosses the relative interior of a cone of Trop(W) (Lemma E₂χ, §2g) | [P] Theorem Z_m at ends; Theorems ZI and ZR at charts with (I) or (ZR); Corollaries Z⁺₂ and Z⁺⁺₂ at E⁺₂ and E⁺⁺₂ points (without the no-tie conditions for free X: Corollaries Z⁺₂′, Z⁺⁺₂′); Corollaries Z_KS₂ and Z_KS₂′ at KS₂ points; Proposition D2_B in its case, and Propositions Z_CYL and Z_CYL′ for r = 1; Theorem Z_BC₂ at the s = 2 boundary charts and Proposition Z_RO₂ at RO₂ points (`PRODUCTS_SURFACE.md` §4d). ~~Open at the s = 1 log-scale and corner points (LS₂, LS₂c) when the rational kernel has rank one.~~ At the s = 1 log-scale and corner points: rays at rational ξ₀ (Propositions Z_LS₂, Z_LS₂c, Z_LS₂β) and segments at irrational ξ₀ (Proposition Z_LS₂ι), under non-degeneracy conditions; open at the real corner charts at irrational ξ₀. Assembled: Theorem M2_P, and density for almost every linear position (Corollary M2g, `ASSEMBLY_E2.md`) |
| Products, dim W ≥ 3 | [P] as for surfaces | [P] Corollary GG at smooth real points with (E), and with (F) or a non-exceptional coincidence (Gallinaro); end charts of type E₂ away from real type | [P] Z_m, ZI and ZR, as for surfaces |
| Non-products, e ≥ 2 | [P] Theorem G_V for almost every linear position, under (CI) and TRI; Theorem FK_V at lower faces; in both regimes at every component of C_X without real points (Corollary W′) | [P] Corollary GG at a = 0 (Gallinaro); K-adic cell charts at transverse crossings (Theorem KC_e), which exist away from 0 when the degree of T(ζ₀) exceeds that of the limit fibre (Lemma X₂); Corollary GG_K at the other crossings (Gallinaro); end charts reached from smooth real points with dim R ≤ 1 (Theorem E₂_V), and at real points singular in C (Lemmas E₂′_V and TC_V); assembled at smooth real points in Theorem PS_V; omitted coincidences for equal-degree fibre equations by Theorem CC_ED, the product log-scale charts with a coupled next-order term; curvilinear non-reduced real components by Proposition E⁺₂_V and Corollary KS₂_V (`SURFACE_FIBRES.md` §§3, 5, 6, 7) | [P] Theorems ZI_K and ZI_KK at irrational directions; Theorem ZI_FK at FK_V points under (I) or (ZR) (`FACE_KRONECKER.md` §6); at every non-degenerate end chart whose component lies in no rational hyperplane, with no irrationality condition (Lemma ZR_V); for almost every complex linear position, every e, under TRI* (Corollary Mg_V, `SURFACE_FIBRES.md` §§2, 4) |

**What is not covered.** Each item is a degenerate chart in the sense of A7. For e ≤ 1 the list
is made precise in `ASSEMBLY_E1.md` §3, items (N0)–(N6).
* **D1. No usable direction or contact at infinity.**
  * In the imaginary regime: every real point of C_X is singular, or no smooth real point has
    good data. Moreover every component of C_X must have real points: a component without
    them carries contacts as in the real-part regime (Corollary W′, §4.4).
  * For surfaces even singular real points mostly give charts. Lemma E₂′ handles points that are
    smooth on their component, and Lemma TC handles points that are singular on it, through the
    tangent cone (`PRODUCTS_SURFACE.md` §2b). Curvilinear non-reduced real components are handled
    by Theorem E⁺₂ and Corollary KS₂ (§2c), and non-curvilinear ones of equal order by Theorem
    E⁺⁺₂ (§2e), those of unequal orders by Proposition UO, and in general Proposition NP covers any
    weight α ∈ (0, 1) whose initial system has a simple non-zero root (§2e). What is left is
    real-type data at first order, and degenerate data; weight-0 balances are a Kronecker chart in
    the normal coordinates (Corollary KS₂⁺, conditional on Gallinaro).
  * In the real-part regime: degenerate contacts that Theorem FK and Corollary FG do not cover,
    such as non-isolated contacts and non-regular ends.
  * For products with a curve this never happens (Lemma D). In higher dimension the missing
    ingredient is a topological input in the imaginary regime, playing the role that Theorem W
    plays in the real-part regime (`PRODUCTS_SURFACE.md` §6, "A global argument").
* **D2. Non-rotund limits.** (E) fails at every usable direction or contact.
  * By Ax's theorem, the limit variety is then fibred by cosets of a rational subtorus T_R
    (Lemma EF, for surfaces).
  * Done when dim R = 1: Lemma CYL reduces to a curve product.
  * For surfaces with dim R ≥ 2 (`PRODUCTS_SURFACE.md` §2d): the cone is R_ℂ-invariant (Lemma D2).
    When π(X) is a hypersurface the problem is two curve products, with density (Proposition
    D2_B). Otherwise Theorem RO₂ gives a chart at a ray of Trop(W) in R, with the contact moving
    along the R-orbit; Lemma RO gives its root when the first-order data vary affinely along the
    orbit.
  * Open: first-order data constant along the orbits (the genuinely two-scale case), non-affine
    data without a root, and dim W ≥ 3. When C′ = R_ℂ, as for all n = 4, Lemma D2₀ shows that a
    component with constant data has no exponential points unless e^{−b₀} ∈ W′, and then
    Proposition D2₀⁺ gives infinitely many, through an exponential polynomial along a complex
    curve of X. Density at RO₂
    points is Proposition Z_RO₂; for r = 1 it is Propositions Z_CYL and Z_CYL′.
* **D3. Rational coincidences with omitted values.**
  * Log-scale charts exist for curves (LS⁺, LS_S), for surfaces (LS₂, LS₂c, BC₂) and for curve
    fibres (KZ, LS_V).
  * Open: boundary varieties of dimension ≥ 3, degenerate BC₂, constant boundary data at the
    surface charts, and what is left of (R) for curve fibres after Theorem R (`CURVE_FIBRES.md`
    §7h). At the surface charts (ν⁺) failing is excluded for free X by Lemma NC of
    `PRODUCTS_SURFACE.md` §4a, except at isolated points, and (u-dom) is not needed
    (Proposition UD there), except at corners with ζ ∉ ℝ.
    * Constant boundary data is Lemma HD of `PRODUCTS_SURFACE.md` §4. Theorem LS₂(β) is corrected
      there to need Θ = κe^{−kh_D/λ} non-constant; where Θ is constant the chart can be empty
      (Example HD). For n = 4 the only configurations left are chains of coincidence cosets.
    * *Since then (Lemma E₂ρ, `PRODUCTS_SURFACE.md` §2a):* for n = 4, off real type, an omitted
      rank-one coincidence also has E_m charts, at the cones next to the rays in q^⊥. A
      second-order form q of C at ξ₀ picks the cone, with density by Theorem Z_m. So there the
      log-scale charts, and the chains of cosets, matter only under the degeneracy (q-deg).
      *Since then (Lemma E₂π, §2b there):* only under (P), where the projection of C′ from each
      zero ray has a real branch there; as C′ is not real, that says C̄′ ⊆ C′ + ℂv₀. *And since
      then (Corollary W₈′, §2h):* only under (P′), a rational hyperplane q^⊥ ⊗ ℂ ⊇ C′ with an
      omitted value, or two-sided zero rays only on ℝξ₀. *And since then (Theorem H, §2i):* for
      existence, at a non-real component, only in a real hyperplane or at a real point ξ with
      ±ξ ∈ Trop(W).
    * What is left of (R) is the higher-order cancellation, where the first-order balance vanishes
      at a lattice point, and one omitted-value coincidence. It matters only when C_X has no good
      end-type component (Corollary E_V′).
* **D4. Singular directions.** Newton-polygon charts (E⁺, K_S, LS_S) exist for curves and curve
  fibres.
  * For surfaces, Theorem E⁺₂ and Corollary KS₂ (`PRODUCTS_SURFACE.md` §2c) cover real components
    along which C is curvilinear: E⁺₂ at a corner under one sign condition, KS₂ in the blind case
    (c). For multiplicity 2 every such component falls under one of the two, each with its own
    non-degeneracy conditions.
  * *Since then (`PRODUCTS_SURFACE.md` §2e):* non-curvilinear components where both top forms
    have the same order m along C′, with transversal leading forms: Theorem E⁺⁺₂. The balance is a
    square homogeneous system at the scale K^{1−1/m}, and the degree argument of Lemma X_e
    supplies the corner, so no sign condition is needed.
  * Open: ~~non-curvilinear components of unequal orders (a two-dimensional tropical balance)~~
    (*since then* Proposition UO: the balance puts the displacement on a root line of the
    lower-order form, and the higher-order form fixes its length), the blind case with an omitted
    rational coincidence (a surface LS_S), and dim W ≥ 3.
* **D5. Regularity hypotheses.** These are: schön W (regular ends), (TR°) and TRI for
  non-products, and (CI) for the K-adic charts.
  * *For products, schön is gone [P]* (Lemma NS, `combined/END_ROUCHE_GENERAL.md` §3(c)).
    * Regular ends exist at the cones of the boundary complex of any snc compactification, and
      these cover Trop(W). Every crossing point is a regular corner.
    * So corner charts and Lemma Q need nothing. E_m-type charts need only that the contact
      direction avoids the lower-dimensional cones of a log resolution, which holds for almost
      every linear position.
  * For curve fibres (CI) is gone at non-degenerate charts (`CURVE_FIBRES.md` §7g,
    Proposition C2_K and Theorem CI_K). Near such a chart the zero set is one connected manifold,
    and V owns it as soon as V has a point in it. Under (CI′), which can be arranged for n = 2,
    it is gone everywhere.
  * At K-generic parameters they are Zariski-open, so each holds as soon as it holds for one
    member of the family.
  * For curve fibres the schön condition is gone (`CURVE_FIBRES.md` §7f, Theorem TR°).
    * Rouché with local degrees replaces the inverse function theorem.
    * Any admissible system of equations may be used.
    * Lemma X^U replaces freeness.
  * Open for curve fibres:
    * the coupled cases, where no admissible system gives a complete intersection;
    * the case (NF), where the relevant factor of Φ_d is invariant under the lattice of the
      fibre curve;
    * coefficients whose leading term on X still depends on the point of the X-limit
      hyperplane after all cancellations (also a coupled case);
    * Rouché charts and multiple roots for V failing (CI′), where the sheets of a window must be
      assigned to components.
  * Open in general: families in which these conditions fail identically.
* **D6. Density at degenerate charts.** This covers:
  * aligned resonances (the failures of Theorem ZR) in rank ≥ 2;
  * K-adic rays failing (ND). For free V, `CURVE_FIBRES.md` §7i (Theorem ND) reduces this to a
    genericity condition (OP3) on lattices of relations and one non-vanishing (Q). Left: their
    failures, and the LS_V′ (iii)/(iv) charts;
  * Rouché charts at initial components of multiplicity ≥ 2 (`CURVE_FIBRES.md` §7f);
  * E⁺-type charts whose edge polynomial has only multiple roots (simple roots are done:
    `CURVE_FIBRES.md` §7i, Theorem Z_E⁺ and Corollary Z_E⁺′), LS₂-type points at s = 1 with a
    rank-one rational kernel at the real corner charts at irrational ξ₀ (s = 2 boundary charts,
    RO₂ points, rays at rational ξ₀ by Propositions Z_LS₂, Z_LS₂c and Z_LS₂β, and segments at
    irrational ξ₀ by Proposition Z_LS₂ι are done, up to conditions such as (D-free):
    `PRODUCTS_SURFACE.md` §4d), and FK_V points outside (I) and (ZR) (Theorem ZI_FK,
    `FACE_KRONECKER.md` §6, covers those);
  * non-reduced top forms, apart from E⁺₂ and E⁺⁺₂ points (Corollaries Z⁺₂ and Z⁺⁺₂ under the
    no-tie conditions, Corollaries Z⁺₂′ and Z⁺⁺₂′ without them for free X,
    `PRODUCTS_SURFACE.md` §§2c, 2e).

### 7.1 Route A: the steps

| # | Step | Status |
|---|---|---|
| A1 | **Lemma T and the sheet argument** (Theorem W for k ≤ n/2). *Verification* | [P]. Checked once in review and repaired (REVIEW.md #A1–#A2). Needs an independent specialist check of `GOOD_FANS.md` §5b–5c |
| A2 | **The engine**: GER, E_m, Lemma W⇒I, Proposition C. *Verification* | [P]. Checked in review (REVIEW.md §2–3), with small fixes. Proposition Z is proved only at m = 0 (#A7); density at ends is Theorem Z_m |
| A3 | **Theorem W for n/2 < k ≤ n − 2** | [P] (review #A3), together with Theorem RB (k = n − 1) and Theorem MA (generic complete intersections). Check it together with A1 |
| A4 | **Degenerate contact, real-part regime** | [P] as a mechanism. Theorem FK (`FACE_KRONECKER.md`) reduces a face contact to a Kronecker problem on the boundary variety. Corollary FG (Gallinaro) settles it under (E) and (F), and Proposition BR otherwise up to one coincidence. Theorem FK_V (§6 of that note) covers non-products. The leftovers are in A7: non-rotund boundary data (D2), rigid coincidences (D3), non-isolated contacts and non-regular ends (D1, D5) |
| A5 | **Non-products, real-part regime** | [P]. Theorems KGER and G_V (`FIBRE_FAN.md`), for almost every linear position, under (CI) and TRI. For e = 1, Theorem E_V gives existence for the given V. Left: TRI failures (D5); Lemma O for the fibre fan, which is a necessity statement and is not needed for existence |
| A6 | **The Kronecker problem** at real directions and on boundary varieties | [P] as a mechanism. It is EAC for ker Λ × Γ: Theorem BG (Gallinaro) and Proposition BR. (CI) is removed by Proposition C2, and coincidences along real-type families are rigid (Lemma AX). K-adic versions: GKK, GKK_e, GG_K (`CURVE_FIBRES.md`). The leftovers are in A7 |
| A7 | **Chart completeness**: every free rotund V at a K-generic parameter has a good chart | **[C] in general. This is the core.** [P] for products with a curve (Theorem PC); for e ≤ 1, Theorem M1 outside the residue (N0)–(N6) of `ASSEMBLY_E1.md`; for e = 2, Theorems M2_P and M2_V outside the residues of `ASSEMBLY_E2.md` §§3, 4.2. What remains is D1–D5 of §7.0. Degenerate components can be empty (Lemma D2₀, Example HD), so it has to be closed globally (§7.3, step 1) |
| A8 | **Density** | [P] at non-degenerate charts: Theorems Z_m, ZI, Z_GK, ZR, ZI_K, ZI_KK, PCZ, Corollaries RD_K and ZC (with Lemma ZR_E: no irrationality condition at end charts), and, at the aligned resonances of curve fibres, Corollary DR under (OP3) and (Q). For e ≤ 1 assembled in Theorem M1 (`ASSEMBLY_E1.md`). For non-products of every e, Lemma ZR_V removes the irrationality condition at end charts whose component lies in no rational hyperplane (`SURFACE_FIBRES.md` §2); for e = 2, Proposition Z_q gives density at end charts on rational hyperplanes too, for V free (§2b there; for e ≥ 3 under (OPEN)). Left: D6 |
| A9 | **Assembly** | [lit] Bays–Kirby Thm 11.6, given A7 and A8 at K-generic parameters. The transfer of the hypotheses is in §6 and in `CURVE_FIBRES.md` §9 |

### 7.2 Route B: the steps

| # | Step | Status |
|---|---|---|
| B1 | **Property 1** (`N2_WACP.md` Steps 1–3). *Verification* | [P]. Checked in review against Wilkie's definitions (REVIEW.md #B1). One step, a unimodular change of basis, is now written out |
| B2 | **Lemma G** (`LEMMA_G.md`). *Verification* | [P]. Checked structurally in review (#B5): the covering by charts, the finiteness of the walls and uniformity in t. Left: a specialist's check of §4 |
| B3 | **The cancellation analysis** of the Speed Lemma (`BADPOINT.md` §3) | [P]. Done in review (#B2, #B3); the β = 1 case is in `LOCKING.md` |
| B4 | **Wilkie's valuation picture** | A consistency question, not a gap (#B4): the speed proof is pointwise |
| B5 | **WACP_2 in Wilkie's form** (the J-trick) | [C]. Two exponential unknowns plus one polynomial unknown, and no singular limit J → 0 with W bounded at a generic endpoint (`N2_WACP.md` §5) |
| B6 | **Special convergence for N ≥ 3** | [C]. The ε-trick fails. Proposed replacement (`NGEQ3.md` §5(A)): turn a convergent combination into a restricted-analytic relation. It needs WACP for mixed systems, in the quantitative form QWACP (§7.1 there) |
| B7 | **Cluster Speed Hypothesis** (`PINNING.md` §6) | [C]. Needs Lemma G_N (toroidal asymptotics in N dimensions) and three parts: a Speed Lemma for cluster centres; control of membership changes; bounded nesting depth |
| B8 | **Reduction Lemma, staged case** (`BRIDGE.md` §4) | [C]. Needed only on the direct Bridge route |
| B9 | **Assembly** | [lit] Wilkie: WACP_N for every N, in the J-trick form of B5, implies quasiminimality |

### 7.3 Order of attack: milestones toward a proof

*Updated after milestone M2. The previous version listed the steps of M1 and M2 as a plan, with
their progress nested under each step. Those steps are now done [P]. Their history is in
`SYNTHESIS.md`, in the notes and in the git log. The step numbers are kept, because the notes cite
them.*

**What has changed.**
* **M1 and M2 are assembled** (Theorems M1, M2_P and M2_V), each with an explicit residue. For
  e ≤ 2 the open work is now those residues, not new chart types.
* **Some degenerate charts are empty.** A component of C_X, or a boundary chart on it, can carry no
  exponential points at all while V has plenty elsewhere.
  * Lemma D2₀: a D2 component with constant first-order data has none, unless e^{−b₀} ∈ W′.
  * Example HD: a coincidence curve with Θ constant can carry only finitely many.
  * So chart completeness (A7) cannot be proved one component at a time. The residue has to be
    closed by a global argument that finds *some* good component, as Lemma D does for curves and
    Theorem GC does in case (γ). This is now the central open step.
* **The residue items are of two kinds.**
  * *Rigid items.* The leading data are constant along a family, and Ax's theorem then forces a
    rational subtorus or subspace (Lemmas EF, D2, D2₀ and HD). Such an item either reduces to a
    problem in fewer variables or is an empty component.
  * *Higher-order items.* The leading balance cancels and the next order decides (Theorems LS⁺,
    LS₂⁺ and R; unequal orders in E⁺⁺₂; iterated tangent cones). These need a K-adic Newton
    polygon in two variables.

**Done [P].**
* **Milestone M1** (e ≤ 1): Theorem M1 (`combined/ASSEMBLY_E1.md`).
  1. (TR) removed for curve fibres (Theorem TR°);
  2. (CI) removed at non-degenerate K-adic charts (Theorem CI_K);
  3. the residue of (R) closed at first order (Theorem R);
  4. density at E⁺_V points and along rays (Theorems ND and Z_E⁺);
  5. the assembled theorem.
  * Residue: (N0)–(N6) of `ASSEMBLY_E1.md` §3.
* **Milestone M2** (e = 2): Theorems M2_P and M2_V (`combined/ASSEMBLY_E2.md`).
  1. Real points singular in C: Lemmas E₂′ and TC.
  2. Non-reduced real components: Theorems E⁺₂ and E⁺⁺₂ and Corollary KS₂, with density by
     Corollaries Z⁺₂, Z⁺₂′, Z⁺⁺₂, Z⁺⁺₂′, Z_KS₂ and Z_KS₂′.
  3. (E) failing: Lemmas D2, RO and D2₀, Proposition D2_B and Theorem RO₂; for r = 1, Lemma CYL
     and Propositions Z_CYL and Z_CYL′.
  4. The boundary charts: Theorems LS₂, LS₂c, GC, BC₂ and LS₂⁺, and Lemmas HD and DD. Density by
     Lemma PL, Theorem Z_BC₂ and Propositions Z_RO₂, Z_LS₂, Z_LS₂c, Z_LS₂β and Z_LS₂ι.
  5. Non-products: `combined/SURFACE_FIBRES.md`, parts 1–4, and Proposition Z_q.
  6. The assembled theorems.
  * Residues: `ASSEMBLY_E2.md` §3 (products, items 1–8) and §4.2 (non-products).
  * Density for almost every linear position: Corollaries M2g, M2g_ℝ and Mg_V.

**Next steps, in order.**
1. **The global step for e = 2.** Show that if V is free and rotund with e = 2, some component of
   C_X has a good chart.
   * *First test: products with n = 4.* There the imaginary-regime residue is smallest. Case (α)
     of Lemma HD never occurs; D2 components with dim R ≥ 2 are rational planes (Lemma D2), where
     Lemma D2₀ and Proposition D2₀⁺ settle the two-scale core; (ν⁺) holds off special directions
     (Lemma NC); and constant boundary data need flat stars of Trop(W).
   * Run through `ASSEMBLY_E2.md` §3 for n = 4. Either show that a free rotund X × W cannot be bad
     at every component, or write one down that is: that would be the first candidate shape of a
     counterexample.
   * *Started [P]* (`ASSEMBLY_E2.md` §3a): the n = 4 table of what is left, after Lemmas NC and HD
     and Propositions UD and D2₀⁺. Lemma G4: the two-scale planes of D2 cannot make up all of a
     generically reduced C. So if (E) fails at every component of real type, some component has
     r = 1 and Lemma CYL gives points. Since then: Propositions UO and NP and Corollary KS₂⁺ for
     (M), Proposition LSᵢ and Remark GG₁ for values in B.
   * *Since then [P]: components that are not real* (`PRODUCTS_SURFACE.md` §§2a–2b). Four lemmas
     settle them up to closed degeneracies, with E_m charts and density by Theorem Z_m, for any s
     and w* and without Gallinaro.
     * Lemma E₂X (two crossing lines): if r vanishes on no ray, some cone with the sign condition
       is invertible.
     * Lemma E₂ρ (`num/e2rho_check.py`): at a ray where r vanishes, the second-order form
       q(v₀) := Im II_r(j(v₀), j(v₀)) picks the neighbouring cone; it covers rational r, so the
       omitted rank-one coincidences off real type, where Lemma Q made E₂ blind.
     * Lemma E₂τ (`num/e2tau_check.py`): where a non-real component is tangent to its conjugate,
       the second order points along ν_I, and a degree argument finds the cone. With it, Lemma
       E₂'s claim that Re ω ≡ 0 to all orders when dim R = 2 is corrected: it needs C real near
       ξ₀.
     * Lemma E₂τ⁺ (`num/e2tauplus_check.py`): when ν_I = 0, the first order k at which the curve
       and its conjugate differ, which is finite, decides: Re ω ≍ α^kν_k, one-sided for even k,
       two-sided for odd k. Lemma E₂τ′ (`num/e2tauray_check.py`): if ν_k lies on the image of a
       ray, the next order gives contacts at every cone at that ray, unless it lies on the same
       line.
     * Lemma E₂β (`num/e2beta_check.py`): the same branch by branch at singular real points, and
       the first order at singular branches, whose dilations are m sheets.
     * Lemma W₄ (`num/w4_check.py`), in the real-part regime: a contact on a ray is pushed into a
       neighbouring maximal cone, at first order or, at a fold of Re on C′, at second order. With
       Theorem W, Corollary W₄′ leaves for a component without real points only Trop(W) meeting
       Re(C′) only on rays, at degenerate fold points, and hyperplane and ruling cases.
     * Lemma W₆ and Corollary W₆′ (`num/w6_check.py`): at a fold the image of Re contains the
       closed half-space of its tangent hyperplane (from Lemma F of `RI_DIM2.md`), so with
       balancing a fold over a ray pushes contacts into a neighbouring cone, whatever the star.
       Cusps and generic real tangent planes give a neighbourhood. Proposition W₆, a variant of
       Theorem A, excludes touching only at removable points. Left: blocked cones, or contacts
       on finitely many rays that are all singular, of corank one with κ = 0 and no cubic term,
       or with a real tangent plane and a real second fundamental form.
     * Lemma W₈ (`num/w8_check.py`): a corank-one ray contact that Lemma W₆ cannot push is a wall
       contact, and Corollary FK1 gives exponential points without Gallinaro, unless the star
       of the ray lies in R(ζ)^⊥ or R(ζ) is rational with an omitted value. Rulings then reduce
       to their ray contacts, by connectivity, and the real hyperplane case to a rational
       hyperplane q^⊥ with omitted values of s^q. The check is a free product with no E_m
       contact at all (C a quadric cone in the irrational hyperplane y₃ + √2y₄ = 0).
     * Corollary W₈′ (`num/e2piwall_check.py`): the real projected half-branches that Lemma E₂π
       leaves are walls. Their points on the ray are corank-one contacts whose boundary covector
       moves along the arc, so Lemma W₈ applies at generic ones, unless C′ lies in the real
       hyperplane H_ρ ⊗ ℂ. So (P) shrinks to (P′): every two-sided zero ray on ℝξ₀, or C′ in a
       rational hyperplane q^⊥ ⊗ ℂ with q·y tending to a constant along its end and that value
       omitted on the boundary curves.
     * Lemma E₂π′ (`num/e2piflat_check.py`): at a flat star, where every neighbour of the ray
       lies in H_ρ, the vanishing of the normal coordinate fixes the coordinate along the other
       ray, β ≍ u^{j₀−j_b+m}, and balancing gives a cone unless the star lies in span(ξ₀, v_ρ).
     * Theorem LS_W (`num/lsw_check.py`): the log-scale chart at a wall corner. When the
       boundary row is rational and χ = s^q omits the coincidence value on the boundary curve of
       the ray, that value is attained at a corner over a cone in q^⊥, and the points run into
       the corner with |u₁|^k ≍ (log K)^D/K, as in Theorem LS for curves, under a next-order
       condition (ν_W). This removes the rank-one rational wall residue of Corollary FK1 for
       n = 4, and with it the omitted-value exceptions of Lemma W₈, Corollary W₈′ and the
       rational hyperplane case, up to (ν_W). The check is a product in that rational
       hyperplane case, with every cone of Trop(W) on one side of q^⊥ and the value omitted.
     * Lemma E₂κ (`num/e2kappa_check.py`): a singular branch with a real tangent line, by its
       first Puiseux term off the tangent plane and the 2m-th roots of unity. It applies to real
       branches too, so real components with an ordinary real cusp also get E_m charts.
     * Lemma E₂κ⁺ (`num/e2kappaplus_check.py`): real coefficients at exponents divisible by m are
       silent, and the first non-silent exponent decides; for m ≥ 2 it always exists, by
       injectivity of the Puiseux parametrisation. So every real branch of multiplicity ≥ 2 at a
       real point gives E_m charts, up to ray-image degeneracies.
     * Lemma E₂π (`num/e2pi_check.py`): at a zero ray of Lemma E₂ρ, and at a ray whose image
       carries the leading direction (Lemmas E₂τ⁺, E₂κ⁺), project from the ray. The transverse
       coordinate at every cone at the ray is then the first non-real coefficient of one scalar
       series, the normal coordinate of the projected branch, and balancing gives the cone. This
       decides every order at smooth and singular branches, and replaces (q-deg) by (P). Left:
       a real projected half-branch, which for C′ not real says C̄′ ⊆ C′ + ℂv_ρ (ℙ(C′) and its
       conjugate on one cone with vertex [v_ρ]), or a flat star at the ray.
   * *Since then [P]: real components* (`PRODUCTS_SURFACE.md` §2g, `num/e2chi_check.py`).
     * Corollary W₅: the charts of §2f are local, so the non-real contacts of a real component
       count too. Theorem W was needed only to produce a contact.
     * Lemma E₂χ: where a real tangent plane T_ξC′_ℝ crosses the relative interior of a maximal
       cone transversally, contacts leave the Kronecker cone near iξ, on one side of the
       crossing (τ ≈ αs²). There L(ξ)V_σ is singular, which Lemma E₂ excluded.
     * Such a real component gets E_m charts and density without Gallinaro's theorem, for any s
       and w*. On the test quartic eight of the nine cones have crossings, and a random search
       finds contacts exactly at those eight. Crossings are not forced: a small oval has none.
   * *Since then [P]: the global argument* (`PRODUCTS_SURFACE.md` §2i, `num/hrel_check.py`).
     * Lemma H: run the torsion argument of Proposition W₆ in the circle bundle Ŝ of C′ with the
       contact set A removed, and with discs around the real points of ℙ(C′) removed from the
       base, which stays connected when C′ is not real. Then δ₁f is the sum of the boundary
       loops at the real points and the meridians of the fibres contained in A, and Alexander
       duality controls the rest of A.
     * If every real branch has a real lift off Trop(W) (condition (S)), the boundary loops are
       null in S³ ∖ Γ. Then A must carry a 1-cycle, and a fibre contained in A must have non-zero
       local degree, against the linking with the tropical cycle.
     * Theorem H: so a generically reduced non-real component satisfying (S) gives exponential
       points, by Theorem E_m or Lemma W₈ and without Gallinaro, unless it lies in a real
       hyperplane. An
       infinite contact set over one ray makes the projection from that ray real, and its
       generic contacts are walls. Otherwise A is a finite graph whose cycles are fibres over
       planar rulings, which the local degree excludes.
     * Corollary H′: in a real hyperplane containing no maximal cone of Trop(W) the component is
       good, since s^q then omits no value on the boundary curves of the rays. With a maximal
       cone inside, it is good for free X as soon as a ray with a neighbour off the hyperplane
       carries infinitely many contacts; the omitted values there are handled at every order by
       Theorem LS_W⁺, since an identity at all orders would put X in a rational hyperplane.
       *Since then (Lemma RH):* projecting from a real direction v of the hyperplane shows that
       the contacts over v always form an arc, unless C′ is a plane through v, or is real and
       hyperbolic with respect to v (and then dividing). So the real hyperplane case is good for
       free X unless every relevant direction (rays with a neighbour off the hyperplane, points
       where cones cross it) is of that kind; (S) plays no role there. In particular
       **components without real points are good for free X**, and so are non-dividing real
       components. Corollary H₀: under the same
       conditions Re(C′) meets −Trop(W) at a non-real point, the n = 4 case of the question left
       open in §4.4. Corollary H₂ (strengthened): near a real point the oriented planes P_z
       reach each tangent limit plane (a plane P with ξ ∈ P ⊆ Re T) with both orientations,
       while the linking pairing μ(q) = lk(x, c_q) is linear in q and positive at every P_z,
       bounded below by w_σ(P_z) for a transverse cone σ. So a bad component has no maximal cone
       transverse to a tangent limit plane at any real point, whatever (S) does and however
       many points fail it. At a non-real tangent plane T this forces ±ξ ∈ Trop(W), with
       Trop(W) the union of its cones in Re T and half-planes bounded by ℝξ; projecting along ξ
       (purity and connectivity of tropicalisations) then makes W invariant under the torus T_ξ
       (Lemma LIN), and X × W reduces to a surface times a curve in n = 3, good by Theorem PCZ
       (Lemma CYL, with Lemma PL for an affine plane). So only real tangent planes are left at
       the real points of a bad component.
     * Real components (Corollaries H₃, H₄). Conjugation maps a fibre onto the same great circle
       reversed. If the real locus does not divide the normalisation, a path off the contacts
       joins a fibre to its conjugate, so 2[S(P)] = 0 in the free group H₁(S³ ∖ Γ). So a
       non-dividing real component is good unless it lies in a real hyperplane, with no
       condition on its real points. A dividing one is good if its real branches are even with
       lifts off Trop(W) that are null-homologous in S³ ∖ Γ (small ovals, for instance), by the
       relation on one half. *Correction:* a Corollary H₁ for one odd real branch, in the first
       version, used the single relation of Lemma H, which fails for a dividing real locus (a
       twisted cubic, for instance). It is withdrawn.
     * The degenerate ray contacts and the non-removable touchings of type (N) are no longer
       obstructions, and nor, for existence, are the local degeneracies at real points ξ with
       ξ ∉ Trop(W) or −ξ ∉ Trop(W).
   * *So, for n = 4* (`ASSEMBLY_E2.md` §3a, "Where n = 4 stands"), for free X and schön W, at
     generically reduced components:
     * a component without real points is good (Theorem H, Corollaries H₃, H′);
     * a real component with a real arc is good unless it is a rational plane whose coincidence
       value is constant (the end of X over it asymptotic to an affine plane), with the
       leftovers of Proposition BC₂ᵢ and Theorem BC₂, or a rational plane without (E)
       (Corollaries RT, RP, RP₂; Gallinaro only off rational hyperplanes);
     * a non-real component in a real hyperplane is good unless it is a non-real plane through
       v₀ with every relevant direction on ℝv₀, and then Lemma RL makes W invariant under
       T_{v₀};
     * a non-real component in no real hyperplane is bad only if it fails (S), all its real
       tangent planes are real and met by the span of every maximal cone (Corollary H₂, Lemma
       LIN), its smooth real points have s = 2 (W fibred by curves in T_{Re T}-cosets) or lie on
       a degenerate line of Lemma NC(b), or (without Gallinaro) s = 0 (Corollaries GG₀, RP₀),
       and some point where (S) fails is a cusp, has Re g₂(p) = 0, or has k = 2 with an edge
       on the half circle Σ⁻, or k ≥ 4 with a vanishing coefficient (Corollaries H₅, H₅⁺).
     There the local lemmas of §§2a–2b and the real-type rows are still the tools.
   * *Left for n = 4* (after Theorem H; the earlier lists are in the git history). Call a real
     branch of ℙ(C′) even if it lifts to a closed curve in S³, and say that C′ satisfies (S) if
     every real branch is even and has a lift that misses Trop(W). Components without real points
     satisfy (S).
     1. *The real hyperplane case* (Lemma RH, Corollary H′). For free X, every relevant
        direction of Trop(W) ∩ H exceptional: C′ a non-real plane through a real v₀ with all of
        them on ℝv₀, which by Lemma RL (a slice of Trop(W) parallel to H is then a compact
        balanced graph after projecting along v₀) makes W invariant under T_{v₀}, so that Lemma
        CYL applies; or C′ real, dividing and hyperbolic with respect to all of them, the blind
        spot (B) of Theorem P for curves one dimension up (the light cone with timelike relevant
        rays). By Corollary RT the real-type rows settle the latter unless C′ is a plane in a
        rational hyperplane, and by Corollary RP (with Lemma TC: a coincidence fibre made of
        T_{v₀}-cosets ends on a coincidence curve in case (α)) unless it is a rational plane
        (s = 2). By Corollary RP₂ a rational plane is good when (E) holds and its coincidence
        value moves (Ax's theorem, or the LS₂(α) chart at a coincidence curve of a character
        χ^m). Left: rigid rational planes, along whose end q₁·y and q₂·y tend to constants, with
        the value attained only along curves of χ⁻¹(w*) whose leading direction [g] is constant
        and misses the frozen directions [n(ξ)] (Proposition BC₂ᵢ settles the others), or
        omitted with Theorem BC₂'s transversality failing (in the rigid case only at non-étale
        isolated points, or with [n(ξ)] constant and tangent, and at coincidence curves with
        [κ] constant; the remarks after Proposition BC₂ᵢ); and rational planes without (E)
        (Lemma D2₀, Proposition D2₀⁺).
        (For X not free, also the rational hyperplanes where (ν_W) fails, Theorem LS_W; but
        X × W free includes X additively free, so this is outside the conjecture.)
     2. *Non-real components failing (S), in no real hyperplane* (Theorem H covers (S)). A bad
        one has, by Corollary H₂ and Lemma LIN, only real tangent planes T at the branches of
        its real points, each met by the span of every maximal cone, with even first non-real
        order k at smooth branches (a non-real T or an odd k forces W invariant under T_ξ, and
        then Lemma CYL applies). By Corollaries H₅ and H₅⁺ some point where (S) fails has a
        cuspidal branch, or a smooth one with Re g₂(p) = 0, or with k = 2 and an edge of Γ at
        ξ̂ on the half circle Σ⁻ of span(p, Re g₂(p)) from p through −Re g₂(p) to −p (there the
        boundary loop winds once around it), or with k ≥ 4 and the coefficient of Corollary
        H₅⁺(b) vanishing at such an edge. The relation of Lemma H holds over ℤ, so the sum of the
        boundary classes is divisible by δ₁ = deg ℙ(C′) ≥ 2 (Corollary H₆): the k = 2 edges
        cannot occur alone. For rational Re T, W is fibred by curves in cosets of
        T_{Re T}, as in Lemma D2. With Gallinaro's theorem, s ≥ 1 at every real point smooth
        on C (Corollary GG₀: at s = 0 Corollary GG applies under (E), and Lemmas EF and CYL
        without it), so each real tangent plane lies in a rational hyperplane. By Corollary RP₀
        (no Gallinaro), a point with s = 1 gives exponential points through the real-type rows
        (Theorem GC, Lemma TC, Theorems LS₂(α), LS₂c, Remark GG₁), unless ξ₀ lies on the real
        line of every chart's L-direction (a ray ℝv_D of Trop(W), or ℝ(v_ρ − ζv_ρ′) in the span
        of a cone), where the family of Lemma NC degenerates. So the smooth real points of a bad
        one have s = 2, with Re T rational and W fibred by curves in T_{Re T}-cosets ((E) fails
        there: the D2 structure at an isolated point), or lie on those lines. And at such points
        the local lemmas give no chart: every two-sided zero ray on ℝξ₀ with every cone of the
        sign condition containing ξ₀ in its span; a real tangent plane met by every cone; or flat
        stars in span(ξ₀, v_ρ) or with j_b = j₀.
     3. ~~*Dividing real components in no real hyperplane, outside Corollaries H₄ and H₂.*~~
        *Since then (Corollary RT, with Gallinaro's theorem):* a real component with a real arc
        in no rational hyperplane is good. At generic real points s = 0, so Corollary GG needs
        only (E); where (E) fails on an arc, Lemma D2 gives r = 1 (r = 2 would make it a
        rational plane) and Lemma CYL applies. So the real components left are those in a
        rational hyperplane. There, if C′ is not a plane, s = 1 at generic real points and the
        s = 1 rows apply without Gallinaro (Corollary RT as extended), so only real planes in a
        rational hyperplane are left (item 1), and of those only the rational planes (Corollary
        RP). A Gallinaro-free proof off rational hyperplanes, outside Corollaries H₃, H₄, is
        still open.
     4. *(M):* no simple initial root at any weight; at weight 0 only (F) failing with w* ∈ B
        (under (F), Lemmas EF and CYL replace (E) in Corollary KS₂⁺), where the system has the
        form of §3 and the s ≥ 1 rows apply as at a smooth point (Remark GG₁, Proposition LSᵢ,
        Theorem GC, Lemma TC; Corollary GG, Theorem BC₂ and Proposition BC₂ᵢ for s = 2), so
        only their own leftovers remain; and the curvilinear items (the blind case of Corollary
        KS₂ with a rational coincidence only at multiple roots of g, by the same remark).
     5. *D2:* the degenerate cases of Proposition D2₀⁺, non-affine c̃ without a root, vertical
        boundary curves, hyperplane fibres in case B. *Since then* (the remark after Proposition
        D2₀⁺): a multiple zero with B ≠ 0 and a singular point of W′ go through, no zero at the
        first non-vanishing order makes the component empty near its good directions, and only
        B = 0 at a multiple zero and fibres of T_v-cosets in the zero direction are left of
        Proposition D2₀⁺.
   * *Tools to try.*
     * In case 2, the boundary terms of Lemma H at the degenerate points are what is left: the
       winding of the nearly retraced loop of Corollary H₅ around the edges at ξ, decided at the
       next order (and, at a cusp, by the 2k_b swings of the loop). *Done for smooth points
       (Corollary H₅⁺):* at k ≥ 4 the third- and fourth-order real parts make it vanish; at
       k = 2 it is ±1 at every edge on Σ⁻, so there the relation has non-zero terms. Paired with
       the cycles c_q of Corollary H₂ the relation is an identity of linear functions of
       q ∈ ∧²ℝ⁴, δ₁μ = ±Σ_j L_j, with L_j carried by the cones at the j-th point. *A lead:* with
       Corollary RP₀ the points that matter have s = 2, so Re T = R is rational and W is fibred
       by curves in T_R-cosets; at such a point with ξ irrational, ±ξ ∈ Trop(W) puts ξ in the
       relative interior of 2-cones, and only those with span in Re T + ℝh can give a term.
       So the relation reads deg_{P_z}(F) = Σ ±(W_σ/δ₁)det(σ, p_z) over a few cones attached to
       rational planes, for all z off the contacts; whether this identity of a piecewise-linear
       positive function with a linear one can hold is the question. In case 3 the
       half relation reads δ₊x = Σ (terms on one side); at points of a real branch the two
       sides are conjugate halves with opposite classes, so the argument of Corollary H₂ gives
       nothing there.
     * ~~In case 1 the hyperbolic real components are the ones for which the curve case needed
       Kronecker and Gallinaro (Theorem P(B) of `KRONECKER.md`): their real points, where R(ξ) is
       the conormal of H, carry the real-type charts.~~ *Done:* Corollaries RT, RP, RP₂. Left
       there: the rigid rational planes. At a curve of χ⁻¹(w*) with constant leading direction
       [g₀] = [n(ξ)], the next step is a second blow-up of the target at w*: F may map onto
       the new exceptional curve, and the O(1/K²) term of the frozen target then fixes a point
       on it, as in Proposition BC₂ᵢ one level up. For [g₀] ≠ [n(ξ)] for every ξ there are no
       points near compact parts of F off the zeros of g; near those zeros, and at the ends of
       F, the next term of f competes with the leading one, as at a corner.
2. **The rigid items, by one reduction lemma.** State the common form of Lemmas EF, D2, D2₀ and
   HD. Constant leading data along a family give, by Ax's theorem, a rational subspace V with
   C′ + V = C′, along which W is fibred or flat. Then either the quotient problem in n − dim V
   variables decides, or the component is empty. Together with step 1 this would give an
   induction on n.
   * Items: the two-scale core for n ≥ 5 (`ASSEMBLY_E2.md` §3, item 7); constant boundary data,
     that is, the chains of coincidence cosets of Lemma HD (item 3; for n = 4 only under (q-deg),
     by Lemma E₂ρ, and for existence only at non-real components failing (S), dividing real
     components or in a real hyperplane, by Theorem H); and rigid coincidences at KS₂ points
     (item 6).
   * *Done [P]:* ~~(ν⁺) failing (item 3)~~. Lemma NC (`PRODUCTS_SURFACE.md` §4a): on the
     coincidence branch q·y is constant at u = 0, so an identity to all orders puts a family of
     points of X of dimension n − 2 (or 2, for n = 4) into a rational hyperplane.
3. **The higher-order items, by a K-adic Newton polygon in two variables.** Iterated tangent
   cones (item 5), and the higher-order cancellation of Theorem R (M1 residue (N6)). The curve
   case is Theorem LS⁺. The new feature is a Newton polytope in (u₁, u₂) with weights in 1/K.
   * *Done [P]:* ~~unequal orders in E⁺⁺₂ (item 6)~~. Proposition UO (`PRODUCTS_SURFACE.md` §2e,
     `num/uo_check.py`): normalising each equation by its own scale makes the limit system
     square, with a simple root on a root line of the lower-order form. Proposition NP
     (`num/np_check.py`): any weight of the normal displacement whose initial system has a simple
     non-zero root, which covers c ≡ 0 for m ≥ 3 and (TQ) failing; Corollary KS₂⁺ [Gal] at
     weight 0, a Kronecker chart in the normal coordinates. Left: no simple initial root at any
     weight.
   * *Done [P]:* ~~Theorem LS₂⁺ without (u-dom) (item 3)~~. Proposition UD
     (`PRODUCTS_SURFACE.md` §4a): once the other row is solved, the coincidence row is a series
     in one variable, and its first Newton edge gives the balance. Left: corners with ζ ∉ ℝ.
4. **Non-products without (ED)** (`ASSEMBLY_E2.md` §4.2): the e = 2 form of LS_V and Theorem R,
   along the coincidence curve 𝒞 ∩ {s^q = w*(1 + ϖ/K)} suggested in `SURFACE_FIBRES.md` §6, and
   the D2 charts through Theorem FK_V.
5. **Density leftovers:** the real corner charts at irrational ξ₀; (ρ), (ρ_c), (D-free) and
   (D-free⁺) failing; density at the log-scale charts of non-products; the M1 items (N3)–(N6).
6. **Milestone M3: e ≥ 3.** The global step in general, D1–D5 in every dimension, and omitted
   coincidences in codimension e ≥ 3, which have no chart yet.
   * *Started [P].* The end charts reached from smooth real points exist for every dim R ≤ e − 1
     (Lemma E₂ with Lemma E_m(c), `combined/PRODUCTS_SURFACE.md` §2a), under (SI) and (gen).
     Density for almost every complex linear position holds for every e (Corollary Mg_V,
     `combined/SURFACE_FIBRES.md` §4). Real type at smooth real points is Corollary GG [Gal],
     with (E) and (F) or a non-exceptional coincidence.
   * ~~**Termination**: a measure of complexity that strictly decreases along every chain of
     refined charts, with rotundity forcing the chain to end at a good chart.~~ Lemma D2₀ and
     Example HD show that a chain can end at an empty chart, so rotundity has to act globally
     (step 1). A decreasing measure is still needed for steps 2 and 3. Candidates are the
     dimension of the boundary variety, the multiplicity at a singular direction, and the number
     of rational relations in the row space.

**The next step.** Step 1 for products with n = 4. Either it closes existence for that class, or
it exhibits the degenerate configuration that a counterexample would have to realise. The
simplifications above concern the imaginary regime; the real-part items of the list (degenerate
contacts, item 1 of `ASSEMBLY_E2.md` §3) are part of the same test.
* *Where it stands.* By Theorem H and its corollaries the test is now global on each component,
  and only two kinds of component are left, both closed conditions (step 1 above, "Left for
  n = 4"):
  * rational real planes (s = 2) with a constant coincidence value, or without (E): Corollaries
    RT, RP and RP₂ settle every other real component with a real arc;
  * non-real components in no real hyperplane with a real point ξ having ±ξ ∈ Trop(W), whose
    real points have only real tangent planes, each met by the span of every maximal cone,
    and with a point where (S) fails whose second-order data are degenerate or which has a
    cuspidal branch (Corollaries H₂ and H₅, Lemma LIN). Their smooth real points have s = 2,
    or s = 1 on the degenerate lines of Corollary RP₀, or (without Gallinaro) s = 0. There the
    local lemmas are still the tools, and Lemma H adds a linear relation between the linking
    numbers of their boundary loops. Non-dividing real components are good for free X
    (Corollaries H₃, H′), and real components with a real arc off rational hyperplanes with
    Gallinaro's theorem (Corollary RT).
  * What finishing n = 4 still needs, in order: the boundary terms at the degenerate points of
    the second kind (next order, cusps); the rigid rational real planes (constant coincidence
    value, or (E) failing); and the (M) and D2 leftovers. None of these is a closed argument
    yet. (The case deg X′ = 1 of Lemma CYL is now Lemma PL; real components with a real arc
    that are not rigid rational planes are Corollaries RT, RP and RP₂.)
  * Type (N), the strong form of RI for one component (§4.2), is settled for n = 4 and free X
    (Theorem H, Corollaries H₃ and H′), at generically reduced components.

**In parallel: verification.** Independent checks, in order of how much rests on them:
* Theorem W (A1, A3), GER and E_m (A2);
* GK with Proposition C2; Theorem BG and Proposition BR (the use of Gallinaro); FK and FG;
* Z_m, ZI and ZR;
* PC with PCZ; PS; the K-adic charts of `CURVE_FIBRES.md`;
* on route B, `LEMMA_G.md` §4.

**Route B** (B5–B7) only if route A stalls. Its core, B6–B7, is a single hard problem: speed
control on degenerate strata for N ≥ 3. The asymptotic charts serve both routes: they are
Lemma G_N on route B and chart completeness on route A.

### 7.4 What a counterexample would need

* If quasiminimality fails, then uncountably many free rotund V have exponential points that are
  not Zariski dense (Bays–Kirby). The converse is not known.
* By the results above, such a V, at a K-generic parameter, would have to be degenerate in the
  sense of D1–D6 at every direction and contact at infinity:
  * a product with a free curve cannot be such a V (Theorems PC and PCZ);
  * a non-product with curve fibres can be only if every component of C_X is bad in the sense
    of Theorem M1, through the items (N0)–(N6) of `ASSEMBLY_E1.md` §3, identically in its
    family;
  * a product in the real-part regime with X free can be only with a degenerate contact, a
    non-regular end (W not schön) or a non-reduced cone at infinity at every contact, because
    Theorem Z_m gives density wherever Theorem E_m applies (REVIEW.md #A8). By Lemma NS a
    non-regular end now means a contact direction forced onto a lower-dimensional cone of a log
    resolution of W;
  * a product with a free surface can be such a V only if every component of C_X is bad in the
    sense of Theorem M2_P, through the items of `ASSEMBLY_E2.md` §3. One bad component is not
    enough: some bad components carry no exponential points even when V has many (Lemma D2₀,
    Example HD). For n = 4 and free X a generically reduced bad component has real points. With
    Gallinaro's theorem it is either a rigid rational real plane (constant coincidence value, or
    (E) failing), or a non-real component in no real hyperplane whose real points have only real
    tangent planes and include a point where (S) fails with degenerate second-order data or a
    cusp (Theorem H and its corollaries, Lemmas RH, LIN, RL, TC, Corollaries RT, RP, RP₂).

## 8. Route B: no escape (WACP)

* **Bridge [L core, P].** If WACP holds for f, then
  {x : ∃w (f(x, w) = 0 ∧ det ∂_w f ≠ 0 ∧ Q ≠ 0)} is empty or co-countable.
  * *Proof.* The non-singular solution set is a curve with countably many components. The
    projections of the singular points on their closures, together with the non-generic
    points, form a countable set N. Continuation along segments that avoid N uses only WACP, so
    each component projects onto the complement of N.
  * *Consequence.* WACP_{c+1} gives the conjecture for every {x : ∃y ψ(x, y)} with ψ
    quantifier-free of exponential complexity c.
  * *Several quantified variables.* This direct route then needs the **Reduction Lemma** [C],
    which is open in a "staged" case. Wilkie's own theorems avoid it, but need WACP for all N.
* **N = 1 [lit; short new proof, P].** The speed x′/x stays bounded along the path, so log|x|
  stays bounded.
* **N = 2 ~~[P, conditional on three unrefereed steps]~~ [P]** *(each of the three steps was
  checked once in review, REVIEW.md #B1–#B5; see the end of this item)*.
  1. **Property 1** (`proof_side/N2_WACP.md`, Steps 1–3). Every non-zero integer combination of
     the escaping coordinates tends to ∞.
     * Any other behaviour gives rank + transcendence degree ≥ 3 in Abhyankar's inequality, at a
       well-chosen point of an ultrapower.
     * Inputs: Wilkie's dichotomy lemma, his N = 1 theorem, and weak Schanuel (Ax).
  2. **Speed Lemma.**
     * On a branch, y = A(x, e^x) and e^y = B(x, e^x), so F := A − log B is locally constant
       along the path. With 𝔡 := x·d/dx (along e^x), the speed is x′/x = −F_t/𝔡F.
     * **Lemma G** (toroidal monomialisation at x = ∞) makes the leading terms monomial in x and
       e^x, uniformly in t, except at finitely many excluded points on finitely many *walls*
       h = x^k e^{lx}.
     * 𝔡 multiplies x^α e^{νx} by (α + νx), so the leading term of 𝔡F survives, except in three
       configurations:
       * one is impossible because log is transcendental [L];
       * one, the wall case β = 1, is reduced by a residue computation to the third;
       * the third, a rational multiple of x as leading part, is removed by changing basis in
         the lattice, which Property 1 allows.
     * So |x′/x| ≤ C away from the excluded points.
  3. **Confinement and Assembly [L].** Near an excluded point the path may do anything. But each
     visit changes log|x| by only O(δ/|x|), and costs time at least δ/(C|x|). So log|x| stays
     bounded.

  ~~The three unrefereed steps are Property 1, Lemma G (written out in `LEMMA_G.md`) and the
  β = 1 wall case.~~ *Checked in review:*
  * Property 1 is correct, with one repair (#B1).
  * Lemma G was checked structurally (#B5). A specialist's check of `LEMMA_G.md` §4 is still
    advisable.
  * The β = 1 wall case is correct and is now written out (#B3).
  * No cancellation other than the three configurations above is possible (#B2, and REVIEW.md §4).
* **N ≥ 3 [C].**
  * Moving cluster centres remove the gluing obstruction. The potential estimate for them is
    [L].
  * What remains is the **Cluster Speed Hypothesis**: centres of clusters of nearly colliding
    solutions move with linear speed. It is a Speed Lemma one level down.
  * Also needed: the arithmetic inputs, namely Property 1 for N ≥ 3 and Wilkie's extra
    polynomial unknown (the J-trick).

## 9. What does not work

These are recorded so that they are not tried again.
* **Pure valuation counting** cannot finish WACP_2. A "staircase" path satisfies every counting
  constraint. Speeds, which use the equations, are needed.
* **Convex sweeps** cannot prove RI for matroid fans (`GOOD_FANS.md` Remark S). This is why Lemma
  T handles non-convex sheet functions.
* **Topology alone** cannot prove RI. A closed symmetric cone can meet every plane and still miss
  a fan, so the complex structure must enter.
* **Coarse numerics** of Re(C) give false negatives, because Re(C) has thin fins. Every apparent
  miss of a fan was a sampling artefact.
* **Counterexample constructions to EAC** (`disproof_side/`) all failed at an end. Next-order
  terms, or Kronecker density, produced the missing solutions.
* **WACP_2 through Wilkie's theorems** yields no fragment, because his back-and-forth needs every
  N. Through the Bridge it does yield one.

## Appendix A. Fragments already proved

| Definable sets in one variable x | Status |
|---|---|
| Quantifier-free | [L] |
| ∀ȳ (t₁ = t₂) | [L] |
| ∃ȳ (t = 0) (Boxall) | [L], with the Henson–Rubel theorem as a hypothesis |
| ∃y (F₁ = ⋯ = F_k = 0), any terms (Theorem B: Ax + Boxall) | [P]; one rescaling step written out in review (REVIEW.md #F3) |
| ∃y ψ, ψ quantifier-free, each disjunct with a polynomial or exponential-polynomial "anchor" (Theorem N) | [L] core, [P]; one index corrected in review (REVIEW.md #F2) |
| ∃y ψ, ψ quantifier-free of exponential complexity ≤ 1 | [P], given WACP_2 (via the Bridge). WACP_2 is itself [P] after the review (§8) |

The Lean code also proves that ℂ_exp is not minimal. It also proves that if any of the following
were definable, the conjecture would be refuted: ℝ, a half-plane, a disc, conjugation, a branch
of log, or an injection ℂ² → ℂ.

## Appendix B. Where the details are

| Topic | Note |
|---|---|
| Theorem E for curves | `combined/PROP_D.md` |
| Theorems GER and E_m (= Theorem E here); transfer; residual classes | `combined/END_ROUCHE_GENERAL.md` |
| Kronecker regime: K, K1, K2, P, P′, Z_E, Z_K | `combined/KRONECKER.md` |
| Kronecker regime for general V: GK, GK2, GK3; end charts near a real direction (Lemma E₂ for general V) | `combined/GENERAL_V.md` |
| Lemma O, Theorems R and RB, Conjecture RI | `combined/LOW_PROJECTION.md` |
| Theorem A (k = 2) | `combined/RI_DIM2.md` |
| Lemma J, Theorem MA | `combined/RI_HIGHER.md` |
| Lemmas N and Cyl | `combined/RI_NONCI.md` |
| Lemma W⇒I, Theorem G, Proposition C, Lemma T, Theorem SW and Corollary W (= Theorem W here) | `combined/GOOD_FANS.md` |
| Theorem Z_m and Corollary G_Z (Zariski density at ends of every dimension; Theorem G with density) | `combined/DENSITY_EM.md` |
| Non-products in the real-part regime: Theorem KGER (K-adic End–Rouché), Theorem G_V | `combined/FIBRE_FAN.md` |
| Non-products with curve fibres: K-adic tropical curve of the fibre, Theorem GKK (K-adic Kronecker chart), Corollaries EK (edge chart) and VK (vertex chart), Lemma X (crossing), Theorems KC and E_V, Corollaries E_V′ and K_SV, Proposition E⁺_V, Theorem PC_V and the residual case (R), Lemma ZR_E | `combined/CURVE_FIBRES.md` |
| The assembled theorem for e ≤ 1: Theorem M1, Definition G (good components), Corollary M1g (generic case), the residue (N0)–(N6) | `combined/ASSEMBLY_E1.md` |
| Degenerate contact on lower faces: Theorem FK, Corollary FK′ (dense case) | `combined/FACE_KRONECKER.md` |
| Boundary Kronecker problems as EAC for "linear × variety": Theorem BG, Proposition BR, Corollaries FG (for FK) and GG (for GK), via Gallinaro's Theorem 8.8 | `combined/BOUNDARY_EAC.md` |
| Zariski density at irrational directions (Theorem ZI) and at rational real directions of real type (Theorem Z_GK) | `combined/DENSITY_IRRATIONAL.md` |
| Chart completeness: good charts (Theorem CC₀), products with a curve (Theorems RA, LS, P⁺), Proposition R1 | `combined/CHART_COMPLETENESS.md` |
| Products of a hypersurface with a free curve, every degree: Lemma D, singular Kronecker chart K_S, singular log-scale chart LS_S, Theorem PC, Corollary Q₄ | `combined/PRODUCTS_CURVE.md` |
| Zariski density for products with a free curve: Lemma RR (ray resultant), Lemma A (ray curves are Zariski dense, by Ax's theorem), Proposition GR (good rays from Theorems E, E⁺, K_S2, LS⁺, LS_S), Proposition LK, Theorem PCZ, Corollary PCZ₁ (d = 1), the class dim π₂(V) = 1 | `combined/DENSITY_CURVE.md` |
| Products with a surface: rotundity (Proposition RS), inventory (Theorem PS₀), omitted coincidences (Lemma B), log-scale chart at a boundary curve (Theorem LS₂), corner chart (Lemma C, Theorem LS₂c), balancing criterion (Corollary BC), two rational characters (Lemma P, Theorem BC₂), end charts from smooth real points (Lemma E₂, Theorem E₂), good corners in case (γ) (Lemma Q, Theorem GC), assembly in the imaginary regime (Theorem PS), cylindrical reduction and (E)-failure (Lemmas CYL, EF) | `combined/PRODUCTS_SURFACE.md` |
| Bridge, Reduction Lemma | `combined/BRIDGE.md`, `lean/Combined/` |
| WACP | `proof_side/` (`N2_WACP.md`, `BADPOINT.md`, `LEMMA_G.md`, `PINNING.md`, `NGEQ3.md`) |
| Fragments, refutation attempts | `proof_side/PROOF_ATTEMPT.md`, `disproof_side/` |
| Numerics (each script has its `.out`) | `combined/num/`, `disproof_side/num/` |
| Full status ledger and history | `SYNTHESIS.md` |
| Referee report: every issue found, with its repair, downgrade or open status | `REVIEW.md` |

**Names that clash between notes.**
* "Lemma T" means `GOOD_FANS.md` §5b, not the lemma of that name in `RI_DIM2.md`.
* "Theorem P" means `KRONECKER.md`, not `RI_NONCI.md`.
* "Theorem B" means `disproof_side/ATTEMPTS.md`, not `RI_DIM2.md`.

**Left out of this document.** If Lemma T holds (checked once in review, REVIEW.md #A1), none of
the following is needed. They stay in the notes as independent fallbacks:
* the other special-case proofs of weak RI: Theorems P, AP, P♯ and Corollary M (`RI_NONCI.md`),
  and Theorems P♭, M, Q with Corollaries PP, MR, QM (`GOOD_FANS.md` §5–6);
* the matroid survey;
* Theorem OD (`LOW_PROJECTION.md`).

Also left out:
* the history of corrections (`SYNTHESIS.md` §3);
* the intermediate N = 2 reductions, namely the Locking Lemma and the Bad-point Lemma. The
  argument of `BADPOINT.md` makes them unnecessary.
