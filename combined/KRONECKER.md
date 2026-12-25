# The Kronecker mechanism: exponential points where the End–Rouché method is blind

**Status.**
* **Lemma R, Theorem K, Lemma H, Theorems P and P′, and Theorems Z_K and Z_E** below are proved
  at paper level.
  They use only one-variable complex analysis (Rouché, the open mapping theorem), the structure
  of closed subgroups of ℂ, and elementary facts about hyperbolic polynomials. None of it is
  machine-checked.
* **Numerics** (`combined/num/kronecker_check.py`, output in `kronecker_check.out`) confirm the
  predicted solutions in both cases of Theorem K.
* **What this settles.** For products X × W, with X a hypersurface and W a free curve, this note
  closes the "real loci" gap of `END_ROUCHE_GENERAL.md` §5 except for an explicit, non-generic
  residue (Theorem P). With Theorem Z_E, which handles Theorem E's case, the exponential points
  are in fact *Zariski dense* outside a slightly larger residue (Theorem P′).
* **What it does not settle.** EAC for general V. §7 says what the same idea needs there.

Notation is that of `PROP_D.md`:
* X = {Φ = x} ⊆ ℂⁿ, with Φ of degree d and top form Φ_d;
* W ⊆ (ℂ^×)ⁿ an irreducible curve with punctures P and valuation vectors v_P ∈ ℤⁿ;
* C is the normalisation of W (with the points over W̄ ∖ W removed), and C̃ its universal cover.

On C̃ the logarithm log s = (log s₁, …, log s_n) is a single-valued holomorphic map, and
exp⁻¹(W) = {2πip + log s(c̃) : p ∈ ℤⁿ, c̃ ∈ C̃}.

Recall two facts.
* Σ_P v_P = 0, since each s_j has a principal divisor.
* If W is **free** (not in a coset of a proper subtorus), the v_P span ℝⁿ: otherwise some
  character s^m with m ⊥ all v_P would have no zeros or poles, hence be constant on W.

## 1. When Theorem E is blind: hyperbolic top forms

Theorem E (`PROP_D.md`) needs (⋆): a zero ζ of Φ_d with Re ζ ∈ ℝ_{<0}·v, for a puncture vector
v. Since Φ_d(−ζ) = ±Φ_d(ζ), the sign does not matter.

> **Lemma R.** Let v ∈ ℝⁿ with Φ_d(v) ≠ 0. Then no zero ζ of Φ_d has Re ζ ∈ ℝ^×·v **iff**
> Φ_d = Φ_d(v)·R, where R ∈ ℝ[y] is **hyperbolic in direction v**: for every u ∈ ℝⁿ, the
> polynomial s ↦ R(u + sv) has only real roots (Gårding).

*Proof.*
* (⇒) Fix u ∈ ℝⁿ. The roots t of f_u(t) = Φ_d(iu + tv) give zeros ζ = iu + tv, and
  Re ζ = (Re t)·v. So every root is purely imaginary, t = is.
* Now Φ_d(i(u + sv)) = i^d Φ_d(u + sv). So g_u(s) := Φ_d(u + sv) has degree d, leading
  coefficient Φ_d(v), and only real roots: g_u = Φ_d(v)·Π(s − s_j) with all s_j ∈ ℝ.
* Hence R := Φ_d/Φ_d(v) is real-valued on ℝⁿ, so it has real coefficients, and it is
  real-rooted in direction v.
* (⇐) Run the same computation backwards. ∎

So Theorem E fails at every puncture with Φ_d(v_P) ≠ 0 exactly when Φ_d is a complex multiple
of a real form, hyperbolic with respect to all those v_P.
* Examples: the light cone y₁² + y₂² − y₃² (hyperbolic for timelike v), y₁y₂y₃ (for v with all
  vᵢ ≠ 0), and real linear forms.
* These are precisely `disproof_side` Constructions 7 and 3, and Gallinaro's L × W.

