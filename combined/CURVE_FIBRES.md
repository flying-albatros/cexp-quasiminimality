# Non-products with curve fibres: K-adic Kronecker charts and the transfer of Theorem PC

This note carries the curve-product theory of `PRODUCTS_CURVE.md` (Theorem PC) over to general
V with dim π₁(V) = n − 1, i.e. curve fibres (e = 1 in the notation of `GENERAL_V.md`). It
addresses the open item of `GENERAL_V.md` §4 ("the transfer is not complete") and item (e) of
the ROADMAP's chart-completeness list.

**Status.**
* **The new phenomenon.** When the fibre equations have coefficients of different y-degrees,
  the limit fibre T₁(ξ₀) of Theorem GK at a real direction ξ₀ can be empty or degenerate. The
  right object is the **K-adic tropical curve** T(ζ₀) of the fibre over y = Kζ₀, ζ₀ = 2πiξ₀: a
  connected, balanced, 1-dimensional polyhedral complex that need not be a fan. T₁(ξ₀) is its
  initial degeneration at the point 0. For a product X × W, T(ζ₀) = Trop(W) is a fan with vertex 0.
* **Theorem GKK (K-adic Kronecker chart) [P], new.** Theorem GK with the limit fibre replaced
  by the initial degeneration of the fibre at a point a of T(ζ₀) with ℓ·a = 0. The points have
  e^y ~ K^a·t, so they sit at the logarithmic scale.
* **Corollary EK (edge chart) [P], new.** If the hyperplane ℓ_ℝ^⊥ crosses an edge of T(ζ₀)
  transversally at an interior point, then **every** lattice point p near Kξ₀ carries an
  exponential point. There is no Kronecker condition and no coincidence condition, even when ℓ
  is a rational direction. This has no product analogue: for products ℓ_ℝ^⊥ meets the fan
  Trop(W) only at its vertex.
* **Lemma X (crossing) [P].** ℓ_ℝ^⊥ always meets T(ζ₀), either transversally inside an edge or at
  a vertex where ℓ_ℝ changes sign. This replaces Lemma H's sign argument.
* **Theorem KC (smooth real directions) [P].** At a smooth real direction of real type, V has
  exponential points if ℓ_ℝ is irrational, or if it is rational and either the crossing is
  transverse or a coincidence holds on a vertex curve.
* **Theorem E_V (no smooth real zeros: dim Z_ℝ(Φ_d) ≤ n − 2) [P].** Lemma D(b) together with
  `FIBRE_FAN.md`'s Theorem KGER, without Theorem W and without "almost every linear position".
* **Corollary K_SV and Proposition E⁺_V (multiple real factors) [P].** The singular Kronecker
  chart and Theorem E⁺ transfer. For E⁺_V the proof is a reduction to Theorem E⁺, and the one new
  point (the steepest edge does not see the logarithmic drift of the fibre) is checked.
* **Theorem PC_V (assembly) [P].** Under (CI) and a K-adic regularity condition (TR), every V
  with curve fibres has exponential points, outside one residual case (R). §7f weakens (TR) to
  (TR°), with no schön condition. In (R), Φ_d's only real
  factors with an (n − 1)-dimensional real zero set are rational linear forms with **constant**
  coincidence values, and every crossing is at vertices whose curves omit those values. Moving
  coincidence values are handled by Lemma K_V (transcendence via Ax), the transfer of Lemma K(ii).
  * Inside (R), Theorem KZ (§7c) [P] gives points near every K-adically simple zero of
    s^q − e^{w*} on the K-adic curve with ν < 1, for every lattice point.
  * Theorem LS_V (§7d) [P] gives skeleton charts, where the y-dependence of the fibre enters at
    the same order as the X-equation as a coupling term. It is checked numerically, including the
    coupling.
  * **Theorem R (§7h) [P] closes (R) at the first order.**
    * Every zero at a kink of value < 1 gives points (Theorem KZ′, with no simplicity
      condition).
    * The cancellation cases of LS_V are solved; for A = 0, B ≠ 0 this is an exponential-linear
      balance.
    * Kinks at value exactly 1 are handled.
    * Left: the case where the first-order balance cancels at a lattice point, and one
      omitted-value coincidence.
    * Examples H and I check the two new mechanisms numerically.
  * For products, (R) is exactly where Theorems LS⁺ and LS_S were needed. Theorems KZ and LS_V
    are their non-product versions.
* **Theorem TR° (§7f) [P], new: the schön condition is removed.** (TR) is weakened to (TR°).
  * The fibre equations may be replaced by any *admissible system*: a combination of G and
    Φ − x whose transition matrix is invertible at the chart. This repairs bad generators and
    coefficients that vanish identically on a component of C_X.
  * The schön condition (iii) becomes a complete-intersection condition (iii°). Rouché's theorem
    with local degrees replaces the inverse function theorem, so non-reduced and singular initial
    degenerations are allowed. A double orbit gives two points per lattice point (Example F).
  * Freeness becomes non-orthogonality to the lattice of the curve (Lemma X^U). What is left is
    the case (NF), where the relevant factor of Φ_d is invariant under that lattice, and the
    *coupled* cases, where no admissible system satisfies (iii°).
* **Theorem CI_K (§7g) [P], new: (CI) is removed.** V can be any irreducible variety with curve
  fibres.
  * The combinatorics uses V's own K-adic curve, the fibre of V over a branch of X.
  * The equations are generic combinations of generators of I(V). They cut out V together with
    other components.
  * Proposition C2_K shows that the chart points belong to V at non-degenerate charts. Near such a
    chart the zero set is one connected manifold, and V has a point in it.
  * Under (CI′) (no other component dominates X), this holds at every chart; (CI′) can be
    arranged for n = 2.
  * Example G checks that the chart points of a non-complete-intersection example split between
    V and a residual component as predicted.
* **Numerics** (§8; seven examples, six scripts). For the edge charts there are two examples whose
  limit fibre T₁(ξ₀) is empty, so Theorem GK is blind. One has an irrational direction, the
  other a rational direction with an omitted coincidence value. For **every** lattice point
  tested (612 runs, K up to 10⁸) the exponential point is where Corollary EK puts it. The
  deviation decays as predicted: like K^{−1/√3} in the chart whose gap is 1/√3, and like 1/K up
  to logarithmic factors in the other two.
* **Theorem ZI_KK and Corollary ZC (density) [P], §7a.** At irrational directions the K-adic
  Kronecker charts give Zariski-dense exponential points, by Theorem ZI's argument with ZI_K's
  logarithmic normalisation.
  * So density holds for curve fibres whenever Φ_d has a real factor with an (n − 1)-dimensional
    real zero set that is not a rational linear form, and in Case II under (I).
  * Rational linear factors give aligned resonances, as for products, and stay open here.
* **Fibres of dimension e ≥ 2: K-adic cell charts (Theorem GKK_e, Lemma X_e, Theorem KC_e) [P],
  §7b.**
  * For real X, a transverse crossing of ker G with a maximal cell of the K-adic tropical fibre
    gives exponential points over every lattice point near Kξ₀, with no Kronecker or
    coincidence condition.
  * This covers real directions where V has no e-dimensional boundary (A7, item (5)), whenever
    such a crossing exists. Lemma X_e gives the crossing under Lemma H_e-type recession
    conditions.
  * Checked numerically for e = 2, n = 4, with an empty limit fibre (`num/kadic_cell_check.py`).
* **Density along rays (§7e) [P].** At rational directions, a K-adic ray lemma (Lemma RR_K, by
  o-minimality of ℝ_{an,exp}) and Ax's theorem (Lemma A_K) give density whenever some ray
  satisfies a non-degeneracy condition (ND). Theorem ZI_KK extends to e ≥ 2.
* **Density without (ND) (§7i) [P], new.**
  * Theorem ND: for free V, (ND) holds on a Zariski-dense set of rays of every offset-periodic
    chart, under a genericity condition (OP3) on the lattices of relations and one first-order
    non-vanishing (Q). The proof uses Ax's theorem, a dimension count and freeness.
  * This gives density at the aligned resonances (Corollary DR).
  * Density at E⁺_V points (Theorem Z_E⁺): their end coordinate is exponentially small, so the
    fibre can be truncated there, and the truncated solutions are convergent series in
    K^{−1/N} and log K that cannot be exponentially small along a ray. Corollary Z_E⁺′ does
    the same for multiple end-type factors without (c). Both need a simple root of the edge
    polynomial.
* **Assembly check (`ASSEMBLY_E1.md`) [P], new.** Checking the e ≤ 1 case analysis end to end
  added three results here.
  * Corollary E_V′ (§6): Theorem E_V holds at every component of C_X with a contact, for instance
    every end-type component, in Case I as well.
  * Lemma ZR_E (§7a): resonant contacts satisfy (ZR). So Corollary ZC(3) needs no irrationality
    condition; as stated before, it failed at every contact for Φ_d = y₁² + y₂² + y₃². The new
    ZC(4) covers multiple end-type factors with (c).
  * §7i: when the roots of g move, rational directions with a coincidence exist, so Corollary DR
    covers that case.
* **Not claimed.** Density where (OP3) or (Q) fails, at the charts of LS_V′ (iii)/(iv), and at
  E⁺-type charts whose edge polynomial has only multiple roots; the degenerate leftovers of
  (R°); V failing (TR°) for every admissible system, or in case (NF) (§7f); Rouché charts and
  multiple roots for V failing (CI′) (§7g); density at initial components of multiplicity ≥ 2.
  Nothing here is machine-checked, and it needs an independent check.

---

## 1. Setting and the K-adic tropical curve

* **(CI), e = 1.** V = Z(Φ − x, G₂, …, G_n) ⊆ ℂⁿ × (ℂ^×)ⁿ is irreducible of dimension n.
  * Φ ∈ ℂ[y] has degree d ≥ 1, with Φ − x irreducible. If d = 1, X is assumed additively free.
  * G_j = Σ_{α∈A_j} c_{j,α}(y)s^α ∈ ℂ[y, s^{±1}], with D_{j,α} := deg c_{j,α} and c⁰_{j,α} the
    top-degree form of c_{j,α}.
  * §7g removes (CI) for the K-adic charts (Proposition C2_K, Theorem CI_K): at non-degenerate
    chart points, and everywhere under the weaker condition (CI′). Proposition C2 of
    `BOUNDARY_EAC.md` did the same for Theorem GK.
* **Real directions.** Write Φ = Σ_k Φ_k by degree and C_X = Z(Φ_d). For a real zero ξ₀ of Φ_d
  put ζ₀ := 2πiξ₀, ℓ := ∇Φ_d(ξ₀) and c := Φ_{d−1}(ξ₀), minus x when d = 1. Euler gives ℓ·ξ₀ = 0.
  Call ℓ of **real type** if ℓ = λℓ_ℝ with λ ∈ ℂ^× and ℓ_ℝ ∈ ℝⁿ.
* **The K-adic fibre.** Let 𝕂 be the field of Puiseux series in K^{−1}, with val(K) = −1; it is
  algebraically closed with residue field ℂ. For ζ ∈ ℂⁿ let 𝒱_ζ ⊆ (𝕂^×)ⁿ be the curve cut out by
  G_j^{(ζ)}(s) := Σ_α c⁰_{j,α}(ζ)K^{D_{j,α}}s^α, j = 2, …, n.
  * Each coefficient of the fibre over y = Kζ + Z, with Z = O(log K), has the same leading term
    K^{D_{j,α}}c⁰_{j,α}(ζ). So 𝒱_ζ records the order of growth of the fibres near the direction ζ.
  * For a product X × W, G_j does not involve y and 𝒱_ζ = W for every ζ.
* **T(ζ).** For an irreducible component 𝒞 of 𝒱_ζ, Trop(𝒞) ⊆ ℝⁿ is the closure of
  {−val(s) : s ∈ 𝒞(𝕂)}. So a ∈ Trop(𝒞) means "points with s ~ K^a".
* **K-adic initial forms** (`FIBRE_FAN.md` §1). For a ∈ ℝⁿ put
  M_j(a) := max_α (D_{j,α} + ⟨a, α⟩) and
  L_j^{(a)}(ζ, t) := Σ_{α : D_{j,α}+⟨a,α⟩ = M_j(a)} c⁰_{j,α}(ζ)t^α.
  * These are the terms of G_j(Kζ, K^a t) of highest order in K, and the initial forms of the
    G_j^{(ζ)} at a.
  * Put Γ_a(ζ) := {t ∈ (ℂ^×)ⁿ : L_j^{(a)}(ζ, t) = 0 for all j}. The initial degeneration in_a(𝒞) is
    contained in Γ_a(ζ).
  * For a = 0, Γ₀(ζ₀) is the limit fibre T₁(ξ₀) of `GENERAL_V.md` §1, cut out by the top y-degree
    parts G_j^top(ζ₀, ·).

**Standard facts** (Maclagan–Sturmfels, *Introduction to tropical geometry*, Ch. 3: the
Fundamental Theorem 3.2.3 and the Structure Theorem 3.3.5). Let 𝒞 be an irreducible curve in
(𝕂^×)ⁿ.
* (F1) Trop(𝒞) is a connected, balanced, 1-dimensional rational polyhedral complex. Its vertices
  have rational coordinates, and its edges have rational directions.
* (F2) For a ∈ Trop(𝒞), in_a(𝒞) is non-empty, and Trop(in_a 𝒞) = star_a Trop(𝒞). So the punctures
  of the curve in_a(𝒞) ⊆ (ℂ^×)ⁿ point in the directions of the edges of Trop(𝒞) at a.
* (F3) If a lies in the relative interior of an edge with primitive direction w, then
  Trop(in_a 𝒞) = ℝw.
  * For m ⊥ w, s^m then has no zeros or poles at the punctures of any component of in_a(𝒞), so
    it is constant on each component.
  * Hence in_a(𝒞) is a finite union of **w-orbits** {t₀λ^w : λ ∈ ℂ^×}.
* (F4) The unbounded edges of Trop(𝒞) correspond to the punctures P of 𝒞 (the points of its
  smooth completion over 𝕂 outside the torus). With multiplicities, their directions sum to 0.
  * They span ℝⁿ iff 𝒞 is **free**: not contained in a coset of a proper subtorus.
  * If they all lay in m^⊥ for an integral m ≠ 0, then s^m would be a unit on the complete
    curve, hence constant.

> **(TR) K-adic regularity at ζ.** (i) c⁰_{j,α}(ζ) ≠ 0 for all j ≥ 2 and α ∈ A_j. (ii) 𝒱_ζ has
> a free irreducible component 𝒞 = 𝒞_ζ. (iii) For every a ∈ Trop(𝒞), the differentials of
> L_j^{(a)}(ζ, ·), j = 2, …, n, are linearly independent at every point of in_a(𝒞).

* (iii) is a schön condition: all initial degenerations of 𝒞 are smooth and cut out transversally
  by the initial forms of the given generators. There are only finitely many distinct initial
  degenerations.
* For a product it says that W is smooth, transversally cut out, and transversal to the boundary
  of a tropical compactification. That is the "regular end" hypothesis of Theorem E_m.
* (TR) is expected at generic ζ of a component of C_X whenever it holds at one point. This note
  only uses it at generic points, in the sense made precise in each statement.
* Along an unbounded edge, (iii) gives an isolated solution of KGER's K-adic initial system.
  This is the tropical regularity condition TRI of `FIBRE_FAN.md` §4 at that ray.
* §7f weakens (TR) to (TR°). The equations may be replaced by an admissible system, (iii) by a
  complete-intersection condition, and freeness by non-orthogonality (Lemma X^U). All results of
  §§2–7e hold under (TR°), with the changes listed in Theorem TR°.

## 2. Theorem GKK: the K-adic Kronecker chart

> **Theorem GKK.** Assume (CI) with e = 1. Let ξ₀ be a real zero of Φ_d with ℓ ≠ 0, and assume
> (i) of (TR) at ζ₀ = 2πiξ₀. Let a ∈ ℝⁿ with **ℓ·a = 0**. Suppose there are t₀ ∈ Γ_a(ζ₀), a
> logarithm L₀ of t₀ (e^{L₀} = t₀), and g* ∈ H := closure of ℓ·ℤⁿ in ℂ, such that:
>   (a) the differentials of L_j^{(a)}(ζ₀, ·), j ≥ 2, are linearly independent at t₀, so Γ_a is
>       a smooth curve near t₀;
>   (b) ℓ·dlog does not vanish on the tangent line T_{t₀}Γ_a;
>   (c) ℓ·L₀ + c + 2πig* = 0.
>
> Then V has infinitely many exponential points y = 2πip + a·log K + log t. Here p ∈ ℤⁿ,
> K := p·ξ₀/|ξ₀|², |p − Kξ₀| is bounded, and log t → L₀. Every interval [K, K + T(ε)] with K large
> contains such a point with |log t − L₀| < ε.
>
> (b) may be weakened to (b′): t₀ is an isolated zero of the limit system N(·; g*) below.

*Proof.* This is the proof of Theorem GK (`GENERAL_V.md` §2) with one change: s = K^a t
replaces s = τ.
1. **Expansion.**
   * Write p = Kξ₀ + δ with δ ⊥ ξ₀. Then y = Kζ₀ + Z, with Z := 2πiδ + a·log K + log t and
     |Z| ≤ C(1 + |δ| + log K).
   * *X-equation.* Use Φ_d(ζ₀) = 0, ∇Φ_d(ζ₀) = (2πi)^{d−1}ℓ and D^kΦ_k′(Kζ₀) = O(K^{k′−k}). Then
     (Φ(y) − x)/(2πiK)^{d−1} = ℓ·Z + c + O((1 + |Z|)^d/K).
     Since ℓ·a = 0, ℓ·Z = 2πiℓ·δ + ℓ·log t. The a·log K term drops out.
   * *Fibre equations.* By (i),
     c_{j,α}(Kζ₀ + Z) = K^{D_{j,α}}(c⁰_{j,α}(ζ₀) + O((1 + |Z|)^{D_{j,α}}/K)). Hence
     K^{−M_j(a)}G_j(y, K^a t) = L_j^{(a)}(ζ₀, t) + O(K^{−η}) + O((1 + |Z|)^D/K),
     where η > 0 is the least positive gap M_j(a) − D_{j,α} − ⟨a, α⟩, and D := max D_{j,α}.
   * Both hold uniformly for t in a compact neighbourhood of t₀ and |δ| ≤ r.
2. **The limit system.** N(t; g) := (ℓ·log t + c + 2πig, L^{(a)}(ζ₀, t)) is a square system
   in t, with the branch of log near L₀.
   * By (c), N(t₀; g*) = 0.
   * Its Jacobian has rows ℓ·diag(t)^{−1} and ∂_tL^{(a)}. By (a) the second block has rank n − 1,
     with kernel T_{t₀}Γ_a. By (b) the first row is non-zero on that kernel. So the Jacobian is
     invertible.
3. **Kronecker.** ℓ·δ = ℓ·p ∈ ℓ·ℤⁿ ⊆ H, by Euler. Step 3 of Theorem GK (`KRONECKER.md` §2, step 2)
   gives, for every ε, a radius r(ε) and a length T(ε): every interval [K, K + T(ε)] contains
   p·ξ₀/|ξ₀|² for some p with |δ| ≤ r(ε) and |ℓ·δ − g*| < ε.
4. **Rouché.**
   * The normalised system N_K(t) := ((Φ(y) − x)/(2πiK)^{d−1}, (K^{−M_j(a)}G_j(y, K^a t))_j)
     equals N(t; ℓ·δ) + O(K^{−η} + (log K)^{max(d,D)}/K), uniformly near t₀.
   * By step 2 and the inverse function theorem, N(·; g) has a non-degenerate zero within O(ε)
     of t₀ for |g − g*| < ε. Rouché's theorem in n variables then gives a zero of N_K.
   * Under (b′), the local degree of N(·; g*) at t₀ is positive, and the same argument applies.
5. **Conclusion.** e^y = K^a t, so y is an exponential point of V. Distinct p give distinct
   points, since Im y = 2πp + O(1). ∎

*Remarks.*
* **a = 0** is Theorem GK at e = 1, with Γ₀(ζ₀) = T₁(ξ₀).
* **Why ℓ·a = 0.** The X-equation sees the logarithmic shift a·log K only through ℓ·a·log K.
  With ℓ·a ≠ 0 nothing balances it at bounded t. For real type, ℓ·a = 0 is the single real
  condition ℓ_ℝ·a = 0: a must lie on the hyperplane ℓ_ℝ^⊥ through the origin.
* **Sizes.** The points have Re y = a·log K + O(1) and Im y = 2πKξ₀ + O(1). Coordinates with
  a_i < 0 tend to 0 like K^{a_i}, and those with a_i > 0 grow like K^{a_i}.

## 3. Edge charts and vertex charts

> **Corollary EK (edge chart).** In the setting of Theorem GKK, suppose Γ_a(ζ₀) contains a
> w-orbit O = {t₀λ^w} (w ∈ ℤⁿ primitive), with (a) at every point of O, and **ℓ·w ≠ 0**.
> Then for every r > 0 there is K₁ such that every p ∈ ℤⁿ with K := p·ξ₀/|ξ₀|² ≥ K₁ and
> |δ| ≤ r, δ := p − Kξ₀, carries an exponential point
> y = 2πip + a·log K + L₀ + w·log λ + o(1), with
> log λ = −(ℓ·L₀ + c + 2πiℓ·δ)/(ℓ·w).

*Proof.*
* On O, T_tO is spanned by (w_it_i)_i, and ℓ·dlog of it is ℓ·w ≠ 0. So (b) holds.
* ℓ·log(t₀λ^w) = ℓ·L₀ + (ℓ·w)log λ takes every complex value. So for each g, the limit system
  N(·; g) has the zero t(g) = t₀λ(g)^w, with log λ(g) = −(ℓ·L₀ + c + 2πig)/(ℓ·w). By (a) along
  O, the zero is non-degenerate.
* For |δ| ≤ r, g = ℓ·δ ranges over a compact set, so the zeros t(g) and the inverse Jacobians are
  uniformly bounded. Step 4 of Theorem GKK then applies to every such p, with no Kronecker
  step. ∎

*Remarks.*
* The exponential points of an edge chart lie over **all** lattice points of a cylinder around
  ℝ₊ξ₀. Lattice points that differ by a multiple of w carry the same point (replacing p by p + jw
  shifts log λ by −2πij), so the distinct points are indexed by the classes modulo ℤw. Kronecker
  charts use only a relatively dense but thin subset (step 3), and need
  (c).
* At a point a in the relative interior of an edge of Trop(𝒞) with direction w, Γ_a contains
  in_a(𝒞), a union of w-orbits (F3). (TR)(iii) gives (a) along them.

> **Corollary VK (vertex chart).** In the setting of Theorem GKK, let Γ be an irreducible
> component of in_a(𝒞) along which (a) holds, and suppose Γ has a puncture of direction w with
> ℓ·w ≠ 0.
>   (1) If ℓ·ℤⁿ is not discrete, (a)–(c) hold at some point of Γ.
>   (2) If ℓ = μq with q ∈ ℤⁿ primitive and μ ∈ ℂ^×, then (a), (b′), (c) hold at a point of Γ
>       iff s^q takes the value e^{−c/μ} on Γ.

*Proof.*
* **Lemma H holds for Γ.** `KRONECKER.md` Lemma H uses freeness of W only to have some puncture
  with ℓ·v_P ≠ 0. Its other input, Σ_P ℓ·v_P = 0, holds for every irreducible curve. So for every
  real line Λ ⊂ ℂ, h(Γ̃) ∩ Λ is non-empty and relatively open in Λ, where h := ℓ·log t on the
  universal cover of Γ's normalisation.
