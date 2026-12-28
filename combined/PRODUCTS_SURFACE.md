# Products with a surface: what the charts give, and log-scale charts at a boundary curve, its corners, and for two rational characters

**Status.**
* **Surfaces are not settled.** This note is the first step past curves (`PRODUCTS_CURVE.md`).
  Its scope is V = X × W with W ⊆ (ℂ^×)ⁿ a free surface and X ⊆ ℂⁿ irreducible of dimension
  n − 2.
* **What it contains.**
  * **Lemmas CYL and EF [P], new (§1).** A T_R-invariant W reduces X × W to a product in
    dimension n − r. (E) fails exactly when W is fibred by curves in cosets of T_R with
    R ⊆ ker L rational, by Ax's theorem. When dim R = 1, W is T_R-invariant, so (E)-failure
    reduces to a curve product, which Theorem PC settles.
  * **Theorem E₂ [P], new (§2a).** At a smooth real point ξ₀ of C, pushing the direction off ξ₀
    turns the imaginary regime into an end chart. Theorem E_m applies at a maximal cone σ as soon
    as no non-zero real vector of the row space of L(ξ₀) is ≥ 0 on σ.
    * If the row space contains no real vector, every admissible σ works (this needs n ≥ 5, by
      Euler).
    * If it contains one real line ℝr, the sign condition (r·v₁)(r·v₂) < 0 is needed. Freeness of
      W and connectivity of Trop(W) in codimension one provide such a σ whenever r vanishes on no
      ray.
    * So the Kronecker and log-scale charts below are needed only in **real type**, where C is
      defined over ℝ near a full-dimensional real locus, and in a rank-one case where every sign
      change of r passes through rays in r^⊥.
    * *Since then:* **Lemma E₂ρ [P]** treats a ray where r vanishes, for n = 4. A second-order
      invariant q(v₀) of C at ξ₀ decides which of the two cones next to the ray gets E_m
      contacts, and by balancing one of them does when q(v₀) ≠ 0. It holds for rational r too.
      So for n = 4 an omitted rank-one coincidence off real type needs the log-scale charts only
      under a degeneracy (q-deg). `num/e2rho_check.py` checks it.
    * *Since then:* **Lemma E₂X [P]**. When r vanishes on no ray, the cones with the sign
      condition do not all have the same crossing line, so for n = 4 one of them is invertible.
      So for n = 4 a real point off real type gives no E_m chart only if r vanishes on a ray and
      (q-deg) holds.
    * *Since then:* **Lemma E₂τ⁺ [P]** (§2a): when ν_I = 0, the first order k at which the
      curve and its conjugate differ takes over, with Re ω ≍ α^kν_k, one-sided for even k and
      two-sided for odd k. `num/e2tauplus_check.py` checks k = 3 and k = 4. Lemma E₂τ′: if ν_k
      lies on the image of a ray, the next order μ gives contacts at every cone at that ray,
      unless μ lies on the same line (`num/e2tauray_check.py`).
    * *Since then:* **Lemma E₂τ [P]**. Lemma E₂ claimed Re ω ≡ 0 to all orders whenever
      dim R = 2, but that needs C real near ξ₀ (corrected). At an isolated real point where a
      non-real component is tangent to its conjugate, the second order puts Re ω on the ray of the
      imaginary part ν_I of the second fundamental form, and a degree argument finds a cone. So
      for n = 4 every smooth real point of a component that is not real near it gives E_m charts,
      up to second-order degeneracies. `num/e2tau_check.py` checks it.
    * *Since then:* **Lemma E₂β [P]** (§2b) applies these lemmas branch by branch at real points
      singular on their component. At a singular branch the first order goes through, since the
      dilations are m sheets C¹-close to the tangent plane; so for n = 4 Lemma TC needs no
      reducedness. `num/e2beta_check.py` checks it at an A₂ cusp.
    * *Since then:* **Lemma W₄ [P]** (§2f), in the real-part regime: a contact on a ray is pushed
      into a neighbouring maximal cone, at first order or, at a fold of the real-part map, at
      second order, as in Lemma E₂ρ. Corollary W₄′: a component without real points is bad only
      if Trop(W) meets Re(C′) only on rays, at degenerate fold points, apart from non-isolated
      cases. `num/w4_check.py`.
    * *Since then:* **Lemma E₂κ [P]** (§2b): a singular branch with a real tangent line is decided
      by its first Puiseux term off the tangent plane, read with the 2m-th roots of unity. This
      applies to real branches too. So a real component with an ordinary real cusp gets E_m
      charts there, without Gallinaro's theorem. `num/e2kappa_check.py` checks a real cusp.
    * *Since then:* **Lemma E₂κ⁺ [P]** (§2b): real coefficients at exponents divisible by m are
      silent, and the first non-silent exponent j* decides; for m ≥ 2 it always exists. So every
      real singular branch of multiplicity ≥ 2 gives E_m charts, up to ray-image degeneracies.
      `num/e2kappaplus_check.py` checks a real rhamphoid cusp.
    * *Since then:* **Corollary W₅ and Lemma E₂χ [P]** (§2g). The charts of §2f are local, so
      they apply at the non-real contacts of real components too. And where a real tangent plane
      T_ξC′_ℝ crosses the relative interior of a maximal cone transversally, a real component has
      such contacts, near iξ. So for n = 4 the Kronecker and log-scale charts are needed in real
      type only at real components with no such crossing and no non-degenerate non-real
      contact. `num/e2chi_check.py` checks it on a real quartic cone.
    * *Since then:* **Lemma W₆, Corollary W₆′ and Proposition W₆ [P]** (§2h). At a fold the image
      of Re contains the closed half-space of its tangent hyperplane (from Lemma F of
      `RI_DIM2.md`), and at a cusp or a generic real tangent plane it is a neighbourhood. So a
      ray contact of a component without real points pushes contacts into a neighbouring cone
      unless it is singular, of corank one with κ = 0 and no cubic term, or has a real tangent
      plane with a real second fundamental form. Proposition W₆, a variant of Theorem A, adds
      that one touching ray is not removable. `num/w6_check.py` checks the local images.
    * *Since then:* **Lemma W₈ [P]** (§2h): a ray contact of corank one that Lemma W₆ cannot push
      into a cone is a wall contact, and Corollary FK1 of `FACE_KRONECKER.md` gives exponential
      points, without Gallinaro, unless the star of the ray lies in R(ζ)^⊥ or R(ζ) is rational
      with an omitted value. With it, the ruling case of Corollary W₆′ reduces to degenerate
      ray contacts, and the real hyperplane case to a rational hyperplane with omitted values.
      `num/w8_check.py` checks a product with no E_m contact at all.
      Corollary W₈′: the real projected half-branches that Lemma E₂π leaves are walls too, so at
      the cones at a ray only flat stars and a component in the real hyperplane H_ρ ⊗ ℂ are
      left. `num/e2piwall_check.py`.
      Theorem LS_W: where the boundary row is rational and χ omits the coincidence value on the
      boundary curve, the value is attained at a corner over a cone in q^⊥, and a log-scale
      chart there, as in Theorem LS for curves, gives the points under a next-order condition
      (ν_W). So Lemma W₈(ii) and the rank-one rational wall residue of Corollary FK1 are gone
      for n = 4 under (ν_W). `num/lsw_check.py`. Theorem LS_W⁺: for free X, (ν_W) can be
      dropped at a contact off the rulings in span_ℂ σ, since an identity at every order puts X
      in a rational hyperplane, as in Lemma NC.
    * *Since then:* **Lemma E₂π [P]** (§2b): at a zero ray of Lemma E₂ρ, and at a ray whose
      image carries the leading direction of Lemma E₂τ⁺ or E₂κ⁺, the coordinate transverse to
      the ray is the first non-real coefficient of the branch projected from that ray, and by
      balancing a cone at the ray gets contacts. This decides every order, at smooth and
      singular branches. What is left there: the projected branch real, which for a non-real C′
      puts ℙ(C′) and ℙ(C̄′) on one cone with vertex on the ray, or a flat star.
      `num/e2pi_check.py`.
      Lemma E₂π′: at a flat star the vanishing of the n-coordinate fixes the coordinate along the
      other ray, β ≍ u^{j₀−j_b+m}, and balancing on the p-coordinates of the neighbours gives a
      cone, unless the star lies in span(ξ₀, v_ρ). `num/e2piflat_check.py`.
    * *Since then:* **Lemma H, Theorem H and Corollaries H₀, H′, H₂, H₃, H₄ [P]** (§2i): the
      torsion argument of Proposition W₆, run in the circle bundle minus the contact set, with
      the real points of C′ as boundary loops. If the contacts at non-real points carry no
      1-cycle, the fibre class stays torsion there, which the linking with the tropical cycle
      forbids. So for n = 4 a generically reduced component that is not real gives exponential
      points, without Gallinaro, unless it lies in a real hyperplane or a real point has
      ±ξ ∈ Trop(W). Even then, it is good if some maximal cone is transverse to a tangent limit
      plane at some real point (Corollary H₂: the planes P_z reach such a plane with both
      orientations, against the linearity of the linking pairing; at a non-real tangent plane
      only ±ξ ∈ Trop(W) prevents this). A real component whose real locus does not divide its
      normalisation is good unless it lies in a real hyperplane (Corollary H₃: conjugation
      reverses the great circles), and a dividing one with small even real branches too
      (Corollary H₄). Corollary H₀ gives contacts under the same conditions. `num/hrel_check.py`.
    * *Since then:* **Lemma RH and Corollary H′ [P]** (§2i): in a real hyperplane H, projecting
      from a real direction v gives an arc of contacts over v, unless C′ is a plane through v or
      C′ is real and hyperbolic with respect to v (then dividing). So the real hyperplane case is
      good, for free X, unless every relevant direction of Trop(W) ∩ H is of that kind. In
      particular **type (N) is closed for free X**, and so are real non-dividing components.
      `num/rh_check.py`.
    * *Since then:* **Corollaries RT and RP, Lemma TC [P]** (§2i): a real component with a real
      arc is good unless it is a rational plane, with Gallinaro's theorem only when it lies in no
      rational hyperplane. For an irrational plane in a rational hyperplane, a coincidence fibre
      made of cosets of T_{v₀}, v₀ ∈ Q, ends on a coincidence curve over ±v₀ in case (α) of
      Theorem LS₂ (Lemma TC). `num/tc_check.py`. **Corollary RP₂ [P]:** a rational plane whose
      coincidence value moves is good too (Ax's theorem, or a coincidence curve of a character
      χ^m in case (α)), so only the rigid rational planes are left. `num/rp2_check.py`.
  * Proposition RS: when X × W is rotund. Unlike for curves, rotundity is not automatic.
  * Theorem PS₀ [P, by citation]: an inventory of what the existing charts give for surfaces.
  * Lemma B [P]: an omitted rank-one coincidence value is the value of the character on a whole
    boundary curve of W.
  * **Theorem LS₂ [P], new:** the log-scale chart at that boundary curve.
    * Case (α): the boundary datum L₂′·v_ρ vanishes.
    * Case (β): it does not, and the lattice G is cocompact. The lattice sheets must then drift
      like log K to absorb the logarithmic term. This mechanism has no analogue for curves.
* **Numerics.** `num/ls2_check.py` checks case (β) for n = 4 and K = 10³ … 10³⁰. The sheet grows
  like log K, u → 0 at the log scale, the predictions hold to 10⁻²⁵, and residuals are
  ≤ 10⁻⁴⁴.
* **Case (γ)** (§4a). G lies in a real line while L₂′·v_ρ ≠ 0. This always happens when the top
  forms are real, and for every rank-one coincidence when n = 3.
  * **Theorem LS₂c [P], new: the corner chart.** At a regular corner of D, the second row fixes
    log u₂ as a complex linear function of log u₁. Under the corner condition (CC), which in case
    (γ) is the sign condition (r·v_ρ)(r·v_{ρ′}) < 0, every sheet near Kξ₀ gives an exponential
    point.
    * Both coordinates go to 0 on log scales, along the irrational direction v_* ∈ relint σ with
      r·v_* = 0.
    * No Kronecker condition is needed.
  * **Corollary BC.** By the balancing identity Σ m_j v_{ρ_j} = −(D·D)v_ρ, some corner satisfies
    the sign condition whenever D·D ≥ 0. ~~(for example, planes)~~ *Correction:* a coincidence
    curve always has D·D ≤ 0, with equality only when no other coincidence curve meets it
    (Lemma DD), and a generic plane has no coincidence curves.
  * `num/corner_check.py` checks it for n = 3 and n = 4 to K = 10³⁰.
  * ~~What stays open is the case D·D < 0 with the sign condition failing at every corner. That is
    the 2-dimensional form of the orthant condition of Theorem E_m.~~ **Theorem GC [P], new:** some
    corner of some coincidence curve always satisfies the sign condition, or some coincidence
    curve is in case (α), under (E) and for schön W.
    * The proof uses the surjectivity of (s^q, s^r): W̄ → (ℙ¹)² for rational r, and Lemma Q, which
      says an omitted value of s^q forbids sign changes of q on 2-cones.
    * A polyhedral density argument passes from rational to real r.
    * So case (γ) is settled up to (ν), non-schön W and degenerate data. *Since then:* the proofs
      of Lemma Q and Theorem GC run on any snc compactification of W (Lemma NS,
      `END_ROUCHE_GENERAL.md` §3(c)), so schön is not needed.
* **Two rational characters (s = 2)** (§4b). When the row space at ξ₀ is rational and the
  coincidence value is omitted, the omitted point is the image of a boundary point or of a
  boundary curve.
  * **Theorem BC₂ [P], new.** Under generic transversality conditions, every bounded sheet gives
    exponential points converging to that boundary point, at rate (log K)^e/K. There is no
    Kronecker condition and no sign condition: two characters give two smallness conditions,
    where one character gave one smallness condition and one real-part condition.
  * In the rigid case, where C contains the rational plane, e = 0. `num/s2_check.py` checks a
    point coincidence at a generic boundary point, one at a corner, and a curve coincidence, to
    K = 10²⁰.
* **Assembly (§4c), Theorem PS [P]**, conditional on Gallinaro's Theorem 8.8 in its GG rows. In
  the imaginary regime every smooth real point of C now leads to a chart, under explicit
  non-degeneracy conditions listed in one table. What stays open
  for existence is: no smooth real point (the real-part regime's degenerate contacts, or all real
  points singular); those non-degeneracy conditions; and non-schön W. *Since then:* non-schön W
  only matters at contacts whose direction is forced onto a lower-dimensional cone of a log
  resolution (Lemma NS, `END_ROUCHE_GENERAL.md` §3(c)).
* **Real points singular in C (§2b) [P], new.** Lemma E₂′ runs Lemma E₂ with the local equations
  of the component through a real point, so it works where C is singular but the component is
  not. This covers real X whose cone has complex-conjugate components meeting along real points.
  Lemma TC treats real points that are singular on their component, through the tangent cone
  modulo the real line; with Theorem W in the quotient it gives contacts for almost every linear
  position when that cone has no other real points. `num/e2c_check.py` checks one example of each,
  with a control.
* **Assembly.** `ASSEMBLY_E2.md` assembles this note into Theorem M2_P, with a table of good
  components and a residue. Its Corollary M2g gives density for almost every linear position of X.
* **Density at the boundary charts (§4d) [P], new.** For surfaces a ray of sheets projects to a
  curve in W, which may lie in a coset. Lemma PL replaces the ray by a lattice plane of sheets: an
  o-minimal count shows that a polynomial vanishing at the points vanishes on an analytic surface
  whose W-projection is open, and Ax's theorem makes that surface Zariski dense. Theorem Z_BC₂
  applies this to the s = 2 boundary charts. Proposition Z_RO₂ proves density at RO₂ points by a
  vertex argument at exponentially small |u|, with Ax's theorem on the boundary curve.
  `num/zbc2_check.py` runs a rank test on the rigid example. Open: s = 1 with a rank-one rational
  kernel. *Since then:* at rational ξ₀ this is done on rays, except where one of the conditions
  (ρ), (ρ_c) or (D-free) below fails.
  Proposition Z_LS₂ covers case (α) and the real corner charts. Propositions Z_LS₂c and Z_LS₂β
  cover the spiralling corner charts and the drifting sheets of case (β), through Lemma UF:
  uniform finiteness of zeros over a definable family of windows of bounded log-length, with the
  rotating phase as a parameter. At irrational ξ₀, Proposition Z_LS₂ι runs the same arguments
  on segments along rational approximations of ξ₀, in cases (α) and (β). `num/zls2_check.py`,
  `num/zls2c_check.py` and `num/zls2i_check.py` run rank tests on one ray, window or segment.
* **(E) failing with dim R ≥ 2 (§2d) [P], new.** Lemma D2: the cone is then invariant under R_ℂ,
  and X′ = π(X) is ℂ^{n−r} or a hypersurface. Proposition D2_B: in the hypersurface case the problem
  is two curve products, with density. Theorem RO₂, the R-orbit chart: the contacts
  2πiξ₀ + ηv (v a ray of Trop(W) in R) lie on C, and taking η as an unknown makes the degenerate
  limit system square. The points run into the end along v with |u| = e^{K Re η}. Lemma RO gives a
  root from balancing at the ray when the first-order data vary affinely along the orbit.
  `num/ro2_check.py` checks an n = 4 example with K to 10⁴, with a control.
* **Non-curvilinear multiple components (§2e) [P], new.** When both top forms vanish to the same
  order m ≥ 2 along a real component C′ = Z(S₁, S₂), with transversal leading forms Q_i, Theorem
  E⁺⁺₂ balances them against the next-order data.
  * The balance is the square homogeneous system Q_i(ξ; ω) = −c_i/2πi, at the scale K^{1−1/m}.
  * The corner is supplied by the degree argument of Lemma X_e: the normal projection of Trop(W)
    covers ℝ² (Lemma E⁺⁺₂). So no sign condition is needed.
  * Density follows under (NT⁺⁺) (Corollary Z⁺⁺₂), and the proofs transfer to non-products.
  * `num/e2pp_check.py` checks an m = 2 example at two corners, with a control corner.
* **Non-reduced real components (§2c) [P], new.** Theorem E⁺₂ is Theorem E⁺ at a corner of
  Trop(W), for a cone C that is curvilinear of multiplicity m ≥ 2 along a real component. Under
  one sign condition, on the normal r of the reduced equation, the lower-order terms push the
  point K^{θ*} into the end. Corollary Z⁺₂ gives density under a no-tie condition (NT), and
  Corollary KS₂ reduces the blind case (c) to the real-type Kronecker chart GG with a root of a
  polynomial as the constant, and Corollary Z_KS₂ gives density there at simple roots with (I).
  For m = 2 every such component falls under one of the two. `num/e2plus_check.py` checks an
  example with C a real quadric cone counted twice, with a control corner.
* **Literature.** For n = 3, X is a curve and dim π₁(V) = 1. That is the range of Mantova–Masser
  (without vertical projections). The new range is n ≥ 4, where 2 ≤ dim π₁(V) = n − 2 ≤ n − 1.
* Nothing here is machine-checked, and it needs an independent check.

## 1. Setting and rotundity

* X ⊆ ℂⁿ is irreducible of dimension n − 2, and W ⊆ (ℂ^×)ⁿ is a free irreducible surface.
* Where a linearisation is needed, X = {Φ₁ = x₁, Φ₂ = x₂} is a complete intersection. Its top
  forms F_i := Φ_{i,top} (degrees d_i) cut out C := C_X = Z(F₁, F₂) of pure dimension n − 2.
* Trop(W) is a 2-dimensional fan, with rays ρ (valuation vectors v_ρ) and maximal cones σ. In a
  toric compactification, the boundary of W is a union of curves D over rays, meeting at corner
  points over maximal cones.

> **Proposition RS.** X × W is rotund unless there is a non-zero rational subspace R ⊆ ℂⁿ of
> codimension r ≥ 2 with X + R = X, such that W maps onto a curve in the quotient torus
> (ℂ^×)ⁿ/exp(R).

*Proof.*
* Rotundity asks that dim M(X) + dim [M](W) ≥ r for every rational surjection M: ℂⁿ → ℂ^r.
* W is free, so [M](W) is not a point.
* If dim [M](W) = min(2, r), the bound holds. Each fibre of M|_X has dimension ≤ n − r, so
  dim M(X) ≥ r − 2.
* Otherwise r ≥ 2 and dim [M](W) = 1, and the bound needs dim M(X) ≥ r − 1. It fails exactly when
  every fibre has dimension n − r, that is, X = M⁻¹(M(X)), or X + ker M = X. ∎

So rotundity is a real hypothesis for surfaces: cylinders X = X′ + R are excluded when W is
fibred by curves in cosets of exp(R).

> **Lemma CYL (cylindrical W reduces to a smaller product).** Let R ⊆ ℚⁿ be a rational subspace
> of dimension r ≥ 1. Let π: ℂⁿ → ℂⁿ/R_ℂ ≅ ℂ^{n−r} be the quotient map and [π] the corresponding
> map of tori, with kernel T_R. Suppose W·T_R = W, so that W = [π]^{−1}(W′) with W′ := [π](W) of
> dimension dim W − r. Let X × W be free and rotund. Then:
> * the exponential points of X × W are exactly the y ∈ X with π(y) an exponential point of
>   X′ × W′, where X′ := the closure of π(X);
> * X′ × W′ ⊆ ℂ^{n−r} × (ℂ^×)^{n−r} is a free rotund product with dim X′ + dim W′ = n − r.
>
> So existence for X × W follows from existence for X′ × W′. In particular, for a surface W
> (r = 1), X′ is a hypersurface and W′ a free curve, and Theorem PCZ (for deg X′ ≥ 2) or Lemma PL
> below (deg X′ = 1) gives exponential points.

*Proof.*
* **Exponential points.** W is a union of T_R-cosets, so e^y ∈ W iff [π](e^y) = e^{π(y)} ∈ W′.
  Conversely, an exponential point y′ of X′ × W′ that lies in π(X) lifts to y ∈ X with π(y) = y′,
  and then e^y ∈ W automatically. The exponential points of X′ × W′ outside the constructible set
  π(X) lie in a proper closed subset; by Theorem PCZ (and its analogue for higher-dimensional
  quotients, where that is available) the others are Zariski dense, so lifts exist.
* **Dimensions.** Rotundity of X × W for M = π gives dim π(X) + dim [π](W) ≥ n − r, that is,
  dim π(X) ≥ n − dim W = dim X. So π|_X is generically finite and dim X′ = dim X.
* **Freeness.** If X′ lay in a proper rational affine subspace, X would lie in its preimage,
  contradicting additive freeness. If W′ lay in a coset of a proper subtorus, so would W.
* **Rotundity.** For a rational M′: ℂ^{n−r} → ℂ^k, apply rotundity of X × W to M′∘π. This gives
  dim M′(X′) + dim [M′](W′) ≥ k. ∎

*Correction (deg X′ = 1).* Gallinaro's theorem gives an exponential point of X′ × W′, and the
lift needs one in π(X). That is automatic when π|_X is finite, that is, when C_X ∩ ker π = 0, so
that π(X) = X′. Otherwise it needs the points of X′ × W′ to avoid the proper closed set
X′ ∖ π(X), which Theorem PCZ gives for deg X′ ≥ 2. *Since then:* Lemma PL below gives it for an
affine hyperplane X′ and a curve W′, so Lemma CYL holds as stated for r = 1.

> **Lemma PL (an affine hyperplane times a curve) [P].** Let n′ ≥ 2, X′ = {a·y = c} ⊆ ℂ^{n′} a
> free affine hyperplane (a not a multiple of a rational vector), and W′ ⊆ (ℂ^×)^{n′} a free
> irreducible curve. Then the exponential points of X′ × W′ lie in no proper Zariski-closed
> subset Y of X′, so infinitely many lie off Y.

*Proof.* The valuation vectors v_P of the punctures P of W′ span ℝ^{n′}, since W′ is free, and
Σ_P m_Pv_P = 0 with m_P > 0. Near P write w = u^{v_P}e^{g(u)}, g holomorphic, so that the
logarithms of w are v_P log u + g(u) + 2πik, k ∈ ℤ^{n′}. Let Y = {f = 0}, f ≠ 0 of degree d.
1. **a not a complex multiple of a real vector.** Take P with A := a·v_P ≠ 0 and put α := a/A,
   so Im α ≠ 0. For k with (Im α)·k < −M, M large, the equation
   AL + a·g(e^L) + 2πia·k = c has a unique root L_k within distance 1 of
   L₀(k) := (c − a·g(0))/A − 2πiα·k (a contraction, as Re L₀(k) = const + 2π(Im α)·k).
   * y_k := v_PL_k + g(e^{L_k}) + 2πik is an exponential point on X′, and
     y_k = c₀ + 2πiM(k) + O(e^{2π(Im α)·k}), with c₀ a constant and M(k) := k − (α·k)v_P, the
     projection onto a^⊥ along v_P.
   * M(ℝ^{n′}) has real dimension n′ − 1, and M(ℝ^{n′}) + iM(ℝ^{n′}) = M(ℂ^{n′}) = a^⊥ has real
     dimension 2(n′ − 1). So it is a maximal totally real subspace, and F(x) := f(c₀ + 2πiM(x))
     is a polynomial on ℝ^{n′} that is not identically 0.
   * Suppose y_k ∈ Y for all but finitely many such k. Take e ∈ ℤ^{n′} with (Im α)·e < 0. Along
     k₀ + me, m → ∞, |F(k₀ + me)| ≤ C(1 + m)^{d−1}e^{−cm} → 0, so this polynomial in m is 0, and
     F(k₀) = 0. So F vanishes on the lattice points of an open half-space, and F ≡ 0: a
     contradiction.
2. **a = λa_ℝ with a_ℝ real.** Then X′ = {a_ℝ·y = c′}, and a_ℝ·ℤ^{n′} is dense in ℝ, since a_ℝ is
   not a multiple of a rational vector. The function h := a_ℝ·log|w| is harmonic on W′ and not
   constant (a_ℝ·v_P ≠ 0 for some P), and tends to +∞ and to −∞ at punctures, since the a_ℝ·v_P
   take both signs. So {h = Re c′} contains an arc on which dh ≠ 0, and there the holomorphic
   F := a_ℝ·ℓ(w), for a branch ℓ of log, has Im F strictly monotone, covering an interval I.
   * For each k with Im c′ − 2πa_ℝ·k ∈ I there is a unique w_k on the arc with
     F(w_k) + 2πia_ℝ·k = c′, and y_k := ℓ(w_k) + 2πik is an exponential point on X′. These k fill a
     slab {a_ℝ·k ∈ J}, and y_k = y* + 2πik_⊥ + O(1), with k_⊥ the component of k in a_ℝ^⊥.
   * Write f(y* + z) = F̃(z) on a^⊥, with top part F̃_d. a_ℝ^⊥ is maximal totally real in a^⊥, so
     F̃_d(e) ≠ 0 for some unit e ∈ a_ℝ^⊥. By density of a_ℝ·ℤ^{n′}, the slab has lattice points k
     with |k| → ∞ and k_⊥/|k_⊥| → e. For them f(y_k) = (2πi)^dF̃_d(k_⊥) + O(|k|^{d−1}) ≠ 0. ∎

* `num/pl_check.py` (§5) follows both cases on W′ = {(u, 1 − u, u² + u + 3)}: 70 points of case A
  near u = 0 and 17 of case B over one level arc, with residuals ≤ 10⁻³⁸, the error
  |y_k − c₀ − 2πiM(k)| at most |u_k|, and a fixed quadric of X′ ≥ 21 at all of them.

*Remark (density).* Lemma CYL transfers existence, not density. Over an exponential point y′ of
X′ × W′, the exponential points of X × W have T_R-coordinates s_R = e^{y_R}, with y_R an algebraic
function of y′. Density in X × W would need these to be independent of the quotient data. That
is plausible by an Ax-type argument, but Lemma RR does not apply directly, because e^{y_R} grows
exponentially along a ray. It is not claimed.

*Since then (Proposition Z_CYL).* Density does hold, under one unramifiedness condition. The
point is that e^{y_R} along a lifted ray is e^{γ₀𝔪} times a tame factor, and the three cases for
γ₀ are each handled by a standard tool.

> **Proposition Z_CYL (density for r = 1) [P].** In Lemma CYL with r = 1, choose coordinates with
> R = ℚe_n, so that y = (y′, y_n), s = (s′, s_n) and W = W′ × ℂ^×. Let X be irreducible and free.
> Let 𝒞′ be a good ray curve of X′ × W′ (`DENSITY_CURVE.md` §1, Proposition GR), along which
> y′ = 𝔪ζ′ + o(𝔪). Assume:
> * **(U)** the point of the cone C_X over the direction ζ′ is unramified for the projection
>   C_X → C_{X′}.
>
> Along 𝒞′, X then has a branch y_n = g(y′) = γ₀𝔪 + τ(𝔪), with γ₀ := g₁(ζ′) and τ = o(𝔪).
> * **(i)** If the ray is of type (c) of Proposition GR, the exponential points of X × W are Zariski
>   dense.
> * **(ii)** If it is of type (a) or (b) and Re γ₀ ≠ 0, the same holds whenever Theorem Z_m applies
>   to the resulting E_m contact of X × W at the cone cone(v_P, −sgn(Re γ₀)e_n).
> * **(iii)** If it is of type (a) or (b) and Re γ₀ = 0, the same holds.

*Proof.*
1. **The lift.** By (U) and the implicit function theorem, the X-equations have, near the ray
   and for y′ large, a solution y_n = g(y′) with g = g₁ + g₀ + g₋₁ + ⋯, g_j homogeneous of
   degree j.
   * So y_n(𝔪) := g(y′(𝔪)) = γ₀𝔪 + τ(𝔪), where τ = ∇g₁(ζ′)·(y′ − 𝔪ζ′) + g₀(ζ′) + o(1) has the
     same kind of expansion as the ray curve.
   * At the integers 𝔪 of (G2), y(𝔪) := (y′(𝔪), y_n(𝔪)) ∈ X, and (y(𝔪), e^{y(𝔪)}) is an
     exponential point of X × W (Lemma CYL).
2. **The lifted curve is Zariski dense in X × W′.** 𝒟_X := {(y(𝔪), s′(𝔪))} maps onto 𝒞′, which is
   Zariski dense in X′ × W′ by Lemma A. X × W′ → X′ × W′ is generically finite and X × W′ is
   irreducible, so the closure of 𝒟_X has dimension n − 1 and is X × W′.
3. **The expansion.** Write G = Σ_k G_k(y, s′)s_n^k, a finite sum. At the integers of (G2),
   Σ_k A_k(𝔪)e^{kγ₀𝔪} = 0, with A_k(𝔪) := G_k(y(𝔪), s′(𝔪))e^{kτ(𝔪)}.
   * In case (i), s′(𝔪) is tame. In type (c1), s′ tends to a point of W′ at rate 1/𝔪; in type
     (c2), log|u| ≍ −log 𝔪.
   * τ = c·log u + (convergent series), with c := ∇g₁(ζ′)·v_P. So e^{kτ} is the complex power
     u^{kc} times a convergent series.
   * So each A_k is a finite sum of terms 𝔪^a(log 𝔪)^b·φ(𝔪), with a ∈ ℂ and φ a convergent series
     in 𝔪^{−1/N} and log 𝔪/𝔪 tending to a constant. A_k ≡ 0 iff G_k vanishes on 𝒟_X, that is, iff
     G_k ∈ I(X × W′), by step 2.
   * **Lemma AP.** Let H be such a finite sum. Suppose H(𝔪) = o(𝔪^{−A}) for every A, at all large
     integers of an arithmetic progression. Then all coefficients of H vanish.
     * Let A₀ be the largest Re a and B₀ the largest b among the terms with Re a = A₀. Then
       H = 𝔪^{A₀}(log 𝔪)^{B₀}(S(log 𝔪) + o(1)), with S(t) = Σ_j c_je^{iγ_jt} almost periodic.
     * The numbers log 𝔪 along the progression have gaps tending to 0. If S ≢ 0, they eventually
       meet each interval of a relatively dense family on which |S| ≥ c > 0. So S ≡ 0, the c_j
       vanish, and one inducts on the terms.
4. **(i), Re γ₀ ≠ 0.** Suppose some A_k ≢ 0. If Re γ₀ > 0, take the largest such k; otherwise the
   smallest.
   * Its term dominates the others by a factor e^{|Re γ₀|𝔪}/poly(𝔪). So A_k is exponentially
     small at the integers of (G2).
   * By Lemma AP, A_k ≡ 0, so G_k ∈ I(X × W′). Inducting on the number of k, G ∈ I(X × W).
5. **(i), γ₀ = 2πic₀ with c₀ ∈ ℝ ∖ ℚ.** The frequencies kc₀ are distinct modulo 1.
   * Apply Lemma 5 of `DENSITY_EM.md`, with amplitudes as in step 3. The slow phases 𝔪^{i Im a}
     vary slowly against the fast ones e^{2πikc₀𝔪}, so the mean-square argument still separates
     the k. With Lemma AP it gives A_k ≡ 0 for every k.
   * So every G_k ∈ I(X × W′), and G ∈ I(X × W).
6. **(i), c₀ = a/b ∈ ℚ.** Fix a residue class 𝔪 ≡ 𝔪₀ (mod b) containing infinitely many integers
   of (G2), and put ζ := e^{2πic₀𝔪₀}.
   * Then H(𝔪) := Σ_k A_k(𝔪)ζ^k vanishes at those integers, and has the form of step 3. By
     Lemma AP, H ≡ 0.
   * If c ∉ ℚ, the powers u^{kc} already separate the k in H, because (k − k′)c differs from
     the rational exponents that G_k and G_{k′} contribute. Then every A_k ≡ 0 and G ∈ I(X × W)
     directly. The rest of this step is needed when c ∈ ℚ.
   * So G vanishes on 𝒟̃ := {(y(𝔪), s′(𝔪), ζe^{τ(𝔪)})} ⊂ X × W. On 𝒟̃,
     y − log s ∈ 2πi(p̂ + ℂω̂) with ω̂ := (ω′, c₀) ∈ ℚⁿ. So 𝒟̃ is a ray curve with a rational
     direction.
   * **(ND) on 𝒟̃.** Let μ = (μ′, μ_n) ∈ ω̂^⊥ ∩ ℤⁿ with s^μ constant on 𝒟̃.
     * If μ_n = 0, then s′^{μ′} is constant on an open piece of W′, so μ′ = 0 because W′ is free.
     * If μ_n ≠ 0, then μ_nτ = −μ′·log s′ + const along 𝒟̃. Eliminating 𝔪 through
       y′ − log s′ = 2πi(p₁′ + 𝔪ω′), this says that ℓ(y) = ν·log s′ + const along 𝒟_X. Here ℓ is a
       rational linear form with y_n-coefficient μ_n ≠ 0, and ν is a rational vector.
     * Apply Ax's theorem to 𝒟_X with the n − 2 functions μ_j′·y′ (μ_j′ a basis of ω′^⊥ ∩ ℤ^{n−1}),
       whose exponentials are monomials in s′ times constants, together with Nℓ(y). If these
       are ℚ-linearly independent modulo constants, then tr.deg ≥ (n − 1) + 1 = n. That exceeds
       dim(X × W′) = n − 1, which is impossible.
     * Otherwise a rational linear form with a non-zero y_n-coefficient is constant on 𝒟_X,
       hence on X by step 2, against freeness.
   * So (ND) holds. By the proof of Lemma A_K, 𝒟̃ is Zariski dense in X × W, and G ∈ I(X × W).
7. **(ii).** For a ray of type (a) or (b), u = e^{L} with L ≍ 𝔪. So the points are
   y ≈ 𝔪(v_Pω₀ + 2πiθ′, γ₀) with Re ω₀ < 0, and they run into W = W′ × ℂ^× along
   cone(v_P, −sgn(Re γ₀)e_n). There W has the regular corner s = u^{v_P}s_n^{e_n}h(u). This is an
   E_m contact of X × W, and Theorem Z_m applies under its hypotheses.
8. **(iii).** Here u = e^L with L = 𝔪ω₀ + λ₀ + O(1/𝔪) and Re ω₀ < 0, so u is exponentially small.
   * y′ − 𝔪ζ′ and τ are convergent series in 1/𝔪, by Lemma 1 of `DENSITY_EM.md`.
   * Expand G(y, s′(u), s_n) = Σ_{j ≥ j_min} u^jĜ_j(y, s_n). Let j₀ be the least j with
     Ĝ_{j₀} ∉ I(X × ℂ^×). At the points, Ĝ_{j₀}(y(𝔪), e^{y_n(𝔪)}) is exponentially small, as in
     the vertex case of `DENSITY_EM.md` §4.
   * Write Ĝ_{j₀} = Σ_k c_k(y)s_n^k. Then Σ_k c_k(y(𝔪))e^{kτ(𝔪)}e^{2πikc₀𝔪} is exponentially
     small at the integers of (G2), with c₀ := γ₀/2πi real.
   * If c₀ ∉ ℚ, steps 5 and Lemma AP give c_k(y(𝔪))e^{kτ} ≡ 0. The curve y(𝔪) is Zariski dense in
     X, by step 2, so every c_k vanishes on X, against the choice of j₀.
   * If c₀ ∈ ℚ, step 6 on a residue class gives Ĝ_{j₀}(y(𝔪), ζe^{τ(𝔪)}) ≡ 0. Its (ND) argument
     applies verbatim, so 𝒟̃ is Zariski dense in X × W. Hence its projection to X × ℂ^×, the curve
     (y(𝔪), ζe^{τ(𝔪)}), is Zariski dense there, and Ĝ_{j₀} ∈ I(X × ℂ^×), against the choice of j₀.
     ∎

*Remarks.*
* **What it does not cover.** Ramified points in (U), where τ has fractional powers of 𝔪 and
  the phases need Weyl equidistribution; and the hypotheses of Theorem Z_m in (ii). Rays of type
  (a) or (b) with Re γ₀ = 0, first left open, are (iii): the vertex argument in u reduces them to
  steps 5–6. *Since then:* ramified points are Proposition Z_CYL′ below, for (i) and (iii); no
  equidistribution is needed.
* **Why the rational case works.** A rational slope c₀ makes the T_R-phase periodic on the
  lattice. Absorbing it into a rational ray direction ω̂ turns the oscillating ray curve into a
  tame one. Ax's theorem on the lifted curve then uses freeness of X and of W′, in the form of
  the dimension count n > n − 1.
* **Numerics** (`num/zcyl_check.py`, output `num/zcyl_check.out`).
  * *The example.* n = 3, X′ = {y₁(y₁ + y₂) + ay₂ + b = 0}, W′ = {s₂ = 1 + s₁} and W = W′ × ℂ^×.
    The lift is y₃ = y₂/2 + y₁/2 + d/y₂, so c₀ = 1/2 is rational.
  * *The ray.* On the type (c1) ray y₂ = log(1 + s₁) + 2πi𝔪, s₃ = e^{y₃} alternates in sign with
    𝔪 while |s₃| converges.
  * *Free X (d = 0.4).* At 120 digits, the 28 monomials of degree ≤ 2 have rank 19 both at 60
    points of this one ray and at random points of X × W. The cut on the ray is
    2.3·10⁻⁴⁴ | 1.9·10⁻¹²¹.
  * *Control (d = 0).* X lies in the rational plane y₃ = (y₁ + y₂)/2, and every exponential point
    satisfies s₃² = s₁s₂ (to 5·10⁻¹²⁰). The ray rank is then 13, one less than the 14 of random
    points of X × W.

*Since then (Proposition Z_CYL′): ramified branches.* Without (U) the branch picks up terms of
intermediate size, such as 𝔪^{1/2}. Their real parts separate the k by growth, as γ₀ does, only
more slowly. Their imaginary parts are slow phases. On windows of the local wavelength these
separate the k too, as distinct frequencies do.

> **Proposition Z_CYL′ (ramified branches) [P].** In the setting of Proposition Z_CYL, drop (U).
> Suppose that along 𝒞′ the branch of X has the form
>   y_n = γ₀𝔪 + P(𝔪) + τ(𝔪),  P(𝔪) = Σ_{j=1}^m γ_j𝔪^{a_j}(log 𝔪)^{b_j},
> with 0 < a_j < 1, or a_j = 0 and b_j > 1, and with τ of the kind in step 3 of Proposition Z_CYL
> (complex powers of 𝔪 and of log 𝔪 times convergent series). Then (i) and (iii) of Proposition
> Z_CYL hold.
> * For a ray of type (c1), the Newton–Puiseux theorem gives this form, with b_j = 0 and a_j in
>   (1/N)ℤ.

*Proof.* The scales 𝔪^{a_j}(log 𝔪)^{b_j} grow faster than log 𝔪 and slower than 𝔪, and their
derivatives tend to 0. Steps 1–3 of Proposition Z_CYL go through, with A_k(𝔪)e^{kP(𝔪)} in place
of A_k(𝔪).
1. **Re γ₀ ≠ 0.** |P| = o(𝔪), so the extreme k dominates by a factor e^{|Re γ₀|𝔪 − o(𝔪)}, and
   step 4 applies.
2. **Re γ₀ = 0, Re P ≢ 0.** Let ϱ be the largest scale among the j with Re γ_j ≠ 0, so that
   Re P = σϱ(1 + o(1)) with σ ≠ 0. The extreme k (the largest if σ > 0) dominates the others by
   e^{|σ|ϱ(1+o(1))}, which grows faster than every power of 𝔪.
   * So |A_k| ≤ 𝔪^C e^{−|σ|ϱ/2} at the integers of (G2), and Lemma AP gives A_k ≡ 0.
   * Inducting on the number of k, every G_k ∈ I(X × W′), so G ∈ I(X × W).
3. **Re γ₀ = 0, Re P ≡ 0, c₀ := γ₀/2πi irrational.** Then P = iθ with θ real and θ′ → 0. The
   factors e^{ikθ} are slow phases, and step 5 applies as it stands.
4. **Re γ₀ = 0, Re P ≡ 0, c₀ rational.** On a residue class 𝔪 ≡ 𝔪₀ (mod b), as in step 6,
   H(𝔪) := Σ_k A_k(𝔪)ζ^ke^{ikθ(𝔪)} vanishes at the integers of (G2). Now the slow phase itself
   separates the k, on windows of the local wavelength.
   * **Windows.** Put w := 1/|θ′(𝔪₀)|, so w → ∞ and w = o(𝔪₀). For t ∈ [0, 1],
     θ(𝔪₀ + tw) = θ(𝔪₀) ± t + o(1), because θ″w² → 0. The amplitudes vary on the window only by
     o(1) times the size of their terms, because log 𝔪 moves by O(w/𝔪₀). The window holds about
     w/b integers of the class, and their values of t become dense in [0, 1].
   * So the trigonometric polynomial Σ_k A_k(𝔪₀)ζ^ke^{ikθ(𝔪₀)}e^{±ikt} is o(N) on a dense
     subset of [0, 1], where N is the size of the terms of the A_k. The functions e^{ikt} are
     linearly independent on [0, 1], so every A_k(𝔪₀) is o(N), for every large 𝔪₀.
   * That is what the induction in the proof of Lemma AP uses, term by term. So every A_k ≡ 0,
     every G_k ∈ I(X × W′), and G ∈ I(X × W). No modified ray curve is needed.
   * The argument uses only that H is small at the integers of the class, so it applies when H
     is exponentially small instead of 0.
5. **(iii).** As step 8 of Proposition Z_CYL, with the case distinction of steps 2–4 for the
   leading coefficients c_k(y(𝔪))e^{kP}e^{kτ}e^{2πikc₀𝔪}, which are only exponentially small.
   Steps 1–4 use smallness only. ∎

*Remarks.*
* **What is still not covered.** (ii) at a ramified point. There e_n is tangent to C_X, so
  L(ζ)e_n = 0, and the contact at cone(v_P, ∓e_n) is a degenerate E_m contact. Also branches
  without the form above, which could occur along rays of type (c2), where y′ − 𝔪ζ′ carries log 𝔪.
* **Numerics** (`num/zcyl2_check.py`, output `num/zcyl2_check.out`).
  * *The example.* X′ and W′ as in `num/zcyl_check.py`, and the lift y₃² = i(y₂ + c₃). So X → X′
    is 2 : 1, and over the direction of the ray the cone of X has the double point y₃² = 0.
  * *The ray.* On the type (c1) ray, y₃ = i√(2π𝔪) + O(𝔪^{−1/2}) (√𝔪 times the error converges, to
    0.1753). So γ₀ = 0, P = i√(2π𝔪) is purely imaginary, |s₃| → 1, and arg s₃/√(2π𝔪) → 1. This
    is the case of step 4, with windows of length about √𝔪, on which the phase moves by about
    √(π/2) per √𝔪 integers.
  * *Rank test.* At 120 digits, the 28 monomials of degree ≤ 2 in (y, s) have rank 19 at 60 points
    of this one ray (𝔪 = 10, 12, …, 128), as at random points of X × W. The cut on the ray is
    1.4·10⁻²⁹ | 3.1·10⁻¹²¹.

> **Lemma EF (when (E) fails).** Let ξ₀ be a smooth real point of C, and suppose (E) fails for
> L := L(ξ₀) on W, that is, L∘dlog has rank ≤ 1 on W. Then W is fibred by curves lying in cosets
> of a subtorus T_R with R ⊆ ker L rational and r = dim R ≥ 1. If r = 1, W is T_R-invariant, and
> Lemma CYL applies.

*Proof.*
* **A line field.** At a generic s ∈ W, the 2-plane T_s(log W) := dlog(T_sW) meets ker L in a
  line ℓ_s. Let C be an integral curve of the line field ℓ. Then log C lies in an affine
  translate c + ker L.
* **Ax.** Apply Ax's theorem to the germ (log C, C) in the graph of exp. Let k be the rational
  rank of log s|_C modulo constants, so that C lies in a coset s₀T of a subtorus of dimension k.
  * Ax gives tr.deg ≥ k + 1.
  * The Zariski closure of the germ lies in (c + (ker L ∩ Lie T_ℂ)) × (W ∩ s₀T), and W ∩ s₀T
    has dimension ≤ 1 because W is free. So tr.deg ≤ dim(ker L ∩ Lie T_ℂ) + 1.
  * Hence k ≤ dim(ker L ∩ Lie T_ℂ) ≤ k, and Lie T ⊆ ker L. So C is a piece of the algebraic curve
    W ∩ s₀T.
* **One subtorus.** Countably many rational subspaces occur, so one R serves a family of curves
  covering W.
* **r = 1.** A curve in a 1-dimensional coset is an open part of that coset, so W is a union of
  T_R-cosets. ∎

So (S2b) is settled for existence when r = 1. For r ≥ 2, W is a surface inside [π]^{−1}(W′) (of
dimension r + 1 ≥ 3). The quotient X′ = π(X) is then all of ℂ^{n−r} or overdetermined, and a
two-scale chart (quotient first, then the fibre condition at next order) would be needed. ~~That
case is open.~~ *Since then (§2d):* when X′ is a hypersurface, the problem splits into two curve
products (Proposition D2_B, with density). Otherwise C contains the complex R-orbits of its real
points, and Theorem RO₂ gives a chart at a ray of Trop(W) in R, with the contact moving along the
orbit. Lemma RO supplies its root when the first-order data vary affinely along the orbit. What is
left is described at the end of §2d.

## 2. Theorem PS₀: what the existing charts give

> **Theorem PS₀.** Let X = {Φ₁ = x₁, Φ₂ = x₂} and W be as in §1. Then X × W has infinitely many
> exponential points in each of the following cases.
> * **(i) Real-part regime, maximal contact.** C ∩ ℝⁿ = {0}, and some contact of C with Trop(W)
>   is isolated, lies in the relative interior of a maximal cone σ, and W has a regular end
>   there. This is Theorem E_m (`END_ROUCHE_GENERAL.md`). The sign condition is free here,
>   because C = −C (`FIBRE_FAN.md` §5).
> * **(ii) Real-part regime, contact on a ray.** An isolated contact on a ray ρ satisfies
>   condition (b) of `FACE_KRONECKER.md`. Its boundary data on the curve Γ_ρ = W̄ ∩ O_ρ
>   satisfy (E), and also (F) or w* ∉ B. This is Corollary FG.
> * **(iii) Imaginary regime, smooth real point.** C has a real point ξ₀ ≠ 0 at which it is
>   smooth (rank L(ξ₀) = 2, with L(ξ₀) the matrix of rows ∇F_i(ξ₀)). L(ξ₀) satisfies (E) on W,
>   and also (F) or w* ∉ B. This is Corollary GG; for products the limit fibre is W.
>
> Contacts as in (i) or (ii) always exist in the real-part regime (Theorem W, k = n − 2). For
> almost every linear position of X, (i) holds when W is schön (Theorem G). *Since then
> (Corollary W′, ROADMAP §4.4):* both statements hold at every component of C without real
> points, even when C has real points elsewhere.
> Zariski density holds at (i) (Theorem Z_m) and at the charts of (ii) and (iii) under the
> conditions of Theorems ZI and ZR.

*Proof.* By citation, as indicated. ∎

**What PS₀ leaves for surfaces.**
* **(S1) Real-part regime, degenerate contact beyond FG.**
  * non-isolated contacts;
  * non-regular ends;
  * ray contacts where (E) fails on Γ_ρ, or where w* ∈ B.
  * *Since then, for n = 4 (§2f):* Lemma W₄ pushes a ray contact into a maximal cone, at first
    order or at a fold. Corollary W₄′ reduces (S1) to Trop(W) meeting Re(C′) only on rays, at
    degenerate fold points, and to ruling and hyperplane cases.
* **(S2) Imaginary regime.** No smooth real point satisfies (E) together with (F) or w* ∉ B, and
  (by Corollary W′) every component of C has real points, or the contacts at the components
  without real points are degenerate as in (S1). This includes:
  * (S2a) rational coincidences with w* ∈ B, in particular omitted values (§3–§4 below);
  * (S2b) (E) failing at every smooth real point;
  * (S2c) all real points of C singular, which needs surface versions of E⁺, K_S and LS_S. *Since
    then:* §2b for reduced components, and §2c (Theorem E⁺₂, Corollary KS₂) for curvilinear
    non-reduced real components.

**A remark on n = 3.** Here C is a finite union of lines.
* At a real smooth point, the row space of L(ξ₀) is the complexification of ξ₀^⊥, so it is real.
* So s := dim(row space ∩ ℚ³) = 3 − dim_ℚ span(ξ₀₁, ξ₀₂, ξ₀₃): (F) holds iff the coordinates of
  ξ₀ are ℚ-independent.
* Every rank-one coincidence (s = 1) at a real point is therefore of real type, case (γ) below.

### 2a. End charts reached from a smooth real point (Theorem E₂)

The imaginary regime is not degenerate for end charts in general. Pushing a real direction ξ₀
slightly off C's real locus moves the contact 2πiξ₀ to a nearby contact whose real part lies in
a maximal cone of −Trop(W), unless the row space of L(ξ₀) contains enough real vectors.

**Notation.**
* ξ₀ is a smooth real point of C, and L := L(ξ₀).
* σ = cone(v₁, v₂) is a maximal cone of Trop(W), regular for W, with V := (v₁ | v₂) and LV
  invertible.
* M := (LV)^{−1}L, so that MV = I₂.
* R := (row space of L) ∩ ℝⁿ, the real part of the row space.

> **Lemma E₂ (first order).** Suppose no non-zero r ∈ R satisfies r·v₁ ≥ 0 and r·v₂ ≥ 0. Then
> Theorem E_m applies at σ, with a direction θ arbitrarily close to ξ₀. So X × W has infinitely
> many exponential points.
> * If R = 0, the hypothesis always holds.
> * If R = ℝr, it is the **sign condition (r·v₁)(r·v₂) < 0**.
> * If dim R = 2 (the real type below), it never holds. If moreover C is real near ξ₀ (type (T1)
>   below), Re ω ≡ 0 near ξ₀ to all orders. *Correction:* the first version claimed this from
>   dim R = 2 alone. At an isolated real point of a non-real component whose tangent plane is
>   real, the second order can decide (Lemma E₂τ below). *Since then:* at a cone with L(ξ₀)V_σ
>   singular, which the notation excludes, Lemma E₂χ (§2g) finds contacts in the real-part
>   regime near 2πiξ₀, for n = 4, even when C is real near ξ₀.
>
> **Euler's constraint.** Lξ₀ = 0 puts the row space inside the complexification of the real space
> ξ₀^⊥. So dim R ≥ 5 − n. For n = 4 the row space always contains a real line, and R = 0 is the
> generic case only from n = 5 on.

*Proof.*
1. **The contact moves.** For real η, solve F(Vω + 2πi(ξ₀ + η)) = 0 near ω = 0. The Jacobian in ω
   at η = 0 is (2πi)^{d−1}LV, which is invertible. So the implicit function theorem gives a unique
   solution ω(η) = −2πiMη + O(|η|²), and it is isolated. Hence Re ω(η) = 2π·Im(M)η + O(|η|²).
2. **The image of Im M.**
   * a ∈ ℝ² satisfies aᵀ Im M = 0 iff aᵀM is real, that is, iff r := aᵀM ∈ R.
   * Conversely, every r ∈ R is aᵀM with a = (r·v₁, r·v₂), because MV = I.
   * So the image S of Im M has S^⊥ = {(r·v₁, r·v₂) : r ∈ R}, and dimension 2 − dim R.
3. **Gordan's alternative.** S meets the open negative orthant iff S^⊥ contains no non-zero
   a ≥ 0. That is the hypothesis.
4. **Conclusion.**
   * Take η with Im(M)η in the open negative orthant. For small ε > 0, Re ω(εη) lies in it too.
   * Isolated solutions persist, so θ := ξ₀ + εη may be taken rational (`END_ROUCHE_GENERAL.md`,
     proof of Theorem GER).
   * Theorem E_m, which is GER for products, then gives exponential points with |y| ≍ K.
5. **Real type.** Suppose C is real near ξ₀, so that dim R = 2 at all nearby real points. Then
   up to GL₂(ℂ) both L and the local equations of C are real near ξ₀. The real implicit function
   theorem gives a purely imaginary solution ω = iτ, with τ real. By uniqueness it is ω(η), so
   Re ω ≡ 0. (dim R(ξ₀) = 2 at the point alone gives L real, not C, so it gives only the first
   order.) ∎

> **Theorem E₂ (the imaginary regime away from real type).** Let W be schön, and let ξ₀ be a
> smooth real point of C with dim R(ξ₀) ≤ 1.
> * **(a)** If R(ξ₀) = 0 and some maximal cone σ has L(ξ₀)V_σ invertible, then X × W has
>   infinitely many exponential points.
> * **(b)** If R(ξ₀) = ℝr and r·v_ρ ≠ 0 for every ray ρ of Trop(W), then some maximal cone
>   satisfies the sign condition. If L(ξ₀)V_σ is invertible there, the same conclusion holds.
>
> The points are Zariski dense whenever Theorem Z_m applies (`DENSITY_EM.md`).

*Proof.* (a) is Lemma E₂. For (b):
* **r takes both signs on the rays.**
  * Otherwise Trop(W) would lie in a closed half-space {r ≥ 0}, say. The dual cone of the
    support of the rational fan Trop(W) is then a non-zero rational polyhedral cone, so it
    contains a non-zero m ∈ ℤⁿ.
  * On a tropical compactification W̄, which is complete (Tevelev), s^m then has order m·v_ρ ≥ 0
    along every boundary curve. So it is regular on the normalisation of W̄, and hence constant.
    This contradicts freeness of W.
* **A cone where r changes sign.**
  * Trop(W) is connected through codimension one (Cartwright–Payne, *Connectivity of
    tropicalizations*, 2012). So a chain of maximal cones, consecutive ones sharing a ray, joins
    a cone with a positive ray to a cone with a negative ray.
  * Since r·v_ρ ≠ 0 on every ray, the sign of r cannot pass along the chain through shared rays
    alone. So some cone of the chain has rays of opposite signs. ∎

> **Lemma EI (an invertible cone) [P].** Let W be free, fix a fan structure on Trop(W), and let L
> be a complex 2 × n matrix of rank 2. If L·V_σ is singular for every maximal cone σ, then some
> ray of Trop(W) lies in ker L. More precisely, delete the rays in ker L from the graph whose
> vertices are the rays and whose edges are the maximal cones. Then on each component of what
> is left, L maps the rays into one complex line, and two components carry different lines.
>
> So in Theorem E₂(a) an invertible cone exists unless L(ξ₀)v_ρ = 0 for some ray ρ. Suppose this
> happens for every ξ₀ in an open subset of the real points of a component C′ whose real points
> are Zariski dense in it. Then C′ + ℂv_ρ = C′ for one ray ρ, and ζ_η := 2πiξ₀ + ηv_ρ are contacts
> on ρ. That is the setting of Theorem RO₂ (§2d), which does not use (E).

*Proof.*
* The graph is connected, because Trop(W) is connected through codimension one (Cartwright–
  Payne).
* For a maximal cone σ = cone(v, v′) with Lv, Lv′ ≠ 0, singularity of (Lv | Lv′) means
  Lv′ ∈ ℂLv. So the line ℂLv is constant along any path that avoids the rays in ker L.
* The rays span ℝⁿ. Otherwise Trop(W) lies in a rational hyperplane m^⊥, and s^m has order 0
  along every boundary curve of a tropical compactification. So s^m is constant, against
  freeness.
* Since L has rank 2 and ℂⁿ = ℝⁿ ⊗ ℂ, L(ℝⁿ) spans ℂ² over ℂ. If all rays not in ker L mapped into
  one line ℓ, then L(ℝⁿ) ⊆ ℓ, which is impossible. This gives both statements.
* **The consequence.** Finitely many rays occur, so by Baire one ray v_ρ has L(ξ)v_ρ = 0 on an
  open set of real points. This says ∇F_k(ξ)·v_ρ = 0 for k = 1, 2, a polynomial condition. It
  then holds on C′, so v_ρ is tangent to C′ at its smooth points, and C′ + ℂv_ρ = C′, as in
  Lemma D2(b). ∎

* For n = 4 there are no real points with R = 0. At a real point ξ₀ ∈ ker L(ξ₀) by Euler, and
  for n = 4 a real kernel makes the four real rows Re L_i, Im L_i dependent, which is R ≠ 0. So
  Lemma EI matters for n ≥ 5.
* For non-products (Theorem E₂_V(a), `SURFACE_FIBRES.md` §3) the same proof works with the fibre
  fan Σ when span Σ = ℝⁿ, by (Σ1) and (Σ2) there.
* **Theorem E₂(b): the criterion at a sign-changing cone.** Let R(ξ₀) = ℝr and
  σ = cone(v₁, v₂) with r·v₁ > 0 > r·v₂. Then L(ξ₀)V_σ is singular iff the crossing line
  span σ ∩ r^⊥ lies in ker L(ξ₀).
  * Singularity means L(av₁ + bv₂) = 0 for some (a, b) ≠ 0. Since r lies in the row space,
    a(r·v₁) + b(r·v₂) = 0, so (a, b) is real up to a factor, and av₁ + bv₂ is a multiple of
    w_σ := (r·v₁)v₂ − (r·v₂)v₁, which spans span σ ∩ r^⊥.
  * For n = 4 the real kernel of L(ξ₀) is ℝξ₀, since the three real rows r, Re ℓ, Im ℓ are
    independent when dim R = 1. So the exception is ξ₀ ∈ span σ, for every sign-changing σ.
  * In the exceptional case w_σ lies in relint σ and is tangent to C′ at ξ₀. If moreover
    C′ + ℂw_σ = C′, the contacts 2πiξ₀ + ηw_σ fill a line, as in Theorem RO₂ but inside a 2-cone.
    An R-orbit chart at a 2-cone is not written out.

**A ray where r vanishes (Lemma E₂ρ).** At σ = cone(v₀, v) with r·v₀ = 0 and r·v ≠ 0, Gordan's
condition fails, since r ≥ 0 or r ≤ 0 on σ. To first order Re ω moves on the axis of v₀, and the
coordinate along v is decided at second order. That second-order term turns out to depend on v₀
alone, up to the factor 1/(r·v). So it has opposite signs on the two sides of v₀.

> **Lemma E₂ρ (a ray where r vanishes) [P].** Let n = 4, let W be schön, and let ξ₀ be a smooth
> real point of C with R(ξ₀) = ℝr, r rational or not. Put T := ker L(ξ₀), the tangent space of
> C at ξ₀.
> * The real-part map Re: T → ℝ⁴ has kernel iℝξ₀ and image r^⊥. For x ∈ r^⊥ choose j(x) ∈ T
>   with Re j(x) = x.
> * Let G be a local equation of C at ξ₀ with ∇G(ξ₀) = r, for instance G = a₁F₁ + a₂F₂ when
>   r = a₁L₁ + a₂L₂. Put **q(x) := Im ∇²G(ξ₀)(j(x), j(x))**.
>
> Then:
> * **(a)** q is a well-defined quadratic form on r^⊥, with ξ₀ in its kernel. Either q ≡ 0, or
>   q is indefinite on r^⊥/ℝξ₀ ≅ ℝ², with two null lines.
>   * q ≡ 0 iff r annihilates the second fundamental form of C at ξ₀. That is, either [ξ₀] is a
>     flex of the curve ℙ(C) ⊆ ℙ³, or the complexification of r^⊥ is its osculating plane there.
> * **(b)** Let ρ₀ be a ray with r·v₀ = 0 and v₀ ∉ ℝξ₀, and σ = cone(v₀, v) a maximal cone with
>   r·v ≠ 0.
>   * If q(v₀)(r·v) > 0, then in every conic neighbourhood of 2πiξ₀, σ carries isolated
>     contacts ζ with −Re ζ ∈ relint σ. So X × W has infinitely many exponential points (Theorem
>     E_m), Zariski dense when Theorem Z_m applies.
>   * If q(v₀)(r·v) < 0, no contact on σ in some conic neighbourhood of 2πiξ₀ has
>     −Re ζ ∈ relint σ.
> * **(c)** If r vanishes on some ray, then some ray v₀ with r·v₀ = 0 lies in maximal cones
>   cone(v₀, v₊) and cone(v₀, v₋) with r·v₊ > 0 > r·v₋. So (b) gives exponential points at one of
>   them as soon as q(v₀) ≠ 0 and v₀ ∉ ℝξ₀.
>
> The same holds on a component C′ through ξ₀ at which C may be singular (type (S′)), with the
> equations of C′, as in Lemma E₂′.

*Proof.*
1. **The real-part map.** For n = 4 and dim R = 1 the real kernel of L(ξ₀) is ℝξ₀ (Theorem
   E₂(b), criterion). Since T is complex, T ∩ iℝ⁴ = iℝξ₀, which is the kernel of Re on T. The
   image has dimension 4 − 1 = 3. It lies in r^⊥, since r·Re h = Re(r·h) = 0 for h ∈ T. So it is
   r^⊥, and j(x) is unique up to iℝξ₀.
2. **(a)** Put II := ∇²G(ξ₀) restricted to T × T.
   * II does not depend on G. Another equation with gradient r at ξ₀ is G + c₁F₁ + c₂F₂ with
     c_k(ξ₀) = 0, since L₁ and L₂ are independent. The extra terms vanish on T × T at ξ₀.
   * Euler's identity ∇²F_k(ξ₀)ξ₀ = (d_k − 1)∇F_k(ξ₀) puts ξ₀ in the kernel of II. So the choice
     of j(x) does not matter, and II(h, h) = μφ(h)², where φ is a linear form on T with kernel
     ℂξ₀ and μ ∈ ℂ.
   * x ↦ φ(j(x)) is an ℝ-linear isomorphism r^⊥/ℝξ₀ → ℂ: its kernel is the set of x with
     j(x) ∈ ℂξ₀, which is ℝξ₀. So q(x) = Im(μz²) with z = φ(j(x)).
   * If μ = 0, q ≡ 0. Otherwise q = |μ||z|²sin(arg μ + 2 arg z), which is indefinite with the two
     null lines arg z ≡ −(arg μ)/2 mod π/2.
   * The second fundamental form of C at ξ₀ is II_C(h, h) = φ(h)²ν for one ν ∈ ℂ⁴/T, since ξ₀ is
     in its kernel. Differentiating G twice along a curve in C gives II = −⟨r, II_C⟩, so
     μ = −⟨r, ν⟩. Here ν = 0 exactly at a flex of ℙ(C), and otherwise T + ℂν is the osculating
     plane. So μ = 0 iff ν = 0 or r^⊥ ⊗ ℂ ⊇ T + ℂν, and the two spaces then coincide.
3. **The contact branch at σ.** L(ξ₀)V_σ is invertible.
   * If L(αv₀ + βv) = 0, then applying r, which lies in the row space, gives β(r·v) = 0. So β = 0,
     and αv₀ lies in the real kernel ℝξ₀, which forces α = 0.
   * By the implicit function theorem, for real θ near ξ₀ the equation F(w₀v₀ + wv + 2πiθ) = 0
     has a unique root ω(θ) = (w₀, w)(θ) near 0. It is isolated and analytic in θ. Every contact
     on σ near 2πiξ₀ is of this form.
   * By step 2 of Lemma E₂, S^⊥ = ℝ(0, r·v), so S = ℝ(1, 0). Thus Re w vanishes to first order,
     and Re w₀ = λ(θ − ξ₀) + O(|θ − ξ₀|²) with λ a non-zero linear form.
4. **The second order.** G̃(ζ) := 2πi·G(ζ/2πi) is a local equation of the cone C at 2πiξ₀, with
   ∇G̃(2πiξ₀) = r and ∇²G̃(2πiξ₀) = ∇²G(ξ₀)/2πi.
   * Put ζ = 2πiξ₀ + h with h = w₀v₀ + wv + 2πi(θ − ξ₀). Then
     0 = r·h + ∇²G(ξ₀)(h, h)/4πi + O(|h|³), and r·h = (r·v)w + 2πi r·(θ − ξ₀).
   * Real parts give (r·v)Re w = −Im ∇²G(ξ₀)(h, h)/4π + O(|h|³).
   * The linear part h₁ of h solves the linearised equation, so h₁ ∈ T. Its real part is a₁v₀,
     where a₁ is the linear part of Re w₀. So h₁ − a₁j(v₀) ∈ T ∩ iℝ⁴ = iℝξ₀, which II ignores.
   * Hence **(r·v)Re w = −q(v₀)(Re w₀)²/4π + O(|θ − ξ₀|³).**
5. **(b)** Take θ = ξ₀ + εη with λ(η) < 0, and let ε → 0⁺.
   * Then Re w₀ ≍ −ε, and (r·v)Re w = −q(v₀)λ(η)²ε²/4π + O(ε³). If q(v₀)(r·v) > 0, Re ω lies in
     the open negative orthant for small ε.
   * Theorem E_m accepts any real θ and an isolated root, so it gives the points. Theorem Z_m
     gives density under its conditions.
   * Conversely, adding multiples of v₀ and v to θ changes only Im ω, and θ ↦ cθ (c > 0) scales
     ω. So the signs of Re ω depend on one real coordinate τ of θ − ξ₀, transverse to
     span(v₀, v, ξ₀), and |Re w₀| ≍ |τ| because λ vanishes on that span and not on the
     transverse direction. If q(v₀)(r·v) < 0, Re w₀ and Re w are therefore never both negative
     for small τ ≠ 0.
6. **(c)** Not all rays lie in r^⊥, because they span ℝ⁴ (freeness, as in Lemma EI). The graph of
   rays and maximal cones is connected (Cartwright–Payne). So some maximal cone joins a ray v₀ in
   r^⊥ to a ray outside it.
   * Balancing at ρ₀ gives Σ_{σ∋ρ₀} m_σu_σ ∈ ℝv₀, with u_σ ∈ σ the lattice generators modulo v₀.
   * Applying r gives Σ m_σ(r·u_σ) = 0, and r·u_σ has the sign of r·v_σ. One term is non-zero,
     so both signs occur.
7. **(S′).** On C′ use its own equations g, as in step 1 of Lemma E₂′. The contacts of (b) with
   Re ω in the open orthant form an open subset of the totally real M_σ, so step 2 of Lemma E₂′
   moves them off the other components of C. ∎

* **(q-deg).** Suppose r vanishes on some ray. By (c), Lemma E₂ρ gives nothing at ξ₀ exactly
  when q ≡ 0, or every ray v₀ ⊆ r^⊥ with a neighbour off r^⊥ has q(v₀) = 0 or v₀ ∈ ℝξ₀. Call
  this (q-deg). These are closed conditions on (C, ξ₀, Trop(W)). *Since then:* Lemma E₂π (§2b)
  decides q(v₀) = 0 by the first non-real coefficient of the branch projected from v₀, and adds
  the contacts near −2πiξ₀. So (q-deg) shrinks to (P): at every such v₀ ∉ ℝξ₀ the projection of
  C′ from [v₀] has a real branch at the image of ξ₀. For C′ not real this says C̄′ ⊆ C′ + ℂv₀.
* **Rational r.** Nothing in the proof uses irrationality, nor does Theorem E₂(b).
  * Suppose w* is omitted. Lemma Q forbids strict sign changes of q on 2-cones, so the rays in q^⊥
    carry every sign change, and (c) supplies the ray.
  * So at a smooth real point that is not of real type, an omitted rank-one coincidence gives E_m
    charts, with density by Theorem Z_m, unless (q-deg). The points run into a corner, with
    χ → 0 or ∞, not to the coincidence curve.
  * The log-scale charts of Theorem LS₂(α), (β), with (ν), Θ and (u-dom), are needed at such ξ₀
    only under (q-deg).
  * Real type, where case (γ) lives, is not affected: there dim R = 2, and Re ω ≡ 0 to all orders
    when C is real near ξ₀ (Lemma E₂). At an isolated real point with dim R = 2, Lemma E₂τ below
    applies instead.
* **Products of curves.** Let W = C₁ × C₂ and r = (0, r″), so that r vanishes on the plane P of
  the rays of C₁. Every 2-cone then has a ray in P, and Theorem E₂(b) is blind.
  * If ξ₀ ∉ P, then P maps isomorphically onto r^⊥/ℝξ₀. If C₁ has rays on three different lines,
    as a line {s₂ = a + bs₁} does, two null lines cannot contain them all. So (q-deg) means
    q ≡ 0.
* ~~**When q(v₀) = 0 but q ≢ 0.** The third-order term depends on v, not on v₀ alone. Not
  done.~~ *Since then:* Lemma E₂π (§2b). Projected from v₀, the branch has a real tangent line,
  and its first non-real coefficient decides at every cone at v₀; it does not depend on v.
* **n ≥ 5.** There dim R = 1 is not generic. The same computation works with j(x) defined modulo
  i·ker_ℝ L(ξ₀), which is now larger, so q also depends on the choice. Not written out.
* `num/e2rho_check.py` (§5) checks the second-order law at every cone of two such products, one
  with irrational r and one with an omitted rational coincidence. It also computes the points,
  and runs a control.
* **q ≡ 0 in terms of C.** For n = 4 the real covector r kills T and its conjugate T̄, and
  T ≠ T̄ off real type, so r^⊥ ⊗ ℂ = T + T̄. So q ≡ 0 iff [ξ₀] is a flex of ℙ(C), or the
  osculating plane there is real.

**When every cone with the sign condition is singular (Lemma E₂X).** By the criterion of Theorem
E₂(b), for n = 4 this means ξ₀ ∈ span σ for every such σ. It cannot happen when r vanishes on no
ray.

> **Lemma E₂X (two crossing lines) [P].** Let W be a free surface and r ∈ ℝⁿ ∖ 0 with
> r·v_ρ ≠ 0 for every ray ρ of Trop(W). Then the crossing lines span σ ∩ r^⊥ of the cones σ
> with the sign condition (r·v₁)(r·v₂) < 0 are not all the same line.
> * So for n = 4, at a smooth real point ξ₀ with R(ξ₀) = ℝr and r vanishing on no ray, some cone
>   σ with the sign condition has ξ₀ ∉ span σ. Then L(ξ₀)V_σ is invertible, and for schön W
>   Theorem E₂(b) gives exponential points, Zariski dense when Theorem Z_m applies. The same
>   holds on a component (type (S′)), through Lemma E₂′.

*Proof.*
1. **A rational perturbation.** Take r′ ∈ ℚⁿ so close to r that r′·v_ρ has the sign of r·v_ρ for
   every ray. Then r and r′ have the same cones with the sign condition. Trop(W) ∩ r′^⊥ consists
   of 0 and one ray w_σ(r′) := (r′·v₁)v₂ − (r′·v₂)v₁ ∈ relint σ for each such cone σ.
2. **A curve.** s^{r′} is a non-constant character on W, by freeness. So for generic c ∈ ℂ^× the
   fibre W ∩ {s^{r′} = c} is a curve. Each component Γ has Trop(Γ) ⊆ Trop(W) ∩ r′^⊥, and Trop(Γ)
   is a balanced 1-dimensional fan, with at least two rays.
3. **Two opposite rays.** Suppose all crossing lines are one line ℝx.
   * Each cone with the sign condition then contains x or −x in its relative interior. Distinct
     maximal cones have disjoint relative interiors, so there are at most two such cones, σ₊ ∋ x
     and σ₋ ∋ −x.
   * So Trop(Γ) ⊆ ℝ₊w₊ ∪ ℝ₊w₋ with w_± := w_{σ±}(r′). Balancing with at least two rays makes w₊
     and w₋ opposite, so w₊ ∈ span σ₊ ∩ span σ₋.
4. **Different spans.** If span σ₊ ≠ span σ₋, their intersection is at most a line ℓ₀. Then
   w₊(r′) ∈ ℓ₀ ∩ r′^⊥ is non-zero for every rational r′ near r, so ℓ₀ ⊆ r′^⊥ for an open set of
   r′. That is impossible.
5. **Equal spans.** Let span σ₊ = span σ₋ =: P. Then Trop(Γ) is the rational line
   P ∩ r′^⊥ =: ℝw(r′).
   * A character s^m with m·w(r′) = 0 has order 0 at every puncture of Γ, so it is constant on Γ.
     Hence Γ is a coset of the 1-dimensional torus T_{w(r′)}.
   * These curves sweep out W, so W is T_{w(r′)}-invariant.
   * Two choices of r′ give independent w(r′) ∈ P. So W is invariant under the 2-dimensional
     torus T_P, hence a coset of it, against freeness.
6. **n = 4.** The criterion of Theorem E₂(b) says that L(ξ₀)V_σ is singular iff span σ ∩ r^⊥ is
   the real kernel ℝξ₀. By steps 1–5 some cone with the sign condition has another crossing line.
   ∎

* For n = 4, item 2 of the `ASSEMBLY_E2.md` residue therefore needs r to vanish on a ray. Then
  (q-deg) must hold, and every cone with the sign condition, if there is one, must have ξ₀ in
  its span. There are at most two such cones, and they contain ±ξ₀ in their relative interiors.
* With zero rays, a perturbation of r gives them signs. The cones next to them then cross r′^⊥
  near ±v₀, so step 3 does not apply.
* No numerical check: the argument is tropical.

**A real tangent plane at an isolated real point (Lemma E₂τ).** For n = 4, dim R(ξ₀) = 2 says
only that T := T_{ξ₀}C is real. A component that is not real can have a real tangent plane at an
isolated real point, where it is tangent to its conjugate. There Lemma E₂ is blind at first
order, but C is not real near ξ₀, and the second order decides.

> **Lemma E₂τ (a real tangent plane) [P].** Let n = 4, let W be schön, and let ξ₀ be a smooth
> real point of C with dim R(ξ₀) = 2.
> * Choose A ∈ GL₂(ℂ) such that L := ∇G(ξ₀) is real, where G := A·F. Then
>   T_ℝ := ker_ℝ L = span(ξ₀, p) for some p ∈ ℝ⁴.
> * Let π_T: ℝ⁴ → ℝ⁴/T_ℝ be the projection, and let ν_I ∈ ℝ⁴/T_ℝ be the class with
>   Lν_I = Im ∇²G(ξ₀)(p, p).
>
> Then:
> * **(a)** ν_I is well defined up to a positive factor. It is 0 when C is real near ξ₀. In
>   general ν_I = 0 iff the curve ℙ(C) and its conjugate have the same 2-jet at [ξ₀].
> * **(b)** Let σ = cone(v₁, v₂) be a maximal cone with span σ ∩ T_ℝ = 0.
>   * If ν_I ∈ −relint π_T(σ), then σ carries isolated contacts ζ near the direction 2πiξ₀ with
>     −Re ζ ∈ relint σ. If ν_I ∈ relint π_T(σ), the same holds near −2πiξ₀.
>   * In both cases X × W has infinitely many exponential points (Theorem E_m), Zariski dense
>     when Theorem Z_m applies.
>   * If ν_I ∉ −π_T(σ), there are no such contacts on σ near 2πiξ₀; if ν_I ∉ π_T(σ), none near
>     −2πiξ₀.
> * **(c)** Suppose ν_I ≠ 0, ν_I lies on π_T of no ray, and some maximal cone has
>   span σ ∩ T_ℝ = 0 (for instance when no ray lies in T_ℝ, by Lemma EI). Then some cone
>   satisfies (b).
>
> The same holds on a component C′ through ξ₀ (type (S′)), with its own equations, as in Lemma
> E₂′.

*Proof.*
1. **First order.** G̃(ζ) := 2πi·G(ζ/2πi) are local equations of the cone C at 2πiξ₀, with
   ∇G̃(2πiξ₀) = L. Since L is real, LV_σ is invertible iff span σ ∩ T_ℝ = 0. Then for real θ
   near ξ₀, G̃(Vω + 2πiθ) = 0 has a unique root ω(θ) near 0, isolated and analytic in θ. Its
   first-order part −2πiMη, with η := θ − ξ₀ and M := (LV)^{−1}L real, is purely imaginary.
2. **Second order.** G̃(2πiξ₀ + h) = Lh + H(h, h)/4πi + O(|h|³), with H := ∇²G(ξ₀).
   * Put h = Vω + 2πiη. Its first-order part is h₁ = 2πiPη, where P := I − VM is the real
     projection onto T_ℝ along span σ. The second-order part of ω is −(LV)^{−1}H(h₁, h₁)/4πi.
   * Write Pη = αp + βξ₀. Euler's identity kills the ξ₀-part of H on T, so
     H(h₁, h₁) = −4π²α²H(p, p).
   * Hence **Re ω = πα²(LV)^{−1}Im H(p, p) + O(|η|³)**. Here (LV)^{−1}Im H(p, p) is the vector of
     coordinates of ν_I in the basis π_T(v₁), π_T(v₂).
3. **(b)** Adding multiples of v₁, v₂ to θ changes only Im ω, and scaling θ scales ω.
   * So the signs of Re ω depend on one coordinate τ of θ − ξ₀, transverse to span(σ) + ℝξ₀.
     Along it α = cτ with c ≠ 0, since Pu ∈ ℝξ₀ only for u ∈ span σ + ℝξ₀.
   * So Re ω = πc²τ²·(coordinates of ν_I) + O(τ³), for τ of either sign. This lies in the open
     negative orthant for small τ ≠ 0 iff ν_I ∈ −relint π_T(σ), and has a positive coordinate
     iff ν_I ∉ −π_T(σ).
   * Near −2πiξ₀ the contacts are the −ζ, so the sign flips. Theorems E_m and Z_m apply as in
     Lemma E₂.
4. **(c)** Push Trop(W) forward by π_T, with weights m_σ|det(π_T|span σ)|.
   * Crossing a wall π_T(ρ), the weighted count changes by the determinant of π_T(v_ρ) with the
     image of the balancing vector at ρ. That vector lies in ℝv_ρ, so the change is 0.
   * So the pushforward is ℝ² with a constant degree. The degree is positive, because some cone
     has det ≠ 0.
   * Hence ±ν_I, which avoid the images of the rays, lie in relint π_T(σ) for cones with
     det ≠ 0. Then (b) applies to one of them, with the sign that fits.
5. **(a)** A change B ∈ GL₂(ℝ) multiplies L and H by B, so ν_I does not change, and p ↦ cp
   scales it by c².
   * If C is real near ξ₀, G can be taken real, so H(p, p) is real.
   * In general −L^{−1}H(p, p) is the second fundamental form II(p, p) ∈ ℂ⁴/T of C on the real
     tangent vector p. That of the conjugate cone is its conjugate. So ν_I = 0 iff the two agree,
     that is, iff the two curves, which share the tangent line ℙ(T), have the same 2-jet.
6. **(S′).** As in step 7 of Lemma E₂ρ. ∎

* **Where it applies.** For n = 4, a component C′ that is not real has dim R′(ξ₀) = 2 exactly
  where ℙ(C′) is tangent to its conjugate, at isolated points. Lemma E₂τ gives E_m charts there,
  with density by Theorem Z_m and without Gallinaro's theorem. The exceptions are ν_I = 0, ν_I on
  π_T of a ray, or every cone meeting T_ℝ.
* **Rational vectors.** Nothing uses irrationality, so this holds for s ≥ 1 too. At such points
  the coincidence charts of §§3–4b, BC₂ included, are needed only in those exceptional cases.
* **Summary for n = 4.** At a smooth real point of a component that is not real near it, E_m
  charts exist except under second-order degeneracies:
  * (q-deg), when dim R = 1 (Lemmas E₂ρ and E₂X);
  * ν_I = 0, or ν_I on π_T of a ray, or every cone meeting T_ℝ, when dim R = 2 (Lemma E₂τ).
    *Since then:* ν_I = 0 is not an exception: Lemma E₂τ⁺ below uses the first jet in which the
    curve and its conjugate differ. And ν_k on π_T of a ray is an exception only if the next
    order μ lies on the same line (Lemma E₂τ′). *Since then:* Lemma E₂π (§2b) decides every
    order, for both dim R = 1 and dim R = 2. What is left is (P), a real projected branch, or a
    flat star at the ray.
  The other charts of §§3–4b are needed only at components that are real near their real points
  (T1), and in those degenerate cases.
* `num/e2tau_check.py` (§5) checks the law at all nine cones of a product of lines, the degree,
  and the points at the five good cones, with a control.

**Past the second order (Lemma E₂τ⁺).** When ν_I = 0 the two tangent curves share the 2-jet, but
they are different curves, so their jets differ at some finite order. The first order at which
they differ decides, in the same way.

> **Lemma E₂τ⁺ (the first jet that differs from the conjugate) [P].** Let n = 4, let W be schön,
> and let ξ₀ be a smooth real point of C with dim R(ξ₀) = 2, on a component C′ that is not real,
> along which C is generically reduced. Let N be a real complement of T_ℝ = span(ξ₀, p). Near ξ₀
> write C′ as the graph {ξ₀ + t + g(t)} over T := T_ℝ ⊗ ℂ, with g holomorphic with values in
> N ⊗ ℂ, and let g_j be its homogeneous part of degree j.
> * Let k be the least j with g_j not real. It is finite, and k = 2 iff ν_I ≠ 0.
> * Put ν_k := Im g_k(p) ∈ N ≅ ℝ⁴/T_ℝ. It is non-zero, well defined up to a positive factor if k
>   is even and up to a non-zero real factor if k is odd.
>
> Let σ = cone(v₁, v₂) be a maximal cone with span σ ∩ T_ℝ = 0. Then:
> * **(a)** For θ = ξ₀ + η with η small and real, the root near 0 satisfies
>   Re ω = −2πα^k·(coordinates of ν_k in π_T(v₁), π_T(v₂)) + O(|η|^{k+1}), where α is the
>   p-coefficient of Pη, with P the projection onto T_ℝ along span σ.
> * **(b)** If k is even, σ carries isolated contacts near 2πiξ₀ with −Re ζ ∈ relint σ iff
>   ν_k ∈ relint π_T(σ), and near −2πiξ₀ iff −ν_k ∈ relint π_T(σ). If k is odd, it carries them
>   near both iff ν_k or −ν_k lies in relint π_T(σ). Then X × W has infinitely many exponential
>   points (Theorem E_m), Zariski dense when Theorem Z_m applies.
> * **(c)** If ν_k lies on π_T of no ray and some maximal cone has span σ ∩ T_ℝ = 0, some cone
>   satisfies (b).
>
> For k = 2 this is Lemma E₂τ, with ν₂ = −ν_I/2. The same holds on a component C′ through ξ₀
> (type (S′)), as in Lemma E₂′.

*Proof.*
1. **k is finite.** The conjugate C̄′ is the graph of ḡ(t) := conj(g(t̄)), and g_j is real iff
   ḡ_j = g_j. If all g_j were real, C′ and C̄′ would have the same germ at ξ₀, so C′ = C̄′. A
   change of the real complement N changes g by a real coordinate change, which keeps the g_j
   real; so k does not depend on N.
2. **Homogeneity.** Since C′ is a cone, g(βξ₀ + αp) = (1 + β)g(αp/(1 + β)). The part of degree k
   of the right side is α^kg_k(p) plus terms built from the real g_j(p), j < k. So
   Im g_k(βξ₀ + αp) = α^k ν_k, and ν_k ≠ 0 since g_k is not real. Scaling p by c scales ν_k by
   c^k, and adding a multiple of ξ₀ to p does not change it.
3. **The contact condition.** Points of C′ near 2πiξ₀ are ζ = 2πi(ξ₀ + t + g(t)), with
   Re ζ = −2π Im(t + g(t)). Since span σ ⊕ T_ℝ = ℝ⁴, span σ is the graph {n + Λn : n ∈ N} of a
   linear map Λ: N → T_ℝ. So Re ζ ∈ span σ iff Im t = Λ Im g(t).
4. **Solving it.** Write t = a + ib with a, b ∈ T_ℝ. For j < k, g_j has real coefficients, so
   Im g_j(a + ib) = j·g_j(a, …, a, b) + O(|a|^{j−3}|b|³), which is O(|a||b|) since j ≥ 2. Also
   Im g_k(a + ib) = Im g_k(a) + O(|a|^{k−1}|b|), and the terms of degree > k are O(|a|^{k+1}) for
   |b| ≤ |a|.
   * So b ↦ Λ Im g(a + ib) is a contraction near 0, and the condition has a unique small
     solution b = Λ Im g_k(a) + O(|a|^{k+1}).
   * Then Re ζ = −2π(b + Im g(t)) = −2π(I + Λ)Im g(t), and Im g(t) = Im g_k(a) + O(|a|^{k+1}).
     Since (I + Λ)n ≡ n mod T_ℝ, the coordinates of Re ζ in v₁, v₂ are −2π times those of
     Im g_k(a) = α_a^kν_k, by step 2, where α_a is the p-coefficient of a.
5. **α.** ζ = V_σω + 2πiθ gives θ − ξ₀ = Re(t + g(t)) − V_σ Im ω/2π, so
   P(θ − ξ₀) = a + P Re g(t) = a + O(|a|²), and α_a = α + O(|η|²). This gives (a). As in Lemma
   E₂, span σ ∩ T_ℝ = 0 makes L(ξ₀)V_σ invertible, so the root near 0 is unique and isolated.
6. **(b)** As in step 3 of Lemma E₂τ, α = cτ with c ≠ 0 along a direction transverse to
   span σ + ℝξ₀, and α^k has a fixed sign if k is even and both signs if k is odd. Near −2πiξ₀
   the contacts are the −ζ. Theorems E_m and Z_m apply as in Lemma E₂.
7. **(c)** As in step 4 of Lemma E₂τ. **k = 2:** g₂(p) = −½L_N^{−1}H(p, p), with L_N := L|_N, and
   L is real, so ν₂ is the class of −½L^{−1} Im H(p, p) = −ν_I/2. ∎

* **What it changes.** The exception ν_I = 0 of Lemma E₂τ is gone. What is left at such points is
  ν_k on π_T of a ray, or every cone meeting T_ℝ. Lemma E₂κ for m = 1 covers flexes, where the
  first non-zero c̄_j is not real; Lemma E₂τ⁺ also covers real coefficients before the first
  non-real one, which E₂κ leaves as its degenerate case. *Since then:* ν_k on π_T of a ray is
  decided by Lemma E₂π (§2b), unless the branch projected from that ray is real or the star
  there is flat.
* `num/e2tauplus_check.py` (§5) checks k = 3 and k = 4.

> **Lemma E₂τ′ (a leading direction on the image of a ray) [P].** In the setting of Lemma E₂τ⁺,
> suppose ν_k = c·π_T(v_ρ) with c ≠ 0, for a ray ρ of Trop(W). Represent ν_k in N, define
> Λν_k ∈ T_ℝ by ν_k + Λν_k = cv_ρ, and put
> μ := Im g_{k+1}(p) + 2 Re g₂(p, Λν_k) ∈ N ≅ ℝ⁴/T_ℝ.
> If μ does not lie on the line ℝ·π_T(v_ρ), every maximal cone σ ∋ ρ with span σ ∩ T_ℝ = 0
> carries isolated contacts, near 2πiξ₀ or near −2πiξ₀, with −Re ζ ∈ relint σ. So X × W has
> infinitely many exponential points, Zariski dense when Theorem Z_m applies.

*Proof.*
1. **One more order.** In step 4 of Lemma E₂τ⁺, Im g_j(a + ib) = Im g_j(a) + j Re g_j(a, …, a, b)
   + O(|a|^{j−2}|b|²). With b = O(|a|^k), the part of Im g(t) of order k + 1 is
   Im g_{k+1}(a) + 2 Re g₂(a, b_k), where b_k := Λ_σ Im g_k(a) is the part of b of order k.
2. **It does not depend on σ.** For σ ∋ ρ the lift of ν_k to span σ is cv_ρ, so
   Λ_σν_k = Λν_k and b_k = α_a^kΛν_k.
   * By homogeneity g₂(ξ₀, ·) = 0 on T, so g₂(a, b_k) = α_a^{k+1}g₂(p, Λν_k).
   * The terms of order k + 1 in Im g_{k+1}(a) other than α_a^{k+1} Im g_{k+1}(p) come from the
     factor 1 + β of step 2 there, and are multiples of ν_k.
   * So Im g(t) ≡ α_a^kν_k(1 + O(|η|)) + α_a^{k+1}μ + O(|η|^{k+2}) mod T_ℝ.
3. **Coordinates.** Write μ = a_σπ_T(v_ρ) + b_σπ_T(v) for σ = cone(v_ρ, v). Then b_σ ≠ 0, and
   by step 4 of Lemma E₂τ⁺
   Re ω = −2π(α^kc + O(|η|^{k+1}), α^{k+1}b_σ + O(|η|^{k+2})).
4. **The sign.** Along a direction transverse to span σ + ℝξ₀, α takes both signs (step 3 of
   Lemma E₂τ). For the sign of α with sign(α^kc) = sign(α^{k+1}b_σ), that is sign α = sign(cb_σ),
   both coordinates have one sign. If it is negative these are contacts near 2πiξ₀; if it is
   positive, their negatives are contacts near −2πiξ₀. They are isolated, as in Lemma E₂τ⁺. ∎

* So the exception "ν_k on π_T of a ray" of Lemma E₂τ⁺ is left only when μ lies on the same line,
  or every cone at the ray meets T_ℝ. Cones not at the ray may contain ±ν_k anyway. *Since
  then:* Lemma E₂π (§2b) continues to every order: the first non-real coefficient of the branch
  projected from the ray decides, and only a real projection or a flat star is left.
* `num/e2tauray_check.py` (§5) checks k = 3 with ν₃ on π_T(e₁): all three cones at e₁ get
  contacts, two near 2πiξ₀ and one near −2πiξ₀, as the signs of b_σ predict.

**What this leaves of the imaginary regime.**
* Theorem E₂ needs only a smooth real point whose row space is not real. So the charts of §§3–4b
  are needed only in two situations:
  * **(T1) Real type.** The component of C through ξ₀ is defined over ℝ, and its real points have
    full dimension n − 2.
  * **(T2) A rank-one real part with every sign change through r^⊥.** R = ℝr, but every maximal
    cone of Trop(W) has r ≥ 0 or r ≤ 0 on it. This includes rational r = q when the coincidence
    ray of Lemma B and its neighbours (all in q^⊥, Lemma C) carry every sign change.
    *Since then:* for n = 4, Lemma E₂ρ gives E_m charts in (T2) too, unless (q-deg), and Lemma
    E₂π (§2b) shrinks (q-deg) to (P).
  * *Correction:* the list also needs **(T3) a real tangent plane at an isolated real point.**
    dim R(ξ₀) = 2, but the component is not real near ξ₀. Corollary GG applies there [Gal], and
    for n = 4 Lemma E₂τ gives E_m charts unless ν_I degenerates. *Since then:* by Lemma E₂τ⁺,
    unless ν_k lies on π_T of a ray or every cone meets T_ℝ; and by Lemma E₂π, in the first
    case, unless the branch projected from that ray is real or its star is flat.
* In real type with a rational coincidence of rank one, L₂′ is real modulo q. So G lies in a
  real line: **real type is exactly where case (γ) lives.** Cases (α) and (β) of Theorem LS₂
  occur only in (T2), and for n = 4 they are needed only under (q-deg) (Lemma E₂ρ).
* With no rational coincidence, real type is a Kronecker problem: the real part asks that
  −Re c lie in the image of the amoeba of W under the real map L, which is GENERAL_V's Lemma
  H_e.
* **Real type in more detail.** Up to GL₂(ℂ), L = ΛG with G real.
  * *s = 0:* Corollary GG of `BOUNDARY_EAC.md` applies with (E) alone. Gallinaro's theorem
    handles ker L × W whenever the row space contains no rational vector, real or not. (Corollary
    GK3, via Lemma H_e, is an older route that needs transversality conditions.)
  * *s = 1:* this is case (γ), with r(ξ) the normal of the real locus Σ inside the hyperplane
    q^⊥ ⊇ Σ. As ξ moves on Σ, the sign condition at the corners of a coincidence curve D is tested
    against the Gauss image of Σ. So the corner chart can fail at every ξ only if that Gauss
    image lies in the closed "bad" cones {r : (r·v_ρ)(r·v_{ρ_j}) ≥ 0 for all corners j} of every
    coincidence curve D. That forces D·D < 0 for each D (Corollary BC), and it always happens
    when Σ is a plane. *Superseded:* Theorem GC (§4a) shows the bad set is contained in
    N_q ∪ ⋃v_{D_i}^⊥, so under (E) a good corner, or case (α), exists at every ξ.
  * *s = 2:* Theorem BC₂.
* **Higher-dimensional W.** Lemma E₂ and its proof hold verbatim for dim W = m, with σ an
  m-dimensional cone and Gordan's alternative in ℝ^m. The condition is that no non-zero real
  vector of the row space is ≥ 0 on σ.
  * The existence argument of Theorem E₂(b) also works when dim R = 1, through codimension-one
    connectivity.
  * ~~For 2 ≤ dim R ≤ m − 1, one needs a maximal cone whose rays positively span R* after
    projection. That needs a degree argument, which is not done here.~~ *Since then:* Lemma E_m(c)
    below, by a stable intersection.

> **Lemma E_m(c) (a Gordan cone for 1 ≤ dim R ≤ m − 1) [P].** Let F := Trop(W), of pure dimension
> m, and R ⊆ ℝⁿ a subspace of dimension ρ with 1 ≤ ρ ≤ m − 1. Put P := R^⊥, of dimension n − ρ.
> Assume:
> * **(SI)** the stable intersection F·P is non-zero;
> * **(gen)** P meets the union of the cones of F of dimension < m in a set of dimension < m − ρ.
>
> Then some maximal cone σ of F satisfies Gordan's condition for R: no non-zero r ∈ R has
> r·v ≥ 0 for all v ∈ σ. Moreover span σ + P = ℝⁿ.

*Proof.*
* **Gordan's condition as a crossing.** Let p: ℝⁿ → R* be restriction of linear forms, with
  kernel P. For a simplicial cone σ, "no non-zero r ∈ R is ≥ 0 on σ" says that the closed convex
  cone p(σ) has dual {0}, that is, p(σ) = R*.
  * For simplicial σ this holds iff P meets relint σ and p(span σ) = R*. The second condition is
    span σ + P = ℝⁿ.
* **The stable intersection.** F·P is a balanced weighted fan of pure dimension m − ρ ≥ 1,
  supported on F ∩ P. By (SI) its support is non-empty, so it has dimension m − ρ.
  * By (gen), it is not contained in the cones of F of dimension < m. So it meets relint σ for
    some maximal cone σ, at a point x where σ ∩ P has dimension m − ρ.
  * Then dim(span σ ∩ P) = m − ρ, so dim(span σ + P) = m + (n − ρ) − (m − ρ) = n.
* Both conditions of the first step hold for this σ. ∎

* **ρ = 1.** P = r^⊥. (gen) says that r vanishes on no ray, as in Theorem E₂(b), and (SI) holds
  because a balanced fan meets both sides of a hyperplane. So Lemma E_m(c) contains the existence
  part of Theorem E₂(b).
* **When (SI) holds.** For rational R it says that the characters s^r, r ∈ R ∩ ℤⁿ, are
  algebraically independent on W. Indeed F·P is then the tropicalization of W ∩ g·T_P for generic
  g, and this intersection is non-empty exactly when W → (ℂ^×)ⁿ/T_P is dominant.
  * For real R the stable intersection is given by the fan displacement rule, with the
    multiplicities w_σ·|det| of the real pushforward used in Lemma X₂ (`SURFACE_FIBRES.md` §5).
  * (SI) is then a finite non-degeneracy condition on P. I do not claim that it follows from the
    rational case by approximation.
* **When (gen) fails.** P then meets a lower-dimensional cone in dimension ≥ m − ρ. That is the
  higher-dimensional form of (T2), where every sign change passes through rays in r^⊥; Lemma Q
  shows that it occurs at omitted rational coincidences.
* **With Lemma E₂.** If moreover L(ξ₀)V_σ is invertible at the cone of Lemma E_m(c), Theorem E_m
  applies near the direction ξ₀, and Theorem Z_m gives density (X free, C generically reduced
  along the component). For non-products, replace Trop(W) by the fibre fan Σ and Theorem E_m by
  Theorem KGER (`SURFACE_FIBRES.md` §3).
* `num/e2_check.py` (§5) checks Lemma E₂ in two cases, with a control:
  * n = 5 with R = 0;
  * n = 4 with R = ℝr and the sign condition;
  * the control, n = 4 against the sign condition, where no direction works at first order.

### 2b. Real points singular in C (Lemmas E₂′ and TC)

After Corollary W′ (ROADMAP §4.4) and Theorem PS, the imaginary regime needs new charts only
when every component of C has real points and all of them are singular points of C.
* This happens for instance for real X whose cone has a pair of complex-conjugate components: a
  real point of one of them lies on the other.
* Two observations deal with most such points.
  * Lemma E₂ uses only local equations of the component through the point.
  * At a point that is singular on its component, the tangent cone can take the component's
    place.

> **Lemma E₂′ (Lemma E₂ on a component) [P].** Let C′ be an irreducible component of C, and
> ξ₀ ≠ 0 a real point at which C′ is smooth; C itself may be singular there. Let L′ be a 2 × n
> matrix whose rows span the conormal space of C′ at ξ₀, and put R′ := (row space of L′) ∩ ℝⁿ.
> Let σ = cone(v₁, v₂) be a maximal cone of Trop(W), regular for W, with L′V_σ invertible.
> Suppose no non-zero r ∈ R′ has r·v₁ ≥ 0 and r·v₂ ≥ 0. Then X × W has infinitely many
> exponential points, at contacts on C′ near the direction ξ₀. They are Zariski dense when
> Theorem Z_m applies there (X free, and C generically reduced along C′).
> * If R′ = 0, the hypothesis is only that L′V_σ is invertible.
> * If R′ = ℝr and r·v_ρ ≠ 0 for every ray ρ, some maximal cone satisfies the sign condition
>   (r·v₁)(r·v₂) < 0, by the proof of Theorem E₂(b).

*Proof.*
1. **The component's equations.** Near 2πiξ₀, C′ = {g = 0} for two homogeneous elements
   g = (g₁, g₂) of the ideal of C′ with independent differentials there, and we may take
   L′ = Dg(ξ₀). Run steps 1–4 of Lemma E₂ with g in place of F. This gives θ := ξ₀ + εη and a
   root ω(εη) of g(Vω + 2πiθ) = 0 with Re ω(εη) in the open negative orthant.
2. **The contact avoids the other components.**
   * For η in an open set and small ε > 0, the contacts ζ := Vω(εη) + 2πiθ fill an open piece of
     M_σ := {ζ ∈ C′ : Re ζ ∈ span_ℝ σ}.
   * Since L′V_σ is invertible, T_ζC′ ∩ span_ℂ σ = 0. So if w and iw both lie in T_ζM_σ, then
     w ∈ span_ℂ σ, and w = 0. Thus M_σ is totally real, of real dimension n − 2 = dim_ℂ C′.
   * A maximal totally real submanifold is Zariski dense in C′. So for generic η the contact
     avoids the other components of C, the singular locus of C′, and the points where C is
     non-reduced beyond its generic multiplicity along C′.
3. **The leading system.** Near such a contact, C = C′ as sets.
   * So F(Vω + 2πiθ) = 0 has the same root, isolated, and simple if C is reduced along C′.
   * Theorem E_m (GER), which needs only an isolated root, applies after θ is perturbed to a
     rational value.
   * Theorem Z_m gives density under its conditions (d) and (e). ∎

* **Non-products.** The same argument works with Lemma E₂ for general V (`GENERAL_V.md` §5a), with
  TRI at the contact in place of the regular end. This is written out in `SURFACE_FIBRES.md` §3
  (Theorem E₂_V, Lemmas E₂′_V and TC_V), with the fibre fan Σ and Theorem KGER, and density by
  Lemma ZR_V.
* **Example.** Take n = 4, F₁ = y₁² + y₂² and F₂ = y₃² − y₄².
  * C is the union of the four planes {y₁ = ±iy₂, y₃ = ±y₄}. Its real points are the lines
    ℝ(0, 0, 1, ±1), and each lies on two of the planes.
  * So C has no smooth real point, and every component has real points: neither Theorem PS nor
    Corollary W′ applies.
  * On C′ = {y₁ + iy₂ = 0, y₃ = y₄}, R′ = ℝ(e₃ − e₄). A cone with (r·v₁)(r·v₂) < 0 and L′V_σ
    invertible gives points.
  * `num/e2c_check.py` (a) checks this, for real X, together with a control cone that violates the
    sign condition. On the control cone Re ω₁ = −Re ω₂ exactly.

**Real points singular on their component.**
* Let ξ₀ ≠ 0 be a real point of C′. Since C′ is a cone, its tangent cone at 2πiξ₀ contains the
  line ℂξ₀ and is invariant under translation along it.
* Write Q := TC_{2πiξ₀}(C′)/ℂξ₀ ⊆ ℂⁿ/ℂξ₀. It is a cone of pure dimension n − 3.
* Let π: ℝⁿ → ℝⁿ/ℝξ₀ be the quotient map. Suppose ξ₀ lies in the span of no cone of Trop(W). Then
  π_*Trop(W) is a balanced fan of dimension 2, that is, of codimension n − 3 = dim Q.

> **Lemma TC (contacts from the tangent cone) [P].** In this setting, let Q₁ be a component of
> Q_red along which Q is generically reduced. Suppose Q₁ has a **non-degenerate contact** with
> π_*Trop(W): a point w̄ of Q₁, smooth on Q₁, off the other components of Q and with Q reduced
> there, such that Re w̄ lies in the relative interior of π(σ) for a maximal cone σ of Trop(W)
> and Q₁ meets w̄ + span_ℂ π(σ) transversally at w̄. Then C′ has a
> non-degenerate contact near the direction ξ₀. If W has a regular end along σ, X × W has
> infinitely many exponential points there, by Theorem E_m.
> * Such a contact exists for almost every linear position of X as soon as Q₁ has no real
>   points. This follows from Theorem W in ℂⁿ/ℂξ₀ (codimension n − 3) and Lemma W⇒I, applied to
>   the linear maps that fix ξ₀; these induce every linear map of the quotient.

*Proof.*
1. **Lift.**
   * Lifts of w̄ to TC := TC_{2πiξ₀}(C′) differ by ℂξ₀, and adding cξ₀ changes the real part by
     Re(c)ξ₀.
   * π is injective on span_ℝ σ, so exactly one real shift gives a lift w′ with
     Re w′ ∈ relint σ.
   * Transversality passes to TC: T_{w′}TC + span_ℂ σ = ℂⁿ, because T_{w′}TC ⊇ ℂξ₀ and
     ξ₀ ∉ span_ℝ σ.
2. **Deformation to the tangent cone.**
   * The dilations C′_ε := ε^{−1}(C′ − 2πiξ₀) form a flat family over ε, whose fibre at ε = 0
     is TC as a scheme (Fulton, *Intersection theory*, Ch. 5).
   * Near w′ the special fibre is smooth and reduced. So the family is smooth there, and C′_ε is
     C¹-close to TC near w′ for small ε.
3. **Persistence.**
   * A transversal intersection of TC with w′ + span_ℂ σ persists to C′_ε, and so does the open
     condition Re w ∈ relint σ.
   * So C′_ε has a point w_ε near w′ with Re w_ε ∈ relint σ, isolated in
     C′_ε ∩ (w_ε + span_ℂ σ).
   * Then ζ_ε := 2πiξ₀ + εw_ε ∈ C′ has Re ζ_ε = ε·Re w_ε ∈ relint σ, and it is isolated in
     C′ ∩ (ζ_ε + span_ℂ σ). That is a non-degenerate contact.
   * As in step 2 of Lemma E₂′, a generic choice puts it off the other components of C.
4. Theorem E_m applies at ζ_ε, as in step 3 of Lemma E₂′. ∎

* **Smooth points.** If C′ is smooth at ξ₀, then Q = T_{ξ₀}C′/ℂξ₀ is linear, and Lemma TC is
  Lemma E₂′. The sign condition is then the explicit form of the contact.
* **Iterating.** If Q₁ has real points, apply the same argument to Q₁ at one of them, in ℂⁿ/ℂξ₀
  and with the fan π_*Trop(W).
  * Each step removes one real direction and lowers the dimension by one.
  * The process stops at a cone without real points, or at a complexified real subspace.
  * In the first case Theorem W gives a contact, and Lemma TC, applied back up the chain, gives a
    contact of C′.
  * In the second case the data are of real type at first order, where Lemma E₂ shows that
    Re ω ≡ 0 to first order.
* **Example.** Take n = 5, F₁ = y₁² + y₂² + y₃² and F₂ = y₄y₅.
  * The component C′ = {y₁² + y₂² + y₃² = 0, y₄ = 0} has real points only on the line ℝe₅, and it
    is singular there.
  * Its tangent cone at e₅ is C′ itself, and Q = {y₁² + y₂² + y₃² = 0, y₄ = 0} ⊆ ℂ⁴ has no real
    points, with Re Q = {a₄ = 0}.
  * So a maximal cone of Trop(W) on which a₄ changes sign gives a contact. By freeness such a cone
    exists, by the argument of Theorem E₂(b).
  * `num/e2c_check.py` (b) checks this.
* **Higher-dimensional W.** Both lemmas hold for dim W = m with σ m-dimensional, as Lemma E₂ does;
  Lemma TC then uses Theorem W in codimension n − m − 1.

**Branches (Lemma E₂β).** For n = 4, ℙ(C′) is a curve, and at a real point [ξ₀] it has finitely
many analytic branches. The lemmas of §2a are local computations on a smooth cone germ, so they
apply branch by branch. A singular branch still gives the first order, through its tangent plane.

> **Lemma E₂β (branches at a real point) [P].** Let n = 4, let W be schön, and let ξ₀ ≠ 0 be a
> real point of a component C′ along which C is generically reduced. Let B be a branch of the
> curve ℙ(C′) at [ξ₀] with B ≠ B̄; if C′ is not real, every branch is of this kind.
> * Let S be the cone over B, and T_B its tangent plane at ξ₀, spanned by ξ₀ and the tangent line
>   of B. Let L_B be a 2 × 4 matrix with kernel T_B, and R_B := (row space of L_B) ∩ ℝ⁴.
>
> Then:
> * **(a) First order.** Suppose R_B = ℝr_B and r_B vanishes on no ray. Then some cone σ with
>   the sign condition for r_B has ξ₀ ∉ span σ, and S carries isolated contacts of C near the
>   direction 2πiξ₀ with −Re ζ ∈ relint σ. So X × W has infinitely many exponential points,
>   Zariski dense when Theorem Z_m applies. B may be singular.
> * **(b) Second order.** If B is smooth, Lemmas E₂ρ and E₂τ hold with the local equations of the
>   smooth cone germ S in place of those of C.
>
> So Lemma E₂′, for C′ smooth at ξ₀, extends to every branch. For n = 4, Lemma TC holds without
> its reducedness hypothesis.

*Proof.*
1. **Contacts on S are isolated contacts of C.** A contact with −Re ζ ∈ relint σ has
   Re ζ ∉ ℝξ₀, so it lies in S ∖ ℂξ₀.
   * Near ξ₀ that set consists of smooth points of C′ off the other branches. Where
     T_ζS ∩ span_ℂ σ = 0, the root of F(Vω + 2πiθ) = 0 at ζ is isolated, since C is reduced at
     generic such ζ.
   * The good contacts form an open subset of the totally real M_σ ∩ S, which is Zariski dense
     in C′. So, as in step 2 of Lemma E₂′, they avoid the other components and the non-reduced
     locus, and Theorems E_m and Z_m apply.
2. **(b)** If B is smooth, S is a smooth surface germ at ξ₀, invariant under scaling, with local
   equations g and dg(ξ₀) = L_B.
   * For G = A·g, G̃(ζ) := 2πi·G(ζ/2πi) vanishes on S near 2πiξ₀.
   * The second fundamental form of S at ξ₀ kills ξ₀. For a curve c in S through ξ₀ the surface
     (λ, s) ↦ λc(s) lies in S, and its mixed derivative c′(0) is tangent.
   * These are the only properties of F that the proofs of Lemmas E₂, E₂ρ and E₂τ use; Euler's
     identity served for the second. Near 2πiξ₀, T_ζS is close to T_B, so the transversality
     of step 1 holds.
3. **(a)** If B is smooth, this is Theorem E₂(b) for S, with Lemma E₂X for r_B, and step 1.
   Otherwise take a Puiseux parametrisation [ξ₀ + φ(t)] of B, with φ(t) = t^mτ + O(t^{m+1}) and
   τ ∉ ℂξ₀.
   * Steps 1–4 of Lemma E₂ for T_B, with Lemma E₂X, give θ = ξ₀ + εη and a point
     h₁ = aξ₀ + bτ ∈ T_B of span_ℂ σ + 2πiη, with Re h₁ ∈ −relint σ and T_B ∩ span_ℂ σ = 0.
     Since ξ₀ ∉ span σ, b ≠ 0.
   * The dilations ε^{−1}(S − 2πiξ₀) near h₁ are m sheets, given by the m roots
     t ≈ (εb/2πi)^{1/m}. Each is a graph over T_B, C¹-close to it on compact sets with b ≠ 0,
     since the terms of φ beyond t^mτ contribute O(ε^{1/m}).
   * So step 3 of Lemma TC runs on each sheet. The transversal intersection with
     span_ℂ σ + 2πiη persists, with real part in −relint σ, and step 1 applies. ∎

* **Type (T) for n = 4.** At a component whose real points are all singular on it, every branch
  at every real point has B ≠ B̄: a real branch would carry smooth real points nearby. So such a
  component is existence-good unless, at every real point, every branch has degenerate data:
  * R_B = ℝr_B with r_B vanishing on a ray, and (q-deg) for (S, r_B) if B is smooth;
  * or dim R_B = 2 (a real tangent line), and ν_I degenerate if B is smooth;
  * or B singular with either of these first-order degeneracies.
* **Not done.** The second order on a singular branch. There the next Puiseux term decides, and
  the m roots of unity give m candidate directions. *Since then:* Lemma E₂κ below does this
  for a real tangent line. ~~The zero-ray case at a singular branch is still open.~~ *Since
  then:* Lemma E₂π below, with κ ∉ ℝ and m ≥ 2.
* `num/e2beta_check.py` (§5) checks (a) at an A₂ cusp with a non-real tangent line, where the
  tangent cone is a double plane, so Lemma TC as stated does not apply.

**A singular branch with a real tangent line (Lemma E₂κ).** Put t = ρ|s|^{1/m} with s real.
For m ≥ 2 the root ρ can be non-real, and then even a real branch contributes. At a real cusp
y² = x³, the side x < 0 consists of non-real points of the real curve, and they give contacts.

> **Lemma E₂κ (a singular branch with a real tangent line) [P].** Let n = 4, let W be schön,
> and let ξ₀ ≠ 0 be a real point of a component C′ along which C is generically reduced. Let B be
> a branch of ℙ(C′) at [ξ₀], of multiplicity m ≥ 1, whose tangent line is real. B itself may be
> real.
> * Let T_ℝ := span_ℝ(ξ₀, τ) be the real tangent plane of the cone over B, and
>   π_T: ℝ⁴ → ℝ⁴/T_ℝ the projection.
> * Take a Puiseux parametrisation [ξ₀ + φ(t)] of B with φ(t) = t^mτ + Σ_{j>m} c_jt^j and τ
>   real. Let c̄_j be the class of c_j in ℂ⁴/T_ℂ = (ℝ⁴/T_ℝ) ⊗ ℂ.
> * Let j₁ be the least j > m with c̄_j ≠ 0. For each 2m-th root of unity ρ put
>   d_ρ := Im(ρ^{j₁}c̄_{j₁}) ∈ ℝ⁴/T_ℝ.
>
> Then:
> * **(a)** Let σ be a maximal cone with span σ ∩ T_ℝ = 0.
>   * If d_ρ ∈ relint π_T(σ) for some ρ, then σ carries isolated contacts near the direction
>     2πiξ₀ with −Re ζ ∈ relint σ. If −d_ρ ∈ relint π_T(σ), the same holds near −2πiξ₀.
>   * Then X × W has infinitely many exponential points, Zariski dense when Theorem Z_m applies.
> * **(b)** Suppose some d_ρ ≠ 0 lies on π_T of no ray, and some maximal cone has
>   span σ ∩ T_ℝ = 0. Then some cone satisfies (a).
> * **(c)** All d_ρ vanish only when m | j₁ and c̄_{j₁} is real. For a real branch, c̄_{j₁} is real
>   and d_ρ = Im(ρ^{j₁})·c̄_{j₁}, which is non-zero for some ρ as soon as m ∤ j₁. For a real cusp
>   y² = x³, m = 2, j₁ = 3 and d_{±i} = ∓c̄₃. *Since then:* Lemma E₂κ⁺ below treats case (c).

*Proof.*
1. **The contact condition.** Points of the cone S over B near 2πiξ₀ are
   ζ = 2πi(1 + μ)(ξ₀ + φ(t)) with μ and t small. Then
   −Re ζ/2π = (Im μ)ξ₀ + Im((1 + μ)φ(t)).
   * Write ℝ⁴ = T_ℝ ⊕ span σ. The condition Re ζ ∈ span σ says that the T_ℝ-component vanishes.
2. **Solving it.** Put t = ρ|s|^{1/m}(1 + δ) with ρ^{2m} = 1 and s := ρ^m|s| real, so that
   t^m = s(1 + δ)^m.
   * The ξ₀- and τ-components of the T_ℝ-part are Im μ + O(|s|^{(m+1)/m}) and
     s(Im μ + m Im δ) + O(|s|^{(m+1)/m}).
   * By the implicit function theorem they vanish for unique small Im μ = O(|s|^{(m+1)/m}) and
     Im δ = O(|s|^{1/m}). Re μ (scaling) and Re δ (reparametrisation) stay free.
3. **The leading term.** The span σ-component of −Re ζ/2π is Σ_{j>m} Im((1 + μ)c̄_jt^j). The terms
   with j < j₁ vanish, since c̄_j = 0 there. The corrections from μ and δ are
   O(|s|^{(j₁+1)/m}). So it equals |s|^{j₁/m}d_ρ + O(|s|^{(j₁+1)/m}).
   * Hence Re ζ lies in −relint σ for small |s| iff d_ρ ∈ relint π_T(σ). Near −2πiξ₀ the
     contacts are the −ζ, so the sign flips.
4. **Isolated contacts.** For t ≠ 0, S is smooth at ζ, and T_ζS = span(ξ₀ + φ(t), φ′(t)) tends to
   T_ℝ ⊗ ℂ, which meets span_ℂ σ only in 0. So the contacts are isolated, and step 1 of Lemma E₂β
   applies.
5. **(b)** As in step 4 of Lemma E₂τ: the pushforward of Trop(W) by π_T is ℝ² with a positive
   degree, so d_ρ or −d_ρ, off the images of the rays, lies in relint π_T(σ) for a cone with
   span σ ∩ T_ℝ = 0.
6. **(c)** Im(ρ^jc̄) = 0 for all ρ iff ρ^jc̄ is real for all 2m-th roots ρ. That forces c̄ real and
   ρ^j = ±1 for all ρ, that is, m | j. ∎

* **m = 1.** For a smooth branch, j₁ = 2 unless [ξ₀] is a flex. Then d_{±1} = Im c̄₂ = −ν_I/2, since
  II(τ, τ) = 2c̄₂. So (a) is Lemma E₂τ(b) on the branch.
  * At a flex, j₁ ≥ 3, and for odd j₁ the two roots give d_{±1} = ±Im c̄_{j₁}. So Lemma E₂τ
    extends to flexes, with both signs available.
* **Real components.** Lemma E₂ step 5 (Re ω ≡ 0 to all orders) concerns smooth real points. A
  real component with a real singular point, whose real branch has m ∤ j₁, gets E_m charts at
  that point by (b), with density by Theorem Z_m and without Gallinaro's theorem. An ordinary
  real cusp is the basic case. The contacts sit on the side of the cusp where the curve has no
  real points.
* `num/e2kappa_check.py` (§5) checks a real cusp of a real cone.

**Past the degenerate case (Lemma E₂κ⁺).** In case (c) the first normal coefficient is real at an
exponent divisible by m. The terms of that kind enter the contact condition only through
corrections, so the first coefficient of another kind decides, and for m ≥ 2 one always exists.

> **Lemma E₂κ⁺ (the first non-silent exponent) [P].** In the setting of Lemma E₂κ, let N be a
> real complement of T_ℝ, and write B in the affine chart as [ξ₀ + t^mτ + n(t)], with
> n(t) = Σ_{j>m} c̃_jt^j ∈ N ⊗ ℂ. Call j *silent* if Im(ρ^jc̃_j) = 0 for every 2m-th root of unity
> ρ, that is, if c̃_j = 0, or c̃_j is real and m | j. Let j* be the least j > m that is not silent,
> and put d_ρ := Im(ρ^{j*}c̃_{j*}).
> * **(a), (b)** of Lemma E₂κ hold with j* in place of j₁ and these d_ρ.
> * j* is finite when m ≥ 2. When m = 1 it is finite iff B is not real, and the lemma is then
>   Lemma E₂τ⁺.
> * For a real branch with m ≥ 2, j* is the least j with c̃_j ≠ 0 and m ∤ j, and
>   d_ρ = Im(ρ^{j*})·c̃_{j*} takes both signs.

*Proof.*
1. **The contact condition.** Points of the cone over B near 2πiξ₀ are
   ζ = 2πiλ(ξ₀ + t^mτ + n(t)), and the scaling lets us take Re λ = 1. Then
   −Re ζ/2π = (Im λ)ξ₀ + Im(λt^m)τ + x_N with x_N := Im(λn(t)) ∈ N.
   * Write span σ as the graph of Λ = (Λ_ξ, Λ_τ): N → T_ℝ. The condition Re ζ ∈ span σ reads
     Im λ = Λ_ξ(x_N) and Im(λt^m) = Λ_τ(x_N).
2. **t.** Put t^m = s + iy with s, y real, and t near ρ|s|^{1/m}, where ρ^m is the sign of s. The
   second equation gives y = Λ_τ(x_N) − s Im λ = O(|x_N|). So t = ρ|s|^{1/m}(1 + δ) with
   δ = O(|x_N|/|s|).
3. **The silent terms.** For silent j, r_j := ρ^jc̃_j is real, so
   Im(λc̃_jt^j) = |s|^{j/m}r_j Im(λ(1 + δ)^j) = O(|s|^{j/m − 1}|x_N|).
   * A silent j with c̃_j ≠ 0 has m | j and j > m, so j ≥ 2m, or j ≥ 2 if m = 1. So these terms
     are O(|s||x_N|).
   * The term j* is |s|^{j*/m}(d_ρ + O(|x_N|/|s|)), and j*/m − 1 ≥ 1/m. Later terms are
     O(|s|^{(j*+1)/m}).
4. **The leading term.** So x_N = |s|^{j*/m}d_ρ + O(|s|^{1/m}|x_N|) + O(|s|^{(j*+1)/m}). By the
   contraction principle in (Im λ, y) there is a unique small solution for each small s, with
   x_N = |s|^{j*/m}d_ρ + O(|s|^{(j*+1)/m}).
   * Since Re ζ = −2π(I + Λ)x_N and (I + Λ)x ≡ x mod T_ℝ, the coordinates of Re ζ in v₁, v₂ are
     −2π|s|^{j*/m}·coords(d_ρ) + O(|s|^{(j*+1)/m}).
   * (a) and (b) then follow as in steps 3 to 5 of Lemma E₂κ.
5. **j* is finite.** If every j were silent, n(t) would be a power series in t^m. For m ≥ 2 the
   parametrisation would then not be injective, since t and e^{2πi/m}t would give the same point.
   For m = 1 it means that all c̃_j are real, that is, B is real. For a real branch, j is silent
   iff c̃_j = 0 or m | j, and Im(ρ^j) takes both signs when m ∤ j. ∎

* **What it changes.** Case (c) of Lemma E₂κ is no longer an exception. A real component with a
  real point at which a real branch has multiplicity m ≥ 2 gets E_m charts there, with density by
  Theorem Z_m and without Gallinaro's theorem. The exceptions are all d_ρ on π_T of rays, or every
  cone meeting T_ℝ. Nodes and tacnodes of real components have smooth real branches, where Lemma
  E₂ step 5 still gives Re ω ≡ 0. *Since then:* d_ρ on π_T of a ray is decided by Lemma E₂π
  below, unless that half-branch of the branch projected from the ray is real or the star there
  is flat.
* `num/e2kappaplus_check.py` (§5) checks a real rhamphoid cusp, with j₁ = 4 and j* = 5.

**Projecting from a ray (Lemma E₂π).** Three degenerate cases above have one shape. In Lemma E₂ρ
the first-order part of a contact at a cone σ ∋ ρ₀ lies on the ray ρ₀, since r·v₀ = 0. In
Lemmas E₂τ⁺, E₂τ′ and E₂κ⁺ the leading direction ν_k or d_ρ can lie on π_T of a ray. In each case
the coordinate transverse to the ray is decided later, and the projection from v_ρ shows what
decides it: the first non-real coefficient of one scalar series, the normal coordinate of the
projected branch. It does not depend on the cone at the ray, and balancing supplies the sign.

> **Lemma E₂π (projecting from a ray) [P].** Let n = 4, let W be schön, and let ξ₀ ≠ 0 be a real
> point of a component C′ along which C is generically reduced. Let B be a branch of ℙ(C′) at
> [ξ₀] of multiplicity m ≥ 1, and T_B the tangent plane at ξ₀ of the cone S over B. Let
> ρ = ℝ₊v_ρ be a ray of Trop(W) with v_ρ ∉ T_B, and suppose
> **(H)** T_B + ℂv_ρ = H_ρ ⊗ ℂ for a real 3-space H_ρ.
> (H) holds if T_B is real, and if R_B = ℝr_B with r_B·v_ρ = 0; then H_ρ = r_B^⊥.
> * Choose p, n ∈ ℝ⁴ with H_ρ = span(ξ₀, p, v_ρ) and n ∉ H_ρ, and let n* be the linear form with
>   kernel H_ρ and n*(n) = 1. Then T_B = span_ℂ(ξ₀, p + κv_ρ) with κ ∈ ℂ, and κ is real iff T_B
>   is real; then take κ = 0. B has a parametrisation
>   [ξ₀ + t^m(p + κv_ρ) + φ(t)v_ρ + ψ(t)n], with φ = Σ_{j>m} a_jt^j and ψ = Σ_{j>m} b_jt^j.
>   The projection of B from [v_ρ] is the plane branch π_ρ(B) = [η₀ + t^mp̄ + ψ(t)n̄], at the real
>   point [η₀] := [π_ρ(ξ₀)].
> * For a 2m-th root of unity ϵ, the half-branch t ∈ ϵℝ₊ has s := t^m of the sign of ϵ^m. Let
>   j₀(ϵ) be the least j with Im(ϵ^jb_j) ≠ 0 (∞ if there is none), and e_ϵ := Im(ϵ^{j₀}b_{j₀}).
>   If κ ∉ ℝ, put j₁(ϵ) := m and a_ϵ := ϵ^m Im κ. If κ = 0, let j₁(ϵ) be the least j with
>   Im(ϵ^ja_j) ≠ 0, and a_ϵ := Im(ϵ^{j₁}a_{j₁}).
> * For a maximal cone σ = cone(v_ρ, v) put b_σ := n*(v).
>
> Then:
> * **(a)** Suppose j₁(ϵ) < j₀(ϵ) < ∞, and b_σ ≠ 0. The points ζ of S on the half-branch with
>   Re ζ ∈ span σ, near the direction 2πiξ₀, satisfy, with u := |s|^{1/m} → 0,
>   −Re ζ/2π = u^{j₁}a_ϵ(1 + O(u))·v_ρ + u^{j₀}(e_ϵ/b_σ)(1 + O(u))·v.
>   So if a_ϵe_ϵb_σ > 0, σ carries isolated contacts with −Re ζ ∈ relint σ: near 2πiξ₀ if
>   a_ϵ > 0, and near −2πiξ₀ if a_ϵ < 0. Then X × W has infinitely many exponential points
>   (Theorem E_m), Zariski dense when Theorem Z_m applies.
> * **(b)** If some neighbour of ρ lies outside H_ρ, some cone at ρ has a_ϵe_ϵb_σ > 0. If two
>   half-branches as in (a) have a_ϵe_ϵ of opposite signs, every cone at ρ with b_σ ≠ 0 gets
>   contacts.
> * **(c)** If j₀(ϵ) = ∞, these points lie on the ray ρ, at every cone at ρ with b_σ ≠ 0. This
>   happens iff the half-branch t ∈ ϵℝ₊ of π_ρ(B) consists of real points. Then π_ρ(C′) is a
>   real cone, that is, C̄′ ⊆ C′ + ℂv_ρ.
>
> The same holds on a component through ξ₀ (type (S′)), with its own equations, as in Lemma E₂′.

*Proof.*
1. **(H) and κ.** If T_B is real, H_ρ = T_B ∩ ℝ⁴ + ℝv_ρ. If R_B = ℝr_B, then T_B ∩ ℝ⁴ = ℝξ₀ for
   n = 4 (step 1 of Lemma E₂ρ), so T_B ∩ T̄_B = ℂξ₀, and T_B + T̄_B is real of dimension 3 and
   lies in r_B^⊥ ⊗ ℂ. So does T_B + ℂv_ρ when r_B·v_ρ = 0, and it has dimension 3 since
   v_ρ ∉ T_B. So both equal r_B^⊥ ⊗ ℂ.
   * T_B ⊆ H_ρ ⊗ ℂ contains ξ₀ but not v_ρ, so it meets span_ℂ(p, v_ρ) in a line spanned by
     some p + κv_ρ. If κ is real, T_B is real; conversely, if T_B is real, κ is real, and
     replacing p by p + κv_ρ makes κ = 0.
2. **The parametrisation.** Take a Puiseux parametrisation [ξ₀ + Φ(t)] with
   Φ(t) = t^mτ + O(t^{m+1}) and τ ∈ T_B ∖ ℂξ₀, and write Φ in the basis (ξ₀, p, v_ρ, n).
   * Dividing ξ₀ + Φ by 1 + Φ_ξ removes the ξ₀-component. The p-component then has order m,
     since τ ≡ c(p + κv_ρ) modulo ξ₀ with c ≠ 0. So it is t^mh(t) with h(0) ≠ 0, and th(t)^{1/m}
     is a new parameter.
   * In it the v_ρ-component is κt^m + O(t^{m+1}), and the n-component is O(t^{m+1}).
3. **The contact condition.** Points of S near 2πiξ₀ are
   ζ = 2πiλ(ξ₀ + t^m(p + κv_ρ) + φ(t)v_ρ + ψ(t)n). Positive scaling lets us take λ = 1 + iℓ with
   ℓ real. Write t^m = s + iw with s, w real. Then
   −Re ζ/2π = ℓξ₀ + (w + ℓs)p + Xv_ρ + Yn, with X := Im(λ(κt^m + φ(t))) and Y := Im(λψ(t)).
   * For v = v_ξξ₀ + v_pp + v_vv_ρ + b_σn, this equals A′v_ρ + B′v iff
     B′ = Y/b_σ, ℓ = v_ξY/b_σ, w = (v_p − sv_ξ)Y/b_σ and A′ = X − v_vY/b_σ.
   * So ℓ and w are linear in Y, and Y is a fixed point of Y ↦ Im(λψ(t)), with
     t = ϵu(1 + iw/s)^{1/m} on the half-branch.
4. **Y.** For j < j₀(ϵ), r_j := ϵ^jb_j is real, so
   Im(λb_jt^j) = u^jr_j Im(λ(1 + iw/s)^{j/m}) = O(u^{j−m}|Y|) = O(u|Y|),
   since j > m and |ℓ| + |w|/|s| = O(|Y|/u^m).
   * The term j₀ is u^{j₀}(e_ϵ + O(|Y|/u^m)), and the later ones are O(u^{j₀+1}). Their
     derivatives in Y are O(u^{j−m}) = O(u).
   * So on |Y| ≤ 2|e_ϵ|u^{j₀} the map is a contraction into itself for small u, and its fixed
     point is Y = u^{j₀}e_ϵ(1 + O(u)).
   * If j₀(ϵ) = ∞, every term vanishes at Y = 0, so the fixed point is Y = 0. This gives the
     first statement of (c).
5. **X.** If κ ∉ ℝ, X = s Im κ + O(|Y|) + O(u^{m+1}) = u^ma_ϵ(1 + O(u)), since s = ϵ^mu^m. If
   κ = 0, the terms of Im(λφ(t)) with j < j₁ are O(u^{j−m}|Y|) = O(u^{j₀+1}), as in step 4, so
   X = u^{j₁}a_ϵ(1 + O(u)). In both cases A′ = X − v_vY/b_σ = u^{j₁}a_ϵ(1 + O(u)), since
   j₀ > j₁. With B′ = Y/b_σ this is the formula of (a).
6. **(a), the contacts.** If a_ϵe_ϵb_σ > 0, A′ and B′ have the sign of a_ϵ for small u. If
   a_ϵ > 0, −Re ζ ∈ relint σ. If a_ϵ < 0, then −ζ is a contact near −2πiξ₀, with
   −Re(−ζ) = Re ζ ∈ relint σ.
   * T_B ∩ span_ℂ σ = 0: if xv_ρ + yv ∈ T_B ⊆ H_ρ ⊗ ℂ, applying n* gives yb_σ = 0, and then
     xv_ρ ∈ T_B forces x = 0.
   * For small t ≠ 0, T_ζS is close to T_B (step 4 of Lemma E₂κ). So the contacts are isolated.
     They form an open subset of the totally real M_σ ∩ S, and step 1 of Lemma E₂β gives
     Theorems E_m and Z_m.
7. **(b)** Balancing at ρ gives Σ_σ m_σc_σv_σ ∈ ℝv_ρ, with c_σ > 0 and v_σ the other ray of σ.
   Applying n*, which kills v_ρ, gives Σ m_σc_σb_σ = 0. So b_σ takes both signs unless it
   vanishes at every cone, that is, unless every neighbour of ρ lies in H_ρ.
8. **(c)** The half-branch of π_ρ(B) is u ↦ [η₀ + ϵ^mu^mp̄ + ψ(ϵu)n̄], u ≥ 0. It is real iff
   ψ(ϵu) = Σ ϵ^jb_ju^j is real for small u ≥ 0, that is, iff j₀(ϵ) = ∞. Then the irreducible
   cone π_ρ(C′) contains a real arc, so it equals its conjugate, and
   C̄′ ⊆ π_ρ^{−1}(π_ρ(C′)) = C′ + ℂv_ρ.
9. **(S′).** As in step 7 of Lemma E₂ρ. ∎

* **The lemmas it contains.**
  * *m = 1, κ ∉ ℝ: Lemma E₂ρ.* Take r_B = n*. Then j(v₀) = −i(p + κv₀)/Im κ modulo iℝξ₀, and
    ∇²G(ξ₀)(h, h) = −2b₂ for h = p + κv₀, so q(v₀) = 2 Im b₂/(Im κ)². Thus j₀ = 2 iff
    q(v₀) ≠ 0. In general a_{±1}e_{±1} = (±1)^{1+j₀}Im κ·Im b_{j₀}.
  * *m = 1, κ = 0: Lemmas E₂τ⁺ and E₂τ′.* Here j₁ = k, and j₁ < j₀ says that ν_k lies on π_T(ρ).
    Lemma E₂τ′ is the case j₀ = k + 1, where μ ≡ Im(b_{k+1})n modulo ℝv_ρ.
  * *m ≥ 2, κ = 0: Lemma E₂κ⁺ with d_ϵ on π_T(ρ).* Its proof works half-branch by half-branch:
    step 3 there needs only ϵ^jc̃_j real for j below the first non-real one of this ϵ, and then
    gives O(u|x_N|). j₁(ϵ) < j₀(ϵ) says that the leading direction of this half-branch is
    a_ϵπ_T(v_ρ).
  * *m ≥ 2, κ ∉ ℝ: the zero-ray case at a singular branch*, which Lemma E₂β left open. Here
    j₁ = m < j₀(ϵ) always.
* *Correction to Lemma E₂ρ(b).* Its second bullet is right as stated: no contacts near 2πiξ₀.
  But for j₀ = 2 the two half-branches have opposite signs a_ϵe_ϵ, so such a cone has contacts
  near −2πiξ₀. When q(v₀) ≠ 0, every cone at v₀ with r·v ≠ 0 gets contacts, and Lemma E₂ρ(c)
  does not need balancing.
* **q(v₀) = 0.** Then j₀ ≥ 3. For even j₀ every cone at v₀ off r^⊥ gets contacts, for odd j₀ the
  cones with b_σ Im κ Im b_{j₀} > 0, which exist by (b).
* **What is left at the cones at ρ.** Only real half-branches of π_ρ(B), and flat stars, where
  every neighbour of ρ lies in H_ρ. *Since then:* a real half-branch is a wall (Corollary W₈′,
  §2h): its points on the ray give exponential points by Corollary FK1, unless C′ lies in the
  real hyperplane H_ρ ⊗ ℂ with a flat star, or with H_ρ rational and an omitted value. And a
  flat star gives contacts by Lemma E₂π′ below, unless the star lies in span(ξ₀, v_ρ) or
  j_b = j₀.
  * In the setting of Lemma E₂ρ(c) the star at ρ₀ is not flat, since v₊ and v₋ lie on opposite
    sides of r^⊥ = H_{ρ₀}. So **(q-deg) shrinks to (P)**: r vanishes on a ray, and at every
    zero ray ρ₀ ∉ ℝξ₀ with a neighbour off r^⊥ the branch of π_{ρ₀}(C′) at [η₀] is real.
  * For a component that is not real, (c) makes this global: ℙ(C′) and ℙ(C̄′) lie on one cone
    with vertex [v_ρ], the cone over the real plane curve π_ρ(ℙ(C′)).
  * For a real component, (c) says only that the half-branch of π_ρ(B) is real.
* `num/e2pi_check.py` (§5) checks four cases where the earlier lemmas are blind: a zero ray with
  q(v₀) = 0 (j₀ = 3 and 4), a real tangent plane with ν₃ and μ on π_T of a ray (j₀ = 5), and a
  zero ray at a singular branch (m = 2). A control with a real projection keeps the contacts on
  the ray.

**A flat star (Lemma E₂π′).** If every neighbour of ρ lies in H_ρ, then b_σ = 0 at every cone at ρ,
T_B meets every span_ℂ σ, and Lemma E₂π(a) is empty. The n-coordinate must then vanish, and that
condition fixes the coordinate along the other ray.

> **Lemma E₂π′ (a flat star) [P].** In the setting of Lemma E₂π, suppose every neighbour of ρ
> lies in H_ρ, and write a neighbour as v = v_ξξ₀ + v_pp + v_vv_ρ. For a half-branch with
> j₁(ϵ) < j₀(ϵ) < ∞, let j_b < j₀ be the least j with b_j ≠ 0, so that R_ϵ := ϵ^{j_b}b_{j_b} is
> real and non-zero. Suppose κ ∉ ℝ, or j₁ < j₀ − j_b + j_a with j_a the least j with a_j ≠ 0.
> Then at σ = cone(v_ρ, v) with v_p ≠ 0, the points of the half-branch with Re ζ ∈ span σ satisfy
> −Re ζ/2π = u^{j₁}a_ϵ(1 + o(1))·v_ρ + β·v,  β = −(mϵ^m e_ϵ/(j_b v_p R_ϵ))·u^{j₀−j_b+m}(1 + o(1)).
> * They are isolated contacts with −Re ζ ∈ relint σ, near 2πiξ₀ if a_ϵ > 0 and near −2πiξ₀ if
>   a_ϵ < 0, iff a_ϵe_ϵϵ^m v_pR_ϵ < 0. Then X × W has infinitely many exponential points.
> * Such a cone exists unless every neighbour of ρ lies in span(ξ₀, v_ρ).

*Proof.*
1. **The conditions.** In step 3 of Lemma E₂π, b_σ = 0 makes the n-coordinate of −Re ζ/2π equal
   to Y, which must vanish, and the others give ℓ = βv_ξ, w = β(v_p − sv_ξ) and A′ = X − βv_v.
2. **β.** For the first order in β, use (1 + iw/s)^{j/m} = 1 + ijw/(ms) + O(|w/s|²) and
   w/s = β(v_p/s − v_ξ). The terms j < j₀ have ϵ^jb_j real. So
   Y = u^{j₀}e_ϵ(1 + O(u)) + β·u^{j_b}R_ϵ(j_bv_p/(ms))(1 + O(u)) + O(β²u^{j_b−2m}).
   Since 1/s = ϵ^m/u^m, Y = 0 has a unique small root β, given by the formula, by the implicit
   function theorem in β/u^{j₀−j_b+m}. Then |w| ≪ |s| since j₀ > j_b, so the expansion is valid.
3. **A′.** X = u^{j₁}a_ϵ(1 + O(u)) + β·O(u^{j_a−m}) + O(β), with u^{j_a−m}β of order
   u^{j₀−j_b+j_a}. If κ ∉ ℝ, j₁ = m < j₀ − j_b + j_a; otherwise this is the hypothesis. So
   A′ = u^{j₁}a_ϵ(1 + o(1)), and the sign condition is that of A′ and β.
4. **Isolated.** At a point γ(t) of B with t ≠ 0 small, T_ζS = span(γ(t), γ′(t)). Suppose
   xγ + yγ′ = αv_ρ + β′v. The n-coordinate gives y = −xψ/ψ′ = −x(t/j_b)(1 + O(t)), the
   ξ₀-coordinate x = β′v_ξ, and the p-coordinate xt^m(1 − m/j_b + O(t)) = β′v_p. Together
   β′(v_ξt^m(1 − m/j_b + O(t)) − v_p) = 0, so β′ = 0 for small t when v_p ≠ 0, and then
   x = y = α = 0. So T_ζS ∩ span_ℂ σ = 0, and step 1 of Lemma E₂β gives Theorems E_m and Z_m.
5. **A cone.** Balancing at ρ, read in the basis (ξ₀, p, v_ρ) of H_ρ, gives Σ m_σc_σv_{p,σ} = 0.
   So v_p takes both signs unless it vanishes at every neighbour. ∎

* So the flat-star exception of Lemma E₂π is left only when the star of ρ lies in the plane
  span(ξ₀, v_ρ), or when ψ has no non-zero term before its first non-real one (j_b = j₀), or in
  the degenerate case of step 3.
* `num/e2piflat_check.py` (§5) checks case B of `num/e2pi_check.py` in a basis with the whole star
  of e₁ in H_ρ = e₂^⊥: β and A′ follow the law at the three cones, each cone gets contacts from
  one half-branch (j₁ + j₀ + j_b + 1 = 11 is odd), and the contacts give exponential points.

**What is left of D1 for surfaces** (ROADMAP M2 step 1(c)).
* Components whose real points all lead, through the iteration, to complexified real subspaces:
  real-type data at first order, without being of real type.
* Degenerate data: no cone with the sign condition (r vanishing on rays), L′V_σ singular at every
  admissible cone, ξ₀ in the span of a cone of Trop(W), and degenerate contacts at the last level of
  the iteration, for X not in general position.
* Non-reduced real components: §2c.
* *Since then, for n = 4:* Lemmas E₂X, E₂ρ and E₂τ (§2a) and Lemma E₂β treat the first two
  items branch by branch, up to second-order degeneracies and the second order on singular
  branches.

### 2c. Non-reduced real components (Theorem E⁺₂, Corollaries Z⁺₂ and KS₂)

In real type a reduced component gives no end chart from 2πiξ₀ at the cones with L(ξ₀)V_σ
invertible: Re ω ≡ 0 to all orders when it is real near ξ₀ (Lemma E₂, step 5; at isolated real
points with a real tangent plane, Lemma E₂τ in §2a). *Since then:* at a cone whose span meets a
real tangent plane T_ξC′_ℝ in its relative interior, Lemma E₂χ (§2g) gives one for n = 4.
A component along which C is non-reduced behaves as a multiple real factor does for curves
(Theorem E⁺, `CHART_COMPLETENESS.md` §2.5).
* The lower-order terms of X push the point a distance K^{θ*} off the real locus.
* The direction of the push is fixed by the reduced equation.
* So one sign condition, on the normal of the reduced equation, gives an end chart at a corner of
  Trop(W).

When the lower-order terms are too divisible for that (condition (c)), the leading system at
bounded distance is the real-type Kronecker system of a reduced component, with the root of a
polynomial in place of the first constant (Corollary KS₂).

**Setting.**
* σ = cone(v₁, v₂) is a unimodular maximal cone of Trop(W) along which W has a regular end
  (`DENSITY_EM.md` §1). Near the corner point, W = {s = u^V h(u)} with V = (v₁ | v₂), h holomorphic
  on a polydisc and h(0) ∈ (ℂ^×)ⁿ.
* Write u = e^{2πit} with t ∈ ℂ². The corner is approached when Im t → +∞ in both coordinates.
* The exponential points near the corner are y = 2πi(p + Vt) + log h(e^{2πit}), with p ∈ ℤⁿ. The
  lattice points p and p + Vm, m ∈ ℤ², give the same points.
* Put α₀ := log h(0), ε := (2πi)^{−1} and f_i(z) := (2πi)^{−d_i}(Φ_i(2πiz + α₀) − x_i). Grouping by
  powers of ε as in Theorem E⁺, f_i = Σ_j ε^jB_{i,j} with B_{i,j} homogeneous of degree d_i − j and
  B_{i,0} = F_i.

**Hypotheses.**
* **(E⁺₂1)** F₁ = S^mT, where m ≥ 2, S ∈ ℝ[y] is irreducible over ℂ and S ∤ T. Also F₂ ∈ ℝ[y],
  and C′ is an irreducible component of Z(S, F₂) whose real points are Zariski dense in it. Along
  C′, T ≢ 0 and ∇S, ∇F₂ are generically independent.
  * Then C is *curvilinear* of multiplicity m along C′: the Jacobian of (F₁, F₂) has rank 1 there,
    with row space ℂ∇F₂.
  * If instead F₁ = S^mT + GF₂, replace Φ₁ by Φ₁ − G̃Φ₂, with G̃ any polynomial whose top-degree
    part is G. This changes the equations of X but not X.
* **(E⁺₂2)** Some ξ̂ ∈ C′_ℝ is *transversal for σ*. That is:
  * C′ is smooth at ξ̂, the vectors ∇S(ξ̂) and r(ξ̂) := ∇F₂(ξ̂) are independent, and T(ξ̂) ≠ 0;
  * the 2 × 2 matrix N(ξ̂) with rows ∇S(ξ̂)·V and r(ξ̂)·V is invertible;
  * the **sign condition (r(ξ̂)·v₁)(r(ξ̂)·v₂) < 0** holds.
* The transversal points form an open subcone 𝒰_σ of C′_ℝ. It is invariant under ξ̂ ↦ −ξ̂, because
  each condition is homogeneous.
* Fix a linear form ℓ on ℝ² that is positive on the open positive quadrant. The sign condition
  says exactly that the line ker(r(ξ̂)V) meets that quadrant. Let β(ξ̂) be its point with
  ℓ(β) = 1, and put v_*(ξ̂) := Vβ(ξ̂) ∈ relint σ. Then r·v_* = 0, ∇S·v_* ≠ 0 (as N is invertible),
  and β(−ξ̂) = β(ξ̂).
* This v_* is the direction of Theorem LS₂c, and the sign condition is the same as there.

**The composite Newton polygon.**
* Fix b ∈ ℝ² ∖ 0 with ℓ(b) = 0; then r(ξ̂)·Vb ≠ 0 on 𝒰_σ. For ξ ∈ 𝒰_σ write K := |ξ| and
  ξ̂ := ξ/K, and solve f₂(ξ + V(λβ + μb)) = 0 for μ.
  * After rescaling, f_i(Kz) = K^{d_i}Σ_j (ε/K)^jB_{i,j}(z).
  * The implicit function theorem at (λ/K, μ/K, ε/K) = (0, 0, 0) gives a unique solution
    μ = μ_ξ(λ) with |μ| ≤ c₀K, for |λ| ≤ c₀K, uniformly for ξ̂ in compact subsets of 𝒰_σ.
  * The leading curve (ε = 0) is tangent to β at λ = 0, because r·v_* = 0. So
    μ_ξ(λ) = O(1 + |λ|²/K).
* Put φ_ξ(λ) := f₁(ξ + V(λβ + μ_ξ(λ)b)). It is K^{d₁} times a convergent series in λ/K and ε/K:
  φ_ξ(λ) = Σ_{j,a ≥ 0} ε^j c̃_{j,a}(ξ)λ^a, with c̃_{j,a} homogeneous of degree d₁ − j − a.
  * The c̃_{j,a} are Taylor coefficients of an implicit function, so they are rational functions
    on C′, regular on 𝒰_σ. "c̃_{j,a} ≢ 0 on C′" below refers to this.
  * **Parity.** B_{i,j}(−z) = (−1)^{d_i−j}B_{i,j}(z) gives f_i(−z; ε) = (−1)^{d_i}f_i(z; −ε). Since
    β(−ξ̂) = β(ξ̂), this gives μ_{−ξ}(λ; ε) = −μ_ξ(−λ; −ε) and
    φ_{−ξ}(λ; ε) = (−1)^{d₁}φ_ξ(−λ; −ε). Hence c̃_{j,a}(−ξ) = (−1)^{d₁−j−a}c̃_{j,a}(ξ), which is the
    parity of the coefficients c_{j,a} of Theorem E⁺.
  * **The leading row.** On the leading curve, F₁ = S^mT and S has a simple zero at λ = 0, with
    derivative ∇S·v_*. So c̃_{0,a} = 0 for a < m, and c̃_{0,m} = (∇S·v_*)^mT ≠ 0 on 𝒰_σ.
* θ*, the steepest edge, a*, and the **edge polynomial** E_ξ̂(ω) := Σ_{(j,a) on the edge}
  ε^jc̃_{j,a}(ξ̂)ω^a are then defined from the c̃_{j,a} exactly as in Theorem E⁺.

> **Lemma E⁺₂ (when the chart sees the lower-order terms) [P].** Let k ∈ {0, 1, …, ∞} be the
> order of vanishing along C′ of Φ_{1,d₁−1} restricted to Z(F₂), which is smooth at the generic
> point of C′. Near a generic point of C′ write Φ_{1,d₁−1}|_{Z(F₂)} = U·S^k + O(S^{k+1}), so that
> U ≢ 0 on C′ when k < ∞.
> * (a) If S^{m−j} | Φ_{1,d₁−j} for 1 ≤ j ≤ m − 1 (condition (c) for Φ₁), then θ* ≤ 0.
> * (b) If k ≤ m − 2, then θ* ≥ 1 − 1/(m − k) > 0.
> * (c) If 2k < m, the edge is binomial, θ* = (m − 1 − k)/(m − k), and its non-zero roots are the
>   solutions of ω^{m−k} = −U(ξ̂) / (2πi·T(ξ̂)(∇S(ξ̂)·v_*)^{m−k}).
> * (d) For m = 2, θ* > 0 iff Φ_{1,d₁−1} ≢ 0 on C′ (k = 0). Before the normalisation of (E⁺₂1),
>   with F₁ = S²T + GF₂, the condition reads Φ_{1,d₁−1} − GΦ_{2,d₂−1} ≢ 0 on C′; θ* does not
>   depend on the choice of equations, because φ_ξ is f₁ restricted to the solution curve of
>   f₂ = 0.

*Proof.*
* **The ε-row.** Expand the curve as μ = μ⁰ + εμ¹ + O(ε²). The ε-coefficient of φ_ξ is
  B_{1,1}(ξ + Vs⁰) + ∇F₁(ξ + Vs⁰)·Vμ¹b, where s⁰ := λβ + μ⁰b parametrises the leading curve.
  * On the leading curve S = O(λ). So ∇F₁ = mS^{m−1}T∇S + S^m∇T = O(λ^{m−1}).
  * B_{1,1} = Φ_{1,d₁−1} + DF₁(z)[α₀] ≡ Φ_{1,d₁−1} modulo S^{m−1}.
  * So for a < m − 1, c̃_{1,a} is the a-th Taylor coefficient in λ of Φ_{1,d₁−1} along the leading
    curve. That curve lies in Z(F₂) and crosses C′ transversally there, because S has a simple
    zero on it. So at generic ξ̂ its first non-zero coefficient is c̃_{1,k} = U(∇S·v_*)^k.
  * This gives (b).
* **(c)** is the explicit case of Theorem E⁺.
  * Points (j, a) with j ≥ 2 have slope 1 − j/(m − a) ≤ 1 − 2/m, which is < 1 − 1/(m − k) exactly
    when 2k < m.
  * Points (1, a) with k < a < m have smaller slope than (1, k).
  * The edge equation c̃_{0,m}ω^m + εc̃_{1,k}ω^k = 0 is the stated one.
* **(a)** By the induction in the proof of Lemma E, (c) gives S^{m−j} | B_{1,j} for every j < m.
  * Restricted to the full curve, S has a simple zero at some λ₀ = Σ_{j≥1}ε^jK^{1−j}λ_j. Each
    power of λ₀ carries at least the same power of ε.
  * So every term ε^jK^{…}λ^a of ε^jB_{1,j} restricted to the curve has a ≥ m − j, or is
    obtained from such a term by trading powers of λ for powers of ε.
  * Hence every point (j, a) with j ≥ 1 and a < m satisfies a ≥ m − j, that is,
    1 − j/(m − a) ≤ 0.
* **(d)** For m = 2 only the point (1, 0) can give θ* > 0. Without the normalisation, the
  computation of the ε-row at λ = 0 gives c̃_{1,0}(ξ) = B_{1,1}(ξ) − G(ξ)B_{2,1}(ξ).
  * Indeed ∇F₁(ξ) = G(ξ)r(ξ) on C′, and r·Vμ¹(0)b = −B_{2,1}(ξ) by the ε-row of the curve.
  * With B_{1,1} = Φ_{1,d₁−1} + G r·α₀ and B_{2,1} = Φ_{2,d₂−1} + r·α₀ on C′, this is
    Φ_{1,d₁−1} − GΦ_{2,d₂−1}. ∎

> **Theorem E⁺₂ (a multiple real factor at a corner) [P].** Assume (E⁺₂1), (E⁺₂2) and θ* > 0.
> Then X × W has infinitely many exponential points y with e^y tending to the corner point of σ.
> Along them:
> * y = 2πi(p + Vt) + log h(e^{2πit}) with p ∈ ℤⁿ and t = τ₀(p) + λβ(ξ̂) + μb;
> * τ₀(p) ∈ ℝ², and ξ := p + Vτ₀(p) is a transversal point of C′_ℝ, with K := |ξ| and
>   ξ̂ := ξ/K;
> * λ = K^{θ*}(ω + o(1)), where ω is a root of E_ξ̂ with Im ω > 0, and μ = O(1 + K^{2θ*−1});
> * so Im t = K^{θ*}(Im ω)β(ξ̂) + o(K^{θ*}), and both coordinates of u are at most e^{−cK^{θ*}}.
>
> There is such a point over every lattice point of an open cone Γ′ ⊂ ℝⁿ, once |p| is large.
> Lattice points p, p′ give the same point only if p − p′ ∈ Vℤ², and Γ′ meets infinitely many
> classes.

*Proof.*
1. **Base points.** N(ξ̂) is invertible, so span_ℝσ is transversal to C′_ℝ at ξ̂. The implicit
   function theorem gives an open cone Γ around ξ̂ and a real-analytic τ₀: Γ → ℝ², homogeneous of
   degree 1, with ξ(p) := p + Vτ₀(p) ∈ C′_ℝ transversal. The map p ↦ ξ(p) is the projection along
   span_ℝσ, a submersion onto an open piece of C′_ℝ.
2. **The Newton polygon.** By the parity of the c̃_{j,a} and β(−ξ̂) = β(ξ̂), steps 2 and 3 of the
   proof of Theorem E⁺ apply verbatim, with |p| replaced by K and the c_{j,a} by the c̃_{j,a}.
   The series φ_ξ is infinite, but its terms off the edge are dominated by a convergent geometric
   series, so the error is still O(K^{E*−η}).
   * Only the finitely many c̃_{j,a} with j < m and a ≤ m enter θ* and the edge, since θ* > 0
     forces j < m − a on the edge. Let 𝒰₀ ⊂ 𝒰_σ be the open dense symmetric set where each of
     them that is ≢ 0 on C′ is non-zero.
   * Uniformly for ξ̂ in compact subsets of 𝒰₀ and |ω| ≤ M,
     K^{−E*}φ_ξ(K^{θ*}ω) = E_ξ̂(ω) + O(K^{−η}), with E* := d₁ − m(1 − θ*) and some η > 0.
   * There are ξ̂₀ ∈ 𝒰₀ (the first choice or its negative) and a root ω₀ of E_ξ̂₀ with
     Im ω₀ > 0, a circle 𝒞 around ω₀ of radius < Im ω₀/2 on which E_ξ̂ has no zero, and a compact
     neighbourhood 𝒦 of ξ̂₀ on which E_ξ̂ has a zero inside 𝒞.
3. **The end is reached.** For ω inside 𝒞 and λ = K^{θ*}ω:
   * Im λ ≥ (Im ω₀/2)K^{θ*};
   * μ = O(1 + K^{2θ*−1}) = o(K^{θ*}), since θ* < 1;
   * β lies in the open positive quadrant, and τ₀ is real.
   So Im t ≥ c₁K^{θ*} in both coordinates, and |u_i| ≤ e^{−2πc₁K^{θ*}}.
4. **Rouché.** Let Γ′ := {p ∈ Γ : ξ(p)/|ξ(p)| ∈ int 𝒦}, and take p ∈ Γ′ ∩ ℤⁿ.
   * The equations of an exponential point are f_i(ξ + V(λβ + μb)) + R_i = 0, i = 1, 2. Here R_i
     comes from replacing α₀ by log h(u); it is holomorphic in (λ, μ), with R_i = O(K^{d_i}|u|).
   * Solve the second equation for μ by the implicit function theorem: μ = μ_ξ(λ) + O(K^C|u|).
   * Substituting into the first gives K^{−E*}G_p(K^{θ*}ω) = E_ξ̂(ω) + O(K^{−η}) on and inside 𝒞.
   * Rouché gives a zero ω_p inside 𝒞 for all large K.
5. **Distinct points.** As in Theorem E⁺, step 5. y determines e^y, hence u (the corner chart is
   injective), hence t modulo ℤ², hence p modulo Vℤ². ∎

*Where the sign condition comes from.* The second equation forces r·Vs = O(1 + K^{2θ*−1}), so the
displacement s = t − τ₀ is K^{θ*}ωβ plus lower order. Its imaginary part points into the end iff
β lies in an open quadrant, which is the sign condition. In the reduced real case there is no
displacement at all at leading order (Lemma E₂, step 5); here the multiplicity m ≥ 2 leaves one
free direction, the kernel of the reduced normal r.

> **Corollary E⁺₂′ (a good corner).** Let W be free and schön, and assume (E⁺₂1) and θ* > 0.
> Suppose ∂_{v_ρ}F₂ ≢ 0 on C′ for every ray ρ of Trop(W). Then for generic ξ̂ ∈ C′_ℝ some maximal
> cone σ satisfies the sign condition for r(ξ̂). If N(ξ̂) is invertible at such a σ, Theorem E⁺₂
> applies.

*Proof.* For ξ̂ off the proper closed subsets {∂_{v_ρ}F₂ = 0} of C′, r(ξ̂) vanishes on no ray.
The proof of Theorem E₂(b), with r := r(ξ̂), gives a maximal cone with rays of opposite signs. ∎

> **Corollary Z⁺₂ (density at E⁺₂ points) [P].** Assume the hypotheses of Theorem E⁺₂, with X
> irreducible and ω₀ a simple root of E_ξ̂₀ (automatic when 2k < m). Assume also:
> * **(NT)** no non-zero w ∈ ℤv₁ + ℤv₂ has ∂_wF₂ ≡ 0 on C′.
>
> Then the exponential points of X × W are Zariski dense in X × W. Freeness of X is not used.

*Proof.* We follow `DENSITY_EM.md` §§2–4 (Theorem Z_m), with these changes.
* **Approximants (Lemma 1 there).** Delete the u-terms: let t°(p) solve Φ(2πi(p + Vt) + α₀) = x
  near the position of Theorem E⁺₂.
  * This is a polynomial system in (p, t).
  * Its zero is simple: ∂f₂/∂μ ≍ K^{d₂−1}r·Vb ≠ 0, and the restricted first equation has
    derivative ≍ K^{E*−θ*}E′_ξ̂(ω₀) ≠ 0 in λ.
  * So t° extends holomorphically to a complex neighbourhood of the lattice points of Γ′, with
    t°(p + Vm) = t°(p) − m. It is algebraic over ℂ(p), because its graph is an open subset of a
    component of {(p, t) : Φ(2πi(p + Vt) + α₀) = x} that is étale over the p-space along it.
* **Exponential closeness (Lemma 2 there).** At p ∈ Γ′ ∩ ℤⁿ the two systems differ by
  O(K^C|u|), and the normalised Jacobian has a polynomially bounded inverse. So
  |t(p) − t°(p)| ≤ e^{−cK^{θ*}}.
* **Immersion (Lemma 3 there).** y°(p) := 2πi(p + Vt°(p)) + α₀ has differential
  2πi(δp + V·dt°(δp)), which vanishes only for δp ∈ span_ℂ σ. So y° induces an immersion of an
  open subset of ℂⁿ/span_ℂσ ≅ ℂ^{n−2} into X. Since X is irreducible, a polynomial that vanishes on
  its image vanishes on X.
* **Directions (§3 there).** Expand f(y, u^Vh(u)) = Σ_j f_j(y)u^j near the corner. At the
  exponential points −log|u^j| = 2πj·Im t = 2πK^{θ*}(Im ω₀ + o(1))·j·β(ξ̂) + o(K^{θ*}). So
  β(ξ̂) plays the role of ā.
  * For d ∈ ℤ² ∖ 0, d·β(ξ̂) is proportional to ∂_wF₂(ξ̂) with w := d₁v₂ − d₂v₁, because
    β ∝ (r·v₂, −r·v₁).
  * By (NT), and because C′_ℝ is Zariski dense in C′, d·β ≠ 0 for ξ̂ in an open dense subset of
    𝒰_σ, for each of the finitely many differences d of vertices of 𝒩.
  * So on an open subcone the minimising face of 𝒩 is a single vertex j₀, with a uniform gap.
* **The vertex case (§4 there).** c_{j₀} := f_{j₀}∘y° is algebraic, and
  |c_{j₀}(p)| ≤ C|p|^De^{−cK^{θ*}} at the lattice points of that subcone.
  * If c_{j₀} ≢ 0, the constant term a₀ of its minimal polynomial over ℂ[p] is a non-zero
    polynomial, and |a₀(p)| ≤ poly(|p|)·|c_{j₀}(p)| there.
  * But the top-degree form of a₀ is non-zero on an open subcone, where |a₀(p)| ≥ c|p|^{deg a₀}.
  * So c_{j₀} ≡ 0, and f_{j₀} vanishes on X by the immersion step. This contradicts
    j₀ ∈ supp_X. ∎

*Without (NT).* (NT) fails only if ∂_wF₂ ≡ 0 on C′ for a lattice vector w ∈ span σ. Then β(ξ̂) has
a constant rational direction, and the terms of f on an edge of 𝒩 can tie.
* ~~If μ stays bounded along the chart, for instance when θ* ≤ 1/2 or F₂ is linear, the tied terms
  have phases linear in p up to Puiseux corrections. The face case of Theorem Z_m (§5 there) should
  then apply with series in K^{−1/N} in place of series in 1/K, and give density when X is free.
  This is not written out.~~
* ~~If μ grows like K^{2θ*−1}, its growth separates the tied terms or leaves phases with fractional
  powers of K. Not analysed.~~ *Since then:* both cases are Corollary Z⁺₂′ below.

> **Corollary Z⁺₂′ (density at E⁺₂ points without (NT)) [P].** Assume the hypotheses of Theorem
> E⁺₂, with X irreducible and free, and ω₀ a simple root of E_ξ̂₀. Then the exponential points of
> X × W are Zariski dense in X × W.

*Proof.* Under (NT) this is Corollary Z⁺₂. Otherwise follow that proof up to the directions step,
on an open subcone where the minimising face Δ of 𝒩 is constant. If Δ is a vertex, the vertex
case ends the proof. Otherwise Δ is an edge orthogonal to β, whose direction is constant. Check
the hypotheses of Proposition Z_m′ (`DENSITY_EM.md` §5), with θ := θ*.
* (★) holds with e^{−cK^{θ*}}: the terms off Δ are smaller by that factor, and so is the error
  of the approximants.
* The approximant is t° = τ₀ + λ°β + μ°b, with τ₀, λ° and μ° algebraic over ℂ(p), since t° is
  and C′ is algebraic. For j ∈ Δ, (j − j₀)·β = 0, so g_j = 2πi(j − j₀)·(τ₀ + μ°b).
* Along a line κ₀ + te of ℤⁿ/Vℤ² in the cone, τ₀ is real and homogeneous of degree 1. So it
  contributes t·h_j(e), with h_j(e) = 2πi(j − j₀)·τ₀(e) purely imaginary, plus a convergent series
  in 1/t.
* μ° is algebraic in t and O(1 + t^{2θ*−1}). So its Puiseux expansion at ∞ has intermediate terms
  with exponents at most 2θ* − 1 < θ*, and a convergent rest. The coefficients c_j are algebraic
  of polynomial growth.
* So Proposition Z_m′ applies, and freeness of X gives density. ∎

* Freeness is now used, as in the face case of Theorem Z_m, and only when (NT) fails.

> **Corollary KS₂ (the blind case) [P, conditional on Gallinaro's Theorem 8.8 as Corollary GG
> is].** Assume (E⁺₂1) and condition (c) for Φ₁: S^{m−j} | Φ_{1,d₁−j} for 1 ≤ j ≤ m − 1.
> * Write Φ_{1,d₁−m+i} = S^iT_i (0 ≤ i ≤ m).
> * Let ξ₀ ∈ C′_ℝ be a smooth point of C′ with T(ξ₀) ≠ 0 and ∇S(ξ₀), ∇F₂(ξ₀) independent.
> * Put L := (∇S(ξ₀); ∇F₂(ξ₀)) and g(w) := Σ_i T_i(ξ₀)w^i, and let w₀ be a root of g.
> * Suppose (E) holds for L on W. Suppose also that (F) holds for L (in real type: Lℤⁿ is dense
>   in ℝ²), or that the coincidence value which Proposition BR attaches to the constant
>   c := (−w₀, Φ_{2,d₂−1}(ξ₀)) lies outside its exceptional set B.
>
> Then X × W has infinitely many exponential points y = 2πip + log s, with |p − Kξ₀| bounded.
>
> For m = 2, condition (c) can be replaced by θ* ≤ 0, with the quadratic g of the last step of the
> proof. So, by Lemma E⁺₂(d), every curvilinear real component of multiplicity 2 falls under
> Theorem E⁺₂ (θ* > 0) or Corollary KS₂ (θ* ≤ 0), each with its own conditions.

*Proof.*
* **Expansion.** Put p = Kξ₀ + δ and Z := 2πiδ + log s.
  * Step 1 of Theorem K_S (`PRODUCTS_CURVE.md` §2) gives
    (2πiK)^{−(d₁−m)}(Φ₁(2πiKξ₀ + Z) − x₁) = g(∇S(ξ₀)·Z) + O(1/K).
  * Since F₂(ξ₀) = 0, step 1 of Theorem GK (`GENERAL_V.md`) gives
    (2πiK)^{−(d₂−1)}(Φ₂(2πiKξ₀ + Z) − x₂) = ∇F₂(ξ₀)·Z + Φ_{2,d₂−1}(ξ₀) + O(1/K).
  * Here ∇S(ξ₀)·δ = ∇S(ξ₀)·p, and likewise for ∇F₂, by Euler. So only Lp enters, as in
    Theorem GK.
* **The limit system.** Near a root w₀ of multiplicity μ, g(ℓ₁·Z) = (ℓ₁·Z − w₀)^μ × unit, with
  ℓ₁ := ∇S(ξ₀). So the limit system is the linear system LZ + c = 0 of Theorem GK, with the first
  row raised to the power μ. Its zeros are isolated exactly when those of the linear system are.
* **The rest.** Steps 2–4 of Theorem GK, with multivariable Rouché when μ ≥ 2 (condition (b′) of
  `GENERAL_V.md` §5), and the use of Gallinaro's theorem and Proposition BR in Corollary GG, then
  go through unchanged. In real type, (F) for L means that Lℤⁿ is dense (GK3).
* **m = 2 without (c).** Write F₁ = S²T + GF₂ and replace Φ₁ by Φ′ := Φ₁ − G̃Φ₂.
  * By Lemma E⁺₂(d), θ* ≤ 0 means that Φ′_{d₁−1} vanishes on C′ near ξ₀. So
    ∇Φ′_{d₁−1}(ξ₀) = A∇S(ξ₀) + B∇F₂(ξ₀) for some A, B ∈ ℂ, and the K^{d₁} and K^{d₁−1}
    coefficients of the expansion vanish.
  * The K^{d₁−2} coefficient is T(ξ₀)(ℓ₁·Z)² + Aℓ₁·Z + Bℓ₂·Z + Φ′_{d₁−2}(ξ₀), with
    ℓ₂ := ∇F₂(ξ₀). It equals g(ℓ₁·Z) + B(ℓ₂·Z + Φ_{2,d₂−1}(ξ₀)), where
    g(w) := T(ξ₀)w² + Aw + Φ′_{d₁−2}(ξ₀) − BΦ_{2,d₂−1}(ξ₀).
  * This triangular change of equations does not change the limit system's zeros or their
    multiplicities. ∎

* **(F) failing at a simple root.** Near a simple root w₀ of g, the implicit function theorem
  turns the first row into ℓ₁·Z − w₀ + K^{−1}(…) + O(K^{−2}), so the normalised system has the
  form LZ + c + K^{−1}N′(Z) + … of §3. As after Corollary KS₂⁺ (§2e), the rows of Theorem PS with
  s ≥ 1 then apply as at a smooth point: for s = 1 Remark GG₁ (no Gallinaro), Proposition LSᵢ,
  Theorem GC with Theorems LS₂(α) and LS₂c, and Lemma TC; for s = 2 Corollary GG, Theorem BC₂
  and Proposition BC₂ᵢ. So the blind case with an omitted or exceptional rational coincidence is
  left only at multiple roots of g (a surface form of Theorem LS_S), and where those rows leave
  something at a smooth point.

> **Corollary Z_KS₂ (density at KS₂ points) [P, conditional on Gallinaro's Theorem 8.8].** Assume
> Corollary KS₂ with w₀ a simple root of g, and (I) at ξ₀: the coordinates of ξ₀ are ℚ-linearly
> independent. Then the exponential points of X × W are Zariski dense in X × W.

*Proof.* This is Theorem ZI (`DENSITY_IRRATIONAL.md` §3) with the KS₂ limit system.
* **Step 1 of ZI.** Under (c), row 1 scaled by ε^{d₁−m} (ε = 1/K) is polynomial in ε, with value
  g(ℓ₁·η) at ε = 0, by step 1 of Theorem K_S. Row 2 scaled by ε^{d₂−1} has value ℓ₂·η + c₂.
  * Near A_{w₀} := {ℓ₁·η = w₀, ℓ₂·η + c₂ = 0} the Jacobian in η is (g′(w₀)ℓ₁; ℓ₂), of rank 2,
    because g′(w₀) ≠ 0.
  * So X near infinity in direction ξ₀ is, near A_{w₀}, a smooth analytic family over ε whose
    fibre at ε = 0 is A_{w₀}. This is step 1 of ZI with L := (g′(w₀)ℓ₁; ℓ₂) and
    c := (−g′(w₀)w₀, c₂).
* **(N) and (I).** (E) and (a) hold by assumption, and the smoothness of the family replaces the
  smoothness of ζ₀ on Z(Φ_top). Lζ₀ = 0 by Euler, so (I) gives (F), as in Lemma 1 of
  `DENSITY_IRRATIONAL.md`.
* **The rest.** Steps 2–4 of ZI use only the limit problem A_{w₀} × W and the family structure,
  and go through unchanged.
* **m = 2 without (c).** The same proof works with the quadratic g of the last step of the proof
  of Corollary KS₂. ∎

> **Corollary Z_KS₂′ (density at KS₂ points by limit sets) [P, conditional on Gallinaro's Theorem
> 8.8].** Assume the hypotheses of Corollary KS₂ at the generic points ξ of an open subset of
> C′_ℝ (off countably many proper analytic subsets), for a root w₀(ξ) of g_ξ of any multiplicity
> that depends continuously on ξ. Let s be the dimension of the space of rational vectors in the
> row space of L(ξ) for generic ξ ∈ C′. Assume s = 0, or (H4) of Theorem Z_GK for the constants
> c(ξ) = (−w₀(ξ), Φ_{2,d₂−1}(ξ)). Then the exponential points of X × W are Zariski dense in X × W.
> Neither (I) nor simplicity of w₀ is needed.

*Proof.* This is Theorem Z_GK (`DENSITY_IRRATIONAL.md` §4), with the KS₂ limit system in place of
the GK one.
* (H1) holds because X × W is a product: 𝔅′ = P × W with P := ℙ(C′). (H2) holds because C′ is of
  real type, (H3) is (E) at generic ξ, and (H4) is assumed when s ≥ 1.
* Step 2 of Theorem Z_GK makes each boundary solution a limit of exponential points, through
  Theorem GK and Proposition C2. For KS₂ the proof of Corollary KS₂ does this. Its limit system is
  still LZ + c = 0, with the first row raised to the power μ when w₀ has multiplicity μ, so
  Theorem BG and Proposition BR give the boundary solutions as before.
* Steps 3 and 4 only count dimensions: dim P + dim W = (n − 3) + 2 = n − 1. ∎

* So the resonant directions, which Corollary Z_KS₂ excludes by (I), and the multiple roots of g
  need no new chart: the limit-set argument sees only where the points accumulate.
* (H4) fails exactly for rigid coincidences, as in Theorem Z_GK. For non-products, Corollary
  KS₂_V transfers the same way, since Theorem Z_GK is stated for V.

*What KS₂ does not reach.* The rational cases with an omitted value (s ≥ 1, coincidence value in
B), which for curves needed the two-scale chart LS_S. For m ≥ 3 it also misses the data with
θ* ≤ 0 for which no choice of polynomial equations satisfies (c).

**Example and numerical check** (`num/e2plus_check.py`, output `num/e2plus_check.out`).
* Take n = 4 and Φ₁ = (y₁ − √2y₂)² + y₃ + 0.3y₄ + c₁, Φ₂ = y₃y₄ − y₁² + l₂·y + c₂, with real X.
  * Here S = y₁ − √2y₂, m = 2, F₂ = y₃y₄ − y₁², and C is the real quadric cone
    C′ = {S = 0, y₃y₄ = 2y₂²} counted twice.
  * C has no smooth point, and C′ has real points and is of real type. So none of Theorem PS,
    Corollary W′ and Lemma E₂′ applies.
  * Here k = 0, so θ* = 1/2, and the edge is binomial with ω² = iU(ξ̂)/(2π(∇S·v_*)²), where
    U = y₃ + 0.3y₄.
* W has a regular corner along σ = cone(e₁, e₃). There r(ξ)·V = (−2ξ₁, ξ₄), so the sign condition
  holds where ξ₁ξ₄ > 0.
* (a) The script uses the scale K := k₂ (so |ξ| = √8·K) and lattice points with ξ/K → (√2, 1, 2, 1),
  for K = 10² … 10⁸, and finds an exponential point over each.
  * The S-normal displacement s₁ = ∇S·Vs = (∇S·v_*)λ satisfies s₁² ≈ iU(ξ)/2π, so
    Im t₁/√K → Im√(2.3i/2π) = 0.427818. The script finds 0.427845 at K = 10⁸, a difference of the
    size of the O(1) correction.
  * Im t₂/√K → (2ξ₁/ξ₄)·0.427818 = 1.21003; the script finds 1.21016 at K = 10⁸.
  * Residuals are ≤ 10⁻⁴², and |u| falls to 10⁻¹¹⁶⁷⁵.
  * The truncated approximants agree with the points to within |u|, or to the solver tolerance
    once |u| is below it.
* (b) Control: the corner cone(−e₁, e₄), where (r·v₁)(r·v₂) = (2ξ₁)ξ₃ > 0.
  * The script solves the truncated system there near both E⁺ positions.
  * Each solution has Im t ≈ (∓0.428, ±0.605)√K, so one coordinate of u blows up and the end of
    that corner is never reached.

**What is left of non-reduced real components** (ROADMAP M2 step 2).
* Non-curvilinear components, where both F₁ and F₂ are singular along C′ (Jacobian of rank 0, for
  example F₁ = S₁^{m₁}T₁ and F₂ = S₂^{m₂}T₂). They need a Newton polygon in two normal variables.
  *Since then (§2e):* when both vanish to the same order m with transversal leading forms, Theorem
  E⁺⁺₂ gives points with no sign condition. Unequal orders remain. *Since then:* Proposition UO
  (§2e) at a simple root line of the lower-order leading form.
* Curvilinear components whose reduced normal r is not real up to a scalar (possible only for
  non-real X). The proof goes through with Im(ωβ) in place of (Im ω)β, and the condition becomes
  one on the arguments of the edge roots. Not analysed.
* Theorem E⁺₂ with the sign condition failing at every corner for every ξ̂ (r vanishing on a ray
  along C′), or N(ξ̂) singular at every admissible corner.
* The blind case with an omitted rational coincidence (a surface LS_S), and m ≥ 3 with θ* ≤ 0 but
  (c) failing for every choice of equations. *Since then (the remark after Corollary KS₂):* at a
  simple root of g the s ≥ 1 rows of Theorem PS apply, so only multiple roots are left there.
* Density without (NT), and density at KS₂ points without (I) or at multiple roots of g. At simple
  roots with (I) it is Corollary Z_KS₂.

### 2d. (E) failing with dim R ≥ 2 (Lemma D2, Proposition D2_B, Theorem RO₂)

Lemma EF says that when (E) fails at a smooth real point ξ₀, W is fibred by curves in cosets of a
subtorus T_R with R ⊆ ker L(ξ₀) rational. For r := dim R = 1, Lemma CYL settles existence. Here
r ≥ 2. Two mechanisms appear.
* When X itself sees only the quotient in one of its equations, the problem splits into two curve
  products (Proposition D2_B).
* Otherwise the cone C contains the complex R-orbits of its real points. These give a family of
  contacts on a ray of Trop(W) inside R. Letting the contact move along the orbit supplies the
  parameter that the degenerate Kronecker problem lacks (Theorem RO₂).

Notation: π: ℂⁿ → ℂⁿ/R_ℂ ≅ ℂ^{n−r} and [π] are the quotient maps, as in Lemma CYL. After a
unimodular change of coordinates, R = 0 ⊕ ℚ^r, y = (y′, z) and s = (s′, s_R).

> **Lemma D2 (structure) [P].** Let C′ be an irreducible component of C whose real points are
> Zariski dense in it. Suppose (E) fails at the smooth real points of C′ in a non-empty open
> subset of C′_ℝ. Then there is a rational R ⊆ ℚⁿ of dimension r ≥ 1 with these properties.
> * (a) W is fibred by curves in cosets of T_R. That is, W′ := [π](W) is a free curve in
>   (ℂ^×)^{n−r}, and for generic w′ ∈ W′ each component of W_{w′} := {s_R : (w′, s_R) ∈ W} is a
>   curve that lies in no coset of a proper subtorus of T_R.
> * (b) C′ + R_ℂ = C′.
> * (c) If X × W is rotund, then X′ := closure of π(X) is either all of ℂ^{n−r} (case A) or a
>   hypersurface (case B).

*Proof.*
* By Lemma EF, each such ξ₀ has a rational R(ξ₀) ⊆ ker L(ξ₀) along whose cosets W is fibred.
  Countably many R occur, so by Baire one R serves an open set U of real points. Take R minimal
  among the subspaces that serve U.
* **(a)** The fibres of [π]|_W are the integral curves of the line field T log W ∩ R_ℂ. By the Ax
  argument of Lemma EF and minimality of R, a generic one lies in no coset of a proper subtorus of
  T_R. If W′ lay in a coset of a proper subtorus, so would W.
* **(b)** L(ξ)v = 0 for v ∈ R and ξ ∈ U. This is a polynomial condition on ξ, and U is Zariski
  dense in C′, so it holds on all of C′. Hence every v ∈ R_ℂ is tangent to C′ at every smooth
  point, and translation by R_ℂ preserves C′.
* **(c)** Rotundity for M = π gives dim X′ + dim W′ ≥ n − r, so dim X′ ≥ n − r − 1. ∎

* For n = 4 and r = 2, (b) forces C′ = R_ℂ, a rational plane: this is the rigid case of §4b, now
  with (E) failing. For n ≥ 5, C′ = π^{−1}(π(C′)) is a cylinder over a cone of dimension
  n − 2 − r in the quotient.
* In case B the ideal of X contains a non-zero polynomial in y′ alone.
* r ≤ n − 2, because R ⊆ ker L(ξ₀) and L(ξ₀) has rank 2.

> **Proposition D2_B (case B: two curve products) [P].** Let X and W be free, with X × W rotund.
> Suppose W is fibred by curves in cosets of T_R as in Lemma D2(a), with 2 ≤ r ≤ n − 2, and X′ is
> a hypersurface. Suppose also:
> * (B2) for y′ in a dense open subset of X′, every component of X_{y′} := {z : (y′, z) ∈ X} is a
>   hypersurface in ℂ^r of degree ≥ 2.
>
> Then the exponential points of X × W are Zariski dense in X × W.

*Proof.*
1. **The quotient.** Let 𝒢 ⊆ X′ × W′ be the product of the dense open set of (B2) with the set of
   generic w′ of Lemma D2(a). X′ × W′ is a hypersurface times a curve in dimension n − r ≥ 2.
   * X′ is irreducible and additively free, since X is free; W′ is free.
   * A hypersurface times a free curve is rotund.
   * So Theorem PC (`PRODUCTS_CURVE.md`) and Theorem PCZ (`DENSITY_CURVE.md`) apply: the
     exponential points of X′ × W′ are Zariski dense in it, hence so are those in 𝒢.
2. **The fibres.** The fibre of X × W → X′ × W′ over (y′, w′) is X_{y′} × W_{w′}. A point
   (y′, z) ∈ X with y′ an exponential point of X′ × W′ is an exponential point of X × W iff
   e^z ∈ W_{e^{y′}}, that is, iff z is an exponential point of X_{y′} × W_{e^{y′}}. Over a point
   of 𝒢, Theorems PC and PCZ, applied to each pair of components, make these Zariski dense in the
   fibre.
3. **Density.** Let Z ⊆ X × W be closed and contain every exponential point. By steps 1–2, Z
   contains the fibres over a Zariski-dense set of base points. The base points whose fibre lies
   in Z form a constructible set, by Chevalley's theorem applied to the complement. So that set
   contains a dense open subset of X′ × W′, and Z contains a dense open subset of the irreducible
   X × W. Hence Z = X × W. ∎

* (B2) fails when generic fibres of X have hyperplane components. Theorem PC still applies to a
  hyperplane fibre {μ·z = c} with μ ∉ ℝ·ℚ^r, but the rational μ occur on a countable union of
  closed sets, which the countable set of exponential points of X′ × W′ might fill. Not pursued.
* Existence needs only one base point in 𝒢.

**The R-orbit chart.** Now drop case B. Let ρ be a ray of Trop(W) with primitive vector v := v_ρ,
and D_ρ ⊆ W̄ its boundary curve in a tropical compactification.
* Near a point of D_ρ that is not a corner, with W regular there, W = {s = u^v g(u, w)}: u = 0 on
  D_ρ, w is a coordinate on D_ρ, g is holomorphic and g(0, ·) lifts D_ρ to the torus. Write D_ρ° for
  D_ρ minus its corners and D̃_ρ° for its universal cover.
* Let C′ be a component of C with C′ + ℂv = C′, and ξ₀ ∈ C′_ℝ a smooth point of C. (By Lemma D2(b)
  this holds for every v ∈ R.) Put L := L(ξ₀) and, for η ∈ ℂ, ζ_η := 2πiξ₀ + ηv ∈ C′. These are
  contacts on the ray: Re ζ_η = (Re η)v.
* Since C′ is invariant under ℂv, T_{ζ_η}C′ = T_{2πiξ₀}C′. So where ζ_η is a smooth point of C,
  L(ζ_η) = A(η)D·L with A(η) ∈ GL₂(ℂ) polynomial in η and D := diag((2πi)^{d_k−1}).
* Put c(ζ) := (Φ_{k,d_k−1}(ζ))_k and c̃(η) := (A(η)D)^{−1}c(ζ_η). This is a rational function of η,
  regular where ζ_η is a smooth point of C, with c̃(0) = c(ξ₀). It records how the first-order data
  of X change along the R-orbit.
* Since Lv = 0, h_ρ(w) := L log g(0, w) is a well-defined holomorphic map D̃_ρ° → ℂ²: rescaling u
  changes log g(0, w) by a multiple of v.
* Let H be the closure of Lℤⁿ in ℂ². The **limit system** is G(w, η; g) := h_ρ(w) + c̃(η) + 2πig,
  for g ∈ H: two equations in the two unknowns (w, η).

> **Theorem RO₂ (the R-orbit chart) [P].** In this setting, suppose there are w₀ ∈ D̃_ρ°, η₀ with
> Re η₀ < 0 and ζ_{η₀} a smooth point of C, and g* ∈ H with G(w₀, η₀; g*) = 0. Suppose also that
> the Jacobian (h_ρ′(w₀) | c̃′(η₀)) is invertible. Then X × W has infinitely many exponential points
> y = 2πip + Kηv + log g(e^{Kη}, w), with p ∈ ℤⁿ, |p − Kξ₀| bounded, and (w, η) arbitrarily close
> to (w₀, η₀) for K large. In particular u = e^{Kη} has |u| ≤ e^{K Re η₀/2}: the points run into
> the end of W along ρ at an exponential rate, in the direction ζ_{η₀}.

*Proof.*
1. **Expansion along the contact family.** Since F_k(ζ_η) = 0, for Z bounded
   Φ_k(Kζ_η + Z) − x_k = K^{d_k−1}[∇F_k(ζ_η)·Z + c_k(ζ_η)] + O(K^{d_k−2}(1 + |Z|²)),
   uniformly for η in compact sets. After multiplying by (A(η)D)^{−1}, the normalised system is
   LZ + c̃(η) + O((1 + |Z|²)/K).
2. **Points near D_ρ.** Put y := 2πip + Kηv + log g(u, w) with u := e^{Kη}. Then e^y = u^v g(u, w)
   lies in W. Write p = Kξ₀ + δ, so y = Kζ_η + Z with Z = 2πiδ + log g(u, w).
   * Lv = 0, and Lξ₀ = 0 by Euler, so LZ = 2πiLp + h_ρ(w) + O(|u|).
   * Moving p by a multiple of v changes Kη by a multiple of 2πi, and moving it along ξ₀ changes K.
     So only the part of δ transverse to these directions enters, and it is bounded.
   * The normalised equations are G(w, η; Lp) + O((1 + |δ|²)/K) + O(|u|) = 0. The u-term is
     holomorphic in (w, η), and its η-derivative is O(K|u|), still exponentially small.
3. **Kronecker.** As in step 3 of Theorem GK: for every ε > 0 there is r(ε) such that for every
   large K some p has |δ| ≤ r(ε) and |Lp − g*| < ε. When H is discrete, take Lp = g* exactly.
4. **Rouché.** By the inverse function theorem, G(·, ·; g) has a zero (w(g), η(g)) near (w₀, η₀)
   for |g − g*| < ε, with Re η(g) < Re η₀/2. The full system differs from G(·, ·; Lp) by
   O((1 + r(ε)²)/K) + O(e^{K Re η₀/2}) on a fixed polydisc around that zero. Rouché in two
   variables gives a zero (w_K, η_K) for all large K.
5. **Distinct points.** y determines e^y, hence (u, w) near D_ρ, hence p modulo ℤv. ∎

* Theorem RO₂ does not use (E). It applies wherever C contains the complex line through a real
  point in the direction of a ray of Trop(W).
* The ζ_η are face contacts on ρ, but condition (b) of `FACE_KRONECKER.md` fails for them:
  L(ζ_η)v = 0, so ζ_η is not isolated in C ∩ (ζ_η + ℂv). Theorem RO₂ removes this degeneracy by
  taking η as an unknown. The constant c̃(η) of the limit system moves along the R-orbit until
  h_ρ(D̃_ρ°) + c̃(η) meets −2πiH.

> **Lemma RO (the limit system has a root) [P].** Let L be real. Suppose the vectors Lv_{ρ′}, over
> the corner points of D_ρ (where it meets the boundary curves D_{ρ′}), span ℝ². Suppose
> c̃(η) = c̃₀ + aη is affine, with a ∉ ℝ².
> * (a) If Lℤⁿ is dense in ℝ², the limit system has a root with Re η₀ < 0 and invertible Jacobian.
> * (b) If X is real and Lℤⁿ is a lattice, the limit system has a root with Re η₀ < 0. It is
>   non-degenerate unless every such root lies at one of the finitely many zeros of h_ρ′ ∧ α on
>   the curve γ of the proof.
>
> For real X, c̃(η) = P(η/2πi) with P a rational map with real coefficients. So a = b₁/2πi with
> b₁ ∈ ℝ², and the hypothesis on a holds as soon as c̃ is affine and non-constant, as in the
> example below. In the setting of Lemma D2 the spanning condition holds whenever D_ρ dominates
> W′: the corner points of D_ρ map onto the punctures of W′, whose valuation vectors span
> ℝ^{n−r} because W′ is free, and L = L′∘π with L′ onto ℝ².

*Proof.*
* **Tentacles.** At a corner point, on D_{ρ′}, let u′ be a coordinate on D_ρ vanishing there.
  * Since the corner is regular, h_ρ = (log u′)Lv_{ρ′} + (holomorphic in u′).
  * So the amoeba 𝒜 := Re h_ρ(D̃_ρ°) = L log|g(0, D_ρ°)| ⊆ ℝ² contains points tending to infinity
    in the direction −Lv_{ρ′}, within bounded distance of a ray.
  * Going once around the corner adds 2πiLv_{ρ′} to h_ρ.
* **Balancing.** D_ρ is a curve in the torus orbit O_ρ, so its valuation vectors at the corner
  points, the v_{ρ′} modulo v, sum to 0. Since Lv = 0, Σ Lv_{ρ′} = 0. With the spanning hypothesis,
  every non-zero linear form on ℝ² takes both signs on the Lv_{ρ′}. Since 𝒜 is connected, it
  meets every line.
* **The real part.** A root needs Re(h_ρ(w) + c̃(η)) = 0 with Re η < 0, that is,
  Re h_ρ(w) ∈ ℬ := −Re c̃₀ + {−Re(aη) : Re η < 0}.
  * If Re a and Im a are independent, ℬ is an open half-plane.
  * Otherwise a = λα with α ∈ ℝ² and λ ∉ ℝ. Then Re(λη) takes every real value on {Re η < 0},
    so ℬ is the line −Re c̃₀ + ℝα. For real X this is the case a = iα with α = −b₁/2π.
  * In both cases ℬ contains a line, so 𝒜 meets ℬ.
* **(a)** Take w₀ with Re h_ρ(w₀) ∈ ℬ, then η₀ with Re η₀ < 0 and Re(h_ρ(w₀) + c̃(η₀)) = 0, and put
  g* := −Im(h_ρ(w₀) + c̃(η₀))/2π ∈ ℝ² = H.
  * The Jacobian is (h_ρ′(w₀) | a). Suppose h_ρ′ ∈ ℂa on the set of admissible w₀, which is an
    open set or a real curve. Then h_ρ′ ∈ ℂa everywhere, by analyticity.
  * At each corner point the residue Lv_{ρ′} of h_ρ′ would then lie in ℂa ∩ ℝ². That is 0 or a
    line, against spanning. So some admissible w₀ has invertible Jacobian.
* **(b)** Here a = iα with α = −b₁/2π ∈ ℝ² ∖ 0. For η = −s + it the root conditions read
  Re h_ρ(w) = −Re c̃₀ + tα,  2πg = −Im h_ρ(w) − Im c̃₀ + sα,  with s > 0.
  * Let λ be a non-zero linear form vanishing on α. The first condition is f(w) = λ₀ for
    f := λ∘Re h_ρ and λ₀ := −λ(Re c̃₀); it then fixes t.
  * f is single-valued and harmonic on D_ρ°, with f = λ(Lv_{ρ′})log|u′| + O(1) at the corner
    points. By balancing it tends to +∞ at some corner points and to −∞ at others.
  * So γ := {f = λ₀} is compact, and it bounds the region {f > λ₀}. It is therefore homologous
    in D_ρ° to the sum of small loops around the corner points in {f > λ₀}.
  * Along γ, Im h_ρ changes by c₁ := 2πΣ Lv_{ρ′} over those corner points, and λ(c₁) < 0. So some
    component γ₁ of γ has a change c₁′ with λ(c₁′) ≠ 0.
  * Put Λ := Lℤⁿ, a lattice containing every Lv_{ρ′}. On the universal cover, the values of
    x := −Im h_ρ − Im c̃₀ along the lifts of γ₁ form a proper curve in ℝ², invariant under
    translation by c₁′ ∈ 2πΛ.
  * Since λ(c₁′) ≠ 0, this curve meets every line parallel to α. So the region swept from it in
    the direction +α contains a translate of a half-plane, hence a point 2πg with g ∈ Λ. Then
    2πg − sα lies on the curve for some s > 0, and that point is a root.
  * The Jacobian (h_ρ′ | iα) is singular exactly at the zeros of h_ρ′ ∧ α. These are isolated:
    h_ρ′ ∧ α ≢ 0 by the argument of (a), and near the corner points with Lv_{ρ′} ∦ α it has a
    pole. ∎

*What Lemma RO does not cover.* Non-affine c̃, which is the general case once d_k ≥ 3, where ℬ can
be a thin region around a line. Then the existence of a root is a hypothesis. Also constant c̃,
where the first-order data of X do not change along the R-orbit. Then the limit system is
overdetermined, and the next order would need lattice approximations of precision 1/K.

**Numerical check** (`num/ro2_check.py`, output `num/ro2_check.out`).
* Take n = 4, R = span(e₃, e₄) and real X: Φ₁ = y₁(y₄ + 0.5y₁) + l₁·y + c₁,
  Φ₂ = y₂(y₄ − 0.7y₂) + l₂·y + c₂. Take W = {s₂ = 1 + s₁, s₄ = a + bs₃}.
  * C contains R_ℂ, and L(e₄) = (e₁*; e₂*) is rational (s = 2).
  * L dlog = (dlog s₁, dlog s₂) has rank 1 on W, so (E) fails at every real point of R_ℂ. The
    script checks det = 0 at random points.
  * The ray e₃ of Trop(W) lies in R, and c̃(η) = (l₁₄, l₂₄) + η(l₁₃, l₂₃)/2πi is affine.
* (a) The script finds 9 roots of the limit system with Re η₀ < 0. For three of them and
  K = 10 … 10⁴ it finds the exponential points.
  * K·|(y₁, η) − (y₁⁰, η₀)| converges (to 61.24, 30.41 and 182.31): the rate is 1/K.
  * Residuals are ≤ 10⁻³⁸, and e^y lies on W to 10⁻⁴⁶.
  * |u| = e^{K Re η} falls to 10⁻⁵⁷¹⁴³¹.
* (b) Control: with l₁₃ = l₂₃ = 0, c̃ is constant, and the limit system has no root. Its real part
  log|1 + e^{−l₁₄}| + l₂₄ = 1.026 does not depend on p₂ and is not 0.

**The two-scale core when C′ = R_ℂ (Lemma D2₀).** For n = 4, Lemma D2(b) forces C′ = R_ℂ. Then
the quotient coordinates of X near C′ are pinned to a fixed point, and constant first-order data
leave no freedom at all.

> **Lemma D2₀ [P].** In the setting of Lemma D2, suppose C′ = R_ℂ. Write y = (y′, z) with
> y′ := π(y) ∈ ℂ², let M(ζ) be the 2 × 2 matrix of y′-derivatives of the top forms at ζ ∈ R_ℂ, and
> c(ζ) := (Φ_{k,d_k−1}(ζ))_k. Let Θ be a compact set of directions in R_ℂ at which C is smooth
> and equal to C′, and put b(ζ) := M(ζ)^{−1}c(ζ), homogeneous of degree 0.
> * (a) Every y ∈ X with y/|y| ∈ Θ and |y| large has y′ = −b(y/|y|) + O(1/|y|).
> * (b) If e^{−b(ζ)} ∉ W′ for every ζ ∈ Θ, then X × W has no exponential points with y/|y| ∈ Θ
>   and |y| large.
> * (c) c̃ is constant along an R-orbit line 2πiξ₀ + ℂv exactly when b is constant on it. For
>   r = 2 (so for n = 4) this means that b is constant on R_ℂ, say b ≡ b₀. Then (b) applies to
>   every such Θ, unless the single point e^{−b₀} lies on W′.
> * (d) If X is free and n = 4, then d₁d₂ ≥ 2. So if C is generically reduced, it has a component
>   other than C′.

*Proof.*
* **(a).** Since y/|y| ∈ Θ ⊂ {y′ = 0}, |y′| = o(|y|). The top forms vanish on R_ℂ, so Taylor
  expansion in y′ gives Φ_k(y′, z) = c_k(z) + ∇_{y′}Φ_k(0, z)·y′ + O(|y′|²|z|^{d_k−2}), where
  c_k(z) := Φ_k(0, z) has degree ≤ d_k − 1 and ∇_{y′}Φ_k(0, z) = M_k(z) + O(|z|^{d_k−2}). M(ζ) is
  invertible on Θ, because C = C′ is smooth there and its tangent space is R_ℂ. Solving the two
  equations for y′ gives y′ = −M(z)^{−1}(c(z) − x) + O(|y′|²/|z|) + O(|y′|/|z|), hence the claim.
* **(b).** At an exponential point e^{y′} ∈ W′. By (a) this puts e^{−b(ζ)} within O(1/|y|) of W′
  for some ζ ∈ Θ. W′ is closed in (ℂ^×)² and Θ is compact, so that distance is bounded below.
* **(c).** On the orbit ζ_η = 2πiξ₀ + ηv the first-order system M(ζ_η)Z′ + c(ζ_η) = 0 of
  Theorem RO₂ reads Z′ = −b(ζ_η), while in the normalisation of Theorem RO₂ it reads
  M(2πiξ₀)Z′ + c̃(η) = 0 (up to the factors D). So c̃ is constant iff b is constant on the line.
  For r = 2, b is a rational function on ℙ(R_ℂ) ≅ ℙ¹, and the line meets every direction except
  [v], so b is then constant.
* **(d).** If d₁ = d₂ = 1, X is an affine plane parallel to R_ℂ, on which the rational forms
  y₁, y₂ are constant. So X free gives d₁d₂ ≥ 2, while C′ is a plane of degree 1. ∎

* **What this says.** When C′ = R_ℂ, the two-scale core is not a missing chart. Away from the
  finitely many directions where C′ meets other components or C is singular, C′ carries no
  exponential points at all, unless e^{−b₀} ∈ W′. A V in this part of the residue has its points
  near the other components of C, which exist when C is generically reduced.
* ~~**If e^{−b₀} ∈ W′.** The quotient condition then holds at order 0. At order 1/K, the term
  −b₁(ζ)/K of y′ must be tangent to log W′ at −b₀, which fixes finitely many directions ζ for
  generic data. In such a direction the fibre condition is a curve problem in a fixed direction,
  which generically has no solutions either. Not pursued.~~ *Correction:* this looked only at
  real directions ζ. The tangency condition defines a complex curve Σ of points, asymptotic to a
  complex line, and on Σ the fibre condition is an exponential polynomial in one complex
  variable, which has infinitely many zeros (Proposition D2₀⁺ below).

> **Proposition D2₀⁺ (the two-scale core when e^{−b₀} ∈ W′) [P].** In the setting of Lemma D2₀
> with b ≡ b₀, suppose w′₀ := e^{−b₀} lies on W′. Assume:
> * W′ is smooth at w′₀. Let n be a non-zero linear form on ℂ² that vanishes on the tangent line
>   of log W′ at −b₀.
> * On X near C′, y′ = −b₀ + β₁(z) + O(|z|^{−2}), with β₁ homogeneous of degree −1 (the next term
>   in the proof of Lemma D2₀(a)). The function ⟨n, β₁⟩ on R_ℂ has a simple zero direction ζ₁, and
>   [ζ₁] is a direction at which C is smooth and equal to C′.
> * Near w′₀, W = {(s′, s_R) : s′ ∈ W′, G(s′, s_R) = 0}, with G holomorphic in s′ and a Laurent
>   polynomial in s_R. The numbers λ·ζ₁, for λ in the support of G(w′₀, ·), are not all equal.
>   This holds when the fibre over w′₀ is a free curve.
>
> Then X × W has infinitely many exponential points y, with y′ → −b₀ and y/|y| tending to a
> direction in the complex line ℂζ₁.

*Proof.*
1. **The curve Σ.** Let ψ be a local equation of log W′ at −b₀ with dψ = n, and complete ζ₁ to a
   basis ζ₁, ζ₂ of R_ℂ. On z = wζ₁ + tζ₂, homogeneity gives
   ψ(y′) = w^{−2}(At + B + O((1 + |t|²)/|w|)), with A := ∂_{ζ₂}⟨n, β₁⟩(ζ₁) ≠ 0, since the zero is
   simple, and B a constant (from the next term of y′ and the curvature of log W′).
   * By the implicit function theorem, ψ = 0 has a solution t(w) = t₀ + O(1/|w|), t₀ := −B/A,
     holomorphic for |w| ≥ R.
   * So the points y(w) := (y′(z(w)), z(w)) of X, with z(w) := wζ₁ + t(w)ζ₂, satisfy
     e^{y′(w)} ∈ W′, and e^{y′(w)} → w′₀.
2. **The fibre condition.** F(w) := G(e^{y′(w)}, e^{z(w)}) = Σ_λ c_λ(w)e^{λ·z(w)}, with
   c_λ(w) = c_λ⁰ + O(1/|w|) and λ·z(w) = μ_λw + t₀λ·ζ₂ + O(1/|w|), where μ_λ := λ·ζ₁. So, term by
   term, F agrees with F₀(w) := Σ_λ a_λe^{μ_λw}, a_λ := c_λ⁰e^{t₀λ·ζ₂}, up to factors 1 + O(1/|w|).
3. **Zeros.** Let μ_a ≠ μ_b span an edge of the convex hull of the μ_λ.
   * Along the half-line in the w-plane on which Re(μ_aw) = Re(μ_bw) and this edge is extremal,
     the other terms are exponentially smaller:
     F₀ = a_ae^{μ_aw}(1 + (a_b/a_a)e^{(μ_b−μ_a)w} + O(e^{−c|w|})).
   * The bracket has the simple zeros w_j = (log(−a_a/a_b) + 2πij)/(μ_b − μ_a) on that half-line,
     and it is bounded below on the circles |w − w_j| = ρ. Rouché then gives a zero of F in each
     such disc, for |j| large with the sign that moves w_j along the half-line.
   * If further μ_λ lie on the edge, the bracket is a polynomial with at least two terms in
     e^{(μ_b−μ_a)w/N}, which has non-zero roots, and the same argument applies.
4. **Conclusion.** At a zero, y(w) ∈ X, e^{y′} ∈ W′ and G(e^{y′}, e^z) = 0, so e^y ∈ W. The zeros
   are distinct and tend to infinity in a fixed direction of the w-plane. ∎

* **The degenerate cases [P].** Write f₁ := ⟨n, β₁⟩, homogeneous of degree −1 on R_ℂ, and, if it
  vanishes identically, f_j for the first non-zero term of degree −j of ψ(y′(z)) (it collects
  ⟨n, β_j⟩ and the curvature of log W′ applied to lower terms).
  * *Some f_j ≢ 0, for free W.* If ψ(y′(z)) vanished to every order on X near C′, then
    e^{π(y)} ∈ W′ on X near C′, so the algebraic set π(X) would lie in the analytic curve log W′.
    By the Ax–Lindemann theorem for exp (an algebraic curve with algebraic image is a translate
    of a rational line), W′ would be a coset of a subtorus, and W would not be free.
  * *A multiple zero.* Let f₁ have a zero direction ζ₁ of order m ≥ 2, at which C is smooth and
    equal to C′, so f₁(ζ₁ + sζ₂) = A′s^m + O(s^{m+1}) with A′ ≠ 0. With t = τw^{1−1/m}, step 1
    reads w^{−2}(A′τ^m + B + o(1)) = 0. For B ≠ 0 it has m simple roots τ₀, and Σ is
    z(w) = wζ₁ + w^{1−1/m}τ(w)ζ₂, still asymptotic to the direction ζ₁. In step 2 the exponents
    gain sublinear terms τ₀(λ·ζ₂)w^{1−1/m}. They move the zeros of step 3 by o(|w|) and do not
    affect the dominance of the edge terms, which is linear in |w|. So the simple zero is not
    needed; only B = 0 at a multiple zero is left. (For a first non-zero f_j, j ≥ 2, the same
    scaling t = τw^{1−1/m} applies, with B from the next degree.) `num/d2mult_check.py` (§5)
    checks a double zero.
  * *No zero.* If f_j has no zero direction off the finitely many directions where C is singular
    or meets another component, then on every compact set Θ of good directions
    |ψ(y′(z))| ≥ c_Θ|z|^{−j}, so e^{y′} ∉ W′ there: C′ carries no exponential points with
    y/|y| ∈ Θ, as in Lemma D2₀(b). This is an empty component, not a missing chart. A rational
    function of degree −j on ℙ(R_ℂ) has j more poles than zeros, so this happens when the zeros
    of its numerator all fall on the singular directions, for instance when f₁ reduces to 1/ℓ.
  * *W′ singular at w′₀.* Use a branch of log W′ at −b₀ and its tangent line for n. On a
    singular branch ψ is replaced by a Puiseux equation, whose correction is o(|z|^{−j}), and
    t(w) is holomorphic in w^{−1/m′}; steps 2–4 are unchanged.
  * *All μ_λ equal.* Then the support of G(w′₀, ·) lies on a line orthogonal to ζ₁, so ζ₁ is a
    complex multiple of a rational v ∈ R and the fibre over w′₀ is a union of T_v-cosets. On Σ,
    F = e^{μw}(Σ_λ a_λ + O(1/|w|)) has no zeros for large |w| unless Σ_λ a_λ = 0, and then the
    next term of the expansion decides.
  * So for n = 4 the D2₀ components with e^{−b₀} ∈ W′ are good, or empty near all good
    directions, except when B = 0 at a multiple zero or the fibre over w′₀ is made of T_v-cosets
    in the direction of the zero.

* **The dichotomy for n = 4.** With Lemma D2₀(b): when C′ = R_ℂ and c̃ is constant, C′ carries no
  exponential points if e^{−b₀} ∉ W′, and infinitely many if e^{−b₀} ∈ W′, under the conditions
  above. So for n = 4 the two-scale core is closed for existence. Density is not claimed.
* **Where the points are.** y/|y| tends to a complex, in general non-real, direction of C′, and
  Re z grows linearly along a ray of the tropical curve of the fibre. So these points run into a
  boundary curve of W over a ray in R, as at RO₂ points, but with the limit system degenerate: the
  freedom comes from the 1/K term of y′.
* **Numerics** (`num/d2core_check.py`, output `num/d2core_check.out`).
  * n = 4, X = {y₁(y₃ + αy₄) = a₁, y₂(y₄ + γy₃) = a₂} and W = {s₁ + s₂ = c, s₁ + s₃ + s₄ = 0}, with
    complex α, γ, a₂. So C′ = {y₁ = y₂ = 0}, b ≡ 0, and e^{−b₀} = (1, 1) ∈ W′ iff c = 2.
  * For c = 2 the curve Σ has t(w) converging to t₀: it moves by 1.3·10⁻⁵ from |w| = 50 to
    |w| = 5000. From w_j, Newton's method finds an exponential point for every j = −5, …, −640.
    The equations hold to 7·10⁻³⁹ or better, and |y′| and the distance from the prediction both
    decay like 1/|j|.
  * Control, c = 2.1: e^{−b₀} ∉ W′, and Newton's method from the same starting points finds
    nothing, as Lemma D2₀(b) predicts.

**What is left of D2 for surfaces** (ROADMAP M2 step 3).
* Case A with c̃ constant along every ray of R with a horizontal boundary curve. This is the
  genuinely two-scale case: the quotient condition must hold to precision 1/K. *Since then:* when
  C′ = R_ℂ (all of n = 4), Lemma D2₀ shows that such a component carries no exponential points,
  unless e^{−b₀} ∈ W′, and then Proposition D2₀⁺ gives infinitely many. What is left is n ≥ 5
  with π(C′) ≠ 0, where the quotient has Kronecker freedom, and the degenerate cases of
  Proposition D2₀⁺ (no simple zero direction, a singular point of W′). *Since then (the
  degenerate cases after Proposition D2₀⁺):* multiple zeros with B ≠ 0 and singular points of
  W′ go through; no zero at the first non-vanishing order makes C′ empty near its good
  directions; left are B = 0 at a multiple zero and coset fibres in the direction of the zero.
* Non-affine c̃ (degrees ≥ 3) without a root of the limit system; rays of R whose boundary curves
  are vertical, or the absence of rays in R.
* Hyperplane fibres in case B, and components C′ with small real locus, where Lemma D2(b) is not
  available.
* Density at RO₂ points. The approximants involve log g(0, w) along D_ρ, which is not algebraic, so
  the vertex argument of Theorem Z_m does not apply as it stands.

### 2e. Non-curvilinear non-reduced real components (Theorem E⁺⁺₂)

In §2c one of the two equations is reduced along C′, and it confines the displacement to one real
direction, the kernel of the reduced normal; a sign condition at a corner is then needed. When
both top forms vanish to the same order m ≥ 2 along C′, the displacement has two free directions,
the lower-order terms fix it as a root of a square homogeneous system, and the degree argument of
Lemma X_e supplies the corner.

**Setting (E⁺⁺₂1).**
* C′ is an irreducible component of C whose real points are Zariski dense in it. Near its generic
  points, C′ = Z(S₁, S₂) with S_k ∈ ℝ[y] homogeneous of degree δ_k, and ∇S₁, ∇S₂ independent.
* For some m ≥ 2, F₁ and F₂ lie in the m-th power of the ideal (S₁, S₂) in the local ring at the
  generic point of C′. Near generic points, F_i = Σ_{|a|=m} A_{i,a}S^a + O(S^{m+1}), with A_{i,a}
  regular and homogeneous of degree d_i − Σ_k a_kδ_k.
* **Leading forms.** For ξ ∈ C′ put Q_i(ξ; w) := Σ_{|a|=m} A_{i,a}(ξ)w^a, homogeneous of degree m
  in w ∈ ℂ².
* **(TQ)** At generic ξ ∈ C′, Q₁(ξ; ·) and Q₂(ξ; ·) have no common zero in ℂ² ∖ 0.
  * Then C = C′ near ξ, with multiplicity m², and the Jacobian of (F₁, F₂) vanishes along C′.
  * So C is not curvilinear along C′, and §2c does not apply.
* **Next-order data.** c(ξ) := (Φ_{1,d₁−1}(ξ), Φ_{2,d₂−1}(ξ)) is not zero at generic ξ ∈ C′.

**The leading system.** At ξ ∈ C′_ℝ,

  (#)  Q_i(ξ; ω) = −c_i(ξ)/(2πi),  i = 1, 2.

* By (TQ) the system has no zeros at infinity, so by Bézout it has m² roots counted with
  multiplicity.
* *Real X.* If the Φ_i are real, then Q_i and c_i are real at real ξ. Put ω = e^{iπ/2m}ω′.
  * Since Q_i(e^{iπ/2m}ω′) = iQ_i(ω′), (#) becomes the real system Q_i(ξ; ω′) = c_i(ξ)/2π.
  * A real root ω′ gives Im ω = sin(π/2m)·ω′, which is not zero.

**The normal projection.**
* S_ξ: ℝⁿ → ℝ², v ↦ (∇S₁(ξ)·v, ∇S₂(ξ)·v). Its kernel is T_ξC′_ℝ.
* For a maximal cone σ = cone(v₁, v₂) of Trop(W) put N_σ(ξ) := S_ξV_σ, a real 2 × 2 matrix.

> **Lemma E⁺⁺₂ (a corner exists) [P].** Let ξ ∈ C′_ℝ. Suppose S_ξ is proper on Trop(W), that is
> Trop(W) ∩ T_ξC′_ℝ = {0}, and injective on the span of some maximal cone. Then S_ξ(Trop W) = ℝ².
> So every ϑ ∈ ℝ² outside the finitely many lines spanned by the images of rays lies in
> S_ξ(relint σ) for some maximal cone σ with N_σ(ξ) invertible.

*Proof.* As in Lemma X_e of `CURVE_FIBRES.md` §7b: the pushforward (S_ξ)_*[Trop W] is a balanced
2-dimensional weighted complex in ℝ², so it has constant density.
* The density is positive near the image of a cone on which S_ξ is injective.
* Hence every point of ℝ² off the images of the rays, and off the images of the cones on which
  S_ξ is not injective (these are lines), lies in the interior of S_ξ(σ) for some maximal σ with
  N_σ(ξ) invertible. ∎

> **Theorem E⁺⁺₂ (a non-curvilinear multiple real component) [P].** Assume (E⁺⁺₂1), (TQ) and
> c ≢ 0 on C′. Let ξ̂₀ ∈ C′_ℝ be generic, ω₀ a simple root of (#) at ξ̂₀, and σ a maximal cone of
> Trop(W) along which W has a regular end, such that N := N_σ(ξ̂₀) is invertible and
> **N^{−1}Im ω₀ lies in the open positive quadrant**, that is, Im ω₀ ∈ S_ξ̂₀(relint σ). Put
> θ := 1 − 1/m. Then X × W has infinitely many exponential points
>
>   y = 2πi(p + Vt) + log h(e^{2πit}),  t = τ₀(p) + K^θ(N^{−1}ω₀ + o(1)),
>
> with p ∈ ℤⁿ in an open cone around ℝ₊ξ̂₀ and K := |ξ(p)|. Both end coordinates are at most
> e^{−cK^θ}. Lattice points p and p′ give the same point only if p − p′ ∈ Vℤ².

*Proof.*
1. **Base points.** N is invertible, so span_ℝσ ∩ T_ξ̂₀C′_ℝ = 0. As in step 1 of Theorem E⁺₂, there
   is an open cone Γ around ξ̂₀ and a real-analytic τ₀: Γ → ℝ², homogeneous of degree 1, with
   ξ(p) := p + Vτ₀(p) ∈ C′_ℝ. Put ξ̂ := ξ(p)/K.
2. **Expansion.** Write t = τ₀(p) + K^θN_σ(ξ̂)^{−1}ω and y = 2πi(ξ(p) + Vt′) + α, with
   t′ := t − τ₀(p) and α := log h(u). Then w := S_ξ̂Vt′ = K^θω, and |t′| ≍ K^θ.
   * Since S_k(ξ(p)) = 0: S_k(y) = (2πi)^{δ_k}K^{δ_k−1}(w_k + O(K^{2θ−1} + |α|)).
   * A_{i,a}(y) = (2πiK)^{deg A_{i,a}}(A_{i,a}(ξ̂) + O(K^{θ−1})).
   * Terms of order m + 1 in S contribute O(K^{d_i−m−1}|w|^{m+1}), and
     Φ_{i,d_i−1}(y) = (2πiK)^{d_i−1}(c_i(ξ̂) + O(K^{θ−1})). Lower-degree parts are O(K^{d_i−2}).
   * Since mθ = m − 1, dividing by (2πi)^{d_i}K^{d_i−1} gives
     Q_i(ξ̂; ω) + c_i(ξ̂)/(2πi) + O(K^{−1/m}(log K)^C) + O(K^C|u|).
3. **The end is reached.** For ω near ω₀, Im t = K^θN_σ(ξ̂)^{−1}Im ω, because τ₀ is real. For ξ̂
   near ξ̂₀ this lies in K^θ times a compact subset of the open positive quadrant. So
   |u_k| = e^{−2π Im t_k} ≤ e^{−cK^θ}, and the u-terms are negligible.
4. **Rouché.** The normalised system converges to (#) uniformly for ξ̂ near ξ̂₀ and ω near ω₀.
   Since ω₀ is simple, it has a zero ω_p near ω₀ for every p in a smaller cone with K large.
5. **Distinct points.** As in step 5 of Theorem E⁺₂. ∎

* **Where the sign condition went.** In §2c the reduced equation forces the displacement into the
  real line ker(r·V), which must meet the open quadrant: a sign condition. Here (#) fixes the
  displacement up to the finitely many roots, and the corner is found by Lemma E⁺⁺₂, whose only
  input is properness.
* **Corollary E⁺⁺₂′.** Let W be schön. Assume (E⁺⁺₂1), (TQ), c ≢ 0, and at a generic ξ̂₀ ∈ C′_ℝ:
  * (#) has a simple root ω₀ with Im ω₀ outside the image lines of the rays;
  * S_ξ̂₀ is proper on Trop(W) and injective on some maximal cone.

  Then Lemma E⁺⁺₂ supplies σ, and X × W has infinitely many exponential points. For real X the
  condition Im ω₀ ≠ 0 holds at every real root of the real system.

> **Corollary Z⁺⁺₂ (density) [P].** Assume Theorem E⁺⁺₂ with X irreducible, and:
> * **(NT⁺⁺)** for each d ∈ ℤ² ∖ 0, the function ξ ↦ d·N_σ(ξ)^{−1}Im ω₀(ξ) does not vanish
>   identically on C′_ℝ near ξ̂₀, where ω₀(ξ) is the continuation of the root.
>
> Then the exponential points of X × W are Zariski dense in X × W.

*Proof.* This is the proof of Corollary Z⁺₂.
* *Approximants.* Delete the u-terms. The system Φ(2πi(p + Vt) + α₀) = x is polynomial in (p, t),
  and its zero near the position of Theorem E⁺⁺₂ is simple. So it gives an algebraic approximant
  t°(p), exponentially close to the true t(p).
* *Immersion.* As in Corollary Z⁺₂.
* *Directions.* At the exponential points, −log|u^j| = 2πK^θ j·N_σ(ξ̂)^{−1}Im ω₀(ξ̂) + o(K^θ). So
  ā(ξ̂) := N_σ(ξ̂)^{−1}Im ω₀(ξ̂) plays the role of ā. By (NT⁺⁺), on an open subcone the minimising
  face of the Newton polyhedron is a single vertex, with a uniform gap.
* *The vertex case.* As in Corollary Z⁺₂. ∎

> **Corollary Z⁺⁺₂′ (without (NT⁺⁺)) [P].** Assume Theorem E⁺⁺₂ with X irreducible and free. Then
> the exponential points of X × W are Zariski dense in X × W.

*Proof.* If (NT⁺⁺) fails for some d, the minimising face can be an edge Δ with direction d for all
ξ̂ near ξ̂₀. Then Proposition Z_m′ applies, with θ := 1 − 1/m.
* (★) holds with e^{−cK^θ}, as above.
* The approximant t° = τ₀ + t′ is algebraic, with τ₀ real and homogeneous of degree 1, and
  t′ = K^θ(N_σ(ξ̂)^{−1}ω₀(ξ̂) + o(1)).
* For j ∈ Δ, the real part of g_j = 2πi(j − j₀)·t° loses its K^θ term, because
  (j − j₀)·N_σ^{−1}Im ω₀ ≡ 0. So along a line its intermediate terms have exponents < θ. Its
  imaginary part has the linear term 2π(j − j₀)·τ₀ and intermediate terms with exponents ≤ θ < 1.
* These are the hypotheses of Proposition Z_m′, and freeness gives density. ∎

* **Non-products.** Replace the regular end of W by the K-adic end of the fibre along σ, with
  (TRI*) at the real points used, and Trop(W) by the fibre fan Σ in Lemma E⁺⁺₂.
  * The fibre's drift α = O(log K) enters step 2 only through the error O(|α|K^{−θ}), because
    θ ≥ 1/2. So the proof is unchanged, and simpler than that of Proposition E⁺₂_V
    (`SURFACE_FIBRES.md` §7a), since there is no composite Newton polygon.
  * Density uses the log-Puiseux approximants of Theorem Z_E⁺, as in Corollary Z⁺₂_V. Call these
    Proposition E⁺⁺₂_V and Corollary Z⁺⁺₂_V.
**Unequal orders (Proposition UO).** Now let F₁ and F₂ lie in different powers of (S₁, S₂) along
C′: F_i = Σ_{|a|=m_i} A_{i,a}S^a + O(S^{m_i+1}) near generic points, with 2 ≤ m₁ < m₂, leading
forms Q₁(ξ; w) of degree m₁ and Q₂(ξ; w) of degree m₂, (TQ) as before, and c₂ ≢ 0 on C′.
* At the scale |w| ≍ K^{1−1/m₂} of the second equation, the first one is too large unless w lies
  near a root line of Q₁(ξ; ·). So the balance is: w along a root line of Q₁, with its length
  fixed by the second equation.

> **Proposition UO (unequal orders) [P].** In this setting let ξ̂₀ ∈ C′_ℝ be generic, λ₁ ∈ ℂ² ∖ 0
> span a simple root line of Q₁(ξ̂₀; ·), and r₀ ∈ ℂ satisfy r₀^{m₂}Q₂(ξ̂₀; λ₁) = −c₂(ξ̂₀)/2πi. Let σ
> be a maximal cone of Trop(W) along which W has a regular end, with N := N_σ(ξ̂₀) invertible and
> N^{−1}Im(r₀λ₁) in the open positive quadrant. Put θ := 1 − 1/m₂. Then X × W has infinitely many
> exponential points
>
>   y = 2πi(p + Vt) + log h(e^{2πit}),  t = τ₀(p) + K^θ(N^{−1}r₀λ₁ + o(1)),
>
> with p ∈ ℤⁿ in an open cone around ℝ₊ξ̂₀ and K := |ξ(p)|. Both end coordinates are at most
> e^{−cK^θ}.

*Proof.* As for Theorem E⁺⁺₂, with w = K^θW, except for the normalisation of the first equation.
1. **Normalisation.** Divide Φ₁ − x₁ by (2πi)^{d₁}K^{d₁−m₁/m₂}, the size of its order-m₁ part,
   and Φ₂ − x₂ by (2πi)^{d₂}K^{d₂−1}. Then
   * E₁ = Q₁(ξ̂; W) + O(K^{−1/m₂}): the order-(m₁ + j) parts have relative size K^{−j/m₂}, the
     next-order data c₁ relative size K^{m₁/m₂−1} ≤ K^{−1/m₂}, and the corrections of step 2 of
     Theorem E⁺⁺₂ relative size K^{θ−1} = K^{−1/m₂};
   * E₂ = Q₂(ξ̂; W) + c₂(ξ̂)/2πi + O(K^{−1/m₂}(log K)^C), exactly as in Theorem E⁺⁺₂ with m = m₂.
2. **The limit system** Q₁(ξ̂₀; W) = 0, Q₂(ξ̂₀; W) = −c₂/2πi is square, and W₀ := r₀λ₁ is a simple
   root of it. In the basis (λ₁, μ), with μ transverse, Euler's identity gives ∂_{λ₁}Q₁(W₀) = 0
   and ∂_{λ₁}Q₂(W₀) = m₂Q₂(W₀)/r₀ ≠ 0, by (TQ). Simplicity of the root line gives ∂_μQ₁(W₀) ≠ 0.
   So the Jacobian determinant is −∂_μQ₁(W₀)·m₂Q₂(W₀)/r₀ ≠ 0.
3. **The end is reached and Rouché.** Im t = K^θN^{−1}Im W, with W near W₀, so both end
   coordinates are at most e^{−cK^θ} and the u-terms are negligible. The normalised system
   converges to the limit system uniformly near (ξ̂₀, W₀), and Rouché gives a zero for every p in
   a smaller cone with K large, as in steps 4 and 5 of Theorem E⁺⁺₂. ∎

* **The corner.** Lemma E⁺⁺₂ supplies σ when S_ξ̂₀ is proper on Trop(W), injective on some maximal
  cone, and Im(r₀λ₁) lies off the image lines of the rays. For real X and a real root line λ₁,
  −c₂/(2πiQ₂(λ₁)) is purely imaginary, so some choice of r₀ has Im r₀ ≠ 0, and Im(r₀λ₁) is a
  non-zero multiple of λ₁.
* **Density.** Corollary Z⁺⁺₂′ applies with θ = 1 − 1/m₂ and X free: the approximant
  t° = τ₀ + K^θ(N^{−1}r₀λ₁ + …) is algebraic, with corrections in powers of K^{−1/m₂}, and the
  real parts of the tied terms keep exponents below θ.
* **Numerics** (`num/uo_check.py`, output `num/uo_check.out`).
  * n = 4, C′ = {y₁ = y₂ = 0}, Q₁ = y₁² − 2y₂² (m₁ = 2) and Q₂ = y₁³ + y₂³ + y₁y₂² (m₂ = 3), with
    generic lower-order terms. W is a generic plane in (ℂ^×)⁴ at its corner s₁ = s₂ = 0, where
    N_σ = I.
  * From the prediction (y₁, y₂) = 2πiK^{2/3}r₀λ₁, λ₁ = (√2, 1), Newton's method converges for
    K = 10³, …, 10¹². The deviation |W − W₀| decays like K^{−1/3} (0.0173, 0.0080, 0.0037, …,
    1.7·10⁻⁵). |s₁| falls from 10⁻⁸⁰ to 10^{−7.8·10⁷}, the X-equations hold to 10⁻⁴², and e^y lies
    on W to 10⁻⁴⁸.

**Weighted initial systems (Proposition NP).** Theorem E⁺⁺₂ and Proposition UO are two cases of one
mechanism: give the normal displacement the weight α, keep in each equation the parts that
dominate, and solve the resulting square system.
* For each i and each homogeneous part Φ_{i,j}, let o_{i,j} be its order along C′ (∞ if it
  vanishes) and Q_{i,j}(ξ; w) its leading form, homogeneous of degree o_{i,j} in w.
* With S(y) = (2πi)^δK^{δ−1}w as in Theorem E⁺⁺₂ and w = K^αW, the part Φ_{i,j} has size
  K^{j−(1−α)o_{i,j}}. Put e_i(α) := max_j (j − (1 − α)o_{i,j}) and
  I_i(α; ξ, W) := Σ (2πi)^{j−d_i}Q_{i,j}(ξ; W), over the j at which the maximum is attained.

> **Proposition NP (weighted initial systems) [P].** Let C′ be a component of C whose real points
> are Zariski dense, with local equations S₁, S₂ as in (E⁺⁺₂1). Suppose that for some α ∈ (0, 1)
> the system I₁(α; ξ̂₀, W) = I₂(α; ξ̂₀, W) = 0 has a simple root W₀ ≠ 0 at a generic ξ̂₀ ∈ C′_ℝ.
> Let σ be a maximal cone of Trop(W) with a regular end, N := N_σ(ξ̂₀) invertible and N^{−1}Im W₀
> in the open positive quadrant. Then X × W has infinitely many exponential points with
> t = τ₀(p) + K^α(N^{−1}W₀ + o(1)), and end coordinates at most e^{−cK^α}. The same holds after
> replacing Φ₂ by Φ₂ − gΦ₁, or Φ₁ by Φ₁ − gΦ₂, for a polynomial g, which does not change X.

*Proof.* Divide Φ_i − x_i by (2πi)^{d_i}K^{e_i(α)}. The parts at which e_i(α) is attained give
I_i(α; ξ̂, W). Every other part is smaller by a fixed power of K, since there are finitely many.
So are the higher-order terms of each part in S (relative size K^{α−1}) and the corrections of
step 2 of Theorem E⁺⁺₂. Since W₀ is simple, it continues to ξ̂ near ξ̂₀, and steps 3–5 of Theorem
E⁺⁺₂ apply unchanged. ∎

* **The cases.** Theorem E⁺⁺₂ is α = 1 − 1/m with I_i = Q_i + c_i/2πi. Proposition UO is
  α = 1 − 1/m₂, where I₁ = Q₁ alone and I₂ = Q₂ + c₂/2πi.
* **c ≡ 0.** Let both orders be m, and let Φ_{i,d_i−1} have order 1 along C′, with linear leading
  forms B_i. For m ≥ 3 the first tie is at α = 1 − 1/(m − 1), where I_i = Q_i + B_i/2πi. This
  square system has m² roots, one of them W = 0, and generically m² − 1 non-zero simple ones.
* **(TQ) failing.** (TQ) was used only to describe C near ξ̂. Theorem E⁺⁺₂ holds whenever (#) has
  a simple root. If Q₂ = gQ₁, replace Φ₂ by Φ₂ − gΦ₁, whose order along C′ is larger. That is
  the setting of Proposition UO or of this proposition.
* **What is not covered.** ~~Balances of weight α = 0, where the normal displacement stays
  bounded, for instance m = 2 with c ≡ 0, and order 1 for Φ_{i,d_i−1}. These would be a Kronecker
  chart in the normal coordinates, as Corollary KS₂ is for curvilinear components.~~ *Since then:*
  Corollary KS₂⁺ below. Left: initial systems without a simple non-zero root at any weight.
* **Density.** Corollary Z⁺⁺₂′ applies with θ = α for X free. The approximant is algebraic, with
  corrections in powers of K^{−ε}, and the tied terms keep exponents below α.
* **Numerics** (`num/np_check.py`, output `num/np_check.out`).
  * n = 4 and C′ = {y₁ = y₂ = 0}, with cubic forms Q_i and Φ_{i,2} = B_i(y₁, y₂)L_i(y₃, y₄), so
    m = 3 and c ≡ 0. W is the generic plane of `num/uo_check.py`, at its corner s₁ = s₂ = 0.
  * The initial system at α = 1/2 has 8 non-zero roots, two with Im W₀ in the open quadrant.
    From the prediction (y₁, y₂) = 2πiK^{1/2}W₀, Newton's method converges for K = 10⁴, …, 10¹⁴.
    |W − W₀| decays like K^{−1/2} (1.8·10⁻³, 1.8·10⁻⁴, …, 1.8·10⁻⁸), and |s₁| = 10^{−1.0·10⁷} at
    K = 10¹⁴.

> **Corollary KS₂⁺ (weight 0 at a non-curvilinear component) [P, conditional on Gallinaro's
> Theorem 8.8 as Corollary GG is].** In the setting of Proposition NP, let G_i(ξ; w) := I_i(0; ξ, w)
> be the sum of the parts of Φ_i that maximise j − o_{i,j}. Let ξ₀ ∈ C′_ℝ be generic, put
> L := (∇S₁(ξ₀); ∇S₂(ξ₀)), and let w₀ ∈ ℂ² be a simple root of G(ξ₀; ·). Suppose (E) holds for L
> on W, and (F) holds for L (in real type: Lℤⁿ is dense in ℝ²), or the coincidence value that
> Proposition BR attaches to the constant c := −2πiw₀ lies outside its exceptional set B. Then
> X × W has infinitely many exponential points y = 2πip + log s, with |p − Kξ₀| bounded.

*Proof.* As Corollary KS₂. For bounded Z, each part satisfies
Φ_{i,j}(2πiKξ₀ + Z) = (2πiK)^{j−o_{i,j}}(Q_{i,j}(ξ₀; LZ/2πi) + O(1/K)), up to the constants of
Proposition NP, since S(2πiKξ₀ + Z) = (2πiK)^{δ−1}(∇S(ξ₀)·Z + O(|Z|²/K)). The parts that do not
maximise j − o_{i,j} are smaller by a factor 1/K. So the normalised system is
G(ξ₀; LZ/2πi) + O(1/K), and near the simple root its limit is the linear Kronecker system
LZ + c = 0 of Theorem GK. Steps 2–4 of Theorem GK and Corollary GG then apply. ∎

* **Positive and zero weights together.** The roots of G at infinity are the directions in which
  the displacement can grow, and those are the balances of positive weight. So a non-curvilinear
  component gives a chart unless no weight α ∈ [0, 1) has a simple initial root: a degenerate
  condition on the leading forms. At weight 0 the chart also needs (E) for L and (F) or w* ∉ B.
  *Since then (as in Corollary GG₀, §2i):* under (F) the condition (E) is not needed. If it
  fails, Lemma EF, whose proof uses only L and W, gives a rational R ⊆ ker L of dimension 1
  (dimension 2 would make the row space rational, against (F)), and Lemma CYL applies. So at
  weight 0 only s ≥ 1 with w* ∈ B is left.
  *Since then:* near the simple root w₀ the normalised system is LZ + c + K^{−1}N′(Z) + …, by
  the implicit function theorem, since the parts of lower weight are smaller by integer powers
  of 1/K. That is the form of §3, so the rows of Theorem PS with s ≥ 1 apply here as at a smooth
  real point, and their proofs use nothing else. For s = 1: Remark GG₁ (no Gallinaro) at a
  component of χ^{−1}(w*) with h_F non-constant, Proposition LSᵢ, Theorem GC with Theorems
  LS₂(α) and LS₂c when w* is omitted, and Lemma TC when every component is a coset (as in
  Corollary RP₀, §2i); (ν⁺) holds by the argument of Lemma NC, which only uses that the chart
  family lies in X. For s = 2: Corollary GG at isolated point coincidences, Proposition BC₂ᵢ and
  Theorem BC₂. What is left at weight 0 is then what those rows leave at a smooth point.
* **Density** at KS₂⁺ points follows as in Corollaries Z_KS₂ and Z_KS₂′, with G in place of g,
  since those proofs use only that the KS₂ limit system is a smooth family near a simple root.

* **What is left of the non-curvilinear case.**
  * ~~Unequal orders m₁ ≠ m₂: the two equations balance at different scales in the two normal
    directions, which is a two-dimensional tropical intersection problem.~~ *Since then:*
    Proposition UO, at a simple root line of the lower-order form. Left: c₂ ≡ 0, and multiple
    root lines.
  * ~~(TQ) failing.~~ *Since then:* not needed when (#) has a simple root; see Proposition NP.
  * ~~c ≡ 0 on C′: a deeper balance, as condition (c) is for §2c.~~ *Since then:* Proposition NP
    when a weight α > 0 gives a square initial system with a simple non-zero root, and Corollary
    KS₂⁺ at weight 0 [Gal].
  * Multiple roots, and roots with Im ω₀ on an image line.
* **Example and check.** `num/e2pp_check.py` (§5) takes n = 4, C′ = {y₁ = y₂ = 0} and
  F_i = Q_i(y₁, y₂), real quadratic forms (m = 2), at ξ̂ = e₃.
  * The four roots of (#) have Im ω in the four open quadrants, one each. So each quadrant corner
    cone(±e₁, ±e₂) works for exactly one root, as Lemma E⁺⁺₂ predicts.
  * At two of these corners Newton's method from t = √K N^{−1}ω₀ converges, for K = 10² … 10⁸,
    with residuals ≤ 10⁻⁵², |u₁| down to e^{−44429}, and deviation decaying like K^{−1/2}.
  * At the control corner cone(e₁, 5e₁ + e₂), whose image is a thin sector, no root works.

### 2f. Contacts on a ray in the real-part regime (Lemma W₄, n = 4)

At a component without real points, Theorem W gives a contact with Trop(W), but possibly on a
ray. Corollary FG then needs (b), (E) on Γ_ρ, and (F) or w* ∉ B. For n = 4 a ray contact can
instead be pushed into a neighbouring maximal cone, where Theorem E_m needs none of these.
* The mechanism is that of Lemmas E₂ and E₂ρ, at the contact ζ₀ in place of 2πiξ₀.
* By Euler, the real part of the conormal at ζ₀ vanishes on the ray.
* Write R(ζ₀) := (row space of L(ζ₀)) ∩ ℝ⁴. For n = 4, dim R(ζ₀) = dim(T_{ζ₀}C ∩ ℝ⁴), and the
  real-part map Re: C′ → ℝ⁴ is a local diffeomorphism at ζ₀ iff R(ζ₀) = 0. If dim R(ζ₀) = 1 it
  has a fold there.

> **Lemma W₄ (a ray contact is pushed into a maximal cone) [P].** Let n = 4, let W be schön, and
> let C′ be a component of C along which C is generically reduced. Let ζ₀ ∈ C′ be a smooth point,
> not a multiple of a real vector, with Re ζ₀ ∈ −relint ρ₀ for a ray ρ₀ = ℝ₊v₀ of Trop(W). Put
> T := T_{ζ₀}C′ and L := L(ζ₀).
> * **(a) No fold.** Suppose R(ζ₀) = 0. Then every maximal cone σ ∋ ρ₀ with LV_σ invertible
>   carries isolated contacts ζ near ζ₀ with −Re ζ ∈ relint σ.
> * **(b) A fold.** Suppose dim R(ζ₀) = 1. Then R(ζ₀) = ℝn₀, T ∩ ℝ⁴ = ℝu, and n₀·v₀ = 0.
>   * Let G be a local equation of C′ with ∇G(ζ₀) = n₀, and put κ := Re ∇²G(ζ₀)(u, u).
>   * Suppose κ ≠ 0 and u ∉ ℝv₀. Then the maximal cones σ = cone(v₀, v) with κ(n₀·v) < 0
>     carry isolated contacts near ζ₀ with −Re ζ ∈ relint σ. Those with κ(n₀·v) > 0 carry none
>     near ζ₀.
>   * Cones of the first kind exist unless every neighbour of v₀ lies in n₀^⊥.
>
> In both cases X × W has infinitely many exponential points (Theorem E_m), Zariski dense when
> Theorem Z_m applies. No condition on Γ_{ρ₀} or on w* is needed.

*Proof.*
1. **The real kernel.** As in Theorem E₂(b), the real row space of L has dimension
   4 − dim R(ζ₀), so the real kernel T ∩ ℝ⁴ has dimension dim R(ζ₀).
   * Euler's identity Lζ₀ = 0 gives n·Re ζ₀ = n·Im ζ₀ = 0 for every n ∈ R(ζ₀). Since
     Re ζ₀ ∈ ℝ₊(−v₀), this says n·v₀ = 0.
2. **(a)** For θ near θ₀ := Im ζ₀/2π, the implicit function theorem gives a unique root ω(θ) of
   F(V_σω + 2πiθ) = 0 near ω(θ₀) = (−a₀, 0), where Re ζ₀ = −a₀v₀. It is isolated.
   * As in step 2 of Lemma E₂, Re dω = 2π Im(M)dθ with M := (LV_σ)^{−1}L. The image of Im M has
     orthogonal complement {(n·v₀, n·v) : n ∈ R(ζ₀)} = 0.
   * So Re w takes both signs near θ₀, while Re w₀ stays near −a₀ < 0.
3. **(b), the contact branch.** If n₀·v ≠ 0, LV_σ is invertible. Indeed L(αv₀ + βv) = 0 gives
   β(n₀·v) = 0 after applying n₀, and then αv₀ ∈ ℝu forces α = 0. So ω(θ) exists as in step 2.
4. **(b), second order.** G(ζ₀ + h) = n₀·h + ½∇²G(ζ₀)(h, h) + O(|h|³). For a contact,
   h = Δw₀v₀ + wv + 2πiΔθ and n₀·h = (n₀·v)w + 2πi n₀·Δθ. Taking real parts,
   (n₀·v)Re w = −½Re ∇²G(ζ₀)(h, h) + O(|h|³).
   * The first-order part h₁ of h lies in T = span_ℂ(ζ₀, u), and Re h₁ ∈ ℝv₀. Write
     h₁ = αζ₀ + βu.
   * Since v₀, Im ζ₀ and u are independent (u in the real span of Re ζ₀ and Im ζ₀ would make T
     real), Im α = Re β = 0. So h₁ = αζ₀ + isu, with α and s real.
   * Euler's identity kills ζ₀ in ∇²G(ζ₀) on T. So ∇²G(ζ₀)(h₁, h₁) = −s²∇²G(ζ₀)(u, u), and
     **(n₀·v)Re w = ½κs² + O(|Δθ|³)**.
5. **(b), the sign.** Modulo span σ, which changes only Im ω, and the scaling θ ↦ cθ, Δθ has
   one transverse coordinate τ, and s = cτ with c ≠ 0.
   * Indeed s = 0 would give h₁ = αζ₀, so 2πiΔθ ∈ ℂζ₀ + span_ℂ σ, that is,
     Δθ ∈ ℝθ₀ + span σ.
   * So for small τ ≠ 0, Re w has the sign of κ/(n₀·v), while Re w₀ is near −a₀.
6. **(b), a neighbour of the right sign.** Balancing at ρ₀ gives Σ m_σ(n₀·u_σ) = 0, with
   n₀·u_σ of the sign of n₀·v_σ, as in Lemma E₂ρ(c). So both signs occur unless all are 0.
7. **Conclusion.** The contacts of steps 2 and 5 are isolated, with Re ω in the open negative
   orthant, and they form an open subset of the totally real M_σ. As in step 2 of Lemma E₂′,
   generic ones avoid the other components, and Theorems E_m and Z_m apply. ∎

> **Corollary W₄′ (components without real points, n = 4) [P].** Let n = 4, let W be free and
> schön, and let C′ be a component of C without real points, along which C is generically
> reduced. Then C′ gives exponential points of X × W, Zariski dense by Theorem Z_m, unless every
> contact ζ ∈ C′ (with Re ζ ∈ −Trop(W) ∖ 0) is degenerate in one of these ways:
> * Re ζ lies on a ray ρ₀, and either dim R(ζ) = 2, or dim R(ζ) = 1 with κ(ζ) = 0 or with every
>   neighbour of v₀ in R(ζ)^⊥;
> * the contact is not isolated: C′ lies in a hyperplane containing span_ℂ σ and ζ, or ζ lies
>   on a ruling of C′ inside span_ℂ σ.
>
> Theorem W supplies at least one contact. So C′ is bad only if Trop(W) meets Re(C′) in the
> relative interior of no maximal cone, apart from the non-isolated cases, and every contact on a
> ray has degenerate fold data.

*Proof.*
* **Re ζ in −relint σ.** Then ζ = V_σω₀ + 2πiθ₀ with Re ω₀ in the open negative orthant, a root
  of F(V_σω + 2πiθ₀) = 0. It is isolated unless C′ ∩ (span_ℂ σ + 2πiθ₀) contains a curve
  through ζ.
  * The cone over such a curve is C′.
  * So if θ₀ ∉ span σ, C′ lies in the hyperplane span_ℂ σ + ℂθ₀. Otherwise the curve lies in
    C′ ∩ span_ℂ σ, a union of rulings.
  * Theorem E_m needs only an isolated root, of any multiplicity, and Theorem Z_m applies as for
    any E_m contact.
* **Re ζ on a ray.** If R(ζ) = 0, Re is a local diffeomorphism at ζ. So contacts near ζ have real
  parts filling a neighbourhood of Re ζ in Trop(W), including points of −relint σ for the
  neighbouring cones. The first case applies to them.
  * If dim R(ζ) = 1 with κ ≠ 0 and a neighbour off R(ζ)^⊥, use the fold normal form. Write
    tangent vectors as h = h′ + isu, with h′ in a real complement of iℝu in T_ζC′.
  * As in step 4 of Lemma W₄, n₀·Re(ζ + h + O(h²)) is a quadratic in s with leading coefficient
    κ/2, up to terms in h′ and O(|h|³). So near Re ζ the image of Re is the side
    sign(κ)·(n₀·y − ψ(y′)) ≥ 0 of a hypersurface tangent to n₀^⊥, with ψ quadratic.
  * Points −av₀ − bv with small b > 0 and κ(n₀·v) < 0 lie strictly inside. Their preimages near ζ
    are contacts in −relint cone(v₀, v), and the first case applies again. ∎

* **The geometric picture.** Re(C′) is the union of the real planes Re(ℂζ), ζ ∈ C′. It is a closed
  cone, usually with interior. Corollary W₄′ says that a bad component of type (N) has
  Re(C′) ∩ Trop(W) inside the rays, up to the non-isolated cases. The rays touch Re(C′) at
  degenerate fold points, from outside.
* **What it changes.** Item 1 of the `ASSEMBLY_E2.md` residue, for n = 4, no longer contains
  ray contacts where (E) fails on Γ_ρ or w* ∈ B. Those are pushed into a maximal cone. What is
  left: Trop(W) meets Re(C′) only on rays, at fold points with κ = 0, with a star tangent to the
  fold, or with a real tangent plane; and the non-isolated cases, which the next remarks reduce
  further. *Since then (§2h):* by Lemma W₆ only stronger degeneracies are left, listed in
  Corollary W₆′. A fold over a ray always gives contacts in a neighbouring cone, whatever the
  star.
* *Correction.* The first version of this corollary also listed contacts in a maximal cone at
  which the cone is tangent to the fold locus, or the tangent plane is real. Those are isolated
  roots, which is all Theorem E_m needs.
* **Rulings in span_ℂ σ.** If C′ ⊇ ℂζ₁ with ζ₁ ∈ span_ℂ σ, the whole ruling consists of
  contacts at σ, and the root is not isolated. This is the R-orbit situation of Theorem RO₂,
  inside a 2-cone and along the cone's own ruling, and that chart is not written out. But such
  a ruling is not an obstruction by itself.
  * Re(ℂζ₁) = span σ contains both rays of σ, so the ruling has contacts λζ₁ on them.
    R(λζ₁) = R(ζ₁), since L(λζ) is L(ζ) up to row scalings.
  * At those points Lemma W₄ applies, with the other neighbouring cones σ′. Their contacts near
    λζ₁ do not lie on rulings inside span_ℂ σ′. Such rulings would accumulate at ℂζ₁ ⊆
    span_ℂ σ ∩ span_ℂ σ′ = ℂv_ρ, and ζ₁ would be a multiple of a real vector.
  * So the ruling case is degenerate only if, at both rays of σ, the star is flat (the other cone
    lies in span σ) or the fold data are degenerate. *Since then (§2h):* at a fold the image
    contains the closed half-space of its tangent hyperplane (Lemma W₆(iv)), and ν ⊥ span σ.
    So, by balancing, a neighbour off span σ gets contacts unless every neighbour lies in
    span σ, or the ray contact is degenerate in the sense of Corollary W₆′.
* **A hyperplane.** If C′ lies in a hyperplane H, only the cones with span_ℂ σ ⊆ H are blocked.
  These are the cones in the real plane H ∩ ℝ⁴ if H is not real, and in H ∩ ℝ⁴ if it is.
* `num/w4_check.py` (§5) checks Lemma W₄ at a fold, with a control.

### 2g. Real components in the real-part regime (Corollary W₅, Lemma E₂χ, n = 4)

Theorem W gives contacts only at components without real points. At a real component, Re
vanishes on the cone iC′_ℝ, so Re: C′ → ℝ⁴ is not proper, and Re(C′) can miss Trop(W). But the
charts of §2f are local at the contact. A real component can have ordinary contacts at its
non-real points, and then it needs neither a Kronecker chart nor Gallinaro's theorem.

> **Corollary W₅ (components with real points) [P].** Let n = 4, let W be free and schön, and let
> C′ be a component of C along which C is generically reduced, with or without real points.
> Suppose some contact ζ ∈ C′ (Re ζ ∈ −Trop(W) ∖ 0) is not a multiple of a real vector, and is
> not degenerate in the sense of Corollary W₄′. Then C′ gives exponential points of X × W,
> Zariski dense by Theorem Z_m.

*Proof.* The proof of Corollary W₄′ is local at the contact, and Lemma W₄ asks only that ζ not
be a multiple of a real vector. Theorem W entered only to supply a contact. ∎

* *Since then (§2h):* Lemma W₆ is local too, so for ray contacts "degenerate" can be read in
  the narrower sense of Corollary W₆′: singular, of corank one with κ = 0 and no cubic term, or
  with a real tangent plane and a real second fundamental form.

* A contact that is a multiple of a real vector is never isolated in a maximal cone. If ζ = λξ
  with ξ real and Re ζ ∈ −relint σ, then ξ ∈ span σ, and the ruling ℂξ ⊆ span_ℂ σ consists of
  contacts. So Corollary W₅ asks for a contact in the real-part regime proper.
* At a component real near a smooth real point ξ₀, Lemma E₂ (step 5) says why the imaginary
  regime gives nothing there: at every cone with L(ξ₀)V_σ invertible, the roots near 2πiξ₀ have
  Re ω ≡ 0. The other cones are those whose span meets T(ξ₀) := T_{ξ₀}C′_ℝ. At such a crossing,
  contacts in the real-part regime leave the Kronecker cone iC′_ℝ.

> **Lemma E₂χ (a real tangent plane crossing a cone) [P].** Let n = 4 and let W be schön. Let ξ₀
> be a smooth real point of C whose component C′ is real near ξ₀ (type (T1)), and put
> T(ξ) := T_ξC′_ℝ for real points ξ of C′ near ξ₀. Let σ = cone(v₁, v₂) be a maximal cone of
> Trop(W) such that
> * T(ξ₀) ∩ span σ = ℝx₀ with x₀ ∈ relint σ, and ξ₀ ∉ span σ;
> * **(χ)** the crossing is transverse: along a real curve in C′_ℝ through ξ₀, transverse to
>   ℝξ₀, the function ξ ↦ det(v₁, v₂, T(ξ)) has a simple zero at ξ₀.
>
> Then for every small s > 0 there is a contact ζ(s) ∈ C′ with Re ζ(s) = −sx₀ + O(s³) and
> ζ(s) = iξ₀ + O(s). It is an isolated root of F(V_σω + 2πiθ) = 0 with Re ω in the open
> negative orthant. So X × W has infinitely many exponential points (Theorem E_m), Zariski dense
> by Theorem Z_m when X is free. No Kronecker chart and no theorem of Gallinaro is used.
>
> The contacts come from one side of the crossing: their real base points ξ(τ) on the curve
> have τ = αs² + O(s⁴), with α as in step 3.

*Proof.* Choose a real complement N₀ of T₀ := T(ξ₀). Near ξ₀, C′ is the graph {z + g(z)} of a
holomorphic map g from a neighbourhood of ξ₀ in T₀ ⊗ ℂ to N₀ ⊗ ℂ, with g(ξ₀) = 0 and
dg(ξ₀) = 0. Since C′ is real near ξ₀, g is real on T₀, so its Taylor coefficients at real
points are real. Let π: ℝ⁴ → ℝ⁴/span σ be the quotient map.
1. **Imaginary parts.** For a ∈ T₀ near ξ₀ and small b ∈ T₀, put w := z + g(z) with z := a + ib.
   Expanding g at a,
   Im w = b + dg_a(b) − (1/6)d³g_a(b, b, b) + O(|b|⁵),
   and b + dg_a(b) lies in T(ξ), ξ := a + g(a). For ζ := iw, Re ζ = −Im w. So ζ is a contact at
   σ iff π(Im w) = 0 and Im w ∈ relint σ.
2. **The contact equation.** Put a(τ) := ξ₀ + τt₀ with t₀ ∈ T₀ ∖ ℝξ₀, and b := sx₀ + ry₀ with
   y₀ ∈ T₀ ∖ ℝx₀. Let A_τ(b) := π(b + dg_{a(τ)}(b)). Since π(x₀) = 0 and dg(ξ₀) = 0,
   A_τ(x₀) = τp + O(τ²) and A_τ(y₀) = q + O(τ), with p := π(d²g_{ξ₀}(t₀, x₀)) and
   q := π(y₀) ≠ 0. The equation π(Im w) = 0 reads A_τ(b) = (1/6)π(d³g_{a(τ)}(b, b, b)) + O(|b|⁵).
3. **Solving it.** det A_τ = τ det(p, q) + O(τ²), and det A_τ is det(v₁, v₂, T(ξ(τ))) up to a
   non-vanishing factor. So (χ) says det(p, q) ≠ 0. Substitute τ = s²τ̃ and r = s³r̃, and divide
   by s³:
   τ̃p + r̃q = c + O(s²), with c := (1/6)π(d³g_{ξ₀}(x₀, x₀, x₀)),
   where the O(s²) is real-analytic in (s, τ̃, r̃). Write c = αp + βq. The implicit function
   theorem gives a solution (τ̃, r̃)(s) = (α, β) + O(s²) for all small s.
4. **The contact.** Then Im w = sx₀ + O(s³) lies in span σ, and in relint σ for small s > 0.
   With x₀ = c₁v₁ + c₂v₂, ζ(s) = iw = V_σω₀ + 2πiθ₀, where θ₀ := Re w/2π and the real vector
   ω₀ = −s(c₁, c₂) + O(s³) lies in the open negative orthant.
5. **Isolated.** By the proof of Corollary W₄′, ζ(s) is isolated unless C′ lies in a hyperplane
   H ⊇ span_ℂ σ, or ζ(s) lies on a ruling inside span_ℂ σ.
   * A ruling would put Re w = ξ₀ + O(s²) in span σ, against ξ₀ ∉ span σ.
   * As C′ is real, C′ ⊆ H forces C′ ⊆ H ∩ H̄. If H ≠ H̄ this is a real plane P_ℂ, and T(ξ) = P
     for all ξ. If H = H̄, then T(ξ) and span σ lie in the real 3-space H ∩ ℝ⁴ and always meet.
     Either way det(v₁, v₂, T(ξ)) ≡ 0, against (χ).
6. **Conclusion.** Isolated roots persist under small changes of θ, so θ₀ may be taken
   rational, as in step 4 of Lemma E₂. Theorem E_m applies at the regular end of σ. Near iξ₀
   the contact lies on C′ alone, along which C is reduced, so Theorem Z_m applies. ∎

* **Where the crossings are.** On each oval of ℙ(C′)_ℝ, write T(ξ) = span(ξ, ξ′) along a lift
  of the oval to ℝ⁴. Going once round a one-sided oval changes the frame to (−ξ, −ξ′), which
  has the same orientation. So det(v₁, v₂, ξ, ξ′) is a function on the oval, and it changes sign
  an even number of times. At each zero, T(ξ) meets span σ in a line, inside ±relint σ or not;
  only the first kind is used.
* **Neither kind is forced.** If the real locus is a small oval, T(ξ) stays near one plane,
  which generically meets no span σ. But crossings of the first kind are forced if the
  projections of v₁ and v₂ to ℝ⁴/T(ξ) have different winding numbers round an oval, along which
  neither lies in any T(ξ). The angle between them then changes by a non-zero multiple of 2π, so
  it passes through π, where T(ξ) contains av₁ + bv₂ with a, b > 0.
* **Example** (`num/e2chi_check.py`, §5). On a real quartic cone with one oval, eight of the nine
  cones of a product of two lines have crossings of the first kind. A random search finds
  contacts exactly at those eight cones, so there the other non-real contacts of Corollary W₅
  add no cone.
* **What it changes.** Gallinaro's theorem entered at real components with s = 0, through
  Corollary GG. For n = 4 it is not needed at a real component one of whose real tangent planes
  crosses the relative interior of a maximal cone transversally (Lemma E₂χ), or that has a
  non-degenerate non-real contact (Corollary W₅). The real-type rows of Theorem PS, with their
  Kronecker and log-scale charts, then matter only at real components with neither.

### 2h. Degenerate ray contacts (Lemma W₆, Corollary W₆′, Proposition W₆, n = 4)

Corollary W₄′ left, at a component without real points, the case where Trop(W) meets Re(C′)
only on rays, at degenerate fold points. Lemma F of `RI_DIM2.md` (folds are convex from outside)
and two more local images settle most of it. At a fold the image of Re contains the closed
half-space bounded by its tangent hyperplane, so a star tangent to the fold gets contacts too. At
a cusp, and at a real tangent plane with a non-real second fundamental form, the image is a
neighbourhood. A topological variant of Theorem A (Proposition W₆) then adds one more condition.

**Notation.** At a smooth point ζ of C′ put T := T_ζC′, and let Q_ζ: T → ℂ⁴/T be the second
fundamental form. Since C′ is a cone, Q_ζ(ζ, ·) = 0, as in the proof of Lemma F. So
Q_ζ(h) = ℓ(h)²c, with ℓ a linear form on T vanishing on ζ and c ∈ ℂ⁴/T. When dim R(ζ) = 2,
T = P₀ ⊗ ℂ with P₀ := T ∩ ℝ⁴, so ℂ⁴/T = (ℝ⁴/P₀) ⊗ ℂ has a real structure.

> **Lemma W₆ (local images of the real-part map) [P].** Let ζ be a smooth point of C′, not a
> multiple of a real vector. Then Re(C′) contains a neighbourhood of Re ζ in each of these cases:
> * (i) dim R(ζ) = 0;
> * (ii) dim R(ζ) = 1, and ζ is a cusp of Re|_{C′}: the height along the preimage of the normal
>   line has a non-zero cubic term;
> * (iii) dim R(ζ) = 2, and c is not a complex multiple of a real vector of ℝ⁴/P₀.
>
> * (iv) At a fold (dim R(ζ) = 1, κ(ζ) ≠ 0), with R(ζ) = ℝν and the sign of ν suitably chosen,
>   Re(C′) contains {y : ⟨ν, y − Re ζ⟩ ≤ 0} near Re ζ: the closed half-space bounded by the
>   tangent hyperplane of the fold image.

*Proof.* (i) is the inverse function theorem, and (ii) the intermediate value theorem, as in
`RI_DIM2.md` §5.
* (iv) By Lemma F, near Re ζ the image is {t ≤ ψ(x′)} with t = ⟨ν, y − Re ζ⟩, in linear
  coordinates (x′, t), and ψ convex. Since ψ(0) = 0 and dψ(0) = 0, ψ ≥ 0, so {t ≤ 0} lies in
  the image.
* (iii) Let N be a real complement of P₀, and write the points of C′ near ζ as ζ + h + φ(h),
  with h = a + ib, a, b ∈ P₀, and φ(h) = ℓ(h)²c + O(|h|³) ∈ N ⊗ ℂ. Then
  Re(ζ + h + φ(h)) = Re ζ + a + Re(ℓ(h)²c) + O(|h|³).
  * Give a the weight 2 and b the weight 1. Then ℓ(h)² = −ℓ(b)² up to weight 3, so the map is
    (a, b) ↦ (a, −Re(ℓ(b)²c)) up to terms of weight ≥ 3.
  * ℓ restricted to P₀ is an ℝ-linear isomorphism onto ℂ, since its kernel ℂζ contains no real
    vector. With c = c₁ + ic₂ and c₁, c₂ ∈ N independent, w ↦ Re(wc) = (Re w)c₁ − (Im w)c₂ is
    an isomorphism ℂ → N. So b ↦ −Re(ℓ(b)²c) is a branched double cover, and the leading map
    has an isolated zero of degree ±2.
  * Terms of higher weight do not change the degree on a small weighted sphere. So the map is
    onto a neighbourhood of Re ζ. ∎

* *When c is real.* If c = μr with r real and μ ≠ 0, the second order covers only the line ℝr,
  and the degree argument fails. Along the two null lines of b ↦ Re(μℓ(b)²) the cubic term of φ
  takes over, at the scale |b| ≍ |y|^{1/3} for a target Re ζ + y. In the example of
  `num/w6_check.py` every target is still reached, twice, at that scale.

**Removable touching.** Let p be the unit vector of a ray, with p ∈ K := Re(C′) ∩ S³, and let
Γ := Trop(W) ∩ S³. Call the touching at p *removable* if for small δ the arcs of Γ ∖ {p} near p
all lie in one connected component of B(p, δ) ∖ K. At a fold over p the complement of the local
image is convex (Lemma F), so a touching at which every point over p is a fold is removable.

> **Corollary W₆′ (what is left of type (N), n = 4) [P].** Let n = 4, let W be free, and let C′
> be a component of C without real points, along which C is generically reduced. If W is not
> schön, fix a log resolution as in Lemma NS, and call its rays σ_i the resolution rays. Then C′
> gives exponential points of X × W, Zariski dense by Theorem Z_m, unless:
> * every maximal cone σ of Trop(W) whose relative interior meets Re(C′) off the resolution rays
>   is blocked: C′ lies in a hyperplane containing span_ℂ σ, or all those contacts lie on
>   rulings of C′ inside span_ℂ σ; or
> * Re(C′) ∩ Trop(W) ∖ 0 lies in finitely many rays (of Trop(W), or resolution rays); every
>   contact of C′ on them is a singular point of C′, or a smooth point ζ with dim R(ζ) = 1,
>   κ(ζ) = 0 and no cubic term, or with dim R(ζ) = 2 and c zero or a complex multiple of a real
>   vector; and at one of these rays the touching is not removable.

*Proof.*
1. **Contacts off the rays.** A contact in relint σ off the resolution rays lies in the relative
   interior of a 2-dimensional cone σ_I of the resolution, which has regular ends (Lemma NS(c),
   (d)), with span σ_I = span σ. If σ is not blocked, one such contact is isolated, by the
   proof of Corollary W₄′, and Theorem E_m applies.
2. **A non-degenerate ray contact.** Let ζ be a contact with Re ζ = −a₀v₀ on a ray, of a kind
   not listed. By Lemma W₆, Re(C′) contains a neighbourhood of Re ζ, or, at a fold, the
   half-space {⟨ν, y − Re ζ⟩ ≤ 0}. For a cone σ′ = cone(v₀, v) at the ray, the points
   −av₀ − bv with b > 0 small have ⟨ν, y − Re ζ⟩ = −b⟨ν, v⟩, since ⟨ν, v₀⟩ = 0 by Euler.
   * Balancing at v₀, paired with ν ⊥ v₀, shows that some neighbour has ⟨ν, v⟩ ≥ 0. At a
     resolution ray inside a cone of Trop(W), one of its two neighbours, which point in
     opposite directions from it, has it.
   * The points of −relint σ′ near Re ζ then lie in Re(C′). They give contacts off the finitely
     many rays, and step 1 applies.
3. **What is left.** Suppose no cone that is not blocked meets Re(C′) in its relative interior
   off the resolution rays. If some cone does, the first bullet holds. Otherwise Re(C′) ∩ Trop(W)
   ∖ 0 lies in the rays of Trop(W) and the resolution rays, every contact on them is degenerate
   by step 2, and by Proposition W₆ the touching at one of them is not removable. ∎

> **Proposition W₆ (removable touchings) [P].** Let n = 4, let C′ be a component of C without
> real points, and let F ⊆ ℝ⁴ be a balanced 2-dimensional fan with positive weights, connected
> through codimension one (for instance Trop(W) with W irreducible). Then Re(C′) ∩ F ∖ 0 does
> not lie in finitely many rays at all of which the touching is removable.

*Proof.* Put Γ := F ∩ S³ and K := Re(C′) ∩ S³, which is closed since Re is proper on C′.
Suppose K ∩ Γ consists of finitely many points p₁, …, p_k, each a vertex of Γ or an interior
point of an edge, with removable touching. (K ∩ Γ ≠ ∅ by Theorem A of `RI_DIM2.md`.)
1. **Pushing the cycle off K.** For small δ, let U_i be the component of B(p_i, δ) ∖ K that
   contains the arcs of Γ ∖ {p_i} near p_i. Let c_P be the cycle of Lemma B of `RI_DIM2.md` for
   an oriented plane P. In each ball, cut these arcs at points q of U_i, delete their parts
   between p_i and q, and join a point p′_i ∈ U_i to the points q by paths in U_i, with the same
   weights and orientations.
   * The result c′_P is a cycle, since its boundary at p′_i is that of c_P at p_i, which is 0
     (by Lemma B there at a vertex, and trivially inside an edge).
   * It is supported off K, and c′_P − c_P bounds a chain inside the balls.
2. **A plane missing the balls.** Choose ζ ∈ C′ with p_i ∉ P_ζ for all i. This is possible.
   * Otherwise p_i ∈ P_ζ for an open set of rulings, for some i. The points λζ with
     Re(λζ) = p_i then form a surface in p_i + iℝ⁴. Its tangent planes lie in iℝ⁴, so the
     tangent planes of C′ there are complexified real planes.
   * The Gauss map of ℙ(C′) is holomorphic, and takes values in the totally real Grassmannian of
     real planes on an open set. So it is constant, and C′ is a real plane, against
     C′ ∩ ℝ⁴ = 0.
   * Shrink δ so that S(P_ζ) misses the balls.
3. **Positivity.** P_ζ ⊆ Re(C′), so P_ζ ∩ F = 0. Then deg_{P_ζ}(F) > 0, in the notation of
   Lemma L there.
   * Otherwise no maximal cone is transverse to P_ζ. Each cone σ then maps to a ray of
     ℝ⁴/P_ζ, not a line, since σ ∩ P_ζ = 0. By connectivity all map to one ray r.
   * A linear form vanishing on P_ζ and positive on r ∖ 0 is then ≥ 0 on Γ. By the barycentre
     identity in the proof of Theorem C there (∫_Γ f = 0 for every linear f on a balanced
     geodesic network), it vanishes on Γ. So F ⊆ P_ζ, a contradiction.
   * By Lemma L, lk(S(P_ζ), c_{P_ζ}) ≠ 0. The same holds for c′_{P_ζ}, since the chain of step
     1 misses S(P_ζ).
4. **The torsion argument.** The map (p, ζ) ↦ Re ζ/|Re ζ| on the circle bundle Ŝ over the
   normalisation of ℙ(C′) has image K, so it lands in S³ ∖ supp c′_{P_ζ}. By Lemma T of
   `RI_DIM2.md` (Hopf torsion) a non-zero multiple of the fibre class vanishes in H₁(Ŝ). The
   fibre maps onto S(P_ζ), so a non-zero multiple of lk(S(P_ζ), c′_{P_ζ}) vanishes, against
   step 3. ∎

* *Since then (Lemma H, §2i):* removability is not needed. Removing from Ŝ a contact set without
  1-cycles keeps the fibre class torsion, so a finite contact set already gives the
  contradiction; and the real points of C′ enter as boundary loops.

> **Lemma W₇ (the hyperplane case) [P].** Let n = 4, let W be free, and let C′ be a component of
> C without real points that lies in a hyperplane H and is not a plane.
> * **(a)** If H is not real, every contact at a cone σ with span_ℂ σ ⊆ H lies on one of the
>   finitely many rulings C′ ∩ span_ℂ σ. So the hyperplane case is the ruling case.
> * **(b)** If H = H_ℝ ⊗ ℂ is real, then Re(C′) = H_ℝ, and every maximal cone σ ⊄ H_ℝ whose
>   relative interior meets H_ℝ carries isolated contacts. Such a cone exists unless every
>   maximal cone of Trop(W) lies on one side of H_ℝ.

*Proof.* (a) Write H = {ℓ·z = 0} with ℓ = a + ib, a, b real and independent, so that
span σ = H ∩ ℝ⁴ = {a·x = b·x = 0}. If ζ ∈ C′ has Re ζ ∈ span σ, the real and imaginary parts of
ℓ·ζ = 0 give b·Im ζ = a·Im ζ = 0. So ζ ∈ span_ℂ σ.

(b) Clearly Re(C′) ⊆ H_ℝ.
* *Onto.* Suppose x ∈ H_ℝ ∖ 0 is not in Re(C′). Then every great circle S(P_ζ) lies in the
  2-sphere S(H_ℝ) and misses ±x̂, so it separates x̂ from −x̂ and represents a generator of
  H₁(S(H_ℝ) ∖ {±x̂}) ≅ ℤ. But it is the image of a Hopf fibre, which is torsion (Lemma T of
  `RI_DIM2.md`). So Re(C′) = H_ℝ.
* *Isolated.* Let σ ⊄ H_ℝ with relint σ ∩ H_ℝ ≠ ∅. The contacts at σ are the points of C′ over
  that ray. By the proof of Corollary W₄′ one is non-isolated only if C′ lies in a hyperplane
  H′ ⊇ span_ℂ σ, which differs from H, so that C′ ⊆ H ∩ H′ is a plane; or if it lies on a
  ruling ℂζ₁ ⊆ span_ℂ σ, and then the plane P_{ζ₁} lies in the line span σ ∩ H_ℝ. Both are
  impossible.
* *Existence.* Let φ be a linear form with kernel H_ℝ. If φ ≥ 0 on Trop(W), the barycentre
  identity (proof of Theorem C of `RI_DIM2.md`) gives Trop(W) ⊆ H_ℝ, so the rational span of
  Trop(W) is a proper subspace and W lies in a coset of a proper subtorus, against freeness. So
  φ takes both signs. If some maximal cone has rays where φ has opposite signs, its relative
  interior meets H_ℝ. Otherwise every maximal cone lies on one side. ∎

* So in Corollary W₆′ the first bullet reduces to two cases: rulings of C′ inside span_ℂ σ, at
  every σ concerned; or C′ in a real hyperplane H with every maximal cone of Trop(W) on one side
  of H_ℝ, which is the analogue of (T2) for the real-part regime.
* In the second case Re(C′) ⊆ H_ℝ exactly, so no higher-order term of C′ helps. A chart would
  have to use the lower-order terms of X, which push the points of X off the direction of H, as
  in the E⁺-type charts of §2c. *Since then:* the wall charts of Lemma W₈ below do this, with
  the boundary curve of W at a ray in H_ℝ, unless H_ℝ is rational and a value is omitted.

**Walls (Lemma W₈).** A ray contact that Lemma W₆ cannot push into a cone is still a contact on a
wall, in the sense of `FACE_KRONECKER.md` §2b, and Corollary FK1 there needs no Gallinaro
theorem. For a contact of corank one its conditions can be read off the contact.

> **Lemma W₈ (degenerate ray contacts are wall contacts) [P].** Let n = 4 and let W be schön.
> Let ζ₀ ∈ C′ be a smooth point of a component C′ of C, off the other components, at which C is
> reduced. Suppose ζ₀ is not a multiple of a real vector, Re ζ₀ ∈ −relint ρ₀ for a ray
> ρ₀ = ℝ₊v₀, and R(ζ₀) = ℝn₀. Then X × W has infinitely many exponential points
> y_K = Kζ₀ + O(1), unless
> * (i) every neighbour of v₀ lies in n₀^⊥; or
> * (ii) n₀ is a multiple of a primitive q ∈ ℤ⁴, and e^{−c′} is one of the finitely many values
>   that s^q omits on the boundary curve Γ_{ρ₀} = W̄ ∩ O_{ρ₀}. Here c′ := ℓc, with c the
>   next-order vector of `FACE_KRONECKER.md` §1 and ℓ the row with ℓL(ζ₀) = q.
>
> The contact may be degenerate in the sense of Corollary W₆′ (κ = 0, with or without a cubic
> term), and C′ may have real points.

*Proof.*
1. **Condition (b) of `FACE_KRONECKER.md` §1** holds for the ray τ = ρ₀, where m − r = 1.
   * ζ₀ is a smooth point of the scheme Z(Φ_top) by assumption.
   * Suppose Lv₀ = 0, that is, v₀ ∈ T := T_{ζ₀}C′. Euler puts ζ₀ = −av₀ + i Im ζ₀ in T, so
     Im ζ₀ ∈ T. It is not in ℝv₀, since ζ₀ is not a multiple of a real vector. So
     T = span_ℂ(v₀, Im ζ₀) is real, and dim R(ζ₀) = 2, against the hypothesis.
2. **The next-order data.** The covectors in the row space of L that kill v₀ form a line,
   since Lv₀ ≠ 0. It contains n₀, which kills v₀ by Euler (step 1 of Lemma W₄). So ℓL = n₀ for
   a unique row ℓ, and Λ = ℓLE_τ = n₀E_τ is real.
   * The punctures P of Γ_{ρ₀} have as valuation vectors v_P the images of the neighbours of v₀
     (`FACE_KRONECKER.md` §2b). So a_P = n₀(v_P), and some a_P ≠ 0 unless (i) holds.
3. **Corollary FK1.** As (v₀, E_τ) is a ℤ-basis and n₀(v₀) = 0, Λ is a complex multiple of an
   integer vector iff n₀ is a multiple of a rational covector. If it is not, FK1 gives the
   points. If n₀ = q up to scale, take ℓL = q. Then Λ = qE_τ is primitive, and FK1's exception
   is that γ^{qE_τ}, which is s^q on Γ_{ρ₀}, takes the value e^{−c′} at no non-critical point.
4. **Critical points are not exceptions.** For r = 1 the γ̃-equation of Theorem FK is scalar,
   once ŵ is eliminated by the inverse function theorem. Its zero at a critical point of h is
   isolated, since h is not constant (some a_P ≠ 0), so it persists by Rouché's theorem under the
   perturbations O(ε) + O(1/K) of steps 3–4 there, uniformly since δ is bounded. So only
   omitted values are exceptions, and a non-constant character omits finitely many. ∎

* **What it changes.** The degenerate ray contacts of Corollary W₆′ of corank one are bad only
  under (i) or (ii). Folds were good already by Lemma W₆(iv); now κ = 0 is good too, at any
  order of vanishing, unless the star of v₀ lies in the hyperplane R(ζ₀)^⊥ or R(ζ₀) is rational
  with an omitted value. Density at these points is that of face contacts (assembly table).
  *Since then:* (ii) is not an exception under (ν_W) (Theorem LS_W below).
* **Rulings.** Suppose every contact at a maximal cone σ lies on rulings ℂζ₁ ⊆ C′ ∩ span_ℂ σ,
  with ζ₁ not a multiple of a real vector, and C′ lies in no real hyperplane. Put
  P := span σ = Re(ℂζ₁).
  * Some ray v₀ ⊆ P of a maximal cone in P has a neighbouring cone σ′ ⊄ P. Otherwise the maximal
    cones in P would be closed under adjacency, and by connectivity Trop(W) ⊆ P, against
    freeness.
  * Re: ℂζ₁ → P is onto, so the ruling has a contact ζ on v₀.
  * If ζ is not degenerate in the sense of Corollary W₆′, Lemma W₆ gives contacts near ζ in
    −relint σ′ for some σ′ ⊄ P. In its cases (i)–(iii) every neighbour works. At a fold the
    image near Re ζ contains a piece of P, so ν ⊥ P by the convexity in Lemma F, and balancing
    at v₀ gives a σ′ ⊄ P with ⟨ν, u_{σ′}⟩ ≥ 0.
  * By the proof of Corollary W₄′ these contacts are isolated. They lie on no ruling in
    span_ℂ σ′: such a ruling through points arbitrarily near ζ would contain ζ, so it would be
    ℂζ₁ ⊆ P_ℂ ∩ span_ℂ σ′ = ℂv₀. And C′ lies in no hyperplane through span_ℂ σ′: a real one is
    excluded, and a non-real one would put these contacts on rulings, by Lemma W₇(a).
  * If ζ is degenerate of corank one, Lemma W₈ applies to it.
  * So a cone blocked by rulings is bad only if, at each such ray v₀, the ruling contact is
    singular, or has dim R = 2 with c real or zero, or has corank one, κ = 0, no cubic term and
    (i) or (ii) of Lemma W₈. The ruling case of Corollary W₆′ is part of its second bullet.
* **The real hyperplane case (Lemma W₇(b)).** Let C′ ⊆ H = H_ℝ ⊗ ℂ with every maximal cone on
  one side of H_ℝ = ker φ.
  * Some ray v₀ ⊆ H_ℝ has neighbours on both sides. Take a chain of rays, consecutive ones
    spanning a maximal cone, from a ray with φ > 0 to one with φ < 0. Each cone lies on one side,
    so a ray v₀ with φ(v₀) = 0 follows a ray with φ > 0. Balancing at v₀, paired with φ, gives
    a neighbour with φ < 0.
  * Re(C′) = H_ℝ, so v₀ carries contacts. φ ∈ R(ζ) on all of C′. At a contact ζ on v₀,
    dim R(ζ) = 2 means T_ζC′ = span_ℂ(v₀, Im ζ): the plane curve ℙ(C′) ⊆ ℙ(H) is tangent at [ζ]
    to the real line through [v₀] and [Im ζ]. If the contacts on v₀ form an arc, this fails on
    the arc away from finitely many points: otherwise every tangent line of ℙ(C′) would pass
    through [v₀], and C′ would be a plane.
  * At contacts with R(ζ) = ℝφ, Lemma W₈ applies with n₀ = φ, and (i) fails by the choice of
    v₀. So the case is bad only if H_ℝ = q^⊥ is rational and e^{−c′(ζ)} is omitted by s^q on
    Γ_{ρ₀} at these contacts.
  * c′ is a rational function on ℙ(C′), of degree 0: ℓ(ζ) is rational in ζ and scales inversely
    to c(ζ). If the contacts on v₀ form an arc, c′ takes infinitely many values there unless it
    is constant, while s^q omits finitely many. So then c′ is constant on C′: along the end of X
    over C′, q·y tends to the constant −c′.
  * So the real hyperplane case is bad only if H_ℝ is rational, with an omitted value as above
    at every ray of H_ℝ with neighbours on both sides. This is the configuration that Lemma Q
    produces for an omitted value of s^q, the real-part form of (T2); a log-scale chart at the
    coincidence curve, as in Theorem LS₂, is what it would need. *Since then:* Theorem LS_W
    below is that chart, at a corner over a cone in H_ℝ, under (ν_W).
  * (ii) is a real exception. For X ⊆ {y₃ − y₄ = −c₁} with e^{−c₁} = 1/B₂, s₃/s₄ = e^{−c₁} on
    X, a value that s₃/s₄ omits on W = C₁ × C₂ (C₂ = {s₄ = A₂ + B₂s₃}): X × W has no
    exponential points. That X is not free.
* **A real projected half-branch (Lemma E₂π(c)).** Its points on the ray are wall contacts.

> **Corollary W₈′ (a real projection is a wall) [P].** In the setting of Lemma E₂π, suppose
> j₀(ϵ) = ∞ and j₁(ϵ) < ∞ for a half-branch. Its points
> ζ(s) := 2πi(ξ₀ + t^m(p + κv_ρ) + φ(t)v_ρ + ψ(t)n), t = ϵ|s|^{1/m},
> have Re ζ(s) = −2πA′(s)v_ρ, with A′(s) = u^{j₁}a_ϵ(1 + O(u)) ≠ 0 (steps 4–5 of Lemma E₂π
> with Y = 0). Then X × W has infinitely many exponential points, at the wall contacts ±ζ(s) of
> Lemma W₈ for suitable small s, unless C′ lies in the real hyperplane H_ρ ⊗ ℂ and either every
> neighbour of ρ lies in H_ρ, or H_ρ = q^⊥ is rational, c′ is constant on C′ and e^{−c′} is
> omitted by s^q on Γ_ρ. (*Since then:* in the last case Theorem LS_W gives the points under
> (ν_W).)

*Proof.*
1. **Contacts.** Replacing ζ(s) by −ζ(s) if a_ϵ < 0, the ζ(s) are contacts on ρ. They are not
   multiples of real vectors: such a multiple with real part on ℝv_ρ lies in ℂv_ρ, while ζ(s)
   tends to the direction of ξ₀ ∉ ℝv_ρ. For small s ≠ 0 they are smooth points of C′, off the
   other components, with C reduced there, since those loci are finitely many rulings.
2. **R(ζ(s)).** π_ρ(ζ(s)) = 2πiy(s), with y(s) on the real arc of the real cone D := π_ρ(C′)
   (Lemma E₂π(c)), and smooth on D for small s ≠ 0. Since D is a real cone,
   T_{ζ(s)}C′ ⊆ π_ρ^{−1}(T_{y(s)}D) = H_s ⊗ ℂ with H_s := π_ρ^{−1}(T_{y(s)}D_ℝ) real. So the
   form φ_s with kernel H_s lies in R(ζ(s)).
   * dim R(ζ(s)) = 2 would give v_ρ ∈ T_{ζ(s)}C′, as in step 1 of Lemma W₈. But T_{ζ(s)}C′ tends
     to T_B (step 4 of Lemma E₂κ), and v_ρ ∉ T_B. So R(ζ(s)) = ℝφ_s.
3. **(i) of Lemma W₈.** H_s tends to H_ρ as s → 0. If a neighbour of ρ lies outside H_ρ, (i)
   fails for small s. If (i) holds for all small s, every neighbour lies in
   ⋂_s H_s = π_ρ^{−1}(⋂_s T_{y(s)}D_ℝ). If ℙ(D) is not a line, its tangent lines along an arc do
   not all pass through one point, so this intersection is ℝv_ρ, which contains no neighbour.
   If ℙ(D) is a line, D is a real plane and C′ ⊆ π_ρ^{−1}(D) = H_ρ ⊗ ℂ.
4. **(ii) of Lemma W₈.** If ℙ(D) is not a line, s ↦ [φ_s] is real-analytic and not constant,
   so φ_s is a multiple of a rational covector for at most countably many s. If it is a line,
   φ_s = φ defines H_ρ. If φ = q is rational, c′(ζ(s)) is a rational function of degree 0 on
   ℙ(C′) evaluated along an arc (as in the real hyperplane case above), so it takes infinitely
   many values unless it is constant, while s^q omits finitely many on Γ_ρ.
5. So for some small s, Lemma W₈ applies at ±ζ(s), unless C′ ⊆ H_ρ ⊗ ℂ with one of the two
   exceptions. ∎

* **What is left of Lemma E₂π.** At the cones at ρ, only: a flat star with j₀(ϵ) < ∞; or C′ in the
  real hyperplane H_ρ ⊗ ℂ (then every projected half-branch is real), with a flat star or with
  H_ρ rational, c′ constant, an omitted value and (ν_W) failing (Theorem LS_W).
  * In the setting of Lemma E₂ρ(c) the star at ρ₀ is not flat. So **(P) shrinks further**: a
    real point with R = ℝr at which r vanishes on a ray is bad only if every zero ray with
    neighbours on both sides of r^⊥ lies on ℝξ₀, or C′ lies in r^⊥ ⊗ ℂ with r = q rational,
    q·y tending to a constant −c′ along the end of X over C′, and e^{−c′} omitted by s^q on Γ_ρ
    at each such ray.
  * The case C′ ⊆ q^⊥ ⊗ ℂ is the rational hyperplane case of type (N) again, now at a component
    with real points: the real-part form of an omitted rank-one rational coincidence.
* `num/e2piwall_check.py` (§5) checks Corollary W₈′ in case D of `num/e2pi_check.py`, the control
  where the contacts at the cones at e₁ stay on the ray: the wall chart at those ray contacts
  gives exponential points.
**The omitted value (Theorem LS_W).** Lemma W₈(ii) is the wall case of the rank-one rational
residue of Corollary FK1: χ := s^q omits the coincidence value on the boundary curve. Its proof
of existence fails there, but not the exponential points. As in Theorem LS for curves
(`CHART_COMPLETENESS.md`), an omitted value of χ on the curve Γ := Γ_{ρ₀} is its value at a
puncture, which is a corner of W̄ over a cone in q^⊥, and the points run into that corner at the
log scale.

> **Theorem LS_W (the log-scale chart at a wall corner) [P].** Let n = 4 and let W be schön. Let
> ζ₀ be a ray contact on ρ₀ = ℝ₊v₀ as in Lemma W₈, with R(ζ₀) = ℝq, q ∈ ℤ⁴ primitive. Let ℓ be
> the row with ℓL = q, c′ := ℓc, w* := e^{−c′}, and suppose χ is not constant on Γ and omits
> w* there.
> * **(LSW1)** w* is the value of χ at a puncture P of Γ, over a maximal cone
>   σ = cone(v₀, v₁) ⊆ q^⊥, taken unimodular (step 1). Near P, W̄ is the graph
>   s = u₀^{v₀}u₁^{v₁}τ^E, τ = G(u₀, u₁), with E completing (v₀, v₁) to a ℤ-basis and
>   Γ = {u₀ = 0}; and χ = τ^{qE} = w*(1 + βu₁^k + O(u₁^{k+1}) + O(u₀)), with β ≠ 0 and k ≥ 1.
> * Let A ∈ GL₂(ℂ) make the rows of AL equal to q and L′. Then L′v₀ ≠ 0. Put
>   e := v₁ − (L′v₁/L′v₀)v₀, and for δ ∈ ℝ² put
>   η₀(δ) := E(log τ(P) + 2πiδ) − (L′E(log τ(P) + 2πiδ) + c″)v₀/L′v₀,
>   with c″ the second row of Ac. Write ζ₀ = v₀ω₀ + 2πi(θ₁v₁ + Eθ_E) (θ₁, θ_E real), fix
>   n* ∈ ℤ with log w* + 2πin* + c′ = 0, and call δ *admissible* if it is a limit of κ − Kθ_E
>   with κ ∈ ℤ², qE·κ = n* and K → ∞.
> * **(ν_W)** For some admissible δ, ν_δ(z) := ℓN(ze + η₀(δ)) is not the zero polynomial, with N
>   the next-order term of §3 at ζ₀.
>
> Then X × W has infinitely many exponential points y_K = Kζ₀ + O(log K), with e^{y_K} → P and
> log|u₁| = −(1/k)log K + O(log log K). No Kronecker condition and no Gallinaro theorem are
> used.

*Proof.*
1. **(LSW1).** Γ is a smooth affine curve (W schön), and χ|_Γ is a non-constant regular
   function. On the smooth completion it takes every value, so the omitted w* ∈ ℂ^× is its value
   at a puncture P. Its order there is q·v₁, where v₁ spans the image of the cone σ of P
   (`FACE_KRONECKER.md` §2b); the value is finite and non-zero, so q·v₁ = 0. After a unimodular
   refinement of σ, which keeps it in q^⊥, W̄ is smooth at the corner point and has the graph
   form stated. χ = τ^{qE} because q kills v₀ and v₁, and β ≠ 0 for some k because χ|_Γ is not
   constant.
2. **The chart family.** Near P, the points of log W are
   y = v₀w₀ + v₁w₁ + E(log G(e^{w₀}, e^{w₁}) + 2πiκ), κ ∈ ℤ². Put w₀ = Kω₀ + ŵ₀,
   w₁ = 2πiKθ₁ + ŵ₁ and κ = Kθ_E + δ. Then y = Kζ₀ + η with η = v₀ŵ₀ + v₁ŵ₁ + E(log G + 2πiδ),
   and u₀ = e^{w₀} = O(e^{−cK}) since Re ω₀ < 0.
3. **The two rows.** As in §3, K^{−(d_j−1)}(Φ_j(y) − x_j) = L_jη + c_j + K^{−1}N_j(η) +
   O(|η|³/K²).
   * *The q-row.* By Euler q·ζ₀ = 0, so q·η = q·y = log χ + 2πi qE·κ. qE is primitive, and
     qE·θ_E = 0 (Euler again, with q·v₁ = 0), so κ with qE·κ = n* exist with δ bounded. Then the
     q-row reads log(1 + βu₁^k + O(u₁^{k+1}) + O(u₀)) + K^{−1}ℓN(η) + O(|η|³/K²) = 0.
   * *The L′-row.* L′v₀ ≠ 0, since Lv₀ ≠ 0 by (b) and q·v₀ = 0. So the row
     L′η + c″ + O(|η|²/K) = 0 determines ŵ₀ by the implicit function theorem, and then
     η = ŵ₁e + η₀(δ) + O(|u₁|) + O(u₀) + O(|η|²/K). (Le = 0, so e ∈ T_{ζ₀}C′ ∩ span_ℂ σ.)
4. **The log-scale balance.** Write w₁ = log u₁ + 2πim with m := nint(Kθ₁), so that
   ŵ₁ = log u₁ + O(1). The q-row becomes
   βu₁^k(1 + O(u₁)) + K^{−1}ν_δ(log u₁ + 2πi(m − Kθ₁)) + O(log³K/K²) = 0.
   * This is the equation of step 4 of Theorem LS, with this ν_δ: a non-zero polynomial of
     degree D ≤ 2, by (ν_W), for δ near an admissible δ₁ (step 5 there).
   * Step 6 there (Rouché on the circles |u₁ − u₁⁰| = ϱ|u₁⁰| around the k-th roots u₁⁰ of
     −ν_δ(−(log K)/k)/(βK)) gives a zero u₁ with |u₁|^k ≍ (log K)^D/K.
   * The L′-row was solved for ŵ₀ uniformly on these circles, so the two steps combine into a
     two-variable Rouché argument, as in step 2 of Theorem LS₂.
5. **Conclusion.** y_K = Kζ₀ + η_K with |η_K| = O(log K) is an exponential point; u₀, u₁ → 0, so
   e^{y_K} → P. Distinct K give distinct points. ∎

* **What it changes.** Under (ν_W), exception (ii) of Lemma W₈ is gone: a corank-one ray contact
  is bad only if every neighbour of v₀ lies in R(ζ₀)^⊥, or R(ζ₀) is rational, χ omits w* on Γ,
  and (ν_W) fails. In Corollary FK1 for n = 4 the rank-one rational case with an omitted value is
  settled under (ν_W).
* **(ν_W).** A = ½ℓ∇²F(ζ₀)(e, e) = −½q·II(e, e), the leading coefficient of ν_δ, is non-zero
  unless q annihilates the second fundamental form of C′ at ζ₀ in the direction e. In the
  rational hyperplane case C′ ⊆ q^⊥ ⊗ ℂ it vanishes, and the lower coefficients must do it: in
  the check below ν_δ ≡ −1/ℓ₁(ζ₀). If (ν_W) fails, the balance moves to the next order, as in
  Theorem LS′ for curves; that is not written out.
* **The rational hyperplane case** of Lemma W₇(b) and Corollary W₈′ is therefore bad only if, at
  every contact on every ray of q^⊥ with neighbours on both sides, R(ζ) = ℝq and (ν_W) fails,
  or the contact is degenerate (singular, or dim R(ζ) = 2).
* `num/lsw_check.py` (§5) checks Theorem LS_W on X = {(y₃ − y₄ + c₀)ℓ₁(y) = 1, Q(y) + λ·y + c₂ = 0}
  with e^{c₀} = B₂, where W = C₁ × C₂ omits the coincidence value 1/B₂ on the boundary curve of
  e₁ and every cone lies on one side of q^⊥ = {x₃ = x₄}.

> **Theorem LS_W⁺ (all orders, X free) [P].** In the setting of Theorem LS_W drop (ν_W), and
> suppose X is free and ζ₀ ∉ span_ℂ σ, for the cone σ = cone(v₀, v₁) of the corner. Then X × W
> has infinitely many exponential points y_K = Kζ₀ + O(log K), with e^{y_K} → P and
> |u₁| = K^{−a*}(log K)^{O(1)} for a rational a* > 0.

*Proof.*
1. **The reduced row.** Solve the L′-row for ŵ₀ by the implicit function theorem, keeping all
   terms in u₁ and 1/K (u₀ = O(e^{−cK})). The solution is holomorphic in (u₁, 1/K), and
   polynomial in ŵ₁ at each order in 1/K, as in step 1 of Proposition UD in case (α).
   Substituting it into the q-row gives
     R = Σ_{m,j ≥ 0} c_{m,j}(ŵ₁; δ)u₁^mK^{−j} + O(u₀).
   * Its K⁰-part is log(χ/w*) on the solution, βu₁^k(1 + O(u₁)). So c_{m,0} = 0 for m < k, and
     c_{k,0} = β ≠ 0.
   * The terms with m = 0 are the K^{−j}-coefficients of the q-row on the chart family with its
     u-terms deleted. For j = 1 this is ν_δ.
2. **Not every order vanishes (as in Lemma NC).** Suppose c_{0,j}(·; δ) ≡ 0 for every j ≥ 1 and
   every admissible δ.
   * Write ζ₀ = v₀ω₀ + 2πi(θ₁v₁ + Eθ_E). Then ζ₀ ∉ span_ℂ σ means θ_E ≠ 0. qE is integral and
     primitive, and qE·θ_E = 0, so θ_E = td with d primitive in ker qE and t ≠ 0. As K runs over
     large reals, κ − Kθ_E, with κ on the line qE·κ = n*, takes every value on the real line
     ℓ_* := {δ : qE·δ = n*}. So every δ ∈ ℓ_* is admissible.
   * The identities are analytic in δ, so they hold on ℓ_* ⊗ ℂ, and for complex K, as in step 1
     of Lemma NC. So the family
       y_del(K, ŵ₁, δ) := Kζ₀ + v₀ŵ₀ + v₁ŵ₁ + E(log τ(P) + 2πiδ),
     with ŵ₀ from step 1 at u = 0, satisfies both rows. It lies in X.
   * On it q·y = qE(log τ(P) + 2πiδ) = log w* + 2πin* = −c′, since q kills ζ₀, v₀ and v₁.
   * Modulo v₀, its derivatives in ŵ₁ and in δ along d are v₁ and 2πiEd, which are independent.
     So the family has dimension 2, and X ⊆ {q·y = −c′}. X is not free, a contradiction.
3. **The balance.** So some c_{0,j}(·; δ₁) ≢ 0 at an admissible δ₁, and
   a* := min{j/(k − m) : c_{m,j}(·; δ₁) ≢ 0, j ≥ 1, m < k} is finite.
   * Steps 2–3 of Proposition UD at a coincidence curve, case (α), with ŵ₁ = log u₁ + O(1) in
     place of L, give a zero u₁ with |u₁| = K^{−a*}(log K)^{O(1)}, for δ = δ₁. Here δ₁ is reached
     exactly along K_j := (j − τ₁)/t, if δ₁ = κ₀ + τ₁d.
   * The L′-row was solved uniformly in u₁, so the two steps combine into a two-variable Rouché
     argument, as in step 4 of Theorem LS_W. ∎

* **What it changes.** For free X, (ν_W) is not an obstruction at a contact off the rulings of C′
  in span_ℂ σ. Where the contacts on the ray form an arc, all but finitely many of them are off
  those rulings.
* No numerical check was made for Theorem LS_W⁺. Its steps are those of Proposition UD and
  Lemma NC, with the q-row of Theorem LS_W.

* **Non-schön W.** Lemma W₈ and Theorem LS_W use only the local form of W near the boundary
  curve and at its punctures. On an snc compactification W̃ (Lemma NS of `END_ROUCHE_GENERAL.md`
  §3(c)) a boundary curve E_i has, near each of its points, the form s = u^{v_i}h with h a unit,
  and at a crossing E_i ∩ E_j the form u_i^{v_i}u_j^{v_j}h, which is (a) of
  `FACE_KRONECKER.md` §1 and the corner of (LSW1). The map E_i° → (ℂ^×)⁴/T_{v_i}, γ := [s/u^{v_i}],
  is well defined, and its tropicalization is the star of v_i, balanced. So both results hold at
  the resolution rays of Lemma NS, with W̃ for W̄. The lower cones of a log resolution are then
  part of the degenerate ray contacts below, at components with or without real points.
* **What is left of type (N)** (components without real points, generically reduced). By
  Corollary W₆′, Lemma W₇ and the remarks above:
  * C′ in a rational real hyperplane q^⊥ ⊗ ℂ, every maximal cone on one side of q^⊥, and the
    omitted values of the last remark at every ray of q^⊥ with neighbours on both sides, with
    (ν_W) failing at all their contacts (Theorem LS_W);
  * or every contact on the rays of Trop(W) (or of a resolution), including the ruling contacts
    of blocked cones, is singular, or has dim R = 2 with c real or zero, or has corank one,
    κ = 0, no cubic term and (i) of Lemma W₈, or (ii) with (ν_W) failing; and, without blocked
    cones, one touching is not removable.
  * *Since then (Theorem H, §2i):* the second bullet is no obstruction, and the first is the real
    hyperplane case of Corollary H′. By Lemma RH the contacts on such a ray form an arc unless
    C′ is exceptional for it, so the conditional "if the contacts on v₀ form an arc" above holds
    off those cases.
* `num/w8_check.py` (§5) checks Lemma W₈ on X = {y₃ + √2y₄ + c₁ = 0, Q(y) + λ·y + c₂ = 0}, with
  C = C′ a quadric cone in the irrational real hyperplane H and W = C₁ × C₂, whose nine cones
  each lie on one side of H_ℝ. So no cone carries an E_m contact at all, and the wall chart at e₁
  gives the exponential points.

* *Correction.* The first version of this section derived Corollary W₆′ from Proposition W₆
  alone, and asked for a degenerate point over one touching ray only. Lemma W₆(iv), with
  balancing, gives the stronger form above: every contact on the rays is degenerate.
* **Compared with Corollary W₄′.** No longer obstructions: folds over a ray in any position,
  including stars tangent to the fold (their cones lie in the closed half-space of (iv)); cusps;
  real tangent planes with c not real; and contacts forced onto lower cones of a log resolution.
* **Compared with Theorem C of `RI_DIM2.md`.** Theorem C reaches the conclusion when the
  complement of Re(C′) is locally convex at every boundary point, its condition (LC). Here
  local information is needed only at the finitely many touching rays.
* **Size of what is left.** Over a given ray, C′ has finitely many contacts in general, and each
  degenerate kind adds at least two equations at all of them.
* `num/w6_check.py` (§5) checks Lemma W₆(iii) and (iv), with the real-c case as a further
  example.

### 2i. The contact set carries a cycle (Lemma H, Theorem H, n = 4)

Proposition W₆ pushed the tropical cycle off Re(C′) at touchings that are removable. A finer
form of the same torsion argument needs no removability. It works in the circle bundle Ŝ
rather than in S³. Removing from Ŝ the set A of points that map into Trop(W) keeps the fibre class
torsion, unless A carries a 1-cycle. Real points of C′ enter as boundary loops of a punctured
base, and these loops are null when the real points have lifts off Trop(W). At a real component
conjugation reverses the great circles, and when the real locus does not divide the
normalisation that alone is a contradiction. With the local lemmas above this leaves, for n = 4,
only components in a real hyperplane, components whose real points meet Trop(W) in a way listed
below, and real components with a dividing real locus.

**Notation.** C′ ⊆ ℂ⁴ is an irreducible complex cone of dimension 2, ν: Ẑ → ℙ(C′) the
normalisation, δ₁ := deg ℙ(C′), and Ŝ → Ẑ the unit circle bundle of ν*𝒪(−1), with fibres S_z and
fibre class f, as in `RI_DIM2.md` §2.
* Ẑ_ℝ := ν⁻¹(ℙ(C′) ∩ ℝℙ³). If C′ is not real it is finite. If C′ is real it is the union of the
  circles fixed by conjugation and finitely many points over isolated real points.
* So Ẑ ∖ Ẑ_ℝ is connected if C′ is not real. If C′ is real, it is connected unless the circles
  divide Ẑ into two halves Ẑ⁺, Ẑ⁻ exchanged by conjugation; call C′ *dividing* then.
* F̂(ζ̂) := Re ζ̂/|Re ζ̂| is defined wherever Re ζ̂ ≠ 0, in particular on Ŝ*, the complement of the
  fibres over Ẑ_ℝ. It maps S_z homeomorphically onto S(P_z), with P_z := Re ν(z).
* F ⊆ ℝ⁴ is a balanced 2-fan with positive weights, connected through codimension one,
  Γ := F ∩ S³, and A := F̂⁻¹(Γ) ∩ Ŝ*: the contacts at non-real points, up to positive scaling.
* **(S)** Each connected component Y of Ẑ_ℝ carries a *real lift off F*: a nowhere-zero section
  ξ_Y of ν*𝒪(−1) over Y, real at every point, with ξ_Y ∉ F.
  * At a point over the real direction ξ this says ξ ∉ F or −ξ ∉ F.
  * A circle Y has a real nowhere-zero section only if the real tautological bundle over it is
    trivial, that is, if its image in ℝℙ³ lifts to a closed curve in S³: an *even* real branch.
    Then (S) asks that one of the two lifts miss F.

> **Lemma H (Hopf torsion relative to the contacts) [P].** Suppose that Ẑ ∖ Ẑ_ℝ is connected,
> (S) holds, and A is compact, with
> A = S_{z₁} ⊔ ⋯ ⊔ S_{z_m} ⊔ A₁ a disjoint union of m ≥ 0 fibres and a compact set with
> Ȟ¹(A₁; ℝ) = 0. Suppose some fibre S_{z₀} misses A. Then m ≥ 1, and for some k the map F̂ has
> non-zero local degree at every point of S_{z_k}. So it maps each neighbourhood of a point
> x ∈ S_{z_k} onto a neighbourhood of F̂(x).

*Proof.*
1. **Linking.** P := P_{z₀} meets F only in 0, since S(P) = F̂(S_{z₀}) misses Γ. So
   deg_P(F) > 0 by step 3 of Proposition W₆, and lk(S(P), c_P) = ±deg_P(F) ≠ 0 by Lemma L of
   `RI_DIM2.md`.
2. **The punctured base.** Take disjoint closed neighbourhoods Y′ ⊇ Y of the components of Ẑ_ℝ
   (discs and thin annuli), and closed discs B_k ∋ z_k, all missing z₀ and the projection of A₁.
   * Take the B_k so small that the fibres over B_k ∖ {z_k} miss A. This is possible since
     A ∖ S_{z_k} is compact and disjoint from S_{z_k}.
   * Extend ξ_Y to a nowhere-zero section ζ_Y over Y′, with Y′ so thin that F̂(ζ̂_Y(Y′)) misses Γ.
     This is possible since F̂(ζ̂_Y) = ξ̂_Y ∉ Γ on Y, and F̂ is continuous there.
   * Let ζ_k be a nowhere-zero holomorphic section over B_k.
3. **Torsion with boundary.** Let Ẑ° be Ẑ minus the interiors of the Y′ and B_k, and Ŝ° the
   bundle over it. Ẑ° is connected, since Ẑ ∖ Ẑ_ℝ is, so all fibres over it have the class f.
   * A nowhere-zero section σ over Ẑ° equals g_Yζ_Y on ∂Y′ and g_kζ_k on ∂B_k. The winding numbers
     of the g's, along the boundaries of the Y′ and B_k, add up to deg ν*𝒪(−1) = −δ₁.
   * σ̂(∂Ẑ°) bounds σ̂(Ẑ°). So in H₁(Ŝ°; ℤ):
     δ₁f = Σ_Y [ζ̂_Y(∂Y′)] + Σ_k [ζ̂_k(∂B_k)].
   * Without real points and with m = 0 this is Lemma T of `RI_DIM2.md`.
4. **Duality.** A ∩ Ŝ° = A₁ lies in the interior M of Ŝ°. By excision and Alexander–Poincaré
   duality, H₂(Ŝ°, Ŝ° ∖ A₁; ℝ) ≅ H₂(M, M ∖ A₁; ℝ) ≅ Ȟ¹(A₁; ℝ) = 0. So
   H₁(Ŝ° ∖ A₁; ℝ) → H₁(Ŝ°; ℝ) is injective. The loops of step 3 and S_{z₀} lie in Ŝ° ∖ A₁, so
   the relation holds in H₁(Ŝ° ∖ A₁; ℝ).
5. **Pushing forward.** F̂ maps Ŝ° ∖ A₁ into S³ ∖ Γ.
   * F̂ζ̂_Y(∂Y′) bounds F̂ζ̂_Y(Y′) in S³ ∖ Γ.
   * Pairing with c_P gives ±δ₁ deg_P(F) = Σ_k lk(F̂ζ̂_k(∂B_k), c_P). So m ≥ 1, and some term
     is non-zero.
6. **Local degree.** Fix such a k, write ν(z_k) = ℂζ₁ and P_k := Re ℂζ₁, so that
   S(P_k) = F̂(S_{z_k}) ⊆ Γ.
   * For φ ∈ ℝ and z ∈ B_k let N_φ(z) be the class of Re(e^{iφ}ζ_k(z)) in ℝ⁴/P_k. It vanishes at
     z_k and nowhere else on B_k: otherwise F̂(e^{iφ}ζ̂_k(z)) ∈ S(P_k) ⊆ Γ, a point of A over
     B_k ∖ {z_k}. So I := deg_{z_k} N_φ is defined and does not depend on φ.
   * Choose φ with y := F̂(e^{iφ}ζ̂_k(z_k)) in the relative interior of an edge e of Γ. Near y,
     Γ is an arc of e, and ℝ⁴/P_k is its normal plane. So the k-th term is ±I times the
     coefficient of e in c_P, and I ≠ 0.
   * At x := e^{iφ}ζ̂_k(z_k), in the coordinates (z, θ) ↦ e^{i(φ+θ)}ζ̂_k(z), F̂ has the form
     (a, N̂): a is the angle along S(P_k), with ∂_θ a ≠ 0 at (z_k, 0), and N̂ = 0 only on z = z_k.
     Replacing a(z, θ) by a(z_k, θ) keeps the preimage of F̂(x) isolated along the homotopy. So
     the local degree of F̂ at x is ±I ≠ 0. This holds for every φ, at every point of S_{z_k}. ∎

> **Corollary H₀ (weak RI at components with real points, n = 4) [P].** If C′ is not real and
> satisfies (S), or C′ is real and not dividing, then Re(C′) meets F ∖ 0 at a point of C′ that is
> not a multiple of a real vector.

*Proof.* Otherwise A = ∅. If C′ is not real, Lemma H with m = 0 is a contradiction. If C′ is real,
so is the argument of Corollary H₃ below, which uses only that π(A) is finite. ∎

* This is the case n = 4, e = 2 of the question left open after Corollary W′ (ROADMAP §4.4).
  There the maximum principle fails at the real points. Here they contribute boundary loops,
  which are null when the real lifts avoid F.
* (S) cannot be dropped. For C′ = span_ℂ(e₁, e₂ + ie₃) and F = span(e₁, e₄),
  Re(C′) = span(e₁, e₂, e₃) meets F only in ℝe₁, the real points of C′.

> **Theorem H (n = 4) [P].** Let n = 4 and W free. Use the fan structure of Trop(W), refined by
> the resolution rays of Lemma NS if W is not schön. Let C′ be a component of C along which C is
> generically reduced, not real, and suppose C′ satisfies (S) for F := −Trop(W), equivalently
> for Trop(W) (−ξ_Y is also a real lift). Then X × W has infinitely many exponential points, by
> Theorem E_m at an isolated contact in the relative interior of a maximal cone or by Lemma W₈ at
> a ray contact, unless C′ lies in a real hyperplane H ⊗ ℂ. Corollary H′ treats that case.

*Proof.* Suppose C′ lies in no real hyperplane and neither theorem applies. Call a ruling of C′
*special* if it is singular on C′, lies on another component of C, or C is not reduced along it.
There are finitely many.
1. **Contacts in a maximal cone.** Let ζ be a contact off the special rulings, with
   −Re ζ ∈ relint σ for a maximal cone σ.
   * By the proof of Corollary W₄′ it is an isolated root, and Theorem E_m applies (σ has regular
     ends, Lemma NS), unless ζ lies on a ruling in span_ℂ σ or C′ lies in a hyperplane through
     span_ℂ σ.
   * That hyperplane is not real. So Lemma W₇(a), whose proof does not use the absence of real
     points, puts ζ on a ruling in span_ℂ σ again.
   * C′ is not the real plane span_ℂ σ. So every contact in the relative interior of a maximal
     cone lies on one of finitely many non-real rulings ℓ: the special ones and those in some
     span_ℂ σ.
2. **Contacts on a ray.** Let ρ = ℝ₊v₀ be a ray, p := −v₀/|v₀| and A_p := F̂⁻¹(p) ∩ Ŝ*. It is in
   bijection with the non-real ζ ∈ C′ with Re ζ = −v₀. Suppose A_p is infinite. It is
   semialgebraic, so it contains an arc γ(s) = −v₀ + iη(s).
   * Let π: ℂ⁴ → ℂ⁴/ℂv₀. Then π(γ(s)) = iπ(η(s)), and [π(η(s))] is not constant. Otherwise γ lies
     in C′ ∩ span_ℂ(v₀, η(0)), which is finitely many rulings, each meeting −v₀ + iℝ⁴ at most
     once. So ℙ(D), with D := π(C′), has infinitely many real points, and D is a real cone.
   * For all but finitely many s, γ(s) is off the special rulings and y(s) := π(η(s)) is a smooth
     point of D. Then T_{γ(s)}C′ ⊆ H_s ⊗ ℂ, with H_s := π⁻¹(T_{y(s)}D_ℝ) real.
   * dim R(γ(s)) = 2 means that T_{γ(s)}C′ is real, so that it contains Re γ(s) = −v₀. On an arc
     this puts v₀ in every tangent plane of C′, by analytic continuation. Then C′ would be a
     plane through v₀, which lies in a real hyperplane. So R(γ(s)) = ℝφ_s, with φ_s the conormal
     of H_s, for all but finitely many s.
   * If ℙ(D) is not a line, (i) and (ii) of Lemma W₈ fail at γ(s) for all but countably many s,
     by steps 3–4 of Corollary W₈′, and Lemma W₈ applies. If ℙ(D) is a line, C′ ⊆ π⁻¹(D) lies in
     a real hyperplane.

   So every A_p is finite.
3. **The contact set.** By steps 1–2, A is the union of the finite sets A_p, over the vertices p
   of Γ, and of the sets A ∩ S_ℓ, over the rulings ℓ of step 1. Each A ∩ S_ℓ is a finite union of
   closed arcs and points of the fibre S_ℓ.
   * So A is compact, its projection to Ẑ is finite, and A is a finite graph whose edges are arcs
     of fibres.
   * A cycle of this graph stays in one fibre, since each edge lies in one fibre and consecutive
     edges share an endpoint. So it is a whole fibre contained in A.
   * Let S_{z₁}, …, S_{z_m} be the fibres contained in A. Then A₁ := A ∖ ⋃_k S_{z_k} is closed, a
     finite graph without cycles, so Ȟ¹(A₁; ℝ) = 0. And some fibre misses A.
4. **Lemma H** gives k with F̂ locally onto along S_{z_k}. Put P_k := P_{z_k}.
   * S(P_k) ⊆ Γ. So the plane P_k = −P_k lies in Trop(W), as a union of maximal cones.
   * W is free, so Trop(W) ⊄ P_k. By connectivity through codimension one, some ray v₀ ⊆ P_k
     lies on a maximal cone σ′ ⊄ P_k, and relint σ′ ∩ P_k = ∅.
   * At the point x₀ ∈ S_{z_k} over −v₀/|v₀|, F̂ maps each neighbourhood of x₀ onto a
     neighbourhood of −v₀/|v₀|, which contains points of −relint σ′. Their preimages near x₀ lie
     in A but not in S_{z_k}, since F̂(S_{z_k}) = S(P_k).
   * So A ∖ S_{z_k} accumulates at S_{z_k}, against step 3. ∎

> **Lemma RH (rays in a real hyperplane) [P].** Let C′ ⊆ H ⊗ ℂ be an irreducible cone of
> dimension 2, with H ⊆ ℝ⁴ a real hyperplane and C′ not a real plane, and let v ∈ H ∖ 0. Call v
> *exceptional* for C′ if C′ is a plane through v, or C′ is real and every real line of
> ℙ(H ⊗ ℂ) through [v] meets ℙ(C′) only in real points. If v is not exceptional, the non-real
> ζ ∈ C′ with Re ζ ∈ ℝ₊v contain an arc, over infinitely many points of Ẑ, and so do those with
> Re ζ ∈ ℝ₊(−v).
> * If C′ is not real, at most one line ℝv is exceptional, and none if C′ has no real points.
> * If C′ is real and some v is exceptional, C′ is dividing.

*Proof.*
1. **The projection.** π_v: H ⊗ ℂ → (H/ℝv) ⊗ ℂ is real. The map f := [π_v ∘ ν]: Ẑ → ℙ¹ extends
   holomorphically over the points over [v], since Ẑ is a smooth curve. It is constant only if
   ℙ(C′) is a line through [v], so not for v as in the statement, nor for real C′ (not a real
   plane). Then f is open and onto, and Σ := f⁻¹(ℝℙ¹) is,
   near each of its points, a union of e ≥ 1 arcs through it (f = w^e in local coordinates).
2. **Contacts.** Let z ∈ Σ ∖ Ẑ_ℝ, so ν(z) ≠ [v], and take ζ over ν(z). After a complex rescaling,
   π_v(ζ) ∈ i(H/ℝv), so ζ = iũ + cv with ũ ∈ H and c ∈ ℂ. Re c = 0 would put ζ in iH and z in
   Ẑ_ℝ. So Re ζ = (Re c)v ≠ 0, and ±ζ are non-real contacts over ±v.
3. **Infinitely many.** If C′ is not real, Ẑ_ℝ is finite, so Σ ∖ Ẑ_ℝ contains an arc. If C′ is
   real and v is not exceptional, Σ ∖ Ẑ_ℝ is not empty, and it is open in Σ, as Ẑ_ℝ is closed. So
   it contains an arc by step 1.
4. **The bullets.** A non-real plane P meets P̄ in a conjugation-invariant proper subspace, 0 or a
   real line ℂv; a component without real points contains no real line. If C′ is real, f maps the
   circles Ẑ(ℝ) fixed by conjugation into ℝℙ¹. If v is exceptional, Σ ⊆ Ẑ_ℝ, so Ẑ ∖ Ẑ_ℝ lies in
   f⁻¹(upper half-plane) ⊔ f⁻¹(lower half-plane). Both meet it, as Ẑ_ℝ ∖ Ẑ(ℝ) is finite. So
   Ẑ ∖ Ẑ_ℝ is not connected. ∎

* For [v] off ℙ(C′), a real exceptional v is a direction in which the form of ℙ(C′) is
  hyperbolic, as in Lemma R of `KRONECKER.md`. The light cone y₁² + y₂² − y₃² has the timelike and
  the lightlike v as exceptional directions, and no others. A real non-dividing C′ has none.
* `num/rh_check.py` (§5) checks Lemma RH on 22 pairs (C′, v).

> **Corollary H′ (the real hyperplane case) [P].** Let n = 4 and W free. Let C′ ⊆ H ⊗ ℂ, with H
> a real hyperplane, be a component of C along which C is generically reduced, and not a real
> plane. Call v ∈ Trop(W) ∩ H ∖ 0 *relevant* if it spans a ray with a neighbour off H, or lies in
> the relative interior of a maximal cone crossing H. Suppose some relevant v is not exceptional
> for C′ (Lemma RH), and X is free or no maximal cone of Trop(W) lies in H. Then X × W has
> infinitely many exponential points, by Theorem E_m, Lemma W₈ or Theorem LS_W⁺.
> * Relevant directions exist. If no maximal cone lies in H, every v ∈ Trop(W) ∩ H ∖ 0 is
>   relevant.
> * Neither (S) nor any condition on the real points of C′ is used.

*Proof.* F̂ maps Ŝ* into S(H). So the contacts lie over the rays of H, over the points where
maximal cones cross H, and over the cones inside H.
* **Crossing cones.** A non-real contact at a maximal cone σ crossing H is isolated. A ruling in
  span_ℂ σ would have its real span in Re(C′) ∩ span σ, a line. A real hyperplane H′ through
  span_ℂ σ would make C′ the real plane H ∩ H′. A non-real one puts the contacts on rulings in
  span_ℂ σ by Lemma W₇(a), which is the first case. So Theorem E_m applies at a contact off the
  special rulings.
* **Rays.** Let ℝ₊v₀ ⊆ H be a ray of Trop(W) with a neighbour off H, and v₀ not exceptional. By
  Lemma RH the contacts over −v₀ contain an arc. On it R(ζ) = ℝφ, with φ the conormal of H, away
  from finitely many points. Otherwise v₀ would lie in every tangent plane, and C′ would be a
  plane through v₀, which is exceptional.
  * Lemma W₈ applies there with n₀ = φ. Its (i) fails, since v₀ has a neighbour off H.
  * Its (ii) needs H = q^⊥ rational and e^{−c′} omitted by s^q on Γ_ρ. An omitted value of
    ℂ^× is the value at a puncture of order q·v_P = 0 (step 1 of Theorem LS_W), so a maximal cone
    cone(v₀, v_P) lies in H. Without one, Lemma W₈ applies at some contact of the arc.
  * Otherwise, along an arc, (ii) forces c′ to be constant, as in §2h. Theorem LS_W⁺ then
    applies for free X at a contact of the arc off the finitely many rulings of C′ in the spans
    of the cones at v₀.
* **Crossing points.** If v ∈ relint σ for a maximal cone σ crossing H and v is not exceptional,
  the contacts over −v are infinitely many by Lemma RH, over infinitely many points of Ẑ. So one
  of them is off the special rulings, and Theorem E_m applies there by the first bullet.
* **Relevant directions exist.** If a maximal cone lies in H: Trop(W) ⊄ H, as W is free, so by
  connectivity through codimension one a ray of a maximal cone in H lies on a maximal cone off
  H. If none does: F meets H outside 0, since otherwise F ∖ 0, which is connected, would lie on
  one side of H, and the compact graph F ∩ {φ = 1} would be balanced, which fails at a vertex
  maximising a generic linear function. A ray of Trop(W) in H then has all its neighbours off H,
  and any other point of Trop(W) ∩ H ∖ 0 lies in a maximal cone crossing H. ∎

* **Type (N) is closed for free X.** A component without real points has no exceptional
  direction: if it is real, it is not dividing. So, with Theorem H and Corollary H₃, every
  generically reduced component of C without real points is good, for n = 4, W free and X free.
  For X not free it is bad only if no maximal cone crosses its hyperplane H = q^⊥, which is
  rational, and at every ray of H with a neighbour off H, c′ is constant, e^{−c′} is omitted and
  (ν_W) fails (Theorem LS_W).
* **Real non-dividing components** have no exceptional direction either. With Corollary H₃ below
  they are good, for free X.
* **What is left in the real hyperplane case**, for free X: every relevant direction
  exceptional. By Lemma RH this means one of:
  * C′ a non-real plane through a real v₀ (its only real point is [v₀]), with every relevant
    direction on ℝv₀. The example after Corollary H₀ has this shape, with a fan that is a plane.
    *Since then:* by Lemma RL below W is then invariant under T_{v₀}, and Lemma CYL (with Lemma
    PL) gives the points;
  * C′ real and dividing, exceptional for every relevant direction (hyperbolic with respect to
    those off ℙ(C′)): the blind spot (B) of Theorem P of `KRONECKER.md`, one dimension up. The
    light cone with timelike relevant rays is an example. No non-real contact lies over those
    directions. *Since then:* the real-type rows settle it unless C′ is a plane (Corollary RT),
    and Corollary RP settles the irrational planes;
  * C′ a real plane, which Lemma RH excludes: its real locus is an odd branch, as in Corollary H₄.
* The exception (ii) of §2h, and the example of Theorem LS_W, have maximal cones inside H; there
  the contacts on e₁ form an arc, as Lemma RH says they must.

> **Lemma RL (relevant directions on one line) [P].** Let W ⊆ (ℂ^×)⁴ be a free irreducible
> surface and H ⊆ ℝ⁴ a real hyperplane, and suppose that every relevant direction of
> Trop(W) ∩ H (Corollary H′) lies on one line ℝv₀. Then every maximal cone of Trop(W) lies in H
> or has v₀ in its span. So, by Lemma LIN below (with E = H), v₀ is a multiple of a primitive
> integral vector and W is invariant under T_{v₀}, and Lemma CYL of §1 gives infinitely many
> exponential points.

*Proof.* Let φ be a linear form with ker φ = H, and F the support of Trop(W), with its weights.
1. **The slice.** S₊ := F ∩ {φ = 1} has a vertex p_a := a/φ(a) for each ray a with φ(a) > 0, and
   a piece σ ∩ {φ = 1} for each maximal cone σ with a ray a in {φ > 0}. If the other ray b of σ
   has φ(b) > 0, the piece is the segment [p_a, p_b]. If φ(b) = 0, it is the half-line from p_a
   in the direction b, and b is a ray of H with the neighbour σ off H. If φ(b) < 0, it is the
   half-line from p_a in the direction of σ ∩ H, and σ crosses H. In both cases the direction is
   relevant, so it lies on ℝv₀.
2. **Balancing.** At p_a the pieces point in directions e_σ ∈ H with e_σ ≡ c_σb (mod ℝa),
   c_σ > 0. Balancing of Trop(W) at a gives Σ_σ W_σλ_σb ∈ ℝa with λ_σ > 0, so
   Σ_σ W_σ(λ_σ/c_σ)e_σ lies in ℝa ∩ H = 0: S₊ is balanced with positive weights.
3. **Projection along v₀.** Map {φ = 1} to the plane {φ = 1}/ℝv₀. The half-lines become points,
   so the image is a compact graph, balanced with positive weights at each of its points. At a
   point maximising a generic linear function, every non-degenerate edge points downwards,
   against balancing. So no edge survives: every segment of S₊ is parallel to v₀ too, and every
   maximal cone with a ray in {φ > 0} has v₀ in its span. The same holds for {φ < 0}, and a
   maximal cone not in H has a ray off H. ∎

* So a non-real plane through v₀ with every relevant direction on ℝv₀ is no longer a separate
  obstruction: W is invariant under T_{v₀}. The same applies to a real C′ whose exceptional
  relevant directions lie on one line.
* In general step 2 still says something: the half-lines of S₊, weighted, sum to zero, so the
  relevant directions met from each side of H are positively dependent. For a real C′
  hyperbolic with respect to all of them, off ℙ(C′), they lie in K ∪ −K for the hyperbolicity
  cone K, and so both K and −K occur.

> **Corollary H₂ (a transverse tangent plane at a real point) [P].** Let n = 4 and W free, and
> let C′ be a component of C along which C is generically reduced and which lies in no real
> hyperplane. Let z_* ∈ Ẑ_ℝ lie over a real direction ξ, and if C′ is real suppose that it is
> dividing and that z_* ∉ Ẑ(ℝ) (so ξ is an isolated real point). Let T be the tangent plane at
> z_* of the branch of C′, and call a real 2-plane P with ξ ∈ P ⊆ Re T a *tangent limit plane*.
> If some maximal cone σ of Trop(W) has span σ ∩ P = 0 for some tangent limit plane P, then X × W
> has infinitely many exponential points, by Theorem E_m or Lemma W₈.
> * Neither (S) nor the number of real points at which it fails plays a role.
> * If T is not real, the hypothesis fails only if every maximal cone σ has ξ ∈ span σ or
>   span σ ⊆ Re T, and then ξ and −ξ both lie in Trop(W); by Lemma LIN below W is then invariant
>   under the torus T_ξ, and Lemma CYL of §1 gives the points. If T is real, the hypothesis fails
>   only if span σ ∩ Re T ≠ 0 for every maximal cone σ.
> * At a smooth real point with T real whose first non-real order k (Lemma E₂τ⁺) is odd, the same
>   holds for every 2-plane P with ξ ∈ P ⊆ E := Re T + ℝν_k. So the argument fails there only if
>   every maximal cone has ξ in its span or lies in E, and then Lemma LIN and Lemma CYL apply.

*Proof.* Suppose C′ is bad.
1. **One class near z_*.** By steps 1–3 of Theorem H, which use neither (S) nor non-reality,
   π(A) is finite. Let U := Ẑ ∖ (Ẑ_ℝ ∪ π(A)) if C′ is not real, and U := Ẑ^± ∖ (Ẑ_ℝ ∪ π(A)) for
   the half that contains z_* if C′ is real. U is connected, and contains a punctured disc around
   z_*. Over a path in U the fibres miss A, so the great circles S(P_z), z ∈ U, oriented by the
   fibres, all have one class x in H₁(S³ ∖ Γ).
2. **A linear function.** For q ∈ ∧²ℝ⁴ let c_q be the 1-chain on Γ with coefficient W_σ det(σ, q)
   on σ, in a fixed orientation of each σ. It is the cycle c_P of Lemma B of `RI_DIM2.md` when q
   is the unit bivector of an oriented plane P, so by linearity it is always a cycle. Then
   μ(q) := lk(x, c_q) is linear in q. For z ∈ U let p_z be the unit bivector of P_z, oriented as
   S(P_z). By Lemma L there, sμ(p_z) = deg_{P_z}(F) for a universal sign s, and
   deg_{P_z}(F) ≥ w_σ(P_z) for every maximal cone σ with span σ ∩ P_z = 0.
3. **Both orientations of a tangent limit plane.** Take a coordinate t at z_* and a lift
   ζ(t) = ξ + β(t), with β(t) in V := V_ℝ ⊗ ℂ for a real complement V_ℝ of ℝξ (rescale any lift
   by a holomorphic function). Write β(t) = t^kw + O(t^{k+1}) with w ≠ 0, so T = span_ℂ(ξ, w).
   The orientation of P_{z(t)} is that of ±(ξ ∧ Im β + Re β ∧ Im β), with a fixed sign.
   * A tangent limit plane is P = span(ξ, Im(e^{iφ}w)) for some φ with Im(e^{iφ}w) ≠ 0. Take θ
     with kθ = φ. At t = εe^{iθ} the bivector is ±ε^k ξ ∧ Im(e^{iφ}w) + O(ε^{k+1}). At
     t = εe^{i(θ + π/k)}, where e^{ikθ} changes sign, it is the opposite.
   * So, as ε → 0, p_{z(t)} tends to p_P along the first ray and to −p_P along the second, for
     an orientation p_P of P.
4. **Contradiction.** If span σ ∩ P = 0, the same holds for P_{z(t)} for small ε on both rays,
   and w_σ(P_{z(t)}) → w_σ(P) > 0. By step 2, sμ(p_P) ≥ w_σ(P) and sμ(−p_P) ≥ w_σ(P). This
   contradicts the linearity of μ. ∎

* **The tangent limit planes.** Since Im(e^{iφ}w) runs through the plane span(Re w, Im w) as φ
  varies, they are all 2-planes through ξ in Re T if T is not real (Re T is then the real tangent
  hyperplane, and R = (Re T)^⊥), and the single plane Re T if T is real.
  * *T not real.* span(ξ, d) meets span σ for every d in a plane complementary to ξ in Re T
    exactly when ξ ∈ span σ or span σ ⊆ Re T. Suppose this holds for every σ. A cone σ ⊄ Re T
    then has a ray ρ off Re T, and every cone at ρ has ξ and ρ in its span: the star of ρ lies
    in the plane Π := span(ξ, ρ). By balancing it has cones on both sides of ρ in Π, and the same
    holds at their rays off ℝξ. So Trop(W) contains the half-plane of Π bounded by ℝξ that
    contains ρ, or all of Π. In particular ξ, −ξ ∈ Trop(W), and Trop(W) is the union of its cones
    in Re T and of half-planes bounded by ℝξ.
  * So at a real point satisfying (S), a branch with a non-real tangent plane always has a
    transverse tangent limit plane. Such a point is never an obstruction.
  * *T real, k odd.* In the notation of Lemma E₂τ⁺, write the branch as ξ + τp + g(τp) with
    g(τp) = Σ_j τ^jg_j(p), g_j(p) real for j < k and Im g_k(p) = ν_k ∉ Re T. Along
    τ = s + ic|s|^k, s → 0±, the imaginary part is |s|^k(cp ± ν_k) + o(|s|^k) for s ≷ 0 (k odd),
    and the real part adds only terms of higher order to the bivector. So the plane
    span(ξ, λp + ν_k) is reached with both orientations, for every λ ∈ ℝ, and step 4 applies to it.
    These planes, with Re T, are the planes through ξ in E. For k even both signs give
    |s|^k(cp + ν_k), one orientation only, and only Re T is reached both ways.
  * *T real.* The exception is "every cone meets the real tangent plane" of §§2a–2b, for the
    spans: span σ ∩ Re T ≠ 0 for all σ. If Re T is rational, the projection along it maps every
    cone to a ray or a line, so W maps onto a curve of (ℂ^×)⁴/T_{Re T}: W is fibred by curves in
    cosets of the 2-dimensional torus T_{Re T}, the structure of Lemma D2.
  * The earlier form of this corollary allowed only one real point failing (S), and used the
    relation of Lemma H. The linear function μ does without it.
  * No numerical check was made. The proof uses Lemma L, checked by `num/realpart/linkcheck.py`,
    and the leading term of the planes P_z at a real point.

> **Lemma LIN (a degenerate real point forces a lineality) [P].** Let W ⊆ (ℂ^×)⁴ be a free
> irreducible surface, ξ₀ ∈ ℝ⁴ ∖ 0, and E ⊆ ℝ⁴ a hyperplane through ξ₀. Suppose that every
> maximal cone σ of Trop(W) has ξ₀ ∈ span σ or span σ ⊆ E. Then ℝξ₀ = ℝv for a primitive
> v ∈ ℤ⁴, and W is invariant under the one-dimensional torus T_v.

*Proof.* Write F for the support of Trop(W), with a rational fan structure. It is pure of
dimension 2, connected through codimension one (Cartwright–Payne), and spans ℝ⁴, since W is free.
1. **Half-planes.** As in the remark after Corollary H₂, a cone σ ⊄ E has a ray ρ off E, every
   cone at ρ lies in the rational plane Π := span(ξ₀, ρ), and F contains a half-plane of Π bounded
   by ℝξ₀, or all of Π.
2. **ξ₀ is rational.** Otherwise no ray of F lies on ℝξ₀. Two distinct rational planes through
   ξ₀ would meet in the rational line ℝξ₀, so every cone off E lies in one plane Π. A ray of F
   in E then has all its neighbours in E, since a neighbour off E lies in Π, and Π ∩ E = ℝξ₀
   contains no ray. So the cones in E and those in Π share no ray. By connectivity through
   codimension one, F ⊆ E or F ⊆ Π, and either contradicts freeness.
3. **The quotient.** Take v primitive on ℝ₊ξ₀ and π: (ℂ^×)⁴ → (ℂ^×)⁴/T_v ≅ (ℂ^×)³ with
   tropicalisation π_ℝ. Then Trop of the closure of π(W) is π_ℝ(F) (tropicalisation commutes with
   monomial maps). The cones in E map into the plane π_ℝ(E); a cone off E has v in its span, so it
   maps to a ray off π_ℝ(E), and there is one, since F ⊄ E. If dim π(W) = 2, π_ℝ(F) is pure of
   dimension 2 (Bieri–Groves), so it lies in π_ℝ(E): a contradiction. So dim π(W) = 1. The generic
   fibre of π on W is then a curve in a coset of T_v, that is, the whole coset, and W = π⁻¹(π(W)).
   ∎

* **Then Lemma CYL (§1) applies** with R = ℚv: the exponential points of X × W are those of
  X′ × W′ lifted, with X′ the closure of the image of X modulo ℂv (a surface, by rotundity) and
  W′ = W/T_v a free curve. Theorem PCZ gives them when deg X′ ≥ 2, and Lemma PL of §1 when X′ is
  an affine plane. Density in X × W is Propositions Z_CYL and Z_CYL′ of §1, under their
  conditions.
* So in Corollary H₂ a branch with a non-real tangent plane is never an obstruction.

> **Corollary H₅ (thin boundary loops at real tangent planes) [P].** Let n = 4 and W free, and
> let C′ be a component of C along which C is generically reduced, not real and in no real
> hyperplane. Suppose that every real point ξ of C′ at which (S) fails is a smooth point of C′
> with real tangent plane T and even first non-real order k (Lemma E₂τ⁺). Write C′ near ξ as the
> graph ξ + τp + g(τp), g(τp) = Σ_j τ^jg_j(p), with p ∈ Re T ∩ ξ^⊥ and g valued in
> N ⊗ ℂ, N := (Re T)^⊥. Suppose that h := Re g₂(p) ≠ 0 and that no maximal cone σ of Trop(W)
> with ξ ∈ σ has span σ ⊆ Re T + ℝh. Then X × W has infinitely many exponential points.

*Proof.* Suppose C′ is bad. As in the proof of Theorem H, A is a finite graph whose cycles are
fibres, and the terms of the fibres in A vanish. Run steps 2–5 of Lemma H, using holomorphic lifts
over discs at the points where (S) fails. Then δ₁x = Σ_ξ [b_ξ] in H₁(S³ ∖ Γ), where x is the class
of the fibres and b_ξ := F̂ζ(∂D) for the lift ζ(τ) := ξ + β(τ), β(τ) := τp + g(τp), over
D = {|τ| ≤ ε}. It is enough to show [b_ξ] = 0, since then x = 0, against Lemma L.
1. **A chart.** In the gnomonic chart of S³ at ξ̂, with values in ξ^⊥, F̂ζ(τ) is Re β(τ), and Γ is
   near ξ̂ the union of finitely many rays from 0: one for each maximal cone σ ∋ ξ with ξ a ray of
   σ, and two opposite ones if ξ ∈ relint σ. b_ξ is γ(θ) := Re β(εe^{iθ}), which misses 0 and the
   rays, since D minus its centre misses π(A).
2. **The loop is nearly retraced.** γ(θ) = ε cos θ·p + n(θ) with
   n(θ) := Σ_{j≥2} ε^jRe(e^{ijθ}g_j(p)) ∈ N, and γ(−θ) − γ(θ) = 2Σ_{j≥k} ε^j sin(jθ) Im g_j(p)
   =: Δ(θ) ∈ N, since g_j(p) is real for j < k. If every segment [γ(θ), γ(−θ)] misses 0 and the
   rays, the straight homotopy to m(θ) := (γ(θ) + γ(−θ))/2 stays off them, and m is a path
   followed and then retraced, so [b_ξ] = 0.
3. **The segments miss them.** A point of the segment is ε cos θ·p + n(θ) + uΔ(θ), u ∈ [0, 1].
   For k > 2, n(θ) + uΔ(θ) = ε² cos(2θ)h + O(ε³); for k = 2 it is
   ε²(cos(2θ)h + (2u − 1) sin(2θ) Im g₂(p)) + O(ε³).
   * *A ray ℝ₊(ap + w), a ≠ 0, w ∈ N.* On it, ε cos θ·w/a = n(θ) + uΔ(θ). For w ≠ 0 this forces
     cos θ = O(ε), so θ = ±π/2 + O(ε), and then cos θ·w/a = −εh + O(ε²). For small ε this needs
     w ∈ ℝh, that is, a cone σ ∋ ξ with span σ ⊆ Re T + ℝh. For w = 0 the ray lies in Re T,
     which the hypothesis also excludes.
   * *A ray ℝ₊w, w ∈ N, and the point 0.* Then cos θ = 0, and the point is −ε²h + O(ε³), which
     is not 0 and lies on ℝ₊w only if w ∈ ℝh.
   * So for small ε no segment meets 0 or a ray. ∎

* Corollary H₅ uses (S) at no point, and at the points where (S) fails it asks only for a
  generic second-order term. With Lemma LIN (non-real T, or odd k), a bad non-real component in
  no real hyperplane therefore has a real point where (S) fails which is singular, or where T is
  real, k is even, and Re g₂(p) = 0 or some cone σ ∋ ξ has span σ ⊆ Re T + ℝ Re g₂(p).
  *Since then (Corollary H₅⁺ below):* the last only with k = 2 and the edge of σ on the half
  circle Σ⁻ from p through −Re g₂(p) to −p, or with k ≥ 4 and a third- and fourth-order
  coefficient vanishing at such an edge.
* `num/h5_check.py` (§5) checks steps 1–3: the loop has winding number 0 around every edge in
  the allowed positions, and 1 around an edge along −h.

> **Corollary H₅⁺ (the loop at edges in span(p, h)) [P].** In the setting of Corollary H₅, at a
> point ξ where (S) fails with h = Re g₂(p) ≠ 0, let e_⊥ ∈ N be a unit vector orthogonal to h,
> write x^⊥ := x·e_⊥, and in the gnomonic chart at ξ̂ let Σ⁻ be the closed half of the great
> circle of Π_h := span(p, h) from p through −h to −p. For an edge direction r = ap + bĥ of Γ at
> ξ̂ with b < 0 (ĥ := h/|h|), put λ_r := |h|a/b.
> * **(a)** The loop b_ξ has winding number 0 around every edge whose direction is not on Σ⁻.
> * **(b)** If k ≥ 4, it has winding number 0 around an edge at ±p when (Re g₃(p))^⊥ ≠ 0, and
>   around an edge r inside Σ⁻ when 3λ_r(Re g₃(p))^⊥ + (Re g₄(p))^⊥ ≠ 0.
> * **(c)** If k = 2, it has winding number ±1 around an edge at ±p when (Im g₂(p))^⊥ ≠ 0, and
>   around an edge r inside Σ⁻ when 2λ_r(Im g₂(p))^⊥ + (Im g₃(p))^⊥ ≠ 0.
>
> So if at every point where (S) fails the edges on Σ⁻ satisfy (b), or there are none, X × W has
> infinitely many exponential points. At a point with k = 2 and an edge on Σ⁻ the boundary term
> is in general a non-zero sum of meridians, and the relation of Lemma H does not decide.

*Proof.* Write a_j := Re g_j(p) and b_j := Im g_j(p), so a₂ = h, a₂^⊥ = 0 and b_j = 0 for j < k.
1. **The strands.** For θ ∈ (0, π), γ(±θ) = m(θ) ∓ δ(θ) with m(θ) := ε cos θ·p + Σ_j ε^j
   cos(jθ)a_j and δ(θ) := Σ_{j≥k} ε^j sin(jθ)b_j. The Π_h-part of m is
   ε cos θ·p + (ε²|h| cos 2θ + O(ε³))ĥ. Its direction moves monotonically along Σ⁻, from within
   O(ε) of p at θ = 0, through p near θ = π/4 and −ĥ at θ = π/2, to −p near θ = 3π/4 and within
   O(ε) of −p at θ = π. The e_⊥-part of the loop is O(ε) relative to |γ|. So the radial
   projection of the loop stays within O(ε) of Σ⁻, which gives (a), the edges off Π_h being those
   of step 3 of Corollary H₅.
2. **The winding at an edge of Σ⁻.** Each strand passes r once, at the parameter θ_r where the
   direction of its Π_h-part is r; δ moves this parameter by o(ε), which changes the transverse
   offsets below only at higher order. The winding number around r is ±1 if the e_⊥-parts of the
   two strands there have opposite signs, and 0 if they have the same sign. They are A ∓ B, with
   A := m^⊥(θ_r) and B := δ^⊥(θ_r).
3. **Edges inside Σ⁻.** From ε cos θ_r : ε²|h| cos 2θ_r = a : b, θ_r = π/2 + ελ_r + O(ε²). Then
   A = ε⁴(3λ_r a₃^⊥ + a₄^⊥) + O(ε⁵), and, k being even, B = ±ε^{k+1}(kλ_r b_k^⊥ + b_{k+1}^⊥) +
   O(ε^{k+2}). For k = 2, B dominates; for k ≥ 4, A does.
4. **Edges at ±p.** There the ĥ-part of m vanishes, at θ = π/4 + O(ε) (or 3π/4 + O(ε)). Then
   A = ∓ε³a₃^⊥/√2 + O(ε⁴), while B = ±ε²b₂^⊥ + O(ε³) for k = 2 and B = O(ε⁵) for k ≥ 4, since
   sin(kπ/4) = 0 for k = 4. For k = 2, B dominates; for k ≥ 4, A does.
5. **Conclusion.** Under (b) at every edge on Σ⁻, [b_ξ] = 0 at every point where (S) fails, and
   the proof of Corollary H₅ concludes. ∎

* So the span condition of Corollary H₅ is needed only on Σ⁻, and only for k = 2: at k ≥ 4 the
  third- and fourth-order real parts decide, and generically make the boundary term vanish.
* For k = 2 the next order does not help: the strands are separated by ε³ at an inside edge
  (ε² at ±p), against ε⁴ (ε³) for the offset of their midline, so they pass on opposite sides.
  The boundary term is then Σ_r ±(meridian of the edge r), and Lemma H gives
  δ₁μ(q) = Σ ±W_σ det(σ, q) over these edges, an identity that the positivity of
  deg_{P_z}(F) = sμ(p_z) does not contradict by itself. *But* the relation holds over ℤ, and
  δ₁ = deg ℙ(C′) ≥ 2 must divide the sum of these meridians (Corollary H₆ below).
* `num/h5plus_check.py` (§5) counts the windings exactly, as signed crossings of the loop with
  arcs of Π_h (roots of a trigonometric polynomial): ±1 at all six edges on Σ⁻ for k = 2, 0 at all
  of them for k = 4 and 6, 0 on the other half circle, for ε down to 10⁻⁶. With the coefficient
  of (b) tuned to 0 at one edge for k = 4, the winding there is 1.

> **Corollary H₆ (the boundary terms are divisible by the degree) [P].** Let n = 4 and W free, and
> let C′ be a component of C along which C is generically reduced, not real and in no real
> hyperplane, with δ₁ := deg ℙ(C′). Suppose C′ is bad, and let b_ξ be the boundary loops of
> Corollary H₅ at the real points where (S) fails (holomorphic lifts over small discs). Then
> Σ_ξ [b_ξ] lies in δ₁·H₁(S³ ∖ Γ; ℤ).
> * So if δ₁ ≥ 2 and some integral cycle c of Γ has Σ_ξ lk(b_ξ, c) ≢ 0 mod δ₁, X × W has
>   infinitely many exponential points.
> * At a smooth point of Corollary H₅⁺(c) (k = 2), [b_ξ] = Σ_r ε_r m_r, a sum of meridians of the
>   edges on Σ⁻ with ε_r = ±1; at the points of Corollary H₅ and of H₅⁺(b), [b_ξ] = 0. For
>   instance, if the total is a·m_e for one edge e with δ₁ ∤ a, C′ is good.

*Proof.* As in Corollary H₅, A is a finite graph whose cycles are fibres. A fibre S_{z_k} in A has
term I·m_e, for an edge e of S(P_k) and the local degree I of step 6 of Lemma H, and I ≠ 0 would
give, by step 4 of Theorem H, a contradiction; that step does not use (S). So those terms vanish,
and so do the terms of the real points where (S) holds. Steps 2–5 of Lemma H hold with integer
coefficients: step 3 is an identity in H₁(Ŝ°; ℤ), and in step 4 the injectivity of
H₁(Ŝ° ∖ A₁; ℤ) → H₁(Ŝ°; ℤ) holds because Ȟ¹(A₁; ℤ) = 0 for the forest A₁. So
δ₁x = Σ_ξ [b_ξ] in H₁(S³ ∖ Γ; ℤ), with x the integral class of F̂(S_z). For the bullets:
H₁(S³ ∖ Γ; ℤ) ≅ H¹(Γ; ℤ) is free, the meridian m_e pairs with a cycle c to its coefficient
c(e), and every edge lies on a simple cycle, since a bridge would have c_q(e) = W_e det(e, q) = 0
for every q. So a single meridian is not divisible by δ₁ ≥ 2. ∎

* δ₁ ≥ 2 unless C′ is a plane, and a non-real plane in no real hyperplane has no real points
  (Lemma RH, step 4). So for the bad components of item 2 of the n = 4 residue, the k = 2 edges
  on Σ⁻ must occur with coefficients that every cycle of Γ sums to a multiple of the degree.
* Paired with the cycles c_q this is δ₁μ(q) = Σ ε_r W_{e_r} det(e_r, q), the identity of
  Corollary H₂'s linear function.

> **Corollary GG₀ (a smooth real point with s = 0) [P, Gal].** In the setting of Theorem PS (X a
> complete intersection, W free and schön, X × W rotund), let ξ₀ be a smooth real point of C at
> which the complex row space of L(ξ₀) contains no rational vector (s = 0), whatever dim R(ξ₀).
> Then X × W has infinitely many exponential points.

*Proof.* If (E) holds, this is Corollary GG, which then needs only (E) and (F) (the proof of
Theorem PS). If (E) fails, Lemma EF gives a rational R ⊆ ker L(ξ₀) of dimension r ≥ 1 along
whose cosets W is fibred. r = 2 would give R_ℂ = ker L(ξ₀), so the row space would be the rational
R^⊥ ⊗ ℂ, against s = 0. So r = 1, W is T_R-invariant, and Lemma CYL gives the points. ∎

* So, with Gallinaro's theorem, the real points matter only where s ≥ 1, that is, where T_ξC lies
  in a rational hyperplane, and at singular points of C. The Gallinaro-free lemmas of §§2a–2b and
  of this section remain the source of density and of the cases without Gallinaro.
* For item 2 of the n = 4 residue: a bad non-real component in no real hyperplane has s ≥ 1 at
  every real point that is smooth on C. With Corollary H₂ and Lemma LIN its real tangent planes
  are real, so each Re T_ξ lies in a rational hyperplane.
  *Since then (Corollary RP₀ below):* the points with s = 1 give exponential points too, without
  Gallinaro, outside a line condition, so only s = 2 is left there.

> **Corollary RP₀ (a smooth real point of real type with s = 1) [P].** Let n = 4, X and W as in
> Corollary RT, and ξ₀ a smooth real point of C, at which C is reduced, with T := T_{ξ₀}C real
> and Re T in exactly one rational hyperplane q^⊥ (real type, s = 1). The component through ξ₀
> may be real or not. Then X × W has infinitely many exponential points, by Lemma CYL,
> Corollary GG with Remark GG₁, Proposition LSᵢ, or Theorems LS₂(α), LS₂c (through Theorem GC
> or Lemma TC), unless the condition (ν⁺) fails at every chart that these give. For free X that
> needs ξ₀ on the real line of the chart's L-direction (Lemma NC(b)): ξ₀ ∈ ℝv_D at a coincidence
> curve D in case (α), or ξ₀ ∈ ℝ(v_ρ − ζv_ρ′) with ζ real at a corner. No Gallinaro theorem is
> used.

*Proof.* This is the proof of Corollary RP at the single point ξ₀, with Re T in place of Q. The
rows q, L₂′ span T^⊥ and can be taken real, so G lies in a real line and is dense in it, and an
omitted w* is in case (γ).
1. **(E) fails.** Lemma EF gives a rational R ⊆ ker L(ξ₀) = T of dimension r ≥ 1 along whose
   cosets W is fibred. r = 2 would make T rational (s = 2), so r = 1, W is T_R-invariant, and
   Lemma CYL applies.
2. **w* omitted.** Theorem GC gives a coincidence curve in case (α), where Theorem LS₂(α)
   applies (h_D non-constant by Lemma HD(c)), or a corner with the sign condition, where
   Theorem LS₂c applies. Theorem LS₂⁺ and Propositions UD, UD_c replace (ν) by (ν⁺).
3. **w* attained.** If a component F of χ^{−1}(w*) ∩ W has h_F non-constant, Remark GG₁ or
   Proposition LSᵢ applies; its chart family has rank 2, since h_F is not constant, so (ν⁺)
   holds there by Lemma NC(b). Otherwise every component is a coset of a T_v with q·v = 0 and
   L₂′·v = 0, so v ∈ Re T ∩ ℚ⁴, which is 0 or a line ℚv₀ as Re T is not rational. If it is 0,
   this is impossible. If it is ℚv₀, either W is T_{v₀}-invariant (Lemma CYL), or Lemma TC gives
   a coincidence curve over ±v₀, in case (α) as L₂′·v₀ = 0, and Theorem LS₂(α) applies as in
   step 5 of Corollary RP.
4. **(ν⁺).** At the charts of steps 2 and 3 the family of Lemma NC has rank 2 unless ξ₀ lies on
   the stated line. With rank 2, an identity at every order would put X in a rational
   hyperplane (Lemma NC(b)). ∎

* **For item 2 of the n = 4 residue.** At the real points of a bad non-real component in no real
  hyperplane the tangent planes are real (Corollary H₂, Lemma LIN). So by Corollaries GG₀
  [Gal] and RP₀, every real point smooth on C has s = 2 (Re T a rational plane), or s = 1 with
  ξ₀ ∈ ℝv_D, a ray of Trop(W) up to sign, or ξ₀ ∈ ℝ(v_ρ − ζv_ρ′), in the span of a cone of
  Trop(W). There the chart family of Lemma NC degenerates to the single direction ξ₀. Without
  Gallinaro's theorem, also s = 0.
* `num/rp0_check.py` (§5) checks the route through Lemma TC at an isolated real point of a
  non-real component: C′ = {y₄ = 0, ℓ₁ℓ₂ + iℓ₃² = 0}, with real ℓ₁ = y₂ − √2 y₃, ℓ₃ = y₁ − βy₃,
  at ξ₀ = (β, √2, 1, 0), where Re T = span(e₁, √2e₂ + e₃), and W as in `num/tc_check.py`.

**Real components.** If C′ is real, conjugation c: Ẑ → Ẑ maps A to itself, and it reverses the
great circles: for ζ ∈ ν(z), F̂(e^{iθ}ζ̄/|ζ|) = Re(e^{−iθ}ζ)/|Re(e^{−iθ}ζ)|. So F̂ maps S_{c(z)}
onto S(P_z) with the orientation opposite to that of F̂(S_z).

> **Corollary H₃ (non-dividing real components) [P].** Let n = 4 and W free, and let C′ be a real
> component of C along which C is generically reduced, and which is not dividing. Then X × W has
> infinitely many exponential points, by Theorem E_m or Lemma W₈, unless C′ lies in a real
> hyperplane. Then Corollary H′ applies, and gives the points for free X, since C′ has no
> exceptional direction (Lemma RH). No condition on the real points is needed.

*Proof.* Suppose C′ is bad and lies in no real hyperplane. Steps 1–3 of Theorem H use neither (S)
nor non-reality, so A is a compact finite graph off the real fibres, with finite projection π(A).
Take z ∉ Ẑ_ℝ ∪ π(A).
* Ẑ ∖ (Ẑ_ℝ ∪ π(A)) is connected, since C′ is not dividing, and conjugation preserves it. So a
  path there joins z to c(z). The fibres over the path miss A, so S_z and S_{c(z)}, with their
  complex orientations, are homologous in Ŝ* ∖ A.
* F̂ maps Ŝ* ∖ A into S³ ∖ Γ, and S_{c(z)} onto S(P_z) reversed. So 2[S(P_z)] = 0 in
  H₁(S³ ∖ Γ; ℤ), which is free by Alexander duality, Γ being a finite graph. So [S(P_z)] = 0.
* But P_z ∩ F = 0, since S_z misses A, so lk(S(P_z), c_{P_z}) = ±deg_{P_z}(F) ≠ 0 by step 1 of
  Lemma H. ∎

> **Corollary H₄ (dividing real components with small branches) [P].** Let C′ be as in Corollary
> H₃ but dividing. Suppose every real branch is even and has a lift that misses −Trop(W) and is
> null-homologous in S³ ∖ Γ (for instance one inside a ball that misses Γ), and every isolated
> real point satisfies (S). Then the conclusion of Corollary H₃ holds.

*Proof.* Suppose C′ is bad and lies in no real hyperplane, with A as in Corollary H₃.
* **Two classes.** Ẑ⁺ minus finitely many points is connected, so the fibres over it, off π(A)
  and the isolated real points, give one class x = [S(P_z)] in H₁(S³ ∖ Γ). Those over Ẑ⁻ give −x,
  by the reversal above. And x ≠ 0, as in Corollary H₃.
* **The half relation.** Run steps 2–5 of Lemma H over Ẑ⁺ alone. Remove collars of the real
  branches, discs around the points of Ẑ⁺ over isolated real points, and the discs B_k in Ẑ⁺.
  Use the real lifts ξ_Y on the collars, and on Ẑ⁻ the conjugates of the sections on Ẑ⁺.
  * Conjugation reverses the orientation of Ẑ and conjugates the transition functions g, so the
    winding numbers on the two halves agree. They add up to δ₁, so each half carries δ₁/2.
  * The boundary circle of a collar on the side of Ẑ⁺ maps near the lift ξ̂_Y of its branch, and
    the half-collar between them maps into a thin annulus that misses Γ.
  * So (δ₁/2)x = Σ_Y ±[ξ̂_Y] + (terms of the isolated real points) + (terms of the S_{z_k}).
* **Conclusion.** The [ξ̂_Y] vanish by hypothesis, and the isolated real points by (S). A
  non-zero fibre term would make F̂ locally onto along its fibre (step 6 of Lemma H), which step 4
  of Theorem H excludes. So x = 0, a contradiction. ∎

> **Corollary RT (real components with a real arc) [P; Gal when s = 0].** Let n = 4, X a complete
> intersection and W free and schön, with X × W free and rotund, as in Theorem PS. Let C′ be a
> real component of C along which C is generically reduced, whose real locus contains an arc,
> and which is not a plane, or is a plane in no rational hyperplane. Then X × W has infinitely
> many exponential points, by the real-type rows of Theorem PS at a generic real point of C′ or
> by Lemmas D2 and CYL. Gallinaro's theorem is used only when C′ lies in no rational hyperplane.

*Proof.* Let s(ξ) be the dimension of the rational part of the row space at a smooth real point ξ.
The real part of the row space is R(ξ) = (Re T_ξC′)^⊥, of dimension 2 (real type).
1. **The generic s.** If a rational q lay in R(ξ) for the points of an open arc, one q would
   serve on a subarc, by Baire. Then q ⊥ T_ξC′ there, an algebraic condition on ξ, so on all of
   C′, and C′ ⊆ q^⊥ ⊗ ℂ (Euler: ξ ∈ T_ξC′). Two independent such q would make C′ a plane. So
   at all but countably many points of an arc, s = 0 if C′ lies in no rational hyperplane, and
   s = 1 if it lies in one and is not a plane.
2. **(E) fails on an arc.** Then Lemma D2 gives a rational R of dimension r ≥ 1 with
   C′ + R_ℂ = C′ and W fibred by curves in cosets of T_R. r = 2 would make C′ the rational plane
   R_ℂ. So r = 1, a curve in a coset of the one-dimensional T_R is the coset, W is
   T_R-invariant, and Lemma CYL (with Theorem PCZ or Lemma PL) gives the points.
3. **Otherwise** the set where (E) fails is closed (for each s it is a rank condition), so (E)
   holds on a subarc. Take there a point ξ₀ with the generic s, smooth on C, with C reduced.
   * *s = 0.* The real-type row with s = 0 of Theorem PS: Corollary GG, which needs only (E) and
     Gallinaro's theorem.
   * *s = 1, w* attained.* Corollary GG with Remark GG₁, without Gallinaro, at a component F of
     χ⁻¹(w*) on which χ is a submersion somewhere, if h_F is not constant; at a fibre that is
     non-reduced along every component, Proposition LSᵢ. Both need h_F non-constant, and (ν⁺)
     for Theorem LS₂⁺ and Proposition UD, which Lemma NC gives at generic points for free X.
   * *s = 1, w* omitted.* This is case (γ), and Theorem GC gives a coincidence curve in case (α)
     of Theorem LS₂, where h_D is not constant by Lemma HD(c), or a corner with the sign
     condition, where Theorem LS₂c applies, with (ν) replaced by (ν⁺) through Proposition UD.
   * *Constant data.* h_F constant at ξ means L₂′(ξ) ∈ ℂR_F, with rank R_F ≥ 3. If that held
     for the points of a subarc, then, as in Lemma HD(d), one F (one 1-dimensional subtorus,
     by countability) would serve, the conormal planes ℂq + ℂL₂′(ξ) would lie in ℂR_F on all of
     C′, and C′ + V = C′ for the line V := (R_F)^⊥ ⊗ ℂ: C′ would be a plane. The same holds for Θ
     constant in case (β), by Lemma HD(d). So at a generic point of a subarc the data are not
     constant. ∎

* A real component without a real arc has Ẑ(ℝ) empty, so it is not dividing, and Corollary H₃
  with Corollary H′ settles it for free X without Gallinaro. So among real components only planes
  in a rational hyperplane are left: rational planes (D2, item 7 of `ASSEMBLY_E2.md` §3, s = 2)
  and irrational planes in one rational hyperplane (s = 1 at every point, the rigid case of
  §4b). *Since then:* Corollary RP below settles the irrational ones.
* Corollaries H₃ and H₄ remain the Gallinaro-free cases off rational hyperplanes.
* **Irrational planes with s = 1.** Let C′ = Q_ℂ with Q irrational and Q ⊆ q^⊥ for one rational
  q. Then R(ξ) = Q^⊥ for every ξ ∈ Q, and the coincidence value w*(ξ) = e^{−c′(ξ)} moves with ξ
  unless c′ is constant on C′. If it moves, it is attained and outside the finite exceptional
  set B for generic ξ, and Corollary GG with Remark GG₁ (no Gallinaro) applies at a component F of
  χ⁻¹(w*(ξ)) on which χ is a submersion, unless h_F is constant there. h_F constant makes F a coset
  of a 1-dimensional T_v (Proposition LSᵢ), and by countability one v serves for an arc of ξ; the
  fibres over that arc of values then fill a Zariski-dense subset of W with T_v-cosets, so W is
  T_v-invariant and Lemma CYL applies. (E) failing is Lemma EF with r = 1. So such a plane is left
  only when c′ is constant on it: q·y tends to a constant along the end of X over C′, and then
  either every submersive component of χ⁻¹(w*) is a coset of a T_v with v ∈ Q, or w* is omitted
  and the coincidence curves form the Θ-constant configurations of Lemma HD. *Since then
  (Corollary RP below):* such planes are good. Since L₂′ is real here, an omitted w* is always
  in case (γ), where Theorem GC applies and Θ plays no role. And the coset fibres end on a
  coincidence curve in case (α) (Lemma TC).

> **Lemma TC (fibres of cosets end on coincidence curves) [P].** Let W ⊆ (ℂ^×)ⁿ be an irreducible
> surface, v₀ ∈ ℤⁿ primitive, χ = s^q a character with q·v₀ = 0 that is not constant on W, and
> w* ∈ ℂ^×. Suppose that W is not invariant under T_{v₀}, and that χ⁻¹(w*) ∩ W is a non-empty
> finite union of cosets F₁, …, F_m of T_{v₀}. Let π: (ℂ^×)ⁿ → O := (ℂ^×)ⁿ/T_{v₀} and
> P_j := π(F_j). Then, for ρ = ℝ₊v₀ or ρ = −ℝ₊v₀, the closure W̄ of W in a toric variety whose
> fan contains ρ meets the orbit O_ρ ≅ O in a curve D through P₁ with χ ≡ w* on D. So D is a
> coincidence curve over a ray in q^⊥, in the sense of Lemma B, though w* is attained on W.

*Proof.*
1. **The quotient.** S := the closure of π(W) has dimension 2: otherwise W, an irreducible surface
   inside the irreducible surface π⁻¹(S), would equal it, and be T_{v₀}-invariant. As q·v₀ = 0,
   χ = χ̄∘π for a character χ̄ of O, and χ̄ is not constant on S.
2. **W is empty over the level curve.** Γ := S ∩ {χ̄ = w*} is a curve through P₁, since a
   non-constant function on an irreducible surface has level sets of pure dimension 1. For
   s ∈ Γ ∖ {P₁, …, P_m}, the points of π⁻¹(s) ∩ W lie in χ⁻¹(w*) ∩ W = ⋃_j π⁻¹(P_j), so there
   are none.
3. **Γ lies at infinity along ±v₀.** Split (ℂ^×)ⁿ = T_{v₀} × O, as v₀ is primitive, and use the
   toric variety ℙ¹ × O of the fan {0, ρ, −ρ}, whose two boundary orbits are copies of O. Let
   s ∈ Γ ∖ {P_j}. As s ∈ S, there are w_k = (t_k, s_k) ∈ W with s_k → s. No subsequence of the
   t_k converges in ℂ^×, since W is closed in (ℂ^×)ⁿ and π⁻¹(s) ∩ W = ∅. So t_k → 0 or ∞ along a
   subsequence, and s lies in W̄ ∩ O_ρ or in W̄ ∩ O_{−ρ}. Over the affine chart U_{±ρ} the
   closure of W is the same in every toric variety whose fan contains ±ρ.
4. **One curve.** Let Γ₀ be a component of Γ through P₁. By step 3, Γ₀ minus a finite set lies
   in the union of the closed sets W̄ ∩ O_ρ and W̄ ∩ O_{−ρ}, each of dimension at most 1 as W̄ is
   a surface. Γ₀ is an irreducible curve, so it lies in one of them and is a component D of it.
   χ ≡ w* on D, and P₁ ∈ D. ∎

* Every component of Γ through some P_j is such a curve, over +ρ or −ρ.
* If W is schön, take the fan to refine a tropical fan of W, with ρ as a ray (subdivide the
  2-dimensional cone containing ρ if necessary). Then D is a boundary curve of the tropical
  compactification, smooth at generic points, with the local form s = u^{v₀}h(u, γ) of Lemma B.
  If ρ is not a ray of the original fan, D is a coset of the 1-dimensional subtorus
  T_{span σ}/T_{v₀} of O_ρ, for the 2-dimensional cone σ containing ρ.
* *Example.* W = {w₂ = b + (w₄ − w*)(1 + w₁^{−1}), w₃ = c + (w₄ − w*)}, χ = w₄, v₀ = e₁. Then
  χ⁻¹(w*) ∩ W is the coset {(t, b, c, w*)}. Over −e₁ (w₁ → 0 with (w₄ − w*)/w₁ → τ) the
  boundary curve is D = {(b + τ, c, w*)}, a coincidence curve. Over +e₁ it is
  {(b + σ, c + σ, w* + σ)}, on which χ is not constant. `num/tc_check.py` (§5) checks both.

> **Corollary RP (irrational real planes) [P].** Let n = 4, and let X and W be as in Corollary RT.
> Let C′ = Q_ℂ be a component of C along which C is generically reduced, with Q ⊆ ℝ⁴ a real plane
> that is not rational and lies in a rational hyperplane. Then X × W has infinitely many
> exponential points, by Lemma CYL, Corollary GG with Remark GG₁, Proposition LSᵢ, or Theorem
> LS₂(α) or LS₂c (through Theorem GC). No Gallinaro theorem is used.

*Proof.*
1. **The rows.** Q lies in exactly one rational hyperplane q^⊥, since two would make Q rational.
   So at every real point ξ ∈ Q, R(ξ) = Q^⊥ and s = 1. The rows q and L₂′, with L₂′ real and
   q, L₂′ spanning Q^⊥ ⊗ ℂ, do not depend on ξ. As L₂′ is real, G lies in a real line, so an
   omitted w* is in case (γ). It is dense in that line, since a discrete G would put a second
   rational vector in the row space.
   * If (E) fails on an arc, Lemma D2 gives r = 1 (r = 2 would make Q rational), and Lemma CYL
     applies (step 2 of Corollary RT). So let (E) hold on a subarc. By Lemma NC(c), (ν⁺) holds at
     its generic points, as X is free.
2. **h_F constant needs a rational line in Q.** Let F be a component of χ⁻¹(w*) with h_F
   constant. Then F is a coset of a 1-dimensional T_v (the remark after Proposition LSᵢ), and
   q·v = L₂′·v = 0. So v ∈ Q_ℂ ∩ ℚ⁴ = Q ∩ ℚ⁴. As Q is not rational, Q ∩ ℚ⁴ is 0 or a line ℚv₀,
   and then F is a T_{v₀}-coset.
3. **w* moves.** If c′ is not constant on C′, it is not constant on any subarc. Then for generic
   ξ, w*(ξ) is attained and is not a critical value of χ|_W (finitely many values are omitted or
   critical). So χ is a submersion along χ⁻¹(w*(ξ)), and Remark GG₁ applies at a component F
   unless h_F is constant, that is, unless F is a T_{v₀}-coset (step 2). If W is not
   T_{v₀}-invariant it contains only finitely many T_{v₀}-cosets: their union is the closed set
   ⋂_t t·W, a proper T_{v₀}-invariant subset of dimension at most 1. So for generic ξ no
   component is a coset, or W is T_{v₀}-invariant and Lemma CYL applies.
4. **w* fixed and omitted.** This is case (γ). Theorem GC gives a coincidence curve with
   L₂′·v_D = 0, where Theorem LS₂(α) applies, with h_D non-constant by Lemma HD(c), or a corner
   with the sign condition, where Theorem LS₂c applies; (ν⁺) replaces (ν) through Theorem LS₂⁺
   and Propositions UD and UD_c.
5. **w* fixed and attained.** If some component F of χ⁻¹(w*) ∩ W has h_F non-constant, Remark
   GG₁ applies if χ is a submersion somewhere on F, and Proposition LSᵢ (with Theorem LS₂⁺)
   otherwise. If not, every component is a T_{v₀}-coset, by step 2. If W is T_{v₀}-invariant,
   Lemma CYL applies. Otherwise Lemma TC gives a coincidence curve D over ρ = ±ℝ₊v₀.
   * L₂′·v₀ = 0, as v₀ ∈ Q. So D is in case (α) of Theorem LS₂.
   * The proof of Theorem LS₂(α) uses the omission of w* only to find D and to have κ ≠ 0 on D°.
     Here κ has finitely many zeros on D°, the points where another branch of {χ = w*} meets D,
     such as the end points P_j. The Kronecker point γ₀ can be taken off them, since the
     Kronecker points form a level curve of Re h_D (last bullet).
   * h_D is not constant. If ρ is a ray of the tropical fan, this is Lemma HD(c) (W schön,
     n = 4). Otherwise D is a coset of T_{v₁}/T_{v₀}, for the cone σ = cone(v₀, v₁) containing ρ,
     and h_D = (L₂′·v₁) log γ + const. Here q·v₁ = 0, as χ ≡ w* on D, so L₂′·v₁ = 0 would put
     span σ in Q ∩ ℚ⁴, which is a line.
   * The Kronecker condition of Theorem LS₂(α) asks for γ₀ with Re(h_D(γ₀) + c″) = 0, as G is
     dense in its line. Re h_D tends to +∞ and to −∞ at corners of D (the remark after Theorem
     GC), so every level set is non-empty. ∎

* So the only real components left for existence at n = 4 are the rational planes (s = 2,
  Lemma D2 and item 7 of `ASSEMBLY_E2.md` §3). Every real component with a real arc that is not
  a rational plane is good; Gallinaro's theorem enters only off rational hyperplanes (s = 0).
  *Since then:* Corollary RP₂ below settles the rational planes whose coincidence value moves.
* In the rigid case of step 5, h_F is constant on every coset, and the chart of Corollary GG at
  F degenerates: there is no derivative of h_F to solve with. The points come instead from the
  log scale at the end of F: |u| ≍ K^{−1/k} on D. In the example after Lemma TC, with
  X = {(y₄ − c₀)ℓ₁ = 1, (y₂ − √2 y₃ − c₂)ℓ₂ = 1}, both next-order constants are constant on
  Q_ℂ, and `num/tc_check.py` finds the points with |u|K ∈ [0.03, 0.35] for K up to 10⁸.

> **Corollary RP₂ (rational planes with a moving coincidence value) [P].** Let n = 4, X and W as
> in Corollary RT, and C′ = Π_ℂ a component of C along which C is generically reduced, with Π a
> rational plane and q₁, q₂ a basis of Π^⊥ ∩ ℤ⁴. Suppose (E) holds, that is,
> χ := (s^{q₁}, s^{q₂}) is dominant on W (for a rational plane this does not depend on ξ), and
> that the coincidence value w*(ξ) = (e^{−c₁(ξ)}, e^{−c₂(ξ)}) is not constant on Π. Then X × W
> has infinitely many exponential points, by Corollary GG at an isolated point coincidence or
> by the chart of Theorem LS₂(α) with a rational second row. No Gallinaro theorem is used.

*Proof.*
1. **The data are rational.** c₁, c₂ are homogeneous rational functions of degree 0 on Π_ℂ, so
   rational functions of a coordinate z on ℙ(Π_ℂ) ≅ ℙ¹, and w*(z) is holomorphic off their
   poles.
2. **Good values.** χ is generically finite. The values that it omits, or over which its fibre
   is positive-dimensional, lie in an algebraic curve E ⊆ (ℂ^×)². At any other value the point
   coincidences are isolated, and Corollary GG applies, with multivariable Rouché counting each
   with its local degree (the remark after Proposition LSᵢ).
3. **w* Zariski dense.** If c₁, c₂ are ℚ-linearly independent modulo constants, Ax's theorem makes
   e^{c₁}, e^{c₂} algebraically independent over ℂ(z). So w*(z) ∈ E only for z in a discrete
   set, and step 2 applies at a generic ξ.
4. **w* in a coset.** Otherwise m₁c₁ + m₂c₂ is constant for a primitive m ∈ ℤ², and w*(Π)
   runs along an arc of the coset E_κ := {w^m = κ} of a 1-dimensional subtorus. Complete
   q′ := m₁q₁ + m₂q₂ to a basis q′, q″ of Π^⊥ ∩ ℤ⁴, and put χ′ := s^{q′}, χ″ := s^{q″}. The
   coincidence value of χ′ is the constant κ, and that of χ″ is a moving w″*(ξ) = e^{−c″(ξ)}.
   * *(i) Some component F of χ′^{−1}(κ) ∩ W has χ″|_F non-constant.* Then χ(F) is E_κ minus a
     finite set, so only finitely many values on E_κ are bad, and step 2 applies at a generic ξ.
   * *(ii) Otherwise* every component of χ′^{−1}(κ) ∩ W lies in a coset of T_Π, and w*(ξ) is
     omitted for generic ξ. Resolve the indeterminacy of χ as in §4b. Then χ̄^{−1}(w*(ξ)) is a
     non-empty set of boundary points, and by Lemma P the boundary curves through them have
     their rays in Π. Infinitely many values w*(ξ) occur, with disjoint fibres, so one boundary
     curve D meets infinitely many of these fibres. Then χ̄(D) is dense in E_κ: χ′ ≡ κ on D,
     χ″|_D is not constant, and v_D ∈ Π, so q″·v_D = 0.
   * At D, on the coincidence branch, q′·Z + c′ = log(χ′/κ) = κ̃(γ)u^k(1 + O(u)), and
     q″·Z = 2πiq″·δ + log χ″(h(0, γ)) + O(u). This is case (α) of Theorem LS₂ with L₂′ := q″,
     and its proof applies with the discrete group G = q″·(q′^⊥ ∩ ℤ⁴): the Kronecker condition
     becomes the equation χ″(γ₀) = w″*(ξ₀). For generic ξ₀ it has a root γ₀ ∈ D° with
     dχ″(γ₀) ≠ 0 and κ̃(γ₀) ≠ 0, since χ″(D) is cofinite in ℂ^×.
   * (ν) is replaced by (ν⁺) through Theorem LS₂⁺ and Proposition UD. (ν⁺) holds at every
     ξ₀ ∉ ℝv_D by the argument of Lemma NC(a), (b): an identity at every order would put the
     chart family, of rank 2 as its K- and L-directions ξ₀ and v_D are independent, into
     X ∩ {q′·y = −c′}, so X would lie in that rational hyperplane. ∎

* In case 4(ii) the point coincidences of Theorem BC₂(a) degenerate. The L-coefficient of the
  frozen term N^♮ is ∂_Vc(ξ₀) (the remark after Theorem BC₂), whose q′-component vanishes as c′
  is constant. So ν is tangent to f(D), the axis f₁ = 0, and Theorem BC₂(a) does not apply as
  stated. The chart of Theorem LS₂(α) needs only that the q′-row of the next-order term is not
  identically zero on the chart family.
* `num/rp2_check.py` (§5) checks case 4(ii) on X = {(y₃ − c₀)ℓ₁ = 1, y₄ℓ₂ + μ = 0} (so
  c′ = −c₀ is constant and c″ = μ/ℓ₂ is not) and W = {w₃ = e^{c₀} + (w₄ − a)w₁,
  w₂ = 1 + w₁ + w₄}, with D = {(1 + γ, e^{c₀}, γ)} over −e₁: Df is invertible on D, ν is tangent
  to f(D), and Newton finds points with |u|K ∈ [0.075, 0.12] for K up to 10⁸.
* So the rational planes left for existence are the rigid ones: w* constant on Π, that is, the
  end of X over Π_ℂ is asymptotic to an affine plane (q₁·y and q₂·y tend to constants), with w*
  attained along a positive-dimensional fibre of χ, or omitted with the transversality of
  Theorem BC₂ failing; and the planes where (E) fails (Lemmas D2₀ and G4, Proposition D2₀⁺).
  *Since then:* at a fibre containing a curve F, Proposition BC₂ᵢ (§4b) gives the points unless
  the leading direction [g] of log(χ/w*) is constant along F and misses the frozen directions
  [n(ξ)], or [n] is exceptional for [g], or n ≡ 0.

* *Correction.* The first version of this section stated Lemma H and Theorem H for real
  components too, with a Corollary H₁ allowing one odd real branch. Both used the relation of
  step 3 of Lemma H with a single fibre class, which needs Ẑ ∖ Ẑ_ℝ connected. For a dividing
  real component, a twisted cubic for instance, the relation splits into one relation per half,
  and the fibre classes of the two halves are opposite. So Corollary H₁ is withdrawn. The
  non-dividing case is Corollary H₃, and the dividing case with small branches is Corollary H₄.

* **What it changes.** For components without real points, (S) holds trivially and Ẑ ∖ Ẑ_ℝ = Ẑ
  is connected.
  * *No real points (type (N)).* Good, for free X: off real hyperplanes by Theorem H (Corollary
    H₃ if real), in one by Corollary H′, as no direction is exceptional. The degenerate ray
    contacts of Corollary W₆′, and the touching left by Proposition W₆, are no obstruction.
    Either the contacts over one ray form an arc, where Lemma W₈ applies, or the contact set is a
    finite graph and Lemma H contradicts badness. The planar rulings, whose fibres lie in A, are
    excluded by the local-degree conclusion of Lemma H.
  * *Not real, with real points.* In no real hyperplane, bad only if (S) fails at some real
    point (Theorem H) and no maximal cone is transverse to a tangent limit plane at any real
    point (Corollary H₂). At a branch with a non-real tangent plane T this means that every
    maximal cone has ξ in its span or lies in Re T, which needs ±ξ ∈ Trop(W) and makes W
    invariant under T_ξ (Lemma LIN), and then Lemma CYL gives the points unless the quotient of
    X by ℂξ is a plane. So the real points of a bad component have real tangent
    planes, met by the span of every maximal cone. In a real
    hyperplane, bad only if C′ is a plane through a real v₀ with every relevant direction on
    ℝv₀ (Corollary H′, for free X). Elsewhere the local lemmas of §§2a–2b are still the source
    of charts with density, but existence no longer depends on them.
  * *Real components.* A non-dividing one is good for free X, whatever its real points
    (Corollaries H₃ and H′). A dividing one is good if its real branches are even, with lifts
    off Trop(W) that are null-homologous in S³ ∖ Γ, and its isolated real points satisfy (S)
    (Corollary H₄), and also if an isolated real point has a transverse tangent limit plane
    (Corollary H₂). This covers a real component whose real points form a small oval near a
    direction ξ₀ with ξ₀ ∉ Trop(W) or −ξ₀ ∉ Trop(W), which Lemma E₂χ did not reach. No Gallinaro
    theorem is used.
* **What is left** (for existence, at generically reduced components, n = 4):
  * the real hyperplane case, for free X, with every relevant direction exceptional (Corollary
    H′): C′ real and hyperbolic with respect to every relevant direction, which by Corollaries
    RT, RP and RP₂ leaves only rational planes with a constant coincidence value or without (E).
    A non-real plane through a real v₀ with every relevant direction on ℝv₀ makes W invariant
    under T_{v₀} (Lemma RL), and Lemma CYL then gives the points;
  * (S) failing at a non-real component in no real hyperplane, with every branch at every real
    point having a real tangent plane T, and span σ ∩ Re T ≠ 0 for every maximal cone σ; at a
    smooth point the first non-real order k is even (Corollary H₂, Lemmas LIN and CYL). And some
    point where (S) fails is singular, or has Re g₂(p) = 0 or a cone σ ∋ ξ with
    span σ ⊆ Re T + ℝ Re g₂(p) (Corollary H₅). With Gallinaro's theorem, also s ≥ 1 at every
    real point smooth on C: each Re T lies in a rational hyperplane (Corollary GG₀);
  * ~~dividing real components in no real hyperplane, outside Corollary H₄~~: *since then*
    Corollary RT settles them, with Gallinaro's theorem (Corollary GG at s = 0, or Lemmas D2 and
    CYL). Without Gallinaro, still: an odd real branch (as every real component of odd degree
    has, a twisted cubic for instance), an even branch whose lifts meet Trop(W) or link Γ, or an
    isolated real point with ±ξ ∈ Trop(W) and no transverse tangent limit plane.
  * Even there, steps 1–4 of Theorem H still apply to a bad component. For C′ not real, step 5
    of Lemma H reads ±δ₁ deg_P(F) = Σ_Y (term of Y), over the components Y of Ẑ_ℝ that fail (S),
    for every P = P_{z₀} off the contacts. At a real direction ξ that lies in F a term is the
    local intersection number at ξ of a small disc around ξ with c_P, a combination
    Σ a_σW_σ det(σ, P) over the cones σ ∋ ξ, so it vanishes on the planes through ξ. For C′ real
    and dividing, the half relation of Corollary H₄ reads δ₊x = Σ (terms on the side of Ẑ⁺), with
    δ₊ + δ₋ = δ₁.
* `num/hrel_check.py` (§5) checks step 2 of Theorem H on a component without real points whose
  projection from e₁ is a real conic cone. The contacts over e₁ form a closed loop, the 1-cycle
  that Lemma H requires; the real covector moves along it; and Corollary FK1 gives exponential
  points there.

## 3. Omitted coincidence values

Let ξ₀ be a smooth real point of C with (E) for L := L(ξ₀) on W. Suppose the row space of L meets
ℚⁿ in a line ℚq, with q ∈ ℤⁿ primitive (s = 1).
* Normalise each equation as E_i := (Φ_i − x_i)/(2πiK)^{d_i−1}. With y = 2πiKξ₀ + Z:
  E_i = L_i·Z + c_i + (2πiK)^{−1}N_i(Z) + O(|Z|³/K²), where:
  * c_i := Φ_{i,d_i−1}(ξ₀);
  * N_i(Z) = ½Zᵀ∇²F_i(ξ₀)Z + ∇Φ_{i,d_i−1}(ξ₀)·Z + Φ_{i,d_i−2}(ξ₀) (minus x_i if d_i = 2).
* Row-reduce with A ∈ GL₂(ℂ): AE has rows
  q·Z + c_M + (2πiK)^{−1}N₁′(Z) + … and L₂′·Z + c″ + (2πiK)^{−1}N₂′(Z) + ….
  * L₂′ is defined modulo ℂq, and q·ξ₀ = L₂′·ξ₀ = 0 by Euler.
  * The coincidence value is w* := e^{−c_M}, and χ := s^q is the character.
* G := the closure of L₂′·(q^⊥ ∩ ℤⁿ) in ℂ. G is not discrete of rank one: that would put a second
  rational vector in the row space.

> **Lemma B.** χ|_W is dominant onto ℂ^×, so it omits at most finitely many values. Suppose w*
> is omitted. Then in every normal complete compactification W̄, there is a boundary curve D on
> which χ ≡ w*.
> * D lies over a ray ρ with q·v_ρ = 0.
> * Near a generic point of D, with u a transversal coordinate (D = {u = 0}) and γ a coordinate
>   along D, s = u^{v_ρ}h(u, γ) and χ = w*(1 + κ(γ)u^k + O(u^{k+1})), with k ≥ 1 and κ ≢ 0.

*Proof.*
* Dominance is Proposition BR(a). A dominant morphism from a surface to ℂ^× has cofinite image.
* χ − w* is a non-constant rational function on the complete normal surface W̄, so its zero
  divisor is a non-empty curve. Since w* is omitted on W, that curve lies in the boundary, so it
  is a union of boundary curves on which χ ≡ w*.
* Along such a D, χ has order q·v_ρ, and that order is 0 because χ|_D = w* ∈ ℂ^×.
* A normal surface is smooth at a generic point of a curve. A possible ramification along D
  replaces v_ρ by a multiple. ∎

So, near ξ₀, an omitted coincidence pushes the exponential points to a boundary curve. This
parallels Theorem LS, where the omitted value is a boundary value at a puncture.

## 4. Theorem LS₂: the log-scale chart at a boundary curve

**Notation.** Let D be as in Lemma B, and h_D(γ) := L₂′·log h(0, γ) on the universal cover D̃ of
D.
* Fix j₀ ∈ ℤ such that 2πi q·p + log w* = −c_M whenever q·p = −j₀. This is the *coincidence
  branch*.
* On it, with Z = 2πiδ + v_ρL + log h(u, γ) and δ := p − Kξ₀:
  * q·Z + c_M = log(1 + κ(γ)u^k + …), because q·v_ρ = 0;
  * L₂′·Z = 2πiL₂′·δ + (L₂′·v_ρ)L + h_D(γ) + O(u).

> **Theorem LS₂.** Assume the setting of §3 with w* omitted, h_D non-constant, and the
> non-degeneracy (ν) below.
> * **(α)** Suppose L₂′·v_ρ = 0, and the Kronecker condition holds on D: there are γ₀ ∈ D̃ and
>   g in the closure of L₂′·{p ∈ ℤⁿ : q·p = −j₀}, a coset of G, with h_D(γ₀) + c″ + 2πig = 0.
>   Then X × W has infinitely many exponential points with e^y → D. They have bounded sheet
>   offset δ and log|u| = −(1/k)log K + O(log log K).
> * **(β)** Suppose L₂′·v_ρ ≠ 0 and G is cocompact (G spans ℂ over ℝ). Normalise u so that κ ≡ 1
>   on D̃, and read h_D in that coordinate (Lemma HD below: then h_D = −(λ/k)·log Θ with Θ
>   independent of u). Suppose also that, if G is discrete, h_D is injective on an open subset
>   of D̃ whose image contains a disc of radius larger than the covering radius of 2πiG. Then
>   the same conclusion holds, with sheet offsets |δ| ≍ log K.
>
> **(ν)** On the chart family, the next-order term N₁′(Z) is not identically zero.
> * In (α), as a function of (γ, L) along Z = 2πiδ + v_ρL + log h(0, γ).
> * In (β), along the drifting family Z = 2πiδ_K + v_ρL + log h(0, γ) (step 3 below).
> * It is a generic condition. If it fails, the balance moves to the next level: Theorem LS₂⁺
>   (§4a) replaces (ν) by (ν⁺) under a condition (u-dom).

*Proof.*
1. **The equations on the coincidence branch.** With q·p = −j₀, row 1 of AE reads
   κ(γ)u^k(1 + O(u)) + (2πiK)^{−1}N₁′(Z) + O(|Z|³/K²) = 0.
   This is the log-scale balance of Theorem LS: |u|^k ≍ |N₁′(Z)|/K, so L = log u =
   −(1/k)log K + O(log log K) as long as |Z| = O(log K) and (ν) holds. Row 2 reads
   2πiL₂′·δ + (L₂′·v_ρ)L + h_D(γ) + c″ + O(u) + O(|Z|²/K) = 0.
2. **Case (α).** Row 2 does not involve L at leading order.
   * It is the Kronecker problem of Theorem K on the curve D, with h_D in place of h and G in
     place of H. Its hypothesis is the Kronecker condition.
   * Step 2 of Theorem K chooses p with q·p = −j₀, |p − Kξ₀| bounded, and 2πiL₂′·p + h_D(γ₀) + c″
     arbitrarily small. Here L₂′·p = L₂′·δ.
   * Rouché in γ (h_D non-constant) solves row 2 near γ₀. Rouché in u (step 6 of Theorem LS)
     solves row 1. Since row 2 does not depend on u at leading order, the two Rouché steps
     combine into a two-variable Rouché argument for the map (u, γ) ↦ (row 1, row 2).
3. **Case (β): drifting sheets.** Let L*_K be the predicted value of L from row 1.
   * By cocompactness there are lattice vectors δ_K, with q·(Kξ₀ + δ_K) = −j₀ and
     |δ_K| = O(log K), such that 2πiL₂′·δ_K = −(L₂′·v_ρ)L*_K − h_D(γ₀) − c″ + r_K.
     * Here |r_K| is at most the covering radius of 2πiG. If G is dense, |r_K| is arbitrarily
       small.
     * |δ_K| = O(log K) because two ℝ-independent elements of G give a lattice in ℂ, and a
       bounded set of further elements is ε-dense in a fundamental domain.
   * Row 2 then reads h_D(γ) − h_D(γ₀) + (L₂′·v_ρ)(L − L*_K) − r_K + o(1) = 0.
   * By the disc hypothesis, or by the smallness of r_K when G is dense, this has a solution
     γ = γ(L) near some γ₁ with h_D(γ₁) = h_D(γ₀) + r_K. It depends holomorphically on L, for
     |L − L*_K| small.
   * Substituting into row 1 leaves one equation in u. Z = O(log K), so N₁′(Z) is a quadratic
     polynomial in quantities of size O(log K), non-zero by (ν).
   * Step 6 of Theorem LS applies. On its circles L varies by O(ϱ), so γ(L) and N₁′ vary
     slowly.
   * Here the normalisation κ ≡ 1 is used. In another coordinate row 1 reads κ(γ(L))u^k, and on
     a circle its winding is governed by d/dL[kL + log κ(γ(L))] = k − λ(log κ)′/h_D′, not by k.
     That vanishes identically when Θ is constant (Lemma HD, Example HD).
   * L*_K depends on δ_K only through log N₁′, which changes by O(1/log K) when δ_K moves by
     O(1). So the choice of δ_K is consistent up to an error absorbed by γ.
4. **Conclusion.** The zero (u_K, γ_K) gives the exponential point
   y_K = 2πi(Kξ₀ + δ_K) + v_ρ log u_K + log h(u_K, γ_K), with e^{y_K} → D. ∎

**When the boundary data are constant (Lemma HD).** Theorem LS₂ needs a non-constant function on
D̃: h_D in case (α), and in case (β) the function that the normalisation κ ≡ 1 makes of h_D.
* *Correction.* The first version of (β) asked only that h_D be non-constant, in an arbitrary
  transversal coordinate u. That is not enough. In case (β) the two rows can combine into one
  condition on the sheet alone, and the chart then has points only where an arithmetic condition
  holds (Example HD below).
* The numerical check `num/ls2_check.py` has κ constant, so it is in the normalised form and is
  unaffected. So are Propositions Z_LS₂β and Z_LS₂ι, which assume (D-free): by (c) below, (D-free)
  implies the non-degeneracy.

> **Lemma HD (constant boundary data) [P].** In the setting of Theorem LS₂:
> * κ has no zeros on D°. In case (β), Θ := κ·e^{−kh_D/λ} on D̃ does not depend on the choice
>   of u, and in the coordinate with κ ≡ 1, h_D = −(λ/k)·log Θ.
> * Let R_D ⊆ v_ρ^⊥ ∩ ℤⁿ be the lattice of the μ with s^μ constant on D, and R̂_D ⊆ ℤⁿ × ℤ that
>   of the (μ, m) with μ·v_ρ + mk = 0 such that s^μ(χ/w* − 1)^m restricts to a constant on D.
>   So q ∈ R_D and (q, 0) ∈ R̂_D. At a corner P of D, on the boundary curve D_P over ρ_P, put
>   λ_P := L₂′·v_{ρ_P}, and let k_P be the order of χ − w* along D_P (k_P = 0 unless χ ≡ w*
>   on D_P).
>
> Then:
> * **(a)** In case (α), h_D is constant iff λ_P = 0 at every corner, iff L₂′ ∈ ℂR_D. Then
>   rank R_D ≥ 3.
> * **(b)** In case (β), Θ is constant iff kλ_P = k_Pλ at every corner, iff
>   (−kL₂′/λ, 1) ∈ ℂR̂_D. Then rank R_D ≥ 2.
> * **(c)** So under (D-free) (Proposition Z_LS₂β) neither happens. If D embeds in the orbit O_ρ,
>   as for schön W in its tropical compactification, and n = 4, then (a) never happens, and (b)
>   happens only if D is a coset of a 1-dimensional subtorus of O_ρ, that is, only if the star
>   of v_ρ in Trop(W) is a plane.
> * **(d)** Let C′ be the component of C through ξ₀, with C′_ℝ Zariski dense in C′. Suppose that
>   the case and the constancy of (a), respectively (b), hold at every ξ in a non-empty open
>   subset of C′_ℝ. (D, q, w* and k do not depend on ξ.) Then C′ + V = C′, where V is the complex
>   span of the rational space R^⊥, with R := R_D in case (a) and R := π(R̂_D) in case (b), π the
>   projection to ℤⁿ. In case (a), v_ρ ∈ V. In case (b), v_ρ ∉ V; V ≠ 0 if D embeds in O_ρ; and
>   for n = 4, C′ is the plane ℂξ₀ + V.

*Proof.*
* *κ has no zeros on D°.* Write χ − w* = w*u^k g(u, γ), so that g(0, γ) = κ(γ). If κ(γ₁) = 0 for
  some γ₁ ∈ D°, then the zero set of g is a curve through (0, γ₁) other than D. Its points off D
  lie in W, and χ = w* there, but w* is omitted.
* *Θ does not depend on u.* Let u = ũf(γ) with f holomorphic and non-vanishing. Then
  s = ũ^{v_ρ}·f^{v_ρ}h(ũf, γ), so h̃_D = h_D + λ log f, and κ̃ = κf^k. Hence
  κ̃e^{−kh̃_D/λ} = κe^{−kh_D/λ}. The choice f := κ^{−1/k} on D̃ gives κ̃ ≡ 1 and h̃_D = −(λ/k)log Θ.
* *Residues.* d log Θ, and dh_D in case (α), are meromorphic 1-forms on the complete curve D̄,
  with at most simple poles, at the corners. Near a corner P take the coordinates (u₁, u₂) of
  Lemma C. So u₁ is a transversal coordinate, γ := u₂ is a coordinate on D, κ = κ̂(0, γ)γ^{k_P},
  and h_D = λ_P log γ + (holomorphic). So the residue at P is λ_P in case (α), and k_P − kλ_P/λ
  in case (β).
* *Constancy and the lattices.* In case (β), log Θ = ℓ̂·log ẑ along D. Here ℓ̂ := (−kL₂′/λ, 1),
  and ẑ is the restriction to D of the functions s^μ(χ/w* − 1)^m with μ·v_ρ + mk = 0, a map from
  D° to a torus of dimension n. This makes sense because ℓ̂·(v_ρ, k) = 0.
  * If ℓ̂ ∈ ℂR̂_D, then log Θ is constant, so its residues vanish.
  * If the residues vanish, then ℓ̂ annihilates the order vectors of ẑ at all corners. These
    vectors are rational, so their annihilator is spanned by rational vectors (μ, m). For those,
    ẑ^{(μ,m)} has no zeros or poles on D̄, so it is constant: (μ, m) ∈ R̂_D. Hence ℓ̂ ∈ ℂR̂_D.
  * Case (α) is the same, with L₂′ in place of ℓ̂ and R_D in place of R̂_D. Here L₂′·v_ρ = 0.
* *Ranks.*
  * (a) If rank R_D ≤ 2, then R_D ⊗ ℚ ⊆ ℚq + ℚμ for some μ. So L₂′ ∈ ℂq + ℂμ, and the row space
    ℂq + ℂL₂′ is rational: s = 2, a contradiction.
  * (b) Suppose R_D ⊗ ℚ = ℚq. Two elements of R̂_D with m ≠ 0 have an integer combination with
    m = 0, which lies in R_D. So R̂_D ⊗ ℚ is spanned by (q, 0) and one (μ₁, m₁). Then ℓ̂ ∈ ℂR̂_D
    gives L₂′ ∈ ℂq + ℂμ₁, and again s = 2.
* *(c).* (D-free) says R_D ⊗ ℚ = ℚq. If D ⊆ O_ρ ≅ (ℂ^×)^{n−1}, then D lies in a coset of the
  subtorus of O_ρ cut out by R_D. That subtorus has dimension n − 1 − rank R_D, at least 1 since
  D is a curve, so rank R_D ≤ n − 2.
  * For n = 4 this excludes (a), and in (b) it forces rank R_D = 2: D is a coset of a
    1-dimensional subtorus.
  * Then in_{v_ρ}(W) = T_ρ·D is a coset of a 2-dimensional subtorus. Its tropicalization, the star
    of v_ρ in Trop(W), is a plane.
* *(d).* In case (a), L₂′(ξ) ∈ ℂR_D for ξ in the open set, so the conormal space
  N_ξ := ℂq + ℂL₂′(ξ) lies in ℂR. In case (b), ℓ̂(ξ) ∈ ℂR̂_D gives L₂′(ξ) ∈ ℂπ(R̂_D), and
  q ∈ π(R̂_D), so again N_ξ ⊆ ℂR.
  * The condition N_ξ ⊆ ℂR is algebraic in ξ and holds on a Zariski-dense subset of C′, hence on
    C′. So V ⊆ T_ξC′ at every smooth point of C′, and translation by V preserves C′, as in Lemma
    D2(b).
  * v_ρ ∈ V in case (a), because R_D ⊆ v_ρ^⊥. In case (b), v_ρ ∉ V, because L₂′(ξ) ∈ ℂR and
    L₂′(ξ)·v_ρ = λ ≠ 0.
  * If D embeds in O_ρ, the image of ẑ is a curve, since it maps onto D. So rank R̂_D ≤ n − 1, and
    V ≠ 0.
  * For n = 4, rank R = 2 would make N_ξ = ℂR rational (s = 2). So rank R = 3, and V is a line.
    An irreducible cone of dimension 2 that is invariant under translation by a line V is the
    plane ℂξ₀ + V. ∎

*Remarks.*
* **When the degeneracy matters.** If the constancy holds only on a proper analytic subset of
  C′_ℝ, then nearby points ξ are non-degenerate, and Theorem LS₂ applies there whenever its other
  hypotheses do. So by (d) the degeneracy matters only on cylinders C′ + V = C′ with V rational.
  By (c), for n = 4 and schön W it also needs a flat star of v_ρ, and it never occurs in case (α).
* **A neighbour takes over.** In case (b), let Θ be constant and D·D < 0. By Lemma DD (§4a) some
  corner has k_P > 0. So D_P is a coincidence curve, with λ_P = k_Pλ/k ≠ 0: case (β) again, with
  the same G. Theorem LS₂(β) applies at D_P when Θ is not constant there, as in Example HD.
* **What is left** (n = 4, schön W): connected configurations of coincidence curves on all of
  which Θ is constant, and with no other coincidence curve through their corners.
  * Each such curve is a coset, by (c), so it has two corners. A closed cycle of them is
    impossible: along it the orders k_i satisfy the recursion of the rays (Lemma DD and the
    balancing identity of Corollary BC), so k_i = ℓ(v_i) for a linear form ℓ on the plane of the
    rays, and ℓ cannot be positive on all rays of a complete planar fan.
  * So it is a chain D₁, …, D_m. Its end corners lie on curves E₀, E_{m+1} with χ ≢ w* and, by
    (b), λ = 0 there. Its rays v_{E₀}, v₁, …, v_m, v_{E_{m+1}} sweep a closed half-plane of a
    rational plane Π ⊆ q^⊥ inside Trop(W), and L₂′ restricted to Π is a multiple of ℓ, which
    vanishes on its boundary line.
  * For n ≥ 5, also case (a) with rank R_D ≥ 3, and case (b) without a flat star.

**Example HD (the gap is real).** Take n = 4, τ ∉ ℝ, β ≠ 1 and c₁′, c₂′ ≠ 0, and
* X: Φ₁ = y₃y₂ + c₁′ and Φ₂ = (y₁ + y₂ − τy₄)(y₂ + βy₁) + c₂′;
* W: s = (s₁, s₂, 1 + s₁s₂, 1 + s₁(1 + s₂)), with (s₁, s₂) ∈ (ℂ^×)² off the curves s₃ = 0 and
  s₄ = 0.

Then:
* ξ₀ = (−1, 1, 0, 0) is a smooth point of C, with rows q = e₃ and L₂′ = (1, 1, 0, −τ), so s = 1.
  χ = s₃ = 1 + s₁s₂ omits w* = 1 on W, and the coincidence branch is p₃ = 0.
* At D = {s₁ = 0}, with u = s₁ and γ = s₂: κ = γ, h_D = log γ and λ = 1. So this is case (β),
  with G = ℤ + τℤ a lattice. h_D maps D̃ onto ℂ injectively, and N₁′ = c₁′ + O(u), so (ν) holds.
  All hypotheses of the first version of Theorem LS₂(β) hold. But Θ = γ·e^{−log γ} = 1.
* **The chart at D has finitely many points when Re τ is badly approximable.** On the branch
  p₃ = 0, row 2 gives s₁s₂ = e^{2πiτp₄}·s₄^τ·e^{−c₂′/(y₂+βy₁)}, and row 1 gives
  log(1 + s₁s₂) = −c₁′/y₂. So every point of the chart with γ in a compact subset of D° satisfies
    ω := −c₁′e^{−2πiτp₄}/y₂ = 1 + O(1/K), with K := |y₂|/2π.
  * |ω| = 1 + O(1/K) forces K ≍ e^{2π Im(τ)p₄}, so p₄ → ∞ along any infinite set of points.
  * arg ω = O(1/K), with arg y₂ = ±π/2 + O(1/K), forces 2πRe(τ)p₄ ≡ arg(−c₁′) ∓ π/2 modulo 2π, up
    to O(1/K). Take arg(−c₁′) = π/2. Then ‖2Re(τ)p₄‖ = O(e^{−2π Im(τ)p₄}).
  * For Re τ = √2, ‖2√2·p₄‖ ≥ c/p₄ with c > 0. So only finitely many p₄ occur, and each gives
    boundedly many points. Theorem LS₂(β) as first stated claimed infinitely many.
  * For Re τ = 0 the arithmetic condition holds for every p₄. The chart then has one point for
    each p₄, at the scales K ≈ |c₁′|e^{2π Im(τ)p₄}/2π, a geometric sequence. So the points of a
    chart with Θ constant are governed by the arithmetic of τ and c₁′, not by the drift.
* **The corrected theorem applies at a neighbour.** The corner γ = 0 of D lies on D′ := {s₂ = 0},
  which is also a coincidence curve: k_P = 1 = λ_P there, as (b) requires.
  * With u′ = s₂ and γ′ = s₁: κ′ = γ′, λ′ = 1 and h_{D′} = log γ′ − τ log(1 + γ′). So
    Θ′ = (1 + γ′)^τ is not constant, and the normalised h_{D′} is −τ log(1 + γ′).
  * Around log(1 + γ′) = 3.2 + 3.1i it is injective on a disc whose image has radius about 7.2,
    more than the covering radius 3.5 of 2πiG. So the disc hypothesis holds.
* **Numerics** (`num/hd_check.py`, output `num/hd_check.out`), with β = 0.3, c₁′ = −0.7i and
  c₂′ = 0.4 + 0.3i.
  * *Part 1A*, τ = √2 + 0.8i, at D. For p₄ = 1, …, 14 the predicted points have
    |ω − 1| between 0.09 and 22, while 1/K ≤ 0.06. Newton's method finds no chart point. (For
    p₄ = 1 it converges to a point with |u| = 0.27, far from D.)
  * On the curve {Φ₂ = 0}, with p₄ = 10 and K = 7.5·10²⁰, K·(row 1) equals
    −0.0676 + 0.0544i at six points γ of a circle, constant to 6·10⁻²³. So row 1 does not see γ.
  * *Part 1B*, τ = 0.8i, at D. Newton converges for every p₄ = 1, …, 14, at K from 17 to
    4·10²⁹ in ratios e^{1.6π} ≈ 152, with |u| ≍ 1/K and residuals ≤ 2·10⁻⁷¹.
  * *Part 2*, τ = √2 + 0.8i, at D′. The drifting sheets of Theorem LS₂(β) give a point for every
    K = 10², …, 10³⁰. The X-equations hold to 7·10⁻⁷¹, e^y lies on W to 2·10⁻⁷⁰, and
    log(|ũ|K) = −2.1946 = log(|c₁′|/2π), where ũ := u′γ′ is the normalised coordinate.

**Attained but exceptional coincidence values (Proposition LSᵢ).** When w* is attained, Corollary
GG applies at a component F of χ^{−1}(w*) on which χ is a submersion somewhere, and for s = 1 it
needs no more than h_F non-constant (Remark GG₁ of `BOUNDARY_EAC.md`). What is left of the
exceptional set B is a fibre that is non-reduced along every component. There the chart is
Theorem LS₂(α) with an interior curve in place of D.

> **Proposition LSᵢ (non-reduced fibres of the coincidence character) [P].** Assume the setting of
> §3 with w* attained, and let F be a component of χ^{−1}(w*) along which χ − w* vanishes to order
> k ≥ 2. Near a generic point of F take coordinates (t, γ) on W with F = {t = 0}, so that
> χ = w*(1 + κ(γ)t^k + O(t^{k+1})) with κ ≢ 0, and put h_F(γ) := L₂′·log s(0, γ) on F̃. Suppose
> h_F is non-constant and (ν) holds on the chart family. Then X × W has infinitely many
> exponential points, with e^y tending to a point of F and |t| ≍ K^{−1/k}.

*Proof.* This is Theorem LS₂(α) with u := t and v_ρ := 0. On the coincidence branch,
q·Z + c_M = log(χ/w*) = κt^k + O(t^{k+1}), and L₂′·Z = 2πiL₂′·δ + h_F(γ) + O(t), with no λL
term. So steps 1 and 2 of Theorem LS₂ apply, case (α). Their Kronecker condition holds by the
trichotomy of Remark GG₁, since h_F is non-constant. ∎

* Under (ν⁺) instead of (ν), Theorem LS₂⁺ and Proposition UD apply in the same way.
* h_F constant is the interior form of Lemma HD(a): L₂′ ∈ ℂR_F for the lattice R_F of characters
  constant on F, of rank at least 3. For n = 4 that forces F to be a coset of a 1-dimensional
  subtorus.
* For s = 2 the limit system is h(γ) = 0 at a point coincidence P. If P is an isolated zero of
  h, multivariable Rouché counts it with its local degree, as in Corollary KS₂, whether or not χ
  is étale there. So only positive-dimensional fibres of χ inside W remain exceptional.
  *Since then:* Proposition BC₂ᵢ (§4b) is the chart at such a fibre.

**Case (γ): no solutions over compact parts of D.** Suppose G ⊆ ℝa is contained in a real line
and L₂′·v_ρ ≠ 0. This happens for example when C is defined over ℝ and L is real, and for every
s = 1 coincidence when n = 3.
* Then L₂′|_{q^⊥} = a·r with r real, and L₂′·v_ρ = a(r·v_ρ).
* Dividing row 2 by a and taking real parts gives
  (r·v_ρ)·log|u| + Re((h_D(γ) + c″)/a) = o(1),
  because 2πi r·δ is purely imaginary.
* So over compact parts of D the chart has no solutions. The logarithmic term can be balanced
  only by letting γ run into a corner of D. This is done next.

### 4a. The corner chart

Let P_c be a **corner** of D̄: a point where D̄ meets another boundary curve D′, over a ray ρ′,
with σ = cone(v_ρ, v_{ρ′}) ⊆ Trop(W).
* Assume P_c is **regular**: W̄ is smooth at P_c, with coordinates (u₁, u₂), D = {u₁ = 0} and
  D′ = {u₂ = 0}.
* Assume also that s = u₁^{v_ρ}u₂^{v_{ρ′}}h(u₁, u₂), with h holomorphic and non-vanishing near 0.
  This holds for schön W. It also holds at every crossing point of the boundary of an snc
  compactification of any W (Lemma NS(a), `END_ROUCHE_GENERAL.md` §3(c)). All corner arguments
  below can be read there.

> **Lemma C.** At a regular corner of a curve D with χ ≡ w*:
> * q·v_{ρ′} = 0;
> * χ − w* = u₁^k u₂^{k′}κ̂(u₁, u₂) with κ̂(0, 0) ≠ 0, k ≥ 1 and k′ ≥ 0. Here k′ > 0 exactly when
>   χ ≡ w* on D′ as well.

*Proof.*
* χ = u₂^{q·v_{ρ′}}h^q, since q·v_ρ = 0, and χ(0, u₂) ≡ w*. Since h is holomorphic and
  non-vanishing, q·v_{ρ′} = 0.
* By Lemma B the zero set of χ − w* lies in the boundary, which near P_c is D ∪ D′. ∎

Put λ := L₂′·v_ρ and λ′ := L₂′·v_{ρ′}. Both are well defined, because v_ρ and v_{ρ′} lie in q^⊥.
Put ζ := λ/λ′ and Λ := k − k′ζ.

> **Theorem LS₂c (corner chart).** Assume the setting of §3 with w* omitted, a regular corner
> P_c of D as above, and λ′ ≠ 0. Assume:
> * **(CC)** Re(1/Λ) > 0 and Re(ζ/Λ) < 0;
> * **(ν)** the next-order term N₁′ is not identically zero along the chart family (step 3 below).
>
> Then X × W has infinitely many exponential points y_K, one for each large K, with
> e^{y_K} → P_c and
> (Re log u₁, Re log u₂) = log K·(−Re(1/Λ), Re(ζ/Λ)) + O(log log K).
> * No Kronecker condition on the sheet is needed. Every p with q·p = −j₀ and |p − Kξ₀| bounded
>   gives a solution.
> * **In case (γ)**, ζ = (r·v_ρ)/(r·v_{ρ′}) is real, and (CC) is the **sign condition**
>   (r·v_ρ)(r·v_{ρ′}) < 0, for every k′. With t := −ζ > 0, the rates are θ₁ = 1/(k + k′t) and
>   θ₂ = t/(k + k′t).

*Proof.*
1. **The equations on the log-cover of the corner.**
   * Exactly as for the ends of Theorem E_m, exp⁻¹(W) near P_c contains
     y = 2πip + v_ρL₁ + v_{ρ′}L₂ + log h(e^{L₁}, e^{L₂}), with Re L_i ≪ 0.
   * Take p with q·p = −j₀ and |p − Kξ₀| ≤ C, and put Z := y − 2πiKξ₀. By Lemma C, the two rows
     of §3 read
     κ̂(0,0)·e^{kL₁+k′L₂}(1 + O(|u|)) + (2πiK)^{−1}N₁′(Z) + O(|Z|³/K²) = 0,
     λL₁ + λ′L₂ + B + O(|u|) + O(|Z|²/K) = 0,
     where B := 2πiL₂′·δ + L₂′·log h(0) + c″ is bounded.
2. **Solve row 2 for L₂.**
   * Row 2 involves L₂ linearly, with coefficient λ′ ≠ 0, plus corrections that depend on L₂
     only through u₂ = e^{L₂} and through Z/K.
   * So for large K it has a holomorphic solution L₂ = ℓ₂(L₁) = −ζL₁ − B/λ′ + o(1). This holds on
     the region where Re L₁ and Re ℓ₂(L₁) are ≪ 0, |L₁| = O(log K), and ℓ₂(L₁) = O(log K).
3. **Row 1 becomes one equation in L₁.**
   * kL₁ + k′ℓ₂(L₁) = ΛL₁ + B′ + o(1), with B′ := −k′B/λ′.
   * So row 1 reads κ̂(0,0)e^{ΛL₁+B′}(1 + o(1)) + (2πiK)^{−1}ν(L₁)(1 + o(1)) = 0, where
     ν(L₁) := N₁′(2πiδ + v_ρL₁ + v_{ρ′}ℓ₂(L₁) + log h). Up to o(1), ν is a polynomial of degree ≤ 2
     in L₁, not identically zero by (ν).
4. **Rouché.**
   * The comparison roots L₁⁰ = Λ^{−1}[log(−e^{−B′}ν(L₁⁰)/(2πiKκ̂(0,0))) + 2πim] are simple, and
     spaced 2π/|Λ| apart.
   * L₁⁰ = −log K/Λ + O(log log K). So Re L₁⁰ = −Re(1/Λ)log K + O(log log K), and
     Re ℓ₂(L₁⁰) = Re(ζ/Λ)log K + O(log log K). By (CC) both tend to −∞, so the point stays in the
     corner chart, and all corrections are o(1).
   * Step 6 of Theorem LS, with e^{ΛL₁} in place of u^k, gives a zero L₁ near L₁⁰ for every large
     K. With L₂ = ℓ₂(L₁) this is an exponential point.
5. **Distinctness.** |y_K| ≥ 2πK|ξ₀| − O(log K), so different K give different points.
6. **Case (γ).** ζ is real. If ζ < 0, then Λ = k − k′ζ > 0, and both inequalities of (CC) hold.
   If ζ > 0, they cannot both hold. ∎

**Geometric meaning.**
* The points satisfy Re y ≈ v_ρRe L₁ + v_{ρ′}Re L₂ = −θ₁log K·v_*, with v_* := v_ρ + tv_{ρ′} in the
  relative interior of σ, and r·v_* = 0 in case (γ).
* So the points run to infinity along the direction in σ where the real constraint
  r·Re y = O(1) holds.
* t = −(r·v_ρ)/(r·v_{ρ′}) is usually irrational. Then v_* is not a ray of any rational fan,
  and no refinement turns the corner chart into case (α).
* If t is rational, blowing up the corner makes v_* a ray. The chart is then case (α) at the
  exceptional curve, where L₂′·v_* = 0.

> **Corollary BC (when a corner works).** Let W̄ be a smooth complete compactification,
> transverse to the toric strata. Let D be a curve over ρ with χ ≡ w*, with corners on the curves
> over rays ρ_j, m_j of them on the j-th. Then
>   Σ_j m_j v_{ρ_j} = −(D·D)·v_ρ.
> In case (γ), suppose D·D ≥ 0. Then some corner satisfies the sign condition, unless D·D = 0 and
> r·v_{ρ_j} = 0 for every j.

*Proof.*
* For m ∈ ℤⁿ, transversality gives div(χ^m)|_{W̄} = Σ_{ρ″} (m·v_{ρ″})·W̄_{ρ″}, with
  W̄_{ρ″} := W̄ ∩ D_{ρ″}.
* Restrict to D, where the degree is 0. The terms are W̄_{ρ_j}·D = m_j, and W̄_ρ·D = D·D, because
  the other components of W̄_ρ are disjoint from D. So Σ_j m_j(m·v_{ρ_j}) + (m·v_ρ)(D·D) = 0 for
  all m.
* Now apply r: Σ_j m_j(r·v_{ρ_j}) = −(D·D)(r·v_ρ). If D·D ≥ 0, the left side has the sign of
  −(r·v_ρ), or is 0. ∎

* ~~*Example.* For a generic plane W ⊆ (ℂ^×)³, W̄ = ℙ² and the boundary curves are four lines with
  D·D = 1. So in case (γ) some corner always works.~~ *Correction:* a generic plane has no
  coincidence curves at all. By Lemma Q below, a character that omits a value keeps one sign on
  every 2-cone of Trop(W), and on the six 2-cones of a tropical plane that forces q = 0. In fact
  D·D ≥ 0 means D·D = 0 for a coincidence curve (Lemma DD).
* *When D·D < 0* (for example after blowing up corners) the sign condition can fail at every corner
  of D. ~~Then the chart family near ξ₀ gives nothing, and other ξ₀ or other components of C must
  take over.~~ It cannot fail at every corner of **every** coincidence curve: Theorem GC below.
* ~~Deciding when some chart works is the remaining global question (§6).~~ For case (γ) this is
  now Theorem GC.

> **Lemma DD (coincidence curves are not positive) [P].** Let W̄ be smooth and complete with snc
> boundary, and suppose χ extends to a morphism W̄ → ℙ¹ (for schön W this is Lemma Q below).
> Then every coincidence curve D satisfies
>   k_D·(D·D) = −Σ_P k_P,
> the sum over the corners P of D, where k_P is the order of χ − w* along the boundary curve
> through P (0 if χ ≢ w* there). In particular D·D ≤ 0, with equality iff no other coincidence
> curve meets D.

*Proof.* t := χ/w* − 1 is a morphism W̄ → ℙ¹. It has no zeros or poles on W, since w* is omitted
and χ is regular and non-vanishing there. So its zero divisor is Σ_E k_E·E over the coincidence
curves E, and its polar divisor consists of boundary curves on which χ = ∞. These do not meet D,
since t is a morphism. Restricting div(t) to D, where its degree is 0, gives
k_D(D·D) + Σ_P k_P = 0, as the corners are transverse. ∎

* With the balancing identity, Σ_P(kλ_P − k_Pλ) = 0: the residues of d log Θ in Lemma HD sum to
  zero, as they must.
* So Corollary BC applies to a coincidence curve only when D·D = 0. Then no corner of D lies on
  another coincidence curve, and Σ_j m_j v_{ρ_j} = 0.

**The global argument for case (γ).** Using the second character s^r for rational r forces a good
corner to exist. A polyhedral density argument then covers every real r.

> **Lemma Q (an omitted value splits the tropical surface).** Let W be a free schön surface, and
> suppose χ₁ = s^q omits w* ∈ ℂ^× on W. Then:
> * q does not change sign on any 2-dimensional cone of Trop(W): each such cone lies in {q ≥ 0}
>   or in {q ≤ 0};
> * χ₁ extends to a morphism W̄ → ℙ¹;
> * χ₁^{−1}(w*) is exactly the union of the coincidence curves D₁, …, D_k, the boundary curves on
>   which χ₁ ≡ w*.

*Proof.*
* **No sign change.**
  * Suppose q·v_ρ > 0 > q·v_{ρ′} on a cone σ = cone(v_ρ, v_{ρ′}). Toric blow-ups at the corner
    P_σ produce an exceptional curve E over v_E = av_ρ + bv_{ρ′} with a, b > 0 and q·v_E = 0.
  * On E ≅ ℙ¹, χ₁|_E is a non-constant monomial times the unit h(P_σ)^q. So it takes the value
    w* at some point ζ₀ of E away from the strict transforms of D_ρ and D_{ρ′}, with
    ∂_ζχ₁(ζ₀) ≠ 0.
  * Near ζ₀ the only boundary curve is E. So the smooth curve {χ₁ = w*} through ζ₀, which is
    transverse to E, enters W. This contradicts the omission.
* **No indeterminacy.** The indeterminacy points of χ₁ are the corners where q changes sign, and
  there are none.
* **The fibre over w*.** χ₁^{−1}(w*) is a fibre of a non-constant morphism from an irreducible
  surface to ℙ¹, so it has pure dimension 1. It does not meet W, so it is a union of boundary
  curves. ∎

> **Theorem GC (good corners in case (γ)).** Assume the setting of §3: a smooth real point ξ₀, (E)
> for L(ξ₀), s = 1, and w* omitted. Assume case (γ), so that L₂′ ≡ a·r modulo q with r real, and
> that W is schön. Then one of the following holds:
> * some coincidence curve D has r·v_D = 0, which is case (α) of Theorem LS₂ at D;
> * some corner of some coincidence curve satisfies the sign condition (r·v_D)(r·v′) < 0, so
>   Theorem LS₂c applies there, given (ν).
>
> No condition on D·D is needed.

*Proof.*
1. **(E) means r ∉ N_q.** Put N_q := {r ∈ ℝⁿ : dlog s^q ∧ (r·dlog s) ≡ 0 on W}, a linear
   subspace. (E) for L = (q; L₂′) says exactly that q·dlog s ∧ L₂′·dlog s ≢ 0 on W. Since
   L₂′ ≡ a·r modulo q, this says r ∉ N_q. Also N_q ≠ ℝⁿ: otherwise every dlog s_j would be
   parallel to dlog s^q on the surface W, but the dlog s_j span T*W.
2. **Rational r.** Let r ∈ ℚⁿ, r ∉ N_q, with r·v_{D_i} ≠ 0 for every coincidence curve D_i. Then
   χ := (s^q, s^r): W → (ℂ^×)² is dominant.
   * Resolve its indeterminacy at boundary points. The result χ̃: W̃ → (ℙ¹)² is proper and
     dominant, so surjective.
   * Take c ∈ ℂ^×. A preimage of (w*, c) is a boundary point with χ₁ = w*. By Lemma Q it lies on
     the total transform of ∪D_i.
   * On the strict transform of D_i, s^r has order r·v_{D_i} ≠ 0, so it equals 0 or ∞ there.
   * On an exceptional curve over a point of D_i where s^r is determinate, s^r is constant, equal
     to 0 or ∞.
   * So the preimage lies on an exceptional curve over a corner of some D_i at which s^r is
     indeterminate, that is, where r changes sign strictly. That corner is good.
3. **Real r.** Let B be the set of real r for which no corner of any coincidence curve has
   strictly opposite signs.
   * B is a finite union of rational polyhedral cones, since it is cut out by finitely many sign
     conditions on the rational vectors v.
   * By step 2, the rational points of B lie in N_q ∪ ⋃_i v_{D_i}^⊥.
   * The relative interior of a rational polyhedral cone has rational points. A convex cone inside
     a finite union of subspaces lies in one of them. So every cone of B lies in N_q or in some
     v_{D_i}^⊥, and B ⊆ N_q ∪ ⋃_i v_{D_i}^⊥.
   * Apply this to r = r(ξ₀). It is not in N_q, by step 1. So either r·v_{D_i} = 0 for some i,
     or r ∉ B. ∎

*Remarks.*
* Corollary BC is the single-curve version of the same fact: when D·D ≥ 0 the good corner is
  on D itself, and for every r. (By Lemma DD, D·D ≥ 0 means D·D = 0.)
* In the first alternative, case (α) at D in case (γ), the Kronecker condition of Theorem LS₂(α)
  holds as soon as r is not orthogonal to every corner ray of D. Indeed balancing gives
  Σ_j m_j(r·v_{ρ_j}) = −(D·D)(r·v_D) = 0, so the corner rays of D carry both signs of r.
  * Then Re(h_D/a) tends to +∞ at one corner and to −∞ at another, and every level set is
    nonempty.
  * Along a level set, Im(h_D/a) takes every value on the universal cover, because it winds
    around a corner with r·v ≠ 0. So the coset condition holds whether G is dense or discrete in
    its line.
  * If r is orthogonal to the whole star of D, then Re(h_D/a) is bounded and harmonic off the
    corners, hence constant, and h_D is constant. This is a degenerate case. *Since then* (Lemma
    HD(a)): it needs rank R_D ≥ 3, so it never occurs for n = 4 with D in its orbit O_ρ.
* **What is left of case (γ).** Failure of (ν), non-schön W, and h_D constant (by Lemma HD(a),
  only for n ≥ 5 or for D not embedded in O_ρ). *Since then:*
  failure of (ν) is Theorem LS₂⁺ below, under (ν⁺), and (u-dom) is dropped by Proposition UD
  there. Non-schön W is Lemma NS
  (`END_ROUCHE_GENERAL.md` §3(c)). On an snc compactification W̃, the toric blow-ups at a corner
  in the proof of Lemma Q are weighted blow-ups of the crossing point. The resolution of
  indeterminacy in step 2 of Theorem GC is unchanged. So Lemma Q and Theorem GC hold with the
  boundary curves and crossings of W̃.

**When the next-order term cancels (Theorem LS₂⁺).** Theorems LS₂, LS₂c and BC₂ balance the
coincidence function against the next-order term N₁′(Z)/K, and need (ν): N₁′ ≢ 0 along the chart
family. When N₁′ vanishes identically there, the balance moves one or more K-adic levels deeper.

**The expansion.**
* Delete the u-terms, that is, replace log h(u) by log h(0) in Z.
* Solve the rows other than the coincidence rows exactly on the chart family, by the implicit
  function theorem: the second row for γ (LS₂) or for L₂ (LS₂c); for BC₂ there are none.
* Each X-row is a polynomial in K and Z, so the solution has an expansion in powers of 1/K with
  coefficients polynomial in the logarithmic variables, convergent while |L|²/K is small.
* Substituting it into the row-reduced coincidence row (or rows) gives

    f(x) + Σ_{j≥1} (2πiK)^{−j} ν_j(L) = 0,

  where f is the coincidence function of the chart (κu^k, κ̂u₁^ku₂^{k′} or f of Lemma P), and ν_j
  is a polynomial in L of bounded degree e_j.
* ν₁ is N₁′ (resp. N^♮) on the chart family, so (ν) says ν₁ ≢ 0.

> **Theorem LS₂⁺ (cancellation) [P].** Assume the setting of Theorem LS₂(α), LS₂(β), LS₂c or
> BC₂, with (ν) replaced by:
> * **(ν⁺)** some ν_j ≢ 0 on the chart family. Let j₀ be the least such j.
> * **(u-dom)** the deleted u-terms are negligible at depth j₀:
>   * j₀ < k/(k − 1) at a coincidence curve of order k (automatic for k = 1);
>   * j₀θ_i > j₀ − 1 for i = 1, 2 at a corner, where (θ₁, θ₂) are the rates of Theorem LS₂c;
>   * nothing at a point coincidence of BC₂(a).
>
> Then the conclusions of the theorem hold with ν_{j₀} in place of N₁′ (resp. N^♮), and with K^{j₀}
> in place of K in the sizes: |u|^k ≍ (log K)^{e_{j₀}}/K^{j₀}, the corner rates multiplied by j₀,
> and |x − P| ≍ (log K)^{e_{j₀}}/K^{j₀}. No further condition on the sheet is needed in the cases
> where none was needed before.

*Proof.* In each proof, the coincidence row on the chart family is f(x)(1 + o(1)) plus the
next-order term. By the expansion and (ν⁺), that term is (2πiK)^{−j₀}ν_{j₀}(L)(1 + o(1)), with the
remainder O(K^{−j₀−1}(log K)^C).
* The deleted u-terms contribute O(|u|(log K)^C/K) at order 1/K, through ∇N₁′·(log h(u) − log h(0))
  and through the u-terms of the other rows.
* At the predicted point this is o(K^{−j₀}) exactly under (u-dom): |u| ≍ K^{−j₀/k} at a coincidence
  curve, and |u_i| ≍ K^{−j₀θ_i} at a corner.
* With these estimates the leading-order equations, the Rouché steps and the slowly varying
  parameters are those of the original proofs, with K^{j₀} in place of K. ∎

* ~~**Without (u-dom)** the u-terms enter the balance, and a Newton polygon in u with K-adic
  weights is needed, as in Theorem LS⁺ for curves (`CHART_COMPLETENESS.md`). Not done.~~ *Since
  then:* Proposition UD below does this at a coincidence curve, and at a corner with ζ real.

> **Proposition UD (the balance without (u-dom)) [P].** In Theorem LS₂⁺, (u-dom) can be dropped
> at a coincidence curve, in cases (α) and (β), and at an LS₂c corner with ζ real.
> * Solve the non-coincidence row for γ (at a corner, for L₂), keeping all u-terms, and substitute
>   the solution into the coincidence row. Write t := −ζ at a corner. The row becomes
>     R = Σ c_{m,j}(L)·u^m·K^{−j}, respectively R = Σ c_{m,j}(L)·u₁^{m₁+tm₂}·K^{−j},
>   with exponents E := m, respectively E := m₁ + tm₂. The terms with j = 0 have E ≥ E* := k
>   (respectively k + tk′), and the one with E = E* is κu^k (respectively κ̂u₁^{k+tk′}). The terms
>   with E = 0 are the ν_j(L)K^{−j} of Theorem LS₂⁺.
> * Put a* := min{j/(E* − E) : c_{m,j} ≢ 0, j ≥ 1, E < E*}. The set is not empty, by (ν⁺).
>
> Then X × W has infinitely many exponential points, with |u| (respectively |u₁|) equal to
> K^{−a*}(log K)^{O(1)}. Under (u-dom), a* = j₀/E*, which is the balance of Theorem LS₂⁺.

*Proof.*
1. **The reduced row.** The non-coincidence row has u-terms of size O(|u|) and K-terms of size
   O((log K)^C/K). It is solved by the implicit function theorem, for γ near γ₀ (h_D′(γ₀) ≠ 0,
   with κ normalised to 1 in case (β)) or for L₂ (λ′ ≠ 0). The solution is holomorphic in
   (u, 1/K), and depends on L polynomially at each order in 1/K in case (α), holomorphically in
   case (β), and through u₂ = e^{L₂} at a corner.
   * Substituting gives R. Its K⁰-part is log(χ/w*) on the solution, κu^k(1 + O(u)) or
     κ̂u₁^ku₂^{k′}(1 + O(u)). So no term with j = 0 lies below E*, and κ and κ̂ do not vanish
     (Lemma HD, Lemma C).
2. **The first edge.** For |u| = K^{−a}, a term has size K^{−(aE + j)} up to powers of log K. For
   a < a* the term at E* dominates alone. At a = a* it ties with the terms on the first edge of
   the lower convex hull of the points (E, j).
   * Scale u = K^{−a*}U (respectively u₁). The tied terms form the edge function
     ℰ(U) := κU^{E*} + Σ_edge c_{m,j}(L*)U^E, with L* := −a* log K. It has at least two terms.
   * At a coincidence curve ℰ is a polynomial, which has non-zero roots. At a corner it is an
     exponential polynomial in log U with real frequencies E, which has zeros in a strip, as in
     Theorem LS₂c.
   * When the edge terms carry different powers of log K, a second polygon in those powers picks
     the terms that dominate after a further scaling u = K^{−a*}(log K)^bU. Its first edge again
     has at least two terms.
3. **Rouché.** As in step 6 of Theorem LS, on circles of relative radius ϱ about a root u⁰ in
   the variable u (in log u₁ at a corner). The terms off the edge are smaller by a power of K or
   of log K, and L varies by O(ϱ) on the circles, so it moves the coefficients slowly. In case (β)
   the drifting sheets are chosen, as in step 3 of Theorem LS₂, for the predicted L*. ∎

* **(u-dom) failing** is the case where the first edge ends at a term with E > 0, a u-term. For
  instance, at a coincidence curve with k ≥ 2 and ν₁ ≡ 0, a non-zero coefficient of u/K gives
  a* = 1/(k − 1) < j₀/k, so |u| ≍ K^{−1/(k−1)}.
* **With Lemma NC**, the conditions (ν), (ν⁺) and (u-dom) leave the existence residue for free
  X at generic real points of real-type components, and for n = 4 off the special directions.
  Left: corners with ζ ∉ ℝ without (u-dom). There the exponents m₁ − ζm₂ are complex, and the
  dominant balance is a tropical problem in the complex log u₁. *Since then:* Proposition UD_c
  below.
* No numerical check was made for Proposition UD.

> **Proposition UD_c (a corner with ζ ∉ ℝ, at every order) [P].** In the setting of Theorem LS₂c
> suppose ζ ∉ ℝ and λ′ ≠ 0, and that the reduced row R = Σ c_{m,j}(L)u₁^{m₁+tm₂}K^{−j} of
> Proposition UD (t = −ζ) has c_{0,j} ≢ 0 for some j ≥ 1, as Lemma NC gives for free X at generic
> points. Then X × W has infinitely many exponential points near P_c. Neither (CC) nor (ν) nor
> (u-dom) is needed.

*Proof.* Steps 1–3 of Theorem LS₂c write R as a function of L₁ = log u₁ alone, with
u₂ = e^{ℓ₂(L₁)} and ℓ₂(L₁) = −ζL₁ + O(1), valid while Re L₁ and Re ℓ₂(L₁) are ≪ 0 and
|L₁| = O(log K). The term (m, j) is c_{m,j}e^{E_mL₁ + O(1)}K^{−j} with E_m := m₁ + tm₂; the κ̂-term
is (m, j) = ((k, k′), 0), with E_* := Λ = k + tk′.
1. **The tropical picture.** Put L₁ = (log K)ω. The term (m, j) has size K^{V_{m,j}(ω) + o(1)},
   V_{m,j}(ω) := Re(E_mω) − j, up to powers of log K from the coefficients. The corner chart is
   the open sector S := {Re ω < 0, Re(tω) < 0}, which is not empty since t ∉ ℝ. On S every
   Re(E_mω) is ≤ 0, so the other terms with j = 0 (m ≥ (k, k′), m ≠ (k, k′)) lie below the
   κ̂-term, and the κ̂-term is the largest near the apex, where V_κ → 0 and V_{m,j} ≤ −j ≤ −1.
   Along each ray of S, V_κ → −∞ while V_{0,j} = −j stays. So the boundary of the region of S where
   the κ̂-term is largest crosses every ray of S. On a compact part of S only finitely many terms
   compete, and two distinct terms tie along a line (E_m determines m, since t ∉ ℝ). So this
   boundary has a point ω* where the κ̂-term ties with exactly one term (m, j), j ≥ 1, and all
   others are smaller by K^{−2δ}.
2. **Two-term zeros.** κ̂e^{ΛL₁ + B′} + c_{m,j}e^{E_mL₁ + B_m}K^{−j} = 0 has the simple roots
   L₁ = [log(−c_{m,j}e^{B_m − B′}/κ̂) − j log K + 2πin]/(Λ − E_m), n ∈ ℤ. Divided by log K they lie
   on the tie line through ω*, spaced 2π/(|Λ − E_m| log K). So for large K one of them, L₁⁰, has
   L₁⁰/log K within O(1/log K) of ω*. (The coefficient is taken at L₁⁰, a fixed-point problem
   that converges, as in step 4 of Theorem LS₂c.)
3. **Rouché.** On a circle |L₁ − L₁⁰| = r, the two-term sum is at least c_r|κ̂e^{ΛL₁⁰}|, and the
   other terms and the o(1) corrections are smaller by K^{−δ} or by a power of log K (a second
   polygon in those powers, as in Proposition UD, when ties are decided there). So R has a zero
   L₁ near L₁⁰, and L₂ = ℓ₂(L₁) gives an exponential point. Distinct K give distinct points. ∎

* With the term ν_{j₀}K^{−j₀} alone this is Theorem LS₂c, and the zeros fill the whole tie line
  Re(Λω) = −j₀; (CC) only asked that the zero with n = 0 lie in S. For ζ ∉ ℝ some zero always
  lies in S, so (CC) can be dropped there. For real ζ < 0 it holds anyway (case (γ)), and for real
  ζ > 0 the sector S is empty.
* `num/udc_check.py` (§5) checks steps 1–3 on a toy row where (CC) and (u-dom) both fail.
* ~~**(ν⁺) failing** means that the coincidence holds to all orders in 1/K along the chart family.
  This is a structural degeneracy of the data, not analysed.~~ *Since then:* Lemma NC below. For
  free X it cannot happen on an open set of real points of a real-type component, and for n = 4
  it does not happen at all outside a few special directions.

> **Lemma NC (a coincidence does not hold to all orders) [P].** In the setting of Theorem LS₂⁺,
> suppose (ν⁺) fails at ξ₀: every ν_j vanishes identically on the chart family through some
> offset δ. Put c₀ := log w* − 2πij₀ = −c_M.
> * **(a)** The chart family, with its u-terms deleted, lies in X ∩ {q·y = c₀}. For BC₂ it lies in
>   X ∩ {q₁·y = −c₁, q₂·y = −c₂}, with c₁, c₂ the constants of the rows of §4b.
> * **(b)** If n = 4 and the family has rank 2, then X ⊆ {q·y = c₀} (for BC₂, X ⊆ {q₁·y = −c₁}),
>   so X is not free.
> * **(c)** Let C′ be of real type, and suppose (ν⁺) fails at every ξ in a non-empty open subset of
>   C′_ℝ. Then X ⊆ {q·y = c₀} (for BC₂, X ⊆ {q₁·y = −c₁}), for any n, so X is not free.
>
> The family has rank 2 unless ξ₀ lies on the complex line of its L-direction: ℂv_ρ in case (α)
> and at a BC₂ point of a curve, ℂ(v_ρ − ζv_ρ′) at an LS₂c corner, and, in case (β),
> ℂ(v_ρ − (λ/h_D′(γ))·∂_γ log h(0, γ)) for every γ. At a BC₂ corner the rank is at least 2.

*Proof.*
1. **The family lies in X.** Write y = 2πi(Kξ₀ + δ) + V·L + log h(x), with x on the boundary (u
   deleted) and x = x(K, L) solving the rows other than the coincidence rows, as in the
   expansion above.
   * On this family q·Z + c_M = 0 exactly: q·ξ₀ = 0 by Euler, q·V = 0 by Lemmas B, C and P,
     q·log h(x) = log w* on the boundary, and q·δ = −j₀ on the coincidence branch.
   * So the coincidence row reduces to Σ_j (2πiK)^{−j}ν_j(L), which vanishes. The other rows
     vanish by construction. Since the row reduction A is invertible, Φ₁ = x₁ and Φ₂ = x₂: y ∈ X.
   * The same computation gives q·y = 2πiq·(Kξ₀ + δ) + q·log h(x) = c₀.
   * The construction is holomorphic in K near the real half-line, so the family extends to
     complex K, and its image Y is a complex-analytic subset of X ∩ {q·y = c₀}.
2. **(b).** X is free, so X ∩ {q·y = c₀} is a proper subvariety of the irreducible surface X,
   of dimension at most 1. But Y has dimension 2 where the family has rank 2. So X ⊆ {q·y = c₀}.
3. **(c).** The identities ν_j ≡ 0 are analytic in (ξ, δ). By Baire one offset δ serves an open
   subset of C′_ℝ. Replace Kξ by ζ ∈ C′: the chart data are holomorphic in ζ and homogeneous of
   degree 0, and an identity on the totally real C′_ℝ, of maximal dimension, extends to a complex
   neighbourhood of it in C′.
   * c₀ = −c_M does not depend on ξ, since w* is omitted for every ξ there.
   * ∂_ζ y = 2πi·id + O(1/|ζ|) on T_ζC′, because x depends on ζ only through degree-0 data.
     So the union of the families has dimension at least n − 2 = dim X, and lies in
     X ∩ {q·y = c₀}. Hence X ⊆ {q·y = c₀}.
4. **The rank.** ∂_K y = 2πiξ₀ + O(1/K). In case (α) and at a BC₂ point of a curve,
   ∂_L y = v_ρ + O(1/K), since row 2 sees L only through N₂/K. In case (β), row 2 gives
   ∂_Lγ = −λ/h_D′ + O(1/K). At an LS₂c corner it gives ∂L₂/∂L₁ = −ζ + O(1/K). ∎

* **What is left.** (ν⁺) failing at isolated real points is harmless: nearby points have it, and
  Theorem LS₂⁺ applies there under (u-dom). For non-real C′ with n ≥ 5 the lemma gives no
  contradiction at a single point. The exceptional directions of (b) are special: ξ₀ on a ray
  (then ξ₀ is rational), or on the line of v_ρ − ζv_ρ′ (then ζ is real and ξ₀ lies in a cone of
  Trop(W)), or, in case (β), on the line of v_ρ − (λ/h_D′)·∂_γ log h(0, γ) for every γ (then D lies
  in a coset whose Lie algebra contains ξ₀ modulo v_ρ). (u-dom) is not needed either, by
  Proposition UD above, except at corners with ζ ∉ ℝ.
* **The idea.** On the coincidence branch q·y is constant at u = 0, so an identity to all orders
  puts a whole family of points of X in a rational hyperplane. This is the rigid mechanism of
  ROADMAP §7.3, step 2: an exact identity on a family, then a dimension count.
* **Non-products.** The same expansion along the exact chart family, with the fibre W(ζ₀ + Z/K, 1/K)
  of Theorem CC_ED (`SURFACE_FIBRES.md` §6), replaces (ν_V) by the corresponding (ν_V⁺).
* **Example and check.** `num/cc_check.py`, part (3), has a corner chart (k = 1, k′ = 0,
  θ = (1, √2)) with N₁′ ≡ 0 on the chart family, so j₀ = 2.
  * There ν₂ = ∂_{Z₃}N₁′·N₂/λ, from the shift N₂/(2πiKλ) of Z₃ by the second row.
  * The predicted u₁ matches the exponential points found by Newton's method to 3·10⁻⁵ at K = 10⁶
    and 2·10⁻²⁸ at K = 10³⁰.
  * Re L₁/log K tends to −2 (−1.68 → −1.89), and Re L₂/Re L₁ to √2.

### 4b. Two rational characters (s = 2): boundary charts

Now let the row space of L(ξ₀) be rational, at a smooth real point ξ₀ of C with (E). It is
spanned by q₁, q₂ ∈ ℤⁿ, a basis of its intersection with ℤⁿ (s = 2).

**Setting.**
* *Rows.* Row-reduce to q_i·Z + c_i + (2πiK)^{−1}N_i(Z) + O(|Z|³/K²) for i = 1, 2.
* *The character and the coincidence value.* Put χ := (s^{q₁}, s^{q₂}): W → (ℂ^×)². It is
  dominant, by (E) (Proposition BR(a)). Put w* := (e^{−c₁}, e^{−c₂}).
* *Sheets.* They are the lattice points of the affine lattice Λ := {p : q_i·p = −j_i} with
  |p − Kξ₀| bounded. Its real span contains ξ₀, because q_i·ξ₀ = 0 by Euler.
* *If w* ∈ χ(W)*, this is Corollary GG, with no condition on the sheet.
* *So assume w* is omitted.*
  * Resolve the indeterminacy of χ at finitely many boundary points of W̄. This only adds
    boundary curves. Then χ̄: W̄ → (ℙ¹)² is proper and dominant, hence surjective, and
    χ̄^{−1}(w*) is a nonempty set of boundary points.
  * Take P in it, and put f := log(χ/w*) near P, componentwise with f(P) = 0. Then f is
    holomorphic near P in W̄, and f^{−1}(0) ∩ W = ∅.

> **Lemma P (local form).** χ is holomorphic and non-vanishing near P. So every boundary curve D
> through P has q₁·v_ρ = q₂·v_ρ = 0. On the coincidence branch (p ∈ Λ, with branches fixed so
> that q_i·log h(P) − 2πij_i = −c_i), q_i·Z + c_i = f_i.

*Proof.* The order of χ_i along D is q_i·v_ρ, and it is 0 because χ_i(P) ∈ ℂ^×. Since
q_i·V = 0, q_i·Z = q_i·log h. ∎

So the chart equations are
**f(x) + (2πiK)^{−1}N(Z) + O(|Z|³/K²) = 0**, with Z = 2πiδ + V·L + log h(x).
* Here x = (u, γ) at a generic point P of a boundary curve D, and V = v_ρ, L = log u.
* Or x = (u₁, u₂) at a regular corner, with V = (v_ρ, v_{ρ′}) and L = (log u₁, log u₂).

**The frozen next-order term.**
* Put N^♮(L) := N(2πiδ + V·L + log h(P)). It is a polynomial of degree e ≤ 2 in L.
* At a corner, evaluate it along L₁ = L₂ =: L, which is where the solutions below lie.
* Let ν ∈ ℂ² ∖ {0} be the coefficient of L^e, assuming N^♮ ≢ 0. As K → ∞ the target
  t := −(2πiK)^{−1}N^♮ has size ≍ (log K)^e/K and direction tending to [ν].

> **Theorem BC₂ (boundary charts for s = 2).** Assume s = 2 at ξ₀, (E), w* omitted, and
> N^♮ ≢ 0.
> * **(a) Point coincidence.** Suppose P is an isolated point of f^{−1}(0), lying at a generic
>   point of a boundary curve D or at a regular corner D ∩ D′, and f is étale at P. Suppose
>   ν is not tangent at 0 to f(D) (nor to f(D′), at a corner). At a corner, suppose also that
>   both components of Df(P)^{−1}ν are non-zero.
> * **(b) Curve coincidence.** Suppose χ ≡ w* on a boundary curve D, so that
>   f = u^k(κ(γ) + O(u)) with κ = (κ₁, κ₂) ≢ 0. Suppose the map [κ]: D → ℙ¹ is non-constant, and
>   that there is γ₁ ∈ D, not a corner, at which [κ] takes the value [ν] with non-zero derivative.
>
> Then X × W has infinitely many exponential points y_K, for **every** sheet p ∈ Λ with
> |p − Kξ₀| bounded and K large.
> * In (a), e^{y_K} → P, with |u| (resp. |u₁|, |u₂|) ≍ (log K)^e/K.
> * In (b), e^{y_K} → (0, γ₁) ∈ D, with |u|^k ≍ (log K)^e/K.
> * No Kronecker condition and no sign condition is needed.

*Proof.*
1. **Leading order.**
   * *(a)* f is a local biholomorphism, so x = f^{−1}(t) is defined for small t, with
     x − P = Df(P)^{−1}t + O(|t|²). The u-component vanishes only for t on f(D). Since ν is not
     tangent to f(D), for t → 0 near the direction ν it stays ≍ |t|. At a corner, both
     components stay ≍ |t| by the last hypothesis, so L₁ − L₂ = O(1), as assumed in the
     definition of N^♮.
   * *(b)* The equation u^k(κ(γ) + O(u)) = t splits into [κ(γ)] = [t] + O(|u|) and u^k = t₁/κ₁(γ)
     (or t₂/κ₂(γ)). The first is solved near γ₁ by the hypothesis, and the second has k roots.
2. **The fixed point.**
   * t depends on L, and L = log u ≈ log|t| + O(1) ≍ −log K.
   * On a polydisc around the predicted point, of relative radius ϱ, L varies by O(ϱ). So N^♮
     varies by a relative O(ϱ/log K) when e ≥ 1, and not at all when e = 0.
   * The difference N(Z) − N^♮(L) is O((x − P)·(1 + |L|)²), and the remainder is
     O(|Z|³/K²) = O((log K)³/K²). Relative to |t| both are o(1).
   * On the boundary of the polydisc, |f(x) − f(x⁰)| ≳ ϱ|t| in (a) and ≳ ϱ|t| in (b) (k-th
     roots and simple [κ]-preimages being separated).
   * So Rouché for maps ℂ² → ℂ² gives a zero for every large K, as in LS₂ step 2 and LS₂c.
3. **No condition on the sheet.** δ enters only through N^♮, and only at order ≤ 1 in δ for
   bounded δ. So every bounded sheet gives a point. ∎

> **Remark (the rigid case).** Suppose C contains the rational plane Π := (q₁, q₂)^⊥ near ξ₀.
> This is exactly the case where s = 2 persists along the real points of C near ξ₀, and then
> F_i ∈ (q₁·y, q₂·y). Write c(ξ) for the coincidence data at ξ ∈ Π.
> * Then ½Vᵀ∇²F_i(ξ₀)V = 0, and the coefficient of L in the reduced N^♮ is ∂_V c(ξ₀).
> * So if w* is the same for every ξ ∈ Π, the case in which the omission persists along Π, then
>   N^♮ = n is a constant vector, e = 0, and the points reach P like 1/K, with no logarithm at
>   leading order.
> * Otherwise w*(ξ) moves, and for generic ξ it is omitted only if w*(Π_ℝ) lies on a curve of
>   omitted values.

*Proof of the remark.*
* F_i vanishes on Π, so its Hessian vanishes on Π × Π.
* For v ∈ Π, ∂_v∇F_i(ξ₀) lies in span(q₁, q₂), so the term ½Zᵀ∇²F_iZ is linear in the
  Π-component of Z, with coefficient read off at q_i·Z = −c_i.
* Differentiating the defining identity Φ_{i,d_i−1} = A_i·c₁ + B_i·c₂ along v ∈ Π (with
  F_i = (q₁·y)A_i + (q₂·y)B_i) gives the L-coefficient (M∂_vc)_i before reduction, and ∂_vc
  after. ∎

*Example and check.* `num/s2_check.py` (§5) covers the rigid case with
Φ_i = (y₁ + c₀₁)A_i + (y₂ + c₀₂)B_i + α_iy₁ + β_iy₂ + k_i in ℂ⁴, where the equations are exact
at order K: 2πiK·M(ξ₀)f + f₁A(Z) + f₂B(Z) + n = 0. It treats three surfaces W:
* a point coincidence at a generic boundary point, where the omitted set χ(D) is a curve;
* a point coincidence at a corner;
* a curve coincidence.

**A curve in the fibre over an attained w*.** When w* is attained, Corollary GG counts the
isolated points of χ^{−1}(w*) by Rouché (the remark after Proposition LSᵢ). What is left there is
a fibre that contains a curve. Its chart is the interior form of Theorem BC₂(b).

> **Proposition BC₂ᵢ (a curve in the fibre of χ) [P].** Assume s = 2 at ξ₀ and (E), and let
> F ⊆ χ^{−1}(w*) ∩ W be a curve. Near a generic point of F take coordinates (t, γ) on W with
> F = {t = 0}, so that f := log(χ/w*) = t^k(g(γ) + O(t)) with k ≥ 1 and g ≢ 0. For a sheet
> p ∈ Λ with δ := p − Kξ₀ bounded, put ν(γ) := N(2πiδ + log s(0, γ)), the next-order term on F.
> Suppose that det(g(γ), ν(γ)) has an isolated zero γ₁ at which g(γ₁) ≠ 0 and ν(γ₁) ≠ 0. Then
> X × W has infinitely many exponential points y_K = 2πi(Kξ₀ + δ) + log s(t_K, γ_K), with
> γ_K → γ₁ and |t_K|^k ≍ 1/K. No Kronecker condition is needed.

*Proof.* On the sheet the rows read f(t, γ) + (2πiK)^{−1}N(Z) + O(|Z|³/K²) = 0 with
Z = 2πiδ + log s(t, γ) bounded, so N(Z) = ν(γ) + O(t). Put t = K^{−1/k}τ and multiply by K:
τ^k g(γ) + ν(γ)/(2πi) + O(K^{−1/k}) = 0. The limit map (τ, γ) ↦ τ^k g(γ) + ν(γ)/(2πi) vanishes
exactly where det(g, ν) = 0 and τ^k is the common ratio −ν_j/(2πig_j). At γ₁ this ratio is
finite and non-zero, so the limit map has k isolated zeros (τ₁, γ₁). A holomorphic map has
positive local degree at an isolated zero, so multivariable Rouché gives a zero of the full map
near each of them for K large. ∎

* **In the rigid case** (w* the same at every ξ of the rational plane Π ⊆ C, the remark after
  Theorem BC₂), N is constant on the coincidence branch: its Π-linear part has coefficients
  ∂_vc(ξ₀) = 0, v ∈ Π. So ν ≡ n(ξ₀), a vector that does not depend on γ or δ but may move with
  ξ₀, and the condition is [g(γ₁)] = [n(ξ₀)] at a point γ₁ with g(γ₁) ≠ 0, for some real
  ξ₀ ∈ Π. [g]: F → ℙ¹ is a rational map. If it is not constant, its image is cofinite, so the
  condition fails only if [n(ξ)], for every real ξ ∈ Π, is one of finitely many values: those
  that [g] omits, or attains only at zeros of g.
* **What is left** of an attained w* with s = 2, for existence: a fibre made of curves along
  each of which [g] is constant and different from [n(ξ₀)] (or [n] in the finite exceptional
  set), and n ≡ 0, where the first non-zero order of the q-rows takes the role of n. For free X
  some order is non-zero on the chart family, as in Lemma NC(b): otherwise X would contain an
  open subset of the affine plane {q₁·y = −c₁, q₂·y = −c₂}.
* **An omitted w* in the rigid case.** Here N^♮ = n(ξ₀) does not depend on L (e = 0), so:
  * in Theorem BC₂(b) the derivative condition can be dropped: an isolated zero γ₁ ∈ D° of
    det(κ, n) with κ(γ₁) ≠ 0 suffices, by the rescaling u = K^{−1/k}τ and Rouché, as in the
    proof above. With [κ] not constant on D this fails only for [n] exceptional, as for [g];
  * in Theorem BC₂(a) the condition at a corner on the components of Df(P)^{−1}ν is the
    tangency condition for f(D′), since only u₁u₂ ≠ 0 is needed when N^♮ does not depend on
    L. f(D) and f(D′) have one tangent direction each at 0 (f étale). So if [n(ξ)] moves with
    ξ, Theorem BC₂(a) applies at every étale isolated point P, at all but finitely many ξ.
  * So for an omitted w* the rigid rational planes are left only when every isolated point of
    f^{−1}(0) is non-étale or has [n(ξ)] tangent to f(D) or f(D′) for every ξ (which needs
    [n] constant), and every coincidence curve has [κ] constant and different from every
    [n(ξ)] (or [n] exceptional), or n ≡ 0.
* **Density.** In the rigid case ν does not depend on the sheet, so every sheet of Λ with
  |p − Kξ₀| bounded gives a point, and for n = 4, Λ is a lattice plane with ξ₀ in its real span.
  The proof of Theorem Z_BC₂ (§4d) then applies verbatim, with x = (t, γ) → (0, γ₁) in place of
  case (b) of Theorem BC₂: the exponential points are Zariski dense in X × W under the analogue
  of (BC-ND), that the Jacobian of the chart equations in the lattice coordinates (𝔪₁, 𝔪₂) is
  invertible at the points.
* `num/bc2i_check.py` (§5): X = {(y₁ − a)(y₂ − b) = ε₁} × {(y₃ − c)(y₄ − d) = ε₂}, a product of
  hyperbolas with the rigid plane span(e₂, e₄), and W = {w₁ = e^a + (w₃ − e^c)(1 + w₂),
  w₄ = B + w₂ + w₃}, whose fibre over w* = (e^a, e^c) is the curve w₁ = e^a, w₃ = e^c. Here
  [g(γ)] = [(1 + γ)e^{c−a} : 1] and [n(ξ)] = [ε₁/ξ₂ : ε₂/ξ₄], and Newton finds the points with
  |t|K ∈ [0.08, 0.24] and γ → γ₁(ξ) for K up to 10⁸, at two directions ξ.

## 4c. Assembly: every smooth real point gives a chart

> **Theorem PS (surfaces, imaginary regime).** Let X = {Φ₁ = x₁, Φ₂ = x₂} ⊆ ℂⁿ be a complete
> intersection of dimension n − 2, and W ⊆ (ℂ^×)ⁿ a free schön surface, with X × W rotund.
> Suppose C = Z(F₁, F₂) has a smooth real point ξ₀. Then X × W has infinitely many exponential
> points, provided the non-degeneracy conditions of the case into which ξ₀ falls hold. (The GG
> rows are conditional on Gallinaro's Theorem 8.8, as everywhere in `BOUNDARY_EAC.md`; *since
> then*, by Remark GG₁ there, only those with s = 0 need it.)
>
> | Case at ξ₀ (R = real part of the row space of L(ξ₀)) | Chart | Conditions |
> |---|---|---|
> | R = 0 (possible for n ≥ 5) | Theorem E₂(a): E_m near ξ₀ | some maximal σ with L(ξ₀)V_σ invertible |
> | R = ℝr, r not rational | Theorem E₂(b) | r vanishes on no ray; L(ξ₀)V_σ invertible at a σ with the sign condition |
> | R = ℝq, q rational (s = 1, non-real type): w* attained | Corollary GG | (E) |
> | same, w* omitted | Theorem LS₂(α) or (β) at a coincidence curve | (E), (ν), h_D non-constant (in (β) after normalising κ ≡ 1, that is, Θ non-constant: Lemma HD) |
> | R real of dimension 2 (real type), s = 0 | Corollary GG (Gallinaro's theorem for ker L × W) | (E) |
> | real type, s = 1, w* attained | Corollary GG | (E) |
> | real type, s = 1, w* omitted (case γ) | Theorem GC, then LS₂c or LS₂(α) | (E), (ν), h_D non-constant (automatic for n = 4 and schön W, Lemma HD(a)) |
> | real type, s = 2, w* attained | Corollary GG | (E) |
> | real type, s = 2, w* omitted | Theorem BC₂ | its transversality conditions |

*Since then (Lemma E₂ρ, §2a):* for n = 4, at a point with R = ℝr, rational or not, where r
vanishes on some ray, E_m charts with density exist unless (q-deg). This adds a chart to the
rows with r not rational, and to the two non-real rational rows. With w* omitted it replaces
LS₂(α), (β) off (q-deg); with w* attained it needs no Gallinaro theorem. Theorem E₂(b) also holds
for rational r, when r vanishes on no ray. *Since then (Lemma E₂π, §2b):* read (P) for (q-deg).

*Proof.*
* By Lemma E₂, Euler's identity and the definitions, R(ξ₀) has dimension 0, 1 or 2.
* If dim R = 1, R is rational or not. If R = ℝ² (up to GL₂(ℂ), L real), s = dim(row space ∩ ℚⁿ)
  is 0, 1 or 2.
* Each row is the cited result:
  * GG: `BOUNDARY_EAC.md` Corollary GG, with Proposition BR. This is conditional on Gallinaro's
    Theorem 8.8. It needs only (E) and, when s = 0, no rational vector in the row space,
    whether or not that row space is real. So Lemma H_e (GK3) is not needed;
  * the rest are §§2a, 4, 4a and 4b here.
* In the rational rank-one non-real case with w* omitted, Lemma Q shows E₂ is blind (q never
  changes sign on a 2-cone). *Since then:* only at first order; for n = 4, Lemma E₂ρ uses the
  rays in q^⊥ at second order. Since L₂′ is then non-real modulo q, G spans ℂ over ℝ.
  * Theorem LS₂(α)'s Kronecker condition holds, because h_D(D̃) contains half-planes (Lemma H on
    D).
  * Theorem LS₂(β)'s disc hypothesis holds on such a half-plane, where h_D is injective. Here h_D
    is the normalised one, −(λ/k)log Θ. Its residues at the corners are −(λ/k)(k_P − kλ_P/λ),
    not all zero when Θ is non-constant (Lemma HD(b)), and that is all Lemma H's argument uses. ∎

**What Theorem PS does not cover.**
* (a) No smooth real point at all: either the real-part regime (C ∩ ℝⁿ = {0}), handled by
  Theorem W and Theorem PS₀(i), (ii) up to degenerate contacts (S1); or real points that are all
  singular (S2c). By Corollary W′ (ROADMAP §4.4), (S2c) matters only when every component of C
  has real points: a component without real points is handled as in the real-part regime.
* (b) The non-degeneracy conditions in the table, together with the hypothesis that W is schön.
* (c) Zariski density. It is known for E_m points under Theorem Z_m's conditions, and is open for
  the log-scale and boundary charts (§6). *Since then (§4d):* known at the s = 2 boundary charts
  (Theorem Z_BC₂) and at RO₂ points (Proposition Z_RO₂); open for s = 1 with a rank-one rational
  kernel.

None of the conditions in (b) is known to fail on a whole Zariski-open set of data. Each is a
proper closed condition on the data, or concerns special geometry such as constant boundary data.
But a free rotund V can satisfy one identically, so they are real gaps, not formalities.

## 4d. Density at the boundary charts (Lemma PL, Theorem Z_BC₂, Proposition Z_RO₂)

For curves one ray of lattice points was enough (`DENSITY_CURVE.md`, Lemmas RR and A): the ray
curve projects onto the free curve W, and Ax's theorem makes it Zariski dense. For a surface W a
ray curve projects to a curve in W. That curve can lie in a coset of a subtorus, which is the
problem (ND) of `CURVE_FIBRES.md` §7e. Here are two ways around it.
* A **lattice plane of sheets** gives an analytic surface whose W-projection is open in W
  (Lemma PL). This needs a two-dimensional family of sheets along which the chart persists. That
  is available at the s = 2 boundary charts (Theorem Z_BC₂).
* When the points approach the boundary **exponentially fast**, as at RO₂ points, a vertex
  argument reduces to the boundary curve, where Ax's theorem applies (Proposition Z_RO₂).

**Setting.**
* X ⊆ ℂⁿ is irreducible of dimension n − 2, and W ⊆ (ℂ^×)ⁿ is a free irreducible surface.
* P ∈ W̄ is a point of a tropical compactification at which W̄ is smooth, with local coordinates
  x = (x₁, x₂) and s = x₁^{v₁}x₂^{v₂}h(x). Here v_i ∈ ℤⁿ, with v_i = 0 when {x_i = 0} is not a
  boundary curve, and h is holomorphic and non-vanishing.
* On a product S of sectors (in the x_i with v_i ≠ 0) and discs, fix branches Log x_i, and put
  Y(p, x) := 2πip + Σ v_i Log x_i + log h(x). For p ∈ ℤⁿ and x ∈ S, Y(p, x) is a logarithm of s(x).
* A **lattice plane** is p₁ + ℤω₁ + ℤω₂, with ω₁, ω₂ ∈ ℤⁿ independent. Write
  p(𝔪) := p₁ + 𝔪₁ω₁ + 𝔪₂ω₂ for 𝔪 ∈ ℂ².

> **Lemma PL (density from a lattice plane) [P].** Suppose:
> * **(PL1)** there are a connected open U ⊆ S and a holomorphic map 𝔪: U → ℂ², definable in
>   ℝ_{an,exp} (as a map of real and imaginary parts), with Y(p(𝔪(x)), x) ∈ X for every x ∈ U;
> * **(PL2)** there is M ⊆ 𝔪(U) ∩ ℤ² with #(M ∩ [−T, T]²)/T → ∞ along a sequence T → ∞;
> * **(PL3)** dlog(T_sW) ∩ span_ℂ(ω₁, ω₂) = 0 for generic s ∈ W.
>
> For x ∈ U with 𝔪(x) ∈ M, Y(p(𝔪(x)), x) is an exponential point of X × W. Every polynomial
> G ∈ ℂ[y, s^{±1}] that vanishes at all of them vanishes on X × W. So the exponential points are
> Zariski dense in X × W.

*Proof.*
1. **The function on the plane surface.** Put Ψ(x) := G(Y(p(𝔪(x)), x), s(x)). It is holomorphic and
   definable on U, and it vanishes at every x with 𝔪(x) ∈ M.
2. **Counting.** Suppose Ψ ≢ 0. Then Z := Ψ^{−1}(0) is a definable complex curve in U.
   * 𝔪(Z) ⊆ ℂ² is definable, and it is a finite union of points and of images of complex curves.
   * A complex curve cannot contain a non-empty open subset of the totally real plane ℝ², because
     its tangent lines are complex. So A := 𝔪(Z) ∩ ℝ² is a definable set of dimension ≤ 1.
   * By cell decomposition, A is a finite union of points, vertical segments and graphs of
     continuous functions over intervals. Each of these meets [−T, T]² ∩ ℤ² in at most 2T + 1
     points, so #(A ∩ [−T, T]² ∩ ℤ²) = O(T).
   * But A ⊇ M, against (PL2). So Ψ ≡ 0.
3. **Ax.** Let 𝒮 := {(Y(p(𝔪(x)), x), s(x)) : x ∈ U} ⊆ X × W. Then G vanishes on 𝒮.
   * Let μ₁, …, μ_{n−2} be a ℤ-basis of {ω₁, ω₂}^⊥ ∩ ℤⁿ. On 𝒮, μ_j·y = 2πiμ_j·p₁ + μ_j·log s(x).
   * Put f_j := μ_j·log s − (its value at a base point x₀). These are ℚ-linearly independent
     modulo constants: a relation would make a character s^μ, μ ≠ 0, constant on the open set
     s(U) ⊆ W, against freeness.
   * The differential of x ↦ (f_j(x))_j is (μ_j·dlog s)_j on T_sW. Its kernel is
     {ξ : dlog s(ξ) ∈ span_ℂ(ω₁, ω₂)}, which is 0 by (PL3). So it has rank 2.
   * Ax's theorem (*On Schanuel's conjectures*, Thm 3, with the rank term) gives
     tr.deg ℂ(f_j, e^{f_j}) ≥ (n − 2) + 2 = n.
   * The f_j are affine in y, and the e^{f_j} are characters in s, restricted to 𝒮. So the
     Zariski closure of 𝒮 has dimension ≥ n, and it is X × W. ∎

* Freeness of X is not used. Freeness of W enters only in step 3.
* (PL3) follows from (E) when ω₁, ω₂ ∈ ker L(ξ₀). (E) says dlog(T_sW) ∩ ker L(ξ₀) = 0 at generic s.
* (PL2) holds when the chart gives a point for every sheet within distance r of the ray
  ℝ_{>0}ξ₀ once |p| ≥ K₀(r), for every r. Then the count is at least of order r·T for T ≥ T₀(r).
* What fails for a single ray is the counting. A definable curve can contain a whole ray of
  lattice points.

> **Theorem Z_BC₂ (density at the s = 2 boundary charts) [P].** Let X be irreducible and W free.
> Let p₁ + ℤω₁ + ℤω₂ be a lattice plane inside the sheet lattice Λ with ξ₀ in the real span of
> ω₁, ω₂. For n = 4 take Λ itself; for n ≥ 5 such a plane exists when ξ₀ is rational, for
> instance in the rigid case after moving ξ₀ to a rational point of Π. Assume the hypotheses of
> Theorem BC₂ (§4b) for every sheet of this plane. Suppose also:
> * **(BC-ND)** at the points of Theorem BC₂ the 2 × 2 Jacobian of the chart equations with
>   respect to (𝔪₁, 𝔪₂) is invertible.
>
> Then the exponential points of X × W are Zariski dense in X × W.

*Proof.* We check (PL1)–(PL3) and apply Lemma PL.
* **(PL3).** ω₁, ω₂ lie in ker L(ξ₀) = (q₁, q₂)^⊥, and Theorem BC₂ assumes (E).
* **(PL2).** Theorem BC₂ gives a point for every sheet with |p − Kξ₀| ≤ r once K ≥ K₀(r). Since ξ₀
  lies in the span of the plane, these sheets fill strips of width ≍ r around a ray in the plane.
* **(PL1).** The chart points x(𝔪) approach P, or (0, γ₁) in case (b), at the rate of a power of
  K times a power of log K. In case (a), x − P = Df(P)^{−1}t + O(|t|²) with t = −(2πiK)^{−1}N^♮.
  * Cover the possible arguments of the coordinates x_i with v_i ≠ 0 by finitely many sectors,
    and keep one that carries a part of M of superlinear growth. Fix the branches Log x_i there.
  * The chart equations are polynomial in 𝔪 and analytic in (x, Log x). Let U be the definable
    set of x in that region at which they have exactly one root 𝔪 in the ball of radius ϱ around
    the leading-order prediction 𝔪⁰(x).
  * On U that root is a definable holomorphic function, by (BC-ND) and the implicit function
    theorem, and U contains the chart points, by the uniqueness in the Rouché polydiscs. Pass to
    the connected component of U carrying a superlinear part of M. ∎

* **The rigid example.** In the example of §4b and `num/s2_check.py`, take p(𝔪) = (0, 0, 𝔪₁, 𝔪₂).
  * The equations Φ_i(Y(p(𝔪), x)) = x_i are then affine in 𝔪, with matrix
    2πi(f₁A_{i3} + f₂B_{i3}, f₁A_{i4} + f₂B_{i4})_i, where f = (log s₁ + c₀₁, log s₂ + c₀₂).
  * Its determinant is a quadratic form in f, non-zero for f ≠ 0 off two lines. So 𝔪(x) is an
    explicit rational function of (log s(x)), and (PL1) and (BC-ND) hold at once.
  * (E) is ad − bc ≠ 0, and W is free for the coefficients used.
* **s = 1 with a larger rational kernel.** The same proof applies when ker L(ξ₀) ∩ ℤⁿ has rank
  ≥ 2, with the analogue of (BC-ND), to Theorem LS₂(α) and to Theorem LS₂c in case (γ).
  * A plane in ker L leaves the Kronecker constant 2πiL₂′·δ unchanged, so the points do not
    spiral.
  * In case (γ) ζ is real, so arg u₂ = −ζ arg u₁ + O(1) stays bounded. For complex ζ, LS₂c points
    spiral already along a ray.
  * This needs n ≥ 5: for n = 4 a rank-2 rational kernel makes the row space rational.

> **Proposition Z_RO₂ (density at RO₂ points) [P].** Assume the hypotheses of Theorem RO₂ (§2d),
> with ξ₀ rational, ω := Nξ₀ ∈ ℤⁿ primitive, ω and v independent, X irreducible and W free.
> Suppose:
> * **(RO-D)** no non-zero μ ∈ ℤⁿ with μ·ω = μ·v = 0 makes s^μ constant on D_ρ;
> * **(RO-w)** along a ray p₁ + ℤ_{>0}ω with Lp₁ close to g*, the truncated solution w°(K)
>   defined below is not constant.
>
> Then the exponential points of X × W are Zariski dense in X × W.

*Proof.*
1. **The ray.** Lω = 0, so Lp = Lp₁ along the ray. For Lp₁ close enough to g*, or equal to it
   when H is discrete, Theorem RO₂ gives a point for every large K, with (w(K), η(K)) near
   (w₀, η₀) and u(K) = e^{Kη(K)}.
2. **Truncated approximants.** Replace g(u, w) by g(0, w). The normalised truncated system is
   G(w, η; Lp₁) + Σ_{j≥1}K^{−j}N_j(w, η) = 0, a polynomial in 1/K. The implicit function theorem
   gives a solution (w°, η°)(K) analytic in 1/K near 0.
   * y°(K) := 2πi(p₁ + Kω) + Kη°(K)v + log g(0, w°(K)) lies in X exactly.
   * As in step 3 of Theorem Z_E⁺ (`CURVE_FIBRES.md` §7i), |(w, η)(K) − (w°, η°)(K)| ≤ e^{cK Re η₀}
     for some c > 0, since the dropped terms are O(|u|K^C).
3. **Vertex.** Use characters as coordinates near (0, w₀): u := s^{μ₀} with μ₀·v = 1, and
   w := s^{μ₁} with μ₁·v = 0 and μ₁ non-constant on D_ρ near w₀. Then s is an algebraic function of
   (u, w) on W, and G(y, s) = Σ_{a≥a_min} u^aG_a(y, w). Each G_a is polynomial in y and algebraic
   over ℂ(D_ρ), being a Taylor coefficient in u of an algebraic function, with Cauchy bounds.
   * Let a₀ be the least a with G_a ≢ 0 on X × D_ρ. If there is none, G vanishes on X × W near
     D_ρ, hence on X × W.
   * At the exponential points the terms with a > a₀ are smaller by e^{cK Re η₀}. So
     |G_{a₀}(y°(K), w°(K))| ≤ C K^C e^{c′K Re η₀} at every large integer K.
   * But G_{a₀}(y°(K), w°(K)) = K^D φ(1/K) with φ analytic at 0. An analytic germ that is
     exponentially small at the points 1/K vanishes. So G_{a₀}(y°(K), w°(K)) ≡ 0.
4. **Ax on the boundary curve.** Let Γ° := {(y°(K), g(0, w°(K)))} ⊆ X × O_ρ, a non-constant
   holomorphic curve by (RO-w). Take a ℤ-basis μ₁, …, μ_{n−2} of {ω, v}^⊥ ∩ ℤⁿ.
   * On Γ°, μ_j·y° = 2πiμ_j·p₁ + μ_j·log g(0, w°(K)). The characters s^{μ_j} descend to O_ρ.
   * A ℚ-linear relation among the μ_j·log g(0, w°) modulo constants would make a character
     constant along w°(K), hence on D_ρ, which (RO-D) excludes.
   * Ax's theorem gives tr.deg ≥ (n − 2) + 1 = n − 1 = dim(X × D_ρ). So Γ° is Zariski dense in
     the irreducible X × D_ρ.
   * G_{a₀} is algebraic and vanishes on the Zariski-dense curve Γ°. So the constant term of its
     minimal polynomial over the function field of X × D_ρ vanishes on Γ°, hence identically, and
     G_{a₀} ≡ 0 on X × D_ρ. This contradicts the choice of a₀. ∎

* The density lives at exponentially small |u|, so no numerical rank test can see it. In
  `num/ro2_check.py` |u| ≤ 10⁻²⁸⁷.
* (RO-D) holds in the example of §2d. There D_ρ = {(w, 1 + w, a)} in O_ρ, and the characters in
  {e₃, e₄}^⊥ restrict to w^{μ₁}(1 + w)^{μ₂}. (RO-w) holds there too: K times the deviation from
  the limit converges to a non-zero constant.

**Numerical check** (`num/zbc2_check.py`, output `num/zbc2_check.out`). The rigid example (kind P
of `num/s2_check.py`), at 110 digits.
* *Method.* The script evaluates all monomials of degree ≤ D in the eight coordinates (y, s) at
  three sets of points, and compares the numerical ranks.
  * Random points of X × W give the rank of the degree-≤ D part of the coordinate ring: 33 of 45
    for D = 2, and 96 of 165 for D = 3.
  * The plane family uses the exponential points over the sheets (p₃, 2p₃ + δ), with |δ| ≤ 3 or 4
    and p₃ ≥ 6.
  * The ray family uses the single sheet δ = 0.
* *Plane family.* It has rank 33 and 96, with singular values 1.3·10⁻¹⁸ and 1.3·10⁻³⁹ just above
  the cut, and ≤ 10⁻⁹⁷ just below it. So no polynomial of degree ≤ 3 vanishes on these points
  unless it vanishes on X × W.
* *Ray family.* It reaches rank 33 for D = 2. For D = 3 its singular value at position 96 is
  6·10⁻¹¹², below the noise floor. Its points converge to P too fast to certify rank 96 at this
  precision, so the test says nothing about a single ray.

**Rays at s = 1: the Puiseux criterion (Lemma ND_P, Corollary RD₂, Proposition Z_LS₂).** At a
rational ξ₀ with s = 1, the sheets along ker L(ξ₀) ∩ ℤⁿ ⊇ ℤω, ω := Nξ₀ primitive, form rays
p₁ + 𝔪ω. The "What is left" list below asked for two things.
* A two-variable form of Lemma RR. This is Lemma RR_K of `CURVE_FIBRES.md` §7e: its o-minimal
  proof does not see the dimension of W.
* A relation-lattice condition of the kind (OP3). It can be replaced by a local criterion at the
  limit point of the ray curve. A curve that runs into a boundary point of W̄ without being a
  Puiseux branch there lies in no analytic curve germ, so no character is constant on it.

> **Lemma ND_P (the Puiseux criterion) [P].** Let W ⊆ (ℂ^×)ⁿ be a free irreducible surface and
> P ∈ W̄ a boundary point of a tropical compactification at which W̄ is smooth. P is either a
> point of a boundary curve D off the corners, with coordinates (u, γ) and D = {u = 0}, or a
> regular corner, with coordinates (u₁, u₂). Let s: S → W be holomorphic on a sector S, with
> s(𝔪) → P as 𝔪 → ∞ in S. Suppose:
> * **(NP)** no analytic curve A in a neighbourhood of P contains s(𝔪) for all large 𝔪 ∈ S.
>
> Then no character s^μ with μ ∈ ℤⁿ ∖ 0 is constant along s(S). (NP) holds in each of these cases.
> * **(a) Off the corners.** Along the curve, γ is not of the form λ(u^{1/N}) with λ a convergent
>   power series, for any N and any branch of the root. This holds for instance if
>   γ = P(u) + c·u^r(log u)^j(1 + o(1)), with P a polynomial in u^{1/N}, r ∈ ℚ, j ∈ ℤ ∖ {0} and
>   c ≠ 0.
> * **(b) At a corner.** Along the curve, log|u₂|/log|u₁| → θ, and either θ ∉ ℚ, or θ = a/b in
>   lowest terms and b·log u₂ − a·log u₁ is not a constant plus a convergent power series in
>   u₁^{1/N}.

*Proof.*
1. **A constant character gives an analytic curve.** Suppose s^μ ≡ c along s(S). Then c ≠ 0, ∞.
   * *Off the corners.* Near P, s^μ = u^{μ·v_ρ}h(u, γ)^μ with h holomorphic and non-vanishing.
     Since u → 0 along the curve while s^μ stays at c, μ·v_ρ = 0.
     So the curve lies in A := {h^μ = c}.
   * *At a corner.* s^μ = u₁^{m₁}u₂^{m₂}h^μ, with m_i := μ·v_i. If m₁, m₂ ≥ 0, not both zero, then
     s^μ → 0; if both are ≤ 0, it tends to ∞. So either m₁ = m₂ = 0 and A := {h^μ = c}, or, say,
     m₁ > 0 > m₂, and A := {u₁^{m₁}h^μ = c·u₂^{−m₂}}.
   * In both cases A is analytic near P, and A is not a neighbourhood of P, since s^μ is
     non-constant on W, which is free. So A is an analytic curve, against (NP).
2. **(a).** Every germ of analytic curve at P is a finite union of irreducible germs: D itself
   and branches γ = λ_i(u^{1/N}).
   * The curve has u ≠ 0, so it avoids D.
   * It is connected, and distinct branches meet only at P. So for large 𝔪 it would lie in one
     branch, and γ = λ_i(u^{1/N}) along it.
   * In the example, γ − P(u) would be ≍ u^r(log u)^j, while a Puiseux series minus a polynomial
     in u^{1/N} is 0 or ≍ u^{r′} with r′ rational. A ratio u^{r−r′}(log u)^j with j ≠ 0 has no
     non-zero finite limit.
3. **(b).** An irreducible germ at the corner other than the axes is t ↦ (t^{N₁}φ₁(t), t^{N₂}φ₂(t))
   with φ_i(0) ≠ 0. Along it, log|u₂|/log|u₁| → N₂/N₁ ∈ ℚ.
   * If N₂/N₁ = a/b in lowest terms, then u₂^b/u₁^a = φ₂(t)^b/φ₁(t)^a.
   * t is a convergent power series in u₁^{1/N₁}. So b·log u₂ − a·log u₁ is a constant plus a
     convergent power series in u₁^{1/N₁}. ∎

> **Corollary RD₂ (density from one ray) [P].** Let X be irreducible and W a free surface.
> Suppose a chart gives, for every large integer 𝔪, an exponential point over the sheet
> p₁ + 𝔪ω. Suppose these points are the values at integers of a ray curve
> 𝒟 = {(y(𝔪), s(𝔪)) : 𝔪 ∈ S} ⊂ X × W, holomorphic in 𝔪 and definable in ℝ_{an,exp}, with
> y − log s ∈ 2πi(p₁ + ℂω) on 𝒟. If s(𝔪) tends to a boundary point P with (NP), then the
> exponential points of X × W are Zariski dense in X × W.

*Proof.* Let G vanish at the exponential points.
* The proof of Lemma RR_K applies: G∘𝒟 is definable on a real half-line and vanishes at every
  large integer, so it vanishes on a half-line, hence on 𝒟.
* By Lemma ND_P no character is constant on s(𝒟). In particular (ND) holds: no s^μ with
  0 ≠ μ ∈ ω^⊥ is constant on 𝒟.
* The proof of Lemma A_K applies: Ax's theorem makes 𝒟 Zariski dense in X × W. ∎

> **Proposition Z_LS₂ (density on rays of s = 1 log-scale points) [P].** Assume the setting of §3
> with w* omitted, X irreducible and W free, and let ξ₀ be rational, with ω := Nξ₀ ∈ ℤⁿ
> primitive.
> * **(a) Case (α).** Let p₁ be a sheet with q·p₁ = −j₀ such that h_D(γ∞) + 2πiL₂′·p₁ + c″ = 0 has
>   a solution γ∞ with h_D′(γ∞) ≠ 0 and κ(γ∞) ≠ 0. Put Z₀ := 2πip₁ + log h(0, γ∞). Suppose:
>   * **(ρ)** N₂′(Z₀ + v_ρL) is not a constant multiple of N₁′(Z₀ + v_ρL), as polynomials in L.
>
>   Then the exponential points of X × W are Zariski dense.
> * **(b) Real corner charts.** In case (γ), at a regular corner with the sign condition
>   (Theorem LS₂c), every sheet p₁ with q·p₁ = −j₀ gives a ray.
>   * If t := −ζ = −(r·v_ρ)/(r·v_{ρ′}) is irrational, the exponential points of X × W are Zariski
>     dense.
>   * If t is rational, the same holds under **(ρ_c)**: N₂′/N₁′ is not constant along the chart
>     family Z = 2πip₁ + v_ρL₁ + v_{ρ′}ℓ₂(L₁) + log h(0) of step 3 of Theorem LS₂c.

*Proof.*
1. **Ray curves.** Along p = p₁ + 𝔪ω, the offset δ = p − Kξ₀ = p₁ is fixed, with K := N𝔪. So the
   chart equations depend on 𝔪 only through K and log K.
   * The proofs of Theorems LS₂ and LS₂c solve them by Rouché in a polydisc around the prediction.
     The same works for complex 𝔪 in a sector, and the solution is unique there, so it is
     holomorphic in 𝔪.
   * It is definable in ℝ_{an,exp}, as in Lemma RR_K. The equations are built from polynomials,
     log, and the restricted analytic functions h and κ near P.
   * In case (γ), Λ is real, so the prediction e^{L₁} ≍ K^{−1/Λ}(log K)^{1/Λ} does not rotate.
   * On the ray curve, y − log s = 2πi(p₁ + 𝔪ω).
2. **(a): the expansion along D.** Row 1 of §4 gives
   1/(2πiK) = −κ(γ)u^k(1 + O(u))/N₁′(Z) + O(|Z|³/K²)/N₁′(Z).
   * Substitute this into row 2, which in case (α) has no term in L at leading order. With
     A := L₂′·∂_u log h(0, γ∞) and ρ := N₂′/N₁′, row 2 becomes
     h_D′(γ∞)(γ − γ∞) = −Au + κ(γ∞)u^kρ(L) + O(u²(log u)^C + u^{k+1}(log u)^C).
     The remainder collects |γ − γ∞|², u|γ − γ∞|, the u- and γ-dependence of N_i′(Z), and
     |Z|³/K² ≍ u^{2k}/|L|.
   * ρ(L) is a ratio of polynomials of degree ≤ 2 in L, non-constant by (ρ). So as |L| → ∞,
     ρ = ρ₀ + ρ_jL^j(1 + o(1)) for some j ∈ ℤ ∖ {0} and ρ_j ≠ 0: j > 0 if deg N₂′ > deg N₁′,
     and j < 0 otherwise.
   * Solving by the implicit function theorem, γ = λ(u) + (κ(γ∞)ρ_j/h_D′(γ∞))·u^kL^j(1 + o(1)),
     with λ analytic. The constant part ρ₀ is absorbed in λ. Truncating λ at order u^k gives the
     form of Lemma ND_P(a), with r = k. Lemma ND_P(a) applies.
3. **(b).** By the rates of Theorem LS₂c, Re L₂/Re L₁ → θ₂/θ₁ = t.
   * If t ∉ ℚ, Lemma ND_P(b) applies.
   * If t = a/b, step 2 of Theorem LS₂c gives b·log u₂ − a·log u₁ = b(L₂ + ζL₁). Its expansion is
     a constant, plus terms analytic in (u₁, u₂), plus
     −(b/λ′)κ̂e^{kL₁+k′L₂}ρ_c(L₁)(1 + o(1)).
   * The last term is a monomial in (u₁, u₂) times the ratio ρ_c of N₂′ and N₁′ along the
     family. Along the curve u₂ = c₀u₁^t(1 + o(1)). So, as in step 2, under (ρ_c) this term has a
     part c·u₁^{k+k′t}L₁^j(1 + o(1)) with j ≠ 0 and c ≠ 0.
   * The other terms are analytic in (u₁^{1/b}, b(L₂ + ζL₁)) and small. Solving for b(L₂ + ζL₁),
     it is a constant plus a convergent power series in u₁^{1/b}, plus that part. This is not of
     the form excluded in Lemma ND_P(b), which applies.
4. Corollary RD₂. ∎

*Remarks.*
* **n = 4.**
  * Outside real type (L₂′ not real modulo q), ker L ∩ ℝ⁴ = ℝξ₀, so a non-zero rational kernel
    makes ξ₀ rational. In real type, ker L ∩ ℝ⁴ = T_{ξ₀}C′_ℝ is a plane, and the proposition
    applies at the rational points of C′_ℝ, if there are any.
  * At a rational ξ₀, case (α) needs ξ₀ ∥ v_ρ. Otherwise L₂′, which vanishes on ξ₀ and v_ρ, would
    be rational modulo q, and s = 2.
  * So for n = 4 the proposition covers the real corner charts with t irrational at rational real
    points, which is the generic real case there, and case (α) when ξ₀ ∥ v_ρ.
* **What it does not cover.**
  * ~~*Case (β).* The sheets drift (|δ_K| ≍ log K), so each sheet carries points only for K in a
    window of bounded log-length. Uniform finiteness in ℝ_{an,exp} still makes G vanish on the
    curve of one long window. But that curve does not run into a point of D: γ moves along an
    arc. So Lemma ND_P does not apply, and (ND) there is not shown.~~ *Since then:*
    Proposition Z_LS₂β below, under (D-free). The windows further and further out turn the exact
    identity of a constant character into an identity on D.
  * ~~*Complex ζ.* LS₂c points spiral along a ray (arg u₁ ≍ log K). The ray curve is not
    definable, and Lemma RR_K does not apply.~~ *Since then:* Proposition Z_LS₂c below. The
    windows of the ray curve are definable once the rotating phase is a parameter (Lemma UF), and
    a spiral lies on no Puiseux branch.
  * *Irrational ξ₀.* There are no rays. *Since then:* segments along rational approximations
    replace them in cases (α) and (β) (Proposition Z_LS₂ι below); the real corner charts there
    remain.
  * *Degenerate data.* (ρ) failing in case (α), and t rational with (ρ_c) failing.
* **Numerics** (`num/zls2_check.py`, output `num/zls2_check.out`).
  * *The example.* n = 4, real type, ξ₀ = e₂, q = e₁ and r = (0, 0, √2, −1), so s = 1 and
    ker L ∩ ℤ⁴ = ℤe₂. W has a regular corner on the rays e₃ and e₄, so t = √2.
  * *The ray.* On the ray of sheets (0, K, 1, −2), Newton from the LS₂c prediction finds the
    exponential points for K = 10² … 10³⁰. Residuals are ≤ 10⁻⁵⁹, and Re L₂/Re L₁ rises from 1.25
    to 1.407, towards √2.
  * *Rank test.* At 140 digits, the 45 monomials of degree ≤ 2 in (y, s), evaluated at 60 points
    of this one ray (K = 40, …, 276), have rank 40. Random points of X × W also give rank 40: the
    five relations are Φ₁, Φ₂ and three quadrics of W. On the ray the 40th singular value is
    3.7·10⁻⁵⁸ and the 41st is 8.0·10⁻¹⁴².
  * So no quadric vanishes on the points of one ray unless it vanishes on X × W. The singular
    values along a ray decay geometrically, as for any one-parameter analytic family, which is
    why 140 digits are needed.
  * *A precision fix.* The first version of the script kept 2πi and the coincidence value at the
    60 digits of the first table. That put e^y off W by about K·10⁻⁶¹, so at 140 digits the W
    relations held only to about 10⁻⁵⁸, and the 41st singular value was 1.9·10⁻¹¹⁷. With the
    constants recomputed at the working precision the relations hold to 10⁻¹³⁸. The rank (40) and
    the 40th singular value are unchanged.

**Windows: spiralling corners and drifting sheets (Lemmas UF and RK, Propositions Z_LS₂c and
Z_LS₂β).** Two of the gaps left by Proposition Z_LS₂ at a rational ξ₀ have the same cause. Lemma
RR_K needs the ray curve to be definable on a half-line. A spiralling ray is definable only on
pieces of bounded log-length, once its phase is taken as a parameter, and a drifting sheet
carries points only on such a piece. A bound on the number of zeros that is uniform over a
definable family of such pieces replaces the half-line.

> **Lemma UF (windows) [P].** Let 𝒫 ⊆ ℝ^a, and for c ∈ 𝒫 let I_c ⊂ ℝ be an interval and
> Γ_c: I_c → ℂ^N real-analytic. Suppose that {(c, t) : c ∈ 𝒫, t ∈ I_c} and the real and imaginary
> parts of (c, t) ↦ Γ_c(t) are definable in ℝ_{an,exp}. Then for every polynomial G there is B
> such that: if G∘Γ_c vanishes at more than B points of I_c, it vanishes on I_c.

*Proof.* The set {(c, t) : t ∈ I_c, G(Γ_c(t)) = 0} is definable. By cell decomposition there is
a B such that each of its fibres over 𝒫 is a union of at most B points and open intervals (van
den Dries, *Tame topology and o-minimal structures*, Ch. 3). A fibre with more than B points
contains an interval, and G∘Γ_c is real-analytic on I_c. ∎

* **Unfolded phases.** Suppose Γ(K) = Γ̃(K, e^{iψ(K)}) for K ≥ K₁, where Γ̃ is definable on
  [K₁, ∞) × S¹ and ψ is a definable real function with |ψ(K₀τ) − ψ(K₀)| ≤ C for τ ∈ [1, 2]. For
  instance ψ = β log K + O(log log K) with β ≠ 0, for which e^{iψ} is not definable.
  * On the window [K₀, 2K₀] put Γ_{K₀,φ}(τ) := Γ̃(K₀τ, φ·e^{i(ψ(K₀τ)−ψ(K₀))}) for τ ∈ [1, 2]
    and (K₀, φ) ∈ [K₁, ∞) × S¹.
  * This family is definable, since sin and cos are evaluated only on [−C, C]. The windows of Γ
    are its members with φ = e^{iψ(K₀)}.
  * Finitely many phases ψ₁, …, ψ_m are unfolded in the same way, with φ ∈ (S¹)^m.
* **Corollary UF (rays) [P].** Let Γ be the ray curve of a ray p₁ + 𝔪ω, with K = N𝔪, holomorphic
  in 𝔪 on a sector and of the form above. If G vanishes at its exponential points at all large
  integers 𝔪, then G vanishes on Γ.
  * A window [K₀, 2K₀] with K₀ > N(B + 1) contains more than B of those integers. So G∘Γ vanishes
    on every such window, hence on the sector.
  * This replaces Lemma RR_K where the ray curve has a phase rotating like log K. Faster phases
    e^{iβK^α} with 0 < α < 1 need windows of length K^{1−α} instead.

> **Lemma RK (rank of the relation lattice) [P].** Let X ⊆ ℂⁿ be irreducible and free of
> dimension n − 2, and W ⊆ (ℂ^×)ⁿ a free irreducible surface. Let 𝒟 ⊂ X × W be an analytic curve
> germ with y − log s ∈ 2πi(p₁ + ℂω), where ω ∈ ℤⁿ ∖ 0, and with s non-constant on 𝒟. Put
> M := {μ ∈ ω^⊥ ∩ ℤⁿ : s^μ is constant on 𝒟}. If M = 0, 𝒟 is Zariski dense in X × W. Otherwise
> M has rank at least 2.

*Proof.*
* M is saturated: if s^{jμ} is constant, s^μ takes finitely many values, so it is constant. Let
  k := rank M. If k = n − 1 ≥ 2 there is nothing to show, so let k ≤ n − 2.
* Extend a basis μ₁, …, μ_k of M to a basis μ₁, …, μ_{n−1} of ω^⊥ ∩ ℤⁿ. On 𝒟,
  e^{μ_j·y} = s^{μ_j}e^{2πiμ_j·p₁}. The n − 1 − k functions μ_j·y with j > k are ℚ-linearly
  independent modulo constants. So Ax's theorem gives
  tr.deg ℂ(μ_j·y, s^{μ_j})_{j>k} ≥ n − k.
* These functions are regular on X × W, so the Zariski closure of 𝒟 has dimension ≥ n − k. For
  k = 0 that is dim(X × W), and 𝒟 is Zariski dense.
* For k ≥ 1 the closure lies in X_M × W_M. Here X_M ⊂ X is cut out by the k rational linear
  forms μ_j·y (j ≤ k), which are constant on 𝒟, and W_M ⊂ W by the characters s^{μ_j}.
  Freeness of X and of W makes both proper: dim X_M ≤ n − 3 and dim W_M ≤ 1. So n − k ≤ n − 2,
  that is, k ≥ 2. ∎

* So (ND) can fail on a ray curve only through two independent characters at once. The
  y-projection of the curve then lies in X ∩ A for a rational affine subspace A of codimension k,
  with excess dimension at least 1.

> **Proposition Z_LS₂c (spiralling corner rays) [P].** Assume the setting of §3 with w* omitted,
> X irreducible and W free, and let ξ₀ be rational with ω := Nξ₀ ∈ ℤⁿ primitive. Let P_c be a
> regular corner of D at which Theorem LS₂c applies, and suppose ζ ∉ ℝ. Then the exponential
> points of X × W are Zariski dense in X × W.

*Proof.*
1. **The ray curve.** Fix a sheet p₁ with q·p₁ = −j₀, and the branch m of step 4 of Theorem LS₂c.
   As in step 1 of Proposition Z_LS₂, the solutions along p₁ + 𝔪ω, with K = N𝔪, form a ray
   curve 𝒟, holomorphic in 𝔪 on a sector, with y − log s ∈ 2πi(p₁ + ℂω) on 𝒟.
2. **Unfolding.** Let L⁰ = (L₁⁰, L₂⁰) be the prediction of steps 2–4 of Theorem LS₂c, with
   L₂⁰ := −ζL₁⁰ − B/λ′, and write L = L⁰ + ℓ, so that ℓ = o(1) on 𝒟.
   * L⁰ is definable in ℝ_{an,exp} as a function of K: L₁⁰ solves a fixed-point equation built
     from log K and the logarithm of a polynomial in L₁⁰ whose argument converges.
   * The arguments of u₁⁰ = e^{L₁⁰} and u₂⁰ = e^{L₂⁰} grow like log K. But the balance of row 1
     involves only u₁^ku₂^{k′} = e^{kL₁+k′L₂}, and Im(kL₁⁰ + k′L₂⁰) = Im(ΛL₁⁰) − k′ Im(B/λ′)
     converges. So one angle carries the rotation: ψ := Im L₂⁰ if k′ = 0, and ψ := Im L₁⁰/k′ if
     k′ ≥ 1. Then (arg u₁⁰, arg u₂⁰) = (Θ/k, ψ), respectively (k′ψ, (Θ − kk′ψ)/k′), with
     Θ := Im(kL₁⁰ + k′L₂⁰).
   * Replace e^{iψ} by a free φ ∈ S¹ in u₁ and u₂. Then φ cancels in u₁^ku₂^{k′}, and enters only
     the O(|u|) corrections. So the Rouché argument of Theorem LS₂c is uniform in φ, and gives a
     unique solution ℓ(K, φ) near 0.
   * As in Lemma RR_K, ℓ(K, φ) is definable on [K₁, ∞) × S¹. The equations are built from
     polynomials in (K, log K, L), real powers of K, and restricted analytic functions: h and κ̂
     near P_c, and exp, sin and cos on bounded sets.
   * 𝒟 is its restriction to φ = e^{iψ(K)}, and ψ(K₀τ) − ψ(K₀) is bounded for τ ∈ [1, 2].
3. **G vanishes on 𝒟**, by Corollary UF.
4. **(NP).** Along 𝒟, Re L₁ and Re L₂ tend to −∞, by (CC), and L₂ = −ζL₁ + O(1).
   * For integers a and b ≥ 1, bL₂ − aL₁ = −(bζ + a)L₁ + O(1), and bζ + a ≠ 0 because ζ ∉ ℝ.
   * So b·log u₂ − a·log u₁ is unbounded along 𝒟, and it is not a constant plus a convergent
     power series in u₁^{1/N}. Lemma ND_P(b) applies, whether or not the limit of
     log|u₂|/log|u₁| is rational.
5. Lemma ND_P gives (ND), and Lemma A_K makes 𝒟 Zariski dense, as in Corollary RD₂. ∎

* 𝒟 is still not definable on a half-line, since arg u₂ (or arg u₁) grows like log K. Only its
  windows are, after unfolding.
* No condition of the kind (ρ_c) is needed: a spiral lies on no Puiseux branch.

> **Proposition Z_LS₂β (drifting sheets) [P].** Assume the setting of §3 with w* omitted, X
> irreducible and free, W free, and ξ₀ rational with ω := Nξ₀ ∈ ℤⁿ primitive. Assume case (β) of
> Theorem LS₂ with its hypotheses, and:
> * **(D-free)** the only characters s^μ with μ ∈ v_ρ^⊥ ∩ ℤⁿ that are constant on D are the
>   powers of χ.
>
> Then the exponential points of X × W are Zariski dense in X × W.

*Proof.*
1. **Windows.** Along a ray of sheets p₁ + 𝔪ω with q·p₁ = −j₀, the offset δ = p₁ is fixed, with
   K = N𝔪. Step 3 of Theorem LS₂ gives points there for the K at which r_K, which moves along a
   line at speed |λ|/k in log K, lies in the disc where h_D is inverted.
   * These K form a window. For the sheets that the drift uses, its log-length is bounded below,
     so for |p₁| large it contains arbitrarily many integer multiples of N.
   * On the window, γ stays in a fixed compact subset U of D̃° and u does not rotate. So, as in
     Lemma RR_K, the window curves 𝒟_{p₁}, taken over real p₁ in the hyperplane q·p = −j₀, form
     a definable family, holomorphic in 𝔪. On each, y − log s ∈ 2πi(p₁ + ℂω).
   * By Lemma UF, G vanishes on 𝒟_{p₁} for every lattice sheet p₁ that the drift uses, once
     |p₁| is large.
2. If (ND) holds on one 𝒟_{p₁}, Lemma A_K ends the proof. Otherwise, for every such p₁, the
   lattice M_{p₁} of Lemma RK (for the curve 𝒟_{p₁}) is non-zero, so it has rank at least 2.
3. **A character almost orthogonal to q.** span_ℝ M_{p₁} has dimension at least 2, so it
   contains a unit vector e ⊥ q, and the directions of its lattice vectors are dense in its unit
   sphere. Choose μ_{p₁} ∈ M_{p₁} with |μ̂ − e| < 1/|p₁|, where μ̂ := μ_{p₁}/|μ_{p₁}|.
4. **The identity along a window.** Write s = u^{v_ρ}h(u, γ) near D, with continuous branches.
   * s^{μ_{p₁}} is constant on 𝒟_{p₁}, so (μ̂·v_ρ)L + μ̂·log h(u, γ) is constant along the window.
   * Row 2 of §4 reads λL + h_D(γ) = −c″ − 2πiL₂′·p₁ + O(u) + O(|Z|²/K) there, with
     |Z| = O(log K).
   * Eliminating L, Ψ_μ̂(γ) := (μ̂ − (μ̂·v_ρ/λ)L₂′)·log h(0, γ) is constant along the arc that γ
     traces in U, up to an error that tends to 0 as |p₁| → ∞.
5. **The limit.** The arcs lie in U, and their images under h_D have length bounded below.
   Indeed Δh_D = −λΔL + o(1) along the window, and row 1 gives
   ΔL = −k^{−1}(Δ log K + Δ log κ(γ)) + o(1), where |Δ log κ(γ)| ≤ C|Δh_D| on U. So
   |Δh_D| ≥ c·Δ log K for a constant c > 0. Along a subsequence, μ̂ → μ̂_∞ with μ̂_∞ ⊥ q, and the
   arcs converge to a non-degenerate arc Γ ⊂ U. So Ψ_{μ̂_∞} is constant on Γ, hence on D̃°.
6. **Ax's theorem on D.** The complex linear form ℓ := μ̂_∞ − (μ̂_∞·v_ρ/λ)L₂′ vanishes on v_ρ, so
   it is a form on the Lie algebra of the orbit O_ρ, and it is constant on log D.
   * By (D-free), D lies in no coset of a proper subtorus of the coset {χ = w*} ∩ O_ρ. By Ax's
     theorem the coordinates of log D in that coset are algebraically independent over ℂ. So
     the only complex forms constant on log D are the multiples of q, and ℓ = cq.
   * If μ̂_∞·v_ρ ≠ 0, then L₂′ ≡ (λ/(μ̂_∞·v_ρ))·μ̂_∞ modulo ℂq: on q^⊥, L₂′ is a complex multiple
     of a real form. Then G = L₂′(q^⊥ ∩ ℤⁿ) lies in a real line, which contradicts the
     cocompactness of G in case (β).
   * If μ̂_∞·v_ρ = 0, then μ̂_∞ = cq. But μ̂_∞ is a unit vector orthogonal to q. ∎

*Remarks.*
* **Why the limit is needed.** One window is a piece of curve of bounded log-length, and it does
  not run into a point of W̄: γ moves along an arc of D. So Lemma ND_P says nothing about one
  window. The drift supplies windows ever further out, along which the exact identity of step 4
  becomes an identity on D. Lemma RK keeps the characters away from the direction of q, where
  the limit would say nothing.
* **(D-free)** fails only if D lies in a coset of a subtorus of codimension 2 in O_ρ. For n = 4
  that means that D is itself a coset of a 1-dimensional subtorus.
* **Sheets beyond their windows.** The window curve of a sheet continues analytically in K. In
  the example below the continuation exists up to K = 10³⁰, and its point of D winds round a
  corner of D. So there the sheet carries exponential points far beyond its window, which
  Theorem LS₂(β) does not claim. The proof does not use this.
* ~~**A good corner when D·D > 0.** Applying L₂′ to the balancing identity of Corollary BC gives
  Σ_j m_jλ′_j = −(D·D)λ, with λ′_j := L₂′·v_{ρ_j} over the corners. If D·D > 0, some corner has
  Re(λ′_j/λ) < 0, that is, Re ζ_j < 0. If moreover χ ≢ w* on the curve through that corner
  (k′ = 0), then Λ = k and (CC) holds there.~~ *Correction:* by Lemma DD (§4a) a coincidence
  curve has D·D ≤ 0, so this never applies. What survives is D·D = 0.
  * Then no corner lies on another coincidence curve, so k′ = 0 and Λ = k at every corner, and
    Σ_j m_jλ′_j = 0.
  * So unless every λ′_j/λ is purely imaginary, some corner has Re(λ′_j/λ) < 0, that is,
    Re ζ_j < 0, and (CC) holds there.
  * Theorem LS₂c then applies there under (ν), with every sheet and no disc hypothesis, and
    Proposition Z_LS₂c or Z_LS₂(b) gives density.
* **Numerics** (`num/zls2c_check.py`, output `num/zls2c_check.out`).
  * *Spiral (Part A).* The example of `num/zls2_check.py`, with r = (0, 0, 1.2 + 0.8i, −1).
    * So ζ = −1.2 − 0.8i, Λ = 1, and (CC) holds. On the ray of sheets (0, K, 1, −2) the points
      exist for K = 10² … 10³⁰. The normalised X-equations hold to 10⁻¹⁰², and e^y lies on W
      to 3·10⁻⁷¹.
    * Re L₂/Re L₁ tends (slowly) to the rational number 6/5. But 5L₂ − 6L₁ = 4iL₁ + const + O(u),
      with the O(u) term 3·10⁻²⁷ at K = 10³⁰. So it diverges, and arg u₂ = Im L₂ tends to −∞.
    * At 140 digits, the 45 monomials of degree ≤ 2 in (y, s) have rank 40 at 60 points of this
      one ray (K = 40, …, 276), as at random points of X × W. The cut is 1.7·10⁻⁶¹ | 7.8·10⁻¹⁴².
  * *Drifting sheet (Part B).* The case (β) example of `num/ls2_check.py`, k = 1, sheet
    (p₃, p₄) = (1, −1). Theorem LS₂(β) uses this sheet for K in a window near 10³ … 10⁵.
    * Continued by Newton in small steps of log K, the solution exists for every K up to 10³⁰,
      with log|u|/log K → −1. Its point g of D winds round the corner g = −cc, 3.4 times by
      K = 10³⁰, with |cc + g| between 0.028 and 0.048. At that corner ζ = l₃/(3l₄) has real
      part 0.017 > 0, so the winding slowly recedes from it.
    * At integer K these are exponential points, to 10⁻⁴² at K = 10³⁰.
    * Rank tests at 140 digits, degree ≤ 2: 60 points of the window (K = 1000, …, 17789) and 60
      points far beyond it (K ≈ 10⁸ … 1.8·10⁹) both have rank 42, as random points of X × W
      do. The cuts are 2.4·10⁻⁶² | 1.9·10⁻¹⁴¹ and 1.5·10⁻⁹⁰ | 2.8·10⁻¹⁴¹.
  * So no quadric vanishes on the points of one spiralling ray, or of one window of one drifting
    sheet, unless it vanishes on X × W.

**Irrational ξ₀: segments (Proposition Z_LS₂ι).** At an irrational ξ₀ there are no rays of
sheets. But a rational direction ω close to that of ξ₀ gives segments p₀ + jω that stay in the
chart for many steps, and Lemma UF applies to them as to windows.

> **Proposition Z_LS₂ι (irrational ξ₀) [P].** Assume the setting of §3 with w* omitted, X
> irreducible and free, W free, and ξ₀ irrational.
> * **(β)** In case (β) of Theorem LS₂, with its hypotheses and (D-free), the exponential points
>   of X × W are Zariski dense in X × W.
> * **(α)** In case (α) of Theorem LS₂, with its hypotheses, the same holds under three
>   conditions:
>   * **(Seg)** L₂′ does not vanish on the identity component V_ξ of the closure of the image of
>     q^⊥ ∩ ℤⁿ in q^⊥/ℝξ₀. (V_ξ is all of q^⊥/ℝξ₀ when ξ₀ lies in no proper rational subspace of
>     q^⊥, by Kronecker's theorem.)
>   * **(ν₁)** N₁′ has positive degree in L along the chart family.
>   * **(D-free⁺)** the only functions s^μ(χ/w* − 1)^m, with (μ, m) ∈ ℤⁿ × ℤ and μ·v_ρ + mk = 0,
>     that are constant on D are the powers of χ.

*Proof.* For p in the hyperplane q·p = −j₀ put K(p) := p·ξ₀/|ξ₀|² and δ(p) := p − K(p)ξ₀. Let ω̄
be the image of ω ∈ q^⊥ ∩ ℤⁿ in q^⊥/ℝξ₀. Along a segment p₀ + jω, K grows by ω·ξ₀/|ξ₀|² per
step and δ moves by ω̄ per step.
1. **The chart family.** For real p in the region of the chart, the proof of Theorem LS₂ solves
   the equations near the prediction. The solution Ψ(p) = (y(p), s(p)), with y − log s = 2πip, is
   real-analytic and, as in Lemma RR_K, definable. At lattice p it is an exponential point. So
   the curves t ↦ Ψ(p₀ + tω), over real (p₀, ω), form a definable family. By Lemma UF, G
   vanishes on the curve of every segment with more than B lattice points in the chart.
2. **(β): long segments with a fixed offset.** By Dirichlet's theorem there are ω ∈ q^⊥ ∩ ℤⁿ,
   |ω| → ∞, with ω·ξ₀ > 0 and |ω̄| ≤ C|ω|^{−1/(n−2)}.
   * Put K₀ := |ω|^{1+1/(2n−4)}, and take J ≍ K₀/|ω| = |ω|^{1/(2n−4)} steps, so that K grows from
     K₀ by a fixed factor e^c. The offset moves by J|ω̄| ≲ |ω|^{−1/(2n−4)} → 0.
   * Step 3 of Theorem LS₂ supplies a lattice point p₀ with K(p₀) ≈ K₀ at which |r_K| is at most
     the covering radius of G. For c small, r_K stays in the disc of the disc hypothesis along the
     segment, so the whole segment is in the chart.
   * Such a segment is a window of Proposition Z_LS₂β, up to an offset drift o(1). Steps 2–6 of
     that proof apply verbatim, with (D-free).
3. **(α): transverse segments.** By (Seg) fix ē ∈ V_ξ with L₂′·ē ≠ 0. For small η > 0 choose ω
   with |ω̄ − ηē| < η², and J := ⌊ε′/η⌋ steps. Start at a lattice point p₀ given by the Kronecker
   step of Theorem LS₂(α), with K(p₀) ≥ J²|ω|. Then along the segment K changes by a factor
   1 + O(1/J), while δ moves by ε′ē + O(ε′η).
   * Row 2 moves h_D(γ) by −2πiε′L₂′·ē + o(1): γ traces an arc of length ≍ ε′.
   * Row 1 gives L = k^{−1}log(−N₁′(Z)/(2πiKκ(γ))) + o(1). By (ν₁), and since K and Z change
     only by factors 1 + o(1) and O(1), ΔL = −k^{−1}Δ log κ(γ) + o(1).
   * If (ND) fails on all these segments, Lemma RK gives μ with μ̂ := μ/|μ| nearly orthogonal to
     q and s^μ constant along the segment. With the two items above this reads:
     Ψ̃_μ̂(γ) := μ̂·log h(0, γ) − (μ̂·v_ρ/k)·log κ(γ) is constant along the arc, up to o(1).
   * Let η → 0. Along a subsequence μ̂ → μ̂_∞ ⊥ q and the arcs converge to a non-degenerate arc.
     So Ψ̃_{μ̂_∞} is constant on that arc, hence on D̃°.
   * Ψ̃_{μ̂_∞} is the complex linear form ℓ := (μ̂_∞, −μ̂_∞·v_ρ/k) applied to log D̂, where
     D̂ := (h(0, γ), κ(γ)). Rescaling u by f maps (h, κ) to (hf^{−v_ρ}, κf^{−k}), and ℓ vanishes
     on (v_ρ, k). So ℓ is a form on the Lie algebra of the quotient torus T̂ of (ℂ^×)^{n+1} by the
     rescalings, and D̂ is a curve in T̂. The characters of T̂ restrict on D̂ to the functions of
     (D-free⁺).
   * By (D-free⁺), D̂ lies in no coset of a proper subtorus of the coset {χ = w*} of T̂. By Ax's
     theorem, as in step 6 of Proposition Z_LS₂β, the only complex forms on Lie T̂ constant on
     log D̂ are the multiples of (q, 0). So μ̂_∞ ∥ q, which is false. ∎

*Remarks.*
* **What the two cases use.** In (β) the growth of K moves γ, through the term λL of row 2, as
  in a window. In (α) row 2 has no such term, so the motion must come from the offset, and the
  coincidence function enters through κ. That is why (α) needs the stronger (D-free⁺).
* **n = 4.** At an irrational ξ₀ ∦ v_ρ, case (α) forces real type: L₂′ vanishes on ξ₀ and v_ρ,
  so modulo q it is a multiple of a real form. So for n = 4 outside real type the irrational case
  is (β), and Proposition Z_LS₂ι(β) covers it under (D-free).
* **Not covered:** the real corner charts (case (γ), Theorem LS₂c with ζ real) at irrational ξ₀.
  There the points converge to a corner, and along a segment only the rates of u₁ and u₂ move.
* **Numerics** (`num/zls2i_check.py`, output `num/zls2i_check.out`).
  * *The example.* n = 4, ξ₀ = (0, 1, √2, √3), q = e₁, case (β) outside real type, with W and
    the coincidence curve as in `num/ls2_check.py`.
  * *The segment.* ω = (0, 326491, 461728, 565499) approximates the direction of ξ₀ to 2·10⁻⁴.
    Along 60 sheets p₀ + jω, from K = 1.2·10⁶, K grows by a factor 17, the offset moves by 0.013,
    and h_D(g) moves by 0.95. The X-equations hold to 10⁻⁵¹ relative to K, and e^y lies on W to
    10⁻⁵³.
  * *Rank test.* At 140 digits the 45 monomials of degree ≤ 2 in (y, s) have rank 42 at the 60
    points of the segment, as at random points of X × W. The cut is 1.8·10⁻⁸⁴ | 1.1·10⁻¹³⁶.
  * A first try with K growing only by a factor 1.5 gave a cut at the noise floor of 140 digits.
    The points of a short segment lie too close together to certify the rank at that precision.

**What is left of density at the boundary charts** (ROADMAP M2 step 4).
* **s = 1 with a rank-one rational kernel.** This is every s = 1 case when n = 4: the points of
  Theorems LS₂(α), (β) and LS₂c. *Since then:* Proposition Z_LS₂ above gives density on rays at
  rational ξ₀, in case (α) under (ρ), and at real corner charts when t ∉ ℚ or under (ρ_c).
  Propositions Z_LS₂c and Z_LS₂β add the corner charts with ζ ∉ ℝ and case (β) under (D-free),
  at rational ξ₀. At irrational ξ₀, Proposition Z_LS₂ι uses segments along rational
  approximations: case (β) under (D-free), and case (α) under (Seg), (ν₁) and (D-free⁺). What
  follows is the original analysis; it still applies to the real corner charts at irrational ξ₀.
  * Only rays of sheets are available, at log scale in u.
  * A ray curve projects to a curve in W. So a two-variable form of Lemma RR is needed, together
    with a relation-lattice condition of the kind (OP3) of `CURVE_FIBRES.md` §7i.
  * For LS₂c, planes of sheets do exist (no Kronecker condition), but the sheets in a plane spiral:
    arg u₂ grows linearly with r·δ. Lemma PL then fails for lack of definability. The face case of
    Theorem Z_m (`DENSITY_EM.md` §5), with its frequency separation, is the natural tool.
* RO₂ points at irrational ξ₀, where there are no rays; and the hypotheses (BC-ND), (RO-D) and
  (RO-w) when they fail.

## 5. Numerical check (`num/ls2_check.py`, output `num/ls2_check.out`)

* **Setting.** n = 4, and X = {Φ₁ = x₁, Φ₂ = x₂} with top forms F₁ = μy₁y₂ + Q₁(y₁, y₃, y₄) and
  F₂ = y₂(l₁y₁ + l₃y₃ + l₄y₄) + Q₂(y₁, y₃, y₄).
  * So ξ₀ = e₂ is a smooth real point of C, with rows μe₁ and (l₁, 0, l₃, l₄).
  * The row space contains q = e₁ and no other rational direction, since l₃/l₄ ∉ ℚ.
  * After reduction, L₂′ = (0, 0, l₃, l₄), and G = ℤl₃ + ℤl₄ is a lattice, since l₃/l₄ ∉ ℝ.
* **The surface.** W = {(w*(1 + κu^k), g, u(1 + ag + bu), (c + g)³(1 + eu))}.
  * s₁ = χ omits w* on W and equals it on D = {u = 0}, which lies over v_ρ = e₃.
  * So L₂′·v_ρ = l₃ ≠ 0, which is case (β).
  * Theorem GK and Proposition BR give nothing at ξ₀.
* **The computation.** For K = 10³, …, 10³⁰ and k = 1, 2:
  * the sheet p = (0, K, p₃, p₄) is chosen by the nearest lattice point to the drift target;
  * the exact 2 × 2 system is solved in (log u, log(c + g)) by Newton's method.
* **Results.**
  * The sheet grows like log K: |(p₃, p₄)|/log K stays near 0.16 for k = 1 and near 0.08 for
    k = 2, as the drift (1/k)·log K predicts.
  * The boundary point g stays in a bounded region.
  * log|u|/log K → −1/k, slowly: −0.91 and −0.46 at K = 10³⁰.
  * |u/u_pred − 1| decays like a power of K: down to 3·10⁻²⁵ for k = 1 and 7·10⁻¹⁶ for k = 2 at
    K = 10³⁰.
  * Residuals are ≤ 10⁻⁴⁴ relative to K.

**Corner chart (`num/corner_check.py`, output `num/corner_check.out`).**
* **Setting.** Real top forms (case γ) with ξ₀ = (0, 1, √2) for n = 3 and ξ₀ = (0, 1, √2, 0) for
  n = 4.
  * F₁ = y₁(a·y) + b₁y₁² + Q(√2y₂ − y₃, y₄) and F₂ = (r·y)(e·y) + y₁(f·y) + f₁₁y₁², with
    r = (0, √2, −1) and r = (0, √2, −1, √3) respectively.
  * So q = e₁ is the only rational direction in the row space, and L₂′ = e·r is real.
  * W = {(w*(1 + κu₁), u₁(1 + au₂), u₂(1 + bu₁ + cu₂)[, d + u₁ + eu₂])}. Here χ = s₁ omits w*, the
    corner u = 0 has v_ρ = e₂ and v_{ρ′} = e₃, and r·v_ρ = √2 > 0 > −1 = r·v_{ρ′}.
* **Results.** For K = 10³, …, 10³⁰, the exact 2 × 2 system in (log u₁, log u₂) has a solution for
  every K, with no tuning of the sheet.
  * Re log u₁/log K → −1, reaching −0.99 and −0.98 at K = 10³⁰.
  * Re log u₂/Re log u₁ → √2 = −(r·v_ρ)/(r·v_{ρ′}), reaching 1.39 and 1.38, with the expected
    O(1/log K) lag.
  * The leading prediction holds to 10⁻²¹. Residuals are ≈ 10⁻⁶⁹ relative to K².

**Theorem E₂ (`num/e2_check.py`, output `num/e2_check.out`).**
* **Setting.** F_i(y) = yᵀA_iy with complex symmetric A_i, normalised so that ξ₀ = (1, …, 1) is a
  smooth real point of C. W has a regular corner over σ = cone(e₁, ±e₂).
* **(a) n = 5, R = 0.** Im[(LV)⁻¹L] has rank 2, and θ = ξ₀ + η/200 gives an exact contact with
  Re ω₀ = (−0.0041, −0.0052).
* **(b) n = 4.** Here R = ℝr, as Euler forces. σ = cone(e₁, −e₂) satisfies the sign condition,
  (r·v₁)(r·v₂) = −0.0084, and the exact contact has Re ω₀ = (−0.0095, −0.0034).
* In (a) and (b) the exponential points y = Vw + log h(e^w) + 2πiKθ exist for every K tested, up
  to 3.2·10⁸, with |w/K − ω₀| decaying like 1/K and residuals ≤ 10⁻⁴⁶ relative to K².
* **(c) Control, n = 4, σ = cone(e₁, e₂).** This violates the sign condition. No direction η, out
  of 360 on a circle, puts Im(M)η in the negative orthant.

**Lemma E₂ρ (`num/e2rho_check.py`, output `num/e2rho_check.out`).**
* **Setting.** n = 4, F₁ = (r·y)(m·y) + Q₁(y) and F₂ = (ℓ·y)(m′·y) + Q₂(y), with ξ₀ in the
  kernels of Q₁, Q₂ and r·ξ₀ = ℓ·ξ₀ = 0. W = C₁ × C₂ for two lines C_i ⊆ (ℂ^×)², so Trop(W)
  has the nine cones cone(v₀, v), with v₀ a ray of C₁ and v a ray of C₂. r vanishes on the rays
  of C₁, so no cone has a strict sign change, and Theorem E₂(b) is blind.
  * (I) r = (0, 0, 1, −√2) and ξ₀ = (1, 2, √2, 1).
  * (II) r = q = (0, 0, 1, −1), ξ₀ = (1, 2, 1, 1) and C₂ = {s₄ = 1 + s₃}. So χ = s₃/(1 + s₃)
    omits w* = 1, and the linear terms of X make 1 the coincidence value: this is Lemma Q's
    setting.
* **The law.** q is indefinite on r^⊥/ℝξ₀ in both. At every cone with r·v ≠ 0 (nine in (I), six
  in (II)), b/a² of the exact contacts at θ = ξ₀ ± 10⁻⁵u, averaged over the sign, matches
  −q(v₀)/(4π r·v) to 3·10⁻⁶ relative or better.
* **The points.** At each good cone (four in (I), three in (II)) a rational θ near ξ₀ gives an
  exact contact with Re ω₀ in the open negative orthant.
  * Newton's method then gives exponential points for K = 4.1·10⁴, …, 4.1·10⁸, with
    |w/K − ω₀| ≍ 1/K.
  * Residuals are ≤ 3·10⁻⁵² relative to K², and e^y lies on W to 2·10⁻⁵². In (II), |χ| → 0 or ∞
    at the points.
* **Control.** At the other cones, no contact of the branch with |θ − ξ₀| ≤ 0.01 has Re ω in
  the open orthant. Further out, where the cubic term takes over, two cones of (I) and one of
  (II) do get orthant contacts. The lemma makes no claim there.

**Lemma E₂τ (`num/e2tau_check.py`, output `num/e2tau_check.out`).**
* **Setting.** n = 4, F_k = (r_k·y)(m_k·y) + Q_k(y) with real r₁, r₂ and complex quadratic
  forms Q_k with ξ₀ in their kernels, ξ₀ = (1, 2, 1, 1). So L(ξ₀) is real up to GL₂(ℂ), and
  dim R = 2, but C is not real near ξ₀. W = C₁ × C₂ for two lines, as in the check of Lemma E₂ρ.
  All nine cones project injectively to ℝ⁴/T_ℝ.
* **The law.** At every cone, Re ω/τ² of the exact contacts at θ = ξ₀ ± 10⁻⁵u, averaged over the
  sign, matches πα²(LV)^{−1}Im H(p, p) to 1.3·10⁻⁷ relative. The first order vanishes.
* **The degree.** The |det|-weighted numbers of cones whose image contains −ν_I and +ν_I are both
  5, as balancing of the pushforward requires. Two cones are good near ξ₀ and three near −ξ₀.
* **The points.** At each of the five good cones, a rational θ gives an exact contact with
  Re ω₀ in the open negative orthant. Newton's method gives exponential points for
  K = 4.1·10⁴, …, 4.1·10⁸, with |w/K − ω₀| ≍ 1/K, residuals ≤ 3·10⁻⁵² relative to K², and e^y on W
  to 3·10⁻⁵².
* **Control.** At the other four cones, no contact of the branch with |τ| ≤ 0.01, near ξ₀ or
  near −ξ₀, has Re ω in the open orthant.

**Lemma E₂τ⁺ (`num/e2tauplus_check.py`, output `num/e2tauplus_check.out`).**
* **Setting.** n = 4, F_i(y) = cᵀM_ic with c = B⁻¹y, for a real basis B = (ξ₀, p, n₁, n₂) and
  complex symmetric M_i with M_i[1, 1] = M_i[1, 2] = 0, M_i[1, 3], M_i[1, 4] and M_i[2, 2] real. So
  dim R(ξ₀) = 2 and the 2-jet of the graph is real. For k = 3, M_i[2, 3] and M_i[2, 4] are not
  real; for k = 4 they are real and the block M_i[3‥4, 3‥4] is not. W = C₁ × C₂ as before.
* **The jets.** Solving for the graph, Im g(αp)/α^k → ν_k and Im g(αp)/α^{k−1} → 0, both with
  error O(α), down to α = 2⁻¹⁴.
* **The law.** At all nine cones, Re ω/(−2πα^k coords(ν_k)) → 1, with error ≤ 3·10⁻⁴ at
  τ = ±2⁻¹⁴ for k = 3 and ≤ 7·10⁻⁴ for k = 4.
* **The cones.** For k = 3, the four cones whose image contains ν₃ or −ν₃ get contacts, for one
  sign of τ each; for k = 4, the three cones whose image contains ν₄, for both signs. The others
  get none.
* **The points.** At cone(e₁, e₃), for each k, a contact followed from θ = ξ₀ to |α| = 0.08 and
  θ rounded to 2⁻¹⁰ gives exponential points for K = 1.0·10⁶, …, 1.0·10¹⁰. |w/K − ω₀| ≍ 1/K,
  residuals are ≤ 7·10⁻⁴⁷ relative to K², and e^y lies on W to 10⁻⁴⁰.

**Lemma E₂τ′ (`num/e2tauray_check.py`, output `num/e2tauray_check.out`).**
* **Setting.** As for Lemma E₂τ⁺ with k = 3, but with n₂ chosen so that ν₃ = 0.9e₁ mod T_ℝ, on the
  image of the ray e₁. At the three cones at e₁ the second coordinate of ν₃ vanishes, to 10⁻⁶¹.
* **The law.** Re ω₂/(−2πα⁴b_σ) → 1 at these cones, with error O(α), ≤ 8·10⁻⁴ at τ = ±2⁻¹².
  b_σ = 0.426, 0.426 and −0.213 at cone(e₁, e₃), cone(e₁, e₄) and cone(e₁, −e₃−e₄).
* **The cones.** The first two get contacts near 2πiξ₀ and the third near −2πiξ₀, as the signs of
  b_σ predict.
* **The points.** At cone(e₁, e₃), with θ rounded to 2⁻¹², Newton's method gives exponential points
  for K = 4.1·10⁸, …, 4.1·10¹². |w/K − ω₀| ≍ 1/K, residuals are ≤ 2·10⁻⁵⁹ relative to K², and e^y
  lies on W to 3·10⁻⁴⁸.
**Lemma E₂β (`num/e2beta_check.py`, output `num/e2beta_check.out`).**
* **Setting.** n = 4, ξ₀ = (1, 2, 1, 1), F₁ = (a·y)² + (ℓ·y)(b·y) and F₂ = (ℓ·y)(m·y) + Q₂(y),
  with a, b, ℓ ⊥ ξ₀ complex and ξ₀ in the kernel of Q₂. So ∇F₁(ξ₀) = 0, and ℙ(C) has an A₂ cusp
  at [ξ₀] (cubic coefficient −0.98 − 0.004i) with a non-real tangent line. The tangent cone of C
  there is a double plane. W = C₁ × C₂ as in §5's other checks.
* **First order.** Four cones satisfy the sign condition for r_B with ξ₀ ∉ span σ. Two of the
  three whose first-order data are balanced are used.
* **The sheets.** At θ = ξ₀ + εη, ε = 2⁻¹⁰, …, 2⁻²², the exact contacts near εω₁ are two, one per
  sheet. Both have Re ω/ε → Re ω₁ in the open negative orthant, and they split like ε^{3/2}: the
  ratio settles at 8.4979 and 3.7853.
* **The points.** From the contact at ε = 2⁻¹⁰, with θ rounded to 2⁻¹⁶, Newton's method gives
  exponential points for K = 6.6·10⁶, …, 6.6·10¹⁰. |w/K − ω₀| falls to 4·10⁻⁷ and 2·10⁻⁶, like
  1/K at the end. Residuals are ≤ 2·10⁻⁵³ relative to K², and e^y lies on W to 10⁻⁵⁰.

**Lemma E₂κ (`num/e2kappa_check.py`, output `num/e2kappa_check.out`).**
* **Setting.** As in the check of Lemma E₂β, with all coefficients real. So C is real, and ℙ(C) has
  a real A₂ cusp at [ξ₀], with c = −0.149 < 0 in u² + cv³. Its real branch v = t² ≥ 0 carries the
  smooth real points of C near ξ₀, where C is of real type.
* **The real side.** At θ = ξ₀ + 10⁻⁴τ the contacts near 0 have Re ω = 0, to 10⁻⁴², at all nine
  cones.
* **The other side.** At θ = ξ₀ − hτ there are two contacts with opposite real parts, and
  Re ω/h^{3/2} matches ±2π√(−c)(LV)^{−1}(0, 1)ᵀ to 3·10⁻⁶ at h = 10⁻⁶, at all nine cones. The next
  term is O(h), since c̄₄ is real.
* **The degree.** The |det|-weighted counts of cones whose image contains (0, 1) and −(0, 1) agree
  (1.468 in these coordinates). Five cones are good.
* **The points.** At each good cone, a rational θ near ξ₀ − 2⁻⁹τ gives an exact contact with
  Re ω₀ in the open negative orthant.
  * Newton's method gives exponential points for K = 1.6·10⁶, …, 1.6·10¹⁰, with
    |w/K − ω₀| ≍ 1/K at the end.
  * Residuals are ≤ 2·10⁻⁵⁶ relative to K², and e^y lies on W to 6·10⁻⁵¹.

**Lemma E₂κ⁺ (`num/e2kappaplus_check.py`, output `num/e2kappaplus_check.out`).**
* **Setting.** The real rational quintic [1 : t² : t⁴ + t⁵ : 2t⁴ − t⁵] in adapted coordinates, with
  a rhamphoid cusp at [e₁]: m = 2, c̃₄ = (1, 2) real with 2 | 4, so Lemma E₂κ is in its case (c),
  and c̃₅ = (1, −1), so j* = 5 and d_{±i} = ±c̃₅. Two real cubics through the curve, from the
  6-dimensional space found by exact linear algebra, moved by a generic rational linear map. C is
  reduced along the cone over the curve. W = C₁ × C₂.
* **The law.** On the side t² < 0, where the real curve has no points, the contacts at all nine
  cones have Re ω/|s|^{5/2} → −2π coords(d_ρ), with relative error O(|s|), ≤ 1.1·10⁻³ at
  |s| = 2⁻²⁰.
* **The cones.** The four cones whose image contains c̃₅ or −c̃₅ get contacts, each for the
  matching ρ = ±i; the other five get none.
* **The points.** At cone(e₁, e₄), with s = −0.06 and θ rounded to 2⁻¹⁰, the root is simple
  (|det J| = 88), and Newton's method gives exponential points for K = 1.0·10⁶, …, 1.0·10¹⁰.
  |w/K − ω₀| ≍ 1/K, residuals are ≤ 5·10⁻⁴⁹ relative to K³, and e^y lies on W to 4·10⁻⁴¹.

**Lemma E₂π (`num/e2pi_check.py`, output `num/e2pi_check.out`).**
* **Setting.** n = 4, the adapted basis ξ₀ = (1, 2, 1, 1), p = (2, −1, 0.5, −0.8), v_ρ = e₁,
  n = (0.3, 1, −2, 0.7), and W = C₁ × C₂, whose ray e₁ has the neighbours e₃, e₄, −e₃−e₄, with
  b_σ = −0.545, −1.818 and 2.364. The branches are graphs [1 : t : κt + φ(t) : ψ(t)] cut out by
  F₁ = c₀^{d−1}c₂ − ⋯ and F₂ = c₀^{d−1}c₃ − ⋯, and in case C the quartic
  [1 : t² : κt² + a₃t³ : b₃t³ + b₄t⁴] cut out by a cubic and a quadric. C is reduced along each.
* **The cases.** A1: κ = 0.4 + 0.7i, b₂ real, so q(v₀) = 0 and Lemma E₂ρ is blind, and b₃ not
  real (j₀ = 3). A2: b₂, b₃ real, b₄ not real (j₀ = 4). B: κ = 0, ν₃ on π_T(e₁) and μ on the
  same line (b₄ real), so Lemma E₂τ′ is blind, and j₀ = 5. C: m = 2, j₀(±1) = 4 and
  j₀(±i) = 3. D, the control: every b_j real.
* **The law.** At the three cones at e₁, for every half-branch, A′/(a_ϵu^{j₁}) and
  B′/((e_ϵ/b_σ)u^{j₀}) tend to 1, with errors ≤ 10⁻⁴ and ≤ 10⁻³ at u = 2⁻¹² (m = 1) and
  ≤ 10⁻² at u = 2⁻¹⁰ (m = 2).
* **The cones.** Contacts appear exactly where a_ϵe_ϵb_σ > 0, near +2πiξ₀ or −2πiξ₀ as the sign
  of a_ϵ says: in A1 only at cone(e₁, −e₃−e₄), from both half-branches; in A2 and C at all
  three cones; in B at the two cones with b_σ < 0. In D, B′ vanishes to 10⁻⁹⁸ at every cone and
  half-branch: the contacts stay on the ray.
* **The points.** In cases A1 and C, a contact at cone(e₁, −e₃−e₄) with θ rounded to 2⁻¹⁶ is a
  simple root (|det| = 2.5·10³ and 8.6), and Newton's method gives exponential points for
  K = 6.6·10⁶, …, 6.6·10¹⁰. |w/K − ω₀| ≍ 1/K, residuals are ≤ 4·10⁻⁵⁵ relative to K^{d_i}, and
  e^y lies on W to 3·10⁻⁵⁰.

**Lemma E₂π′ (`num/e2piflat_check.py`, output `num/e2piflat_check.out`).**
* **Setting.** Case B of the check of Lemma E₂π (κ = 0, j₁ = 3, j₀ = 5, j_b = 2), in the basis
  ξ₀ = (1, 0, 1, 2), p = (2, 0, 0.5, −0.8), v_ρ = e₁, n = (0.3, 1, −2, 0.7), so that
  H_ρ = e₂^⊥ contains the whole star e₃, e₄, −e₃−e₄ of e₁ in W = C₁ × C₂: b_σ = 0 at all three
  cones, with v_p = 1.11, −0.556 and −0.556.
* **The law.** At u = 2⁻¹², A′/(a_ϵu³) and β over its predicted value differ from 1 by ≤ 5·10⁻⁴ and
  ≤ 8·10⁻⁴, at all three cones and for both half-branches.
* **The cones.** Each cone gets contacts from exactly the half-branch with a_ϵe_ϵϵv_pR_ϵ < 0:
  cone(e₁, e₃) near −2πiξ₀, the other two near +2πiξ₀.
* **The points.** At cone(e₁, e₃), with s = −0.15 and θ rounded to 2⁻¹⁶, the root is simple
  (|det| = 6.9·10⁵), and Newton's method gives exponential points for K = 6.6·10⁶, …, 6.6·10¹⁰,
  with |w/K − ω₀| ≍ 1/K, residuals ≤ 2·10⁻⁴³ relative to K⁵ and e^y on W to 8·10⁻⁵¹.

**Lemma W₄ (`num/w4_check.py`, output `num/w4_check.out`).**
* **Setting.** n = 4, ζ₀ = −e₁ + iθ₀ with θ₀ = (0.3, 1, −0.5, 0.7), a point of C with Re ζ₀ on the
  ray e₁ of W = C₁ × C₂, whose neighbours are e₃, e₄ and −e₃−e₄. F₁ = (n·y)(m·y) + Q₁(y) and
  F₂ = (ℓ·y)(m′·y) + Q₂(y), with n·ζ₀ = ℓ·ζ₀ = 0 and ζ₀ in the kernels of Q₁, Q₂.
* **The fold.** With n = n₀ = (0, 0.85, 1, −0.5) real, R(ζ₀) = ℝn₀, and κ = −36.9.
  * At each neighbouring cone the sign of Re w on the contact branch matches that of κ/(n₀·v)
    in 60 out of 60 random directions.
  * Along a transverse direction, Re w/τ² matches κs²/(2n₀·v) to 10⁻⁸.
  * So only cone(e₁, e₃) receives contacts.
* **Control.** With n complex, R(ζ₀) = 0, and Re w takes both signs at all three cones, at first
  order.
* **The points.** At cone(e₁, e₃), a rational θ gives a contact with Re ω₀ in the open negative
  orthant. Newton's method gives exponential points for K = 4.1·10⁴, …, 4.1·10⁸, with
  |w/K − ω₀| ≍ 1/K, residuals ≤ 10⁻⁴¹ relative to K², and e^y on W to 3·10⁻⁴³.

**Lemma E₂χ (`num/e2chi_check.py`, output `num/e2chi_check.out`).**
* **Setting.** n = 4, F₁ = y₁² + y₂² − y₃² − 2y₄² + 0.3y₁y₃ and F₂ = y₁y₂ − y₃y₄ + 0.5y₂² − 0.4y₄².
  C is a real cone over a quartic curve whose real locus is one oval of smooth points, so it is
  of real type there. W = C₁ × C₂ is the product of two lines of the check of Lemma W₄.
* **Crossings.** Along the oval, T(ξ) meets span σ at 2 to 6 points for each of the nine cones,
  and in relint σ at 2 to 4 of them, except at cone(e₁, e₃), where it never does.
* **The local law.** At the first crossing for cone(e₁, e₄), x₀ = 0.726e₁ + 0.687e₄,
  |cos∠(x₀, ξ₀)| = 0.81 and det(p, q) = −0.778. For s = 2⁻³, …, 2⁻¹³ the contacts solve the
  scaled equation with τ/s² → α = −0.70203383 and r/s³ → β = −0.036029919, both with error
  ≈ 0.83s², and Im w/s → (c₁, c₂).
* **Simple roots.** Each ζ(s) is a root with Re ω in the open negative orthant, with residual
  ≤ 10⁻⁵⁰ and |det J|/s → 0.990, so it is simple.
* **Control.** At the point of the oval where |det(v₁, v₂, T(ξ))| is largest, so that L(ξ)V_σ is
  invertible, the roots near 0 have |Re ω| ≤ 2·10⁻⁵², as step 5 of Lemma E₂ says.
* **The points.** At s = 2⁻⁵, with θ rounded to 2⁻¹⁰, Newton's method gives exponential points
  for K = 1.0·10⁴, …, 1.0·10⁸, with |w/K − ω₀| ≍ 1/K (5.9·10⁻⁸ at the end), residuals
  ≤ 2·10⁻⁵¹ relative to K², and e^y on W to 6·10⁻⁴⁵.
* **Other contacts.** For 100 random θ per cone and random Newton starts, roots with Re ω in the
  open negative orthant occur for 7 to 42 values of θ at the eight cones with crossings in
  relint σ, and for none at cone(e₁, e₃).

**Lemma W₆ (`num/w6_check.py`, output `num/w6_check.out`).**
* **Setting.** n = 4, ζ₀ = −e₁ + iθ₀ with θ₀ = (0.3, 0.7, −0.4, 0.9). F_i = (n_i·y)(m_i·y) + yᵀQ_iy
  with n₁, n₂ real spanning (e₁, θ₀)^⊥, m_i complex and Q_iζ₀ = 0. So T_{ζ₀}C = span(e₁, θ₀) ⊗ ℂ is
  real and dim R(ζ₀) = 2. C has no real points: max|F_i| ≥ 0.034 on the real unit sphere, by
  Gauss–Newton from 200 starts.
* **Case (iii).** c = (−0.298 − 0.223i, 0.039 + 0.756i), with det(Re c, Im c) = −0.216. For 200
  random directions u and ε = 10⁻⁴, 10⁻⁶, the point Re ζ₀ + εu has exactly two preimages near
  ζ₀, at distance ≤ 2.7ε^{1/2}.
* **c real.** With Q₂ a multiple of Q₁ making c real, each of 60 directions still has two
  preimages, at distance between 0.80 and 3.3 times ε^{1/3}, for ε = 10⁻⁴, 10⁻⁶ and 10⁻⁸.
* **(iv): a fold.** With the second row complex, dim R(ζ₀) = 1. Of 200 directions, the 96 with
  n₁·u < 0 have no preimage near ζ₀, and the other 104 have two. All 60 directions tested in
  the tangent hyperplane n₁^⊥ have two: the fold image contains it.
* **Contacts and points.** In case (iii), each of the three cones at the ray e₁ of W = C₁ × C₂
  has two simple contacts with Re ζ = −e₁ − 0.01v. At cone(e₁, e₃), with θ rounded to 2⁻¹⁰,
  Newton's method gives exponential points for K = 1.0·10⁴, …, 1.0·10⁷. |w/K − ω₀| ≍ 1/K,
  residuals are ≤ 7·10⁻³² relative to K² (at 30 digits), and e^y lies on W to 4·10⁻²⁶.

**Lemma W₈ (`num/w8_check.py`, output `num/w8_check.out`).**
* **Setting.** n = 4, φ = (0, 0, 1, √2), X = {y₃ + √2y₄ + c₁ = 0, yᵀAy + λ·y + c₂ = 0} with A
  complex symmetric, Im A > 0 on H_ℝ = φ^⊥ (Im Q ≥ 0.59 on its unit sphere). So C = C′ is a
  quadric cone in the irrational real hyperplane H, without real points, and X is free.
  W = C₁ × C₂: φ vanishes on e₁, e₂, −e₁−e₂ and is 1, √2, −1 − √2 on e₃, e₄, −e₃−e₄, so each of
  the nine cones lies on one side of H_ℝ and none carries an E_m contact. 36 of 40 random
  targets in H_ℝ are reached as real parts of points of C′ by the solver, as Re(C′) = H_ℝ says.
* **The contacts on e₁** form a one-parameter family ζ = −e₁ + iy. At one of them, the real
  rows (φ, Re dQ, Im dQ) have singular values 3.85, 2.92, 1.46, so R(ζ) = ℝφ; κ = 0, since the
  height ⟨φ, Re ζ⟩ vanishes on C′; and Le₁ = (0, −0.68 − 3.36i) ≠ 0, which is (b).
* **The wall chart.** Λ = (0, 1, √2), a_P = 1, √2, −1 − √2. On Γ_{e₁} = C₂ the point s₃* with
  Re h(s₃*) = 0 has h′(s₃*) = 2.57 − 0.34i. For K = 10⁴, …, 10¹⁰ a shift δ with |δ| ≤ 19 makes
  κ₃ + √2κ₄ match the target to 0.014, and Newton's method gives exponential points with
  |w/K − ω₀| ≤ 200/K, residuals ≤ 5·10⁻⁴² and e^y on W to 8·10⁻⁴³.

**Corollary W₈′ (`num/e2piwall_check.py`, output `num/e2piwall_check.out`).**
* **Setting.** Case D of the check of Lemma E₂π: κ = 0.4 + 0.7i and ψ real, so the branch
  projected from e₁ is real and the contacts at the three cones at e₁ stay on the ray.
* **The ray family.** ζ(s) = 2πi(ξ₀ + s(p + κe₁) + φ(s)e₁ + ψ(s)n) lies on C′ (to 10⁻⁴⁵), with
  Re ζ(s) = −2π Im(κs + φ(s))e₁ exactly on the ray (−0.0439, …, −0.428 for s = 0.01, …, 0.1).
* **The wall data.** At s = 0.05 the real rows have singular values 3.85·10³, 109, 59.5 and
  7·10⁻¹⁵, so R(ζ) = ℝn₀ with n₀ = (0, 0.676, −0.351, −1), and Le₁ ≠ 0. a_P = −0.351, −1 and
  1.351. n₀ moves with s: n₀(e₃) = −0.319 at s = 0.02 and −0.423 at s = 0.1.
* **The points.** Λ = (0.676, −0.351, −1), with Λθ₀ = 0 to 10⁻⁶⁰. On Γ_{e₁} = C₂, s₃* has
  Re h(s₃*) = 0 and h′(s₃*) = −1.45 − 0.04i. For K = 10⁴, …, 10⁹ a shift δ with |δ| ≤ 5 brings
  Λκ within 0.018 of the target, and Newton's method on X = {F + lin + const = 0} gives
  exponential points with |w/K − ω₀| ≤ 200/K, residuals ≤ 3·10⁻⁵⁷ relative to K⁴, and e^y on W to
  7·10⁻⁵².

**Theorem LS_W (`num/lsw_check.py`, output `num/lsw_check.out`).**
* **Setting.** n = 4, q = (0, 0, 1, −1), X = {(y₃ − y₄ + c₀)ℓ₁(y) = 1, yᵀAy + λ·y + c₂ = 0} with
  c₀ = log B₂, ℓ₁ complex and Im A > 0 on q^⊥ (Im Q ≥ 0.88 on its unit sphere). So C′ = q^⊥ ⊗ ℂ ∩
  {Q = 0} has no real points, and along the end of X over C′, q·y = −c₀ + 1/ℓ₁(y). W = C₁ × C₂:
  q is 0 on e₁, e₂, −e₁−e₂, −e₃−e₄ and ±1 on e₃, e₄, so every cone lies on one side of q^⊥.
* **The wall.** A contact ζ₀ on e₁ with Le₁ = (0, 0.171 − 2.50i) ≠ 0; ℓ = (1/ℓ₁(ζ₀), 0), c′ = c₀,
  w* = 1/B₂. On Γ_{e₁} = C₂, χ = s₃/(A₂ + B₂s₃) omits 1/B₂, its value at s₃ = ∞, over
  cone(e₁, −e₃−e₄) ⊆ q^⊥. So Corollary FK1 does not apply.
* **The corner.** s = u₀^{e₁}u₁^{−e₃−e₄}τ₂^{e₂}τ₃^{e₃} with τ₃ = (1 − A₂u₁)/B₂, so
  χ = w*(1 − A₂u₁): β = −A₂, k = 1, and ν_δ ≡ −1/ℓ₁(ζ₀), giving u₁ ≈ −1/(A₂Kℓ₁(ζ₀)).
* **The points.** For K = 10³, …, 10⁹ Newton's method gives exponential points with
  u₁KA₂ℓ₁(ζ₀) = −1 + O(log K/K) (−1.00215 at K = 10³, −1 + 2·10⁻⁸ at 10⁹), |w₀/K − ω₀| ≍ log K/K,
  residuals ≤ 6·10⁻⁴⁴ and e^y on W to 3·10⁻⁴³; s₃/s₄ − w* ≍ 1/K, so e^y runs into the corner.

**Theorem H, step 2 (`num/hrel_check.py`, output `num/hrel_check.out`).**
* **Setting.** n = 4, X = {y₁ − α·w = x₁, y₂² + y₃² − y₄² + λ·y = x₂} with w = (y₂, y₃, y₄) and
  α = (0.3, −0.5, 0.2 + i). So C′ = {y₁ = α·w, w ∈ D} with D = {w₂² + w₃² = w₄²} a real conic cone.
  C′ has no real points, since Im α = e₄ and D has no real point with w₄ = 0 but 0. Its
  projection from e₁ is D. W = C₁ × C₂.
* **The loop.** The contacts on −ℝ₊e₁ are ζ(t) = (−1 + iα_R·η(t), iη(t)) with
  η(t) = (cos t, sin t, 1). They lie on C′ exactly with Re ζ(t) = −e₁. Of 40 random solves of
  {Φ_top = 0, Re ζ = −e₁} with a random real linear condition added, the 26 that converge all
  land on the loop, to 2·10⁻⁴¹.
* **The wall data.** Along the loop the real rows have singular values ≈ 2.9, 1.1, 0.6 and 0. So
  R(ζ(t)) = ℝn₀(t), with n₀(t) ∝ (0, cos t, sin t, −1) to 10⁻⁴⁰, moving with t. Also n₀(e₁) = 0,
  Le₁ ≠ 0, and a_P = n₀(e₃), n₀(e₄), n₀(−e₃−e₄) are not all 0.
* **The points.** At t₀ = 0.7, Λ = (−0.765, −0.644, 1), Λθ₀ = 0 and c′ = −0.1255 − 0.513i. On
  Γ_{e₁} = C₂ the point s₃* = 0.0808 + 0.4i has Re h = 0 and h′ ≠ 0. For K = 10⁴, …, 10⁹
  Newton's method gives exponential points with |κ − Kθ₀| ≤ 3 per coordinate,
  |w/K − ω₀| ≤ 20/K, |s₃ − s₃*| ≤ 0.05, residuals ≤ 2·10⁻⁴¹ and e^y on W to 4·10⁻⁴³.

**Lemma RH (`num/rh_check.py`, output `num/rh_check.out`).**
* **Setting.** H = {x₄ = 0}, C′ = {g = 0} ⊆ H ⊗ ℂ. For v ∈ H and u = cos t·a + sin t·b, with
  (a, b) an orthonormal basis of v^⊥, the roots τ of g(iu + τv) with Re τ ≠ 0 are the non-real
  contacts ζ = iu + τv over ±v. 720 values of t in [0, π).
* **Not exceptional, contacts for an open set of t:** the type (N) conic
  z₁² + z₂² + (0.3 + 0.8i)z₃² at four v and a random non-real cubic at three (every t); the
  non-real plane span_ℂ(e₁, e₂ + ie₃) at v = e₂ and a generic v; the light cone at a spacelike
  v (47% of t); the non-dividing cubic y²z = x³ + xz² + z³ at five v, among them its flex at
  infinity (31–98%); the dividing cubic y²z = x³ − xz² between its branches and beyond the odd
  one (60%).
* **Exceptional, no contacts:** the plane at v = e₁; the light cone at a timelike and at a
  lightlike v; the dividing cubic inside its oval and on it.
* **R(ζ).** At sampled contacts the unit gradient of g stays 0.32–0.71 (median) away from the
  complex multiples of real vectors, so R(ζ) = ℝe₄* there, as Lemma W₈ needs.

**Proposition UD_c (`num/udc_check.py`, output `num/udc_check.out`).**
* **Setting.** The toy reduced row R(L) = e^{ΛL} + 0.8e^{L}K^{−1} + 1.3K^{−2}, t = −2 + i,
  (k, k′) = (2, 1), so Λ = i: Re(1/Λ) = 0 and (CC) fails, and ν₁ = 0 with a u-term at K^{−1}, so
  (u-dom) fails. The sector is S = {Re ω < 0, Re(tω) < 0}, ω = L/log K.
* **Result.** On three rays of S the κ̂-term is overtaken by the u-term at points ω*. For
  K = 10⁵, 10⁷, 10⁹, 10¹¹, Newton from the nearest two-term root converges to a zero of R
  (|R| ≤ 10⁻²⁹ relative to the κ̂-term) with ω in S, within 0.14 of ω*.

**Lemma PL (`num/pl_check.py`, output `num/pl_check.out`).**
* **Setting.** W′ = {(u, 1 − u, u² + u + 3)} ⊆ (ℂ^×)³, mpmath at 40 digits.
* **Case A.** a = (1, 0.5 + 0.3i, −0.2 + 0.7i), c = 0.4 − 0.1i, puncture u = 0. For the 70 lattice
  points k with (Im a)·k ≤ −2 in a box, findroot solves for L; residuals of a·y = c and of
  e^y ∈ W′ are ≤ 1.9·10⁻³⁹, and |y_k − (c₀ + 2πiM(k))| ≤ 1.0·|u_k|.
* **Case B.** a = (1 + 0.5i)(1, √2, π/3), c = 0.2 + 0.9i. 17 lattice points of the slab
  |a_ℝ·k − t₀| ≤ 0.03 give points over the level arc near u = 0.5, residuals ≤ 7.7·10⁻³⁹.
* A fixed quadric of X′ stays ≥ 21 in absolute value at all of them.

**Corollary H₅ (`num/h5_check.py`, output `num/h5_check.out`).**
* **Setting.** ξ = e₁, p = e₂, N = span(e₃, e₄); the loop γ(θ) = Re β(εe^{iθ}) of the proof, with
  g₂ = h + im, h = (0.7, −0.4), m = (0.3, 0.9) and random g₃, g₄ (k = 2), or g₂ = h, g₃ real and
  g₄ non-real (k = 4). Its class in the complement of the edge rays is read off from winding
  numbers after radial and stereographic projection, 20000 points.
* **Allowed edges** (five random directions; two in N and three nearly along ±p, all off
  span(p, h)): winding numbers all 0 for ε = 10⁻², 10⁻³, 10⁻⁴, with angular distance at least
  0.045 from the rays.
* **An excluded edge**, along −h: winding number 1, the loop passing within 3·10⁻⁴ of it at
  ε = 10⁻³. So the hypothesis on span(p, h) is needed.

**Lemma TC and Corollary RP (`num/tc_check.py`, output `num/tc_check.out`).**
* **Setting.** The example after Lemma TC, with w* = e^{c₀}, c₀ = 0.3 + 0.2i, b = 1.5 + 0.5i,
  c = 0.7 − 0.4i, and X = {(y₄ − c₀)ℓ₁(y) = 1, (y₂ − √2 y₃ − c₂)ℓ₂(y) = 1}, c₂ = 0.4 + 0.1i,
  for two fixed complex linear forms ℓ₁, ℓ₂. Q = span(e₁, √2e₂ + e₃), q = e₄, and
  Re(h_F − c₂) = 0.36 ≠ 0 on the coset F, so the chart at F has no points. mpmath, 80 digits.
* **Boundary curves.** Over −e₁ the limits of (w₂, w₃, w₄) are (b + τ, c, w*): χ = w* there.
  Over +e₁ they are (b + σ, c + σ, w* + σ): χ is not constant.
* **Points at D.** In the chart (u, τ) ↦ (u, b + τ + τu, c + τu, w* + τu), with
  k = (k₁, round(√2K), K, 0) for k₁ = 0.37K and −0.61K, K = 10³, …, 10⁶, 10⁸, Newton from the
  leading-order root (|b + τ| = e^{Re c₂}|c|^{√2}, u = w*/(τℓ₁(y))) converges. Residuals of X
  are ≤ 10⁻⁶³, e^y lies on W to 10⁻⁷², |τ − τ₀| ≤ 4.2·10⁻⁴, and |u|K ∈ [0.036, 0.34]: the
  log scale log|u| = −log K + O(1) of Theorem LS₂(α) with k = 1.

**Corollary RP₂ (`num/rp2_check.py`, output `num/rp2_check.out`).**
* **Setting.** X = {(y₃ − c₀)ℓ₁(y) = 1, y₄ℓ₂(y) + μ(y) = 0} with c₀ = 0.3 + 0.2i and fixed complex
  linear forms ℓ₁, ℓ₂, μ, so Π = span(e₁, e₂), c′ = −c₀ and c″ = μ/ℓ₂ on Π.
  W = {w₃ = κ + (w₄ − a)w₁, w₂ = 1 + w₁ + w₄}, κ = e^{c₀}, a = 0.6 − 0.9i: on {w₃ = κ}, w₄ ≡ a,
  so the moving w*(ξ) = (κ, e^{−c″(ξ)}) is omitted. mpmath, 80 digits.
* **Boundary.** Over −e₁ the limits of (w₂, w₃, w₄) are (1 + γ, κ, γ): w₃ ≡ κ, w₄ free.
* **BC₂(a) degenerates.** At P = (0, γ₀) ∈ D, Df(P) = diag((γ₀ − a)/κ, 1/γ₀) is invertible, f(D)
  is the axis f₁ = 0, and ν = ∂_Vc = (0, 1.159 + 0.125i) is tangent to it.
* **Points.** With k = (K, round(rK), 0, 0), r = 0.7 and −1.9, K = 10³, …, 10⁶, 10⁸, Newton in
  (u, γ) from the leading-order root (γ = e^{−c″(ξ)}, u = κ/((γ − a)ℓ₁(y))) converges. Residuals
  ≤ 2.6·10⁻⁷², e^y on W to 10⁻⁸⁰, |γ − γ_lead| ≤ 7.5·10⁻⁴, |u|K ∈ [0.075, 0.12].

**Proposition BC₂ᵢ (`num/bc2i_check.py`, output `num/bc2i_check.out`).**
* **Setting.** a = 0.3 + 0.4i, b = −0.7 + 0.2i, c = −0.2 + 0.5i, d = 0.4 − 0.3i,
  ε₁ = 1.3 − 0.4i, ε₂ = 0.6 + 0.9i, B = 0.8 + 0.1i, in the example after Proposition BC₂ᵢ.
  Chart (t, γ) ↦ (e^a + t(1 + γ), γ, e^c + t, B + γ + e^c + t); mpmath, 80 digits.
* **Points.** For ξ = (0, 1, 0, 0.6) and (0, 1, 0, −1.7), the predicted γ₁ = e^{a−c}ε₁ξ₄/(ε₂ξ₂) − 1
  differs, and with k = (0, round(ξ₂K), 0, round(ξ₄K)), K = 10³, …, 10⁶, 10⁸, Newton converges
  with residuals ≤ 7·10⁻⁷³, e^y on W to 3·10⁻⁸¹, |γ − γ₁| ≤ 1.9·10⁻³ (decaying like 1/K), and
  |t|K ∈ [0.083, 0.235].

**Corollary H₅⁺ (`num/h5plus_check.py`, output `num/h5plus_check.out`).**
* **Setting.** The chart of `num/h5_check.py`, h = (0.7, −0.4), edges at ±p and at four
  directions inside Σ⁻ (among them −ĥ), two on the other half circle; mpmath, 60 digits.
* **Method.** The winding around an edge r, minus that around +ĥ (outside the band), is the
  signed number of crossings of the loop with the arc of Π_h from +ĥ through p to r. The
  crossings are the roots on |z| = 1 of z^J·(the e_⊥-part of γ), a polynomial in z = e^{iθ}, so
  no sampling is involved.
* **Results.** k = 2 (B-coefficients 0.93 at ±p and −1.8, 1.5, 0.60, −11.9 inside): windings ±1
  at all six edges on Σ⁻ and 0 on the other half, for ε = 10⁻², 10⁻³, 10⁻⁴, 10⁻⁶. k = 4
  (A-coefficients 0.53 at ±p and −2.3, 0.56, −0.21, −11.0 inside) and k = 6: windings 0 at all
  edges. Control: k = 4 with the coefficient of (b) set to 0 at the edge (0.8, −0.5): winding 1
  there for every ε.

**Proposition D2₀⁺ at a double zero (`num/d2mult_check.py`, output `num/d2mult_check.out`).**
* **Setting.** X = {y₁D₁(z) = P(z), y₂D₂(z) = Q(z)}, z = (y₃, y₄), with fixed coprime complex
  cubics D₁, D₂ and quadratics P, Q solved from PD₂ + QD₁ = (z₃ − z₄)²E (coefficient error
  3·10⁻⁵¹), so f₁ = ⟨(1, 1), β₁⟩ has the double zero ζ₁ = (1, 1). W = {s₁ + s₂ = 2,
  s₁ + s₃ + s₄ = 0}. B = 0.021 − 0.004i ≠ 0, τ² = −BD₁D₂(ζ₁)/(4E(ζ₁)). mpmath, 50 digits.
* **Points.** From the leading-order zeros of 1 + e^{w+t} + e^{w−t}, t = ±τw^{1/2},
  w ≈ 2πij for j = 20, …, 1280, Newton on e^{y₁} + e^{y₂} = 2, e^{y₁} + e^{z₃} + e^{z₄} = 0
  converges for both signs, with residuals ≤ 5·10⁻⁴⁸, |y′| ≈ 0.15/|z| and t/w^{1/2} → ±τ
  (error 1.7·10⁻³ at |z| = 123, 2.2·10⁻⁴ at |z| = 8044, about |z|^{−1/2}).

**Corollary RP₀ (`num/rp0_check.py`, output `num/rp0_check.out`).**
* **Setting.** X = {(y₄ − c₀)ℓ_a(y) = 1, ℓ₁ℓ₂ + iℓ₃² + μ(y) = 0} with ℓ₁ = y₂ − √2y₃,
  ℓ₂ = y₁ + y₂ + 2y₃, ℓ₃ = y₁ − (√3/5)y₃ and fixed complex linear forms ℓ_a, μ, so C contains the
  non-real quadric cone C′ = {y₄ = 0, ℓ₁ℓ₂ + iℓ₃² = 0}, with the real point ξ₀ = (√3/5, √2, 1, 0)
  and real tangent plane. W and the chart (u, τ) at D are those of `num/tc_check.py`.
* **Points.** With k = (round(βK), round(√2K) + sheet, K, 0), K = 10³, …, 10⁶, 10⁸, Newton from
  the leading-order root (log(b + τ) = √2 log c − 2πi(k₂ − √2k₃) − μ(ξ₀)/ℓ₂(ξ₀),
  u = w*/(τℓ_a(y))) converges, with residuals ≤ 1.5·10⁻⁶³, e^y on W to 6·10⁻⁷³, |u|K ∈ [0.045,
  0.096], and the projective distance of [y] from [ξ₀] decaying like 1/K (1.8·10⁻⁸ at K = 10⁸).

**Two rational characters (`num/s2_check.py`, output `num/s2_check.out`).**
* **Setting.** The rigid example of §4b in ℂ⁴, with q₁ = e₁, q₂ = e₂ and ξ₀ = (0, 0, 1, 2).
* **The three surfaces**, in each of which χ = (s₁, s₂) omits w*:
  * (P) s = (w₁(1 + at₁ + bt₂), w₂(1 + ct₁ + dt₂), t₁(1 + et₂), g₀ + t₂): a point coincidence at
    the generic boundary point t = 0 of D = {t₁ = 0}, where χ(D) is a curve of omitted values;
  * (C) the same with s₄ = t₂(g₀ + t₁): a point coincidence at a corner;
  * (D) s = (w₁(1 + t₁(a + bt₂)), w₂(1 + t₁(c + dt₂)), t₁(1 + et₂), g₀ + t₂): a curve coincidence.
* **Results.** For K = 10, …, 10²⁰ and two different sheets, the exact 2 × 2 system has a
  solution for every K.
  * K·t₁ and K·t₂ converge, in (P) and (C) to the values predicted by f = −M⁻¹n/(2πiK). In (D),
    K·t₁ converges and t₂ → γ₁, the point of D with [κ(γ₁)] = [ν].
  * The relative deviation from the prediction is ≈ 0.15·log K/K, down to 7·10⁻²⁰ at K = 10²⁰.
    This is the size of the cross terms f·A(Z) with |Z| ≍ log K.
  * Residuals are ≤ 10⁻⁵³ relative to K.

**Theorem E⁺⁺₂** (`num/e2pp_check.py`, output `num/e2pp_check.out`).
* n = 4, C′ = {y₁ = y₂ = 0}, F_i = Q_i(y₁, y₂) with real quadratic forms without a common zero
  (m = 2), Φ_i = F_i + l_i·y + k_i with l_{i,3} real. Lattice points p = (0, 0, K, 1), ξ̂ = e₃.
* The leading system (#) has four simple roots ω = e^{iπ/4}ω′ with ω′ real. Their imaginary parts
  lie in the four open quadrants, one each. So each quadrant corner cone(±e₁, ±e₂) is good for
  exactly one root: the projected fan covers ℝ², as Lemma E⁺⁺₂ says.
* At the corners cone(e₁, e₂) and cone(e₁, −e₂), Newton's method from t = √K N^{−1}ω₀ converges for
  K = 10², …, 10⁸, with residuals ≤ 10⁻⁵².
  * Im t/√K → N^{−1}Im ω₀; the deviation falls by 1.1·10⁻³ and 0.9·10⁻³ from K = 10² to 10⁸,
    as K^{−1/2} predicts.
  * −log|u₁| reaches 44429 and 17471.
* At the control corner cone(e₁, 5e₁ + e₂), whose image is the sector of slopes in (0, 1/5), no
  root has N^{−1}Im ω₀ in the open positive quadrant.

## 6. What is left for surfaces

*After Theorem E₂ (§2a)*, the imaginary regime needs charts other than E_m only in real type (T1)
and in the rank-one case (T2). Of the items below, (S2a), (S2b) and (S2c) are therefore needed
only at real points of those two kinds. The degenerate cases of Theorem E₂ are also left:
* L(ξ₀)V_σ singular at every cone with the sign condition (*since then*, for n = 4 this needs
  r to vanish on a ray, by Lemma E₂X);
* ~~r vanishing on a ray~~ *since then (Lemma E₂ρ, §2a), for n = 4:* only under (q-deg). That is,
  r kills the second fundamental form at ξ₀, or every ray in r^⊥ next to a ray off r^⊥ is a null
  direction of q or lies on ℝξ₀. This also covers (T2), so for n = 4 the charts of §§3–4b
  are needed off real type only under (q-deg) or with L(ξ₀)V_σ singular. *Since then (Lemma
  E₂π, §2b):* only under (P), the branch projected from every zero ray with a neighbour off r^⊥
  being real (for C′ not real: C̄′ ⊆ C′ + ℂv₀);
* ~~W not schön~~ *since then:* Lemma NS (`END_ROUCHE_GENERAL.md` §3(c)) gives regular ends at
  the cones of a log resolution, which cover Trop(W). What is left is a contact direction forced
  onto a lower-dimensional cone of the resolution.

* **The open core.** It is real type, with the items below. *Since then, for n = 4:* only at
  real components where no real tangent plane T_ξC′_ℝ crosses the relative interior of a maximal
  cone transversally (Lemma E₂χ, §2g) and every non-real contact is degenerate (Corollary W₅).
  Every other real component has E_m charts, for any s and w*. The items:
  * ~~an omitted rank-one coincidence, the Gauss image of Σ lying in the bad cones of every
    coincidence curve (so every such D has D·D < 0; a planar Σ is the extreme case)~~ *removed by
    Theorem GC:* the bad set lies in N_q ∪ ⋃v_{D_i}^⊥, which (E) and case (α) take care of;
  * ~~or failure of Lemma H_e's conditions~~ (not needed: Corollary GG covers s = 0 with (E));
  * or a degenerate BC₂;
  * or the degenerate cases of (γ): failure of (ν) (*since then* Theorem LS₂⁺, under (ν⁺) and
    (u-dom); (u-dom) is dropped by Proposition UD, and (ν⁺) cannot fail on an open set of real
    points of a free X, Lemma NC),
    ~~non-schön W~~ (*since then* Lemma NS), h_D constant (*since then* Lemma HD: in case (α)
    only for n ≥ 5 or D not embedded in O_ρ; in case (β) the condition is that
    Θ := κe^{−kh_D/λ} be constant, which needs (D-free) to fail, and for n = 4 a flat star of
    v_ρ).
* **(S1)** The degenerate real-part contacts listed in §2. *Since then, for n = 4:* only the
  degenerate contacts of Corollary W₄′ (§2f): Trop(W) meeting Re(C′) only on rays, at degenerate
  fold points, and the ruling and hyperplane cases. *Since then (§2h):* only those of Corollary
  W₆′: blocked cones, or contacts only on finitely many rays, all of them singular, of corank
  one with κ = 0 and no cubic term, or with a real tangent plane and a real second fundamental
  form, and at one ray a touching that is not removable.
* **(S2a)** Rational coincidences that remain open:
  * ~~case (γ) of LS₂ when no corner of any curve D with χ ≡ w* satisfies the sign condition
    (possible only if D·D < 0, Corollary BC)~~ *settled by Theorem GC*, up to its degenerate
    cases;
  * ~~s = 2, where χ maps to (ℂ^×)² and the omitted set can be a curve~~ *Done generically:*
    Theorem BC₂ (§4b). Left inside s = 2: f not étale at a point coincidence; ν tangent to f(D);
    [κ] constant on D (this includes unequal orders k₁ ≠ k₂); and N^♮ ≡ 0;
  * w* ∈ B ∖ (omitted values), where the fibre problem degenerates;
  * failure of (ν), where the cancellation argument of Theorem LS⁺ should apply. *Since then:*
    Theorem LS₂⁺ (§4a), under (ν⁺) and (u-dom); *since then* without (u-dom) (Proposition UD),
    and (ν⁺) holds at generic real points of a free X (Lemma NC).
* **(S2b), (S2c)** (E) failing at every smooth real point, and real points that are all
  singular: surface versions of the singular charts of `PRODUCTS_CURVE.md`. *(S2b) with r = 1 is
  settled* (Lemmas EF and CYL with Theorem PC): W is then T_R-invariant, and X × W reduces to a
  curve product. (S2b) with r ≥ 2 and (S2c) are open.
  * *Since then (§2d):* (S2b) with r ≥ 2 is reduced to case A of Lemma D2 with first-order data
    constant along the R-orbits (or non-affine without a root), plus degenerate data: Proposition
    D2_B settles case B, and Theorem RO₂ with Lemma RO gives charts in case A.
  * *Since then (§2b):* (S2c) is reduced, by Corollary W′, Lemma E₂′ and Lemma TC, to three
    kinds of data. They are non-reduced real components; real points whose iterated tangent cones
    end in complexified real subspaces; and degenerate sign or invertibility data.
  * *Since then (§2c):* curvilinear non-reduced real components are handled by Theorem E⁺₂ and
    Corollary KS₂, with density at E⁺₂ points under (NT) (Corollary Z⁺₂). Left: non-curvilinear
    components, a non-real reduced normal, sign failures at every corner, the blind case with an
    omitted rational coincidence, and density without (NT) or at KS₂ points.
  * *Since then (§2e):* non-curvilinear components of equal order with transversal leading forms
    are Theorem E⁺⁺₂, with density under (NT⁺⁺).
* **A global argument.** For curves, Lemma D showed that some chart always works. For surfaces
  there are two sign conditions: the corner condition (CC) of Theorem LS₂c and the orthant
  condition of E_m. They need a topological input of the kind Theorem W gives in the real-part
  regime. That input is open in the imaginary regime. *Since then (§2g):* at real components the
  crossings of the real tangent planes with the cones of Trop(W) move the problem back into the
  real-part regime. They are forced when two rays of a cone wind differently round an oval, but
  not in general. Corollary BC is a first instance: D·D ≥ 0
  suffices for (CC). (By Lemma DD a coincidence curve has D·D ≤ 0, with equality only for an
  isolated one.)
* **Density.** Open for LS₂ points, as for LS points (aligned resonance). *Since then (§4d):*
  proved at the s = 2 boundary charts through a lattice plane of sheets (Lemma PL, Theorem Z_BC₂),
  and at RO₂ points through the boundary curve (Proposition Z_RO₂). Open for s = 1 when the
  rational kernel has rank one (all s = 1 points for n = 4), where only rays of sheets are
  available, and for LS₂c planes, whose sheets spiral. *Since then (§4d):* at rational ξ₀, rays
  give density in case (α) under (ρ), at real corner charts with t ∉ ℚ or (ρ_c), at corner charts
  with ζ ∉ ℝ, and in case (β) under (D-free) (Propositions Z_LS₂, Z_LS₂c and Z_LS₂β). At
  irrational ξ₀, segments along rational approximations do the same in cases (α) and (β)
  (Proposition Z_LS₂ι). Open: the real corner charts at irrational ξ₀, and the conditions when
  they fail.