Two standard facts about a form R that is hyperbolic in direction v:
* Every factor of R is hyperbolic. This is clear from real-rootedness of products. So every
  ℂ-irreducible factor R₁ is real up to a scalar.
* Each such line u + ℝv meets Z_ℝ(R₁) in deg R₁ points, counted with multiplicity. So
  dim Z_ℝ(R₁) = n − 1, and Z_ℝ(R₁) is Zariski dense in Z(R₁).

A real top form is therefore the typical blind spot, and its real zeros are plentiful. Those
real zeros are where the next mechanism lives.

## 2. Theorem K

Fix ξ₀ ∈ ℝⁿ ∖ {0} with Φ_d(ξ₀) = 0, and put:
* ℓ := ∇Φ_d(ξ₀) ∈ ℂⁿ, assumed ≠ 0, i.e. ξ₀ is a smooth point of Z(Φ_d) (note ℓ·ξ₀ = d·Φ_d(ξ₀) = 0);
* c := Φ_{d−1}(ξ₀);
* H := the closure of ℓ·ℤⁿ in ℂ, a closed subgroup;
* h: C̃ → ℂ, h := ℓ·log s, which is holomorphic and non-constant when W is free.

> **Theorem K.** Let d ≥ 2 and W a free curve. Suppose there are c̃₀ ∈ C̃ and g* ∈ H with
>
>   h(c̃₀) + c + 2πi·g* = 0.
>
> Then for every x ∈ ℂ, {Φ = x} × W has infinitely many exponential points. More precisely,
> for every large K there is a solution y = 2πip + log s(c̃) with |p − Kξ₀| bounded independently
> of K, and c̃ near c̃₀. In particular y/K → 2πiξ₀, and e^y stays in a compact part of W.

*Proof.*
1. **Linearisation on the sheets near Kξ₀.** Let p = Kξ₀ + δ with |δ| ≤ r, and let L = log s(c̃)
   with c̃ in a compact neighbourhood B of c̃₀.
   * Since Φ_d(ξ₀) = 0 and ℓ·ξ₀ = 0, Taylor expansion gives:
     * Φ_d(2πip + L) = (2πi)^d K^{d−1} ℓ·p + (2πi)^{d−1} K^{d−1} ℓ·L + O(K^{d−2});
     * Φ_{d−1}(2πip + L) = (2πi)^{d−1} K^{d−1} c + O(K^{d−2});
     * the lower-degree parts and x contribute O(K^{d−2}).
   * The constants depend only on r, B and Φ. Here ℓ·δ = ℓ·p, because ℓ·ξ₀ = 0. So
     F_K(c̃) := (Φ(2πip + log s(c̃)) − x) / ((2πi)^{d−1}K^{d−1}) = h(c̃) + c + 2πi ℓ·p + O(1/K),
     uniformly on B.
2. **Choice of the sheet (Kronecker).** Fix ε > 0.
   * Since ℓ·ℤⁿ is dense in H, compactness of H ∩ B̄(0, R₀) gives an r′ such that
     {ℓ·m : |m| ≤ r′} is ε-dense in H ∩ B̄(0, R₀). Here R₀ := |g*| + √n·|ℓ| + 1.
   * For each K let p₀ be a nearest lattice point to Kξ₀. Then ℓ·p₀ = ℓ·(p₀ − Kξ₀) lies in H and
     has modulus ≤ √n·|ℓ|. So g* − ℓ·p₀ ∈ H ∩ B̄(0, R₀), and there is m with
     |ℓ·m − (g* − ℓ·p₀)| < ε.
   * Put p := p₀ + m. Then |ℓ·p − g*| < ε and |p − Kξ₀| ≤ √n + r′ =: r, **uniformly in K**.
   * If H is discrete, the same argument gives ℓ·p = g* exactly.