* **(1)** A non-discrete closed subgroup H of ℂ contains a line λℝ. Take Λ := −c − 2πiλℝ. The
  admissible values h(Γ̃) ∩ Λ form a relatively open set, and h has only countably many critical
  values. So some admissible point is non-critical, which gives (b), and (a) holds there by
  hypothesis.
* **(2)** Here H = μℤ and h = μ·log s^q, so (c) says s^q(t₀) = e^{−c/μ}. Since Γ has a puncture
  with q·w ≠ 0, s^q is non-constant on Γ. So each such t₀ is isolated in its h-fibre, which is
  (b′) at a smooth point of Γ. ∎

## 4. Lemma X: where ℓ_ℝ^⊥ meets the K-adic curve

> **Lemma X.** Let 𝒞 ⊆ (𝕂^×)ⁿ be an irreducible free curve, and r ∈ ℝⁿ ∖ {0}. Then
> r^⊥ ∩ Trop(𝒞) ≠ ∅. Moreover at least one of the following holds:
>   (α) **transverse crossing:** r^⊥ contains a point a in the relative interior of an edge of
>       Trop(𝒞) whose direction w has r·w ≠ 0;
>   (β) **crossing vertex:** r^⊥ contains a vertex a of Trop(𝒞) with outgoing edge directions
>       w₊, w₋ such that r·w₊ > 0 > r·w₋.
>
> In case (β), some irreducible component of in_a(𝒞) has a puncture of direction w with r·w ≠ 0.

*Proof.*
* **A zero exists.** By (F4) the directions u_P of the unbounded edges span ℝⁿ and satisfy
  Σ m_Pu_P = 0. So r·u_P takes both signs. Hence φ(a) := r·a is unbounded above and below on
  Trop(𝒞), which is connected by (F1). So φ vanishes somewhere on it.
* **The trichotomy.** Let Z := φ^{−1}(0) ∩ Trop(𝒞), and suppose (α) fails. Then Z consists of
  vertices and of whole edges inside r^⊥.
  * Let Z₀ be a connected component of Z. If no vertex of Z₀ had an edge leaving r^⊥, Z₀ would
    be open and closed in Trop(𝒞), hence all of it. That is impossible, since φ is unbounded.
  * At a vertex a of Z₀ with an edge leaving r^⊥, the balancing condition Σ_e m_e w_e = 0 over
    the outgoing edges gives Σ_e m_e (r·w_e) = 0. The edges inside r^⊥ contribute 0, and some
    edge contributes non-zero. So both signs occur, which is (β).
* **The last claim.** By (F2), the punctures of the components of in_a(𝒞) point along the edges
  of Trop(𝒞) at a, and every edge arises this way. ∎

For a product, Trop(𝒞) = Trop(W) is a fan with its only vertex at 0. Then r^⊥ meets it at 0 and
along the rays inside r^⊥. So for products only (β) occurs, at a = 0 with in_0 = W. That is
`KRONECKER.md`'s setting, and Lemma H's sign argument is the balancing step above.

## 5. Smooth real directions: Theorem KC

> **Theorem KC.** Assume (CI) with e = 1. Let ξ₀ be a real zero of Φ_d with ℓ = λℓ_ℝ of real
> type, and assume (TR) at ζ₀ = 2πiξ₀. Then V has infinitely many exponential points if any of
> the following holds:
>   (1) ℓ_ℝ^⊥ crosses Trop(𝒞_{ζ₀}) transversally (case (α) of Lemma X). The points then lie over
>       every lattice point of a cylinder around ℝ₊ξ₀;
>   (2) ℓ_ℝ ∉ ℝ·ℚⁿ;
>   (3) ℓ_ℝ = q ∈ ℤⁿ primitive (scaling absorbed into λ), and at some crossing vertex a,
>       s^q takes the value e^{−c/λ} on a component of in_a(𝒞) on which s^q is non-constant.

*Proof.* Every point a ∈ ℓ_ℝ^⊥ has ℓ·a = λℓ_ℝ·a = 0, so Theorem GKK applies at the points of
Lemma X. In case (α), Corollary EK applies, using (F3) and (TR)(iii); note ℓ·w = λℓ_ℝ·w ≠ 0.
* In (2), Lemma X gives (α) or (β). Case (α) is handled above. In case (β), Corollary VK(1)
  applies to the component given by Lemma X, since ℓ·ℤⁿ = λ·ℓ_ℝℤⁿ is dense in λℝ.
* In (3), Corollary VK(2) applies. ∎

**Where ξ₀ comes from.** Suppose dim Z_ℝ(Φ_d) = n − 1. Lemma D(a) of `PRODUCTS_CURVE.md` concerns
Φ_d alone, so it applies verbatim: Φ_d = S^mT with S real, and the real zeros ξ₀ of S with
∇S(ξ₀) ≠ 0 ≠ T(ξ₀) form an open set 𝒰, Zariski dense in Z(S).
* For m = 1, ℓ = T(ξ₀)∇S(ξ₀) is of real type, with ℓ_ℝ = ∇S(ξ₀).
* If (TR) holds on an open dense subset 𝒰′ ⊆ 𝒰, then:
  * when S is not a real multiple of a rational linear form, Lemma K(i) of `PRODUCTS_CURVE.md`
    gives ξ₀ ∈ 𝒰′ with ∇S(ξ₀) irrational, so (2) applies. The irrational set is comeagre in 𝒰;
  * when S = q·y, every ξ₀ ∈ 𝒰′ has ℓ_ℝ ∝ q, and (1) or (3) must be checked.

*Why the transverse case is common.* The vertices of T(ζ₀) sit at rational points determined by
the degrees D_{j,α}. For generic ζ₀ they are locally constant, because the coefficients c⁰(ζ₀)
are units. As ξ₀ moves in 𝒰, the hyperplane ℓ_ℝ^⊥ turns with the Gauss map of Z(S).
* So a vertex a ≠ 0 lies on ℓ_ℝ^⊥ only for special ξ₀, unless ∂_aS vanishes on Z(S).
* For generic ξ₀ the crossings are therefore transverse edge points, plus the vertex 0 if 0 is a
  vertex of T(ζ₀). In the second case the curve there is T₁(ξ₀), and Theorem GK applies as before.
* When the fibre coefficients have different y-degrees, T(ζ₀) is typically not a fan, and
  transverse crossings occur. The examples of §8 have T₁(ξ₀) = ∅ and only transverse crossings.

## 6. No smooth real zeros: Theorem E_V

> **Theorem E_V.** Assume (CI) with e = 1, and dim Z_ℝ(Φ_d) ≤ n − 2. Let R be an irreducible
> factor of Φ_d and v ∈ ℤⁿ primitive with ∂_vR ≢ 0. Assume TRI (`FIBRE_FAN.md` §4) along
> σ = ℝ₊v on the component Z(R) of C_X. Then V has infinitely many exponential points.

*Proof.*
1. **Contacts from Lemma D(b).** The set Z_ℝ(Φ_d) + ℝv has dimension ≤ n − 1, hence empty
   interior.
   * Take p ∈ ℝⁿ outside it, generic. Then r_p(τ) := R(p + vτ) is non-constant, since
     ∂_vR ≢ 0, and its roots are non-real and simple.
   * Simplicity holds because the discriminant in τ is not identically 0: otherwise
     Z(R) ∩ Z(∂_vR) would have dimension n − 1, so R | ∂_vR, which is impossible.
   * For a root τ₀ put ζ := i·sgn(Im τ₀)(p + vτ₀). Then R(ζ) = 0, Re ζ = −|Im τ₀|·v, and
     ∂_vR(ζ) ≠ 0.
2. **These contacts are Zariski dense in Z(R).** They form the set
   M := Z(R) ∩ (ℝ₋v + iℝⁿ) near ζ.
   * Since ℂv ⊆ ℝv + iℝⁿ and ∂_vR(ζ) ≠ 0, the intersection is transversal, so M is a real
     manifold of dimension (2n − 2) + (n + 1) − 2n = n − 1.
   * T_ζM is totally real. If w and iw both lie in ℝv + iℝⁿ, then w ∈ ℂv, and
     T_ζZ(R) ∩ ℂv = 0.
   * So M is a maximal totally real submanifold of Z(R)_reg. A polynomial vanishing on M
     vanishes on Z(R).
   * Hence M ⊄ B_σ, and we may take ζ ∈ M ∖ B_σ.
3. **KGER.** Write ζ = vω₀ + 2πiθ with ω₀ = −|Im τ₀| < 0 and θ = Im ζ/2π.
   * Put ς := sgn(Im τ₀) and f_p(τ) := Φ_d(p + vτ). As in Lemma D(b),
     Φ_d(ζ + (ω − ω₀)v) = (iς)^d f_p(τ₀ − iς(ω − ω₀)). This is a non-zero polynomial in ω,
     since f_p(0) = Φ_d(p) ≠ 0. So ω₀ is an isolated (possibly multiple) root of the X-part.
   * Every ζ′ ∈ M near ζ arises in the same way from some p′ near p + ℝv, and
     p′ ∉ Z_ℝ(Φ_d) + ℝv, since that condition is open and invariant under ℝv. So this holds at
     the ζ chosen in step 2.
   * TRI gives an isolated solution t₀ of the K-adic fibre system L^{(v′)}(ζ, ·) = 0, with the
     c⁰_{j,α}(ζ) non-zero.
   * The system of KGER(ii) is block triangular, so (ω₀, t₀) is isolated. Theorem KGER applies. ∎

*Remarks.*
* This is Theorem G_V of `FIBRE_FAN.md` at e = 1, for a fixed V. Theorem W and "almost every A"
  are not needed: Lemma D(b) supplies the contact directly. The hypothesis C_X ∩ iℝⁿ = {0} of
  G_V and of Corollary D′_gen (`GENERAL_V.md` §4) is weakened to dim Z_ℝ(Φ_d) ≤ n − 2.
* **Choosing v.** Suppose (TR) holds at generic ζ ∈ Z(R). Then TRI holds along every unbounded
  edge of Trop(𝒞_ζ), up to the sign convention s = u^vτ^E for the end u → 0. By (F4) these
  directions span ℝⁿ. So some v among them has ∂_vR ≢ 0; otherwise R would be invariant under
  all translations. Both signs ±v are available, since C_X = −C_X.
* **d = 1.** For d = 1 and ℓ not of real type, Z_ℝ(Φ₁) has dimension n − 2, and Theorem E_V
  applies. If ℓ is of real type and irrational, Theorem KC(2) applies. If ℓ is of real type and
  rational, X is not additively free. So **for d = 1 no input from Gallinaro is needed**.
  * The same holds for products. Theorem E (`PROP_D.md`) has no degree restriction. Theorem K
    (`KRONECKER.md`) is stated for d ≥ 2, but for d = 1 its expansion step is exact once x is
    absorbed into the constant (c := Φ₀ − x), so Corollary K1 covers irrational real type. Hence
    Theorem PC also holds for d = 1 and additively free X without Gallinaro's theorem.

**Every component of C_X with a contact.** The proof of Theorem E_V uses dim Z_ℝ(Φ_d) ≤ n − 2
only to find contacts. So it applies to a single component of C_X, in Case I as well.

> **Corollary E_V′ (components with a contact) [P].** Let R be an irreducible factor of Φ_d, of
> any multiplicity, and v ∈ ℤⁿ primitive with ∂_vR ≢ 0. Assume TRI along σ = ℝ₊v on Z(R). Call
> ζ ∈ Z(R) a **contact** if Re ζ ∈ ℝ₋v ∖ {0} and ∂_vR(ζ) ≠ 0. If Z(R) has a contact, then V has
> infinitely many exponential points. Contacts exist whenever dim Z_ℝ(R) ≤ n − 2, whatever
> dim Z_ℝ(Φ_d) is.

*Proof.*
* **Contacts.** If dim Z_ℝ(R) ≤ n − 2, then Z_ℝ(R) + ℝv has empty interior. For p outside it
  and outside Z(Φ_d), R(p + vτ) is non-constant with only non-real roots, and step 1 of Theorem
  E_V turns such a root into a contact. The other factors of Φ_d play no role.
* **Steps 2 and 3.** Step 2 uses only ∂_vR(ζ) ≠ 0. So the contacts near a given one form a
  maximal totally real submanifold M of Z(R)_reg, Zariski dense in Z(R).
  * Step 3 needs ω ↦ Φ_d(ζ + (ω − ω₀)v) to be a non-zero polynomial. If it vanished identically
    for ζ in a Zariski-dense subset of M, then Z(R) + ℂv would lie in Z(Φ_d). Since ∂_vR ≢ 0,
    that set is dense in ℂⁿ, which is absurd.
  * So generic contacts qualify, and Theorem KGER applies as before. ∎

*Remarks.*
* **Types of components.** Call a component Z(R) of C_X of **end type** if dim Z_ℝ(R) ≤ n − 2,
  and of **real type** if dim Z_ℝ(R) = n − 1. A real-type R is real up to a scalar, by the proof
  of Lemma D(a).
  * Case I means that some component is of real type.
  * An end-type component gives points by Corollary E_V′, under TRI and ¬(NF) there, in either
    case. So the residual case (R) of Theorem PC_V matters only when every component of C_X is
    of real type, or when the end-type ones fail TRI or (NF).
* **Real-type components can have contacts too.**
  * For real S of degree ≥ 2, S(p + vτ) has non-real roots for an open set of p, unless S is
    hyperbolic with respect to v. The light cone y₁² + y₂² − y₃² has contacts for v = e₁.
  * Real hyperplanes have none. If R = r·y with r ∈ ℝⁿ, then r·Re ζ = 0 and Re ζ ∈ ℝv ∖ {0}
    force r·v = 0, that is, ∂_vR = 0.
* **Hypotheses.** As for Theorem E_V, the choice of v needs only ¬(NF) (Theorem TR°(4)). V owns
  the points under (CI′), or when m = 1 and the TRI zero is non-degenerate (Theorem CI_K(1)).
* The assembled statement for e ≤ 1, which uses this, is Theorem M1 of `ASSEMBLY_E1.md`.

## 7. Multiple real factors, and the assembly

Let S be a real factor of Φ_d with dim Z_ℝ(S) = n − 1 and multiplicity m ≥ 2. Write
Φ_{d−m+i} = S^iT_i under condition (c) of `PRODUCTS_CURVE.md`, and put
g(w) := Σ_{i=0}^{m} T_i(ξ₀)w^i and ℓ′ := ∇S(ξ₀) ∈ ℝⁿ.

> **Corollary K_SV (singular K-adic Kronecker chart).** Assume (c), ξ₀ ∈ 𝒰 and (TR) at
> 2πiξ₀. Then V has infinitely many exponential points if ℓ′^⊥ crosses Trop(𝒞) transversally,
> or ℓ′ ∉ ℝ·ℚⁿ, or S = q·y and some s^q takes a value e^{w*} (g(w*) = 0) on a component of
> in_a(𝒞), at a crossing vertex a, on which s^q is non-constant.

*Proof.*
* Step 1 of Theorem K_S (`PRODUCTS_CURVE.md` §2) gives
  (Φ(y) − x)/(2πiK)^{d−m} = g(ℓ′·Z) + O((1 + |Z|)^{m+1}/K),
  now with Z = 2πiδ + a·log K + log t and |Z| = O(log K).
* With ℓ′·a = 0, the limit system is (g(2πiℓ′·δ + ℓ′·log t), L^{(a)}(ζ₀, t)). Theorem GKK's
  proof applies with ℓ·log t + c + 2πig replaced by g(ℓ′·log t + 2πig). A multiple root of g
  gives an isolated zero of positive multiplicity, so (b′) applies.
* Lemma X with r = ℓ′, Corollary EK (h′ = ℓ′·log t takes every value on a transverse orbit) and
  Corollary VK (Lemma H, or a coincidence) then finish the proof, as in Theorem KC. ∎

> **Proposition E⁺_V.** Assume S^{m−j} ∤ Φ_{d−j} for some 1 ≤ j < m, so θ* > 0 in the notation
> of Theorem E⁺ (`CHART_COMPLETENESS.md` §2.5). Assume (TR) at 2πiξ̂ for ξ̂ in a non-empty open
> subset 𝒪 ⊆ 𝒰, symmetric under ξ̂ ↦ −ξ̂. Then V has infinitely many exponential points y with
> Re y = −2π|p|^{θ*}(Im σ + o(1))·v + O(log |p|). Here −v is the direction of an unbounded edge
> of Trop(𝒞_{2πiξ̂}) with ∂_vS(ξ̂) ≠ 0.

*Proof.* This is the proof of Theorem E⁺, with the end of W at a puncture replaced by the end of
the K-adic fibre along the unbounded edge −v. Two points need checking.
* **The end of the fibre.**
  * Write s = u^vτ^E. Let a′ be the τ-coordinates of the base vertex of the edge, and put
    τ = K^{a′}τ̂.
  * On the E⁺ scale, y = Kζ̂ + O(K^{θ*}) with ζ̂ = 2πiξ̂, and |u| = e^{−2π Im t} ≤ e^{−cK^{θ*}}.
    The normalised fibre equations are therefore
    L̂(ζ̂, τ̂) + O(K^{−η} + K^{θ*−1} + e^{−cK^{θ*}}·K^{C}),
    where L̂ is KGER's K-adic initial system along the edge.
  * By (TR)(iii), L̂(ζ̂, ·) has a non-degenerate zero τ̂₀(ξ̂), continuous in ξ̂ ∈ 𝒪. So
    y = 2πi(p + vt) + α, with α = E(a′·log K + log τ̂) = O(log K).
  * The difference from E⁺ is that α grows like log K instead of being bounded.
* **The steepest edge does not see α.**
  * In F(z) = Φ(2πiz + α), the α-dependent part of B_j is Σ_{i≥1}(1/i!)D^iΦ_{d−j+i}[α^i].
  * Put o(j′) := ord_SΦ_{d−j′}. The term with i ≥ 1 contributes to c_{j,a} only for
    a ≥ o(j − i) − i. Its slope 1 − j/(m − a) is then below the slope of the point (j − i, o(j − i))
    when o(j − i) < m − (j − i), because i(m − o) > (j − i)i.
  * It is at most 0 when o(j − i) ≥ m − (j − i).
  * So every α-term lies strictly below the steepest edge. The edge polynomial E_ξ̂ is that of
    Theorem E⁺, and the α-terms contribute O(|p|^{−η}(log |p|)^C).
* **The rest.** Rouché in (σ, τ̂) applies to the joint system. Its limit (E_ξ̂(σ), L̂(ζ̂, τ̂)) is
  block diagonal with an isolated zero (σ₀, τ̂₀). The choice of σ₀ with Im σ₀ > 0 (E⁺ step 3)
  uses ξ̂ ↦ −ξ̂.
  * Here c⁰_{j,α}(−ζ) = (−1)^{D_{j,α}}c⁰_{j,α}(ζ) gives
    L^{(a)}(−ζ, t) = (−1)^{M_j}L^{(a)}(ζ, e^{−iπa}t).
  * So T(−ζ) = T(ζ), with translated initial degenerations, and (TR) and the edge −v persist. ∎

> **Lemma K_V (moving coincidence values).** Let S = q·y with q ∈ ℤⁿ primitive, with m = 1 or
> (c). Let w*(ξ₀) be a root of g_{ξ₀}, for m = 1 the value −Φ_{d−1}(ξ₀)/T(ξ₀): a branch, on an
> open subset of q^⊥ ∩ ℝⁿ, of an algebraic function that is homogeneous of degree 0. Suppose that
> on that open set, (TR) holds, the combinatorial type of Trop(𝒞_{2πiξ₀}) is constant, and a is a
> crossing vertex with a component Γ(ξ₀) of in_a(𝒞) on which s^q is non-constant. If w* is not
> constant, then outside a meagre subset, s^q takes the value e^{w*(ξ₀)} on Γ(ξ₀).

*Proof.*
* **The omitted values are algebraic.** s^q is a non-constant rational function on the
  completion of Γ(ξ₀), so it takes every value there. On Γ(ξ₀) it can omit only values attained
  exclusively at punctures, and these are values s^q(P) at punctures P whose direction w has
  q·w = 0.
  * There are finitely many such punctures. Their values are given locally by branches ω_i(ξ₀)
    of algebraic functions, because the coefficients c⁰_{j,α}(2πiξ₀) of the initial system are
    polynomial in ξ₀.
