# Products of a hypersurface with a curve: existence of exponential points in every degree

**Status.**
* **Theorem PC [P], new.** Let n ≥ 2, X = {Φ = x} ⊆ ℂⁿ with Φ − x irreducible of degree d ≥ 2,
  and W ⊆ (ℂ^×)ⁿ a free irreducible curve. Then X × W has infinitely many exponential points.
  * With Gallinaro's Theorem 8.8 for d = 1, every additively free hypersurface X times every
    free curve W has exponential points.
    * *Since then (`CURVE_FIBRES.md` §6):* d = 1 does not need Gallinaro's theorem. Theorem E
      has no degree restriction, the expansion of Theorem K is exact for d = 1 (with x absorbed
      into c), and additive freeness excludes a rational real-type ℓ.
  * Theorems Q₂ and Q₃ of `CHART_COMPLETENESS.md` are the cases d = 2, 3. **Corollary Q₄**, the
    case d = 4, is what this note set out to prove.
* **It is an existence theorem.** ~~Zariski density in X × W is not claimed. It is known only
  where Theorems Z_K and Z_E of `KRONECKER.md` apply.~~
  * *Done since:* density holds in every case, by Theorem PCZ of `DENSITY_CURVE.md`. A single ray
    of lattice points carrying infinitely many exponential points forces density.
  * Products are a test class. Zilber's conjecture needs all free rotund V (A7 for general V),
    and that remains open.
* **For n ≥ 3 the class seems to be new.** It has dim π₁(V) = n − 1, outside Brownawell–Masser,
  Mantova–Masser and Gallinaro (ROADMAP §1). An expert should confirm this.
* **New ingredients**, proved here at paper level:
  * Lemma D, a dichotomy for the real zeros of the top form;
  * Theorem K_S, the *singular Kronecker chart*;
  * Theorem LS_S, the *singular log-scale chart*, with a two-scale Newton polygon.

  These complete the earlier ingredients: Theorem E (`PROP_D.md`), Theorem K, Corollaries K1–K2
  and Lemma H (`KRONECKER.md`), and Theorems E⁺ and LS⁺ with Lemma S (`CHART_COMPLETENESS.md`
  §§2.5–2.8).
* **Numerics.**
  * `num/ks_check.py` covers the singular Kronecker chart, for d = 4 with Φ₄ = λS² and S the
    light cone.
  * `num/lss_check.py` covers the singular log-scale chart in the quartic residue. It has a
    simple root, a double root, and a double root that needs the log-scale second level.
  * Both confirm the predicted asymptotics.
* Nothing here is machine-checked, and it needs an independent check.

Notation is that of `KRONECKER.md` and `CHART_COMPLETENESS.md` §2.
* Φ = Σ_j Φ_j by degree. The punctures P of W have valuation vectors v_P, which span ℝⁿ because
  W is free.
* C̃ is the universal cover of the normalisation of W, and log s is single-valued on it.
* For a real irreducible factor S of Φ_d of multiplicity m, write Φ_d = S^mT with S ∤ T, and
  consider
  **(c)** S^{m−j} | Φ_{d−j} for 1 ≤ j ≤ m − 1.

  By Lemma E of `CHART_COMPLETENESS.md`, (c) is exactly the case where Theorem E⁺ is blind.

## 1. The dichotomy

> **Lemma D.** Let Φ_d ≠ 0 be a form of degree d ≥ 1 on ℂⁿ, n ≥ 2, and let Z_ℝ := Z(Φ_d) ∩ ℝⁿ.
> * (a) If dim Z_ℝ = n − 1, then Φ_d = S^mT with S ∈ ℝ[y] irreducible over ℂ, m ≥ 1 and S ∤ T.
>   The real zeros ξ of S with ∇S(ξ) ≠ 0 and T(ξ) ≠ 0 form a nonempty open subset 𝒰 of
>   Z_ℝ(S), Zariski dense in Z(S).
> * (b) If dim Z_ℝ ≤ n − 2, then (⋆) of Theorem E holds in every real direction v with
>   ∂_vΦ_d ≢ 0. So for every irreducible curve W whose valuation vectors span ℝⁿ, Theorem E
>   applies at some puncture.

