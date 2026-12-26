# Exponential points on general varieties: the Kronecker mechanism beyond products

**Status.**
* **Theorem GK and Corollaries GK1, GK2** are proved at paper level. They use the
  implicit-function / Rouché argument of `KRONECKER.md` in n variables. Nothing here is
  machine-checked.
* **Theorem Z_GK1 (Zariski density)**, **Corollary D′_gen**, **Lemma H_e** and **Corollary GK3**
  are proved under hypotheses that are stated explicitly. Lemma H_e relies on two published
  results: Sturmfels–Tevelev on tropical pushforwards, and Bergman / Bieri–Groves on logarithmic
  limit sets.
* **Numerics** (`num/general_kronecker_check.py`, output in `general_kronecker_check.out`) confirm
  the predictions on three non-product varieties whose fibres move with y: curve fibres in ℂ³,
  surface fibres in ℂ⁵ (dense case), and surface fibres in ℂ⁴ over a real X (amoeba–plane case).
* **What this gives.**
  * For V with dim π₁(V) = n − 1 (curve fibres), the product theory carries over in both
    regimes: real directions at infinity (Kronecker) and none (exponential scale).
  * For dim π₁(V) ≥ (n + 1)/2, existence follows in the "dense" case, which is the generic case
    whenever X has real directions at infinity.
  * For e ≥ 2 and real X, an amoeba–plane lemma (Lemma H_e, §5) gives the needed intersection
    under a transversality condition at infinity.
* **Lemma E₂ for general V** (§5a) [P], new. Under (CI), near a real direction ξ₀, pushing θ off
  ξ₀ gives Theorem GER at a cone σ of the limit fibre's tropicalisation, as soon as no non-zero
  real vector of the row space of L(ξ₀) is ≥ 0 on σ. The proof is the product proof with a
  block-triangular Jacobian.
* **Curve fibres, completed for existence** (`CURVE_FIBRES.md`) [P], new. When the fibre
  coefficients have different y-degrees, T₁(ξ₀) can be empty. The K-adic tropical curve of the
  fibre then takes its place (Theorem GKK). Theorem PC_V gives existence for dim π₁(V) = n − 1
  under (CI) and a K-adic schön condition, outside one residual case.
