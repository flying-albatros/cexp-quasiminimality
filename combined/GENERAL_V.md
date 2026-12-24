# Exponential points on general varieties: the Kronecker mechanism beyond products

**Status.**
* **Theorem GK and Corollaries GK1, GK2** are proved at paper level. They use the
  implicit-function / Rouché argument of `KRONECKER.md` in n variables. Nothing here is
  machine-checked.
* **Theorem Z_GK1 (Zariski density)** and **Corollary D′_gen** are proved under hypotheses that
  are stated explicitly.
* **Numerics** (`num/general_kronecker_check.py`, output in `general_kronecker_check.out`) confirm
  the predictions on two non-product varieties whose fibres move with y: one with curve fibres
  in ℂ³, and one with surface fibres in ℂ⁵.
* **What this gives.**
  * For V with dim π₁(V) = n − 1 (curve fibres), the product theory carries over in both
    regimes: real directions at infinity (Kronecker) and none (exponential scale).
  * For dim π₁(V) ≥ (n + 1)/2, existence follows in the "dense" case, which is the generic case
    whenever X has real directions at infinity.
* **What it does not give.** The case 2 ≤ dim π₁(V) ≤ n/2 without such structure. The
  "intermediate" cases reduce to an amoeba-intersection problem (§5) that I could not solve.

## 1. Setting: V near a real direction at infinity looks like a product

* **The variety.** V ⊆ ℂⁿ × T, with T = (ℂ^×)ⁿ, is irreducible of dimension n. X := closure of
  π₁(V) has codimension e, so the generic fibre V_y ⊆ T has dimension e. Write d₁, …, d_e for the
  degrees of the Φ_k below, and D_j for the y-degree of G_j.
* **(CI) Complete intersection hypothesis.** V = Z(Φ₁, …, Φ_e, G_{e+1}, …, G_n), with Φ_k ∈ ℂ[y]
  and G_j ∈ ℂ[y, s^{±1}]. The Φ_k cut out X; the G_j cut out the fibres.
  * Without (CI), everything below still produces exponential points of Z(Φ, G). They lie on
    those components whose closure at infinity contains the limit points named.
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

Zariski density in the dense case is **not** proved. The limit-set argument gives only
dimension (n − 2e − 1) + e < n − 1 when C_X has few real points. A second-order version of the
argument of `KRONECKER.md` Theorem Z_E is the natural tool; I have not carried it out.

## 4. No real directions at infinity: the exponential scale (e = 1)

> **Corollary D′_gen.** Let e = 1 and C_X ∩ iℝⁿ = {0} (Φ_top has no real zeros). Let v ∈ ℤⁿ be
> primitive, and suppose that for some θ ∈ ℝⁿ ∖ ℝv the leading system of
> `END_ROUCHE_GENERAL.md` (Theorem GER, σ = ℝ₊v) has an isolated solution (ω₀, τ′₀). (The
> condition θ ∉ ℝv costs nothing: isolated solutions persist when θ is perturbed.) Then the sign condition holds
> automatically, and V has infinitely many exponential points.

*Proof.* The first equation of the leading system is Φ_top(vω + 2πiθ) = 0, since Φ does not
involve s. If Re ω₀ = 0, then ζ = vω₀ + 2πiθ = i(v·Im ω₀ + 2πθ) lies in iℝⁿ and is nonzero,
since θ ∉ ℝv. It would then be a real direction at infinity of X, which is excluded. So ω₀ ∉ iℝ, and for m = 1 GER needs only that, by its symmetry
(ω, θ) ↦ (−ω, −θ). ∎

This is the general-V form of Corollary D′ (`PROP_D.md`). Its remaining hypothesis concerns the
τ′-part alone. For generic ζ ∈ C_X, the initial system of the fibre equations along v must have
an isolated solution. This holds, for example, when v is a ray of the tropical curve of T₁(ζ) and
the G_j^top(ζ, ·) form a tropical basis.

**Curve fibres, summary.** Let dim π₁(V) = n − 1. If X has a real direction at infinity, use
GK1. If not, use D′_gen. The residue is the same kind as in `KRONECKER.md` Theorem P: rational
(discrete) real directions with a coincidence condition, and degenerate positions of the limit
fibre. This parallels the product theory, but the transfer is not complete:
* Lemma R's "only real hyperbolic forms are blind" has no proved analogue yet;
* Theorem Z_E's density argument has not yet been transferred.

## 5. The intermediate cases (e ≥ 2): an amoeba problem

When H is neither discrete nor all of ℂ^e, condition (c) is a real intersection problem. The
basic example is real X: then L is real up to row scalars, and H lies in a real e-dimensional
subspace.

Take L real, Lℤⁿ dense in ℝ^e, and write c′ := Re c. Then (c) splits into two parts:
* the imaginary part, L·arg τ + 2πLδ = −Im c, which can always be solved for δ ∈ ℝⁿ;
* the real part, **L·log|τ| = −c′**.

So exponential points exist if the **amoeba** Log|T₁(ξ₀)| ⊆ ℝⁿ meets the affine subspace
{u : Lu = −c′}, of complementary dimension n − e, at an étale point.
* For e = 1 this is exactly Lemma H. Amoebas of curves are connected and unbounded in balanced
  directions on both sides of every hyperplane.
* For e ≥ 2, I conjecture that the amoeba of an e-dimensional T₁ meets every translate of a
  linear (n − e)-plane E whenever the tropical stable intersection Trop(T₁)·E is nonzero. This
  holds for the tropical limit; the question is whether it survives at finite scale. I have not
  found it in the literature on amoebas (Henriques' higher convexity concerns a different
  statement) and could not prove it.
* When L is rational, the condition becomes T₁(ξ₀) ∩ (a coset of a codimension-e subtorus) ≠ ∅.
  This is an algebraic intersection, nonempty for generic cosets when the tropical intersection
  number is nonzero. Here the multiplicative half of **rotundity** of V is exactly what
  should enter.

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
  degenerate limit fibres.
* **e ≥ 2, n ≥ 2e + 1, complex X with real directions at infinity**: GK2 (existence only).
* **e ≥ 2 otherwise**: GER on higher-dimensional cones, where the orthant sign condition is no
  longer automatic, and the amoeba problem of §5. Mantova–Masser settle dim π₁(V) = 1. The range
  2 ≤ dim π₁(V) ≤ n/2 remains the core difficulty.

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

**Results.** See `general_kronecker_check.out`.
* All 48 runs converged: ξ₀ at two angles (A), two starting points each, three values of x (A)
  or two (B), three K ranges each. The effective K ranged from about 2·10² to 2.5·10⁴.
* Residuals at the exponential point are ≤ 10⁻²² relative to K^{degree}.
* The distance from the secondary prediction to the true solution satisfies
  |τ* − τ(σ₁)|·K/|δ_⊥| = O(1): between 0.5 and 6.4 except for x = 500. There it reaches about
  100 while |x|/K is not yet small, matching the O((|δ_⊥| + |x|)/K) error term.

## 8. Next steps

1. **The amoeba–plane conjecture of §5** (e ≥ 2). It is the precise analogue of Lemma H that
   general V needs.
2. **Zariski density in the dense case**: a second-order form of Theorem Z_E.
3. **A Lemma R for general V.** Characterise the V for which GER fails on every exponential cone;
   for products these are exactly the real hyperbolic top forms.
4. **Drop (CI).** Work with the scheme-theoretic limit fibre of the closure of V at infinity.
