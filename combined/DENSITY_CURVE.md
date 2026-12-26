# Zariski density for products with a curve (Theorem PCZ)

**Status.**
* **Theorem PCZ [P], new.** Let n ≥ 2, let X = {Φ = x} ⊆ ℂⁿ with Φ − x irreducible of degree
  d ≥ 2, and let W ⊆ (ℂ^×)ⁿ be a free irreducible curve. Then the exponential points of X × W
  are **Zariski dense** in X × W.
  * Theorem PC (`PRODUCTS_CURVE.md`) gave existence only. X × W is free and rotund, so density is
    what Zilber's conjecture predicts for this class.
  * It closes the density gap that Theorem PC left, for the points of Theorems E⁺, LS⁺ and LS_S
    and for the Kronecker coincidence points of case (B₀) of Theorem P′ (`KRONECKER.md` §5).
    The limit sets of all of these have dimension n − 2, so the limit-set argument of Theorem
    Z_K cannot reach them.
  * For n ≥ 3 the class has dim π₁(V) = n − 1. As for Theorem PC, this seems to lie outside the
    known cases (ROADMAP §1); an expert should confirm.
  * With d = 1 (Corollary PCZ₁) and Brownawell–Masser, it gives **every free rotund V with
    dim π₂(V) = 1**: such a V is either π₁-dominant or a product X × W with W a curve
    (Corollary in §3).
* **The new argument: one ray is enough.**
  * *Lemma RR (ray resultant).* Suppose the lattice points of one ray p₁ + ℤω carry infinitely
    many exponential points tending to a point of W̄. Then every polynomial that vanishes at
    them vanishes on a whole analytic curve through them, a *ray curve*. The proof treats log u
    as an independent variable. It then uses that a polynomial in log u with meromorphic
    coefficients cannot have zeros accumulating at u = 0 in the regime of the existence
    theorems.
  * *Lemma A.* Every ray curve is Zariski dense in X × W. This is Ax's theorem, applied to n − 1
    logarithms of monomials on the free curve W. Within the density argument, it is the only place
    where freeness of W is used. The existence theorems use freeness too.
  * Every branch of the proof of Theorem PC produces such a ray, except the Kronecker points at
    irrational directions. Those are covered by the limit-set argument of Theorem Z_K, with the
    singular Kronecker chart K_S in place of Theorem K.
  * The same argument re-proves Theorem Z_E (`KRONECKER.md` §5.1).
* **Numerics.** `num/curve_density_check.py` (§4) runs rank tests on a cubic surface in ℂ³ with
  the coincidence structure (B₀), in which the limit-set argument is blind. It covers a log-scale
  example (value omitted), a Kronecker example (value attained), and a non-free control. The
  predictions hold: full rank on the ray curves and on the exponential points, and rank
  deficiency in the control.
* Nothing here is machine-checked, and it needs an independent check. In particular, the
  conditions on rays in §2 should be checked against the existence proofs they cite.

Notation is that of `PRODUCTS_CURVE.md`, `CHART_COMPLETENESS.md` §2 and `KRONECKER.md`.

## 1. Rays, ray curves, and the two lemmas

**Local form of W.** Let P ∈ W̄ be a puncture of W, or a point of W, and let u be a local
parameter at P on the normalisation of W̄.
* Near P, s = s(u) = u^v h(u), with v = v_P ∈ ℤⁿ (v = 0 if P ∈ W), h holomorphic near 0 and
  h(0) ∈ (ℂ^×)ⁿ. Fix a branch of log h near 0.
* For p ∈ ℂⁿ and L ∈ ℂ, put **Y(p, u, L) := 2πip + vL + log h(u).**
* If p ∈ ℤⁿ and e^L = u, then e^{Y} = s(u). So (Y, s(u)) is an exponential point of X × W exactly
  when Φ(Y) = x.
* Conversely, every exponential point (y, s) with s near P has this form. Take any L with
  e^L = u, and put p := (y − vL − log h(u))/2πi, which lies in ℤⁿ because e^y = s.

**Rings.**
* Let 𝒪 be the field of convergent Laurent series in u, that is, of germs of meromorphic
  functions at u = 0.
* Put F(p; u, L) := Φ(Y(p, u, L)) − x.
* For G ∈ ℂ[y, s^{±1}], put H_G(p; u, L) := G(Y(p, u, L), s(u)).
* Both lie in 𝒪[L][p]. If v = 0, L does not occur and both lie in ℂ{u}[p].