*Proof.*
* **(a)**
  * Z_ℝ contains a real-analytic (n − 1)-manifold M. Then M ∩ Z(R) has dimension n − 1 for
    some irreducible factor R of Φ_d.
  * The real points of a complex variety of dimension r have real dimension ≤ r. Since
    Sing Z(R) has dimension ≤ n − 2, M meets Z(R)_reg.
  * Near such a point, M is a maximal totally real submanifold of the (n − 1)-dimensional
    complex manifold Z(R)_reg. So a polynomial that vanishes on M vanishes on Z(R).
  * R̄ (conjugate coefficients) vanishes on M, so R | R̄, and R̄ = cR with |c| = 1. A scalar
    multiple S of R is therefore real.
  * Points of M ∩ Z(R)_reg are real zeros of S with ∇S ≠ 0. Since T ≢ 0 on Z(S), T ≠ 0 on a
    dense open part of them.
* **(b)**
  * The set Z_ℝ + ℝv has dimension ≤ n − 1, so it has empty interior.
  * Take p ∈ ℝⁿ outside it with f_p(τ) := Φ_d(p + vτ) non-constant. This is possible because
    ∂_vΦ_d ≢ 0.
  * f_p has a root τ₀, and τ₀ is not real.
  * Put ζ := i·sgn(Im τ₀)·(p + vτ₀). Then Φ_d(ζ) = 0, Re ζ = −|Im τ₀|·v, and
    Φ_d(ζ + ωv) = (±i)^d f_p(τ₀ ∓ iω) ≢ 0. This is (⋆).
  * If ∂_{v_P}Φ_d ≡ 0 for every P, then Φ_d would be invariant under translation by
    span{v_P} = ℝⁿ, so constant, so 0. ∎

## 2. Theorem K_S: the singular Kronecker chart

Let S ∈ ℝ[y] be an irreducible factor of Φ_d of multiplicity m ≥ 1 satisfying (c).
* Write Φ_{d−m+i} = S^iT_i for 0 ≤ i ≤ m, so T_m = T and T_0 = Φ_{d−m}.
* Fix ξ₀ ∈ 𝒰, that is, S(ξ₀) = 0, ∇S(ξ₀) ≠ 0 and T(ξ₀) ≠ 0. Put:
  * ℓ′ := ∇S(ξ₀) ∈ ℝⁿ ∖ {0} (note ℓ′·ξ₀ = 0, by Euler);
  * g(w) := Σ_{i=0}^{m} T_i(ξ₀)w^i, a polynomial of degree m;
  * H′ := the closure of ℓ′·ℤⁿ in ℝ;
  * h′ := ℓ′·log s on C̃, which is non-constant since W is free.

> **Theorem K_S.** Suppose that for some root w* of g there are c̃₀ ∈ C̃ and g* ∈ H′ with
> h′(c̃₀) + 2πig* = w*. Then for every x, {Φ = x} × W has infinitely many exponential points
> y = 2πip + log s(c̃), with |p − Kξ₀| bounded and c̃ near c̃₀.
>
> For m = 1 this is Theorem K, with w* = −Φ_{d−1}(ξ₀)/T(ξ₀).

*Proof.*
1. **Expansion.** Let p = Kξ₀ + δ with |δ| ≤ r, and Z := 2πiδ + log s(c̃) with c̃ in a compact
   neighbourhood B of c̃₀. Then Φ(2πiKξ₀ + Z) − x = Σ_j (2πiK)^{d−j}P_j(Z), with
   P_j(Z) = Σ_i (1/i!)D^iΦ_{d−j+i}(ξ₀)[Z^i].
   * **P_j ≡ 0 for j < m.** Here 0 ≤ j − i ≤ m − 1, so by (c) and Φ_d = S^mT,
     S^{m−(j−i)} | Φ_{d−j+i}. Its i-th derivative vanishes at ξ₀, because m − j + i > i.
   * **P_m(Z) = g(ℓ′·Z).** The degree-i Taylor term of S^iT_i at ξ₀ is (ℓ′·Z)^iT_i(ξ₀).
   * So, uniformly on B and |δ| ≤ r, and using ℓ′·δ = ℓ′·p,
     F_K(c̃) := (Φ(2πip + log s(c̃)) − x)/(2πiK)^{d−m} = g(h′(c̃) + 2πiℓ′·p) + O(1/K).