3. **Rouché.** h − h(c̃₀) is non-constant, so it has an isolated zero at c̃₀. Choose a small
   coordinate circle around c̃₀ on which |h − h(c̃₀)| ≥ m₀ > 0. By steps 1–2,
   F_K = (h − h(c̃₀)) + 2πi(ℓ·p − g*) + O(1/K).
   With 2πε < m₀/2 and K large, Rouché gives a zero c̃_K inside the circle.
4. **Conclusion.** y_K := 2πip + log s(c̃_K) satisfies Φ(y_K) = x and e^{y_K} = s(c̃_K) ∈ W. Also
   |y_K| ≥ 2πK|ξ₀| − O(1), so these points are pairwise distinct for K far enough apart. Letting
   ε → 0 slowly gives c̃_K → c̃₀. ∎

*Remark (d = 1).* Here Φ = ℓ·y + c₀. The same computation is exact, with no K and no ξ₀ needed:
h(c̃) + c₀ − x + 2πiℓ·p = 0. This recovers the Kronecker part of Gallinaro's L × W theorem.

## 3. The line lemma, and the two cases of Theorem K

> **Lemma H.** Let W be free, ℓ ∈ ℂⁿ ∖ {0}, h = ℓ·log s on C̃. Then for every real line Λ ⊂ ℂ,
> h(C̃) ∩ Λ is a nonempty, relatively open subset of Λ.

*Proof.*
* **Image of each end.** Near a puncture P, the universal cover of a punctured disc is a
  half-plane Re w < log ρ, on which log s = v_P w + α_P + L_P(e^w) (`PROP_D.md` §2). So
  h = a_P w + b_P + O(e^{Re w}), with a_P := ℓ·v_P.
* **Half-planes in the image.** If a_P ≠ 0, Rouché on unit discs shows that h(C̃) contains a
  half-plane H_P = {Re((z − b_P)/a_P) < −R_P}. Since the v_P span ℝⁿ and ℓ ≠ 0, some a_P ≠ 0;
  and Σ_P a_P = 0.
* **A line not parallel to some boundary.** If Λ is not parallel to the boundary of some H_P,
  then Λ ∩ H_P is an open half-line.
* **A line parallel to every boundary.** Otherwise all nonzero a_P are real multiples of one
  α ≠ 0, and Λ = {Re(z/α) = const}.
  * Since Σ a_P = 0, both signs occur. So h(C̃) contains points with Re(z/α) arbitrarily
    negative and arbitrarily positive.
  * h(C̃) is open (open mapping theorem) and connected, so it meets Λ, in a relatively open
    set. ∎

> **Corollary K1 (dense case).** If ℓ·ℤⁿ is not discrete, the hypothesis of Theorem K holds
> for **every** free curve W, every x and all lower-order terms of Φ. So {Φ = x} × W has
> infinitely many exponential points.

*Proof.* A non-discrete closed subgroup H of ℂ ≅ ℝ² contains a line λℝ. Apply Lemma H to the
line Λ = −c − 2πiλℝ. ∎

ℓ·ℤⁿ is discrete iff ℓ = a·q₁ + b·q₂ with q₁, q₂ ∈ ℚⁿ and a, b ∈ ℂ linearly independent over
ℝ, or ℓ ∈ ℂ·ℚⁿ. For real ℓ (real top forms), discrete means ℓ ∈ ℝ·ℚⁿ: a **rational** normal
direction.

> **Corollary K2 (rational case).** Suppose ℓ = μq with q ∈ ℤⁿ primitive and μ ∈ ℂ^×. Then the
> hypothesis of Theorem K holds **iff the character s^q takes the value e^{−c/μ} on W**.

*Proof.* Here H = μℤ, and h = μ·(q·log s) is μ times a branch of log s^q. So h(c̃) + c + 2πiμk = 0
for some k ∈ ℤ iff s^q(c̃) = e^{−c/μ}. Every branch occurs for some k. ∎

Since s^q is non-constant on a free W, it omits at most finitely many values of ℂ^×. These are
the values that s^q takes on W̄ only at punctures P with q·v_P = 0.