**Rays.**
* For p₁ ∈ ℤⁿ and ω ∈ ℤⁿ ∖ {0}, the *ray* R is {p₁ + 𝔪ω : 𝔪 ∈ ℤ}.
* Put F_R(𝔪) := F(p₁ + 𝔪ω; u, L) and H_R(𝔪) := H_G(p₁ + 𝔪ω; u, L), both in 𝒪[L][𝔪].

**Definition (good ray).** R is *good at P* if:
* **(G1)** F_R has degree e ≥ 1 in 𝔪, with leading coefficient a_e ∈ 𝒪[L] ∖ {0};
* **(G2)** there are infinitely many 𝔪 ∈ ℤ for which Y(p₁ + 𝔪ω, u_𝔪, L_𝔪) is an exponential
  point, with e^{L_𝔪} = u_𝔪. Along them u_𝔪 → 0, and:
  * if P is a puncture: |L_𝔪| → ∞, and |u_𝔪|·|L_𝔪|^N → 0 for every N;
  * if P ∈ W: u_𝔪 ≠ 0.

**Ray curves.**
* Let S be a sector at u = 0 with a branch Log of the logarithm, and Δ ⊂ S a disc.
* Suppose 𝔪(u) is a holomorphic function on Δ with F_R(𝔪(u); u, Log u) ≡ 0.
* The analytic curve 𝒞 := {(Y(p₁ + 𝔪(u)ω, u, Log u), s(u)) : u ∈ Δ} is a *ray curve* of R.
* 𝒞 lies in X × W, since Φ(Y) = x on it. Along 𝒞,
  y − ℓ(u) ∈ 2πi(p₁ + ℂω), where ℓ(u) := v Log u + log h(u)
  is a branch of log s(u).

> **Lemma RR (ray resultant).** Let R be a good ray, and let G ∈ ℂ[y, s^{±1}] vanish at the
> exponential points of (G2). Then G vanishes on a ray curve of R.

*Proof.*
1. **The resultant vanishes at the points.** Let ρ := Res_𝔪(F_R, H_R) ∈ 𝒪[L], the Sylvester
   resultant with the formal degrees. Specialising commutes with forming the resultant. At each
   (u_𝔪, L_𝔪) of (G2), the two specialised polynomials have the common root 𝔪, so
   ρ(u_𝔪, L_𝔪) = 0.
2. **ρ = 0.**
   * *At a puncture.* Suppose ρ ≠ 0, and write ρ = Σ_{b=0}^{B} ρ_b(u)L^b with ρ_b ∈ 𝒪.
     * Let a₀ be the least order at u = 0 of the nonzero ρ_b.
     * Let B₀ be the largest b with ord ρ_b = a₀, and c ≠ 0 the leading coefficient of ρ_{B₀}.
     * As u → 0 and |L| → ∞,
       ρ(u, L) = c u^{a₀}L^{B₀}[1 + O(1/|L|) + O(|u|·|L|^{B})].
       The O(1/|L|) collects the other b with ord ρ_b = a₀. The last term collects the higher
       orders in u.
     * Along the points of (G2) the bracket tends to 1, so ρ(u_𝔪, L_𝔪) ≠ 0 for large 𝔪. This
       contradicts step 1.
   * *At P ∈ W.* ρ is a holomorphic germ whose zeros u_𝔪 ≠ 0 accumulate at 0, so ρ = 0.
3. **A common branch.**
   * The same expansion, applied to a_e ≠ 0 with L = Log u, shows a_e(u, Log u) ≠ 0 for small
     u ∈ S. Here |Log u| → ∞ and |u|·|Log u|^N → 0.
   * So, away from a discrete subset of S, the distinct roots of F_R(·; u, Log u) are given
     locally by holomorphic functions. Fix a disc Δ ⊂ S on which they are 𝔪₁(u), …, 𝔪_r(u).
   * Since ρ = 0, for each u ∈ Δ some 𝔪_i(u) is also a root of H_R(·; u, Log u).
   * The sets {u ∈ Δ : H_R(𝔪_i(u); u, Log u) = 0} are analytic, and together they cover Δ. So
     one of them is all of Δ, and G vanishes on the ray curve of that 𝔪_i. ∎

*Remark (an alternative proof of Lemma RR, added with `CURVE_FIBRES.md` §7e).*
* On a sector, the ray curve u ↦ 𝔪(u) solves F_R(𝔪; u, Log u) = 0, and its coefficients are
  convergent Laurent series in u and polynomials in Log u. So it is definable in the o-minimal
  structure ℝ_{an,exp}, and so is H_R(𝔪(u); u, Log u) on a small closed sector.