2. **Kronecker.** This is step 2 of Theorem K, with ℓ′ for ℓ: for every ε > 0 there are p with
   |p − Kξ₀| ≤ r(ε), uniformly in K, and |ℓ′·p − g*| < ε.
3. **Rouché.**
   * G(c̃) := g(h′(c̃) + 2πig*) vanishes at c̃₀. The zero is isolated, because h′ and g are
     non-constant.
   * F_K = G + O(ε) + O(1/K) near c̃₀. Rouché on a small circle gives a zero c̃_K. A multiple
     root of g only changes the count.
4. y_K := 2πip + log s(c̃_K) is an exponential point, and |y_K| ≥ 2πK|ξ₀| − O(1). ∎

> **Corollary K_S1 (dense case).** If ℓ′ ∉ ℝ·ℚⁿ, the hypothesis holds for every root w* of g.
> So exponential points exist.

*Proof.* Here H′ = ℝ. By Lemma H, h′(C̃) meets the real line {Re z = Re w*}, say
h′(c̃₀) = w* + iη. Take g* = −η/2π. ∎

> **Corollary K_S2 (rational case).** If S = q·y with q ∈ ℤⁿ primitive, the hypothesis holds iff
> s^q takes the value e^{w*} on W.

*Proof.* Here ℓ′ = q, H′ = ℤ, and h′ is a branch of log s^q. ∎

> **Lemma K (choice of ξ₀).**
> * (i) If S is not a real multiple of a rational linear form, some ξ₀ ∈ 𝒰 has ∇S(ξ₀) ∉ ℝ·ℚⁿ.
> * (ii) If S = q·y and the roots of g = g_{ξ₀} are not constant for ξ₀ in the open set
>   U := q^⊥ ∩ ℝⁿ ∖ Z(T), then Corollary K_S2 applies at some ξ₀ ∈ U.

*Proof.*
* **(i)** This is the argument of `KRONECKER.md` Theorem P, step 2.
  * A continuous map from a connected open piece of 𝒰 to the countable set of rational
    directions is constant, say [q].
  * Then S | m·∇S for every m ⊥ q, so m·∇S ≡ 0. Hence S is a polynomial in q·y, and S = c·q·y.
* **(ii)**
  * The roots of g_{ξ₀} are algebraic functions of ξ₀. If they are not locally constant, some
    branch takes a continuum of values w*, so the values e^{w*} are uncountable.
  * s^q is non-constant on the free curve W, so it omits at most finitely many values.
  * If the roots are constant on an open set, then T_i/T is constant on q^⊥, so they are
    constant on all of U. ∎

## 3. Theorem LS_S: the singular log-scale chart

This is the remaining case: S = q·y rational, (c) holds, the roots of g are constant, and s^q
omits e^{w*} for a root w*.
* As in `CHART_COMPLETENESS.md` Theorem RA(c), e^{w*} is then the boundary value s^q(P) at a
  puncture P with q·v_P = 0.
* Near P, s = u^{v_P}h(u) and s^q = e^{w*}(1 + κu^k + O(u^{k+1})), with κ ≠ 0 and k ≥ 1.

> **Theorem LS_S.** Let S = q·y (q ∈ ℤⁿ primitive) be a factor of Φ_d of multiplicity m ≥ 1
> satisfying (c). Let ξ₀ ∈ q^⊥ ∩ ℚⁿ with T(ξ₀) ≠ 0, let w* be a root of g_{ξ₀} of multiplicity
> μ ≥ 1, and let P be a puncture with q·v_P = 0 and s^q(P) = e^{w*}. If X ≠ {q·y = w*}, then
> X × W has infinitely many exponential points y with e^y → P.
> * The points have q·y = w* + σ with σ ~ K^{−β*}(log K)^{γ*}τ₀.
> * Here β* > 0, γ* ≥ 0 and τ₀ ≠ 0 come from a two-scale Newton polygon.
> * For m = 1 this is Theorem LS⁺ (at rational ξ₀).