## 4. Products with a curve: what is left

> **Theorem P.** Let n ≥ 2, d ≥ 2, and let W ⊆ (ℂ^×)ⁿ be a free irreducible curve. For every
> x ∈ ℂ, {Φ = x} × W has infinitely many exponential points, unless (A) or (B) holds:
>
> (A) Φ_d(v_P) = 0 for every puncture P of W; or
>
> (B) Φ_d = λR with R ∈ ℝ[y] hyperbolic with respect to every v_P with R(v_P) ≠ 0, and every
> irreducible factor of R of multiplicity one is, up to a scalar, a rational linear form q·y
> (q ∈ ℤⁿ primitive) such that:
>   * Φ_{d−1} = κ_q·λ·R/(q·y) on the hyperplane q^⊥, for a constant κ_q; and
>   * s^q omits the value e^{−κ_q} on W.
>
> Case (B) includes R with no factor of multiplicity one.

*Proof.*
1. **Theorem E, or a hyperbolic top form.** Assume (A) fails, so Φ_d(v_P) ≠ 0 for some P. If (⋆)
   holds at some puncture, Theorem E applies. Otherwise, by Lemma R, Φ_d = λR with R real and
   hyperbolic for every such v_P.
2. **A simple factor of degree ≥ 2.** Let R₁ be a factor of multiplicity one. Its real points off
   the other factors and off Sing Z(R₁) form a set S, open in Z_ℝ(R₁). S is Zariski dense in
   Z(R₁), because Z_ℝ(R₁) is and the removed set is a proper Zariski-closed subset. S is a real
   (n − 1)-manifold (by the implicit function theorem, since ∇R₁ is real and nonzero there), and
   it consists of smooth points of Z(Φ_d). At ξ ∈ S, the gradient
   ℓ(ξ) = λ·(R/R₁)(ξ)·∇R₁(ξ) is a complex multiple of the real vector ∇R₁(ξ).
   * If ∇R₁(ξ) ∉ ℝ·ℚⁿ for some ξ ∈ S, Corollary K1 applies.
   * Otherwise ξ ↦ [∇R₁(ξ)] is a continuous map from a connected component S₀ of S to a
     countable subset of the sphere, hence constant, = [q]. S₀ is open in the real
     (n − 1)-manifold of smooth real points, so it is Zariski dense in Z(R₁). Then m·∇R₁
     vanishes on S₀ for every m ⊥ q, hence on Z(R₁), so R₁ | m·∇R₁. Comparing degrees, m·∇R₁ ≡ 0. So R₁ is a polynomial
     in q·y alone, hence (being irreducible and homogeneous) a multiple of q·y.
3. **A simple rational linear factor.** For R₁ = q·y, at ξ ∈ S ⊂ q^⊥ we have ℓ = μ(ξ)q, with
   μ = λ·(R/(q·y))(ξ). Corollary K2 applies unless s^q omits e^{−c(ξ)/μ(ξ)} on W.
   * The function c/μ = Φ_{d−1}/(λR/(q·y)) is rational on q^⊥. If it is non-constant on S, it
     takes uncountably many values while s^q omits finitely many, so K2 applies somewhere.
   * If it is constant on S, it is constant on q^⊥: real points are Zariski dense there. That is
     the first condition of (B), and the second is the failure of K2. ∎

Case (B) is a coincidence condition: generic W, or generic lower-order terms, avoid it. Case (A)
can often be reduced further, since each v_P is then a rational real zero of Φ_d where Theorem
K may apply. I have not pursued it.

*Update (`CHART_COMPLETENESS.md` §2).* Both cases are now largely removed.
* Case (A) reduces to Theorem K, with Theorem BG, at the puncture directions v_P (Theorem RA).
* An omitted coincidence value is a boundary value at a puncture, and a log-scale chart there
  gives exponential points (Theorem LS, checked numerically in `num/ls_check.py`).