* **No identity e^{w*} = ω_i.** Suppose e^{w*(ξ₀)} = ω_i(ξ₀) on a non-empty open set.
  * By analytic continuation it holds on an open subset of the complexification. Restrict it to
    a complex line on which w* is non-constant.
  * Then e^{w*} would be algebraic over ℂ(w*). This contradicts Ax's theorem for one function
    (*On Schanuel's conjectures*, Thm 3, with n = 1): tr.deg ℂ(f, e^f) ≥ 2 for a non-constant
    germ f.
  * So each set {e^{w*} = ω_i} is a proper real-analytic subset, hence nowhere dense, and their
    countable union over branches and open sets is meagre. ∎

So **Lemma K(ii) of `PRODUCTS_CURVE.md` transfers**. For products the omitted values are fixed
and the argument is a count; here they move algebraically, and transcendence replaces the count.
With Corollary VK(2), every rational factor whose coincidence values move gives points.

> **Theorem PC_V (curve fibres, assembly).** Assume (CI) with e = 1, X = {Φ = x} with Φ − x
> irreducible of degree d ≥ 1 (additively free if d = 1). Assume (TR) at generic points of each
> component of Z(Φ_d)_red: on a dense open subset of the real points used, and at generic points
> in Case II. Then V has infinitely many exponential points, except possibly in the residual
> case:
>
> **(R)** dim Z_ℝ(Φ_d) = n − 1, and every real factor S of Φ_d with dim Z_ℝ(S) = n − 1 is a
> real multiple of a rational linear form q·y, has m = 1 or satisfies (c), **has the roots of
> g_{ξ₀} constant on q^⊥**, and has the following property at generic ξ₀ ∈ q^⊥:
> * q^⊥ meets Trop(𝒞_{2πiξ₀}) only at vertices and along edges inside q^⊥;
> * at every crossing vertex a, s^q omits every value e^{w*} (g_{ξ₀}(w*) = 0) on every component
>   of in_a(𝒞) on which it is non-constant.

*Proof.* Lemma D concerns Φ_d alone.
* **Case II** (dim Z_ℝ(Φ_d) ≤ n − 2): Theorem E_V, with v chosen as in its remark.
* **Case I:** take S, m, T from Lemma D(a).
  * m = 1: Theorem KC.
  * m ≥ 2 and (c) fails: Proposition E⁺_V. By (F4) some unbounded edge has ∂_vS(ξ̂) ≠ 0.
  * m ≥ 2 and (c) holds: Corollary K_SV.
  * For S = q·y with m = 1 or (c), suppose some root of g_{ξ₀} moves on q^⊥. At a transverse
    crossing Corollary EK (or K_SV) applies. Otherwise Lemma X gives a crossing vertex, and
    Lemma K_V supplies the coincidence that Corollary VK(2) (m = 1) or Corollary K_SV (m ≥ 2)
    needs there.
* What is not covered is exactly (R). ∎

*Remarks.*
* *Sharpened since (Corollary E_V′, §6).* An end-type component of C_X gives points in Case I as
  well. So (R) can occur only if, in addition, no end-type component satisfies TRI and ¬(NF).
* **Products.** For X × W, (R) holds iff S = q·y, the roots of g are constant, and s^q omits
  the coincidence values on W. This is exactly the case where `PRODUCTS_CURVE.md` needs Theorems
  LS⁺ and LS_S.
  * *Corrected:* an earlier version of this remark said that Lemma K(ii) does not transfer. It
    does, by Lemma K_V. Moving omitted values are algebraic, and e^{w*} with w* non-constant is
    not.
* **(R) occurs for non-products.** Twist a product by y: V := {(s₁, s₂/y₂, s₃/y₃) ∈ W₀}. Then
  T(ζ₀) = Trop(W₀) + (0, 1, 1). For q = e₁ the vertex (0, 1, 1) lies on q^⊥. If s₁ omits the
  coincidence value on W₀, this is (R).
  * The twist (s₁/y₂, s₂/y₂, s₃/y₃) moves the vertex off q^⊥ and creates a transverse crossing.
    That is Example B of §8.
* **What (R) needs.** The product proofs (LS⁺, LS_S) move along a ray inside q^⊥ towards the
  puncture where s^q tends to the omitted value, at a logarithmic rate.
  * The non-product analogue moves along the edges of Trop(𝒞) inside q^⊥, starting at a crossing
    vertex. Along such an edge, in_a(𝒞) consists of orbits on which s^q is constant, and the
    deviation of s^q is governed by terms below the initial forms.
  * The bookkeeping is a two-scale Newton polygon, as in LS_S, but with the K-adic structure of
    the fibre along the edge. It is not done here.

## 7a. Density at irrational directions (Theorem ZI_KK)

The K-adic Kronecker charts are non-degenerate in the sense of `DENSITY_IRRATIONAL.md`. Theorem
ZI's argument applies to them once ZI_K's logarithmic normalisation is used. This gives density
at irrational directions.

**Setting.**
* This is the setting of Theorem GKK: ζ₀ = 2πiξ₀ with ℓ ≠ 0, (TR)(i), a ∈ ℝⁿ with ℓ·a = 0, and
  Γ an irreducible component of Γ_a(ζ₀) (an edge orbit or a vertex curve).
* Let Γ° ⊆ Γ be the dense open set where (a) and (b) hold. Put A := {η ∈ ℂⁿ : ℓ·η + c = 0},
  Ψ₀(η, t) := e^{η}t^{−1} on A × Γ°, and Σ := Ψ₀^{−1}((S¹)ⁿ).
* (b) says exactly that Ψ₀ is a local biholomorphism: the differential (u, v) ↦ u − dlog v on
  ker ℓ × T_tΓ is injective iff ℓ·dlog(T_tΓ) ≠ 0. So Σ is a totally real submanifold of A × Γ°
  of real dimension n = dim_ℂ(A × Γ), as in Theorem ZI.

> **Theorem ZI_KK.** In this setting, assume Σ ≠ ∅ and **(I)**: the coordinates of ξ₀ are
> ℚ-linearly independent. Then the exponential points of V are Zariski dense in V.

*Proof.* This is the proof of Theorem ZI (GK case), with the normalisation of Theorem ZI_K.
1. **Normalised coordinates.**
   * Put ε := 1/K and write y = ζ₀/ε + log(1/ε)·a + η̃ and s = ε^{−a}t.
   * Since ℓ·a = 0, the scaled X-equation reads ℓ·η̃ + c + O(ε log²(1/ε)) = 0, as in step 1 of
     Theorem GKK. So η̃ ranges over an analytic deformation A_ε of A, trivialised over A.
   * The scaled fibre equations K^{−M_j(a)}G_j(y, ε^{−a}t) equal
     L_j^{(a)}(ζ₀, t) + O(ε^{η}) + O(ε log(1/ε)).
   * Near a point of Γ°, (a) makes the fibre a graph t = T(ε, η̃, γ) over a local coordinate γ
     of Γ, with T → γ as ε → 0.
   * T has a convergent expansion in ε^r(log ε)^b, where r runs over the monoid generated by
     the finitely many gaps (which may be irrational) and by 1, and b is bounded for each r.
   * Since e^{log(1/ε)a} = ε^{−a}, the exponential condition e^y = s becomes exactly
     t = e^{2πiξ₀/ε}e^{η̃}, that is, Ψ_ε(η̃, γ) := e^{η̃}T(ε, η̃, γ)^{−1} = e^{−2πiξ₀/ε}.
2. **Accumulation on Σ.**
   * Ψ_ε → Ψ₀ in C¹ as ε → 0, and Ψ₀ is a local biholomorphism on A × Γ°.
   * By (I), the flow K ↦ Kξ₀ is dense in ℝⁿ/ℤⁿ, so the twist e^{−2πiξ₀/ε} comes arbitrarily
     close to every point of (S¹)ⁿ along ε → 0.
   * For (η*, γ*) ∈ Σ, the inverse function theorem for Ψ_ε at the ε for which the twist is near
     Ψ₀(η*, γ*) gives exponential points with (η̃, γ) → (η*, γ*).
3. **Expansion.**
   * Let F ∈ ℂ[y, s^{±1}] vanish at every exponential point of V. Write
     F = Σ_β F_β(y)s^β, with D := deg_y F.
   * Along the parametrisation (ε, η̃, γ) ↦ (y, ε^{−a}T),
     ε^D F = Σ_β ε^{−⟨a,β⟩}·ε^D F_β(ζ₀/ε + log(1/ε)a + η̃)·T^β
           = Σ_{r,b} ε^r(log ε)^b f_{r,b}(η̃, γ).
   * The f_{r,b} are analytic on A × Γ° near the chart. The exponents r lie in finitely many
     translates −⟨a, β⟩ of a finitely generated monoid in ℝ_{≥0}, so only finitely many lie below
     any bound, and b is bounded for each r.
4. **Induction.**
   * Order the pairs (r, b) by r, then by −b.
   * At the leading pair, divide by ε^r(log ε)^b and pass to the limit along the exponential
     points of step 2. This gives f_{r,b}(η*, γ*) = 0 for every (η*, γ*) ∈ Σ.
   * By maximal total reality f_{r,b} ≡ 0, and the next pair becomes the leading one.
   * So every coefficient vanishes, and F = 0 along the parametrisation for all small ε > 0.
     For fixed small ε, (η̃, γ) ↦ (y, s) is a local biholomorphism from A_ε × Γ onto an open
     subset of V. The parameter ε is redundant, since changing it moves η̃ along ℝ(ζ₀ + εa).
   * V is irreducible, so F ∈ I(V). ∎

*Remarks.*
* **No fast or slow phases.** a is real, so ε^{−a} is real and positive, and there are no
  u-coordinates. The phases of Theorems ZI and ZI_K do not occur, and the induction is a
  one-variable one, in the well-ordered exponents.
* **Σ ≠ ∅** needs no Gallinaro theorem here.
  * At an edge orbit O, choose λ with ℓ_ℝ·log|t₀λ^w| = −Re(c/λ_ℓ), where ℓ = λ_ℓℓ_ℝ. This is
    possible since ℓ_ℝ·w ≠ 0. Then put Re η := log|t₀λ^w|, and fix Im η by ℓ·η + c = 0.
  * At a vertex curve the same condition, that Log|Γ| meets {ℓ_ℝ·u = −Re(c/λ_ℓ)}, is Lemma H's
    real-part statement (Corollary VK).

> **Corollary ZC (density for curve fibres).** Assume the hypotheses of Theorem PC_V. Then the
> exponential points of V are Zariski dense in V in each of the following cases:
>   (1) Φ_d has a real factor S of multiplicity 1 with dim Z_ℝ(S) = n − 1 that is not a real
>       multiple of a rational linear form;
>   (2) as (1), but with multiplicity m ≥ 2 and condition (c), provided g_{ξ₀} has a simple root
>       for generic ξ₀ ∈ 𝒰;
>   (3) Φ_d has a factor R of multiplicity 1 with a contact (Corollary E_V′; for instance
>       dim Z_ℝ(R) ≤ n − 2), and the TRI zero at generic contacts is non-degenerate;
>   (4) as (3), but R has multiplicity m ≥ 2 and satisfies (c) (R^{m−j} | Φ_{d−j} for
>       1 ≤ j ≤ m − 1), and g_ζ(w) := Σ_{i=0}^{m} T_i(ζ)w^i, where Φ_{d−m+i} = R^iT_i, has a simple
>       root at generic contacts ζ.
>
> *Revised.* (3) used to be stated in Case II only, and asked that generic contacts satisfy (I).
> That fails at every contact when, for instance, Φ_d = y₁² + y₂² + y₃² (Lemma ZR_E, example).
> Neither restriction is needed.

*Proof.*
* **(1)** The ξ₀ ∈ 𝒰 failing (I) lie on the hyperplanes q^⊥, q ∈ ℚⁿ ∖ 0. Each meets 𝒰 in a
  nowhere dense set, because Z_ℝ(S) ⊆ q^⊥ would force S ∝ q·y.
  * So some ξ₀ in the open dense set where (TR) holds also satisfies (I).
  * Lemma X gives a transverse crossing or a crossing vertex. Σ ≠ ∅ there, by the remark above
    or by Corollary VK(1). Theorem ZI_KK applies.
* **(2)** At a simple root w* of g, the scaled X-equation g(ℓ′·Z) + O(·) = 0 is a smooth
  deformation of the hyperplane {ℓ′·η = w*}. So the proof of ZI_KK runs with A := {ℓ′·η = w*},
  using ℓ′·a = 0.
* **(3)** Generic contacts ζ avoid Z(T), where Φ_d = RT, because the contacts are Zariski dense
  in Z(R). So ζ is a smooth point of C_X with ∂_vΦ_d(ζ) = T(ζ)∂_vR(ζ) ≠ 0, and LV is invertible.
  With the non-degenerate TRI zero (automatic under (TR)(iii)), this is (N_K).
  * If ζ satisfies (I), Theorem ZI_K of `DENSITY_IRRATIONAL.md` §5b applies.
  * If not, Lemma ZR_E below gives (ZR) at generic contacts, and the resonant form of Theorem
    ZI_K (§5b there, "Resonant ζ₀") applies.
* **(4)** Under (c), the computation of step 1 of Theorem K_S (`PRODUCTS_CURVE.md` §2) gives,
  for y = Kζ + Z with |Z| = O(log K),
  K^{−(d−m)}(Φ(y) − x) = g_ζ(∇R(ζ)·Z) + O((log K)^{m+1}/K).
  * Near a simple root w*, this is a smooth deformation of the hyperplane
    A := {η : ∇R(ζ)·η = w*}.
  * The proof of Theorem ZI_K uses L = DΦ_top(ζ) only through A, through w₀ (which needs
    LV ≠ 0), and through the isomorphism η ↦ b(η) on the direction space of A (which needs
    ker L ∩ span V = 0). With L := ∇R(ζ)ᵀ all three hold, since ∂_vR(ζ) ≠ 0.
  * The accumulation step of that proof also produces the exponential points near w*. Lemma
    ZR_E holds with ∇R(ζ) in place of DΦ_top(ζ), with the same proof. ∎

> **Lemma ZR_E (resonant contacts are not aligned) [P].** Let R, v and a contact be as in
> Corollary E_V′. Let M ⊆ Z(R) be a connected manifold of contacts around it (step 2 of Theorem
> E_V), and put θ(ζ) := Im ζ/2π for ζ ∈ M.
>   (1) ζ ↦ θ(ζ) mod ℝv is a local diffeomorphism from M to ℝⁿ/ℝv.
>   (2) There is a saturated lattice Q ⊆ ℤⁿ of rank ρ ≤ 1 such that, outside a meagre subset of
>       M, the q ∈ ℤⁿ with q·θ(ζ) = 0 are exactly those of Q. If ρ = 1, then Q = ℤq with q·v ≠ 0.
>   (3) Let R have multiplicity 1 and ρ = 1. At every ζ ∈ M outside a meagre subset, conditions
>       (i) and (ii) of Proposition ZR′ (`DENSITY_IRRATIONAL.md` §5) hold for the K-adic chart of
>       Theorem E_V at ζ. So (ZR) holds there.

*Proof.*
* **(1)** M and ℝⁿ/ℝv both have real dimension n − 1. A tangent vector w ∈ T_ζM has Re w ∈ ℝv.
  If also Im w ∈ ℝv, then w ∈ ℂv ∩ T_ζZ(R), which is 0 since ∂_vR(ζ) ≠ 0. So the differential is
  injective.
* **(2)** For q ∈ ℤⁿ ∖ {0}, q·θ is real-analytic on the connected manifold M. So it either
  vanishes identically or vanishes on a closed nowhere dense set. Let Q be the set of q for which
  it vanishes identically, and discard the countably many nowhere dense sets of the others.
  * Q is a saturated lattice, and θ(M) ⊆ Q^⊥.
  * By (1), θ(M) has dimension n − 1, with tangent spaces complementary to ℝv. So
    dim Q^⊥ ≥ n − 1, that is, ρ ≤ 1.
  * If ρ = 1, θ(M) is an open piece of the hyperplane q^⊥, so q^⊥ is complementary to ℝv, that
    is, q·v ≠ 0.
* **(3)** The limit problem of the K-adic end chart is V_lim = A × B. Here A = {Lη + c = 0} with
  L = DΦ_top(ζ) = T(ζ)∇R(ζ)ᵀ, and B = {ũ^v·t₀^E : ũ ∈ ℂ^×} is the orbit through the KGER zero t₀,
  as for E_m in `DENSITY_IRRATIONAL.md` §5 with Γ a point.
  * (ii): on B, s̃^q = ũ^{q·v}·(t₀^E)^q is non-constant, since q·v ≠ 0.
  * (i) asks that ∇R(ζ) ∉ ℂq. The set where ∇R(ζ) ∈ ℂq is analytic in M. If it were not
    nowhere dense, it would be all of M. M is Zariski dense in Z(R), so ∇R ∧ q would vanish on
    Z(R), and Z(R) would be a hyperplane parallel to q^⊥: R ∝ q·y. Then q·Re ζ = 0 with
    Re ζ ∈ ℝv ∖ {0} gives q·v = 0, against (2).
  * Proposition ZR′ then gives (ZR). ∎

*Remarks.*
* At a contact that is generic in the sense of (2) and (3), the twist flow of Theorem ZI_K is
  dense in the whole compact torus (ρ = 0) or in the subtorus {τ^q = 1} (ρ = 1). In the second
  case the limit data fill δ^{−1}(K), whose complexification is Zariski dense in V_lim by (ZR).
  δ^{−1}(K) is non-empty, because δ: A × B → (ℂ^×)ⁿ is onto: b maps A onto ℂ^{n−1}, and ũ is
  free.
* **Example.** Let Φ_d = y₁² + y₂² + y₃² (n = 3), and v ∈ ℤ³ primitive. A contact
  ζ = ω₀v + 2πiθ, ω₀ < 0, satisfies R(ζ) = 0, whose imaginary part gives θ·v = 0. So ρ = 1 with
  q = v, and (I) fails at every contact, for every v. Here q·v = |v|² ≠ 0, as (2) predicts.
* For products, the end charts of Theorem E_m are covered by Theorem Z_m, which needs no
  irrationality condition either.
* *For e ≥ 2 (`SURFACE_FIBRES.md` §2, Lemma ZR_V).* The same holds at the end charts of every
  fibre dimension, unless the component of C_X lies in a rational hyperplane. That exception
  cannot occur for e = 1, but it can for e ≥ 2. For e = 2 it is Proposition Z_q
  (`SURFACE_FIBRES.md` §2b).

**What is not covered.**
* **Rational S = q·y.** Every ξ₀ ∈ q^⊥ is resonant, since q·ξ₀ = 0. The twist e^{−2πiξ₀/ε}
  then stays in {τ^q = 1}.
  * At an edge orbit O, the accumulation set is therefore {(η, t) ∈ Σ : t^q = e^{−c/λ}}. It has
    finitely many t-values, so it lies in A × (finite set). This is an aligned resonance in the
    sense of Theorem ZR.
  * For products the analogous resonances were handled by one ray of lattice points
    (`DENSITY_CURVE.md`, Lemmas RR and A).
  * Here a ray along a rational ξ₀ ∈ q^⊥ also carries points (Corollary EK), but Lemma A needs
    the s-projection of the ray curve to lie in no coset of a proper subtorus. Asymptotically
    that projection is the curve K ↦ K^a t*, whose monomials with exponent ⊥ a are constant at
    leading order. So the next-order terms decide, and this is not done.
* **E⁺_V points, multiple roots of g, and multiple end-type factors without (c).** These were
  degenerate charts for density here. *Since then (§7i):* Theorem Z_E⁺ and Corollary Z_E⁺′ give
  density at the E⁺-type charts with a simple root of the edge polynomial. Multiple roots of g,
  or of the edge polynomial, remain.
* **No numerical check** is attached to Theorem ZI_KK. Its two ingredients are checked
  separately: accumulation on Σ in `general_kronecker_check.py`, and the K-adic mechanism in
  `curve_fibres_check.py`.

## 7b. Fibres of dimension e ≥ 2: K-adic cell charts

The K-adic mechanism does not depend on e = 1.

**Setting.**
* (CI) holds with fibres of dimension e: V = Z(Φ₁, …, Φ_e, G_{e+1}, …, G_n) (`GENERAL_V.md` §1).
* ξ₀ is a real direction at infinity of X and a smooth point of C_X. Put
  L := (∇Φ_{k,top}(ξ₀))_k (e × n, rank e), c := (Φ_{k,d_k−1}(ξ₀))_k and ζ₀ := 2πiξ₀.
* The K-adic fibre 𝒱_{ζ₀}, the initial forms L_j^{(a)}, the sets Γ_a and condition (TR) are as in
  §1, with 𝒞 an irreducible free component of dimension e.

> **Theorem GKK_e.** Assume (TR)(i) at ζ₀, and let a ∈ ℝⁿ with **La = 0**. Suppose there are
> t₀ ∈ Γ_a(ζ₀), a logarithm L₀ of t₀ and g* ∈ H := closure of Lℤⁿ in ℂ^e, such that:
>   (a) Γ_a is smooth of dimension e at t₀, cut out transversally by the L_j^{(a)}, j > e;
>   (b) L∘dlog: T_{t₀}Γ_a → ℂ^e is an isomorphism (or (b′): t₀ is an isolated zero of the limit
>       system);
>   (c) L·L₀ + c + 2πig* = 0.
>
> Then V has infinitely many exponential points y = 2πip + a·log K + log t, with |p − Kξ₀|
> bounded and log t → L₀.

*Proof.* This is the proof of Theorem GKK, with Theorem GK (`GENERAL_V.md` §2) for e ≥ 2 in place
of its e = 1 case. The X-rows give LZ + c + O((log K)^{max d}/K) with LZ = 2πiLδ + L·log t,
because La = 0. ∎

> **Corollary EK_e (cell chart).** Suppose Γ_a(ζ₀) contains an orbit O = t₀·T_U of the
> e-dimensional subtorus T_U whose cocharacter space is a rational subspace U ⊆ ℝⁿ, with (a)
> along O.
>   (1) If La = 0 and L restricted to U ⊗ ℂ is invertible, then every lattice point p with
>       |p − Kξ₀| ≤ r carries an exponential point, for every r and every large K.
>   (2) If L: ℝⁿ → ℂ^e is onto (complex X in the dense case of `GENERAL_V.md` §3.2) and L
>       restricted to U ⊗ ℂ is invertible, the conclusion of (1) holds without La = 0, for every
>       p with |p − Kξ₀ − b·log K| ≤ r. Here b ∈ ξ₀^⊥ is any solution of L(a + 2πib) = 0; one
>       exists because Lξ₀ = 0 and L is onto.

*Proof.*
* **(1)** On O, L·log t = L·L₀ + Lu with u ∈ U ⊗ ℂ, which takes every value in ℂ^e. So the limit
  system has a non-degenerate zero for every g = Lδ, uniformly for |δ| ≤ r, as in Corollary EK.
* **(2)** Put p = Kξ₀ + b·log K + δ. Then Z = 2πi(b·log K + δ) + a·log K + log t is still
  O(log K), and
  LZ = 2πiLδ + L·log t + L(a + 2πib)·log K = 2πiLδ + L·log t.
  Then argue as in (1). ∎

> **Lemma X_e (crossing, real type).** Let 𝒞 ⊆ (𝕂^×)ⁿ be irreducible of dimension e, and
> G: ℝⁿ → ℝ^e linear and onto. Assume, as in Lemma H_e of `GENERAL_V.md` §5:
>   (i) rec(Trop 𝒞) ∩ ker G = {0};
>   (ii) some maximal cone σ of rec(Trop 𝒞) has span σ ∩ ker G = {0}.
>
> Then ker G ∩ Trop(𝒞) ≠ ∅. If moreover ker G meets no cell of Trop(𝒞) of dimension < e, then
> every point a of ker G ∩ Trop(𝒞) lies in the relative interior of a maximal cell with
> direction space U, U ∩ ker G = 0, and in_a(𝒞) is a finite union of T_U-orbits.

*Proof.*
* **Properness.** Suppose a_m ∈ Trop(𝒞), |a_m| → ∞ and G a_m stays bounded. Then the directions
  a_m/|a_m| accumulate at a point of rec(Trop 𝒞) ∩ S^{n−1} lying in ker G, which contradicts (i).
  So G is proper on Trop(𝒞).
* **Rational G.** Since G is proper on Trop(𝒞), the tropical pushforward G_*[Trop 𝒞] is a
  balanced e-dimensional weighted complex in ℝ^e, hence a constant multiple m·[ℝ^e]. At a
  generic point of ℝ^e, m is a sum of non-negative contributions (weight times lattice index)
  over the preimages.
  * Let P be a cell of Trop(𝒞) whose recession cone is the σ of (ii). Then P ⊇ q + σ for some
    q, so G(P) contains the translate G(q) + G(σ) of a full-dimensional cone. Generic points far
    out in it have preimages.
  * So m > 0 and G(Trop 𝒞) = ℝ^e ∋ 0.
* **Irrational G.** Conditions (i) and (ii) are open, so they hold for rational G_m → G. Take
  a_m ∈ Trop(𝒞) with G_m a_m = 0.
  * If |a_m| → ∞, a limit direction w ∈ rec(Trop 𝒞) would satisfy
    Gw = lim (G − G_m)a_m/|a_m| = 0, contradicting (i).
  * So the a_m are bounded, and a limit point a ∈ Trop(𝒞) has Ga = 0. This is step 2 of Lemma H_e.
* **Transversality.** Let a lie in the relative interior of a maximal cell σ′, and suppose
  U ∩ ker G ≠ 0.
  * Then ker G ∩ σ′ is a convex set of positive dimension through a. It is bounded by (i),
    since rec(σ′) ⊆ rec(Trop 𝒞).
  * So it meets the relative boundary of σ′, a union of cells of dimension < e. This is excluded.
* **The orbits.** in_a(𝒞) is invariant under T_U, because a is in the relative interior of a
  cell with direction space U. It has dimension e = dim T_U, so it is a finite union of
  T_U-orbits. ∎

> **Theorem KC_e (real X).** Let ξ₀ be a smooth real point of C_X with L = ΛG, where
> Λ ∈ GL_e(ℂ) and G is real. Assume (TR) at ζ₀, and (i), (ii) of Lemma X_e for 𝒞_{ζ₀} and ker G.
> If ker G meets no cell of Trop(𝒞_{ζ₀}) of dimension < e, then V has an exponential point over
> every lattice point near Kξ₀.

*Proof.* Lemma X_e gives a point a with Ga = 0, hence La = 0. At a, in_a(𝒞) consists of
T_U-orbits along which (a) holds, by (TR)(iii). L restricted to U ⊗ ℂ is Λ·G|_U ⊗ ℂ, which is
invertible because U ∩ ker G = 0 and dim U = e. Apply Corollary EK_e(1). ∎

> **Corollary GG_K (K-adic Corollary GG) [P, conditional on Gallinaro's Theorem 8.8].** Let
> a ∈ ℝⁿ with La = 0, and let T be an irreducible e-dimensional component of in_a(𝒞_{ζ₀}) along
> which (a) of Theorem GKK_e holds at generic points. If (E) holds for L on T (L∘dlog is an
> isomorphism at some smooth point of T), and (F) holds (no rational vector in the ℂ-row space
> of L), or more generally w* ∉ B of Proposition BR, then V has infinitely many exponential
> points.

*Proof.* Theorem BG of `BOUNDARY_EAC.md`, with Z ⊇ (the locus where (a) or (b) fails), gives
t₀ ∈ T satisfying (a), (b) and (c) of Theorem GKK_e. Apply Theorem GKK_e. ∎

* For real X, Lemma X_e supplies the points a. At a transverse cell (E) holds automatically, and
  (F) is not needed (Corollary EK_e).
* At a non-transverse crossing point, including a = 0, where in_0(𝒞) = T₁(ξ₀) and this is
  Corollary GG itself, Corollary GG_K applies whenever (E) holds on a component.
* So for real X, existence at a smooth real direction can fail only in two ways:
  * (E) fails on every component of in_a(𝒞) at every crossing point a, so all the K-adic limit
    problems are non-rotund;
  * (F) fails and the coincidence values lie in the exceptional sets.

*Remarks.*
* **Where the hypothesis fails.**
  * ker G always contains 0. So if 0 ∈ Trop(𝒞), that is, if T₁(ξ₀) ≠ ∅, the cells through 0 are
    always met. That is the situation of Theorem GK at a = 0, settled by `BOUNDARY_EAC.md`
    (Corollary GG) under (E) and (F), or up to one coincidence.
  * A cell τ ∌ 0 of dimension ≤ e − 1 spans a cone ℝ₊τ of dimension ≤ e. An (n − e)-plane meeting
    it non-trivially satisfies a condition of codimension ≥ 1 in the Grassmannian. Here
    ker G(ξ₀) = T_{ξ₀}C_X(ℝ) moves with the Gauss map of C_X(ℝ), so this is a special position
    of ξ₀, unless the Gauss map is degenerate.
* **What this adds to the existing theory.** Item (5) of A7 is "real directions where V has no
  e-dimensional boundary". When T₁(ξ₀) is empty or has the wrong dimension, Theorem GK and
  Corollary GG have nothing to work with. Theorem KC_e gives points there, with no Kronecker or
  coincidence condition. The same holds at transverse crossings away from 0 when T₁(ξ₀) exists
  but its coincidence fails.
* **Products.** For X × W, Trop(𝒞) = Trop(W) is a fan, so every cell contains 0 in its closure.
  In the real case only the vertex 0 is met (generically), and Theorem KC_e gives nothing new.
  Corollary EK_e(2) for products recovers points of the kind of Theorem E near the real
  direction.
* **Status.** [P]. Lemma X_e uses the tropical pushforward of balanced complexes under proper
  rational linear maps, and the approximation step of Lemma H_e. Theorem GKK_e and Corollary
  EK_e are the e = 1 proofs with matrices.

## 7c. The residual case (R): zero charts

In (R) the coincidence value e^{w*} is constant, and at every crossing vertex it is reached only
along edges inside q^⊥. The relevant object is the function f := s^q/e^{w*} − 1 on the K-adic
curve 𝒞 over 𝕂, not on its initial degenerations.
* For a product, 𝒞 = W is defined over ℂ, and in (R) f has no zeros on W at all.
* For a non-product, f can vanish at points z ∈ 𝒞(𝕂) whose reductions lie on orbits or
  components where s^q is constant at leading order. Then Theorem GKK's limit system is
  degenerate there (condition (b) fails), but the zero itself gives a chart.

> **Theorem KZ (K-adic zero chart).** Let S = q·y, with m = 1, or with (c) and w* a simple root of
> g, and suppose w* is constant on q^⊥. Let ξ₀ ∈ q^⊥ satisfy (TR) at ζ₀ = 2πiξ₀. Suppose f has a
> zero z ∈ 𝒞(𝕂) of order k ≥ 1 at the K-adic position a_z ∈ Trop(𝒞) ∩ q^⊥, reducing to
> t_z ∈ in_{a_z}(𝒞). Let λ be a local coordinate on 𝒞 at z whose reduction is a local coordinate
> of in_{a_z}(𝒞) at t_z, and write f = c_k(λ − λ_z)^k(1 + O(λ − λ_z)). Suppose that
>
>   ν(z) := val(c_k) < 1,
>
> and that the zero is **K-adically simple**: |f| ≤ C·K^{−ν(z)} on the disc |λ − λ_z| ≤ 1.
> Then every p ∈ ℤⁿ with |p − Kξ₀| ≤ r and K large carries an exponential point
> y = 2πip + a_z·log K + log t, with t → t_z.

*Proof.* After a unimodular change of coordinates, q = e₁ and ξ₀ = (0, ξ₀′).
1. **The X-equation fixes y₁.**
   * For m = 1, write Φ_{d−1} + w*T = y₁R, which is possible because w* is constant. Then
     Φ = (y₁ − w*)T̃ + Ψ, with T̃ := T + R and Ψ := w*R + Φ_{≤d−2}, so deg Ψ ≤ d − 2.
   * For y = 2πiKξ₀ + Z with |Z| = O(log K), T̃(y) = (2πiK)^{d−1}(T(ξ₀) + o(1)) ≠ 0. So
     Φ(y) = x iff y₁ = w* + σ_X(y), with σ_X := (x − Ψ)/T̃ = O((log K)^{d}/K).
   * Under (c) with a simple root w*, the implicit function theorem gives the same form, since
     ∂_{y₁}Φ = (2πiK)^{d−m}(g′(w*) + o(1)).
2. **The fibre near z.**
   * By (TR)(iii), the K-adic initial system at a_z is transversal at t_z. So for y as above,
     the fibre V_y near the K-adic position of z is a graph t = t(y, λ) over λ.
   * Its y-dependence enters only through the coefficients
     c_{j,α}(y) = K^D(c⁰_{j,α}(ζ₀) + O((1 + |Z|)/K)), so ∂_y log t = O(1/K).
   * Put f_y(λ) := t(y, λ)^q/e^{w*} − 1. Here s^q = t^q, since q·a_z = 0. Then
     |f_y − f| = O((log K)^C/K) near λ_z.
3. **The zero persists, and the target value is reached.** Put ν := ν(z).
   * *k = 1.* Put ρ := K^{(ν−1)/2}. On |λ − λ_z| = ρ the linear term has size
     ≍ K^{−ν}ρ = K^{−(1+ν)/2}.
     * The perturbations |f_y − f| and |e^σ − 1|, for |σ| ≤ (log K)^C/K, are O((log K)^C/K).
     * By K-adic simplicity and Cauchy's estimate, the quadratic remainder is
       O(K^{−ν}ρ²) = O(K^{−1}).
     * Both are smaller, since (1 + ν)/2 < 1. So Rouché gives a unique solution λ(y, σ) of
       f_y(λ) = e^{σ} − 1 in that disc, with |λ(y, σ) − λ_z| = O(K^{ν−1}(log K)^C) and
       ∂_yλ = O(K^{ν−1}).
   * *k ≥ 2.* Put λ = λ_z + K^{(ν−1)/k}μ. Then K(f_y − e^σ + 1) = c̃_kμ^k − R + o(1), uniformly
     for |μ| ≤ M, with c̃_k := K^{ν}c_k of size ≍ 1 and
     R := K(e^σ − 1 − (f_y − f)(λ_z)) = O((log K)^C).
     * The remainder O(K^{−ν}|λ − λ_z|^{k+1}) is o(1/K) on this disc, because |λ − λ_z| → 0.
     * In step 4 use the joint map (μ, y′) ↦ (c̃_kμ^k − R + o(1), y′ − Θ′(y)) instead of a
       contraction in y′ alone. Its leading part has local degree k > 0 at each root of
       c̃_kμ^k = R, a multiple root when R = 0. So multivariable Rouché gives a solution, with
       |λ − λ_z| = O(K^{(ν−1)/k}(log K)^C) and the same estimates for y′.
4. **Fixed point.**
   * Put Θ(y) := (w* + σ_X(y), 2πip′ + a_z′·log K + log t′(y, λ(y, σ_X(y)))), with the branch of
     log t′ near log t_z′ and the branch of log s₁ absorbing p₁.
   * A fixed point of Θ is an exponential point: s₁ = e^{w*}(1 + f_y) = e^{w*}e^{σ_X} = e^{y₁},
     s′ = e^{y′}, and Φ(y) = x by step 1.
   * On a ball of fixed radius around (w*, 2πip′ + a_z′·log K + log t_z′), Θ is Lipschitz with
     constant O(K^{ν−1}(log K)^C) and moves the centre by o(1). So for large K it is a
     contraction of the ball, and Banach's theorem gives the point. ∎

*Remarks.*
* **ν(z) = 0 and k = 1** is the case where t_z lies on a component of a crossing vertex on which
  s^q is non-constant and the zero is simple, so this is Corollary VK(2). Theorem KZ extends it to
  zeros at non-transverse positions, as long as f does not vary more slowly than 1/K there.
* **Where the zeros are.** The zeros of f on the completion of 𝒞 number deg(s^q|𝒞). They avoid
  the interior of 𝒞 exactly when e^{w*} is an omitted value of s^q on 𝒞 over 𝕂, that is, when
  every solution of s^q = e^{w*} is a puncture. For products in (R) that is always the case.
  * Along an edge E ⊆ q^⊥ that leaves a crossing vertex, val(f) is concave and starts with a
    positive slope. It acquires zeros at a kink: where E meets another crossing vertex, or, for
    an unbounded E, where the value of s^q at the puncture of 𝒞 differs from e^{w*} at some order
    K^{−ν₁}.
  * The kink value is ν(z), so Theorem KZ applies when it is < 1.
* **Superseded by §7h.** Theorem KZ′ drops K-adic simplicity and the condition on ν: every zero
  at a kink of value < 1 gives points over every lattice point.
  * *Corrected:* an earlier version of this remark said that K-adic simplicity holds
    automatically at a zero sitting at a kink. That is true only when the reduction of f has a
    simple zero there. Example H of §8 is a counterexample: a double zero of the reduction splits
    into two zeros with ν = 1.
  * Where val f = 1 is reached inside an edge, the points come from *skeleton charts*. There the
    y-dependence of the fibre enters as a coupling term. This is Theorem LS_V (§7d), with its
    cancellation cases in §7h.
* **Status.** [P]. The proof is a contraction argument (k = 1) or a degree argument (k ≥ 2), with
  the estimates stated. Example D of §8 checks the case k = 1 numerically, including the K^{ν−1}
  rate.

## 7d. The residual case (R): skeleton charts (Theorem LS_V)

This is the K-adic version of Theorem LS⁺. The one new feature is a coupling term: the
y-dependence of the fibre, which enters at the same order 1/K as the X-equation.

**Setting.**
* We are in (R): q = e₁ after a unimodular change of coordinates, ξ₀ = (0, ξ₀′), and w* is
  constant. Either m = 1, or (c) holds and w* is a simple root of g. Assume (TR) at ζ₀.
* E ⊆ q^⊥ is an edge of Trop(𝒞) with primitive direction w (w₁ = 0), leaving a crossing vertex
  a₀. Its orbit has t^q ≡ e^{w*}.
* Write points of the fibre near E as s = K^{a₀}t₀Λ^w(1 + …), with Λ the orbit coordinate.
  Put f_y(Λ) := s^q/e^{w*} − 1 on the fibre over y, and f := f_{Kζ₀} on 𝒞.

**Hypotheses.**
* **(S1) One monomial at the balance.** Along E, f(Λ) = c_E K^{μ₀}Λ^{−k}(1 + o(1)), with
  c_E ≠ 0 and k ≥ 1, on a neighbourhood of the position a* := a₀ + κ*w, where
  κ* := (1 + μ₀)/k. Here a* lies inside E, so val f = 1 at a* and no kink comes first.
* **(S2) The coupling.** For y = Kζ₀ + Z with |Z| = O(log K), near a* we have
  K(f_y − f)(Λ) = 𝔩(Z) + o(1), where
  𝔩(Z) := Σ_{j,α} φ_{j,α}·(∇c⁰_{j,α}(ζ₀)·Z + c¹_{j,α}(ζ₀))/c⁰_{j,α}(ζ₀).
  * Here φ_{j,α} is the sensitivity of the limiting value of s^q/e^{w*} along E (towards the far
    end) to the relative change of the coefficient c_{j,α}, and c¹ is the next homogeneous part
    of c_{j,α}.
  * The part of ∂f/∂log c that is proportional to f contributes only O((log K)^C/K²), since
    f = O(1/K) at the balance.
* Let 𝔩 = 𝔩_lin + 𝔩₀ be the linear and constant parts. Put A := 𝔩_lin(a*), and
  S₁ := lim Kσ_X along the chart, a constant (for m = 1, S₁ = −Ψ_{d−2}(ζ₀)/T(ζ₀), with −x
  included when d = 2).

> **Theorem LS_V.** In this setting, suppose either
>   (i) A ≠ 0 (coupled case), or
>   (ii) 𝔩_lin = 0 and S₁ ≠ 𝔩₀ (uncoupled case; for example when the limiting value of s^q along
>        E is e^{w*} for every coefficient vector, as for products).
>
> Then every p ∈ ℤⁿ with |p − Kξ₀| ≤ r and K large carries an exponential point (p₁ = q·p is
> absorbed by the branch), with s = K^{a₀}t₀Λ^w(1 + o(1)) and
> * Λ ≍ K^{κ*}(log K)^{−1/k} in case (i), with c_E(Λ(log K)^{1/k}/K^{κ*})^{−k} → −A;
> * Λ ≍ K^{κ*} in case (ii), with c_E(Λ/K^{κ*})^{−k} → S₁ − 𝔩₀.

*Proof.*
1. **One scalar equation.** As in step 1 of Theorem KZ, Φ(y) = x iff y₁ = w* + σ_X(y). The
   exponential condition for the first coordinate is y₁ = w* + log(1 + f_y(Λ)), with the branch
   absorbing p₁. So the system reduces to f_y(Λ) = e^{σ_X(y)} − 1, where y′ = 2πip′ + log s′_y(Λ)
   is determined by Λ through a contraction, since ∂_y log s′ = O(1/K).
2. **Balance.**
   * Multiply by K and put Λ = K^{κ*}Λ̂. Then Z′ = 2πiδ′ + a*′·log K + log t₀′ + w′·log Λ̂ + o(1),
     and the equation reads
     c_E Λ̂^{−k} + A·log K + 𝔩(2πiδ′ + log t₀ + w·log Λ̂) − S₁ + o(1) = 0.
   * In case (i), put Λ̂ = (log K)^{−1/k}Λ̃. The equation becomes c_E Λ̃^{−k} + A + o(1) = 0: the
     O(1) and log Λ̂ = O(log log K) terms are o(log K). It has the k simple roots
     Λ̃₀ = (−c_E/A)^{1/k}.
   * In case (ii) the equation is c_E Λ̂^{−k} = S₁ − 𝔩₀ + o(1), again with k simple roots.
3. **Errors and Rouché.** All of the following are o(1), uniformly on a small circle around the
   root:
   * the other monomials of f along E, by (S1);
   * the O((log K)^C/K) remainders of Kσ_X and of the coupling;
   * the deviation of the fibre from the orbit, O(K^{−η});
   * the log log K/log K corrections in case (i).

   Rouché in Λ̃ or Λ̂, together with the contraction for y′, gives the exponential point. This is
   steps 5–7 of Theorem LS_S (`PRODUCTS_CURVE.md` §3), with the coupling added to the
   right-hand side. ∎

*Remarks.*
* **Where this leaves (R).** At a crossing vertex a₀ of (R), s^q omits e^{w*} on the
  non-constant components. So e^{w*} is reached at a puncture along an edge E ⊆ q^⊥, and val f
  increases from 0 along E with slope k ≥ 1. Either val f reaches 1 before the first kink, and
  Theorem LS_V applies under (i) or (ii), or the first kink has value < 1. At a kink f has a
  zero, and Theorem KZ applies if that zero is simple and K-adically simple.
* **What remains of (R).** §7h settles the three gaps left here.
  * Zeros at kinks with value < 1 that are not K-adically simple: Theorem KZ′.
  * The cancellation cases of LS_V: Theorem LS_V′. The case A = 0, B ≠ 0 gives an
    exponential-linear balance (Lemma EL); A = B = 0 with C(δ′) ≠ 0 gives k roots.
  * Kinks at value exactly 1: Lemma KC_q.
  * What is left after Theorem R is the higher-order cancellation (E1) and the omitted-value
    coincidence (E2).
* **Status.** [P]. The proof is a transcription of LS⁺/LS_S with the coupling term; its new
  ingredient, the form of 𝔩, is checked numerically in Example E of §8.

## 7e. Density along rays, and density for e ≥ 2

**Theorem ZI_KK for e ≥ 2.** The proof of Theorem ZI_KK (§7a) uses e = 1 nowhere: A becomes
{Lη + c = 0}, of dimension n − e, and Γ becomes an e-dimensional orbit or vertex variety.
(b) of Theorem GKK_e again says that Ψ₀ = e^{η}t^{−1} is a local biholomorphism on A × Γ°. So
**at irrational directions (I), the cell charts of §7b give Zariski-dense exponential points**,
whenever Σ ≠ ∅. At a transverse cell, Σ ≠ ∅ holds by the argument of the remark in §7a, with
L|_{U⊗ℂ} invertible.

**Rays at rational directions.** Suppose ξ₀ is rational, so ξ₀ ∥ r with r ∈ ℤⁿ primitive. Take a
chart from Corollary EK, Theorem KZ or Theorem LS_V that puts a point over every lattice point of
a cylinder around ℝ₊ξ₀, and a ray p₀ + 𝔪r (𝔪 ∈ ℕ) in that cylinder.
* Each of these proofs solves for t with p := p₀ + 𝔪r and y := 2πip + a·log K + log t, by the
  inverse function theorem, Rouché's theorem or a contraction.
* None of these steps uses integrality of 𝔪. So for complex 𝔪 in a sector around ℝ₊, they give
  an analytic branch 𝒟 = {(y(𝔪), s(𝔪))} ⊆ V, the **K-adic ray curve**.
* On 𝒟, y − log s ∈ 2πi(p₀ + ℂr). At integer 𝔪, (y(𝔪), s(𝔪)) is an exponential point.

> **Lemma RR_K (ray lemma, K-adic).** If G ∈ ℂ[y, s^{±1}] vanishes at the exponential points
> y(𝔪) for infinitely many integers 𝔪, then G vanishes on 𝒟.

*Proof.*
* For real 𝔪 → ∞, the real and imaginary parts of 𝔪 ↦ G(y(𝔪), s(𝔪)) are definable in the
  o-minimal structure ℝ_{an,exp} (van den Dries–Macintyre–Marker, *Ann. Math.* 140 (1994)).
  * K is an affine function of 𝔪, and s(𝔪) = K^a t(𝔪).
  * t(𝔪) is the unique solution, in a small ball, of equations built from polynomials, exp, log
    and restricted analytic functions. Its graph is therefore a definable set, and so it is a
    definable function.
  * This covers the second-level scales (log K)^{−1/k} and log log K of Theorem LS_V too.
* A definable function of one variable with infinitely many zeros tending to infinity vanishes
  on a half-line, since its zero set is a finite union of points and intervals.
* G∘𝒟 is analytic in 𝔪 on the sector, so it vanishes identically. ∎

This is simpler than Lemma RR of `DENSITY_CURVE.md`. There the points tend to a puncture of a
fixed curve, and a resultant in log u was needed. When only powers of K, 1/K and log K/K occur
(Corollary EK and Theorem KZ), the same conclusion follows by hand: the branch has an absolutely
convergent expansion Σ C_{ρ,b}𝔪^ρ(log 𝔪)^b, whose leading term would dominate.

> **Lemma A_K.** Suppose **(ND)**: no monomial s^μ with 0 ≠ μ ∈ r^⊥ ∩ ℤⁿ is constant on 𝒟. Then
> 𝒟 is Zariski dense in V.

*Proof.* This is the proof of Lemma A of `DENSITY_CURVE.md`.
* Fix k with r_k ≠ 0. On 𝒟, f_j := r_k y_j − r_j y_k (j ≠ k) equals r_k log s_j − r_j log s_k
  plus a constant. So e^{f_j} is a constant times the monomial s_j^{r_k}s_k^{−r_j}.
* By (ND), the f_j are ℚ-linearly independent modulo constants. Ax's theorem gives
  tr.deg ℂ(f_j, e^{f_j}) ≥ n.
* So the Zariski closure of 𝒟 has dimension ≥ n = dim V, and V is irreducible. ∎

> **Corollary RD_K.** If some ray of a chart of Corollary EK, Theorem KZ or Theorem LS_V at a
> rational direction satisfies (ND), the exponential points of V are Zariski dense.

*When (ND) holds.*
* On 𝒟, s^μ = K^{⟨a,μ⟩}t(𝔪)^μ. For μ ∈ r^⊥ with ⟨a, μ⟩ ≠ 0 the monomial is non-constant,
  since K varies.
* For μ ∈ r^⊥ ∩ a^⊥ ∩ ℤⁿ, (ND) asks that log t(𝔪) moves along 𝒟 in a direction not orthogonal
  to μ. The motion is given by the first corrections: O(K^{−η}) from the non-initial terms,
  O(log K/K) from the y-dependence of the fibre, and the X-equation's 1/K term.
* For example, at a rational factor S = q·y one has q ∈ r^⊥ ∩ a^⊥, and
  s^q = e^{w*}e^{σ_X}(1 + …) with σ_X ≍ S₁/K. So s^q is non-constant as soon as S₁ ≠ 0.
* As stated, (ND) is a condition on every ray and every μ. §7i (Theorem ND) derives it, on a
  Zariski-dense set of rays and for free V, from two conditions: the genericity condition (OP3)
  and the single non-vanishing (Q) (S₁ ≠ 0 suffices).
* The products' Lemma A needed only freeness of W, because there s(𝔪) runs along W itself.

**What this gives.** Together with Corollary ZC, density holds for curve fibres in the following
cases:
* every chart at an irrational direction;
* at rational directions, every chart whose rays satisfy (ND), which covers the rational linear
  factors S = q·y.

A ray that fails (ND) lies in a proper weakly special subvariety {μ·y = c, s^μ = e^c}, since
μ·y = 2πiμ·p₀ + log s^μ on 𝒟 when μ·r = 0. This is an aligned resonance in the sense of
Theorem ZR. A rational direction is degenerate for density only if all its rays fail (ND).

## 7f. Removing the schön condition: Rouché charts and admissible systems

Condition (TR)(iii) is about the given equations G_j, and it fails in simple examples. In
Example F of §8 an initial degeneration is a double orbit. There no choice of generators makes it
transversal: along a double orbit the differentials of the elements of the initial ideal span
only an (n − 2)-dimensional space. Two observations remove the condition.
* The charts need only **isolated** zeros of their limit systems. Rouché's theorem then replaces
  the inverse function theorem, and zeros count with multiplicity. For this the initial forms
  only have to cut out the initial degenerations as a complete intersection.
* The fibre equations may be replaced by any **admissible system**: a combination of G and
  Φ − x whose transition matrix is invertible at the chart. This repairs a bad choice of
  generators, and coefficients that vanish identically on a component of C_X.

**Admissible systems.**
* An admissible system at ζ₀ is F = AG + B·(Φ − x), with A ∈ M_{n−1}(ℂ[y, s^{±1}]),
  B ∈ ℂ[y, s^{±1}]^{n−1}, and det A = κs^βh(y), where κ ∈ ℂ^×, β ∈ ℤⁿ and h⁰(ζ₀) ≠ 0 (h⁰ is
  the top-degree form of h). G itself is admissible.
* Every F_j vanishes on V. Conversely, where Φ(y) = x and h(y) ≠ 0, F = 0 implies G = 0.
* The charts work in the region y = Kζ₀ + O(log K), where h(y) = K^{deg h}(h⁰(ζ₀) + o(1)) ≠ 0. So
  every solution of (Φ − x, F) that they produce lies on V.
* The K-adic fibre 𝒱^F_{ζ₀}, the initial forms L_j^{F,(a)}, the sets Γ^F_a(ζ₀) and the
  initial degenerations are defined from F as in §1. Below they are written without the F.

> **(TR°) at ζ₀, for an admissible F.**
> (i) The top-degree forms of the non-zero coefficients of the F_j (as polynomials in y) do not
> vanish at ζ₀.
> (ii°) 𝒱^F_{ζ₀} has an irreducible component 𝒞 of dimension 1. Let U = U(𝒞) ⊆ ℤⁿ be the
> smallest saturated sublattice such that 𝒞 lies in a coset of the subtorus T_U.
> (iii°) For every a ∈ Trop(𝒞), Γ_a(ζ₀) has dimension 1 at every point of in_a(𝒞).

* (TR) for G is (TR°) for F = G with U = ℤⁿ. Condition (iii) implies (iii°): where n − 1
  differentials are independent, Γ_a is a smooth curve.
* Every irreducible component of Γ_a has dimension ≥ 1, since Γ_a is cut out by n − 1 equations
  in n variables. So (iii°) says that the L_j^{(a)} form a complete intersection along in_a(𝒞).
  Then every irreducible component of in_a(𝒞) is a component of Γ_a.
* (iii°) allows non-reduced initial degenerations (multiple orbits, as in Example F), singular
  vertex curves (nodes, cusps, tangencies), and components of in_a(𝒞) that meet each other or
  other components of Γ_a.
* For a component Γ of Γ_a write m_Γ for its multiplicity in the scheme Γ_a: the length of the
  local ring at its generic point. (iii) at one point of Γ forces m_Γ = 1.
* Call a component C of Γ_a **flat** if ℓ·dlog t vanishes identically on C, so that ℓ·log t is
  locally constant on C.

> **Lemma X^U (crossing for non-free curves).** Let 𝒞 ⊆ (𝕂^×)ⁿ be an irreducible curve with
> lattice U as in (ii°), and let r ∈ ℝⁿ be non-zero on U_ℝ. Then the conclusions of Lemma X hold.

*Proof.* Write 𝒞 = t₁𝒞′ with t₁ ∈ (𝕂^×)ⁿ and 𝒞′ ⊆ T_U. By minimality of U, 𝒞′ is free in
T_U ≅ (𝕂^×)^{rk U}. So Trop(𝒞) = b + Trop(𝒞′) with b := −val(t₁), and by (F4) in T_U the
unbounded directions of Trop(𝒞′) ⊆ U_ℝ span U_ℝ and sum to 0 with multiplicities. Hence r takes
both signs on them, and φ(a) = r·a is unbounded above and below on Trop(𝒞). The rest of the
proof of Lemma X does not use freeness. ∎

* For a free 𝒞, U = ℤⁿ and this is Lemma X.
* U is locally constant at generic ξ₀. If r = ℓ_ℝ ∝ ∇S(ξ₀) vanishes on U for all ξ₀ in an open
  set 𝒰 of Z_ℝ(S), then ∂_uS vanishes on Z(S), so ∂_uS ≡ 0 for all u ∈ U: S is invariant under
  translation by U_ℂ.
* The same holds for the choice of v in Theorem E_V and in Proposition E⁺_V. The unbounded
  directions of Trop(𝒞) span U_ℝ, so one of them has ∂_vR ≢ 0 unless R is U_ℂ-invariant.
* Call this case **(NF)**: the relevant factor of Φ_d is invariant under U_ℂ. Then r·a is
  constant on Trop(𝒞). If the constant is non-zero there is no K-adic chart at these directions.
  For example s₁ = y₂ with S = y₁ gives Trop(𝒞) ⊆ {a₁ = 1}. There Re y₁ = log|y₂| ≈ log K, so
  S(y)T(y) ≫ K^{d−1} ≍ Φ_{d−1}(y), the X-equation cannot hold, and V has no exponential points
  tending to infinity in a generic real direction of Z(S).

> **Lemma IS (isolated zeros).** Assume (iii°) at a. Let t₀ ∈ in_a(𝒞), κ := ℓ·L₀ for a logarithm
> L₀ of t₀, and N(t) := (ℓ·log t − κ, L^{(a)}(ζ₀, t)) near t₀, with the branch of log near L₀.
>   (1) t₀ is an isolated zero of N iff no flat component of Γ_a passes through t₀.
>   (2) Suppose t₀ is a smooth point of Γ_red for a component Γ, lies on no other component of
>       Γ_a, and d(ℓ·log t) does not vanish on T_{t₀}Γ_red. Then the local degree of N at t₀ is m_Γ.

*Proof.*
* **(1)** Near t₀ the zeros of N are the points of Γ_a with ℓ·log t = κ, and Γ_a is a curve
  there by (iii°). On an irreducible curve germ, a holomorphic function is either constant or has
  an isolated zero.
* **(2)** The local degree of a holomorphic germ with an isolated zero is dim_ℂ O_{ℂⁿ,t₀}/(N). Here
  this is length(A/fA), with A := O_{ℂⁿ,t₀}/(L_j^{(a)}) and f := ℓ·log t − κ.
  * A is a 1-dimensional complete intersection, hence Cohen–Macaulay. So length(A/fA) is the
    multiplicity e(f; A).
  * By the associativity formula, e(f; A) = Σ_𝔭 length(A_𝔭)·e(f; A/𝔭) over the minimal primes 𝔭.
  * Here there is one minimal prime, the germ of Γ_red. Its term is m_Γ·1, since f restricts to a
    coordinate on the smooth germ. ∎

For e ≥ 2 the same holds with ℓ·log t replaced by L·log t ∈ ℂ^e. In (1), t₀ must be an isolated
point of the fibre of L·log t on every component of Γ_a through t₀. In (2), L∘dlog must be an
isomorphism on T_{t₀}Γ_red.

> **Theorem TR° (Rouché charts) [P].** Let F be admissible, and assume (TR°) for F wherever a
> statement of §§2–7e assumes (TR) (or (TR)(i)). Take 𝒞, Trop(𝒞), in_a(𝒞) and Γ_a from F.
> Then the following hold.
>   (1) **Theorem GKK** holds with (a) and (b) replaced by (b′) alone.
>   (2) **Corollary EK.** Let O ⊆ in_a(𝒞) be a w-orbit with ℓ·w ≠ 0, and put
>       t(g) := t₀λ(g)^w, with log λ(g) = −(ℓ·L₀ + c + 2πig)/(ℓ·w). Let E_O ⊆ O be the finite
>       set of points of O on flat components of Γ_a. For every r, ε > 0 there is K₁ such that
>       every lattice point p with K ≥ K₁, |δ| ≤ r and dist(t(ℓ·δ), E_O) ≥ ε carries an
>       exponential point y = 2πip + a·log K + log t(ℓ·δ) + o(1).
>       * If t(ℓ·δ) lies on no other component of Γ_a, there are m_O such points near
>         K^a t(ℓ·δ), counted with multiplicity.
>       * If E_O = ∅, the condition on t(ℓ·δ) is void, and every lattice point with |δ| ≤ r
>         carries a point.
>   (3) **Corollary VK.** Let Γ be a component of in_a(𝒞) with a puncture of direction w,
>       ℓ·w ≠ 0. Part (1) of VK holds with (a)–(c) replaced by (b′) and (c). In part (2), (b′)
>       and (c) hold at every t₀ ∈ Γ with s^q(t₀) = e^{−c/μ} that lies on no flat component
>       of Γ_a.
>   (4) **Theorems KC, K_SV, E_V, Proposition E⁺_V, Lemma K_V and Theorem PC_V** hold with these
>       changes.
>       * Freeness is replaced by: ℓ_ℝ, resp. ℓ′, is non-zero on U (KC, K_SV), and the factor R,
>         resp. S, is not U_ℂ-invariant (E_V, E⁺_V).
>       * The transverse case gives the lattice points of (2).
>       * (R) is replaced by (R°): in its second bullet, s^q may also take the value e^{w*} at
>         points of flat components of Γ_a.
>       * Theorem PC_V excludes (NF) as well as (R°).
>   (5) **e ≥ 2.** Replace (iii°) by: Γ_a(ζ₀) has dimension e at every point of in_a(𝒞).
>       * Theorem GKK_e holds under (b′).
>       * Corollary EK_e and Theorem KC_e hold for the lattice points with dist(t(Lδ), E_O) ≥ ε,
>         where E_O := O ∩ (the other components of Γ_a) is a proper closed subset of O, and
>         t(g) ∈ O is the zero of L·log t + c + 2πig.
>       * Corollary GG_K holds for every e-dimensional component T of in_a(𝒞), with (a) dropped.
>   (6) **Density.**
>       * Theorem ZI_KK and Corollary ZC (1)–(2) hold if the component Γ used has m_Γ = 1.
>       * ZC (3) needs the zero given by TRI to be non-degenerate.
>       * Lemmas RR_K and A_K and Corollary RD_K hold for the charts of (2), applied to an
>         irreducible component of the K-adic ray curve.
>   (7) **Theorems KZ and LS_V** hold under (TR°) together with (TR)(iii) at their chart: at
>       (a_z, t_z) for KZ, and along E near a* for LS_V.

*Proof.*
* **Rouché with isolated zeros.** Let t₀ be an isolated zero of N(·; g₀). Choose ρ > 0 such that
  B̄ := B̄(t₀, ρ) contains no other zero, and put m := min_{∂B}|N(·; g₀)| > 0.
  * Let |g − g₀| < m/(4π), and let N′ be holomorphic with sup_{B̄}|N′ − N(·; g)| < m/4.
  * Then |N′ − N(·; g₀)| < m on ∂B, so by Rouché's theorem in n variables N′ has as many zeros in
    B, counted with multiplicity, as N(·; g₀). That is its local degree, which is ≥ 1.
* **(1)** In the proof of Theorem GKK, (a) and (b) are used only in step 2, to make the Jacobian
  invertible. In step 4 apply the previous point with g₀ = g*, g = ℓ·δ and N′ = N_K. Step 3
  is unchanged. The solutions lie on V by admissibility.
* **(2)**
  * Let t(g) ∉ E_O. On O, ℓ·log t = ℓ·L₀ + (ℓ·w)log λ is non-constant, and the other components
    through t(g) are not flat. So Lemma IS(1) makes t(g) an isolated zero of N(·; g).
  * The set of g = ℓ·δ with |δ| ≤ r and dist(t(g), E_O) ≥ ε is compact. Finitely many of the
    Rouché balls above cover it, and give a common K₁.
  * The count is Lemma IS(2), since d(ℓ·log t) restricts to (ℓ·w)dλ/λ ≠ 0 on O.
  * E_O is finite, because O meets each of the finitely many other components of Γ_a in a
    finite set.
* **(3)**
  * In VK(1), replace "non-critical" by "not a lift of one of the finitely many points of Γ that
    lie on another component of Γ_a". Their h-values form a countable set, so an admissible
    point avoiding them exists. At such a point Γ_a = Γ near t₀, and h is non-constant on Γ. So
    (b′) holds by Lemma IS(1).
  * VK(2) is Lemma IS(1) directly, since s^q is non-constant on Γ and so Γ is not flat.
* **(4)**
  * These proofs use freeness only through Lemma X and through the choice of an unbounded edge
    with ∂_vR ≢ 0. Both are covered by Lemma X^U and the remark after it.
  * They use (TR)(iii) only through Corollaries EK and VK, and through zeros of K-adic initial
    systems along unbounded edges: TRI in Theorem E_V, and the zero τ̂₀ in Proposition E⁺_V.
  * At a point a far out on an unbounded edge, write s = u^vτ^E. Then L_j^{(a)} is a monomial in
    u times the initial form in τ used by KGER, so Γ_a = ℂ^×_u × {τ : L^{(v)}(ζ, τ) = 0}. Hence
    (iii°) there says that the KGER system has isolated zeros. That is TRI, which is all that
    Theorem E_V uses.
  * In E⁺_V, the joint limit system (E_ξ̂(σ), L̂(ζ̂, τ̂)) is block diagonal with an isolated
    zero, and its local degree is the product of the two local degrees. So the Rouché step
    applies.
  * Uniformity in ξ̂ over a compact subset of 𝒪 follows from the stability of the local degree
    and compactness, as in (2).
  * Lemma K_V and Theorem PC_V use (TR) only through these statements. The change in (R) is the
    exception in (3).
* **(5)** Use the same arguments with L in place of ℓ.
  * On O = t₀T_U, L·log t = L·L₀ + Lu with u ∈ U ⊗ ℂ, and L|_{U⊗ℂ} is invertible. So each g has
    exactly one zero on O, and outside E_O it is isolated in Γ_a.
  * For GG_K, apply Theorem BG of `BOUNDARY_EAC.md` with Z ⊇ the union of the singular locus of
    T_red, the other components of Γ_a, and the locus where (b) fails on T_red. It gives t₀
    with (b) on T_red and (c), and (b′) follows from Lemma IS(1).
* **(6)**
  * If m_Γ = 1, the complete intersection Γ_a is reduced at the generic point of Γ. By the
    Jacobian criterion, (a) holds on a dense open subset of Γ, which is all that Theorem ZI_KK
    uses.
  * For the ray lemma, let the local degree be m. For complex 𝔪 in a sector, the solutions form
    an analytic curve, finite of degree m over the sector.
  * For real 𝔪 → ∞, this curve is a finite union of graphs of definable functions, by cell
    decomposition in ℝ_{an,exp}. On each graph, G vanishes at all large integers. So G vanishes
    on a half-line, and hence on the irreducible component that contains the graph.
  * Lemma A_K is then applied to that component.
* **(7)** The proofs of KZ (step 2) and LS_V (the orbit coordinate Λ) use transversality only at
  their chart. Everything else is (4). ∎

*Remarks.*
* **Lattice points versus points.** In Corollary EK and in (2), lattice points that differ by a
  multiple of w carry the same points. Replacing p by p + jw shifts log λ by −2πij, which cancels
  2πijw. So the distinct points of an edge chart are indexed by the lattice points modulo ℤw.
  Likewise, in EK_e they are indexed modulo U. Example F confirms this.
* **Multiplicity and depth.** In Example F, m_O = 2, and the two points over each lattice point
  are distinct. They separate at depth 1/4: in the annulus coordinate μ̂ := K^{1/4}(s₁ − 1) the
  fibre is t = (1 + K^{−1/4}μ̂, ζ₂μ̂², ζ₂ζ₃μ̂²), a double cover of the orbit. Rouché sees only their
  sum. Density at such a chart (m_Γ ≥ 2) needs the annulus coordinate, that is, a
  parametrisation from the skeleton of 𝒞 rather than from Γ_a. This is not done here.

**Examples of admissible systems.**
* **Bad generators.** n = 3, G₂ = s₁ + s₂ + 1, G₃ = y₁²(s₁ + s₂ + 1) + s₃ − y₂, so V is free and
  s₃ = y₂ on V.
  * 𝒞 = {s₁ + s₂ + 1 = 0, s₃ = Kζ₂}, so every a ∈ Trop(𝒞) has a₃ = 1. There the y₁²-terms of G₃
    have order ≥ 2 and s₃ − y₂ has order 1, so L₃^{(a)} = ζ₁²L₂^{(a)}. Hence Γ_a is a surface, and
    (iii°) fails for G at every a and every ζ₀.
  * F := (G₂, G₃ − y₁²G₂) = (G₂, s₃ − y₂) has det A = 1. It satisfies (i), (iii), and (ii°) with
    U = ⟨e₁, e₂⟩, so (TR°) holds.
* **A coefficient vanishing on a component of C_X.** Let m = 1, so Φ_d = ST, and suppose
  c_{j,α} = Sh + c′ with deg c′ < D_{j,α}.
  * Then (TR)(i) fails for G at every ζ₀ ∈ Z(S).
  * Since ST ≡ x − Φ_{<d} modulo Φ − x, put F_j := TG_j − hs^α(Φ − x), and F_k := G_k for k ≠ j.
  * This system is admissible wherever T(ζ₀) ≠ 0, with det A = T. Its s^α-coefficient is
    Tc′ − h(Φ_{<d} − x), of degree D_{j,α} − 1 + deg T. Its top-degree form at ζ₀ is
    T(ζ₀)c′_{D−1}(ζ₀) − h⁰(ζ₀)Φ_{d−1}(ζ₀), which is generically non-zero.
  * This is the effective size of the coefficient on X. There
    S(y) = K^{deg S−1}(−Φ_{d−1}(ζ₀)/T(ζ₀) + O(log K/K)), so c_{j,α}(y) has order K^{D−1}, not
    K^D. The K-adic fibre of G misses this term; that of F has it.
* **A combination vanishing on C_X.** n = 3, Φ_d = y₁² − y₂², G₂ = y₁(s₁ + s₂) + y₂ and
  G₃ = y₂(s₁ + s₂) + y₁ + s₃.
  * At ζ₀ on the component ζ₁ = ζ₂, 𝒱^G_{ζ₀} = {s₁ + s₂ + 1 = 0, s₃ = 0} has no point in the
    torus, so (TR)(ii) fails.
  * F₃ := y₂G₂ − y₁G₃ + (Φ − x) = Φ_{<2}(y) − x − y₁s₃ has det A = −y₁. It gives the K-adic
    curve {s₁ + s₂ + 1 = 0, s₃ = Φ₁(ζ₀)/ζ₁}, provided Φ₁(ζ₀) ≠ 0.
  * This curve is not free: U = ⟨e₁, e₂⟩. The factor S = y₁ − y₂ is non-zero on U, so Lemma X^U
    gives the crossing.

**Remark (what the K-adic data are; a sketch, not used above).**
* Let 𝕃 be the function field of X near "y = Kζ₀ + Z" over 𝕂: 𝕂(Z₁, …, Z_n) modulo
  Φ(Kζ₀ + Z) = x, with the valuation that extends val and has v(Z_i) = 0.
  * Its residue field is ℂ(H) with H := {ℓ·Z + c = 0}, since the normalised X-equation reduces to
    ℓ·Z + c.
  * Let 𝒱^X be the fibre of V over 𝕃. Its tropicalisation and initial degenerations involve no
    choice of equations.
* Suppose F is admissible and satisfies (i) and (iii°) at a.
  * Over 𝕃, Φ − x = 0, and det A is a unit near the chart, so F and G generate the same ideal
    there.
  * A sequence whose initial forms are a complete intersection is a standard basis, by the usual
    lifting of Koszul syzygies. So near in_a(𝒞), in_a(𝒱^X) is cut out by the L_j^{F,(a)}.
  * Hence the data that the charts use are those of 𝒱^X, whichever admissible system is used. In
    particular they are defined over ℂ: they do not move along H.
* So when the initial degenerations of 𝒱^X move along H, no admissible system satisfies (i) and
  (iii°).
  * The X-equation then enters the fibre at leading order. That is the mechanism of the coupling
    term 𝔩 of Theorem LS_V.
  * These **coupled** cases are not treated here.
* The localisation that the standard-basis step needs is not written out.

**What §7f leaves.**
* (iii°) failing for every admissible system. This includes the coupled cases above, and
  cancellations that would need transition matrices with coefficients in 𝕂 rather than in
  ℂ[y, s^{±1}].
* (NF): the relevant factor of Φ_d is U_ℂ-invariant.
* Coefficients whose leading term on X depends on the point of H after all cancellations. For
  example, if the effective coefficient T(ζ)c′_{D−1}(ζ) − h⁰(ζ)Φ_{d−1}(ζ) of the second example
  vanishes identically on Z(S), the next order involves terms such as ∇h⁰(ζ₀)·Z and
  ∇T(ζ₀)·Z, which are not multiples of ℓ·Z. This is a coupled case. (Φ_{d−1} ≡ 0 on Z(S) alone is
  harmless: then S(y) = K^{deg S−2}(−Φ_{d−2}(ζ₀)/T(ζ₀) + o(1)) on X, and the same repair works one
  order lower.)
* Density at components with m_Γ ≥ 2, and Corollary ZC(3) when the TRI zero is degenerate.
* (TR)(iii) at the chart point of Theorems KZ and LS_V, and along the paths of Theorem R (§7h).
* **Status.** [P]. The new ingredients are standard: multivariable Rouché with local degrees, the
  associativity formula for Cohen–Macaulay rings, and Lemma X^U, which is the proof of Lemma X
  inside T_U. The double-orbit mechanism is checked numerically in Example F of §8.

## 7g. Removing the complete-intersection hypothesis

Condition (CI) asks that V = Z(Φ − x, G₂, …, G_n) be irreducible. An arbitrary irreducible V
with curve fibres is only an irreducible component of such a zero set Z. The charts are local, so
they produce exponential points of Z, and the question is which component of Z these points lie
on.
* Near a transversal chart point, the part of Z at the K-adic position is one connected manifold.
  So all of its points lie on one component.
* That component is V as soon as V has a single point there.
* This is the K-adic version of Proposition C2 of `BOUNDARY_EAC.md` §8.2, with windows in
  K-adic coordinates in place of a closure in ℙⁿ × (ℂ^×)ⁿ.

**Setting.**
* V ⊆ ℂⁿ × (ℂ^×)ⁿ is irreducible of dimension n, and X := closure of π₁(V) = {Φ = x} is a
  hypersurface, with Φ − x irreducible of degree d (X additively free if d = 1).
* Choose G₂, …, G_n ∈ I(V) such that V is an irreducible component of
  Z := Z(Φ − x, G₂, …, G_n). Generic combinations of generators of I(V) do this (`BOUNDARY_EAC.md`
  §8.2). (CI) is the case Z = V.
* Admissible systems F (§7f) are taken for Z, that is, F = AG + B·(Φ − x) with det A as there.
  The solutions of (Φ − x, F) that the charts produce lie on Z.

**V's own K-adic curves.**
* Let ζ₀ be a smooth point of C_X, so ℓ ≠ 0, and let Z₀ ∈ ℂⁿ satisfy ℓ·Z₀ + c = 0.
  * The normalised X-equation (Φ(Kζ₀ + Z) − x)/(2πiK)^{d−1} is a polynomial in (K^{−1}, Z) of the
    form ℓ·Z + c + O(K^{−1}).
  * Write Z = Z′ + ωv with ℓ·v ≠ 0. The holomorphic implicit function theorem solves the equation
    for ω near Z₀, as a convergent power series in K^{−1}.
  * This gives a branch γ(K) = Kζ₀ + Z₀ + O(1/K) of X.
* Let 𝒱_γ ⊆ (𝕂^×)ⁿ be the **fibre of V over γ**: the curve cut out by the elements of I(V) at
  y = γ(K), over the field of convergent Puiseux series in K^{−1}, which is algebraically closed.
  * For generic Z₀ it is a curve. As Z₀ varies, γ sweeps out an open subset of X near infinity
    in the direction ζ₀, so γ meets the locus where the fibres of V → X jump in finitely many
    points.
  * Its tropicalisation and initial degenerations involve no choice of equations.
* If an admissible F satisfies (i) at ζ₀, then in_a(𝒱_γ) ⊆ Γ^F_a(ζ₀) for every a.
  * F_j vanishes on V.
  * The coefficients of F_j at y = γ(K) have leading terms K^D f⁰_{j,α}(ζ₀), so the initial form
    of F_j(γ(K), ·) at a is L_j^{F,(a)}(ζ₀, ·), and it lies in the initial ideal of 𝒱_γ.

> **Proposition C2_K (ownership of K-adic chart points) [P].** Let F be admissible for Z, with
> (i) at a smooth point ζ₀ of C_X. Let a ∈ ℝⁿ, let t₀ ∈ Γ^F_a(ζ₀) be a point where (a) holds (the
> L_j^{F,(a)}(ζ₀, ·) have independent differentials there), and fix R > 0. Fix v with ℓ·v ≠ 0 and
> a complement W of ℂv, and write y − Kζ₀ = Z′ + ωv with Z′ ∈ W. For ρ > 0 and K ≥ 2, let the
> **window** N_K be the set of (y, s) ∈ Z with |Z′| < R·log K, |ω| < R′·log K and
> |K^{−a}s − t₀| < ρ. Here R′ is so large that the X-equation forces |ω| < R′·log K/2 whenever
> |Z′| < R·log K.
>   (1) For small ρ and K ≥ K₁, N_K is a connected complex manifold of dimension n. The
>       irreducible components of Z that contain N_K are the same for all K ≥ K₁.
>   (2) If V has a point in some N_K with K ≥ K₁, then N_K ⊆ V for all K ≥ K₁. This holds if
>       t₀ ∈ in_a(𝒱_γ) for a branch γ as above, and a is rational or lies in the relative interior
>       of an edge of Trop(𝒱_γ).
>   (3) In that case the exponential points that the charts of §§2–7f produce near (ζ₀, a, t₀)
>       lie on V.

*Proof.*
* **(1)** Use the coordinates (Z, t) := (y − Kζ₀, K^{−a}s).
  * The equations of N_K normalise to (ℓ·Z + c, L^{F,(a)}(ζ₀, t)) + E_K. By (i), E_K and its
    first derivatives are O((log K)^C/K + K^{−η}) on the window, as in step 1 of Theorem GKK.
  * The limit system has rank n at every point of {ℓ·Z + c = 0} × (Γ_a near t₀), since ℓ ≠ 0
    and (a) holds.
  * Write Z = Z′ + ωv as in the statement, and t = (t_∥, t_⊥) with t_∥ a coordinate on Γ_a near
    t₀. The implicit function theorem, uniform on the window, makes N_K the graph of a map
    (Z′, t_∥) ↦ (ω, t_⊥) over {|Z′| < R·log K} × (a disc). By the choice of R′, the condition on
    ω does not cut the graph. So N_K is a connected n-dimensional manifold.
  * N_K is irreducible as an analytic space, so it lies in some component of Z.
  * Let 0 ≤ θ ≤ 1. Replacing K by K + θ shifts (Z′, ω) by −θζ₀ (decomposed along W ⊕ ℂv) and
    multiplies t by (K/(K + θ))^a = 1 + O(1/K). So N_K ∩ N_{K+θ} contains the points of N_K with
    |Z′| < R·log K − |ζ₀| and |t − t₀| < ρ/2, and it is a non-empty open subset of both.
  * A component that contains N_{K+θ} therefore contains an open subset of N_K, hence all of N_K,
    and conversely. So the components containing N_K do not depend on K.
* **(2)**
  * Each N_K is open in Z, so V ∩ N_K is open in V. If it is non-empty, every component Z₀ ⊇ N_K
    contains a non-empty open subset of the irreducible V. So V ⊆ Z₀, and V = Z₀ because V is a
    component. By (1), N_K ⊆ V for all K ≥ K₁.
  * *Rational a.* The lifting part of the Fundamental Theorem (Maclagan–Sturmfels, Thm 3.2.3)
    gives s(K) ∈ 𝒱_γ with −val s = a and leading coefficient t₀. It is a convergent Puiseux
    series, so (γ(K), s(K)) ∈ V for large real K. It lies in N_K, since γ(K) − Kζ₀ = O(1).
  * *a in the relative interior of an edge E with direction w.* Let σ ∋ a be the open cell of E
    on which the L^{F,(a″)} are the same system. Then in_{a″}(𝒱_γ) is the same union of w-orbits
    for all a″ ∈ σ. Pick a rational a′ ∈ σ, and put κ′ := (a′ − a)/w.
    * Use a long window: let t := K^{−a}s range over a tube around the piece
      {t₀λ^w : |log|λ|| ≤ |κ′|·log K + 1} of the orbit.
    * The point K^a t₀λ^w equals K^{a″}t₀(λK^{−κ})^w at the scale a″ = a + κw, where
      |λK^{−κ}| ≈ 1. At that scale the normalised system is close to the same limit, so the long
      window is again a connected n-manifold.
    * It contains points of V at the rational scale a′ (by the rational case) and the window at
      (a, t₀). So V owns the window at (a, t₀).
* **(3)** The points of the charts have y − Kζ₀ = O(log K) and K^{−a}s near the chart point, so
  they lie in the windows once R is large.
  * When the chart point moves along a compact piece of an orbit (Corollary EK), finitely many
    windows cover it.
  * They have the same owner, by (1) applied to overlapping windows along the orbit. ∎

> **Theorem CI_K (curve fibres without (CI)) [P].** Let V be an irreducible variety of dimension
> n whose projection X = {Φ = x} is a hypersurface (additively free if d = 1). Let Z and an
> admissible F be as above. In every statement of §§2–7f, let 𝒞 be an irreducible component of
> 𝒱_γ for a generic branch γ, and assume (TR°) for F with this 𝒞.
>   (1) The results of §§2–7f hold for V at every chart point where the full limit system is
>       non-degenerate.
>       * For the charts at smooth points of C_X (GKK, EK, VK, KC and the charts of Theorem PC_V)
>         this means (a) at t₀. It holds on a dense open subset of every component Γ of Γ_a with
>         m_Γ = 1.
>       * For K_SV, KZ and LS_V it also needs a simple root w* of g, and (TR)(iii) at the chart
>         for KZ and LS_V.
>       * For Proposition E⁺_V it needs a simple root σ₀ of the edge polynomial and a
>         non-degenerate zero of L̂. For Theorem E_V it needs a simple X-root ω₀ and a
>         non-degenerate zero of the KGER system.
>   (2) Under **(CI′)** — V is the only component of Z that dominates X — they hold for V at every
>       chart point over generic ζ₀, with no non-degeneracy condition.
>   (3) Density (Theorem ZI_KK, Corollary ZC, Lemmas RR_K and A_K, Corollary RD_K) holds for V at
>       the same chart points.

*Proof.*
* **The charts are local.** Their proofs use only the equations (Φ − x, F) near the chart point,
  together with (i) and (iii°) for F. They never use that Z is irreducible. So they produce
  exponential points of Z.
* **Combinatorics on V's curve.** Lemma X (or X^U), Lemma H in Corollary VK, the vertex curves
  and their punctures, and the omitted values in Lemma K_V are applied to 𝒞 ⊆ 𝒱_γ. Its initial
  degenerations lie in Γ^F_a(ζ₀), so the limit systems are those of F.
* **Ownership, (1).** At a chart point (ζ₀, a, t₀) with t₀ ∈ in_a(𝒞) and (a), Proposition C2_K
  puts the points on V.
  * The other charts use the same argument with their own windows:
    * at an end, coordinates (Z, u, τ̂) with u in a small disc around 0, and the KGER root or the
      E⁺ edge polynomial as the X-part (Theorem E_V, Proposition E⁺_V);
    * the sheet |ℓ′·Z − w*| < ρ′ (K_SV);
    * the graph over λ near λ_z (KZ), or over the orbit coordinate along E (LS_V).
  * In each case the non-degeneracy listed in (1) makes the window a connected n-manifold.
  * V has points in it along a branch of X with the same asymptotics. For E⁺_V and K_SV these are
    the Newton-polygon branches of X.
* **(2)** A component of Z that does not dominate X lies over a proper subvariety Y ⊊ X.
  * The cone at infinity of Y has dimension ≤ n − 2, so for ζ₀ outside it, that component has no
    points at K-adic positions over ζ₀.
  * The real directions ξ₀ and contacts ζ used by the charts range over sets of real dimension
    n − 1 that are Zariski dense in a component of C_X (𝒰 in Theorem KC, M in Theorem E_V). So
    generic choices avoid these cones.
  * Then every point of Z at the chart lies on V, and no window argument is needed.
* **(3)** The families of points used for density (the parametrisation in Theorem ZI_KK, and the
  K-adic ray curve) lie in the windows, hence in V. So the step "V is irreducible, so F ∈ I(V)"
  applies. ∎

*Remarks.*
* **e ≥ 2.** When X = Z(Φ₁, …, Φ_e) near the chart, for example when X is a complete
  intersection, the same argument applies to the cell charts of §7b (GKK_e, EK_e, KC_e, GG_K).
  The windows are taken around transversal points of e-dimensional components, with L of rank e.
* **When (CI′) holds.**
  * For n = 2 it holds for a suitable G₂. The generic fibre is a curve in a 2-dimensional torus,
    and its ideal is principal; take for G₂ a generator with denominators cleared. The other
    components of Z then lie over the zeros of the denominators, which do not dominate X.
  * Generic combinations of generators can fail here: restricted to the generic fibre,
    Σλ_m f_m = (Σλ_m h_m)·g, with an extra factor.
  * For n ≥ 3, (CI′) asks that the generic fibre be cut out, set-theoretically, by n − 1
    elements of I(V). This can fail, as in Example G. Whether every curve in affine 3-space over
    a field of characteristic 0 is a set-theoretic complete intersection is a well-known open
    question. Where (CI′) fails, Theorem CI_K(1) needs non-degeneracy at the chart.
* **Example G (§8).**
  * The fibres are a twisted (3, 4, 5)-curve, whose ideal needs three generators. Two of them cut
    out Z = V ∪ R, where R = {s₁ = s₂ = y₂} dominates X.
  * At a transverse crossing shared by V's curve and R's, the edge charts of the square system
    give four orbits owned by V and one owned by R.
  * The numerics confirm the split: the solutions on V's orbits satisfy the third generator, and
    those on R's orbit lie on R. Applying the K-adic theory to Z without Proposition C2_K would
    count R's points as points of V.

**What §7g leaves.**
* Rouché charts (m_Γ ≥ 2) and charts at multiple roots, for V failing (CI′). There the window has
  several sheets, and other dominating components of Z may own some of them. Assigning the sheets
  needs the annulus coordinate of the skeleton (§7f), as does density at such charts.
* **Status.** [P]. The proof is that of Proposition C2 with windows in K-adic coordinates, plus
  the lifting theorem and convergent Puiseux series to put points of V in the windows. Example G
  checks the ownership numerically.

## 7h. Closing the residual case (R) at the first order

Theorems KZ and LS_V left three gaps in (R): zeros at kinks with value < 1 that are not
K-adically simple; the cancellation cases of LS_V; and a kink at value exactly 1. One principle
covers all three. Follow val f upwards along q^⊥ from a crossing vertex until it reaches the size
of the target, and solve the equation that appears there.

**The target.** As in step 1 of Theorem KZ, Φ(y) = x iff y₁ = w* + σ_X(y). So the exponential
condition for the q-coordinate reads
  f(λ) = 𝒯,  𝒯 := e^{σ_X(y)} − 1 − (f_y − f)(λ),
where λ is the position on the fibre (an orbit coordinate Λ, or a local coordinate at a zero), and
y′ is determined by λ through a contraction.
* By step 2 of Theorem KZ and (S2) of Theorem LS_V, |𝒯| ≤ (log K)^C/K on every chart.
* Along a skeleton chart, K𝒯 = −A·log K − B·log Λ̂ − C(δ′) + o(1). Here B := 𝔩_lin(w),
  C(δ′) := 𝔩_lin(2πiδ′ + log t₀) + 𝔩₀ − S₁, and A, 𝔩, S₁ are as in Theorem LS_V. This is the
  balance equation of LS_V, step 2: c_EΛ̂^{−k} = K𝒯 + o(1).

> **Theorem KZ′ (zero charts at any zero) [P].** In the setting of Theorem KZ, drop K-adic
> simplicity and the condition ν(z) < 1.
> * Let f have a zero z reducing to t_z ∈ in_{a_z}(𝒞), with (TR)(iii) at (a_z, t_z), and a local
>   coordinate λ as there.
> * Let v(a_z) be the value of val f at a_z, the kink value: the least valuation of the Taylor
>   coefficients c_m of f at z, which is that of the supremum of f on the residue disc of t_z.
> * Suppose |𝒯| ≤ (log K)^C K^{−r₀} on the chart (r₀ = 1 always works), and **v(a_z) < r₀**.
> * Let the first edge of the lower convex hull of {(0, r₀)} ∪ {(m, val c_m) : m ≥ 1} end at
>   (m₁, val c_{m₁}), and let −s₁ < 0 be its slope.
>
> Then every lattice point p with |p − Kξ₀| ≤ r carries m₁ exponential points, counted with
> multiplicity, with |λ − λ_z| < K^{−s} for every s < s₁ and K large.

*Proof.*
1. **The first edge descends.** Some val c_m equals v(a_z) < r₀, so s₁ > 0. Fix s strictly
   between s₁ and max(s₂, 0), where −s₂ is the slope of the next edge (s₂ := 0 if there is none).
2. **Dominance on the circle |λ − λ_z| = K^{−s}.**
   * By convexity, every m ≠ m₁ with c_m ≠ 0 has val c_m + sm > val c_{m₁} + sm₁ + ε for some
     ε > 0: points before m₁ lie on or above the first edge, and points after it lie above the
     second.
   * For the tail m > M, Cauchy's estimate on a fixed complex disc gives |c_m| ≤ Cρ₀^{−m}, since f
     is bounded there. So Σ_{m≠m₁}|c_m||λ − λ_z|^m = o(|c_{m₁}|K^{−sm₁}).
   * The point (m₁, val c_{m₁}) lies on the line of slope −s₁ through (0, r₀), hence strictly
     below the line of slope −s, so val c_{m₁} + sm₁ < r₀. Therefore |𝒯| ≤ (log K)^C K^{−r₀} is
     also o(|c_{m₁}|K^{−sm₁}).
   * Hence on the circle, f − 𝒯 = c_{m₁}(λ − λ_z)^{m₁}(1 + o(1)), uniformly in y′.
3. **Joint Rouché.** On {|λ − λ_z| < K^{−s}} × {|y′ − y′₀| < ρ}, compare (λ, y′) ↦ (f − 𝒯, y′ − Θ′)
   with (c_{m₁}(λ − λ_z)^{m₁}, y′ − y′₀). The comparison map has local degree m₁. Multivariable
   Rouché gives m₁ solutions, as in the k ≥ 2 case of Theorem KZ, step 3. Step 4 of Theorem KZ turns
   them into exponential points. ∎

*Remarks.*
* For a K-adically simple zero of order k with ν(z) < 1, the first edge ends at (k, ν(z)), so
  m₁ = k and s₁ = (1 − ν)/k. This is Theorem KZ.
* A zero that is not K-adically simple lies in a cluster. The reduction of K^{v(a_z)}f has a
  multiple zero there, which splits at higher order. The m₁ points surround the whole cluster.
* In Example H (§8), two simple zeros with ν = 1, at distance ≍ K^{−1/2}, form a cluster at a kink
  of value 1/2. Theorem KZ applies to neither of them. The cluster carries two points at distance
  ≍ K^{−1/4}, centred at its midpoint.
* The condition is now on the kink value, not on the zero: **every zero at a kink of value < 1
  gives points over every lattice point.**

> **Lemma EL (exponential-polynomial balance).** Let c ∈ ℂ^×, k ≥ 1, and let P be a polynomial of
> degree d ≥ 1 whose coefficients range over a compact set on which the leading coefficient stays
> away from 0. Then there is J such that for every integer j with |j| ≥ J the equation
> c·e^{−ku} = P(u) has a simple solution
>   u_j = −2πij/k − (1/k)·log(P(−2πij/k)/c) + O(log|j|/|j|),
> which depends analytically on the coefficients of P.

*Proof.*
* Put u = −2πij/k + v. The equation becomes v = Θ_j(v) := −(1/k)·log(P(−2πij/k + v)/c), with
  the principal branch.
* Use a branch of log that is continuous on the disc |v| ≤ C log|j|; another branch only shifts j.
  For C > d/k, Θ_j maps this disc into itself, and Θ_j′ = −P′/(kP) = O(1/|j|). So Θ_j is a
  contraction, with a unique fixed point.
* The solution is simple: the derivative of ce^{−ku} − P(u) there is −kP(u_j) − P′(u_j) ≠ 0, since
  |P′| = o(|P|) for large |u|.
* Analytic dependence follows from the implicit function theorem. ∎

> **Theorem LS_V′ (the cancellation cases of LS_V) [P].** In the setting of Theorem LS_V:
>   (iii) If A = 0 and B ≠ 0, every lattice point p with |δ| ≤ r carries exponential points with
>         log Λ̂ → u_j(δ′), one for each large |j|. Here u_j(δ′) is the solution of Lemma EL for
>         c_E e^{−ku} = −Bu − C(δ′).
>   (iv) If A = B = 0 and C(δ′) ≠ 0, the lattice point p carries k points, with
>        c_EΛ̂^{−k} → −C(δ′).
>        * If 𝔩_lin does not vanish on the directions of δ′, this holds for every lattice point
>          outside the ε-neighbourhood of the affine set {C = 0}.
>        * If 𝔩_lin vanishes there, C is a constant, and this is case (ii) of LS_V.
>   (v) If A = B = 0 and C(δ′) = 0, the first-order balance cancels at p: 𝒯 = o(1/K).

*Proof.*
* **(iii)** Put u := log Λ̂ on the universal cover.
  * By (S1), (S2) and the list of errors in step 3 of Theorem LS_V, the equation reads
    c_E e^{−ku} + Bu + C(δ′) + o(1) = 0, uniformly for u in compact sets. The log K term is
    absent since A = 0.
  * Lemma EL gives, for fixed large |j|, a simple zero u_j(δ′) of the limit, uniformly for δ′ in a
    compact set.
  * Rouché on a small circle around it, together with the contraction for y′, gives the point, as
    in steps 5–7 of Theorem LS_S.
* **(iv)** As case (ii) of Theorem LS_V, with the constant C(δ′) ≠ 0.
* **(v)** This is the definition. ∎

> **Lemma KC_q (kink chart at value 1) [P].** Let a_k ∈ Trop(𝒞) ∩ q^⊥ be a point where val f = 1,
> with (TR)(iii) at a_k. Let Γ_k be the orbit or vertex curve there, on which s^q ≡ e^{w*} at
> leading order, and let F̄ be the reduction of Kf on Γ_k, a non-constant rational function.
>   (1) If A ≠ 0, or if A = 0 and B ≠ 0, the solutions lie on an edge entering a_k with val f
>       increasing. There f is a single monomial, and case (i) of Theorem LS_V, resp. (iii) of
>       Theorem LS_V′, applies.
>   (2) If A = B = 0, the lattice point p carries a point whenever −C(δ′) is not an **omitted
>       value** of F̄ on Γ_k, that is, a value taken only at punctures. There are finitely many
>       omitted values.

*Proof.*
* **(2)** The balance equation is F̄(t) = −C(δ′) + o(1) on Γ_k. If −C(δ′) is not omitted, it is
  taken at a point of Γ_k, with some local degree ≥ 1. Rouché there and the contraction for y′
  give the point. The omitted values are the values of F̄ at the finitely many punctures.
* **(1)** If A ≠ 0, then |K𝒯| ≍ log K, so |F̄| must be large. That happens near a puncture of Γ_k
  at which F̄ has a pole, that is, on an incoming edge, at a scale (log K)^{−1/k} away from a_k.
  There f is a single monomial, and the proof of case (i) of LS_V applies.
* If A = 0 and B ≠ 0, the zeros of F̄ − K𝒯 with large |log Λ̂| lie where one monomial of F̄
  dominates. On the incoming side Lemma EL applies to that monomial. ∎

> **Theorem R (the residual case at the first order) [P].** Assume (R) at ξ₀, with m = 1, or (c)
> and simple roots w*. Let a₀ be a crossing vertex. Assume (TR)(iii) along the part of
> Trop(𝒞) ∩ q^⊥ that is reached from a₀ along paths on which val f increases. Then every lattice
> point p with |δ| ≤ r carries an exponential point, except possibly when
>   (E1) val f first reaches 1 inside an edge, and the first-order balance cancels there at p
>        (case (v) of Theorem LS_V′), or
>   (E2) val f first reaches 1 at a kink or vertex a_k where A = B = 0 and −C(δ′) is an omitted
>        value of F̄ (for instance C(δ′) = 0 while F̄ has no zeros in the torus).
> If 𝔩_lin does not vanish on the directions of δ′, the exceptions (E1) and (E2) concern only the
> lattice points in a small neighbourhood of finitely many affine sets of δ′. Otherwise they are
> coincidences between constants of the data.

*Proof.*
* **The start.** By the last claim of Lemma X, some component Γ of in_{a₀}(𝒞) has a puncture of
  direction w with q·w ≠ 0, so s^q is non-constant on Γ.
  * By (R), s^q omits e^{w*} on Γ, so e^{w*} = s^q(P) at a puncture P of Γ whose direction w′
    has q·w′ = 0.
  * So val f increases from 0 along the edge of direction w′, which lies in q^⊥, with slope
    ord_P(f|_Γ) ≥ 1.
* **Continuation.** Let a₁ be the far end of an edge along which val f increases. Let Γ₁ be the
  curve entered there, on which s^q ≡ e^{w*} at leading order, let v₁ := val f(a₁), and let F̄₁
  be the reduction of K^{v₁}f on Γ₁.
  * F̄₁ has no poles in the torus, because f is regular there. Its order at the puncture of the
    incoming edge is negative, because val f decreases backwards.
  * Since div F̄₁ has degree 0 on the completion of Γ₁, either F̄₁ has zeros in the torus (zeros
    of f at the kink a₁, with kink value v₁), or another puncture has positive order.
  * In the second case val f increases along another edge. That edge lies in q^⊥, since s^q is
    constant on Γ₁ and so has no zeros or poles at its punctures.
* **Termination.** val f strictly increases along the path, so no point repeats. Trop(𝒞) is a
  finite graph, so the path ends, either at a kink where f has zeros or along an unbounded edge
  on which val f → ∞.
* **The three cases.** Let a_* be the first point of the path with val f = 1.
  * If the path meets zeros of f at a kink of value < 1 before a_*, Theorem KZ′ applies with r₀ = 1.
  * Otherwise, if a_* lies inside an edge, f is a single monomial there. Theorem LS_V (cases (i),
    (ii)) or Theorem LS_V′ (cases (iii), (iv)) applies, except in case (v): that is (E1).
  * Otherwise a_* is a kink or a vertex where the path turns, and Lemma KC_q applies, except in
    case (E2). When F̄ has zeros in the torus, C(δ′) = 0 is no exception: the point lies near a zero
    of F̄. ∎

*Remarks.*
* **What Theorem R removes.** Theorem KZ needed K-adic simplicity and ν < 1, and LS_V needed A ≠ 0,
  or 𝔩_lin = 0 with S₁ ≠ 𝔩₀. Theorem R needs neither. It also handles kinks at value exactly 1,
  which §7d left unwritten.
* **The higher-order cancellation (E1).**
  * If the first-order balance cancels at p, the target has some order r₀ > 1, and the same path
    argument runs at level r₀. Theorem KZ′ already allows any r₀.
  * The skeleton balance at level r₀ is c_EΛ̂^{−k} = K^{r₀}𝒯 + o(1). It is solvable by the same
    case analysis (log K scaling, Lemma EL, or k roots), provided the leading part of K^{r₀}𝒯 is a
    non-zero polynomial in (log K, log Λ̂). At level 1 this is (S2).
  * At higher levels I expect it, because the y-dependence of the coefficients is polynomial in Z.
    It is not proved here, and neither is the absence of a flat target (one that vanishes to all
    orders).
* **Numerics.** Example H checks Theorem KZ′ at a cluster of two simple zeros with ν = 1. Example I
  checks case (iii) of Theorem LS_V′: it is Example E with the direction moved so that A = 0 and
  B = −γ/3 ≠ 0.
* **Status.** [P]. Theorem KZ′ is a Newton polygon with Rouché on an intermediate circle. Lemma EL
  is a contraction. Theorem R is a path argument on Trop(𝒞) ∩ q^⊥ that uses deg div F̄ = 0 on the
  vertex curves.

## 7i. Density without (ND), and at E⁺_V points

Corollary RD_K (§7e) gives density along a ray that satisfies (ND), an infinite list of
conditions. Here (ND) is derived, on a Zariski-dense set of rays, for every free V and every chart
whose leading position depends on the offset only through a residue class. These are all the
charts at the aligned resonances (rational linear factors S = q·y). Two conditions remain: a
genericity condition (OP3) on the lattices of relations, and one first-order non-vanishing (Q).
E⁺_V points need a different argument (Theorem Z_E⁺ below): their end coordinate is
exponentially small, so the fibre can be truncated there.

**Rays and offsets.**
* Let r ∈ ℤⁿ be primitive. The *offset* of a lattice point p is its class p₁ ∈ ℤⁿ/ℤr. Offsets
  form a lattice in the transversal space T := ℝⁿ/ℝr, which is Zariski dense in T ⊗ ℂ.
* A *residue class* C is a coset of a sublattice of finite index in ℤⁿ/ℤr.
* For a lattice point p₁ + 𝔪r, write s = K^a t along the chart, as in §7e. Let 𝒟_{p₁} ⊆ V be
  the K-adic ray curve, so y − log s ∈ 2πi(p₁ + ℂr) on 𝒟_{p₁}.
* Let Λ(p₁) be the lattice of μ ∈ r^⊥ ∩ ℤⁿ with s^μ constant on 𝒟_{p₁}, and ρ(p₁) its rank. It is
  saturated, since 𝒟_{p₁} is connected. So (ND) on 𝒟_{p₁} means Λ(p₁) = 0.
* If μ ∈ Λ(p₁), then μ·a = 0 (otherwise K^{μ·a} varies), and μ·y = 2πiμ·p₁ + log s^μ is constant on
  𝒟_{p₁}.

**Offset-periodic charts.** A chart at the rational direction r is *offset-periodic* if:
* **(OP1)** It produces a K-adic ray curve 𝒟_{p₁} for every offset p₁ in some residue class C.
  This holds when the chart covers every lattice point with |δ| ≤ r for every r, once K ≥ K₁(r).
* **(OP2)** Along 𝒟_{p₁}, log t has a convergent expansion in the scales of the chart (powers of
  K^{−1/N}, log K and log log K), with these properties:
  * its leading term log t_∞ depends affinely on p₁, and t_∞^μ depends only on C for μ ∈ r^⊥;
  * its other coefficients are algebraic functions of p₁ on C.
* These hold for:
  * Corollary EK and K_SV at a rational linear factor S = q·y. Here ℓ ∝ q, so t_∞ = t₀λ(ℓ·δ)^w
    with λ ∝ e^{−2πi(q·p₁)/(q·w)}. It depends on q·p₁ modulo q·w, and log t_∞ is affine in q·p₁.
  * Theorem KZ′, where t_∞ = t_z.
  * Corollary VK(2) at a rational ξ₀ ∈ q^⊥, whether or not the roots of g move on q^⊥. Here
    t_∞ = t₀ is the coincidence point, and the branch of log t₀ absorbs q·p₁. For constant roots
    these are the charts of Theorem KZ′ with kink value 0.
  * Theorem LS_V cases (i) and (ii), and Lemma KC_q with A = B = 0, where the leading value of Λ̂
    is a constant.
* In each case the higher coefficients come from solving the scaled system order by order (or,
  for KZ′, from the roots of the edge polynomial). The data are polynomial in
  Z = 2πiδ + a·log K + log t, because the coefficients c_{j,α}(Kζ₀ + Z) and the X-equation are.
  So the coefficients are algebraic in p₁.
* They do not hold for cases (iii) and (iv) of Theorem LS_V′. There the leading position e^{u_j}
  or (−c_E/C(δ′))^{1/k} moves continuously with the offset.

* Let Λ_gen be the lattice of μ ∈ r^⊥ ∩ a^⊥ ∩ ℤⁿ that annihilate every non-leading coefficient
  of log t identically in p₁. Let Λ₁ ⊇ Λ_gen be the lattice cut out by the coefficients that do
  not depend on p₁. Then Λ_gen ⊆ Λ(p₁) ⊆ Λ₁ for every p₁.
* Two further conditions are used.
  * **(OP3)** Λ(p₁) is the same lattice Λ for all p₁ in a Zariski-dense subset P′ ⊆ C. This holds
    when Λ₁ = Λ_gen, and then Λ = Λ_gen.
  * **(Q)** For a rational linear factor S = q·y: s^q is non-constant on 𝒟_{p₁} for p₁ ∈ P′. Since
    s^q = e^{q·y} = e^{w* + σ_X} on the chart, this says that σ_X is not identically 0 along the
    ray. It holds as soon as S₁ ≠ 0, the first-order coefficient of Theorem LS_V.

> **Theorem ND (non-degeneracy of rays) [P].** Let V be free and irreducible, with curve fibres.
> Let an offset-periodic chart at a rational direction r be given on a residue class C, and assume
> (OP3) and (Q). Then Λ = 0: (ND) holds on 𝒟_{p₁} for every p₁ ∈ P′.

*Proof.*
1. **The constants.** For μ ∈ Λ, the constant value of s^μ on 𝒟_{p₁} is c_μ := t_∞^μ, which by
   (OP2) depends only on C.
   * μ·y is constant on 𝒟_{p₁}, with value c′_μ(p₁) := 2πiμ·p₁ + μ·log t_∞.
   * log t_∞ depends on p₁ only through q·p₁. For Corollary EK this is the dependence through
     λ(ℓ·δ); for KZ′ and LS_V it is the branch of log s_q that absorbs q·p₁.
   * So c′ is affine in p₁, with linear part μ ↦ 2πi(μ − φ(μ)q) for a linear form φ with
     φ(q) = 1.
2. **q ∉ Λ ⊗ ℚ.** By (Q), q ∉ Λ, and Λ is saturated.
3. **Ax.** Fix k with r_k ≠ 0. On 𝒟_{p₁}, f_j := r_k y_j − r_j y_k (j ≠ k) equals r_k log s_j −
   r_j log s_k plus a constant.
   * The ℚ-relations among the f_j modulo constants are exactly the μ ∈ Λ. So, modulo constants,
     the f_j span a space of dimension n − 1 − ρ, where ρ := rank Λ.
   * Ax's theorem (*On Schanuel's conjectures*, Thm 3) gives tr.deg ℂ(f_j, e^{f_j}) ≥ n − ρ. So
     the Zariski closure Z_{p₁} of 𝒟_{p₁} has dimension ≥ n − ρ.
   * Z_{p₁} lies in {s^μ = c_μ, μ·y = c′_μ(p₁) : μ ∈ Λ}.
4. **Dimension count.** Suppose ρ ≥ 1, and let μ₁, …, μ_ρ be a basis of Λ.
   * By steps 1–2 the affine map p₁ ↦ (c′_{μ_i}(p₁))_i has a linear part onto ℂ^ρ. So the points
     c′(p₁), p₁ ∈ P′, are Zariski dense in ℂ^ρ.
   * Let Z̄ be the Zariski closure of ⋃_{p₁∈P′} Z_{p₁}. Choose a component Z̄₀ whose members Z_{p₁}
     have Zariski-dense values c′(p₁). This is possible because a finite union of non-dense sets is
     not dense.
   * Consider Π := (μ_i·y)_i on Z̄₀. Its image is Zariski dense in ℂ^ρ. By upper semicontinuity of
     fibre dimension, every fibre has dimension ≥ n − ρ, since the dense family Z_{p₁} lies in
     fibres. So dim Z̄₀ ≥ n, and Z̄₀ = V.
   * But Z̄₀ ⊆ {s^{μ_i} = c_{μ_i}}. So V lies in a coset of a proper subtorus, against freeness.
     Hence ρ = 0. ∎

*When (Q) or (OP3) fails.*
* **(Q) fails** when σ_X vanishes identically along the rays. Then the ray curves lie in
  V ∩ {q·y = w*, s^q = e^{w*}}, and the dimension count of step 4 shows that this intersection has
  a component of dimension n − 1, while the expected dimension is n − 2.
  * This is a weakly special degeneracy: the exponential condition for the q-coordinate holds
    identically on a hypersurface of V.
  * The chart's points then lie in that component, and density has to come from other charts.
* **(OP3) fails** only if Λ₁ ≠ Λ_gen and almost every offset has a multiplicative relation of its
  own: a non-zero μ ∈ Λ₁, not in Λ_gen, that annihilates the offset-dependent coefficients at that
  offset.
  * For each μ the offsets where this happens form a proper algebraic subset, so failure needs a
    countable family of rational coincidences among the expansion coefficients.
  * I do not know an example, and I do not prove (OP3) in general.

> **Corollary DR (density at the aligned resonances) [P].** Let V be free and irreducible with
> curve fibres. If some rational direction carries an offset-periodic chart satisfying (OP3) and
> (Q), the exponential points of V are Zariski dense in V. In particular this holds:
> * at every rational direction ξ₀ ∈ q^⊥ of a rational linear factor S = q·y where Corollary EK,
>   K_SV or VK(2), Theorem KZ′, Theorem LS_V (i)/(ii) or Lemma KC_q (A = B = 0) applies;
> * hence in the residual case (R), under (OP3) and (Q), except at directions where only charts
>   of types (iii) and (iv) of Theorem LS_V′ occur.

*Proof.* Theorem ND gives a ray with (ND). Lemma RR_K puts G on its ray curve, and Lemma A_K makes
that curve Zariski dense. (Corollary RD_K.) ∎

**Moving roots.** Suppose a root w* of g moves on q^⊥.
* Lemma K_V gives the coincidence of Corollary VK(2) outside a meagre set of directions. That
  alone would not give a rational direction, since the rational points form a meagre set.
* But near each point of the open set of Lemma K_V, the exceptional set is a finite union of
  proper real-analytic subsets {w* = log ω_i + 2πij}. On a compact set w* is bounded and the
  omitted values ω_i are bounded away from 0 and ∞, so only finitely many j occur.
* So the coincidence holds on an open dense subset of that open set, which contains rational
  directions. Corollary DR therefore applies to moving roots as well, under (OP3) and (Q), with
  the charts of Corollary VK(2).

**E⁺_V points: density by truncation at the end.**
* The points of Proposition E⁺_V lie over every lattice point of an open cone Γ′ (steps 4 and 5
  of Theorem E⁺, `CHART_COMPLETENESS.md` §2.5). Along a ray their end coordinate
  u = e^{2πit}, t = t₀(p) + K^{θ*}σ, has a rotating phase, since Re t grows linearly. So the ray
  curve is not definable as a function of real 𝔪, and Lemma RR_K does not apply.
* The products' Lemma RR (`DENSITY_CURVE.md`) treats L = log u as an independent variable, and
  needs the X-equation to be polynomial in L. For a non-product the fibre depends on y, so this
  fails.
* But u is exponentially small: |u| ≤ e^{−cK^{θ*}}. So the u-terms of the fibre equations can be
  dropped at an exponentially small cost. What is left contains no exponentials. Its solutions
  are convergent power series in finitely many monomials K^{−r}(log K)^b, and such a series cannot
  be exponentially small along a ray without vanishing.
* This is the vertex case of Theorem Z_m (`DENSITY_EM.md` §4), with a two-variable expansion in
  (1/K, log K) in place of algebraicity. It needs neither rays of offsets nor Ax's theorem, and
  freeness of V does not enter.

> **Theorem Z_E⁺ (density at E⁺_V points) [P].** Assume the hypotheses of Proposition E⁺_V.
> Assume also that, at generic ξ̂ ∈ 𝒪, the root σ₀ of E_ξ̂ used there is simple and L̂(ζ̂, ·) has a
> non-degenerate zero τ̂₀ (automatic under (TR)(iii)). Then the exponential points of V are
> Zariski dense in V.

*Proof.* We use the notation of Proposition E⁺_V and Theorem E⁺. Put ξ(p) := p + vt₀(p), and
K := λ·ξ(p) for a linear form λ that is positive on the cone. Then K is holomorphic in p, and
K(p + jv) = K(p).
1. **The end of V.** Take y near infinity in the directions of the chart, and |u| < K^{−C₁}.
   There the normalised fibre equations have a unique solution τ̂ = T(y, u) near τ̂₀, holomorphic in
   u, because the u-terms are O(|u|K^C) and τ̂₀ is non-degenerate. So near the end, V is the graph
   of s = u^v(K^{a′}T(y, u))^E over (y, u), with y in an open subset X₀ of X.
2. **Truncated approximants.** For p in a complex neighbourhood of the real cone, solve the system
   of Proposition E⁺_V with the u-terms of the fibre equations deleted. The unknowns are (σ, τ̂).
   The equations are the X-equation for y = 2πi(ξ(p) + vK^{θ*}σ) + E(a′ log K + log τ̂),
   normalised as in step 2 of Theorem E⁺, and the u-leading parts of the fibre equations,
   normalised by K^{−M_j}.
   * Treat ℓ := log K as an independent variable for the moment. Then the normalised system reads
     𝔉(σ, τ̂; ζ̂, w) = 0, with 𝔉 holomorphic near (σ₀, τ̂₀; ζ̂₀, 0) and ζ̂ := 2πiξ(p)/K.
   * Here w is a finite list of monomials K^{−r_i}ℓ^{b_i} with rational r_i > 0. They are the gaps
     of the Newton polygon and of the K-adic weights, K^{θ*−1}, ℓK^{−1} and K^{−1}, and the
     α-terms of the X-equation, which are polynomial in ℓ.
   * At w = 0 the system is (E_ξ̂(σ), L̂(ζ̂, τ̂)). It is block diagonal, with the non-degenerate
     zero (σ₀, τ̂₀). The implicit function theorem gives a holomorphic solution (σ°, τ̂°)(ζ̂, w).
   * Setting ℓ = log K defines y°(p) ∈ X, holomorphic in p, with y°(p + λv) = y°(p).
3. **The exponential points are exponentially close.** At a lattice point p of Γ′, the point y_p
   of Proposition E⁺_V solves the full system. It differs from the truncated system by the
   u-terms, which are O(e^{−cK^{θ*}}K^C), since Im t ≥ cK^{θ*}. The zero is non-degenerate, so
   |y_p − y°(p)| ≤ e^{−c′K^{θ*}}.
4. **Expansion at the end.** Let G ∈ ℂ[y, s^{±1}] vanish at all exponential points, and suppose
   G ∉ I(V).
   * By step 1, G = Σ_{k ≥ k_min} u^kĜ_k(y) on V near the end. Each Ĝ_k is a polynomial in y, in
     K^{a′}T(y, 0) and its inverse, and in the u-derivatives of T at u = 0. These are rational in
     (y, T(y, 0)), with a unit denominator. So Ĝ_k is holomorphic near X₀ with polynomial bounds,
     and |Ĝ_k| ≤ CK^{C+C₁k} by Cauchy's estimate on |u| = K^{−C₁}.
   * Since G ∉ I(V), some Ĝ_k does not vanish on X₀. Let k₀ be the least such k.
   * At y_p, G = 0 gives |Ĝ_{k₀}(y_p)| ≤ CK^C|u_p| ≤ e^{−cK^{θ*}}K^C. By step 3,
     |Ĝ_{k₀}(y°(p))| ≤ e^{−c″K^{θ*}} at every lattice point p of Γ′ with K large.
5. **Along a ray the values are not exponentially small.** Fix ω ∈ Γ′ ∩ ℤⁿ, and put p := 𝔪ω and
   x := 1/𝔪. Then K = 𝔪λ·ξ(ω), ζ̂ is constant, and ℓ = log 𝔪 + c.
   * Every factor of Ĝ_{k₀}(y°) is a power of K times a holomorphic function of (σ°, τ̂°, w). So
     Ĝ_{k₀}(y°(𝔪ω)) = 𝔪^Dψ(x, ℓ) with
     ψ(x, ℓ) = Σ_{a ∈ (1/N)ℕ} x^aP_a(ℓ),
     where P_a is a polynomial of degree ≤ Ca + C. The series converges absolutely for small x and
     |ℓ| ≤ x^{−ε}, because the power series in w does.
   * Suppose some P_a ≢ 0, and let a₀ be the least such a. On the curve ℓ = log 𝔪 + c, the terms
     with a > a₀ are O(x^{a₀+1/(2N)}), by absolute convergence in w, and |P_{a₀}(ℓ)| is bounded
     below for large ℓ. So |Ĝ_{k₀}(y°(𝔪ω))| ≥ c𝔪^{D−a₀} for large 𝔪, against step 4.
   * So ψ ≡ 0, and Ĝ_{k₀}∘y° vanishes on the half-line {𝔪ω : 𝔪 ≥ R}.
6. **Conclusion.**
   * Take a subcone Γ″ with compact closure of directions in Γ′. The half-lines of step 5, over
     all ω ∈ Γ″ ∩ ℤⁿ, are dense in {p ∈ Γ″ : K(p) ≥ K₀}, with K₀ uniform by compactness. So
     Ĝ_{k₀}∘y° vanishes there, and by analyticity on a complex neighbourhood.
   * The differential of p ↦ y°(p) is 2πi(I + v∇t₀(p)ᵀ) + o(1), with kernel ℂv. So p ↦ y°(p) is
     a local biholomorphism from ℂⁿ/ℂv onto an open subset of X₀.
   * So Ĝ_{k₀} vanishes on an open subset of X₀, hence on the component of X₀ that carries the
     chart. This contradicts the choice of k₀, so G ∈ I(V). ∎

> **Corollary Z_E⁺′ (end-type multiple factors) [P].** Let R be a factor of Φ_d of multiplicity
> m ≥ 2 with a contact (Corollary E_V′), such that (c) fails for R: R^{m−j} ∤ Φ_{d−j} for some
> 1 ≤ j ≤ m − 1. Let E_ζ(σ) be the edge polynomial of the steepest edge of Theorem E⁺, formed with
> the coefficients c_{j,a}(ζ) at a contact ζ. Suppose that at generic contacts E_ζ has a simple
> root and the TRI zero is non-degenerate. Then the exponential points of V are Zariski dense.

*Proof.* We list the changes to Theorem E⁺, Proposition E⁺_V and Theorem Z_E⁺.
* **The chart.** At a contact ζ, write the X-part of the KGER point as
  y = Kζ + sv + O(log K).
  * Then Φ(y) − x = Σ_{j,a} K^{d−j−a}c_{j,a}(ζ)s^a + (α-terms), exactly as in step 2 of Theorem
    E⁺ with K in place of |p|.
  * Lemma E is algebraic and holds for complex R with ∂_vR ≢ 0. So θ* > 0, and s = K^{θ*}σ with
    E_ζ(σ) = 0. The α-terms lie below the steepest edge, as in Proposition E⁺_V.
  * The end is reached through Re(Kω₀) → −∞, not through Im σ, so every root σ₀ can be used.
  * Rouché in (σ, t) at the isolated zero (σ₀, t₀) of (E_ζ(σ), L^{(v′)}(ζ, t)) gives the points.
    By the argument of Lemma 2 of `DENSITY_EM.md`, there is one over every lattice point of an
    open cone in ℤⁿ/ℤv.
* **Density.** The proof of Theorem Z_E⁺ applies with u = e^{Kω}, which satisfies |u| ≤ e^{−cK}.
  The approximants solve the truncated system near (σ₀, t₀). The map from lattice points to
  approximants is a local biholomorphism onto an open subset of X, as in Lemma 3 of
  `DENSITY_EM.md`. ∎

*Remarks.*
* **Why freeness enters.** Theorem ND is the non-product replacement for the freeness of W in
  Lemma A of `DENSITY_CURVE.md`.
  * For a product, the s-projection of a ray curve runs along the free curve W, so (ND) is
    automatic.
  * For a non-product, each ray curve runs along varying fibres, and only the whole family of
    rays sees that V is free.
* **What changed at the aligned resonances.** RD_K needed (ND), an infinite list of conditions
  (one for each ray and each μ), and §7a flagged the rational linear factors as an aligned
  resonance. Corollary DR reduces this to (Q), a single first-order non-vanishing (S₁ ≠ 0 suffices),
  and (OP3), a genericity condition on lattices.
* **What §7i leaves.**
  * Charts of types (iii) and (iv) of Theorem LS_V′, where the leading position moves with the
    offset, so (OP2) fails.
  * The weakly special degeneracy where (Q) fails, and failures of (OP3).
  * At E⁺_V points, nothing of this kind is needed (Theorem Z_E⁺), except a simple root of the
    edge polynomial.
  * Density at Rouché charts of multiplicity ≥ 2 and at the non-degenerate charts of §7g is
    covered only where those sections say so.
* **Status.** [P]. Theorem ND uses Ax's theorem, a dimension count with upper semicontinuity of
  fibre dimension, and freeness. (OP3) and (Q) are hypotheses, with their failure modes described
  above. Theorem Z_E⁺ uses the implicit function theorem and the asymptotics of convergent
  series in two variables (1/K, log K). No new numerical check: the input of step 2 of Theorem ND
  (σ_X non-constant along the rays, so s^q varies) is visible in Example B, where K|y₁ + κ| stays
  at 0.0431.

## 8. Numerical checks

Scripts in `num/`, each with its `.out`: `curve_fibres_check.py` (Examples A, B: edge charts),
`kadic_cell_check.py` (Example C: cell charts, e = 2), `kz_check.py` (Example D: zero chart),
`lsv_check.py` (Example E: skeleton chart with coupling), `nonschon_check.py` (Example F:
Rouché edge chart at a non-schön point, §7f), `noncis_check.py` (Example G: ownership of
chart points without (CI), §7g), `kzcluster_check.py` (Example H: zero chart at a non-simple
cluster, §7h), and `lsvcancel_check.py` (Example I: the cancellation case A = 0, B ≠ 0 of LS_V,
§7h).

Both examples have n = 3 and d = 2, and neither is a product. In both the top-degree limit fibre
T₁(ξ₀) is empty, so Theorem GK says nothing.

**Procedure.** For each K₀ ∈ {10², …, 10⁶, 10⁸}, take a box of lattice points p around K₀ξ₀
(27 in Example A, 75 in Example B). Put K := p·ξ₀/|ξ₀|² and δ := p − Kξ₀.
* Form the prediction y_pred = 2πip + a·log K + log t of Corollary EK, with t on the initial
  orbit fixed by ℓ·(2πiδ + log t) + c = 0.
* Run Newton on the full system (Φ(y) − x, G₂(y, e^y), G₃(y, e^y)) from y_pred, with rows scaled
  by their natural sizes, at 60 digits.

**Example A (irrational direction).**
* Φ = y₁² + y₂² − y₃² + φ·y + c₀ − x, G₂ = s₂ − y₂s₁ − 1, G₃ = s₃ − y₃s₁ − 1, and
  ξ₀ = (1, √2, √3), so ℓ = 2(1, √2, −√3).
* T(ζ₀) has the vertex (−1, 0, 0) and the rays (1,1,1), (−1,0,0), (0,−1,0), (0,0,−1).
* ℓ^⊥ crosses it transversally twice:
  * at a = (−1, 0, −1/√3) on the ray (0, 0, −1) (chart 1). The orbit is
    t = (−1/ζ₃, 1 − ζ₂/ζ₃, λ⁻¹), with gap η = 1/√3;
  * at a = (−1, 0, 0) + κ₁(1, 1, 1), κ₁ = 1/(1 + √2 − √3) (chart 2). The orbit is
    t = λ(1, ζ₂, ζ₃).
* **Result.** All 162 runs (two charts, six values of K₀, 27 points each) converge, with
  relative residuals ≤ 5·10⁻⁴⁶.
  * Chart 1: K^{1/√3}·|y* − y_pred| decreases to 0.44 (0.88 at K = 10², 0.44 at K = 10⁸).
  * Chart 2: K|y* − y_pred| stays between 50 and 76, consistent with the O((log K)²/K) bound.
    K|y* − y_pred|/(log K)² decreases from 2.4 to 0.22.
  * The offsets |δ| range up to 2.1, and every lattice point in the box carries a point.

**Example B (rational direction, omitted coincidence value).**
* W₀ := {(e^{−κ}(1 + t)/t, t, 1 + bt + t²)} is a free curve on which s₁ omits e^{−κ}.
* V := {(y, s) : (s₁/y₂, s₂/y₂, s₃/y₃) ∈ W₀} and Φ = (y₁ + κ)(y₂ + βy₃) + c₀ − x, with β ∉ ℝ.
  Explicitly:
  * G₂ = s₁s₂ − e^{−κ}y₂(y₂ + s₂);
  * G₃ = y₂²s₃ − y₃(y₂² + by₂s₂ + s₂²).
* S = y₁ and q = e₁. The coincidence value e^{−c/λ} is e^{−κ} for every ξ₀ ∈ q^⊥. So for the
  product X × W₀, Corollary K2 fails at every ξ₀, and Theorem LS⁺ is needed.
* For V, T(ζ₀) = Trop(W₀) + (1, 1, 1), and q^⊥ crosses the ray (−1, 0, 0) at a = (0, 1, 1). The
  predicted points are y₁ = −κ, s₂ ≈ −y₂ and s₃ ≈ (2 − b)y₃.
* We used ξ₀ = (0, 2, 3), with p₁ ∈ {−1, 0, 1} and (p₂, p₃) in a 5 × 5 box.
* **Result.** All 450 runs converge, with relative residuals ≤ 10⁻⁴⁵.
  * K|y* − y_pred| grows slowly, from 1.6 to 2.6, consistent with an O(log K/K) error.
  * K|y₁* + κ| = 0.0431 is constant, which is the O(1/K) correction from Φ.

**Example C (e = 2, real X; `num/kadic_cell_check.py`, output `.out`).**
* n = 4. X = {Q₁ + φ₁·y + c₀₁ = 0, Q₂ + φ₂·y + c₀₂ = 0} with Q₁ = y₁² + y₂² − y₃² and
  Q₂ = y₄² − y₁² − 2y₂².
* ξ₀ = (1, √2, √3, √5), so L is real of rank 2 and (I) holds.
* The fibres are the plane W₀ = {σ₃ = 1 + σ₁ + σ₂, σ₄ = 1 + ασ₁ + βσ₂} twisted by σ₃ = y₃s₃:
  G₃ = y₃s₃ − 1 − s₁ − s₂ and G₄ = s₄ − 1 − αs₁ − βs₂.
* The K-adic tropical surface is (0, 0, −1, 0) + Trop(W₀), a shifted Bergman fan of U_{3,5}. It
  does not contain 0, so T₁(ξ₀) = ∅ and Theorem GK says nothing.
* The script runs over the 20 maximal cones and finds four transverse crossings with ker L, at
  a ≈ (−1.73, 0, −1, −0.77), (−1.13, 1.90, 0.90, 1.90), (0, −1.22, −1, −1.55) and
  (15.2, 6.64, 14.2, 15.2).
  * At each, the initial forms of G₃ and G₄ cut out a 2-dimensional orbit transversally. The
    script checks rank 2, and that the kernel is spanned by the cell's directions.
* For every lattice point p of a 3⁴ box around K₀ξ₀ (81 points), it solves the 2 × 2 limit
  system on the orbit and runs Newton on the full 4 × 4 system.
* **Result.**
  * First three crossings: Newton converges at every point and every K₀ from 10² to 10⁸, with
    relative residuals ≤ 8·10⁻⁴⁶. K·dev/(log K)² decreases to 0.61, 0.68 and 0.078 at K = 10⁸.
    All 81 points lie within distance 1 of the prediction from K₀ = 10³ on for the first two
    crossings (72 and 78 of 81 at K₀ = 10²), and from 10² on for the third.
  * Fourth crossing: the K-adic weights are about 15, so the error constant (|a|·log K)²/K is
    large. All 81 points pass from K₀ = 10⁶ on (75 of 81 at 10⁴, none below), with relative
    residuals ≤ 7·10⁻³⁵ at 60 digits. This is pre-asymptotic behaviour, consistent with the
    O((|a| log K)²/K) error. The deviation at K = 10⁸ is 2.4·10⁻⁴.

**Example D (zero chart, Theorem KZ; `num/kz_check.py`, output `.out`).** This is a check of
the mechanism only, so n = 2.
* Φ = (y₁ − w*)y₂ + c₀ − x and G = s₁s₂y₂ − e^{w*}(s₂y₂ + y₂ − s₂²), so the fibre is the graph
  s₁ = e^{w*}(1 + 1/s₂ − s₂/y₂). Take q = e₁ and ξ₀ = (0, 1).
* The K-adic curve has vertices (0, 0) and (0, 1) on q^⊥, joined by an edge inside q^⊥. There is
  no transverse crossing.
* Both vertex curves, s₁ = e^{w*}(1 + 1/λ) and s₁ = e^{w*}(1 − λ/ζ₂), omit e^{w*}. So this is the
  residual case (R), and Theorem GKK's limit system is degenerate on the edge.
* f = 1/s₂ − s₂/y₂ has the simple zeros s₂ = ±√y₂ at the position (0, 1/2), with ν = 1/2. They
  are K-adically simple.
* **Result.** For both signs, p₁ ∈ {−1, 0, 1} and K = p₂ from 10² to 10⁸, all 36 runs converge
  to the predicted point y = (w*, 2πip₂ + ½·log K + log(±√ζ₂)), with relative residuals
  ≤ 3·10⁻⁴⁵.
  * K^{1/2}|y* − y_pred| settles at 0.161, which is the K^{ν−1} rate of Theorem KZ's step 3.
  * K|y₁* − w*| = 0.128 = |x − c₀|/2π is the O(1/K) term σ_X.
* For the product X × W_c (y₂ frozen at c), s₁ takes e^{w*} at s₂ = ±√c, so that product is not
  in (R). The non-product has its zero at a K-adic position, where only Theorem KZ sees it.

**Example E (skeleton chart with coupling, Theorem LS_V; `num/lsv_check.py`, output `.out`).**
* n = 3, q = e₁, ξ₀ = (0, 1, 3) and r := ξ₂/ξ₃. Φ = (y₁ + κ)(y₂ + βy₃) + c₀ − x, so w* = −κ.
* The fibre is W₀ twisted by (1, y₂, y₃) (vertex (0, 1, 1) on q^⊥, as in the remark on (R)), plus
  a coupling term that vanishes along the real direction itself:
  s₁ = e^{−κ}(1 + y₂/s₂) + γe^{−κ}(y₂ − ry₃)/y₂ and s₃ = y₃(1 + bs₂/y₂ + s₂²/y₂²).
* On the K-adic leading fibre the coupling term vanishes, so e^{w*} is omitted over 𝕂 and there
  is no zero chart. Along the edge in direction (0, 1, 2), f = Kζ₂/s₂, so k = 1 and a* = (0, 2, 3).
* The coupling is 𝔩(Z) = γ(Z₂ − rZ₃)/ζ₂, so A = γ(2 − 3r)/ζ₂ ≠ 0: case (i). The prediction is
  s₂ ≈ −y₂²/(γ(2 − 3r)·log K) ~ K²/log K. A product-style prediction that ignores the coupling
  would give s₂ = y₂/σ_X ~ K².
* For each (p₂, p₃) in a 5 × 5 box and K₀ = 10², …, 10⁸, the script solves the self-consistent
  leading-order balance and runs Newton on the full system.
* **Result.** All 125 runs converge, with relative residuals ≤ 5·10⁻⁴⁶, to distinct points, one
  per lattice point.
  * The distance to the coupled leading-order balance times K/log K decreases from 0.44 to 0.16.
  * The ratio to the product-style prediction decreases from 0.018 to 0.0125, like 1/log K.
  * log|s₂| − 2 log K follows log(4π²/|γ|) − log log K.
* An earlier version of the check used a direction with 2 − 3r = −0.12. There the log K term is
  comparable to the log log K and O(1) terms up to very large K, so the pure asymptotic formula
  is not yet accurate, although the scaling was already visible.

**Example F (non-schön edge, Theorem TR°(2); `num/nonschon_check.py`, output `.out`).**
* n = 3, Φ = S + φ·y + c₀ with S = y₁² − 1.5y₂² + 0.5y₃², and ξ₀ = (1, 1, 1), so ℓ = (2, −3, 1).
* G₂ = y₂(s₁ − 1)² − s₂ and G₃ = s₃ − y₃s₂ − 1. The fibre over y is the rational curve
  μ ↦ (1 + μ, y₂μ², 1 + y₃y₂μ²).
* Trop(𝒞) has the vertices (0, −1, 0) and (0, 1, 2), joined by an edge of direction w = (0, 1, 1)
  and weight 2, on which s₁ = 1 + μ with 0 < val μ < 1.
  * In the interior of that edge the initial form of G₂ is ζ₂(t₁ − 1)². So in_a(𝒞) is the orbit
    {t₁ = 1, t₃ = ζ₃t₂} with multiplicity 2, and (TR)(iii) fails.
  * (iii°) holds: Γ_a is that orbit, and E_O = ∅.
* ℓ^⊥ crosses the edge transversally at a = (0, 1/2, 3/2), with ℓ·w = −2. Theorem TR°(2) predicts
  m_O = 2 points over every lattice point near Kξ₀.
* In the annulus coordinate μ̂ := K^{1/4}(s₁ − 1) the limit equation ℓ·(2πiδ + log t) + c = 0
  fixes μ̂², and the two points are ±μ̂, with t = (1 + K^{−1/4}μ̂, ζ₂μ̂², ζ₂ζ₃μ̂²). So the predicted
  error is O(K^{−1/4}).
* **Result.** For K₀ = 10², 10³, 10⁴, 10⁶, 10⁸ and the 27 lattice points of
  round(K₀ξ₀) + {−1, 0, 1}³, Newton at 50 digits from each of the two predicted points converges,
  with relative residuals ≤ 10⁻⁴⁰. The two sheets are distinct at every lattice point.
  * K^{1/4}·(maximal deviation) is 1.69, 1.15, 1.04, 1.014, 1.012, so the error is ≍ K^{−1/4}.
  * The 27 lattice points fall into 15 classes modulo w, and there are exactly 30 distinct
    points, two per class. Lattice points that differ by a multiple of w carry the same points.

**Example G (ownership without (CI), Proposition C2_K; `num/noncis_check.py`, output `.out`).**
* n = 3, Φ = S + φ·y + c₀ with S = y₁² + y₂² − y₃², and ξ₀ = (−1, √2, √3), so
  ℓ = (−2, 2√2, −2√3).
* The fibre condition is that w := (s₁/y₂, s₂/y₂, s₃/y₃) lies on W := {(1 + μ³, 1 + μ⁴, 1 + μ⁵)}.
  * With x := w − 1, I(W) is generated by the three 2 × 2 minors g₁ = x₂² − x₁x₃,
    g₂ = x₁³ − x₂x₃ and g₃ = x₃² − x₁²x₂, and no two of them suffice.
  * The square system (Φ, g₁, g₂) cuts out Z = V ∪ R, where R = {s₁ = s₂ = y₂} dominates X. So
    (CI) and (CI′) both fail.
* V's curve is (1, 1, 1) + Trop(W). The rays of Trop(W) are (3, 4, 5), (−1, 0, −1), (−1, 0, 0)
  (two), (0, −1, 0) (four) and (0, 0, −1) (four). R's curve is the line (1, 1, h).
* ℓ^⊥ crosses V's ray (1, 1, 1) + κ(0, 0, −1) and R's line at the same point a = (1, 1, h*), with
  h* = −(ℓ₁ + ℓ₂)/ℓ₃ ≈ 0.239.
  * There x₃ → −1, and the initial system of (g₁, g₂) is (x₂² + x₁, x₁³ + x₂), in the
    coordinates (x₁, x₂) = (t₁/ζ₂ − 1, t₂/ζ₂ − 1). The orbit coordinate is t₃.
  * Its zeros in the torus are four V-orbits (x₂⁵ = 1, x₂ ≠ 1, x₁ = −x₂²) and one R-orbit
    (x₁ = x₂ = 0). All are transversal, with Jacobian determinants −5 and 1.
  * The fifth root x₂ = 1 has t₁ = 0. It is the double puncture μ = −1 of W.
* For K₀ = 10², 10³, 10⁴, 10⁶, 10⁸, each of the 27 lattice points round(K₀ξ₀) + {−1, 0, 1}³ and
  each of the five orbits, the script runs Newton at 50 digits on the square system (Φ, g₁, g₂),
  starting from the prediction of Corollary EK.
* **Result.** All 675 runs converge, with residuals ≤ 10⁻³⁵.
  * On the four V-orbits the solutions satisfy the third generator, |g₃| ≤ 2·10⁻³⁸. So they lie
    on V.
  * On the R-orbit they satisfy x₁ = x₂ = 0 up to 10⁻⁴², that is s₁ = s₂ = y₂, and |g₃| ≈ 1.
    So they lie on R and not on V.
  * The deviation from the prediction decreases from 0.1 at K = 10² to 5·10⁻⁷ at K = 10⁸, and
    K^{1−h*}·dev decreases from 3.3 to 0.6. This is consistent with an error O(K^{−(1−h*)} +
    log K/K).

**Example H (non-simple zero cluster, Theorem KZ′; `num/kzcluster_check.py`, output `.out`).**
* n = 2, q = e₁, ξ₀ = (0, 1). Φ = (y₁ − w*)y₂ + c₀ − x, so σ_X = (x − c₀)/y₂.
* The fibre is s₁ = e^{w*}(1 + f) with f = (1/s₂)(1 − s₂²/y₂)² + β(1 − s₂²/y₂)/y₂.
* Inside q^⊥, val f rises from the crossing vertex (0, 0) to the kink value 1/2 at a = (0, 1/2),
  and falls again until (0, 2/3).
  * Both vertex curves omit e^{w*}, so this is the residual case (R).
  * At the kink the reduction of f has double zeros at λ := s₂/√y₂ = ±1. The β-term splits each
    into two simple zeros at distance ≍ K^{−1/2}, each with ν = 1. So Theorem KZ applies to none of
    them.
* Theorem KZ′ (kink value 1/2 < 1; the Newton polygon has the points (0, 1), (1, 1), (2, 1/2),
  so m₁ = 2) predicts two points per cluster, with ±4μ²/√y₂ = σ_X, so |μ| ≍ K^{−1/4}.
* **Result.** For K = 10², …, 10¹⁰, Newton at 50 digits gives four distinct points for every K,
  with relative residuals ≤ 10⁻⁴².
  * K^{1/4}|μ| settles at 0.360, and K^{1/2}|μ − μ_pred| at 0.0997. So the relative error is
    O(K^{−1/4}).
  * The O(K^{−1/2}) correction equals half the cluster separation (0.1995·K^{−1/2}): the two points
    are centred at the midpoint of the cluster.
  * The points lie at 180 times the cluster size at K = 10⁸ (570 at 10¹⁰), far outside it.

**Example I (cancellation case A = 0, B ≠ 0, Theorem LS_V′(iii); `num/lsvcancel_check.py`,
output `.out`).**
* This is Example E with ξ₀ = (0, 2, 3). Then r = 2/3, so the coupling coefficient
  A = γ(2 − 3r)/ζ₂ vanishes, while B = −γ/3 ≠ 0.
* With s₂ = K²e^u, the balance is ζ₂²e^{−u} − (γ/3)u + C(p) = 0, with
  C(p) = γ[2πi(p₂ − (2/3)p₃) − (2/3)log(ζ₃/ζ₂²)] − S.
* For each lattice point of a 5 × 5 box in (p₂, p₃) and the branches m = 1, 2, the script finds
  the zero u_m of Lemma EL and refines it by the self-consistent leading-order balance. It then
  runs Newton on the full system.
* **Result.** All 250 runs converge, to distinct points, with relative residuals ≤ 10⁻⁴⁰.
  * K·dev stays at 1.31 (m = 1) and 1.43 (m = 2).
  * |log s₂ − 2 log K − u_m| decreases like 1/K up to a logarithmic factor, to 7·10⁻⁸ at K = 10⁸.
  * log|s₂| − 2 log K stays at Re u_m. So s₂ ≍ K², with no log log K drift, unlike case A ≠ 0
    (Example E, s₂ ≍ K²/log K).

**What the check does and does not show.** It confirms the edge mechanism: there is a solution
over every lattice point, at the K-adic position, with the predicted error rates, in two cases
where the limit fibre is empty. It does not test vertex charts other than a = 0, which are
covered by `num/general_kronecker_check.py` for Theorem GK. It does not test Proposition E⁺_V or
Theorem E_V, whose ingredients have checks of their own (`eplus_check.py`, `kger_check.py`).

## 9. What this settles, and what is left

* **The assembled statement** for e ≤ 1, with its case analysis checked end to end and the list
  of what is left, is Theorem M1 of `ASSEMBLY_E1.md`.
* **Settled at paper level.** Existence for V with curve fibres under (TR°) for some admissible
  system (§7f), outside (R°) and (NF). (CI) is not needed (§7g), except at Rouché charts and
  multiple roots when (CI′) fails.
  * Lemma D still organises the cases, because it concerns X alone.
  * What changes is the role of the fibre. The single curve W becomes the K-adic tropical curve
    of the fibre together with its initial degenerations.
  * The proofs of Theorems K, K_S and E⁺ transfer, with Lemma X in place of Lemma H's sign
    argument.
* **Left for curve fibres.**
  * What is left of (R) after Theorem R (§7h): the higher-order cancellation (E1) and the
    coincidence (E2).
    * (E1) means that the first-order balance cancels at the lattice point, for instance when
      𝔩_lin = 0 and S₁ = 𝔩₀. There the next order decides, and it needs the polynomial
      structure of the target at that order.
    * (E2) means that −C(δ′) is an omitted value of the kink function.
  * Degenerate K-adic data after §7f.
    * (iii°) failing for every admissible system: the coupled cases, where the initial
      degenerations of the fibre over X move along H.
    * (NF), and coefficients whose leading term on X still moves along H.
    * Non-schön initial degenerations, bad generators, non-free 𝒞 outside (NF), and
      coefficients vanishing on a component of C_X are handled by Theorem TR°.
  * Density at initial components of multiplicity ≥ 2, which needs the annulus coordinate of
    the skeleton (§7f, remark after Theorem TR°).
  * For V failing (CI′): Rouché charts and charts at multiple roots, where the sheets of the
    window must be assigned to components (§7g).
  * Zariski density.
    * Irrational directions are done (Theorem ZI_KK, Corollary ZC).
    * Rational directions are done for rays satisfying (ND) (Corollary RD_K, §7e). By Theorem ND
      (§7i), for free V, (ND) holds on most rays of every offset-periodic chart under (OP3) and
      (Q). So the aligned resonances are done under these conditions (Corollary DR).
    * E⁺_V points and multiple end-type factors without (c) are done at simple roots of the
      edge polynomial (Theorem Z_E⁺, Corollary Z_E⁺′, §7i).
    * Left: failures of (OP3) or of (Q) (a weakly special degeneracy); the charts of LS_V′
      (iii)/(iv), whose leading position moves with the offset; and multiple roots of g or of the
      edge polynomial.
* **Fibres of dimension e ≥ 2.** See §7b: Theorem KC_e covers transverse crossings for real X.
  Left there: non-transverse crossings away from 0, the failure of Lemma X_e's recession
  conditions (i) and (ii), and complex X outside the dense case of Corollary EK_e(2).
* **Transfer to Bays–Kirby's setting** (as in `GENERAL_V.md` §6 and `END_ROUCHE_GENERAL.md` §5).
  Bays–Kirby need exponential points at K-generic parameters α of K-definable families V_α.
  * The hypotheses used here are Zariski-open or constructible in (α, ξ₀): (CI′) where it is
    used (§7g); (TR°) for an
    admissible system depending polynomially on α (the combinatorial type of the K-adic tropical
    variety is constant on a dense open set of parameters, and the lattice U, the dimension of
    Γ_a along in_a(𝒞) and the non-vanishing of det A are constructible there); the
    non-vanishing conditions (S1), (NC), the A of LS_V, and ν < 1 with K-adic simplicity; and
    (ND), a finite list of non-vanishing first-order coefficients.
  * So each holds at K-generic α as soon as it holds for one member of the family.
  * The choices of ξ₀ (irrational, or rational on q^⊥) and of the lattice rays are made after α
    is fixed, as in `GENERAL_V.md` §6.
* **For the conjecture.** Curve fibres (e = 1) are one stratum of A7. The strata e ≥ 2 outside the
  real-part regime remain open, and so do density at the degenerate charts. Nothing here proves
  Zilber's conjecture.