*Proof.*
0. **Coordinates.**
   * A unimodular change of coordinates, y ↦ Ay with A ∈ GL_n(ℤ) and s ↦ s^A, makes q = e₁.
     Write y = (y₁, y′).
   * (c) says that deg_{y′}Φ ≤ d − m: indeed S^{m−j} | Φ_{d−j} iff the y′-degree of Φ_{d−j} is at
     most d − m.
   * Let Φ^{[d−m]}(y₁, y′) be the part of y′-degree d − m. Then g_{ξ₀}(w) = Φ^{[d−m]}(w, ξ₀′),
     with ξ₀ = (0, ξ₀′).
1. **The end.**
   * Near P, y = (2πip₁ + log h₁(u), 2πip′ + v_P′L + log h′(u)), with L = log u and
     v_P = (0, v_P′).
   * Fix j* ∈ ℤ with log h₁(0) − 2πij* = w*, and take p₁ = −j*. Then y₁ = w* + σ(u), with
     σ(u) := log(h₁(u)/h₁(0)) = κu^k + O(u^{k+1}).
2. **Sheets.**
   * Choose a rational linear form λ₀ on ℝ^{n−1} with λ₀(ξ₀′) = 1 and λ₀(v_P′) ≠ 0.
   * For p′ ∈ ℤ^{n−1}, put K := λ₀(p′) and δ′ := p′ − Kξ₀′ ∈ ker λ₀. The δ′ form a full lattice
     coset Δ in ker λ₀, and each δ′ ∈ Δ recurs along p′ + jNξ₀′ with K → ∞ (Nξ₀′ ∈ ℤ^{n−1}).
   * Since λ₀(v_P′) ≠ 0, the set {2πiδ′ + v_P′L + log h′(0) : δ′ ∈ Δ, L ∈ ℂ} is Zariski dense in
     ℂ^{n−1}.
3. **Expansion.** For fixed δ′, let Z′_b(L) := 2πiδ′ + v_P′L + log h′(0) and
   Ψ(K, σ, L) := Φ(w* + σ, 2πiKξ₀′ + Z′_b(L)) − x
              = Σ_{j′=0}^{d−m} (2πiK)^{d−m−j′} Σ_a σ^a C_{j′,a}(Z′_b(L)).
   * Here C_{j′,a} are polynomials in Z′.
   * C_{0,·} comes from g_{ξ₀}(w* + σ) = c_μσ^μ(1 + O(σ)), with c_μ ≠ 0 constant and
     C_{0,a} = 0 for a < μ.
   * The exact equation is Ψ(K, σ(u), log u) + E₁ = 0. E₁ collects the replacement of
     log h′(0) by log h′(u), which changes Z′ by ε′(u) = O(u).
4. **Generic δ′.**
   * Some C_{j′,0} ≢ 0 with j′ ≥ 1. Otherwise Φ(w*, ·) ≡ x and X ⊇ {y₁ = w*}.
   * By step 2, there is δ′ ∈ Δ such that every C_{j′,a} ≢ 0 (as a polynomial in Z′) restricts
     to a nonzero polynomial in L along Z′_b(L). This excludes finitely many proper
     Zariski-closed sets. Fix such a δ′, and let 𝒫 := {(a, j′) : C_{j′,a} ≢ 0}.
5. **First level: powers of K.**
   * The vertex V := (μ, 0) lies in 𝒫, and so does some (0, j′) with j′ ≥ 1.
   * Put β* := min{j′/(μ − a) : (a, j′) ∈ 𝒫, a < μ} > 0, and let the edge 𝓔 consist of V and
     the points where the minimum is attained.
   * With σ = K^{−β*}σ̂, the edge terms have the common size K^{d−m−μβ*}. Every other term of
     𝒫 is smaller by a power K^{−η}, up to powers of L.
6. **Second level: powers of log K.**
   * For (a, j′) ∈ 𝓔 ∖ V, C_{j′,a}(Z′_b(L)) = π_aL^{D_a}(1 + O(1/L)) with π_a ≠ 0.
   * Along the solutions, L = −(β*/k)log K + O(log log K).
   * Put γ* := max{D_a/(μ − a) : (a, j′) ∈ 𝓔 ∖ V} ≥ 0, and let 𝓔₂ be V together with the points
     attaining it.
   * The second edge polynomial e(τ) := c_μτ^μ + Σ_{𝓔₂∖V} (2πi)^{−j′}π_a(−β*/k)^{D_a}τ^a has a
     nonzero root τ₀, because its lowest term has a < μ.