* What is left (Theorem P⁺) is doubly degenerate: every usable real zero of Φ_d is singular, or
  its next-order polynomial ν vanishes identically.
* At singular real zeros, Theorem E⁺ (§2.5 there) gives points from a multiple real factor at a
  puncture. With it, degree 2 is settled completely (Theorem Q₂).
* Theorem LS⁺ (§2.7 there) removes the LS-degenerate residue, and every smooth real zero gives
  points (Lemma S). Degree 3 is settled too (Theorem Q₃).
* `PRODUCTS_CURVE.md`, Theorem PC: every irreducible {Φ = x} of degree ≥ 2 times every free curve
  has infinitely many exponential points (existence; density open in part).

*Example of (B).* Take Φ_d = y₁y₂y₃ with Φ_{d−1} ≡ 0 (Construction 3, homogeneous). Then κ = 0
for each factor, and (B) requires every s_j to omit the value 1 on W. A generic line does not.

## 5. Zariski density

> **Theorem Z_K.** Let d ≥ 2, X = {Φ = x} irreducible, and W a free curve. Suppose Φ_d has a
> factor R₁ of multiplicity one for which either
>   (i) the set U ⊂ Z_ℝ(R₁) of smooth real zeros with ℓ·ℤⁿ non-discrete is Zariski dense in
>       Z(R₁); or
>   (ii) R₁ = q·y is rational, ℓ = μq there, and c/μ is non-constant on q^⊥.
> Then the exponential points of X × W are **Zariski dense** in X × W.

*Proof.*
* **The limit set.** Let 𝒵 ⊊ X × W be closed. Its closure in ℙⁿ × W̄ meets H_∞ × W̄ in a set of
  dimension ≤ n − 2. By Theorem K, every ([iξ₀], s₀) with ξ₀ ∈ U and s₀ ∈ W the image of a
  point of h_{ξ₀}⁻¹(Λ_{ξ₀}) is a limit of exponential points. Call this set of limit points 𝓛.
* **Case (i).** For each ξ₀, the admissible s₀ form an infinite set (the image of a real-analytic
  arc), so they are Zariski dense in W. U is Zariski dense in Z(R₁). So the Zariski closure of
  𝓛 contains ℙZ(R₁) × W̄, of dimension n − 1.
* **Case (ii).** 𝓛 contains the set {([iξ₀], s) : ξ₀ ∈ S, s^q = exp(−(c/μ)(ξ₀))}, inside
  ℙ(q^⊥) × W̄, which has dimension n − 1. Suppose 𝓛 ⊂ Y with dim Y ≤ n − 2.
  * Over a small open set O ⊂ [S], away from branch points, 𝓛 is a finite union of real-analytic
    graphs ξ ↦ s_k(ξ). Each set {ξ ∈ O : ([ξ], s_k(ξ)) ∈ Y_i}, for a component Y_i of Y, is
    closed, and these sets cover O. By Baire, one of them, say for (k, i), has interior.
  * Y_i cannot be a component that misses a Zariski-dense part of ℙ(q^⊥). So it is generically
    finite over ℙ(q^⊥), and s^q is algebraic over ℂ(ℙ(q^⊥)) on it.
  * Then exp(−c/μ) = s_k^q would be algebraic over ℂ(ξ) on an open set of real points. That is
    impossible: restricted to a generic complex line, exp of a non-constant rational function has
    an essential singularity.
* **Conclusion.** In both cases, the exponential points cannot all lie in 𝒵. ∎

> **Corollary.** Suppose Φ_d = λR with R real, and R has a factor R₁ of multiplicity one with
> dim Z_ℝ(R₁) = n − 1 that is not a rational linear form. Examples: an irreducible indefinite
> real quadratic form such as the light cone; a hyperbolic factor of degree ≥ 2; a real linear
> form with irrational direction. Then for every free curve W and every x with X irreducible,
> X × W has Zariski-dense exponential points.