* **What it does not give.** The case 2 ≤ dim π₁(V) ≤ n/2 in general: mixed real/complex
  structure, non-transversal tropical intersections, and an isolatedness condition (§5) remain
  open.
  * *Update (`BOUNDARY_EAC.md`) [P, conditional on Gallinaro's Theorem 8.8].* Condition (c) of
    Theorem GK is exponential-algebraic closedness for ker L × T₁(ξ₀), a linear space times a
    variety, which Gallinaro proved.
  * So GK applies at ξ₀ as soon as L∘dlog is étale somewhere on a reduced e-dimensional component
    of T₁(ξ₀) satisfying (a), and the row space of L contains no rational vector. Otherwise one
    coincidence condition decides (Corollary GG, Proposition BR).
  * Mixed subgroups, non-transversal intersections and the isolatedness (b′) are thereby
    settled for existence.

## 1. Setting: V near a real direction at infinity looks like a product

* **The variety.** V ⊆ ℂⁿ × T, with T = (ℂ^×)ⁿ, is irreducible of dimension n. X := closure of
  π₁(V) has codimension e, so the generic fibre V_y ⊆ T has dimension e. Write d₁, …, d_e for the
  degrees of the Φ_k below, and D_j for the y-degree of G_j.
* **(CI) Complete intersection hypothesis.** V = Z(Φ₁, …, Φ_e, G_{e+1}, …, G_n), with Φ_k ∈ ℂ[y]
  and G_j ∈ ℂ[y, s^{±1}]. The Φ_k cut out X; the G_j cut out the fibres.
  * Without (CI), everything below still produces exponential points of Z(Φ, G). They lie on
    those components whose closure at infinity contains the limit points named.
  * *Update (`BOUNDARY_EAC.md` §8.2, Proposition C2).* This is now a theorem. Take V to be a
    component of a generic complete intersection, and use V's own limit fibre
    T₁^V(ξ₀) = {τ : ([iξ₀], τ) ∈ V̄}. At a point where (a) holds, the closure of Z(Φ, G) is
    smooth, so the points produced lie on V. So (CI) is not a restriction.
* **Real direction at infinity.** A vector ξ₀ ∈ ℝⁿ ∖ {0} with Φ_{k,top}(ξ₀) = 0 for all k. That
  is, iξ₀ lies in the asymptotic cone C_X of X. At such a ξ₀ put:
  * L := the e × n matrix with rows ∇Φ_{k,top}(ξ₀), and c := (Φ_{k,d_k−1}(ξ₀))_k;
  * Euler gives **L ξ₀ = 0**;
  * the **limit fibre** T₁(ξ₀) := {τ ∈ T : G_j^top(ξ₀, τ) = 0 for j > e}, where G_j^top is the top
    y-degree part (coefficients in ℂ[τ^{±1}]);
  * h := L·log τ + c on the universal cover of T₁(ξ₀), and H := closure of Lℤⁿ in ℂ^e.

Near the points 2πiKξ₀ + O(1), V looks like (the affine tangent data of X at infinity) ×
T₁(ξ₀). For a product X × W, T₁ = W for every ξ₀, and this is `KRONECKER.md`.

## 2. The reduction theorem

> **Theorem GK.** Assume (CI), and let ξ₀ be a real direction at infinity of X. Suppose there
> are τ̃₀ over τ₀ ∈ T₁(ξ₀), and g* ∈ H, such that:
>   (a) near τ₀, T₁(ξ₀) is smooth of dimension e and cut out transversally by the G_j^top(ξ₀, ·);
>   (b) L∘dlog: T_{τ₀}T₁(ξ₀) → ℂ^e is an isomorphism (h is étale at τ̃₀);
>   (c) h(τ̃₀) + 2πi·g* = 0.
> Then V has infinitely many exponential points y = 2πip + log τ. Here p ∈ ℤⁿ lies within a
> bounded distance of the ray ℝ₊ξ₀, and τ → τ₀. More precisely, for every large K there is one
> with p·ξ₀/|ξ₀|² ∈ [K, K + T(ε)].

*Proof.*
1. **Normalised expansion.** Put y = 2πip + L₀ with L₀ = log τ, and p = Kξ₀ + δ. As in
   `KRONECKER.md` §2, using Φ_{k,top}(ξ₀) = 0 and Lξ₀ = 0:
   * Φ_k / (2πiK)^{d_k−1} = 2πi (Lp)_k + (L·log τ)_k + c_k + O((1 + |δ_⊥|² + |x|)/K);
   * G_j / (2πiK)^{D_j} = G_j^top(ξ₀, τ) + O((1 + |δ_⊥|)/K).

   Both hold uniformly for τ in a compact set. Only δ_⊥, the part of δ orthogonal to ξ₀, enters:
   moving p along ξ₀ just changes K. (Euler again: ∇_y G_j^top(ξ₀, τ)·ξ₀ = D_j G_j^top = 0 on T₁.)
2. **The limit system.** N_∞(τ; g) := (h(τ) + 2πig, G^top(ξ₀, τ)) is a square system in τ.
   * By (c), τ₀ is a zero for g = g*.
   * Its Jacobian at τ₀ has block rows L·diag(τ)^{−1} and ∂_τG^top(ξ₀, τ₀). By (a) and (b) it is
     invertible: on ker ∂_τG^top = T_{τ₀}T₁ the first block is injective.
3. **Kronecker.** As in `KRONECKER.md` §2, step 2: for every ε there is r(ε) such that for every
   K there is p with |Lp − g*| < ε, with |δ_⊥| ≤ r(ε), and with p·ξ₀/|ξ₀|² ∈ [K, K + T(ε)].
   * When H is not discrete, approximate g* inside H.
   * When H is discrete, take g* exactly.
4. **Rouché / implicit function theorem.** The normalised system is N_∞(τ; Lp) + O(1/K). By
   step 2 and the inverse function theorem, N_∞(·; g) has a zero τ(g) near τ₀ for |g − g*| < ε.
   Rouché in n variables (or Newton–Kantorovich) then gives a zero of the full system within
   O(ε + (r(ε) + |x|)/K) of τ₀. ∎

So everything reduces to a question about the limit fibre: **does h(T̃₁(ξ₀)) meet −2πiH at an
étale point?**

## 3. Corollaries

### 3.1 Curve fibres (e = 1, dim π₁(V) = n − 1)

Here T₁(ξ₀) is a curve, h is a scalar function, and Lemma H of `KRONECKER.md` applies verbatim,
with W replaced by T₁(ξ₀).

> **Corollary GK1.** Let e = 1, and let ξ₀ be a smooth real direction at infinity (ℓ = L ≠ 0).
> Suppose T₁(ξ₀) has a reduced component that is free (not in a coset of a proper subtorus).
>   * If ℓ·ℤⁿ is not discrete, V has infinitely many exponential points.
>   * If ℓ = μq with q ∈ ℤⁿ primitive, the same holds when s^q takes the value e^{−c/μ} on that
>     component.

*Proof.* Lemma H (respectively Corollary K2) gives τ̃₀ with (c). h is non-constant, so one may
take τ₀ smooth and non-critical, which gives (a) and (b). ∎

*Revised in review, REVIEW.md #E4.* "One may take τ₀ smooth and non-critical" is right in the
dense case: Lemma H gives a relatively open arc of admissible values. In the rational case K2 the
admissible points {s^q = e^{−c/μ}} on the component form a finite set, and they may all be
singular or critical. The bullet is still true, because Theorem GK needs only an isolated zero
of the limit system: condition (b′) of §5, with multivariable Rouché. Every such point is
isolated in its h-fibre, provided h = μ·log s^q is non-constant on every component of T₁(ξ₀)
through it. That holds whenever T₁(ξ₀) has no component on which s^q is constant, e.g. when its
components through the point are free curves.

> **Theorem Z_GK1 (Zariski density).** Let e = 1 and Z(Φ, G) = V. Suppose Φ_top = λR, with
> R ∈ ℝ[y] having a factor R₁ of multiplicity one such that:
>   * dim Z_ℝ(R₁) = n − 1, and R₁ is not a rational linear form;
>   * for generic ζ ∈ Z(R₁), the limit fibre T₁(ζ) has a reduced free component, varying in an
>     irreducible family 𝒯′ → Z(R₁).
> Then the exponential points of V are Zariski dense in V.

*Proof.*
* **Good directions are Zariski dense.** By the Baire argument of `KRONECKER.md` §5, the smooth
  real ξ₀ ∈ Z(R₁) with ℓ·ℤⁿ dense and a free limit fibre form a set U, Zariski dense in Z(R₁).
* **Limit points.** For ξ₀ ∈ U, the admissible τ₀ form an infinite subset of the curve
  T₁′(ξ₀), the image of a real-analytic arc. So the limit points ([iξ₀], τ₀) of exponential
  points are Zariski dense in every fibre of 𝒯′ over U.
* **Their closure.** The preimage of a Zariski-dense subset of the base of a dominant map from
  an irreducible variety is Zariski dense. So the limit set is Zariski dense in 𝒯′, which has
  dimension (n − 2) + 1 = n − 1.
* **Conclusion.** A proper closed 𝒵 ⊊ V meets the boundary at infinity in dimension ≤ n − 2. ∎

### 3.2 The dense case (any e, n ≥ 2e + 1)

> **Corollary GK2.** If Lℤⁿ is dense in ℂ^e, then **every** τ₀ ∈ T₁(ξ₀) satisfying (a) and (b)
> gives exponential points. So V has infinitely many exponential points as soon as T₁(ξ₀) has an
> e-dimensional reduced component on which L∘log is generically étale.

Density of Lℤⁿ in ℂ^e ≅ ℝ^{2e} requires the real-linear map L: ℝⁿ → ℂ^e to be onto, so
n − 1 ≥ 2e (recall Lξ₀ = 0). For complex (non-real) X this is the generic situation:
* The real points of C_X are cut out by 2e real equations, so they form a semialgebraic cone of
  expected dimension n − 2e.
  * It is non-empty, for instance, when all d_k are odd and n ≥ 2e + 1: the map from S^{n−1} is
    odd, so Borsuk–Ulam applies.
  * In general it is non-empty on an open set of coefficients.
* Lℤⁿ fails to be dense only when some real functional maps Lℤⁿ into ℤ. As ξ₀ varies over the
  real points of C_X, this happens on a countable union of proper analytic subsets, unless L has
  rational structure throughout.

So: **for V with dim π₁(V) ≥ (n + 1)/2 whose X has a real direction at infinity with
non-degenerate data, exponential points exist.**

~~Zariski density in the dense case is **not** proved. The limit-set argument gives only
dimension (n − 2e − 1) + e < n − 1 when C_X has few real points. A second-order version of the
argument of `KRONECKER.md` Theorem Z_E is the natural tool; I have not carried it out.~~
*Update (`DENSITY_IRRATIONAL.md`, Theorem ZI).* Zariski density holds at any real direction ξ₀
whose coordinates are ℚ-linearly independent, given (a) and (E) at a generic point of a component
of V's limit fibre. That covers complex X. The argument replaces the limit-set count with an
expansion in ε = 1/K, whose coefficients vanish on a maximal totally real submanifold of the
limit problem.

## 4. No real directions at infinity: the exponential scale (e = 1)

> **Corollary D′_gen.** Let e = 1 and C_X ∩ iℝⁿ = {0} (Φ_top has no real zeros). Let v ∈ ℤⁿ be
> primitive, and suppose that for some θ ∈ ℝⁿ ∖ ℝv the leading system of
> `END_ROUCHE_GENERAL.md` (Theorem GER, σ = ℝ₊v) has an isolated solution (ω₀, τ′₀). (The
> condition θ ∉ ℝv costs nothing: isolated solutions persist when θ is perturbed.) Then the
> sign condition holds automatically, and V has infinitely many exponential points.

*Proof.* The first equation of the leading system is Φ_top(vω + 2πiθ) = 0, since Φ does not
involve s. If Re ω₀ = 0, then ζ = vω₀ + 2πiθ = i(v·Im ω₀ + 2πθ) lies in iℝⁿ and is nonzero,
since θ ∉ ℝv. It would then be a real direction at infinity of X, which is excluded. So
ω₀ ∉ iℝ, and for m = 1 GER needs only that, by its symmetry (ω, θ) ↦ (−ω, −θ). ∎

This is the general-V form of Corollary D′ (`PROP_D.md`). Its remaining hypothesis concerns the
τ′-part alone. For generic ζ ∈ C_X, the initial system of the fibre equations along v must have
an isolated solution. This holds, for example, when v is a ray of the tropical curve of T₁(ζ) and
the G_j^top(ζ, ·) form a tropical basis.

**Curve fibres, summary.** Let dim π₁(V) = n − 1. If X has a real direction at infinity, use
GK1. If not, use D′_gen. The residue is the same kind as in `KRONECKER.md` Theorem P: rational
(discrete) real directions with a coincidence condition, and degenerate positions of the limit
fibre. This parallels the product theory, but the transfer is not complete:
* ~~Lemma R's "only real hyperbolic forms are blind" has no proved analogue yet;~~ *settled for
  existence under TRI:* KGER's leading system along a ray of the fibre is block triangular, so
  the X-part alone decides, and Lemma R and Lemma D apply verbatim (`CURVE_FIBRES.md` §6);
* Theorem Z_E's density argument has not yet been transferred.

*Update (`CURVE_FIBRES.md`) [P].* The existence part of the transfer is done, outside one
residual case.
* Lemma D of `PRODUCTS_CURVE.md` concerns X alone and organises the cases.
* "Degenerate positions of the limit fibre" were the main gap. When the fibre coefficients have
  different y-degrees, T₁(ξ₀) can be empty. The right object is then the K-adic tropical curve
  of the fibre over y = 2πiKξ₀, of which T₁(ξ₀) is the initial degeneration at 0.
* Theorem GKK is Theorem GK at a point a of that curve with ℓ·a = 0. Where ℓ_ℝ^⊥ crosses an edge
  transversally, every lattice point near Kξ₀ carries an exponential point, with no Kronecker
  or coincidence condition (Corollary EK).
* Theorem E_V weakens D′_gen's hypothesis to dim Z_ℝ(Φ_d) ≤ n − 2. Corollary K_SV and
  Proposition E⁺_V cover multiple real factors.
* Theorem PC_V assembles these under (CI) and a K-adic regularity condition, which §7f of that note
  weakens to (TR°), with no schön condition (Theorem TR°). The residual case (R) is a rational
  linear factor whose coincidence values are omitted at every crossing vertex. Theorems KZ and
  LS_V (§§7c–7d there) and Theorem R (§7h) close it at the first order. Left is a
  higher-order cancellation.
* Density holds at irrational directions (Theorem ZI_KK, Corollary ZC) and along rays satisfying
  (ND) (Corollary RD_K). Rays failing (ND) and E⁺_V points are open.

## 5. The real case (e ≥ 2): an amoeba–plane lemma

When H is neither discrete nor all of ℂ^e, condition (c) is a real intersection problem. The
basic example is real X: then L is real up to row scalars, and H lies in a real e-dimensional
subspace.

Take L real (after dividing rows by scalars), Lℤⁿ dense in ℝ^e, and write c′ := Re c. Then (c)
splits into two parts:
* the imaginary part, L·arg τ + 2πLδ = −Im c, which can always be solved for δ ∈ ℝⁿ;
* the real part, **L·log|τ| = −c′**.

So the question is whether the **amoeba** Log|T₁| ⊆ ℝⁿ meets the affine subspace
{u : Lu = −c′}, of complementary dimension n − e.
* For e = 1 this is Lemma H.
* For e ≥ 2, the answer is yes under a transversality condition at infinity.

> **Lemma H_e (amoeba–plane).** Let T₁ ⊆ (ℂ^×)ⁿ be irreducible of dimension e. Let
> G: ℝⁿ → ℝ^e be real-linear and onto, with E := ker G. Suppose:
>   (i) Trop(T₁) ∩ E = {0}; and
>   (ii) some maximal cone σ of Trop(T₁) has span(σ) ∩ E = {0}.
> Then G∘Log|·|: T₁ → ℝ^e is **onto**. Every translate of E meets the amoeba of T₁.

*Proof.*
1. **Rational G.** Suppose E is a rational subspace, let S be the subtorus with Log|S| = E, and
   let χ: (ℂ^×)ⁿ → (ℂ^×)ⁿ/S ≅ (ℂ^×)^e. Then G∘Log|·| = Ḡ∘Log|χ(·)| for an invertible Ḡ.
   * Consider the pushforward of the tropical fan, (π_E)_*[Trop T₁]. Its weights are positive
     sums of lattice indices. By (ii) it is nonzero, so it is a positive multiple of [ℝ^e].
   * By Sturmfels–Tevelev (*Elimination theory for tropical varieties*, Thm 1.1), this
     pushforward equals deg(χ|_{T₁})·[Trop χ(T₁)]. So χ|_{T₁} is dominant, and its image
     contains a dense Zariski-open O ⊆ (ℂ^×)^e.
   * The real torus {w : Log|w| = Ḡ^{−1}c} is Zariski dense in (ℂ^×)^e: a Laurent polynomial
     vanishing on a product of circles is zero. So it meets O. That gives τ ∈ T₁ with
     G Log|τ| = c.
2. **Irrational G.** Conditions (i) and (ii) are open in E. So take rational G_m → G satisfying
   them, and τ_m ∈ T₁ with G_m Log|τ_m| = c.
   * If |Log|τ_m|| → ∞ along a subsequence, the directions Log|τ_m|/|Log|τ_m|| accumulate at a
     point w of the logarithmic limit set. By Bergman and Bieri–Groves (see Maclagan–Sturmfels
     §1.4), this set is Trop(T₁) ∩ S^{n−1}.
   * But G w = lim (c + (G − G_m)Log|τ_m|)/|Log|τ_m|| = 0, contradicting (i).
   * So τ_m stays in a compact subset of T₁, and a limit point τ* satisfies G Log|τ*| = c. ∎

For e = 1, (i) says G·v_P ≠ 0 for every puncture, and (ii) is automatic. Lemma H needed neither.
For e ≥ 2, (i) and (ii) hold for a generic (n − e)-plane E, since Trop(T₁) is a finite union of
e-dimensional cones.

> **Corollary GK3 (real case).** Let L = ΛG with Λ invertible diagonal, G real, Gℤⁿ dense in
> ℝ^e, and suppose ker G satisfies (i) and (ii) for T₁(ξ₀). Then condition (c) of Theorem GK
> holds at some τ₀ ∈ T₁(ξ₀). If moreover τ₀ is isolated in its h-fibre (b′), V has infinitely
> many exponential points.

Theorem GK only needs isolated zeros: multivariable Rouché works with positive local degree. So
(b′) can replace (b). I have **not** proved (b′) in general.
* h is generically finite here: near the end of T₁ along the cone σ of (ii), G∘dlog is
  injective.
* So (b′) fails only if the whole real e-dimensional set {G Log|τ| = −c′} lies in the proper
  analytic set of positive-dimensional h-fibres.
* For generic data it does not.

**The rational case.** If L is rational (H discrete), (c) asks for a point of T₁(ξ₀) with
χ(τ) = w*, where χ is the character map and w* = e^{−Λ^{−1}c} is a specific point. By step 1, χ is
dominant under (ii). So this holds unless w* lies in a proper Zariski-closed subset of
(ℂ^×)^e. That is a coincidence condition, as in Corollary K2. This is where the multiplicative
half of **rotundity** enters: (ii) is a tropical form of "T₁ meets cosets of complementary
subtori".

**What is still open for e ≥ 2:**
* ~~mixed subgroups H (part real, part complex);~~
* ~~failures of (i), where Trop(T₁) meets ker G;~~
* ~~the isolatedness (b′).~~

*Update (`BOUNDARY_EAC.md`, Theorem BG and Corollary GG).* All three are settled for existence.
Condition (c) at an étale point is exponential-algebraic closedness for ker L × T₁(ξ₀), and
Gallinaro's Theorem 8.8 gives it under two conditions:
* (E) L∘dlog is an isomorphism at one point of T₁, which is the rotundity of ker L × T₁;
* (F) the row space of L contains no rational vector.

In the real case of GK3, (F) is the density of Gℤⁿ in ℝ^e, so neither (i), (ii) nor (b′) is
needed. When (F) fails, Proposition BR reduces (c) to one coincidence condition for a character
map that is dominant by (E). This extends the "rational case" above, where dominance needed (ii).
What is left: (E) failing on every component, and coincidence values in the exceptional set.

## 5a. End charts near a real direction (Lemma E₂ for general V)

The perturbation argument of `PRODUCTS_SURFACE.md` §2a does not use the product structure,
only the fact that the X-equations involve y alone.

**Setting.**
* Assume (CI), and let ξ₀ be a real direction at infinity of X with L := L(ξ₀) of rank e.
* Let σ = cone(v₁, …, v_e) be a unimodular e-dimensional cone that is regular for G
  (`END_ROUCHE_GENERAL.md` §1). Write V_σ := (v₁ | … | v_e), with torus coordinates s = u^{V_σ}τ^E.
* Suppose τ₀ is a transversal zero of the G-part of GER's leading system at ζ = 2πiξ₀. That is,
  L_j(2πiξ₀, τ₀) = 0 for j > e, with ∂_τ(L_j)_{j>e} invertible at τ₀.
  * For a product this says τ₀ ∈ W̄ ∩ O_σ with W̄ transverse to O_σ.
  * In general it is a point of the boundary of the limit fibre T₁(ξ₀) over σ, at which the
    orders of y → ∞ and u → 0 do not interfere.
* Put R := (row space of L) ∩ ℝⁿ.

> **Lemma E₂ (general V).** Under the setting above, suppose LV_σ is invertible and no non-zero
> r ∈ R satisfies r·v_i ≥ 0 for i = 1, …, e. Then Theorem GER applies at σ, with θ arbitrarily
> close to ξ₀. So V has infinitely many exponential points.

*Proof.*
* The rows k ≤ e of GER's leading system are Φ_{k,top}(V_σω + 2πiθ). They do not involve τ.
* So at (ω, θ, τ) = (0, ξ₀, τ₀) the Jacobian in (ω, τ) is block triangular. Its diagonal blocks
  are (2πi)^{d_k−1}LV_σ and ∂_τ(L_j)_{j>e}, and both are invertible.
* The implicit function theorem gives, for θ = ξ₀ + η, an isolated solution with
  ω(η) = −2πi(LV_σ)^{−1}Lη + O(|η|²). This is read off from the X-rows alone, as for products.
* Steps 2–4 of Lemma E₂ in `PRODUCTS_SURFACE.md` §2a (the image of Im[(LV_σ)^{−1}L], Gordan's
  alternative, and a rational θ near ξ₀) then apply verbatim. ∎

*Remarks.*
* **Euler's constraint.** Lξ₀ = 0 gives dim R ≥ 2e − (n − 1).
  * For e = 1, R ≠ 0 means L is a complex multiple of a real vector. Then ±r is ≥ 0 on the ray,
    and Lemma E₂ applies only when L is not of that kind. This is the general-V form of Lemma
    D(b) of `PRODUCTS_CURVE.md`, and it fits §4 here.
  * For e = 2 the picture is that of surfaces: R = 0, or R = ℝr with the sign condition.
* **Relation to coincidences.**
  * If the row space contains no rational vector, Theorem GK with Gallinaro's theorem already
    gives points at ξ₀ (`BOUNDARY_EAC.md`, Corollary GG).
  * Lemma E₂ matters for rational coincidences whose value is omitted on T₁(ξ₀). There, by the
    argument of Lemma Q of `PRODUCTS_SURFACE.md`, an omitted value of s^q forbids sign changes of
    q on the 2-cones of Trop(T₁(ξ₀)). So q itself never helps in Gordan's condition.
  * Lemma E₂ helps when R contains further real vectors, and the e rays of a cone σ positively
    span R* after projection. That needs e ≥ dim R + 1, so it can help only for fibres of
    dimension e ≥ 2, with R = ℝq ⊕ (more) and e ≥ 3 if dim R = 2.
  * *Since then:* such a cone exists under a stable-intersection condition and a
    general-position condition (Lemma E_m(c), `PRODUCTS_SURFACE.md` §2a; with the fibre fan Σ for
    non-products).
  * For e = 2 with R = ℝq and w* omitted, Lemma E₂ is blind. The log-scale charts of
    `PRODUCTS_SURFACE.md` §4 are the product version of what is needed then.
* **Existence of a good σ.** For dim R = 1 with r vanishing on no ray of Trop(T₁(ξ₀)), the
  argument of Theorem E₂(b) of `PRODUCTS_SURFACE.md` works for a free component of T₁(ξ₀). It
  uses Tevelev completeness, freeness, and Cartwright–Payne connectivity.
* **Status.** [P]. The proof is the product proof with one extra block of the Jacobian. It has no
  numerical check of its own; `num/e2_check.py` checks the product case.
* *Since then (`SURFACE_FIBRES.md` §3, Theorem E₂_V).* The lemma also holds with the fibre fan Σ
  and Theorem KGER at the perturbed contact, under TRI there. This covers ends where GER's leading
  system at 2πiξ₀ has no solution. `num/e2v_check.py` checks an example of that kind.

## 6. What this means for the Bays–Kirby route

Bays–Kirby need EAC at K-generic points α of K-definable families. In the criteria above:
* the conditions (a), (b), freeness and reducedness of limit fibres, and the isolatedness in
  D′_gen are **Zariski-open** in (α, ξ₀, τ₀), so they transfer to K-generic α as in
  `END_ROUCHE_GENERAL.md` §5;
* **whether X_α has real directions at infinity is semialgebraic**, and non-discreteness of Lℤⁿ
  is comeagre in ξ₀. These two choose *which* mechanism applies (Kronecker, or the exponential
  scale), not *whether* one does: for e = 1, D′_gen covers the case of no real directions.

Status by e = n − dim π₁(V):
* **e = 0** (π₁ dominant): Brownawell–Masser; GER with σ = 0.
* **e = 1**: GK1 and D′_gen, as in §4. Residue: discrete real directions with coincidences, and
  degenerate limit fibres. *Update:* `CURVE_FIBRES.md` (Theorem PC_V) [P] gives existence under
  (CI) and (TR), outside the residual case (R), which is a rational linear factor of Φ_d with
  constant coincidence values omitted at every crossing vertex of the K-adic fibre.
* **e ≥ 2, n ≥ 2e + 1, complex X with real directions at infinity**: GK2 (existence only).
* **e ≥ 2, real X**: GK3, via Lemma H_e (existence, under (i), (ii) and (b′)).
* **e ≥ 2 otherwise**: GER on higher-dimensional cones, where the orthant sign condition is no
  longer automatic, and the amoeba problem of §5. Mantova–Masser settle dim π₁(V) = 1. The range
  2 ≤ dim π₁(V) ≤ n/2 remains the core difficulty.
* *Update (`BOUNDARY_EAC.md`, Corollary GG).* For every e ≥ 1, wherever X has a real direction at
  infinity ξ₀, existence follows from Gallinaro's theorem under (CI), (a), (E) and (F), or with
  one coincidence condition in place of (F).
* *Update (`CURVE_FIBRES.md` §7b) [P].* When T₁(ξ₀) is empty or degenerate (fibre coefficients of
  different y-degrees), Corollary GG has nothing to work with. The K-adic tropical variety of the
  fibre then gives cell charts (Theorem GKK_e). For real X, Theorem KC_e gives points over every
  lattice point near Kξ₀ wherever ker G crosses a maximal cell transversally, with no Kronecker
  or coincidence condition (Lemma X_e gives the crossing under recession conditions). The
  amoeba problem of §5 is subsumed. Without real directions at infinity (the real-part regime),
  see `FIBRE_FAN.md` and `FACE_KRONECKER.md`.

## 7. Numerics (`num/general_kronecker_check.py`)

**Procedure.** Each run has four steps:
1. choose τ₀ on the limit fibre;
2. choose p in a thin cylinder around the ray ℝ₊ξ₀, between K and K + T, with Lp ≈ −h(τ₀)/(2πi);
3. solve the *secondary* system h(τ) + 2πiLp = 0 on T₁(ξ₀) (giving σ₁);
4. run Newton on the *full* n × n system from there.

Then check at y independently, with s = exp(y), at 30 digits.

**Example A** (e = 1, n = 3; non-product, fibres are lines moving with y):
* Φ = y₁² + y₂² − y₃² + 3y₁ − 2iy₃ + 1 − x;
* G₂ = y₃(s₁ + 2s₂ − s₃ − 1) + y₁s₂ + s₁s₃ − 2;
* G₃ = y₃(s₁ − s₂ + 3s₃ − 2) + y₂s₁ + s₂ − 1;
* the limit fibre T₁(ξ₀) is a line in (ℂ^×)³ that depends on ξ₀;
* X is the quadric surface, so dim π₁(V) = 2: not Brownawell–Masser, not Mantova–Masser, not a
  product.

**Example B** (e = 2, n = 5, dense case):
* two complex quadrics with a real direction ξ₀ at infinity, plus three fibre equations of
  y-degree 1;
* random complex coefficients, seed 7;
* the limit fibre is a surface.

**Example C** (e = 2, n = 4, real X):
* two real quadrics through an irrational real direction ξ₀, with complex lower-order terms;
* two fibre equations of y-degree 1, with random complex coefficients (seed 11);
* L is real, so closure(Lℤ⁴) = ℝ² is not all of ℂ². The amoeba–plane intersection
  L Log|τ| = −Re c on the limit surface is found by Gauss–Newton. Lemma H_e guarantees it
  exists; (i) and (ii) hold for this generic plane.

**Results.** See `general_kronecker_check.out`.
* Example C: all 12 runs converged (2 amoeba–plane points, 2 values of x, 3 K ranges). Residuals
  are ≤ 10⁻²⁵ and the Kronecker mismatch in ℝ² is ε ≈ 10⁻². |τ* − τ(σ₁)|·K/|δ_⊥| lies between
  3.5 and 11, except for one pre-asymptotic run at K ≈ 740, where it is 41.
* All 48 runs converged: ξ₀ at two angles (A), two starting points each, three values of x (A)
  or two (B), three K ranges each. The effective K ranged from about 2·10² to 2.5·10⁴.
* Residuals at the exponential point are ≤ 10⁻²² relative to K^{degree}.
* The distance from the secondary prediction to the true solution satisfies
  |τ* − τ(σ₁)|·K/|δ_⊥| = O(1): between 0.5 and 6.4 except for x = 500. There it reaches about
  100 while |x|/K is not yet small, matching the O((|δ_⊥| + |x|)/K) error term.

## 8. Next steps

*Update.* The range 2 ≤ dim π₁(V) ≤ n/2 is analysed in `LOW_PROJECTION.md`. For complex X it
reduces to whether Re(C_X) meets the fibre fan (Theorem R), proved for odd degree in the top case
(Theorem OD) and open in general (Conjecture RI).


1. ~~**The rest of §5** (e ≥ 2): mixed subgroups H, non-transversal intersections at infinity, and
   the isolatedness (b′).~~ *Done for existence (`BOUNDARY_EAC.md`).* What is left is (E) failing
   everywhere and rational coincidences.
2. **Zariski density in the dense case**: a second-order form of Theorem Z_E.
3. **A Lemma R for general V.** Characterise the V for which GER fails on every exponential cone;
   for products these are exactly the real hyperbolic top forms.
4. **Drop (CI).** Work with the scheme-theoretic limit fibre of the closure of V at infinity.

*Update after the review:* for e ≥ 2 with no real directions at infinity, `FIBRE_FAN.md` gives
existence for a.e. linear position (Theorem G_V). It uses GER with K-adic boundary coordinates
(Theorem KGER), because GER's bounded ansatz fails when the fibre coefficients have different
y-degrees.