7. **Rouché.**
   * Put σ = K^{−β*}(log K)^{γ*}τ, and use ρ := σ^{1/k} as the variable. It is a holomorphic
     coordinate in u near 0, with u = κ^{−1/k}ρ(1 + O(ρ)), so L = log u is holomorphic in ρ on
     discs away from 0.
   * Divided by K^{d−m−μβ*}(log K)^{γ*μ}, the equation reads e(τ) + o(1), uniformly for τ near
     τ₀:
     * points of 𝓔 ∖ 𝓔₂ are smaller by a power of log K;
     * the terms (1 + O(1/L)) and L = −(β*/k)log K·(1 + O(log log K/log K)) give o(1);
     * points off 𝓔 are smaller by K^{−η}·polylog.
   * **E₁.** A term of E₁ is K^{d−m−j′}|σ|^a·|u|·polylog, coming from ∇_{Z′}C_{j′,a} ≢ 0, hence
     with C_{j′,a} ≢ 0, that is (a, j′) ∈ 𝒫.
     * Every point of 𝒫 lies on or below the edge line, so such a term is
       ≤ K^{d−m−μβ*}·K^{−β*/k}·polylog.
     * This is the step that needs generic δ′.
   * Rouché on a small circle around τ₀ (for each of the k values of ρ) gives a zero, hence an
     exponential point with u → 0. ∎

*Remark.* For μ = 1 the first edge is binomial, {(1, 0), (0, j₁)}, with j₁ the first level with
C_{j₁,0} ≢ 0. Then γ* = D, and the proof is that of LS⁺. The two-scale structure is needed
only for multiple roots, where several points can share the first edge with different powers
of L. Example C of `num/lss_check.py` is such a case.

## 4. Proof of Theorem PC

Fix X = {Φ = x}, with Φ − x irreducible of degree d ≥ 2, and a free curve W.
* **Case II: dim Z_ℝ(Φ_d) ≤ n − 2.** Theorem E applies at some puncture (Lemma D(b)).
* **Case I: dim Z_ℝ(Φ_d) = n − 1.** Take S, m, T and 𝒰 from Lemma D(a), and ξ₀ ∈ 𝒰.
  * **m = 1.** ξ₀ is a smooth real zero of Φ_d, and Lemma S applies (`CHART_COMPLETENESS.md`
    §2.8: Corollaries K1 and K2, or Theorem LS⁺).
  * **m ≥ 2 and (c) fails.** Some puncture has ∂_{v_P}S(ξ₀) ≠ 0, because the v_P span ℝⁿ. There
    Theorem E⁺ applies, by Lemma E.
  * **m ≥ 2 and (c) holds.**
    * If S is not a real multiple of a rational linear form: Lemma K(i) and Corollary K_S1.
    * If S = q·y and the roots of g_{ξ₀} vary: Lemma K(ii).
    * If S = q·y and the roots are constant: Corollary K_S2 if s^q takes some e^{w_r} on W.
      Otherwise take a rational ξ₀ ∈ U and apply Theorem LS_S at the puncture where s^q tends
      to e^{w_r}. Here X ≠ {q·y = w_r}, because d ≥ 2. ∎

*Remarks.*
* The proof uses Theorem E only in Case II and in the m = 1 branch through Lemma S. Theorem E⁺
  covers multiple factors where (c) fails, and Theorems K_S and LS_S cover those where it holds.
  The earlier residues, (A) and (B) of Theorem P, (P⁺-a) and (P⁺-b), and the residue of
  Theorem P⁺⁺, all fall into these cases.
* **Corollary Q₄.** For d = 4, Theorem P⁺⁺ left two kinds of case. In case (i) they are
  Φ₄ = λS² with S | Φ₃, S an irreducible real quadric (handled by K_S1), and Φ₄ = λℓ₁²ℓ₂² with
  ℓ₁ℓ₂ | Φ₃ (handled by K_S1, K_S2 or LS_S). In case (A) they are forms whose real zeros are all
  singular. Theorem PC covers all of them.
* The chart that produces the points depends on the case.
  * Theorem E and Theorem E⁺ points run into a puncture with Re y ~ −|y| and −|y|^{θ*}.
  * Kronecker and K_S points stay over a compact part of W.
  * LS⁺ and LS_S points approach a puncture at a logarithmic rate.