*Proof.*
* S is a manifold. The set {ξ ∈ S : ∇R₁(ξ) ∈ ℝ·ℚⁿ} is a countable union of closed sets, and each
  has empty interior by the argument of Theorem P, step 2.
* By Baire, U is dense in S, hence Zariski dense in Z(R₁). (The existence of smooth real points
  for an irreducible R₁ with dim Z_ℝ = n − 1 is the real Nullstellensatz for hypersurfaces;
  Bochnak–Coste–Roy, Thm 4.5.1.) ∎

For n ≥ 3, with Φ nonlinear and X × W of this kind, dim π₁(V) = n − 1. This lies outside the
proved EAC classes I know of (Brownawell–Masser: π₁ dominant; Mantova–Masser: dim π₁ = 1 or
n = 2; Gallinaro: L × W). An expert should confirm this.

### 5.1 Zariski density in the case of Theorem E

The limit-set argument fails for Theorem E's solutions: they converge to punctures of W and give
only dimension n − 2. A sharper invariant works. At |y| ≈ K the end coordinate is exponentially
small, so the solutions are exponentially close to an *algebraic* family.

> **Theorem Z_E.** Let X = {Φ = x} be irreducible, and let W be a curve with a puncture vector v
> at which (⋆) of `PROP_D.md` holds. Then the exponential points of X × W are Zariski dense in
> X × W.

