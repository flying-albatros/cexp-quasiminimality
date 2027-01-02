# Quasiminimality of ℂ_exp: strategy and status

This file states the goal, the two reductions, the arguments that matter in their simplest form,
and the status of each class of varieties. What is still missing is listed in
[`MISSING.md`](MISSING.md); `README.md` maps the notes, and `INDEX.md` lists every statement.

**Zilber's conjecture is open.** Nothing here proves or refutes it.

| Label | Meaning |
|---|---|
| **[lit]** | Published |
| **[L]** | Machine-checked in Lean 4: no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound` only |
| **[P]** | Written-out paper proof in this project, not checked by an outside expert. One internal referee pass was made over the first version (`REVIEW.md`, cited as "#ID") |
| **[P, Gal]** | [P], using Gallinaro's Theorem 8.8 (EAC for "linear space × variety") |
| **[C]** | Open: a conjecture or a missing step |
| **[N]** | Numerical evidence only |

**In short.**
* **Route A (existence and density).** Settled at paper level: products X × W with W a free
  curve (every n, existence and density); every free rotund V with dim π₂(V) = 1; the
  real-part regime for almost every linear position of X; codimension e = n − dim π₁(V) ≤ 2
  outside explicit residues (milestones M1, M2); the test case n = 4, e = 2 for a generically
  reduced cone (X and W free; [P, Gal]). Open:
  chart completeness in general (a global argument), e ≥ 3, the residues, some density cases,
  and independent verification.
* **Route B (no escape).** WACP_N holds for two unknowns [P] and is false for every N ≥ 6 [P], so
  Wilkie's criterion cannot be applied as it stands. A weaker criterion remains (§8).

## 1. The goal and the two reductions

> **Zilber's quasiminimality conjecture.** Every subset of ℂ definable with parameters in
> ℂ_exp = (ℂ; +, ·, exp) is countable or co-countable.

**Route A: existence (Bays–Kirby, ANT 2018). [lit]**
* **Thm 1.5.** Quasiminimality follows from **exponential-algebraic closedness (EAC)**: every
  free rotund irreducible V ⊆ ℂⁿ × (ℂ^×)ⁿ of dimension n has Zariski-dense exponential points
  y, meaning points with (y, e^y) ∈ V.
* **Thm 11.6.** It is enough to have this for components of fibres V_α of K-definable families,
  for one countable ecl-closed field K, at parameters α generic over K.
* **Thm 11.9.** It is also enough to have it for all but countably many V.
* **Known [lit]:** n = 1; dim π₁(V) = n (Brownawell–Masser; density: Aslanyan–Kirby–Mantova,
  IMRN 2023, Thm 5.1); dim π₁(V) = 1 without vertical projections (Mantova–Masser); V = L × W
  with L linear (Gallinaro, Selecta Math. 2023, Thm 8.8, which needs only additive freeness and
  rotundity); all of n = 2. Here π₁ is the projection to ℂⁿ.
* New classes here, to be confirmed as new by an expert: hypersurface × free curve for n ≥ 3
  (Theorems PC, PCZ), quadrics and cubics times curves as special cases.

**Route B: no escape (Wilkie, Model Theory 3, 2024). [lit]** Quasiminimality follows from
**WACP_N for every N**: if λ: [0, 1] → ℂⁿ is a generic segment and w: [0, r) → ℂ^N (r ≤ 1) a
continuous branch of non-singular solutions of an exponential-polynomial system f(λ(t), w) = 0
of N equations, then w(t) does not tend to ∞ as t → r. Wilkie proved N = 1. "Generic" is over a
countable real-closed field K that Wilkie fixes once; for arbitrary parameters WACP is needed
over a K containing them (#F1). **WACP_N is false for every N ≥ 6 and every K** (Theorem NW of
`proof_side/WACP_FAILS.md` [P]). This does not refute quasiminimality; what survives is in §8.

Both routes are governed by the same asymptotics: solutions leave compact sets only through the
ends of the varieties involved, where initial (tropical) systems take over.

## 2. Notation

* V ⊆ ℂⁿ × (ℂ^×)ⁿ, X := closure of π₁(V), k := dim X, e := n − k. A *product* is V = X × W with
  W ⊆ (ℂ^×)ⁿ of dimension n − k.
* C_X ⊆ ℂⁿ is the asymptotic cone of X, of dimension k; for X = {Φ = x} it is Z(Φ_top).
* Trop(W) ⊆ ℝⁿ is the tropical fan of W ("fan" means a balanced rational fan with positive
  weights). An *end* of W is a maximal cone σ of a unimodular fan structure on Trop(W); it is
  *regular* if the closure of W in the toric variety is smooth and transverse to O_σ somewhere
  on it (always so for schön W).
* A fan Σ of codimension k is **good** if Re(C) ∩ Σ ≠ {0} for every complex algebraic cone C of
  pure dimension k without real points (C ∩ ℝⁿ = {0}).

## 3. The organising dichotomy

Let y_j be exponential points of V with |y_j| → ∞; every limit ζ of y_j/|y_j| lies in C_X.
* **Imaginary regime, C_X ∩ iℝⁿ ≠ {0}.** X has real directions at infinity. Exponential points
  are found near y ≈ 2πiKξ₀ with e^y in a compact part of the fibre, by **Kronecker density** of
  the lattice sheets (§5).
* **Real-part regime, C_X ∩ iℝⁿ = {0}.** |Re y_j| ≍ |y_j|, so e^{y_j} runs to the boundary of
  the fibre; for products Re ζ ∈ Trop(W). Points come from the **End–Rouché** mechanism (§4).

The regimes can be taken one component of C_X at a time (Corollary W′, §4.4). Route A then
needs: the mechanism in each regime; a non-degenerate starting chart (chart completeness);
Zariski density; and the transfer to generic fibres (§6).

## 4. Route A, real-part regime

### 4.1 The existence engine: End–Rouché [P]

> **Theorem E (End–Rouché, products).** Let W be irreducible of dimension m, with a regular end
> along σ = cone(v₁, …, v_m), and write v·ω := Σ ω_i v_i. Let X = {Φ₁ = x₁, …, Φ_m = x_m} ⊆ ℂⁿ.
> Suppose that for some θ ∈ ℝⁿ the system Φ_top(v·ω + 2πiθ) = 0, ω ∈ ℂ^m, has an **isolated**
> root ω₀ with Re ω₀ in the open negative orthant, or the open positive one. Then X × W has
> infinitely many exponential points, for every x.

*Proof.* Near the end, transversality makes the closure of W a graph τ = g(u) in adapted toric
coordinates, so exp⁻¹(W) contains y(w, k) = v·w + E·log g(e^w) + 2πik. Take Re ω₀ < 0 (the
system is homogeneous), put w = Kω, k = round(Kθ). Then K^{−d_j}(Φ_j(y) − x_j) =
Φ_{j,top}(v·ω + 2πiθ) + O(1/K), and multivariable Rouché gives roots ω_K → ω₀. ∎

For general V the same proof runs with a leading system that couples Φ_top with the initial
forms of the fibre equations (Theorems GER, E_m, `combined/END_ROUCHE_GENERAL.md`); with K-adic
boundary coordinates when the fibre coefficients have different degrees (Theorem KGER,
`combined/FIBRE_FAN.md`). Schön is not needed: a log resolution has regular ends at the cones of
its boundary complex, which cover Trop(W) (Lemma NS).

### 4.2 Where the points must be: Lemma O [P]

> **Lemma O.** Let C_X ∩ iℝⁿ = {0}. If exponential points y_j of X × W tend to ∞, the limit
> directions of Re y_j lie in Re(C_X) ∩ Trop(W). Hence if Re(C_X) ∩ Trop(W) = {0}, X × W has
> only finitely many exponential points.

So for products in this regime, infinitely many exponential points ⟺ Re(C_X) meets Trop(W),
the direction ⟸ needing a non-degenerate contact. This leads to:

> **Conjecture RI.** Let C be a k-dimensional complex cone without real points, and W
> irreducible of dimension n − k, in no coset of a proper subtorus. *Weak form:*
> Re(C) ∩ Trop(W) ≠ {0}. *Strong form:* Re(C) meets the relative interior of a maximal cone.

### 4.3 From contact to exponential points [P]

> **Lemma W⇒I.** Let Σ be good of codimension k, and C as above. For almost every A ∈ GL_n(ℝ),
> AC has an isolated contact with Σ: a point ζ with Re ζ in the relative interior of a maximal
> cone σ, isolated in AC ∩ (ζ + span_ℂ σ).

> **Theorem G (generic EAC for products).** Let W be free with Trop(W) good, and let
> Φ = (Φ₁, …, Φ_{n−k}) with Z(Φ_top) of pure dimension k and without real points. For almost
> every A ∈ GL_n(ℝ) and every x, {y : Φ(A⁻¹y) = x} × W has infinitely many exponential points.

With density (**Corollary G_Z**, `combined/DENSITY_EM.md`): if also Z(Φ_top) is generically
reduced, then for a.e. A and every x with {Φ(A⁻¹y) = x} irreducible and free, the exponential
points are Zariski dense (Theorem Z_m: an algebraic function exponentially small at the lattice
points of a cone vanishes; ties are removed by frequency separation and the functional
Lindemann–Weierstrass theorem, leaving a rational affine relation that freeness excludes).

### 4.4 Weak RI for every fan [P]

> **Theorem W.** Let 1 ≤ k ≤ n − 1. Every fan F ⊆ ℝⁿ of codimension k is good.

* k = 1 is elementary; k = 2, n ≥ 4 also by Theorem A (Hopf fibres and linking,
  `combined/RI_DIM2.md`); k = n − 1 by Theorem RB; 3 ≤ k ≤ n − 2 by the sweep
  (`combined/GOOD_FANS.md` §5).
* *The sweep.* Pull back a good fan of codimension k − 1 along a generic projection (the
  cylinder lemma), build a positive closed current S on the contact set (Proposition C), and
  split it into sheet currents with sheet functions u_σ = |s_σ∘Re|. **Lemma T** computes
  S ∧ dd^c(φ∘Re) as the tropical divisor of φ lifted to AC; exceptional sets carry no mass. So
  μ := Σ dd^c(u_σS_σ) ≥ 0 is carried by Re⁻¹(F), and if Re(AC) ∩ F = {0} the maximum principle
  (Lemma J) gives S = 0, a contradiction.
* Lemma T and the sweep were repaired in review (#A1–#A3) and need an outside check.

> **Corollary W′ (components without real points).** Theorem W applies to each component C′ of
> C_X with C′ ∩ ℝⁿ = {0}, even if other components have real points. So everything proved in the
> real-part regime (Theorems G, E_m, KGER, FK, FK_V, Corollary FG, density) applies at such a
> component.

For n = 4, e = 2 the analogue for components with real points is Theorem H and its corollaries
(`combined/PRODUCTS_SURFACE.md` §2i): the contacts at non-real points must carry a 1-cycle in the
circle bundle of the component, and the real points contribute boundary loops.

### 4.5 Real-part regime: status

* **Products.** Existence for almost every linear position (Theorem G), with density
  (Corollary G_Z). For every position: degenerate contacts on lower faces reduce to a
  Kronecker problem on the boundary variety (Theorem FK, `combined/FACE_KRONECKER.md`), which is
  EAC for ker Λ × Γ_τ (Corollary FG [P, Gal]); without Gallinaro on walls (Corollary FK1) and
  for co-compact rational contact sets (Corollary FK2). Left: non-rotund boundary data,
  rational coincidences, non-isolated contacts (part of chart completeness).
* **Non-products.** Theorem G_V (`combined/FIBRE_FAN.md`) for a.e. linear position, under (CI)
  and the regularity condition (TRI); curve fibres in both regimes in `combined/CURVE_FIBRES.md`.
  Open: Lemma O for the fibre fan (necessity), and density in degenerate cases.

## 5. Route A, imaginary regime: Kronecker [P]

Take X = {Φ = x} of degree d ≥ 2 and W a free curve, ξ₀ a smooth real zero of Φ_d,
ℓ := ∇Φ_d(ξ₀), c := Φ_{d−1}(ξ₀), H the closure of ℓ·ℤⁿ, h := ℓ·log s on the universal cover of
W. On the far sheets y = 2πip + log s with p near Kξ₀ the equation becomes h + c + 2πiℓ·p =
O(1/K).

> **Theorem K.** If h takes a value in −c − 2πiH, then {Φ = x} × W has exponential points with
> y/K → 2πiξ₀, for every x and every large K.

* Dense case (ℓ·ℤⁿ not discrete): always applies. Rational case (ℓ = μq): applies iff s^q takes
  the value e^{−c/μ} on W.
* **General V (Theorem GK, `combined/GENERAL_V.md`).** Near 2πiKξ₀, V looks like the tangent data
  of X at infinity times the limit fibre T₁(ξ₀). The condition on T₁(ξ₀) is EAC for
  ker L × T₁(ξ₀) (Corollary GG [P, Gal], `combined/BOUNDARY_EAC.md`): it holds under (E)
  (L∘dlog étale somewhere) and (F) (no rational vector in the row space), and otherwise up to
  one coincidence condition (Proposition BR). With one rational vector (s = 1) and surfaces,
  Gallinaro's theorem is not needed (Remark GG₁).
* Omitted coincidence values push the points to the boundary, where log-scale charts take over:
  LS, LS⁺, LS_S for curves (`combined/CHART_COMPLETENESS.md`, `combined/PRODUCTS_CURVE.md`),
  LS₂, LS₂c, BC₂ and their relatives for surfaces (`combined/PRODUCTS_SURFACE.md` §§3–4).
* Singular real directions use Newton polygons: E⁺, K_S, LS_S (curves); E⁺₂, KS₂, E⁺⁺₂ (surfaces).

## 6. Density and transfer

* **Density [P].** At every non-degenerate chart for which existence is proved: Theorem Z_m at
  ends; Theorem ZI at directions with ℚ-linearly independent imaginary part; Theorem Z_GK at
  rational real directions of real type; Theorem ZR at resonant directions under an
  Ax–Schanuel criterion; ZI_K, ZI_KK for K-adic charts; PCZ for products with a curve; the
  boundary-chart propositions of `combined/PRODUCTS_SURFACE.md` §4d. The common mechanism: the
  points are exponentially close to an algebraic or definable family, so a polynomial vanishing
  on them vanishes on the family, and Ax's theorem makes the family Zariski dense.
* **Transfer to Bays–Kirby [P].** At a K-generic parameter every Zariski-open condition holds as
  soon as it holds on the generic fibre (regular ends, isolated roots, non-vanishing
  conditions). Real sign conditions do not transfer in general, but in the real-part regime
  C_X = −C_X makes them free. So what is left is the families in which a condition fails
  identically: the residues of `MISSING.md` §§2–3.

## 7. Status and next steps

### 7.0 Status by class

| Class | Real-part regime | Imaginary regime | Density |
|---|---|---|---|
| e = 0 (π₁ dominant) | [lit] | [lit] | [lit] |
| X × W, W a free curve | [P] Theorem E at a puncture | [P] Theorem PC | [P] Theorem PCZ |
| Non-products, curve fibres (e = 1) | [P] Theorem M1 outside (N0)–(N6) | [P] Theorem M1 outside (N0)–(N6) | [P] same |
| X × W, W a surface (e = 2) | [P] Theorem M2_P outside its residue; a.e. position by Theorem G | [P] Theorem M2_P outside its residue; n = 4 settled [P, Gal] for X and W free and C generically reduced (Theorem N4, with the linkage of `combined/NONCI_N4.md` when X is not a complete intersection and the snc charts of `combined/NONSCHON_N4.md`, `combined/SNC_REAL.md` when W is not schön); for C not generically reduced, X a free complete intersection and W schön, an explicit residue (Theorem N4MR of `combined/MULT_GLOBAL.md`); `MISSING.md` §2.4; for X a complete intersection, C generically reduced and W schön, n = 5 is settled [P] (Corollary STQ₅ of `combined/STRUCTURE_QUOTIENT.md`), and for n ≥ 6 only the cylinder configurations of Theorem STQ there are left (`MISSING.md` §2.3) | [P] at non-degenerate charts; n = 4 [P, Gal] for X a complete intersection, W schön and C generically reduced, except cylindrical W outside Propositions Z_CYL, Z_CYL′ and planar-walled components (Theorem N4_Z of `combined/DENSITY_N4.md`; `MISSING.md` §2.4) |
| Non-products, surface fibres | [P] Theorem M2_V outside its residue | [P] Theorem M2_V outside its residue | [P] at non-degenerate charts; a.e. position (Corollary Mg_V) |
| e ≥ 3 | [P] a.e. position (Theorems G, G_V) | [P, Gal] smooth real points with (E) | [P] a.e. position (Corollary Mg_V) |

### 7.1 Route A: the steps

| # | Step | Status |
|---|---|---|
| A1 | Lemma T and the sweep (Theorem W) | [P]; repaired in review (#A1–#A2); needs a specialist check of `GOOD_FANS.md` §§5b–5c |
| A2 | The engine: GER, E_m, Lemma W⇒I, Proposition C | [P]; checked in review |
| A3 | Theorem W for n/2 < k ≤ n − 2 | [P] (#A3), with Theorems RB and MA |
| A4 | Degenerate contact, real-part regime | [P] as a mechanism (Theorem FK, Corollary FG [Gal]); leftovers belong to A7 |
| A5 | Non-products, real-part regime | [P] Theorems KGER, G_V, E_V under (CI), (TRI); Lemma O for the fibre fan open |
| A6 | The Kronecker problem at real directions | [P] as a mechanism (Theorem BG [Gal], Proposition BR, Proposition C2); leftovers belong to A7 |
| A7 | **Chart completeness**: every free rotund V at a K-generic parameter has a good chart | **[C], the core.** [P] for products with a curve, for e ≤ 1 and e = 2 outside residues. Must be global (empty components exist: Lemma D2₀, Example HD) |
| A8 | Density | [P] at non-degenerate charts (§6); leftovers in `MISSING.md` §3 |
| A9 | Assembly | [lit] Bays–Kirby Thm 11.6, given A7 and A8 at K-generic parameters |

### 7.2 Route B: the steps

| # | Step | Status |
|---|---|---|
| B1 | Property 1 (`proof_side/N2_WACP.md` Steps 1–3) | [P], checked in review (#B1) |
| B2 | Lemma G (`proof_side/LEMMA_G.md`) | [P], checked structurally (#B5); a specialist's check of §4 advisable |
| B3 | Cancellation analysis of the Speed Lemma (`proof_side/BADPOINT.md` §3) | [P] (#B2, #B3; β = 1 in `LOCKING.md`) |
| B4 | Wilkie's valuation picture | a consistency question, not a gap (#B4) |
| B5 | The J-trick: WACP_N in Wilkie's form follows from WACP_N, for every N | [P] (Proposition JT, `proof_side/N2_WACP.md` §5) |
| B6 | WACP_N for N ≥ 6 | **false** [P] (Theorem NW, `proof_side/WACP_FAILS.md`); N = 3, 4, 5 [C] |
| B7 | Linear speed, the Cluster Speed Hypothesis and QWACP(N, 0) for N ≥ 3 | **false** [P] (Theorem SP there); the asymptotic charts exist for every N (Lemma GN) |
| B8 | Reduction Lemma, staged case (`combined/BRIDGE.md` §4) | [C], only on the direct Bridge route |
| B9 | Assembly | not available from WACP_N, by B6; [P] from no escape in almost every direction (Proposition RW), which is [C] (Question WG) |

### 7.3 Milestones

* **M1 (e ≤ 1), done [P]:** Theorem M1 (`combined/ASSEMBLY_E1.md`), residue (N0)–(N6) there.
* **M2 (e = 2), done [P]:** Theorems M2_P, M2_V (`combined/ASSEMBLY_E2.md`), residues §§3, 4.2
  there; density for a.e. linear position (Corollaries M2g, M2g_ℝ, Mg_V).
* **Step 1, the global step for e = 2, first test n = 4 (done for generically reduced C).** Show
  that a free rotund X × W with n = 4 cannot be bad at every component of C. The tools
  are the circle-bundle argument (Lemma H, Theorem H and Corollaries H′, H₂–H₆, Lemmas RH, RL,
  LIN; `combined/PRODUCTS_SURFACE.md` §2i), the far field at a real point (Propositions HQ₂,
  HQ₄ and Theorem HR of `combined/GLOBAL_N4.md`: a non-real component in no real hyperplane is
  good; the note also assesses counting, Gallinaro's method and deformation as global routes,
  and has the Hermitian form of Proposition HF and Theorem HQ), Lemma FP, the degree of the
  coincidence character on rigid planes (Theorem KD, Proposition KD₂, Corollary KD₄) and the
  real-type rows (Corollaries RT, RP, RP₂, RP₀, Lemma FC, Proposition BC₂ᵢ). They give Theorem
  N4 of `combined/GLOBAL_N4.md` [P, Gal]: for X and W free and C generically reduced, X × W has
  infinitely many exponential points (for X not a complete intersection through the generic
  linkage of `combined/NONCI_N4.md`, for W not schön through the snc charts of
  `combined/NONSCHON_N4.md` and `combined/SNC_REAL.md`). Left for n = 4: C not generically
  reduced, where Theorem N4MR of `combined/MULT_GLOBAL.md` leaves an explicit residue
  (`MISSING.md` §2.4). For n ≥ 5 the n = 4 global tools do not transfer; `combined/GLOBAL_N5.md`
  (Lemma FPₙ, Theorem SR, Proposition D2_A, Lemma E₂ᶠ, Corollaries RTₙ, RPₙ, Theorem Nₙ) and
  `combined/POSITIVE_MASS.md` (Theorems PM, NMP) and `combined/STRUCTURE_QUOTIENT.md` (Theorems RC,
  STR) and `combined/PRODUCT_MASS.md` (Theorem NEX) reduce the step to one-direction cylinder
  configurations C = π⁻¹(D). The quotient theorems QA and QB of `combined/STRUCTURE_QUOTIENT.md`
  give points for these configurations, except when π(X) is dense and dim R ≥ 3, where Theorems WW,
  RWD and RWH of `combined/WEIGHTED_WALLS.md`, Theorem PHX of `combined/FIXED_BASE.md`, Theorem TLQ
  of `combined/REAL_ZEROS.md` and Theorems FHM and ISL of `combined/INTERMEDIATE_SCALES.md` leave
  two special cases (Question QW). So this class is done for n = 5 (Corollary STQ₅).
* **Steps 2–3: one reduction lemma for the rigid items** (constant leading data force, by Ax's
  theorem, a rational subspace along which W is fibred or flat; Lemmas EF, D2, D2₀, HD) and a
  **K-adic Newton polygon in two variables** for the higher-order items.
* **M3 (e ≥ 3):** the global step in general, and omitted coincidences in codimension ≥ 3.
* **In parallel: verification** in the order of `MISSING.md` §5.
* **Route B**: only Question WG (§8), if route A stalls.

### 7.4 What a counterexample would need

If quasiminimality fails, uncountably many free rotund V have exponential points that are not
Zariski dense (Bays–Kirby). By the results above such a V, at a K-generic parameter, would have
to be degenerate at every direction and contact at infinity: not a product with a free curve
(Theorems PC, PCZ); for e ≤ 1 a non-product with every component of C_X in the residue of
Theorem M1; for e = 2 with every component of C_X bad in the sense of Theorems M2_P or M2_V. One bad
component is not enough, since some bad components are empty while V has many points elsewhere
(Lemma D2₀, Example HD). For n = 4 the possible bad components are listed in `MISSING.md` §2.4; for
a generically reduced cone they cannot make up C (Theorem N4 of `combined/GLOBAL_N4.md`). For n = 5
a product with X a complete intersection, C generically reduced and W schön is excluded too
(Corollary STQ₅ of `combined/STRUCTURE_QUOTIENT.md`).

## 8. Route B: no escape (WACP)

* **Bridge [L core, P]** (`combined/BRIDGE.md`, `lean/Combined/`). If WACP holds for f, then
  {x : ∃w (f(x, w) = 0 ∧ det ∂_w f ≠ 0 ∧ Q ≠ 0)} is empty or co-countable. So WACP_{c+1} gives the
  conjecture for every {x : ∃y ψ(x, y)} with ψ quantifier-free of exponential complexity c.
  Several quantified variables need the Reduction Lemma [C].
* **N = 1** [lit; short new proof, P]: the speed x′/x stays bounded along the path.
* **N = 2 [P]** (`proof_side/`, each step checked once in review, #B1–#B5):
  1. *Property 1:* every non-zero integer combination of the escaping coordinates tends to ∞
     (Abhyankar's inequality at a point of an ultrapower; Wilkie's dichotomy lemma, his N = 1
     theorem and weak Schanuel).
  2. *Speed Lemma:* along a branch F := A − log B is locally constant and the speed is
     x′/x = −F_t/𝔡F. Lemma G (toroidal monomialisation at x = ∞) makes the leading terms
     monomial in x and e^x except near finitely many walls; the leading term of 𝔡F survives
     except in three configurations, each excluded. So |x′/x| ≤ C away from excluded points.
  3. *Confinement and Assembly [L]:* each visit near an excluded point changes log|x| by
     O(δ/|x|) and costs time ≥ δ/(C|x|), so log|x| stays bounded.
* **N ≥ 3** (`proof_side/WACP_FAILS.md`).
  * *Speed.* For N ≥ 3 the speed x′/x is unbounded: two coordinates pinned at lattice points can
    nearly satisfy an algebraic relation at some time, with no lower bound on the error (Theorem SP
    [P]).
  * *Escape.* For N ≥ 6 a cyclic system of three such mechanisms has a branch that escapes along a
    generic segment (Theorem NW [P]). So the Analytic Continuation Property fails for every K
    (Corollary NW1), and already with one parameter for some K (Corollary NW2).
  * *What survives.* The back-and-forth may choose the direction of each new coordinate. So it is
    enough that no branch escapes in almost every direction (Proposition RW [P], Question WG [C]).

## 9. What does not work

* **Pure valuation counting** cannot finish WACP₂: a "staircase" path satisfies every counting
  constraint. Speeds, which use the equations, are needed.
* **WACP_N for every N**, by any method: it is false for N ≥ 6 (Theorem NW). In particular induction
  on N, tropical tracking at bounded speed and potentials close to log‖w‖ cannot work.
* **Convex sweeps** cannot prove RI for matroid fans (`combined/GOOD_FANS.md` Remark S); hence
  Lemma T handles non-convex sheet functions.
* **Topology alone** cannot prove RI: a closed symmetric cone can meet every plane and miss a fan.
* **Coarse numerics** of Re(C) give false negatives, because Re(C) has thin fins.
* **Counterexample constructions to EAC** (`disproof_side/`) all failed at an end: next-order
  terms, or Kronecker density, produced the missing solutions.
* **WACP₂ through Wilkie's theorems** yields no fragment, because his back-and-forth needs every
  N; through the Bridge it does.
* **Local charts alone** cannot finish chart completeness: some degenerate components carry no
  exponential points (Lemma D2₀, Example HD). And at a point of a non-real component with first
  non-real order k = 2, the boundary loop of Lemma H winds around the edges on a half circle, so
  the relation of Lemma H has non-zero terms there (Corollary H₅⁺).

## Appendix: fragments of the conjecture already proved

| Definable sets in one variable x | Status |
|---|---|
| Quantifier-free | [L] |
| ∀ȳ (t₁ = t₂) | [L] |
| ∃ȳ (t = 0) (Boxall) | [L], with the Henson–Rubel theorem as a hypothesis |
| ∃y (F₁ = ⋯ = F_k = 0), any terms (Theorem B: Ax + Boxall) | [P] (#F3) |
| ∃y ψ, ψ quantifier-free, each disjunct with a polynomial or exponential-polynomial "anchor" (Theorem N) | [L] core, [P] |
| ∃y ψ, ψ quantifier-free of exponential complexity ≤ 1 | [P], via the Bridge and WACP₂ |

The Lean code also proves that ℂ_exp is not minimal, and that the conjecture would be refuted if
any of these were definable: ℝ, a half-plane, a disc, conjugation, a branch of log, or an
injection ℂ² → ℂ.

Names that clash between notes: "Lemma T" means `GOOD_FANS.md` §5b, not `RI_DIM2.md`; "Theorem P"
means `KRONECKER.md`, not `RI_NONCI.md`; "Theorem B" means `disproof_side/ATTEMPTS.md`, not
`RI_DIM2.md`; "Lemma H" in `PRODUCTS_SURFACE.md` §2i is not "Lemma H" of `KRONECKER.md`; "Lemma S"
and "Lemma J" occur in both `CHART_COMPLETENESS.md`/`RI_DIM2.md` and `RI_HIGHER.md`/`RI_NONCI.md`,
and are cited with their file. `INDEX.md` lists every name with its file.