* A definable holomorphic function on such a sector has finitely many zeros unless it vanishes
  identically. The zeros u_𝔪 → 0 of (G2) are infinitely many, so G vanishes on the ray curve.
* This does not replace the asymptotic content of (G1) and (G2). It only bypasses the resultant
  in step 2.

> **Lemma A (ray curves are Zariski dense).** Let X ⊆ ℂⁿ be an irreducible hypersurface and
> W ⊆ (ℂ^×)ⁿ a free irreducible curve. Every ray curve 𝒞 ⊂ X × W is Zariski dense in X × W.

*Proof.*
* **Logarithms of monomials.** Fix k with ω_k ≠ 0. For j ≠ k, let f_j be the restriction of
  ω_k y_j − ω_j y_k to 𝒞.
  * Since y − ℓ(u) ∈ 2πi(p₁ + ℂω) on 𝒞, f_j = ω_kℓ_j − ω_jℓ_k + c_j with c_j ∈ ℂ.
  * So e^{f_j − c_j} = s_j^{ω_k}s_k^{−ω_j} restricted to 𝒞, a Laurent monomial in s.
* **Independence.** The n − 1 functions f_j − c_j (j ≠ k) are ℚ-linearly independent modulo
  constants.
  * Suppose Σ_j r_j(f_j − c_j) were constant on 𝒞. Then the monomial ∏_j (s_j^{ω_k}s_k^{−ω_j})^{r_j}
    would be constant on an open subset of W, hence on W.
  * W is free, so its exponent Σ_j r_j(ω_k e_j − ω_j e_k) is 0. The coefficient of e_j is
    ω_k r_j, so all r_j = 0.
* **Ax's theorem.** Apply Ax's theorem (*On Schanuel's conjectures*, Ann. Math. 93 (1971),
  Thm 3) to the germs, at a regular point of 𝒞, of the f_j minus their values there. These are
  n − 1 power series in one variable, without constant term and ℚ-linearly independent. It gives
  tr.deg_ℂ ℂ(f_j, e^{f_j} : j ≠ k) ≥ (n − 1) + 1 = n.
* **Conclusion.** These functions are rational in the coordinates (y, s) restricted to 𝒞. So the
  Zariski closure of 𝒞, which is irreducible, has dimension ≥ n = dim(X × W). Since X × W is
  irreducible, the closure is X × W. ∎

> **Corollary RD (density from one good ray).** Let X and W be as in Lemma A. If X × W has a good
> ray at some P, its exponential points are Zariski dense in X × W.

*Proof.* Suppose G vanishes at every exponential point. By Lemma RR it vanishes on a ray curve.
By Lemma A that curve is Zariski dense. So G vanishes on X × W. ∎

*Remarks.*
* Neither lemma uses the degree of X, or which chart produced the points. All of that goes into
  verifying (G1) and (G2).
* **Why the limit set was not enough.** In the cases of §2 the exponential points converge to
  one point of W̄, so their limit set has dimension n − 2.
  * The extra information is arithmetic. The points sit at the integer values of the parameter
    𝔪 on one analytic curve.
  * Polynomials in log u with meromorphic coefficients cannot vanish at a sequence of such
    points without vanishing identically. This is the regime |u|·|log u|^N → 0, which every
    existence theorem used here provides.
* **Where freeness enters.** In the density step, only in Lemma A (the existence theorems that
  supply the rays use it as well). For a non-free W ⊆ {s^q = c}, a ray curve with
  q·ω = 0 lies in the hyperplane {q·y = log c + 2πi q·p₁}. The control in §4 is such a case.

## 2. Good rays from the existence theorems

> **Proposition GR.** X × W has a good ray in each of the following situations.
> * **(a)** Theorem E applies at a puncture P (`PROP_D.md`).
> * **(b)** Theorem E⁺ applies at a puncture P (`CHART_COMPLETENESS.md` §2.5).
> * **(c)** Φ_d = S^mT with S = q·y (q ∈ ℤⁿ primitive), m ≥ 1, S ∤ T, and condition (c) of
>   `PRODUCTS_CURVE.md` holds (it is vacuous when m = 1).