*Proof.*
1. **Solutions on every lattice point of an open cone.**
   * Roots persist (Rouché), and p_{tθ}(tω) = t^d p_θ(ω). So the set Θ of θ ∈ ℝⁿ for which
     p_θ(ω) = Φ_d(vω + 2πiθ) has a root with Re ω < 0 is an open cone.
   * Shrinking Θ, we may take that root to be a holomorphic branch ω₀(θ) of constant
     multiplicity m.
   * The proof of Theorem E is uniform for θ/|θ| in a compact subset of Θ. It needs only Kθ ∈ ℤⁿ.
     So for **every** k ∈ ℤⁿ in a closed subcone Θ′ with |k| large, there is a solution
     y(k) = v·w(k) + α + L(e^{w(k)}) + 2πik.
   * Here w(k) = |k|·ω₀(k/|k|) + O(1). So the end coordinate u(k) = e^{w(k)} satisfies
     |u(k)| ≤ e^{−c|k|}.
     *Review (REVIEW.md #E5):* the O(1) holds for a simple root. For multiplicity m it is
     O(|k|^{1−1/m}). Only |u(k)| ≤ e^{−c|k|} is used, and that holds in both cases. In step 2
     the Rouché circle must be chosen among m + 1 radii between e^{−c|k|/(2m)} and
     3^m·e^{−c|k|/(2m)}, so that it avoids the cluster of zeros; this is standard.
2. **Exponentially close algebraic solutions.**
   * Since |L(e^w)| = O(e^{−c|k|}), Rouché on a circle of radius e^{−c|k|/(2m)} gives a root w̃(k)
     of the *polynomial* equation Φ(v·w̃ + α + 2πik) = x, with |w(k) − w̃(k)| = O(e^{−c′|k|}).
   * So ỹ(k) := v·w̃(k) + α + 2πik ∈ X, and |y(k) − ỹ(k)| = O(e^{−c′|k|}).
   * k ↦ w̃(k) is a branch of an algebraic function, holomorphic near the real cone Θ′.
3. **A defining equation of a proper subvariety becomes exponentially small.**
   * Let 𝒵 ⊊ X × W be closed, containing all the y(k), and let g ∈ ℂ[y, s^{±1}] vanish on 𝒵 but
     not on X × W.
   * Near the puncture, s = s(u), and on X × W we have g = Σ_{j≥j₀} g_j(y)·u^j. Here g_j ∈ ℂ[y],
     and j₀ is the least j with g_j|_X ≢ 0.
   * Cauchy estimates give |g_j(y)| ≤ C(1 + |y|)^D ρ^{−j}. So g(y(k), s(u(k))) = 0 forces
     |g_{j₀}(y(k))| = O(|k|^D e^{−c|k|}), hence φ(k) := g_{j₀}(ỹ(k)) = O(e^{−c″|k|}).
4. **An algebraic function cannot do that.**
   * φ is algebraic over ℂ(k). If φ ≢ 0 on the branch, its minimal polynomial Σ aᵢ(k)Tⁱ has
     a₀ ≢ 0, and |a₀(k)| ≤ |φ(k)|·poly(|k|), because φ has polynomial growth.
   * In an open subcone where the top form of a₀ does not vanish, |a₀(k)| ≥ c|k|^{deg a₀} at
     every lattice point. This contradicts step 3.
   * So φ ≡ 0 near the real cone. The map (k, w̃) ↦ v·w̃ + α + 2πik is a submersion from
     {Φ(v·w̃ + α + 2πik) = x} onto X. Hence g_{j₀} vanishes on an open subset of X, so on X:
     a contradiction. ∎

The same argument should apply to Theorem E_m (`END_ROUCHE_GENERAL.md`), whose end coordinates
are also exponentially small. I have not written it out.

*Done after the review:* `DENSITY_EM.md`, Theorem Z_m. The argument applies as stated when one
term of the expansion dominates. When several terms tie, which can happen once m ≥ 2, density
needs X to be free. Freeness suffices, by a frequency-separation lemma and the functional
Lindemann–Weierstrass theorem.

> **Theorem P′ (Zariski density for products with a curve).** Let n ≥ 2, d ≥ 2, X = {Φ = x}
> irreducible, and W a free curve. The exponential points of X × W are Zariski dense unless
> (A) holds, or the following weakening (B₀) of (B) holds: in (B), drop the condition that s^q
> omit e^{−κ_q}.

*Proof.*
* If Theorem E applies at some puncture, Theorem Z_E gives density.
* Otherwise Φ_d is real hyperbolic, by Theorem P's proof.
* A simple factor that is not a rational hyperplane gives density by the Corollary to
  Theorem Z_K.
* A rational simple factor with c/μ non-constant gives density by Theorem Z_K(ii). ∎

In the remaining case, the solutions from K2 have limit set ℙ(q^⊥) × {s^q = e^{−κ_q}}, of
dimension n − 2. Density there needs one more idea.

*Done since:* `DENSITY_CURVE.md`, Theorem PCZ. The missing idea is to use one ray of lattice
points instead of the limit set. If the ray carries infinitely many exponential points, a
resultant in the ray parameter, with log u treated as a variable, shows that every polynomial
vanishing at them vanishes on an analytic "ray curve" (Lemma RR). By Ax's theorem the ray curve
is Zariski dense (Lemma A). This settles (B₀), and in fact density for every product of an
irreducible hypersurface of degree ≥ 2 with a free curve.

## 6. Agreement with the disproof side, and numerics

* **Construction 7 (light cone).** The disproof side found ≈ 7 solutions on *every* far sheet
  t·(3,4,5), near the points of L where s₁³s₂⁴ = s₃⁵.
  * This is exactly Corollary K2 at the rational isotropic point ξ₀ = (3,4,5), with
    ℓ = 2(3,4,−5) and c = 0: the condition s^q = e^{−c/μ} = 1 is s₁³s₂⁴s₃⁻⁵ = 1.
  * Corollary K1 adds a continuum of irrational isotropic directions, and with it Zariski
    density.
* **Construction 3 (y₁y₂y₃).** The disproof side recorded that Theorem E "says nothing" and that
  solutions come from next-order terms. This is Corollary K2 on the hyperplanes yⱼ = 0.
* **`kronecker_check.py`.** W is the line {A s = 1} in (ℂ^×)³. Newton runs at 50 digits from the
  predicted point (sheet p near Kξ₀, curve point t₀), followed by an independent check of
  |Φ(y) − x| and |A·e^y − 1|.
  * **Test 1 (K1):** Φ = y₁² + y₂² − y₃² + 3y₁ − 2iy₃ + 1 at irrational isotropic directions
    ξ₀ = (cos a, sin a, 1), a ∈ {1, 2.3}, three starting points t₀ on Re h = 0, and
    x ∈ {0, 7 − 3i, 1000}.
    * For every K ∈ {1000, 10⁴}, a solution was found near t₀, with |Φ(y) − x| ≤ 10⁻⁴¹ and
      |A e^y − 1| ≤ 10⁻⁴⁶.
    * |t − t₀| stays between 10⁻⁵ and 10⁻¹ instead of tending to 0. This is because the
      Kronecker mismatch ε = |ℓ·p − g*| (lattice search radius 6) does not shrink with K. The
      proof predicts exactly this: the error is O(ε + 1/K).
  * **Test 2 (K2):** Φ = y₁y₂y₃ + y₂² + 2y₁y₃ at ξ₀ = (0, cos a, sin a). The theory predicts
    s₁(t₀) = e^{−cot a}; this was tested for a ∈ {0.7, 1.2, 2.5}.
    * Solutions were found for every K ∈ {100, 1000, 10⁴} and every x, with
      |Φ(y) − x| ≤ 10⁻⁴¹. Since the mismatch is exactly 0 here, |t − t₀| decreases roughly like
      1/K: for a = 0.7 and x = 0, it is 1.5·10⁻³, 1.9·10⁻⁴, 1.1·10⁻⁵.
  * **Failures.** All Newton failures occurred at K = 10, or at K = 100 with x = 1000. These are
    pre-asymptotic: the error term is O((1 + |x|)/K).

## 7. Towards general V (carried out in `GENERAL_V.md`)

*Update.* The program below is carried out in `GENERAL_V.md`.
* Theorem GK reduces any complete-intersection V to its limit fibre T₁(ξ₀) at a real direction
  at infinity. There, X's linearised equations have **constant** coefficients, by Euler.
* Lemma H then applies verbatim when the fibres are curves.
* The remaining e ≥ 2 question is the amoeba–plane problem of that note's §5.
* *Update (`BOUNDARY_EAC.md`).* That question, "does the linearised map meet the closure of
  the lattice image?", is exponential-algebraic closedness for ker L × T, a linear space times a
  variety. Gallinaro proved that case (Selecta Math. 2023, Thm 8.8). So it holds whenever the
  linearised map is étale somewhere on T and the row space of L contains no rational vector.
  Otherwise one coincidence condition decides, as in Corollary K2.

The original sketch follows.

The proof of Theorem K uses three things:
1. a **degenerate bounded-scale leading system**: the σ = 0 system of `END_ROUCHE_GENERAL.md`,
   Φ_d(2πiξ₀) = 0, with a whole curve of solutions τ ∈ W;
2. its **linearisation** in (δ, log τ), whose lattice part ℓ·p fills a line (Kronecker);
3. a **topological** statement (Lemma H) that the linearised map on the solution family meets
   that line.

For general V with equations G₁, …, G_n, the analogue is as follows.
* Take a real ξ₀ for which the σ = 0 leading system G^top(2πiξ₀, τ) = 0 has a positive-dimensional
  solution family T.
* Linearise: ∇_y G_j^top(2πiξ₀, τ)·(2πiδ + log τ) + G_j^{top−1} = 0, j = 1, …, n, on T. The δ
  enter through a ℤⁿ-lattice image in ℂ^{n−dim T}.
* Ask whether the linearised map on T̃ meets the closure of that lattice image.

When dim T = 1 and only one equation degenerates, this is exactly Theorem K. In general, step 3
becomes a question about holomorphic maps from a cover of T to ℂ^k meeting a closed subgroup
(an intersection-theoretic version of Lemma H). That is the natural next target. It also
covers the "real loci" class of Bays–Kirby's reduction beyond products.
