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
  the "real-part regime", for almost every linear position of X (Theorem G, §4).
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
      Gordan's alternative and connectivity of Trop(W);
    * Theorem GC: in real type, a good corner always exists, so there is no D·D < 0 obstruction;
    * Theorem BC₂: two rational characters.

    Still open for surfaces: no smooth real point (degenerate real-part contacts, or all real
    points singular), the listed non-degeneracy conditions, non-schön W, and density at the
    log-scale and boundary charts.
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
* **Route B (no escape).** WACP for two unknowns rested on three unrefereed steps (§8).
  *Review:* each has now been checked once, with small repairs (REVIEW.md #B1–#B5). So WACP₂ is
  [P]. A specialist's check of `LEMMA_G.md` §4 is still advisable.
* §7 lists what is missing for a full proof, route by route, with an order of attack.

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
  * dim π₁(V) = n (Brownawell–Masser);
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

Either route alone proves the conjecture. Steps marked "verification" check existing paper proofs;
the others are new mathematics.

### 7.1 Route A: existence

| # | Step | What it settles | Status and approach |
|---|---|---|---|
| A1 | **Check Lemma T** and its sheetwise use (§4.4). *Verification* | Weak RI for every fan with k ≤ n/2, hence Theorem G for every schön W | ~~[P*]. A local computation plus a dimension count. The cheapest high-value item~~ **Done once in review** (REVIEW.md #A1–#A2). The incidence count was wrong and has been repaired. The sheet currents needed a grouping argument at the exceptional sets. Now [P]. *Left:* an independent specialist check of `GOOD_FANS.md` §5b–5c |
| A2 | **Referee the engine**: Theorem E/GER, Lemma W⇒I, Proposition C. *Verification* | The existence mechanism of route A | [P]. Short proofs: Rouché, transversality, finite maps. **Checked in review** (REVIEW.md §2–3): correct, with small fixes (#A4, #A5, #E4, #E5). A side remark, the "geometric criterion", was false and has been struck (#A6). Proposition Z was downgraded (#A7; see A8) |
| A3 | **Weak RI for n/2 < k ≤ n − 2** | Products in the real-part regime with dim X > n/2 | ~~[C]. Redo the exceptional-set count of Lemma T for 2k > n.~~ **[P], found in review** (REVIEW.md #A3): the repaired count does not use 2k ≤ n, so the sweep covers 2 ≤ k ≤ n − 2. Also done for k = n − 1 (Theorem RB) and generic complete intersections (Theorem MA). *Left:* an independent check, together with A1 |
| A4 | **Degenerate contact** | Products in the real-part regime, for every X | [C]. At a lower face τ the leading system is overdetermined, and next-order terms decide. Mirrors the corner charts of Lemma G. **Partly done after the review, [P]** (`combined/FACE_KRONECKER.md`). At next order, a contact on a face of codimension r is a Kronecker problem on the boundary variety W̄ ∩ O_τ (Theorem FK). Its dense case, k ≥ r + 1 with an irrational contact set, always has solutions (Corollary FK′). On walls (r = 1), the line lemma and a half-plane argument leave only a rank-1 rational coincidence, the analogue of K2 (Corollary FK1). In every codimension, co-compactness suffices in place of density: if Λ has full real rank 2r (generic whenever the face carries contacts) and Γ_τ has a non-degenerate end, rational contact sets need no condition (Corollary FK2). Real-rank-deficient Λ is handled by GENERAL_V's amoeba–plane Lemma H_e in the fully real case, and by an end argument under a sign condition in mixed rank (Corollary FK3). ~~*Left:* exactly the open items of the real case of Theorem GK (A6): mixed real rank without the sign condition, failures of Lemma H_e's condition (i) or of isolatedness, and rational coincidences. Also no non-degenerate end, non-isolated contacts, and non-products (K-adic charts).~~ **So A4 and A6 are now one problem.** *Newer, [P] conditional on Gallinaro's Theorem 8.8* (`combined/BOUNDARY_EAC.md`): that problem is exponential-algebraic closedness for ker Λ × Γ_τ, a linear space times a variety. So FK applies whenever h is étale somewhere on Γ_τ (rotundity) and the row space of Λ contains no rational vector (additive freeness), whatever the real rank, and otherwise up to one coincidence condition (Corollary FG, Proposition BR). ~~*Left:* non-rotund boundary data, rational coincidences, non-isolated contacts, non-products (K-adic charts)~~ **Closed as a mechanism** (`BOUNDARY_EAC.md` §8). FK's limit problem is A_X × in_τ(W), and (b) with (E) is exactly its rotundity (Proposition C1). So every remaining case is a degenerate next-order limit: a singular contact, a non-rotund limit (this includes non-isolated contacts), a non-reduced boundary variety, or a rigid coincidence (§8.3, via Ax's theorem). **These are moved to A7.** Non-products are A5's business |
| A5 | **Fibre fans** for non-products | Non-products in the real-part regime, the generic case for dim π₁ ≤ n/2 | ~~[C]. Lemma O and RI for the fibre fan. The sweep should adapt, since the coupled leading system is again a tropical intersection problem~~ **Existence done after the review, [P]** (`combined/FIBRE_FAN.md`). The fibre fan is Trop of the generic fibre, and Theorem W applies to it as it stands. The mechanism needs K-adic boundary coordinates (Theorem KGER). Theorem G_V gives exponential points for a.e. A, assuming (CI) and TRI. *Left:* density for non-products (face case: Lindemann–Weierstrass with logarithms); Lemma O for the fibre fan; dropping (CI); TRI failures (these belong with A7) *For curve fibres* (`combined/CURVE_FIBRES.md`) [P]: Theorem E_V gives existence for the given V (not a.e. A) when dim Z_ℝ(Φ_d) ≤ n − 2, via Lemma D(b) and KGER, and the imaginary regime is handled by K-adic Kronecker charts (Theorem PC_V) |
| A6 | **Uniform Kronecker lemma** | The imaginary regime and the real loci for general V; *after the review, also the residue of degenerate contact (A4)* | ~~[C]~~ **[P] for existence outside two residues, conditional on Gallinaro's Theorem 8.8** (`combined/BOUNDARY_EAC.md`). *Post-review:* the residue of A4 is the same problem, with the limit fibre T₁ replaced by the boundary variety W̄ ∩ O_τ (`FACE_KRONECKER.md` §2d). ~~Mixed real/complex L, non-transverse cases, the isolatedness condition of GK3, and the rational residues, where the multiplicative half of rotundity must enter~~ *Newer:* the problem is exponential-algebraic closedness for ker Λ × Γ, a linear space times a variety. Theorem BG settles it when Λ∘dlog is étale somewhere on Γ (equivalent to rotundity) and the row space of Λ contains no rational vector (additive freeness). Proposition BR reduces a rational row space to one coincidence condition for a dominant character map. Mixed real/complex L, non-transverse cases and GK3's isolatedness are no longer obstacles. ~~*Left [C]:* non-rotund boundary data ((E) fails on every component), coincidence values in the exceptional set, and (for GK) the hypothesis (CI)~~ **Closed as a mechanism** (`BOUNDARY_EAC.md` §8). The hypothesis (CI) is removed (Proposition C2). Coincidences persisting along a real-type family of directions are rigid (Lemma AX). The degenerate cases, namely singular directions, non-rotund limits, non-reduced limit fibres, rigid coincidences, and real directions over which V has no boundary (mixed real/toric charts), **are moved to A7** |
| A7 | **Chart completeness** | Degenerate families | [C]. The existence counterpart of Lemma G (B2, B7). Rotundity should supply non-degeneracy in some chart *After `BOUNDARY_EAC.md` §8.4, A7 also contains the degenerate next-order limits left by A4 and A6:* (1) singular contacts or real directions; (2) non-rotund limit problems, including non-isolated contacts; (3) non-reduced or non-transverse boundary varieties and limit fibres; (4) rigid coincidences, and coincidences at isolated contacts; (5) real directions where V has no e-dimensional boundary (mixed real/toric charts). **A7 is now the only open existence step of route A**, apart from A5's TRI and density (A8) *After `CHART_COMPLETENESS.md`:* a **good chart** (non-degenerate, free or with a satisfied coincidence, and (ZR) for density) gives Zariski-dense exponential points (Theorem CC₀). A7 is the statement that a good chart always exists. It is the remaining core of the conjecture on this route and is **not proved in general**. **Products with a curve [P]:** case (A) of Theorem P reduces to Kronecker at the puncture directions (Theorem RA). The new log-scale chart (Theorem LS, numerically checked, including an n = 3 case outside all known EAC classes) handles omitted coincidence values. What is left (Theorem P⁺) is doubly degenerate: singular real zeros, or LS-degenerate coincidences. *Open in general:* singular contacts (Newton-polygon iteration), non-rotund limits beyond Proposition R1, non-reduced boundaries, the log-scale chart for boundary varieties of dimension ≥ 2, and termination of the iteration *Then Theorems E⁺ and Q₂* (`CHART_COMPLETENESS.md` §§2.5–2.6) [P]: a multiple real factor S^m of Φ_d at a puncture gives points when 2·ord_S Φ_{d−1} < m (the first Newton-polygon step, checked numerically), and products of a quadric with a free curve are settled completely (existence; Lemma Q makes (LS4) automatic in degree 2). For curves, what is left is d ≥ 3: (P⁺-a′) and (P⁺-b) *Then Theorems LS⁺, P⁺⁺ and Q₃* (§§2.7–2.9) [P]: the log-scale chart works at every contact order (cross terms cancel on the rational hyperplane H), so (P⁺-b) is empty. Every smooth real zero of Φ_d gives points (Lemma S). E⁺ needs only S^{m−j} ∤ Φ_{d−j} for some j < m. Products of a **cubic** with a free curve are settled (existence). For curves, what is left is d ≥ 4, in the explicit residue of Theorem P⁺⁺ *Then Theorem PC* (`combined/PRODUCTS_CURVE.md`) [P]: the residue of P⁺⁺ is empty in every degree, so **products of a hypersurface with a free curve are settled** (existence). New: Lemma D (dim Z_ℝ(Φ_d) ≤ n − 2 ⇒ Theorem E), Theorem K_S (singular Kronecker chart), Theorem LS_S (singular log-scale chart, two-scale Newton polygon). *Left for A7:* products with dim W ≥ 2 outside the real-part regime, and every non-product case *Surfaces (`combined/PRODUCTS_SURFACE.md`) [P]:* inventory PS₀ and the boundary-curve log-scale chart LS₂ (cases α, β). Open: case (γ) (corner sign condition, all real-type coincidences), s = 2, (E) failures, singular real points, degenerate real-part contacts, and a global topological argument for the imaginary regime *Then the corner chart LS₂c* [P]: case (γ) works at any regular corner of D satisfying the sign condition (r·v_ρ)(r·v_{ρ′}) < 0, with no Kronecker condition, and some corner works when D·D ≥ 0 (Corollary BC). Open for surfaces: D·D < 0 with all corners failing, s = 2, (E) failures, singular real points, degenerate real-part contacts, and a global argument *Then the s = 2 boundary charts, Theorem BC₂* (`PRODUCTS_SURFACE.md` §4b) [P]: with two rational characters and an omitted coincidence point, generic transversality gives exponential points on every bounded sheet, converging to the boundary point or curve that χ̄ sends to w*, with no Kronecker or sign condition (checked numerically: point at a boundary point, at a corner, and curve coincidence, to K = 10²⁰). Open for surfaces: D·D < 0 with all corners failing, the non-transverse s = 2 sub-cases, (E) failures, singular real points, degenerate real-part contacts, and a global argument *Then Theorem E₂* (`PRODUCTS_SURFACE.md` §2a) [P]: **the imaginary regime is an end-chart problem away from real type.** At a smooth real point ξ₀ of C, pushing the direction off ξ₀ gives Theorem E_m at a maximal cone σ as soon as no non-zero real vector of the row space of L(ξ₀) is ≥ 0 on σ (Gordan). With no real vector (generic for n ≥ 5) every admissible σ works. With one real line ℝr (forced for n = 4 by Euler) the sign condition (r·v₁)(r·v₂) < 0 is needed, and freeness plus connectivity of Trop(W) in codimension one supply such σ when r vanishes on no ray. So the Kronecker and log-scale charts are needed only in real type, where case (γ) lives, and in a rank-one case where every sign change of r passes through r^⊥ (checked numerically, n = 4, 5, with a control). Open for surfaces: real type with D·D < 0 at every coincidence curve, that rank-one case, the degenerate cases of E₂ and BC₂, (E) failures, singular real points, degenerate real-part contacts *Then Lemma Q and Theorem GC* (§4a) [P]: an omitted value of s^q forbids sign changes of q on 2-cones of Trop(W) (Lemma Q). With the surjectivity of (s^q, s^r): W̄ → (ℙ¹)² for rational r and a polyhedral density argument, **case (γ) always has a good corner on some coincidence curve, or a coincidence curve in case (α), under (E)**, with no D·D condition (Theorem GC). Open for surfaces: the degenerate cases ((ν) failure, non-schön W, constant boundary data, degenerate E₂ and BC₂), (E) failures, singular real points, degenerate real-part contacts. Real type with s = 0 needs no Lemma H_e: Corollary GG (Gallinaro) covers it with (E) *Then Lemmas CYL and EF* (§1) [P]: a T_R-invariant W reduces X × W to a product in dimension n − r. By Ax's theorem, (E) fails exactly when W is fibred by curves in cosets of T_R with R ⊆ ker L rational. When dim R = 1, W is T_R-invariant and (E)-failure reduces to a curve product (Theorem PC). Left: (E)-failure with dim R ≥ 2, singular real points, degenerate real-part contacts, the degenerate sub-cases, non-schön W *Then Theorem PC_V* (`combined/CURVE_FIBRES.md`) [P]: **non-products with curve fibres (dim π₁(V) = n − 1), existence under (CI) and a K-adic schön condition (TR).** When fibre coefficients have different y-degrees, the limit fibre T₁(ξ₀) can be empty, and the K-adic tropical curve of the fibre replaces it. Theorem GKK is GK at a point of that curve on ℓ_ℝ^⊥ (Lemma X: such points exist). At a transverse edge crossing, every lattice point near Kξ₀ carries a point, with no Kronecker or coincidence condition (Corollary EK, checked numerically with T₁ = ∅, irrational and rational directions). Lemma D, K_S and E⁺ transfer (Theorems KC, E_V, Corollary K_SV, Proposition E⁺_V). Left for curve fibres: the residual case (R), a rational linear factor with constant coincidence values omitted at every crossing vertex (a K-adic LS⁺; moving values are handled by Lemma K_V, well-conditioned zeros of s^q − e^{w*} on the K-adic curve by the zero chart, Theorem KZ, and edges inside q^⊥ by the skeleton chart, Theorem LS_V, with a coupling term from the y-dependence of the fibre; left: zeros that are not K-adically simple, and cancellation cases), degenerate K-adic data, density *Then K-adic cell charts for e ≥ 2* (`CURVE_FIBRES.md` §7b) [P]: Theorem GKK_e; for real X, a transverse crossing of ker G with a maximal cell of the K-adic tropical fibre gives points over every lattice point near Kξ₀, with no condition (Theorem KC_e, Lemma X_e by tropical pushforward, checked numerically for e = 2 with T₁ = ∅). This covers item (5) of A7 wherever such a crossing exists |
| A8 | **Density for dim W ≥ 2** | Generic Γ-closedness needs density, not only existence | [P] for curves (Theorem Z_E). [C] for dim W ≥ 2. *Review, REVIEW.md #A7:* the proof of Proposition Z, the general density claim, fails for ends of dimension m ≥ 1, so this is open, not just unwritten. Extend Theorem Z_E to E_m, using the exponential closeness of the points to an algebraic family rather than a count of limit directions. *Raised in priority by the review:* without it, Theorem G gives existence but not the density that Bays–Kirby need. **Done for products after the review, [P]:** Theorem Z_m (`combined/DENSITY_EM.md`), when X is free and the top forms are generically reduced. *Left:* an independent check; non-products (GER), where the approximants are exponential-algebraic; the imaginary regime with dim W ≥ 2; non-reduced top forms *After `DENSITY_IRRATIONAL.md`* [P]: **Theorem ZI** gives Zariski density at every non-degenerate chart whose direction has ℚ-linearly independent imaginary part. The charts are real directions (any V, any e, complex X included), face contacts (products) and maximal-cone contacts. **Theorem Z_GK** covers resonant real directions of real type with non-rigid coincidences. *Left:* resonant isolated or rational directions outside Z_GK (Ax's theorem should extend ZI there), non-products in the real-part regime (K-adic charts, log ε terms), and degenerate charts (A7) *Then, Theorem ZR* (`DENSITY_IRRATIONAL.md` §5) [P]: at resonant directions, density holds whenever the complexified accumulation set δ^{−1}(K^ℂ) is Zariski dense in the limit problem. Ax's theorem gives an explicit criterion (Proposition ZR′). Its failures are **aligned resonances**: the limit data lie in a proper weakly special section. These include isolated rational directions and a rank-1 rational coincidence at a single direction. They are degenerate for density and are moved to A7. ~~*Left for A8:* non-products (K-adic charts)~~ *Then Theorem ZI_K* (`DENSITY_IRRATIONAL.md` §5b) [P]: density at every non-degenerate maximal-cone K-adic chart (non-products), with the log-scale normalisation and an expansion in ε, ε^{1/N} and log ε. *Left for A8:* aligned resonances, which include the log-scale (LS) points (they accumulate on the weakly special {q·y = c, s^q = e^c}); non-product face charts, whose existence is not written; degenerate charts (A7) *Then Theorem PCZ* (`DENSITY_CURVE.md`) [P]: **for products with a curve, density holds in every case**, the aligned resonances of LS, LS_S and E⁺ points included. A single good ray suffices (Lemma RR: resultant along the ray, with log u as a variable; Lemma A: Ax's theorem on the ray curve). *Left for A8:* products with dim W ≥ 2 outside the real-part regime (needs a several-variable Lemma RR, and existence first); non-products *Then Theorem ZI_KK* (`CURVE_FIBRES.md` §7a) [P]: density at the K-adic Kronecker charts of non-products with curve fibres under (I), so Corollary ZC gives density for curve fibres whenever Φ_d has a non-rational real factor with (n − 1)-dimensional real zeros, and in Case II under (I). *Left:* rational linear factors (aligned resonances; a K-adic Lemma A), E⁺_V points |
| A9 | **Assembly** | Quasiminimality | Every free rotund V at a K-generic parameter lies in one regime. A3–A8 give dense exponential points in each (A3 is now [P]), and Bays–Kirby Thm 11.6 concludes. *Post-review status of the pieces:* existence in the real-part regime is reduced to A6 (via FK) and A7 (TRI, regularity, non-isolated contacts). Density is proved for products at maximal-cone ends (Z_m). Density is open for non-products, for face points (FK) and for Kronecker points with fibres of dimension ≥ 2. *After `BOUNDARY_EAC.md`:* the Kronecker part of A4 and A6 is settled for existence, up to non-rotund boundary data and rational coincidences. So existence comes down to these two boundary residues and A7 (non-regular ends, non-isolated contacts, TRI). Density (A8) for FK/GK points and for non-products is now the larger gap. *After §8 of that note:* A4 and A6 are closed as mechanisms, and their degenerate leftovers are part of A7. So existence comes down to A7 alone (with A5's TRI), and density (A8) is the other open piece |

### 7.2 Route B: no escape

| # | Step | What it settles | Status and approach |
|---|---|---|---|
| B1 | **Referee Property 1** (`N2_WACP.md` Steps 1–3). *Verification* | The arithmetic half of WACP_2 | [P], the least checked part of the N = 2 chain. Check it against the exact form of Wilkie's (A)/(B) lemma and his genericity notions (LD = D̃; λ(r) ecl-generic). Also check the choice of t* with prescribed residues in the ultrapower, and the ε-lemma (T7). **Checked in review** (REVIEW.md #B1): correct against Wilkie's definitions. One step (the case ε ≡ 0 with a non-primitive relation) needed a unimodular change of basis, now written out |
| B2 | **Referee Lemma G** (`LEMMA_G.md`). *Verification* | Uniform monomial asymptotics at x = ∞ | [P]. Is every region near infinity covered by the sector, transition and wall charts, uniformly in t? Do finitely many walls and excluded points suffice? Also check Kummer covers with parameters and meromorphy at the boundary (`LEMMA_G.md` §8). **Checked in review, structurally** (REVIEW.md #B5): the covering, the finiteness of the walls and the uniformity in t hold. The standard inputs (Kummer covers with parameters, Riemann extension) were not re-derived line by line. *Left:* a specialist's check of `LEMMA_G.md` §4 |
| B3 | **Finish the cancellation analysis** of the Speed Lemma (`BADPOINT.md` §3). *Verification* | The Speed Lemma, hence WACP_2 | [P]. Show that 𝔡F cancels only in the rational case (c), including wall interactions through the k/x correction, and write out the β = 1 residue case. A second, independent pass through the case analysis is the cheapest check. **Done in review** (REVIEW.md #B2, #B3): 𝔡F cancels only in the rational case, the k/x correction included, and the β = 1 case is now written out in `LOCKING.md` |
| B4 | **Reconcile with Wilkie's valuation picture** | Closes a possible blind spot of the speed method | [C]. Show that "immediate" approaches (rank 1, residue td 0) show up only as stays near excluded points (`BADPOINT.md` §7, question 3). *Review (#B4):* the speed proof is pointwise and does not need this, so it is a consistency question, not a gap |
| B5 | **WACP_2 in Wilkie's form** | Lets Wilkie's Theorem 2 use WACP_2, not only the Bridge | [C]. Two exponential unknowns plus one polynomial unknown (the J-trick), and no singular limit J → 0 with W bounded at a generic endpoint (`N2_WACP.md` §5). The surface analysis should be unchanged: the polynomial unknown is algebraic over (W, E) |
| B6 | **Special convergence for N ≥ 3** | The arithmetic inputs for N ≥ 3 | [C]. The ε-trick fails for N ≥ 3. Proposed replacement (`NGEQ3.md` §5(A)): turn a convergent combination into a restricted-analytic relation. This needs WACP for mixed systems 𝒮(N, m), in the quantitative "potential" form QWACP (`NGEQ3.md` §7.1) |
| B7 | **Cluster Speed Hypothesis** (`PINNING.md` §6) | The analytic half of WACP_N | [C]. Needs Lemma G_N (toroidal asymptotics in N dimensions) and three parts. (i) A Speed Lemma one level down, for cluster centres, from the residue formula on the boundary of the cluster polydisc. (ii) Membership changes: their O(ε/‖W‖) jumps must be summable or confined to annuli. (iii) Bounded nesting depth, from bounded multiplicity at generic parameters |
| B8 | **Reduction Lemma, staged case** (`BRIDGE.md` §4) | The Bridge for several quantified variables | [C]. Needed only on the direct Bridge route. Wilkie's Theorems 1–3 avoid it, given WACP for all N |
| B9 | **Assembly** | Quasiminimality | [lit]. Wilkie: WACP_N for every N, in the J-trick form of B5, implies quasiminimality |

### 7.3 Order of attack

1. ~~**Verification first:** A1, A2 and B1–B3. They are cheap and decisive.~~
   * ~~A1 makes weak RI a theorem for k ≤ n/2.~~
   * ~~B1–B3 make WACP_2 a theorem. Through the Bridge, WACP_2 gives the one-variable fragment
     of exponential complexity ≤ 1.~~

   *Revised after the review (REVIEW.md).* The first verification pass is done. A1, A2 and
   B1–B3 were each checked once and repaired where needed. Weak RI is now [P] in every
   codimension (A1, A3), and WACP_2 is [P], which gives the one-variable fragment of exponential
   complexity ≤ 1 through the Bridge. What is left of step 1 is an **independent specialist
   check** of the two most delicate pieces:
   * Lemma T and the sheet argument (`GOOD_FANS.md` §5b–5c, with the repairs #A1–#A3);
   * Lemma G, §4 (`LEMMA_G.md`; #B5).
2. **Then the new mathematics.**
   * Route A has more open items, A4–A8, but each extends a mechanism that already works.
     *Review:* A8 (density for dim W ≥ 2) moves up. It is now known to be open rather than
     unwritten (#A7), and without it Theorem G gives existence but not density.
     *Since then:* done for products (Theorem Z_m, `DENSITY_EM.md`). For products, the remaining
     route-A problems now concern existence only: degenerate contact (A4) and the real loci
     (A6).
   * Route B's core, B6–B7, is a single hard problem: speed control on degenerate strata for
     N ≥ 3.
3. **One investment serves both routes:** the asymptotic charts at infinity. They are Lemma G_N
   on route B (B2, B7) and chart completeness on route A (A7).

**Revised order after the post-review work** (`DENSITY_EM.md`, `FIBRE_FAN.md`,
`FACE_KRONECKER.md`). The real-part regime of route A now has a generic theory for every V:
* existence: Theorem G for products, Theorem G_V for non-products;
* density: Theorem Z_m, for products;
* degenerate contact: Theorem FK, in the dense case.

The sign condition is free there (C_X = −C_X). So the remaining work, in order of value:
1. **Independent checks** of the new results (Z_m, KGER/G_V, FK). Also the two delicate older
   pieces: Lemma T with the sweep, and `LEMMA_G.md` §4.
2. **The rational residue of degenerate contact** (A4, `FACE_KRONECKER.md` §4). This means
   contact sets tangent to rational hyperplanes, where Theorem FK needs a coincidence
   condition. This is the real-part analogue of the residue (B₀) of products with a curve.
   Non-isolated contacts belong here too.
3. **Density for non-products** (`FIBRE_FAN.md` §6). The face case needs Lindemann–Weierstrass
   over a field with logarithms, and freeness plus rotundity to exclude the resulting identity.
4. **The imaginary regime for general V** (A6: GK3's isolatedness, mixed subgroups) and **chart
   completeness** (A7). Together with item 2, these are the residual classes at K-generic
   parameters.
5. **Route B**, B6–B7, unchanged.

**Order after `BOUNDARY_EAC.md`.** Items 2 and 4 (the A6 part) are settled for existence, up to
two boundary residues, by reduction to Gallinaro's theorem for "linear space × variety". The
order becomes:
1. **Independent checks**: Z_m, KGER/G_V, FK, and now Theorem BG with Proposition BR (Lemma 4,
   and the fibre argument of BR(c)). Also Lemma T with the sweep, and `LEMMA_G.md` §4.
2. **Density (A8)** for the points produced by FK and GK, and for non-products. Existence is now
   in place far more widely than density, and Bays–Kirby need density.
3. **The boundary residues** (`BOUNDARY_EAC.md` §6.3):
   * non-rotund boundary data. Show that for free rotund V at a K-generic parameter, some
     contact or real direction at infinity has rotund boundary data;
   * rational coincidences, where w* = e^{−c′_M} lies in the exceptional set.

   Together with chart completeness (A7: non-regular ends, non-isolated contacts, TRI), this is
   what remains of existence.
4. **Route B**, B6–B7, unchanged.

*Update:* item 3 is done as far as A4 and A6 go (`BOUNDARY_EAC.md` §8). Both steps are closed as
mechanisms, and their degenerate cases are merged into A7. The remaining order:
1. independent checks;
2. **density (A8)**;
3. **chart completeness (A7)**, the single remaining existence problem of route A;
4. route B.

**Latest summary (non-products).** `combined/CURVE_FIBRES.md` [P] is new. It contains:
* the K-adic tropical curve or variety of the fibre, which replaces the limit fibre when the
  fibre coefficients have different y-degrees;
* K-adic Kronecker and cell charts (GKK, GKK_e), which are unconditional at transverse crossings;
* existence for curve fibres (Theorem PC_V, with Lemma K_V and Theorems KZ and LS_V inside the
  residual case; Theorem KZ covers zeros of any order), leaving only zeros that are not K-adically simple, cancellation cases and failures of (CI)/(TR);
* density at irrational directions (ZI_KK, also for e ≥ 2), and along rays satisfying (ND) at
  rational directions (RD_K);
* for e ≥ 2 and real X, existence at transverse cell crossings (Theorem KC_e). At the other
  crossing points, Corollary GG_K gives existence under (E) and (F), conditional on Gallinaro.
  So at a smooth real direction what is left is non-rotund K-adic limits at every crossing, and
  rational coincidences.

These are paper-level results with numerical checks of each new mechanism. None of them has
been checked independently.

**What a full proof still needs (end of this session).** Neither route proves the conjecture
yet. Route A needs all of the following.
1. **Chart completeness (A7) in general.** This is the core.
   * (a) Singular contacts and directions: a Newton-polygon iteration of charts.
     * **Done for products with a curve, in every degree** (`combined/PRODUCTS_CURVE.md`,
       Theorem PC): Theorem E⁺, the singular Kronecker chart K_S and the singular log-scale
       chart LS_S, with Lemma D.
     * Still open: products with dim W ≥ 2 outside the real-part regime, and all non-products.
       For these the same charts, with boundary varieties of dimension ≥ 2, are the natural
       next step.
     * *Non-products with curve fibres* (`combined/CURVE_FIBRES.md`, Theorem PC_V) [P]: existence
       for dim π₁(V) = n − 1 under (CI) and a K-adic schön condition (TR).
       * The limit fibre T₁(ξ₀) is replaced by the K-adic tropical curve of the fibre, which is
         needed when the fibre coefficients have different y-degrees.
       * Theorem GKK is Theorem GK at a point of that curve on ℓ_ℝ^⊥. Where the crossing is
         transverse, every lattice point near Kξ₀ carries a point, with no Kronecker or
         coincidence condition (Corollary EK; numerically checked with an empty T₁).
       * Theorem E_V, Corollary K_SV and Proposition E⁺_V transfer the other charts.
       * Left: the residual case (R), a rational linear factor with constant coincidence values, omitted at
         every crossing vertex, which needs a K-adic Theorem LS⁺; degenerate K-adic data; and
         density.
     * *Surfaces, first step* (`combined/PRODUCTS_SURFACE.md`): Theorem LS₂ covers cases (α)
       and (β), with drifting sheets |δ| ≍ log K in (β). The corner chart LS₂c covers case (γ)
       under the sign condition, which some corner satisfies when D·D ≥ 0 (Corollary BC). The
       remaining obstruction is D·D < 0 with every corner failing. Settling it needs a global,
       Theorem-W-type argument in the imaginary regime.
       * *Since then:* Theorem E₂ (§2a) handles the imaginary regime off real type with end
         charts (Gordan's alternative plus connectivity of Trop(W)). Theorem BC₂ (§4b) handles
         two rational characters. ~~The open core for surfaces is now real type (C defined over ℝ
         near a full-dimensional real locus) with an omitted rank-one coincidence and D·D < 0 at
         every coincidence curve, plus degenerate sub-cases.~~ Theorem GC (§4a) then removes the
         D·D < 0 obstruction: some coincidence curve always has a good corner, or is in case (α).
         What is left for surfaces is degenerate sub-cases, (E) failures, singular real points,
         and degenerate real-part contacts. Real type with s = 0 is Corollary GG, via
         Gallinaro's theorem, not Lemma H_e.
       * *Assembled as Theorem PS* (§4c) [P], with its GG cases conditional on Gallinaro's
         Theorem 8.8. In the imaginary regime every smooth real point of C gives a chart (E₂,
         GG, LS₂, GC with LS₂c, BC₂), under non-degeneracy conditions listed in one table. Still open for surfaces: no smooth real point (degenerate real-part
         contacts, or all real points singular), the listed conditions, non-schön W, and density
         at the log-scale and boundary charts.
   * (b) Log-scale charts for boundary varieties of dimension ≥ 2. On a divisorial stratum the
     leading coincidence system is overdetermined by one equation, so an extra scale freedom
     must be found.
   * (c) Non-reduced or non-transverse boundaries (W not schön).
   * (d) A termination statement: rotundity of V forces the iteration to reach a good chart.
   * (e) For non-products: ~~K-adic face charts (FK for non-products)~~ *Theorem FK_V
     (`FACE_KRONECKER.md` §6) [P]: FK at a K-adic weight v′ with Λv′ = 0, unconditional at
     transverse cells (FK_V-cell), and via Gallinaro under (E), (F) (FG_K)*; TRI failures and (CI).
     *For curve fibres* (`CURVE_FIBRES.md`): K-adic Kronecker charts at real directions are done
     (Theorem GKK), and what is left there is the residual case (R) and the failure of (TR).
     *For fibres of dimension e ≥ 2* (§7b): K-adic cell charts (Theorem GKK_e, Corollary EK_e)
     and, for real X, Theorem KC_e: a transverse crossing of ker G with a maximal cell gives
     points with no Kronecker or coincidence condition. This addresses item (5) of A7 (real
     directions where V has no e-dimensional boundary). Left: non-transverse crossings away from
     0, and the failure of Lemma X_e's recession conditions.
2. **Density at degenerate charts.** This includes aligned resonances, for example LS points,
   which need a finer expansion than leading order.
   * **Done for products with a curve** (`combined/DENSITY_CURVE.md`, Theorem PCZ). What was
     needed was not a finer expansion but one ray of lattice points (Lemma RR) together with
     Ax's theorem (Lemma A).
   * Still open: products with dim W ≥ 2 outside the real-part regime, which needs a
     several-variable Lemma RR, and non-products.
   * *Non-products with curve fibres* (`CURVE_FIBRES.md` §§7a, 7e) [P]: density at irrational
     directions (Theorem ZI_KK, Corollary ZC; also for e ≥ 2). At rational directions, density
     holds along any ray satisfying (ND), by a K-adic ray lemma (via o-minimality of
     ℝ_{an,exp}) and Ax's theorem (Corollary RD_K). Open: rays failing (ND) (aligned
     resonances) and E⁺_V points.
3. **Independent verification** of everything marked [P] from this session: BG/BR, C1/C2/AX,
   ZI/ZR/ZI_K/Z_GK, RA/LS/LS′/P⁺. None of it has been checked by anyone else.

Route B still needs B6–B7. Everything else on route A is now either [P] at paper level or
reduced to items 1–2.

*Update (previous):* resonant density is done up to aligned resonances (Theorem ZR). Chart
completeness is settled for products with a curve, up to a doubly degenerate class (Theorem P⁺,
`CHART_COMPLETENESS.md`). The order was then:
1. independent checks: BG/BR, C1/C2/AX, ZI/ZR/Z_GK, RA/LS;
2. **A7 for higher-dimensional W**: the log-scale chart for boundary varieties of dimension ≥ 2,
   and the Newton-polygon iteration for singular contacts, with its termination;
3. density at log-scale charts and for non-products;
4. route B.

*Previous update:* density is done at irrational directions (Theorem ZI, `DENSITY_IRRATIONAL.md`). What is
left of A8 is resonant directions and non-products. The order was then:
1. independent checks of BG/BR, C1/C2/AX and ZI/Z_GK;
2. the resonant case of density, via Ax's theorem (`DENSITY_IRRATIONAL.md` §5, item 1);
3. chart completeness (A7);
4. the non-product K-adic charts, for existence (TRI) and density;
5. route B.

### 7.4 What a counterexample would need

* If quasiminimality fails, then uncountably many free rotund V have exponential points that are
  not Zariski dense (Bays–Kirby). The converse is not known.
* ~~For a product in the real-part regime with dim X ≤ n/2, such a V would need either a
  non-good fan, which Theorem W excludes if Lemma T holds, or a degenerate contact.~~
* *Revised in review, REVIEW.md #A8.* For a product in the real-part regime, such a V would need
  a degenerate contact, or exponential points that are infinite in number but not Zariski dense.
  Theorem W, now [P] in every codimension, excludes a non-good fan. But Theorem G gives
  infinitely many exponential points, not dense ones, and density is proved only when W is a
  curve (A8). The struck-out sentence forgot density.
* *Update after the review.* Theorem Z_m (`DENSITY_EM.md`) gives density wherever Theorem E_m
  applies with X free. So such a product V (with X free) would need one of the following at
  every contact: a degenerate contact, an end that is not regular (W not schön), or a
  non-reduced cone at infinity.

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
| Non-products with curve fibres: K-adic tropical curve of the fibre, Theorem GKK (K-adic Kronecker chart), Corollaries EK (edge chart) and VK (vertex chart), Lemma X (crossing), Theorems KC and E_V, Corollary K_SV, Proposition E⁺_V, Theorem PC_V and the residual case (R) | `combined/CURVE_FIBRES.md` |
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