## 5. Numerical checks

* **`num/ks_check.py` (Theorem K_S, dense case).**
  * Setting: n = 3, Φ = λS² + S·(m·y) + Φ₂ + Φ₁ + c₀ with S = y₁² + y₂² − y₃², and W a generic
    line.
  * Φ₄ = λS² has no smooth real zero and S | Φ₃, so Theorems K and E⁺ do not apply at S.
  * Take ξ₀ = (1, √2, √3) on the cone, with ℓ′ = 2(1, √2, −√3) irrational. Lattice points
    p ≈ Kξ₀ are chosen with ℓ′·p ≈ g* (Kronecker).
  * For both roots of g and K = 10, …, 10⁶:
    * the exact solutions t_K satisfy K|t_K − t_pred| = O(1), between 0.04 and 27, depending on
      the offset |δ| ≈ 1–5 chosen by the Kronecker step;
    * ℓ′·Z − w* → 0, down to 10⁻⁵;
    * residuals are ≤ 10⁻³¹ relative to K².
* **`num/lss_check.py` (Theorem LS_S).**
  * Setting: the quartic residue Φ = λy₁²y₂² + αy₁y₂² + α′y₁²y₂ + βy₂² + β′y₁² + νy₁y₂ + Φ₁ + c₀.
    Theorems E, K, E⁺ and Lemma S are all blind there.
  * W = {(e^{w*}(1 + κt^k), t(1 + at), t(b + t))}.
  * **Simple root, k = 1 and k = 2.** σ ~ K⁻¹, and the leading prediction holds to relative
    error 10⁻⁵ at K = 10⁶.
  * **Double root.** σ ~ ±K^{−1/2}. The relative error decays like K^{−1/2}.
  * **Double root with C_{1,0} = 0.** The edge (2,0), (1,1), (0,2) has an L-dependent constant
    term, and σ ~ ±K⁻¹(log K)^{1/2}.
    * The solutions match the root of the frozen K-level polynomial to 10⁻⁸.
    * They match the two-scale leading term only up to a factor 1 + O((log K)^{−1/2}): 0.47 at
      K = 10, 0.21 at K = 10⁶. This is exactly as the second level predicts.
  * Residuals are ≤ 10⁻³⁹ relative to K².
* The ingredients from earlier notes have their own checks: `end_rouche_check.py` (Theorem E),
  `kronecker_check.py` (Theorem K), `ls_check.py`, `ls_plus_check.py` and `eplus_check.py`.

## 6. What this settles, and what it does not

* **Settled at paper level.** Existence of exponential points for every product X × W with X an
  irreducible hypersurface (additively free if d = 1) and W a free curve.
  * The route went through Theorem P, Theorems RA, LS and P⁺, Theorems E⁺, Q₂, LS⁺, P⁺⁺ and Q₃,
    and finally the two singular charts here.
* **Not settled.**
  * ~~*Zariski density* for these products. It is known only for points of Theorem K and
    Theorem E type (Theorems Z_K, Z_E). E⁺, LS and LS_S points accumulate at punctures, and the
    limit-set argument does not reach them.~~ *Done:* Theorem PCZ (`DENSITY_CURVE.md`), via a
    resultant along one ray of lattice points (Lemma RR) and Ax's theorem on the ray curve
    (Lemma A).
  * *Products X × W with dim W ≥ 2,* outside the real-part regime of Theorem G. The first step
    for surfaces is `PRODUCTS_SURFACE.md`.
  * *Non-products:* chart completeness (A7) for general V, density there, TRI and (CI).
    * *Curve fibres since then* (`CURVE_FIBRES.md`, Theorem PC_V) [P]. Lemma D and the charts of
      this note transfer to dim π₁(V) = n − 1, under (CI) and a K-adic schön condition. The
      single curve W becomes the K-adic tropical curve of the fibre, and a new edge chart needs
      no Kronecker or coincidence condition. The residual case is the analogue of the LS⁺/LS_S
      branch of §4: a rational linear factor with constant, omitted coincidence values.
* **Checks.**
  * An independent check of Lemma D, Theorems K_S and LS_S, and the case analysis is needed.
  * An expert should confirm that the class is new.