*Proof.*
* **(a)**
  * Theorem E gives an exponential point y(k) = vw(k) + α + L(e^{w(k)}) + 2πik for every k ∈ ℤⁿ
    with |k| large in a closed subcone Θ′. Here w(k) = |k|ω₀(k/|k|) + o(|k|) with Re ω₀ < 0
    (`KRONECKER.md` §5.1, step 1, and REVIEW #E5).
  * This is Y(k, u, L) with log h := α + L(·), L = w(k) and u = e^{w(k)}.
  * Take p₁ = 0 and ω ∈ Θ′ ∩ ℤⁿ with Φ_d(ω) ≠ 0. Then F_R has degree d in 𝔪, with leading
    coefficient (2πi)^dΦ_d(ω) ≠ 0. This is (G1).
  * Along k = 𝔪ω, |L| ≍ 𝔪 and |u| ≤ e^{−c𝔪}. This is (G2).
* **(b)**
  * Theorem E⁺ gives an exponential point for every p ∈ Γ′ ∩ ℤⁿ with |p| large (steps 4 and 5
    of its proof), with L = 2πit, t = t₀(p) + |p|^{θ*}σ_p, t₀ real and Im σ_p ≥ Im σ₀/2.
  * So |L| ≍ |p| and |u| = e^{−2π Im t} ≤ e^{−c|p|^{θ*}}. This gives (G2) along any ray in Γ′.
  * Take ω ∈ Γ′ ∩ ℤⁿ with Φ_d(ω) ≠ 0, for (G1).
* **(c)**
  * *Choices.* Take ξ₀ ∈ q^⊥ ∩ ℚⁿ with T(ξ₀) ≠ 0; such ξ₀ exist because S ∤ T. Take a root w*
    of g_{ξ₀}, and put ω := Nξ₀ ∈ ℤⁿ. Choose p₁ with q·p₁ = −j*, where the integer j* is fixed
    below by the branch of log.
  * *(G1).* On the ray, q·Y = −2πij* + q·log h(u) does not depend on 𝔪, because q·ω = 0 and, at
    the points P used below, q·v = 0.
    * By (c), deg_{y′}Φ ≤ d − m in coordinates with q = e₁ (`PRODUCTS_CURVE.md` §3, step 0).
      So deg_𝔪 F_R ≤ d − m.
    * The coefficient of 𝔪^{d−m} is (2πi)^{d−m}N^{d−m}g_{ξ₀}(q·Y).
    * With j* chosen so that q·Y = w* + σ(u), where σ(u) is a non-constant germ vanishing at 0,
      this coefficient is a nonzero element of 𝒪. Indeed s^q is non-constant on W, and g_{ξ₀} is
      a nonzero polynomial.
  * *(c1) s^q takes the value e^{w*} at a point P ∈ W.* Use Corollary K_S2, or Corollary K2 when
    m = 1.
    * Step 1 of Theorem K_S gives F_K(c̃) = g_{ξ₀}(h′(c̃) + 2πiq·p) + O(1/K), uniformly for
      |p − Kξ₀| ≤ r.
    * So, by step 3, every lattice point p with q·p = −j* and |p − Kξ₀| ≤ r carries an
      exponential point with c̃ near c̃₀, once K is large.
    * On the ray, |p − Kξ₀| is bounded. So all large 𝔪 qualify, and u_𝔪 → 0 because the Rouché
      circles shrink with 1/K.
    * If u_𝔪 = 0 for infinitely many 𝔪, then F_R(·; 0) ≡ 0, so the line 2πi(p₁ + ℂω) + log s(P)
      lies in X. Over the lattice points p₁ with q·p₁ = −j*, these lines are Zariski dense in
      the hyperplane {q·y = w*}. X does not contain that hyperplane, because it is irreducible
      of degree ≥ 2. So some p₁ gives (G2).
  * *(c2) Otherwise.* Then e^{w*} is the boundary value of s^q at a puncture P with q·v_P = 0
    (Theorem RA(c)). Use Theorem LS_S at ξ₀, or Theorem LS⁺ when m = 1.
    * For rational ξ₀, the lattice points with a fixed offset δ′ (or δ) are exactly the points
      of a ray p₁ + 𝔪ω.
    * Both proofs work for every offset outside a proper Zariski-closed subset of a full
      lattice coset (step 4 of each). So some p₁ works.
    * They give an exponential point for every large 𝔪, with L_𝔪 a logarithm of u_𝔪 on a fixed
      branch and log|u_𝔪| ≍ −log 𝔪. The k-th roots of step 6 give k sectors; pass to the
      points in one of them.
    * Hence |L_𝔪| → ∞ and |u_𝔪|·|L_𝔪|^N → 0. This is (G2). ∎

## 3. Theorem PCZ

> **Proposition LK (Kronecker points at irrational directions).** Let S ∈ ℝ[y] be irreducible and
> not a real multiple of a rational linear form. Suppose Φ_d = S^mT with m ≥ 1 and S ∤ T, and
> that condition (c) holds. Then the exponential points of X × W are Zariski dense.

*Proof.* This is Theorem Z_K(i) of `KRONECKER.md` §5, with Theorem K_S in place of Theorem K. For
m = 1 it is literally Theorem Z_K(i).
* **Irrational directions are dense.** Let 𝒰′ := {ξ ∈ 𝒰 : ∇S(ξ) ∉ ℝ·ℚⁿ}.
  * On a connected open piece of 𝒰, the complement of 𝒰′ is a countable union of closed sets
    {ξ : [∇S(ξ)] = [q]}. By Lemma K(i), each has empty interior.
  * By Baire, 𝒰′ is dense in 𝒰, hence Zariski dense in Z(S).
* **Limit points over each direction.** Fix ξ₀ ∈ 𝒰′ and a root w* of g_{ξ₀}.
  * Then H′ = ℝ. By Lemma H, the level set Λ := {c̃ ∈ C̃ : Re h′(c̃) = Re w*} is nonempty.
  * Λ is a level set of the non-constant harmonic function Re h′, so it is a real-analytic
    curve, and s(Λ) ⊆ W is infinite.
  * For c̃₀ ∈ Λ, put g* := (w* − h′(c̃₀))/2πi ∈ ℝ. Theorem K_S, with ε → 0, gives exponential
    points y_K with s(c̃_K) → s(c̃₀) and [y_K] → [iξ₀] in ℙⁿ.
* **Dimension count.**
  * The limit points in H_∞ × W̄ contain ⋃_{ξ₀∈𝒰′} {[iξ₀]} × s(Λ_{ξ₀}).
  * Each slice is an infinite subset of the irreducible curve W̄. So the Zariski closure contains
    ℙZ(S) × W̄, which has dimension n − 1.
  * If the exponential points lay in a closed 𝒵 ⊊ X × W, their limit points would lie in the
    boundary of 𝒵̄ in ℙⁿ × W̄, which has dimension ≤ n − 2. Contradiction. ∎

> **Theorem PCZ.** Let n ≥ 2, let X = {Φ = x} ⊆ ℂⁿ with Φ − x irreducible of degree d ≥ 2, and
> let W ⊆ (ℂ^×)ⁿ be a free irreducible curve. Then the exponential points of X × W are Zariski
> dense in X × W.

*Proof.* Follow the case analysis of Theorem PC (`PRODUCTS_CURVE.md` §4).
* **Case II: dim Z_ℝ(Φ_d) ≤ n − 2.** Theorem E applies at some puncture (Lemma D(b)). Use
  Proposition GR(a) and Corollary RD.
* **Case I: dim Z_ℝ(Φ_d) = n − 1.** Write Φ_d = S^mT as in Lemma D(a).
  * *m ≥ 2 and (c) fails.* Theorem E⁺ applies at some puncture (Lemma E). Use GR(b) and RD.
  * *S a real multiple of a rational linear form q·y, and (c) holds* (always, if m = 1). Use
    GR(c) and RD.
  * *S not a real multiple of a rational linear form, and (c) holds.* Use Proposition LK. ∎

*Remarks.*
* **Theorem Z_E again.** Proposition GR(a) with Corollary RD re-proves Theorem Z_E of
  `KRONECKER.md` §5.1, without its exponentially close algebraic family.
* **Where the cases went.** None of the following sub-cases needs separate treatment:
  * the residue (B₀) of Theorem P′, where the coincidence value is the same in every direction;
  * Lemma K(ii), where it moves;
  * the distinction between K_S2 and LS_S.

  In each, one rational direction ξ₀ already gives a good ray.
* **d = 1.** See Corollary PCZ₁ below.
> **Corollary PCZ₁ (degree 1).** Theorem PCZ holds for d = 1 too, when X = {ℓ·y = x − c₀} is
> additively free, that is, ℓ ∉ ℂ·ℚⁿ.

*Proof.*
* Lemma D (stated for d ≥ 1) and Theorem E (`PROP_D.md`, stated for d ≥ 1) apply as they are.
* **ℓ ∉ ℂ·ℝⁿ.** Then dim Z_ℝ(Φ₁) = n − 2, so Theorem E applies at a puncture (Lemma D(b)). Use
  GR(a) and Corollary RD. Lemma A only needs X to be an irreducible hypersurface.
* **ℓ = λℓ_ℝ with ℓ_ℝ ∈ ℝⁿ.** Additive freeness makes ℓ_ℝ irrational, so ℓ·ℤⁿ is dense in the
  line λℝ.
  * Here the Kronecker equation is exact (`KRONECKER.md`, remark after Theorem K): an
    exponential point is y = 2πip + log s(c̃) with h(c̃) + c₀ − x + 2πiℓ·p = 0, where h = ℓ·log s.
  * Steps 2 and 3 of Theorem K run near any point Kξ₀ with ξ₀ ∈ ℓ_ℝ^⊥ ∩ ℝⁿ. Take p₀ nearest to
    Kξ₀, correct it by a bounded lattice vector, and use Rouché near c̃₀.
  * So, as in Proposition LK, every ([iξ₀], s(c̃₀)) with ξ₀ ∈ ℓ_ℝ^⊥ real and c̃₀ on the
    (nonempty, by Lemma H) level set {Re(h/λ) = Re((x − c₀)/λ)} is a limit of exponential
    points.
  * The Zariski closure of these limit points contains ℙ(ℓ^⊥) × W̄, which has dimension n − 1.
    The dimension count of Proposition LK concludes. ∎

> **Corollary (dim π₂(V) = 1).** Every free rotund irreducible V ⊆ ℂⁿ × (ℂ^×)ⁿ of dimension n
> whose projection to (ℂ^×)ⁿ has a curve as closure has Zariski-dense exponential points. This
> holds at paper level, with the [lit] input named in the proof.

*Proof.*
* **The dichotomy.** Let W be the closure of π₂(V). For generic s ∈ W, the fibre V_s ⊆ ℂⁿ has
  dimension n − 1.
  * If π₁(V) is dominant, this is the case dim π₁(V) = n of Brownawell–Masser (ROADMAP §1).
  * Otherwise the closure of π₁(V) has dimension n − 1 and contains every V_s, so each V_s is a
    union of components of it. V is irreducible of dimension n, so V = X × W for one
    irreducible hypersurface X.
* **The product case.** Freeness of V makes W free and X additively free. Theorem PCZ (d ≥ 2) and
  Corollary PCZ₁ (d = 1) conclude. ∎

So, granting the cited Brownawell–Masser theorem, the whole class dim π₂(V) = 1 is settled in
every n.
* Its π₁-dominant part was known.
* For n ≥ 3 its new part is the products with d ≥ 2. For these, existence is Theorem PC and
  density is Theorem PCZ.
* For d = 1, existence is Gallinaro's theorem; the density argument for it is Corollary PCZ₁.

* **Beyond curves.**
  * Lemma RR is one-dimensional: it uses that the points sit on one ray in one unknown. Lemma A
    needs only that the s-projection of the ray curve is a free curve.
  * For V = X × W with dim W ≥ 2, a ray curve whose s-projection is free is again Zariski dense
    in V, by the same Ax count: tr.deg ≥ n = dim V.
  * What is missing there is the analogue of Lemma RR. The ray curve then approaches a boundary
    stratum of dimension ≥ 1 in several log-variables at once, and the "no accumulating zeros"
    step needs an asymptotic class in which that holds. This is a natural next step for
    `PRODUCTS_SURFACE.md`, once existence is settled there.
  * *Since then.* The o-minimal proof of Lemma RR_K (`CURVE_FIBRES.md` §7e) is that analogue. For
    surfaces the s-projection of a ray curve is no longer the whole of W, and Lemma ND_P of
    `PRODUCTS_SURFACE.md` §4d supplies (ND): a ray curve that is not a Puiseux branch at its
    limit point lies in no analytic curve germ there (Proposition Z_LS₂).

## 4. Numerical check (`num/curve_density_check.py`, output `num/curve_density_check.out`)

**Setting.** n = 3, d = 3, q = e₁, and
Φ = (y₁ + κ)T₂(y) + y₁U₁(y) + φ·y + c₀,
with T₂ a quadratic form, U₁ and φ linear forms, and Gaussian-rational coefficients.
* Then Φ₃ = y₁T₂ and Φ₂ = κT₂ + y₁U₁. So every ξ ∈ q^⊥ with T₂(ξ) ≠ 0 is a smooth real zero of Φ₃
  with c/μ = κ. The coincidence value s₁ = e^{−κ} is the same in every direction.
* This is case (B₀) of Theorem P′. The points of Corollary K2 and Theorem LS⁺ have limit set
  ℙ(q^⊥) × {point}, of dimension 1, so the limit-set argument says nothing.

**The three curves.**
* **A (Theorem LS⁺, value omitted).** W: s(t) = (e^{−κ}(1 + κ₁t), t(1 + at), b₀ + t). s₁ omits
  e^{−κ} on W; it is its boundary value at the puncture t = 0, with v_P = (0, 1, 0).
* **B (Corollary K2, value attained).** W: s(t) = (e^{−κ}(1 + κ₁t), c₂ + t, b₀ + t), with
  s₁ = e^{−κ} at the interior point t = 0.
* **C (control, W not free).** W₀: s(t) = (e^{−κ}, t(1 + at), b₀ + t) lies in the coset
  {s₁ = e^{−κ}}. Its exponential points near infinity have y₁ = −κ, and X meets {y₁ = −κ} in a
  line.

**Rank test.**
* Polynomials on X × W are polynomials in (y, t) modulo Φ − x.
* With columns y^a t^e (|a| + e ≤ D), the evaluation matrix of a Zariski-dense set has rank
  h(D) = C(D+4, 4) − C(D+1, 4) = 34, 65, 111 for D = 3, 4, 5.
* For the projection to X (columns y^a), the corresponding number is C(D+3, 3) − C(D, 3).
* Coordinates are centred and scaled first. This is an affine change, so it does not affect the
  rank. Singular values below 10⁻¹¹⁰ of the largest count as zero, at 130 digits.

**Results** (130 digits).
* **Part 1: exponential points on the ray p = (0, 3, −2) + 𝔪(0, 2, 5), 𝔪 = 4, …, 143.**
  * A and B each give 140 points, with residuals ≤ 3·10⁻¹²⁴ and |t| ≤ 1.6·10⁻³ → 0. The leading
    prediction holds to relative error 0.006 at 𝔪 = 143 in A, and 0.0014 in B.
  * Example A also gives 35 points on each of four rays.
  * Control C gives 140 points, with |t| decaying exponentially, as for a Theorem-E end.
* **Part 2: ray curves (Lemma A).** 150 points of the ray curve of the same ray, at well-spread
  0.05 ≤ |u| ≤ 0.4.

  | D | A: rank (h(D)) | B: rank | C: rank (bound C(D+2,2)) | gap in A / B |
  |---|---|---|---|---|
  | 3 | 34 (34) | 34 | 10 (10) | 10⁻²² / 10⁻²⁵ kept vs 10⁻¹³¹ dropped |
  | 4 | 65 (65) | 65 | 15 (15) | 10⁻⁴⁴ / 10⁻⁵² vs 10⁻¹³¹ |
  | 5 | 111 (111) | 111 | 21 (21) | 10⁻⁸³ / 10⁻⁹⁷ vs 10⁻¹³¹ |

  The singular values dropped in A and B are exactly the C(D+1, 4) multiples of Φ − x. In the
  control, the ray curve lies in {y₁ = −κ}, and the rank is the bound for a surface.
* **Part 3: the exponential points of Part 1.**
  * *Projection to X* (rank in y, D = 3, …, 6). Full rank (19, 31, 46, 64) for the four rays of A
    and for the single ray of A. Also for the single ray of B at D = 3, 4. The control has rank
    D + 1, since its points lie on a line.
  * *In (y, t).* Full rank 34, 65, 111 for the four rays of A at D = 3, 4, 5. Full rank for the
    single ray of A at D = 3, 4, and for the single ray of B at D = 3.
* **Overall.** 29 of the 34 rank tests are resolved: every dropped singular value is at the
  precision floor, and every kept one is at least 20 orders of magnitude above the cut.
  * In all 29, the rank is the predicted one.
  * Five tests on a single ray at high degree are not resolved: for B, y with D = 5, 6 and (y, t)
    with D = 4, 5; for A, (y, t) with D = 5. These points converge to a point of W̄ like 1/𝔪, and
    their singular values decay continuously into the cut. No rank is claimed for them.

**What this does and does not show.**
* The theorem is the proof. The rank tests check its conclusion, at low degree, on an example
  where the earlier limit-set argument is blind.
* They show that the test can tell the two outcomes apart: the non-free control fails it, as
  Lemma A predicts.
* They also show that the transcendental relation e^{y₁} = s₁, on which all these points lie, is
  not mistaken for an algebraic one.

## 5. What this settles, and what it does not

* **Settled at paper level.** Products X × W, with X an irreducible hypersurface of degree ≥ 2
  and W a free curve, satisfy the conclusion of Zilber's conjecture: their exponential points
  exist (Theorem PC) and are Zariski dense (Theorem PCZ).
* **Not settled.**
  * Products with dim W ≥ 2 outside the real-part regime: existence is open in the cases listed
    in `PRODUCTS_SURFACE.md` §6, and density needs a several-variable Lemma RR.
  * Non-products: A7 and density for general V.
  * Products are a test class. Zilber's conjecture needs every free rotund V, and the
    Bays–Kirby reduction does not reduce it to products.
* **Checks needed.** An independent check of Lemma RR, Lemma A, and the ray conditions of
  Proposition GR against the existence proofs.

## 6. Dependency map for the class dim π₂(V) = 1

This section lists, for an independent check, everything the statement "every free rotund V
with dim π₂(V) = 1 has Zariski-dense exponential points" rests on.
* [lit] means a published result.
* [P] means proved at paper level in this repository. None of the [P] items has been checked by
  anyone else.
* "num." names the numerical check of a mechanism. Numerics are evidence, not proof.

| Step | Statement | Where | Status |
|---|---|---|---|
| Reduction | dim π₂(V) = 1 ⇒ π₁ dominant, or V = X × W with W a curve | §3, Corollary (dim π₂(V) = 1) | [P], elementary |
| Dominant case | EAC for dim π₁(V) = n | Brownawell–Masser (ROADMAP §1) | [lit] |
| Ax | power-series Ax–Schanuel, one variable | Ax, Ann. Math. 93 (1971), Thm 3 | [lit] |
| Lemma RR | one good ray ⇒ vanishing on a ray curve | §1 | [P] |
| Lemma A | ray curves are Zariski dense (uses Ax, W free) | §1 | [P] |
| Prop. GR | good rays from E, E⁺, K_S2/K2, LS⁺/LS_S | §2 | [P]; num. `curve_density_check` |
| Prop. LK | limit-set density at irrational Kronecker points | §3; `KRONECKER.md` §5 (Z_K) | [P] |
| Lemma D | real zeros of Φ_d: E applies, or a real factor S^m with smooth real zeros | `PRODUCTS_CURVE.md` §1 | [P] |
| Theorem E | End–Rouché at a puncture under (⋆) | `PROP_D.md` | [P], refereed (REVIEW.md); num. `end_rouche_check` |
| Theorem E⁺, Lemma E | multiple real factor at a puncture | `CHART_COMPLETENESS.md` §2.5 | [P]; num. `eplus_check` |
| Theorem K, Lemma H, K1, K2 | Kronecker chart at a smooth real zero; line lemma | `KRONECKER.md` §§2–4 | [P], refereed; num. `kronecker_check` |
| Theorem LS⁺ (with LS, RA) | log-scale chart at any contact order | `CHART_COMPLETENESS.md` §§2.1–2.2, 2.7 | [P]; num. `ls_check`, `ls_plus_check` |
| Theorem K_S, Lemma K | singular Kronecker chart | `PRODUCTS_CURVE.md` §2 | [P]; num. `ks_check` |
| Theorem LS_S | singular log-scale chart (two-scale Newton polygon) | `PRODUCTS_CURVE.md` §3 | [P]; num. `lss_check` |
| Theorem PC | existence, assembled | `PRODUCTS_CURVE.md` §4 | [P] |
| Theorem PCZ, Cor. PCZ₁ | density, assembled | §3 | [P] |
| Degree 1, existence | L × W | Gallinaro, Selecta Math. 2023, Thm 8.8 | [lit] (not needed for density, which uses only Theorem E and Prop. LK) |

**Where a check is most needed.** In order:
1. Proposition GR(c2): Theorems LS⁺ and LS_S applied along a fixed sheet (a ray) at a rational
   direction, for a generic offset.
2. The Newton-polygon steps 5–7 of Theorem LS_S.
3. Step 3 of Theorem E⁺ (choosing a root that points into the end).
4. Lemma RR, step 2 (the asymptotics of a polynomial in log u with meromorphic coefficients).

A re-reading of the K_S, LS_S, Lemma D and Theorem PC proofs, done while writing this note,
found no gap. It does not replace an independent check.
