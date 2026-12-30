# Non-reduced real components: branches at infinity (item 4 of `MISSING.md` §2.4)

The (M) rows of `PRODUCTS_SURFACE.md` §§2c, 2e and `ASSEMBLY_E2.md` §§1, 3, 3a at real
components. It treats components C′ of the cone C of X along which C is not reduced, with C′_ℝ
Zariski dense in C′. Notation as in `PRODUCTS_SURFACE.md` §§2c, 2e.

**Status (what this note does).**
* §1. **Lemma BI** [P]: near a generic real direction of C′, X is the union of the graphs of
  m_{C′} holomorphic normal displacements ν_b over C′ (the *branches*), each a convergent Puiseux
  series in ℓ(ξ)^{−1/k_b}. Each branch has a *weight* α_b < 1 and a leading normal vector. This
  needs only that X is irreducible: no complete intersection.
* §2. **Theorem BP** [P]: a branch of positive weight gives exponential points at every corner σ
  with N_σ invertible and N_σ^{−1}Im Ω_b in the open positive quadrant. No simplicity, no
  isolatedness, no root of any initial system, no (E), no freeness, no complete intersection.
* §3. Isolated roots: **Lemma BIR** [P] (roots of the weighted initial systems are the
  leading vectors of branches; isolated roots of any multiplicity are leading vectors) and
  **Proposition IR** [P] (Theorem E⁺⁺₂, Propositions UO, NP and Corollary KS₂⁺ at isolated
  roots of any multiplicity; under (TQ) every root of (#) is isolated).
* §4. **Corollary ZB** [P]: density of the points of Theorem BP, under (NT_b) or for free X;
  Corollaries Z⁺⁺₂, Z⁺⁺₂′, Z⁺₂, Z⁺₂′ at isolated roots of any multiplicity.
* §5. Weight ≤ 0: **Lemma NF** [P] (normal form on a branch, with fractional constant terms),
  **Theorem B0** [P, Gal] (the Kronecker chart on a branch), **Corollary RTB** [P; Gal when
  s = 0], **Proposition LSB** [P] (the log-scale charts on a branch, with first coincidence
  exponent e₁ ∈ (0, 1]).
* §6. The blind case of Corollary KS₂ at a multiple root of g: **Lemma KSB** [P]. A
  root of multiplicity μ ≥ 2 with n₀ ≠ 0 drifts at exponent 1/μ, and Proposition LSB needs no
  next-order condition there.
* §7. **Lemma HL** [P] (half-line form of Lemma E⁺⁺₂), **Corollary BPB** [P] (when Theorem BP
  is blind), **Corollary NRN** [P] (non-real reduced normals).
* §8. Sign failures: **Proposition SO** [P] (a transverse Puiseux term and balancing
  at the ray) and **Proposition SO₂** [P] (the curvilinear zero ray, at order K^{2α−1}).
* §9. The residue for real non-reduced components. §10. Numerics (three scripts, two of them at
  multiple roots).

## 1. Branches at infinity

**Setting.**
* X ⊆ ℂⁿ is an irreducible variety of dimension d := n − 2, X̄ ⊆ ℙⁿ its closure, H_∞ the
  hyperplane at infinity, and C ⊆ ℂⁿ the cone with X̄ ∩ H_∞ = ℙ(C) as sets.
* The boundary cycle is X̄·H_∞ = Σ_{C′} m_{C′}[ℙ(C′)], over the components C′ of C. If
  X = {Φ₁ = x₁, Φ₂ = x₂} is a complete intersection with C = Z(F₁, F₂) of pure dimension n − 2,
  then X̄ = Z(Φ̄₁, Φ̄₂) (homogenised), it meets H_∞ properly, X̄ ∩ H_∞ = Z(F₁, F₂) as schemes, and
  m_{C′} is the multiplicity of the scheme Z(F₁, F₂) along C′. So C is generically reduced along
  C′ iff m_{C′} = 1.
* C′ is a component of C. Fix linear forms ℓ: ℂⁿ → ℂ and ℓ′: ℂⁿ → ℂ^{d−1}, real if C′ is
  real, such that ξ ↦ (ℓ(ξ), ℓ′(ξ)) is a local biholomorphism of C′ near a given point ξ̂₀ of
  the smooth locus of C′_red, with ℓ(ξ̂₀) ≠ 0. Put **N := ker ℓ ∩ ker ℓ′**, a 2-dimensional
  complement of T_ξC′ for ξ near ℂ^×ξ̂₀. For n = 4, ℓ′ is one linear form.
* a(γ) is the point of C′ near ξ̂₀/ℓ(ξ̂₀) with ℓ(a(γ)) = 1 and ℓ′(a(γ)) = γ. By homogeneity,
  ξ = ℓ(ξ)·a(ℓ′(ξ)/ℓ(ξ)) for ξ ∈ C′ near ℂ^×ξ̂₀.
* For a small ball B ∋ [ξ̂₀] in ℙ(C′), R > 0 and an open interval I of length < 2π, the
  *sector* is U(B, R, I) := {ξ ∈ C′ : [ξ] ∈ B, |ℓ(ξ)| > R, arg ℓ(ξ) ∈ I}. On it fixed branches of
  ℓ(ξ)^{1/k} are chosen, and **the tube** is 𝒯 := {ξ + v : ξ ∈ U, v ∈ N, |v| < ε₁|ξ|}.

> **Lemma BI (branches at infinity) [P].** In this setting let [ξ̂₀] ∈ ℙ(C′) be generic, that is,
> off a proper Zariski-closed subset of ℙ(C′) depending only on X and C′. Then for B, ε₁ small
> and R large:
> * **(a) Sheets.** Let D₁, …, D_r be the components of the preimage of H_∞ in the normalisation
>   X̄^ν that map onto ℙ(C′), k_D ≥ 1 the pole order of y along D and e_D the degree of
>   D → ℙ(C′). Then Σ_D k_D e_D = m_{C′}.
> * **(b) Graphs.** X ∩ 𝒯 = ⋃_{b=1}^{m_{C′}} {ξ + ν_b(ξ) : ξ ∈ U}, for m_{C′} holomorphic maps
>   ν_b: U → N, pairwise distinct as functions. Each y ∈ 𝒯 has exactly one decomposition
>   y = ξ + v with ξ ∈ U, v ∈ N.
> * **(c) Puiseux form.** Each ν_b belongs to one sheet D, and with k := k_D,
>   ν_b(ξ) = Σ_{j≥1} a_{b,j}([ξ])·ℓ(ξ)^{1−j/k}, convergent for |ℓ(ξ)| > R, with a_{b,j}
>   holomorphic on B with values in N. A point of X̄^ν over [ξ̂₀] on D carries k branches, and
>   they are obtained from one of them by a_{b,j} ↦ ζ^{rj}a_{b,j}, ζ := e^{2πi/k}, r ∈ ℤ/k.
> * **(d) Weight.** Unless X = C′, each b has j_b := min{j : a_{b,j} ≢ 0} < ∞. Its **weight** is
>   α_b := 1 − j_b/k_b < 1, and A_b := a_{b,j_b}. On a slightly smaller sector,
>   |ν_b(ξ)| ≤ C|ξ|^{α_b}, |Dν_b(ξ)| ≤ C|ξ|^{α_b−1} and |D²ν_b(ξ)| ≤ C|ξ|^{α_b−2}.
> * **(e) Reduced case.** If m_{C′} = 1 there is one branch, with k = 1, so α ≤ 0.

*Proof.*
1. **Normalisation.** Let ν: X̄^ν → X̄ be the normalisation; it is finite and birational. The
   preimage of H_∞ is a divisor whose components either map onto components ℙ(C′) of ℙ(C) or
   map to proper closed subsets of ℙ(C). Exclude from ℙ(C′): the images of the latter; its
   intersections with the other components of ℙ(C); the image of Sing X̄^ν (codimension ≥ 2,
   since X̄^ν is normal); the images of the singular points of the D and of D ∩ D′; and the
   branch points of the finite maps D → ℙ(C′). This is a proper closed subset. For [ξ̂₀] off it,
   ν^{−1}([ξ̂₀]) = {q₁, …, q_s} consists of smooth points of X̄^ν, each on exactly one D, at
   which D is smooth and D → ℙ(C′) is étale. Since ν is proper, for a small neighbourhood 𝒱 of
   [ξ̂₀] in ℙⁿ, ν^{−1}(𝒱 ∩ X̄) is a disjoint union of small neighbourhoods 𝒲_i of the q_i.
2. **Local coordinates.** At q_i choose coordinates (z, γ) with D = {z = 0}. The coordinates
   y₁, …, y_n are regular on ν^{−1}(X) and have poles along D. Let k ≥ 1 be the pole order of y
   (k ≥ 1 since ν(D) ⊆ H_∞), and write y = z^{−k}A(z, γ) with A holomorphic and A(0, γ_i) ≠ 0
   (shrink 𝒲_i). The point (1 : y) = (z^k : A) tends to (0 : A(0, γ)), so ν(0, γ) = [A(0, γ)]
   ∈ ℙ(C′).
   * ℓ(A) is a unit near q_i, as ℓ(ξ̂₀) ≠ 0. Put z̃ := z·ℓ(A)^{−1/k} and γ̃ := ℓ′(A)/ℓ(A).
   * γ̃|_D is D → ℙ(C′) followed by the affine coordinates ℓ′/ℓ, which form a chart of ℙ(C′)
     near [ξ̂₀] by the choice of ℓ, ℓ′. So γ̃|_D is a chart of D at q_i, and (z̃, γ̃) are
     coordinates at q_i.
   * In them ℓ(y) = z̃^{−k} and ℓ′(y)/ℓ(y) = γ̃. So y = z̃^{−k}Σ_{j≥0} ã_j(γ̃)z̃^j with
     ℓ(ã₀) = 1, ℓ′(ã₀) = γ̃ and ã_j ∈ N for j ≥ 1. Since ν(0, γ̃) ∈ ℙ(C′), ã₀(γ̃) ∈ C′, so
     ã₀ = a, the same function at every q_i.
3. **(b) and (c).** Put ξ := z̃^{−k}a(γ̃) ∈ C′. Then y = ξ + Σ_{j≥1} ã_j(γ̃)z̃^{j−k}, and ξ
   determines γ̃ = ℓ′(ξ)/ℓ(ξ) and z̃ up to the k-th roots of unity, z̃ = ζ^rℓ(ξ)^{−1/k}. This gives
   the k branches ν_{i,r}(ξ) = Σ_j ζ^{rj}ã_j([ξ])ℓ(ξ)^{1−j/k} at q_i, holomorphic on U if B is
   small and R large. Each D has e_D points over [ξ̂₀], so there are Σ_D k_D e_D branches.
   * *Unique decomposition.* (ξ, v) ↦ ξ + v from C′ × N to ℂⁿ is a local biholomorphism along
     the compact set {ξ ∈ C′ : [ξ] ∈ B̄, |ξ| = 1} × {0}, on which it is injective, because
     T_ξC′ ⊕ N = ℂⁿ. So it is injective on a neighbourhood, and by ℂ^×-homogeneity on
     {[ξ] ∈ B̄, |v| < ε₁|ξ|}.
   * *Every point is on a branch.* If y ∈ X ∩ 𝒯, then [y] ∈ 𝒱 for B, ε₁ small and R large. So
     ν^{−1}(1 : y) lies in some 𝒲_i, y = ξ′ + ν_{i,r}(ξ′) for some r and ξ′ ∈ C′, and ξ′ = ξ by
     uniqueness.
   * *Distinct.* If ν_{i,r} ≡ ν_{i′,r′} on U with (i, r) ≠ (i′, r′), two disjoint open subsets
     of X̄^ν would have the same image, against birationality of ν.
4. **(a).** By the projection formula, ν_*(ν^*H_∞·[X̄^ν]) = H_∞·[X̄]. Near q_i the Cartier
   divisor ν^*H_∞ is cut out by 1/ℓ(y) = z̃^k. So ν^*H_∞ = Σ_D k_D[D] + Σ_{D′} k_{D′}[D′], the
   second sum over the components D′ that do not map onto ℙ(C′). Pushing forward,
   ν_*[D] = e_D[ℙ(C′)], and ν_*[D′] is a multiple of another component or 0. Comparing
   coefficients of [ℙ(C′)] gives Σ_D k_D e_D = m_{C′}.
5. **(d).** If every ã_j ≡ 0 (j ≥ 1) on one branch, then X ⊇ U, an open subset of C′, so X = C′.
   For the estimates, each term a_{b,j}([ξ])ℓ(ξ)^{1−j/k} is holomorphic and homogeneous of degree
   1 − j/k ≤ α_b on the conic set U, and the series converges uniformly with a geometric bound
   for |ℓ(ξ)| > R. So |ν_b| ≤ C|ξ|^{α_b} on U, and Cauchy's estimates on balls of radius c|ξ|
   give the bounds for Dν_b and D²ν_b on a slightly smaller sector.
6. **(e).** Σ_D k_D e_D = 1 forces one sheet with k = e = 1. Then α = 1 − j₁ ≤ 0. ∎

* **The complete intersection case.** Let X = Z(Φ₁ − x₁, Φ₂ − x₂) be reduced and irreducible
  with C = Z(F₁, F₂) of pure dimension n − 2. Z(Φ̄₁, Φ̄₂) ⊆ ℙⁿ is a complete intersection,
  hence Cohen–Macaulay, so it has no embedded components, and none of its components lies in
  H_∞, since Z(Φ̄₁, Φ̄₂) ∩ H_∞ = Z(F₁, F₂) has dimension n − 3. So it equals X̄, and
  X̄·H_∞ = [Z(F₁, F₂)] by the proper intersection, as used in the setting.
* **Non-complete intersections.** Nothing above uses equations of X. Theorem BP below therefore
  holds for every irreducible X, which bears on `MISSING.md` §2.4, "X not a complete
  intersection".

**Leading normal vectors.** Let C′ be real, with C′_ℝ Zariski dense in C′ (real type in the sense
of `ASSEMBLY_E2.md` §1), and let ξ̂₀ ∈ C′_ℝ be generic, |ξ̂₀| = 1 and ℓ(ξ̂₀) > 0.
* For real ξ near ±ξ̂₀ write Q_ξ := ℂⁿ/T_ξC′ and S_ξ: ℂⁿ → Q_ξ for the quotient map. T_ξC′ is
  the complexification of T_ξC′_ℝ, so Q_ξ has the real structure Q_{ξ,ℝ} := ℝⁿ/T_ξC′_ℝ ≅ ℝ².
  Composing with any real isomorphism Q_ξ ≅ ℂ² (for instance (∇S₁(ξ)·, ∇S₂(ξ)·) for real local
  equations S₁, S₂ of C′, as in `PRODUCTS_SURFACE.md` §2e) changes none of the conditions below.
* For a maximal cone σ = cone(v₁, v₂), **N_σ(ξ)** := S_ξ∘V_σ: ℝ² → Q_{ξ,ℝ}. It is invertible iff
  span_ℂσ ∩ T_ξC′ = 0.
* **The branches at ξ̂** (ξ̂ near ±ξ̂₀) are the branches on the sector containing arg ℓ(iξ̂), that
  is π/2 near ξ̂₀ and −π/2 near −ξ̂₀, with the principal branch of ℓ^{1/k} there.
* For a branch b of weight α := α_b > 0 at ξ̂, the **leading normal vector** is
  Ω_b(ξ̂) := (2πi)^{α−1}ℓ(ξ̂)^α S_ξ̂ A_b(ξ̂) ∈ Q_ξ̂, with (2πi)^α := (2π)^αe^{iπα/2} at ξ̂ near ξ̂₀.
  Then S_ξ̂ν_b(2πiKξ̂) = 2πiK^αΩ_b(ξ̂) + O(K^{α−1/k_b}), uniformly for ξ̂ near ξ̂₀. For a complete
  intersection, Ω_b(ξ̂) is the limit of the normalised displacement W of Theorem E⁺⁺₂ and
  Proposition NP (Lemma BIR).

> **Lemma ROT (the rotations of a sheet) [P].** Let b be a branch of weight α ∈ (0, 1) at ξ̂₀,
> on a sheet D with pole order k, and put j := j_b and q := k/gcd(j, k) ≥ 2. The leading
> normal vectors at ξ̂ and at −ξ̂ of the 2k branches of the same point q_i of D (the k at ξ̂ and
> their continuations to −ξ̂) form the set {εΩ_b(ξ̂) : ε ∈ R_b}, R_b := μ_q ∪ e^{iπα}μ_q, where μ_q
> is the group of q-th roots of unity. For every non-zero vector Ω ∈ Q_ξ̂, some ε ∈ R_b has
> Im(εΩ) ≠ 0.

*Proof.*
* *At ξ̂.* By Lemma BI(c) the other branches of q_i have a_{b,j} ↦ ζ^{rj}a_{b,j}, so
  A_b ↦ ζ^{rj}A_b. The ζ^{rj}, r ∈ ℤ/k, are exactly the q-th roots of unity.
* *At −ξ̂.* Here ℓ(2πiK(−ξ̂)) = −2πiKℓ(ξ̂), and a_{b,j} is a function of [ξ] = [−ξ]. Continuing
  ℓ^{1−j/k} from arg = π/2 to arg = 3π/2 multiplies it by e^{iπα}, and to arg = −π/2 by
  e^{−iπα} = e^{iπα}e^{2πij/k}, which lies in e^{iπα}μ_q. Also T_{−ξ̂}C′ = T_ξ̂C′, so
  S_{−ξ̂} = S_ξ̂. So the leading vectors at −ξ̂ are e^{iπα}μ_qΩ_b(ξ̂).
* *Non-real.* If Im(εΩ) = 0 for all ε ∈ μ_q, then q = 2 (for q ≥ 3 some ζ ∈ μ_q is not real,
  and Ω, ζΩ both real force Ω = 0) and Ω ∈ Q_{ξ̂,ℝ}. Then α = 1 − j/k with j/k ∈ ½ + ℤ, so
  α = 1/2 and e^{iπα} = i, and Im(iΩ) = Ω ≠ 0. ∎

This is the parity argument of step 3 of Theorem E⁺ (`CHART_COMPLETENESS.md` §2.5), for a branch.

## 2. The branch chart at positive weight

**Setting.** As above, with W ⊆ (ℂ^×)ⁿ an irreducible surface, n ≥ 4, and σ = cone(v₁, v₂) a
unimodular maximal cone of a fan structure on Trop(W) along which W has a regular corner: near
the corner point, W = {s = u^Vh(u)} with V = V_σ, h holomorphic and non-vanishing on a polydisc
|u_i| < ρ₀ (as in `PRODUCTS_SURFACE.md` §2c; for W schön at every maximal cone of a unimodular
refinement, and on an snc compactification at its crossing points, Lemma NS). Complete V to a
ℤ-basis (V | E) of ℤⁿ with inverse [V*; E*], fix a branch of log h near h(0), and put
e₀ := E*log h(0). Exponential points near the corner are y with e^y = u^Vh(u), |u_i| small.

> **Theorem BP (a branch of positive weight) [P].** Let X ⊆ ℂⁿ be irreducible of dimension
> n − 2, C′ a component of its cone C with C′_ℝ Zariski dense, ξ̂₀ ∈ C′_ℝ generic, and b a branch
> at ξ̂₀ of weight α := α_b ∈ (0, 1). Let σ be a maximal cone with a regular corner such that
> N := N_σ(ξ̂₀) is invertible and **N^{−1}Im Ω_b(ξ̂₀) lies in the open positive quadrant**. Then
> X × W has infinitely many exponential points y = ξ + ν_b(ξ), ξ ∈ C′, with e^y tending to the
> corner point. More precisely, there are an open cone Γ ⊂ ℝ² and R₁ such that every κ ∈ Γ ∩ ℤ²
> with |κ| ≥ R₁ carries exactly one such point with E*y = 2πiκ + E*log h(u) near the
> approximant below, and, with K := |ξ_ℝ(κ)| and ξ̂ := ξ_ℝ(κ)/K,
>   Re V*y = −2πK^α(N_σ(ξ̂)^{−1}Im Ω_b(ξ̂)) + O(K^{α−1/k_b} + K^{2α−1} + 1),
> so both end coordinates are at most e^{−cK^α}. Different κ give different points.
>
> Nothing else is assumed: X need not be a complete intersection or free, X × W need not be
> rotund, no condition (E) or (F) and no root of an initial system is used.

Here ξ_ℝ(κ) ∈ C′_ℝ is defined in step 1 of the proof. In the notation of Theorem E⁺⁺₂, with
t := (V*y − V*log h(u))/2πi − V*p, the estimate says Im t = K^α(N_σ(ξ̂)^{−1}Im Ω_b(ξ̂) + o(1)).

*Proof.*
1. **The projection along span σ.** N invertible means T_{ξ̂₀}C′ ∩ span_ℂσ = 0, so
   E*|_{T_{ξ̂₀}C′} is injective and Ξ := E*|_{C′} is a local biholomorphism of C′ onto a conic
   neighbourhood of ℂ^×E*ξ̂₀ in ℂ², homogeneous of degree 1, real on C′_ℝ. Let Ξ^{−1} be the
   inverse on a conic neighbourhood 𝒞. For κ ∈ ℝ² in a small open cone Γ₀ around ℝ₊E*ξ̂₀ put
   ξ_ℝ(κ) := Ξ^{−1}(κ) ∈ C′_ℝ. By ℂ-homogeneity Ξ^{−1}(2πiκ) = 2πiξ_ℝ(κ), and DΞ^{−1} is
   homogeneous of degree 0 and D²Ξ^{−1} of degree −1.
   * For v ∈ ℂⁿ and ξ ∈ C′ near ℂ^×ξ̂₀, write v = τ + Vβ with τ ∈ T_ξC′ and β ∈ ℂ², which is
     unique since T_ξC′ ⊕ span_ℂσ = ℂⁿ. Then E*v = E*τ and V*v = V*τ + β, and S_ξv = N_σ(ξ)β.
     So **V*v − V*(DΞ(ξ))^{−1}E*v = N_σ(ξ)^{−1}S_ξv**.
   * Extend ν_b to the tube by ν̃_b(ξ + v) := ν_b(ξ), using Lemma BI(b). Then ν̃_b is holomorphic
     and satisfies the estimates of Lemma BI(d), and segments of length o(K) near 2πiKξ̂ stay in
     the tube.
2. **The approximant.** For κ ∈ Γ₀ ∩ ℤ², |κ| large, and ξ ∈ C′, consider
   Φ°_κ(ξ) := Ξ^{−1}(2πiκ + e₀ − E*ν_b(ξ)) on B_κ := {ξ ∈ C′ : |ξ − 2πiξ_ℝ(κ)| ≤ MK^α}.
   * |E*ν_b| ≤ C₁K^α on B_κ, and Ξ^{−1} is C₂-Lipschitz on the relevant region, by homogeneity.
     So |Φ°_κ(ξ) − 2πiξ_ℝ(κ)| ≤ C₂(|e₀| + C₁K^α) ≤ MK^α for M := 2C₁C₂ and K large.
   * |Φ°_κ(ξ) − Φ°_κ(ξ′)| ≤ C₂C₃K^{α−1}|ξ − ξ′| by the bound on Dν̃_b along the segment.
   * So Φ°_κ is a contraction of the complete metric space B_κ, with fixed point ξ°(κ). The
     point y°(κ) := ξ°(κ) + ν_b(ξ°(κ)) lies on X and satisfies E*y° = 2πiκ + e₀.
3. **Its real part.** Put w := e₀ − E*ν_b(ξ°), so |w| ≤ CK^α. Taylor expansion of Ξ^{−1} at 2πiκ
   gives ξ° = 2πiξ_ℝ + (DΞ(ξ_ℝ))^{−1}w + O(K^{2α−1}), and ν_b(ξ°) = ν_b(2πiξ_ℝ) + O(K^{2α−1}),
   by the bounds on D²Ξ^{−1} and Dν̃_b. So, by the identity of step 1, with v := ν_b(2πiξ_ℝ),
   V*y° = 2πiV*ξ_ℝ + V*(DΞ)^{−1}e₀ + N_σ(ξ̂)^{−1}S_ξ̂ v + O(K^{2α−1}).
   * 2πiV*ξ_ℝ is purely imaginary, V*(DΞ)^{−1}e₀ is bounded, and N_σ(ξ̂) is real.
   * S_ξ̂v = 2πiK^αΩ_b(ξ̂) + O(K^{α−1/k}), and Re(2πiK^αΩ) = −2πK^αIm Ω.
   * Hence Re V*y° = −2πK^αN_σ(ξ̂)^{−1}Im Ω_b(ξ̂) + O(K^{α−1/k} + K^{2α−1} + 1).
   * Let 𝒦 ∋ ξ̂₀ be a compact neighbourhood in C′_ℝ ∩ S^{n−1} on which N_σ(ξ̂)^{−1}Im Ω_b(ξ̂)
     stays in a compact subset of the open quadrant, and Γ := {κ ∈ Γ₀ : ξ_ℝ(κ)/|ξ_ℝ(κ)| ∈ int 𝒦}.
     Since α − 1/k, 2α − 1 and 0 are all < α, for κ ∈ Γ and K large both coordinates of
     Re V*y° are ≤ −2cK^α.
4. **The end of W.** For y with |e^{V*y}| ≤ δ componentwise, the map u ↦ e^{V*y}h(u)^{−V*} is a
   contraction of {|u_i| ≤ ρ₀/2} into itself, for δ small. Let u(y) be its fixed point; it is
   holomorphic in y and |u(y)| ≤ C|e^{V*y}|. Since V*V = I and E*V = 0, a point s = e^y with
   E*y ∈ E*log h(u(y)) + 2πiℤ² satisfies s^{V*} = u h(u)^{V*} and s^{E*} = h(u)^{E*}, so
   s = u^Vh(u) ∈ W, using VV* + EE* = I. Conversely every point of W near the corner arises so.
5. **The true point.** On B′ := {ξ ∈ C′ : |ξ − ξ°(κ)| ≤ 1}, Re V*(ξ + ν_b(ξ)) differs from
   Re V*y° by O(1), so it is ≤ −cK^α, and u(ξ + ν_b(ξ)) is defined. Put
   Φ_κ(ξ) := Ξ^{−1}(2πiκ + E*log h(u(ξ + ν_b(ξ))) − E*ν_b(ξ)).
   * E*log h(u) − e₀ and its derivative in ξ are O(e^{−cK^α}).
   * So Φ_κ is a contraction of B′ with constant ≤ ½, and |Φ_κ(ξ°) − ξ°| = |Φ_κ(ξ°) − Φ°_κ(ξ°)|
     ≤ Ce^{−cK^α} ≤ ½. It maps B′ into itself and has a unique fixed point ξ(κ), with
     |ξ(κ) − ξ°(κ)| ≤ 2Ce^{−cK^α}.
   * y := ξ(κ) + ν_b(ξ(κ)) lies on X, and E*y = E*log h(u(y)) + 2πiκ. By step 4, e^y ∈ W. The
     estimate for Re V*y is that of step 3, and |u_i| ≤ Ce^{Re(V*y)_i} ≤ e^{−cK^α}.
6. **Distinct.** y determines u(y), hence E*log h(u(y)), hence κ = (E*y − E*log h(u(y)))/2πi.
   Γ ∩ ℤ² is infinite. ∎

* **What replaces the root.** In Theorems E⁺₂, E⁺⁺₂ and Propositions UO, NP the root of an
  initial system served to locate a point of X with a prescribed normal displacement. Lemma BI
  supplies those points directly, and the fixed point of step 2 needs only |Dν_b| = o(1).
* **The open quadrant.** It is the sign condition of Theorem E⁺₂ and the condition of Theorem
  E⁺⁺₂, Im ω₀ ∈ S_ξ̂₀(relint σ). It depends on the branch only through the leading vector, and
  only through its imaginary part.
* **snc corners.** At a crossing point of an snc compactification (Lemma NS(a), (d)), V need not
  be a ℤ-basis. Then take (V | E) ∈ GL_n(ℚ), parametrise the end by w = log u as in Lemma NS(d),
  solve for w (not u) by the contraction of step 4, and let κ range over the lattice E*ℤⁿ. The
  proof is otherwise unchanged.

## 3. Isolated roots

> **Lemma RIZ (Rouché at an isolated zero, with a parameter) [P].** Let P be a metric space,
> p₀ ∈ P, B̄ ⊂ ℂ^N a closed ball and F: P × B̄ → ℂ^N continuous, with F(p, ·) holomorphic on B.
> Suppose w₀ ∈ B is the only zero of F(p₀, ·) in B̄, of local degree μ. Then there are a
> neighbourhood P₀ of p₀ and η > 0 such that every holomorphic G: B̄ → ℂ^N with
> sup_{∂B}|G − F(p, ·)| < η for some p ∈ P₀ has exactly μ ≥ 1 zeros in B, counted with
> multiplicity.

*Proof.* Put m := min_{∂B}|F(p₀, ·)| > 0. By continuity of F and compactness of ∂B there is a
neighbourhood P₀ with sup_{∂B}|F(p, ·) − F(p₀, ·)| < m/2 for p ∈ P₀. With η := m/2 every such G
satisfies |G − F(p₀, ·)| < m ≤ |F(p₀, ·)| on ∂B. By Rouché's theorem for holomorphic maps
(Aizenberg–Yuzhakov, *Integral representations and residues*, §2; Lloyd, *Degree theory*,
Ch. 1), G has as many zeros in B as F(p₀, ·), counted with multiplicity. That number is the
local degree μ = dim_ℂ 𝒪_{w₀}/(F(p₀, ·)) of the isolated zero, which is ≥ 1. ∎

This is the argument of the proof of Theorem TR° (`CURVE_FIBRES.md`), with the parameter made
explicit.

> **Lemma BIR (branches and weighted initial systems) [P].** Let X = {Φ₁ = x₁, Φ₂ = x₂} be a
> reduced irreducible complete intersection with C = Z(F₁, F₂) of pure dimension n − 2, and let
> C′, S₁, S₂, the orders o_{i,j}, the leading forms Q_{i,j} and the initial systems I(α; ξ, W)
> be as in Proposition NP (`PRODUCTS_SURFACE.md` §2e). Let ξ̂₀ ∈ C′_ℝ be generic, and write
> Ω_b in the coordinates S_ξ = (∇S₁(ξ)·, ∇S₂(ξ)·).
> * **(a)** For every branch b of weight α_b ∈ (0, 1), I(α_b; ξ̂, Ω_b(ξ̂)) = 0 for ξ̂ near ξ̂₀, and
>   Ω_b(ξ̂) ≠ 0. For a branch of weight 0, (2πi)^{−1}S_ξ̂A_b(ξ̂) is a root of
>   G(ξ̂; ·) = I(0; ξ̂, ·), the system of Corollary KS₂⁺.
> * **(b)** Conversely, let α ∈ (0, 1) and let W₀ ≠ 0 be an isolated root of I(α; ξ̂₀, ·), of
>   local degree μ. Then some branch b has α_b = α and Ω_b(ξ̂₀) = W₀.
> * **(c)** In particular Theorem E⁺⁺₂ (α = 1 − 1/m, I = Q + c/2πi), Proposition UO
>   (α = 1 − 1/m₂) and Proposition NP hold with "simple" replaced by "isolated", as special cases
>   of Theorem BP: the open-quadrant condition on Im W₀ is that of Theorem BP for this branch.

*Proof.*
1. **The expansion.** Let y = 2πiKξ̂ + v with ξ̂ ∈ C′_ℝ near ξ̂₀, |ξ̂| = 1, v ∈ N and
   |v| ≤ MK^α, and put w := (2πi)^{−1}S_ξ̂v and W := K^{−α}w. Near generic points of C′,
   Φ_{i,j} − Σ_{|a|=o}A_{i,j,a}S^a lies in (S₁, S₂)^{o+1}, o := o_{i,j}, with uniform constants on
   a compact neighbourhood and then, by homogeneity, on a conic one. Since S_k(2πiKξ̂) = 0,
   * S_k(y) = (2πiK)^{δ_k}S_k(ξ̂ + v/2πiK) = (2πi)^{δ_k}K^{δ_k−1}(w_k + O(|w|²/K));
   * A_{i,j,a}(y) = (2πiK)^{deg A}(A_{i,j,a}(ξ̂) + O(|v|/K));
   * the part in (S)^{o+1} is O(K^{j−o−1}|w|^{o+1}).

   So Φ_{i,j}(y) = (2πi)^jK^{j−(1−α)o}(Q_{i,j}(ξ̂; W) + O(K^{α−1})), and dividing Φ_i − x_i by
   (2πi)^{d_i}K^{e_i(α)} gives I_i(α; ξ̂, W) + O(K^{−η}), with η > 0, uniformly for |W| ≤ M. This
   is the normalisation of Proposition NP, with the base point exactly on C′_ℝ.
2. **(a).** On the branch, y_K := 2πiKξ̂ + ν_b(2πiKξ̂) ∈ X, and W_K := K^{−α}(2πi)^{−1}S_ξ̂ν_b
   → Ω_b(ξ̂) with α := α_b. Since Φ_i(y_K) = x_i, step 1 gives I(α; ξ̂, W_K) = O(K^{−η}), and in
   the limit I(α; ξ̂, Ω_b(ξ̂)) = 0. Ω_b ≠ 0 because S_ξ̂ is injective on N and A_b(ξ̂) ≠ 0 at
   generic ξ̂. Weight 0 is the same computation with α = 0 and W_K → (2πi)^{−1}S_ξ̂A_b(ξ̂).
3. **(b).** Let ŝ: ℂ² → N be the inverse of (2πi)^{−1}S_ξ̂₀|_N. By step 1 and Lemma RIZ (with
   P a point, F = I(α; ξ̂₀, ·), and a ball around W₀ containing no other root), for every large K
   the system Φ(2πiKξ̂₀ + K^αŝ(W)) = x has a solution W_K with W_K → W₀. The point
   y_K := 2πiKξ̂₀ + K^αŝ(W_K) lies on X and in the tube 𝒯, since K^α = o(K). By Lemma BI(b),
   y_K = ξ + ν_{b_K}(ξ) with ξ ∈ C′ and ν_{b_K}(ξ) ∈ N, and by uniqueness of the decomposition
   ξ = 2πiKξ̂₀. Pass to a subsequence with b_K = b. Then K^{−α}(2πi)^{−1}S_ξ̂₀ν_b(2πiKξ̂₀) → W₀ ≠ 0.
   * By Lemma BI(c), (2πi)^{−1}S_ξ̂₀ν_b(2πiKξ̂₀) is
     Σ_j (2πi)^{−1}S_ξ̂₀a_{b,j}(ξ̂₀)(2πiKℓ(ξ̂₀))^{1−j/k}.
     At generic ξ̂₀ the finitely many a_{b,j} with 1 − j/k ≥ α that are ≢ 0 do not vanish at ξ̂₀.
   * So the limit exists and is non-zero only if the first non-zero term has exponent α. Then
     α_b = α, and the limit is Ω_b(ξ̂₀).
4. **(c).** By (b) the isolated root gives a branch, and Theorem BP at that branch, with the
   same σ, gives the points. ∎

> **Proposition IR (isolated roots of any multiplicity) [P].** In Theorem E⁺⁺₂, Corollary
> E⁺⁺₂′, Propositions UO and NP and Corollary KS₂⁺ (`PRODUCTS_SURFACE.md` §2e), the word
> "simple" can be replaced by "isolated", with the same conclusions; the existence of points
> also follows directly, without Lemma BI. Moreover:
> * **(a)** Under (TQ) at ξ̂₀, every root of (#) is isolated, so Theorem E⁺⁺₂ needs no condition
>   on the root beyond Im ω₀ ∈ S_ξ̂₀(relint σ) for a σ with N_σ(ξ̂₀) invertible.
> * **(b)** Under (TQ) and c₂(ξ̂₀) ≠ 0, in Proposition UO, for a root line λ₁ of Q₁(ξ̂₀; ·) of any
>   multiplicity ν, every W₀ = r₀λ₁ with r₀^{m₂}Q₂(ξ̂₀; λ₁) = −c₂/2πi is an isolated root of the
>   limit system, of local degree ν.
> * **(c)** In Corollary KS₂⁺, an isolated root w₀ of G(ξ₀; ·) of local degree μ gives at each
>   lattice point of Theorem GK's step 3 exactly μ zeros near the GK zero, counted with
>   multiplicity, as Corollary KS₂ does for g.

*Proof.* The uses of simplicity in the four proofs are these.
1. **Continuation in ξ̂** (Theorem E⁺⁺₂, step 4; Proposition NP, "W₀ continues to ξ̂ near ξ̂₀").
   Only a zero of the normalised system near W₀, for ξ̂ near ξ̂₀, is needed, not a continuous
   root branch. Lemma RIZ with P := a neighbourhood of ξ̂₀ in C′_ℝ, F(ξ̂, W) := I(α; ξ̂, W), and
   G the normalised system at a lattice point p (which is F(ξ̂(p), ·) + O(K^{−η}) + O(K^C|u|) on
   B̄) gives μ ≥ 1 zeros in B, for every p in a smaller cone with K large.
2. **The open quadrant** (step 3). Choose the ball B around W₀ and P₀ so small that
   N_σ(ξ̂)^{−1}Im W stays in a compact subset of the open quadrant for W ∈ B̄, ξ̂ ∈ P₀. Then every
   zero in B reaches the end, as in step 3, and the u-terms are O(e^{−cK^θ}) on B̄. This is the
   only place where the position of the zero enters.
3. **Distinct points** (step 5). This uses only that y determines u, hence t mod ℤ², hence p
   mod Vℤ². Several zeros over one p are allowed; different classes of p give different points.
4. **Proposition UO, step 2.** Simplicity of the root line was used only to make W₀ a simple
   root of the limit system. Under (TQ) the map W ↦ (Q₁(ξ̂₀; W), Q₂(ξ̂₀; W)) has no zero on
   ℂ² ∖ 0, so it is finite and all its fibres are finite: every root of the limit system is
   isolated. This also proves (a), for (#).
   * For (b): near W₀ = r₀λ₁ write Q₁(ξ̂₀; W) = l(W)^ν·e(W) with l a linear form vanishing on λ₁
     and e(W₀) ≠ 0. By Euler, ∂_{λ₁}Q₂(W₀) = m₂Q₂(W₀)/r₀ = −m₂c₂/(2πir₀) ≠ 0. So
     {Q₂ = −c₂/2πi} is a smooth curve at W₀ transverse to {l = 0}, and the local degree, the
     intersection multiplicity of {l^ν = 0} with it, is ν.
5. **Corollary KS₂⁺.** Near the GK zero τ₀, where h(τ) := (L log τ + 2πiLp)/2πi is a local
   biholomorphism onto a neighbourhood of w₀ (Theorem BG gives an étale τ₀), the limit system is
   τ ↦ G(ξ₀; h(τ)). Its zeros near τ₀ are those of h − w₀, since w₀ is isolated, and its local
   degree at τ₀ is that of G(ξ₀; ·) at w₀, namely μ. Steps 2–4 of Theorem GK go through with
   Lemma RIZ in place of the inverse function theorem, with g = Lp near g* as the parameter.
   This proves (c).
6. **Corollary E⁺⁺₂′** uses simplicity only through Theorem E⁺⁺₂.

In the proofs of Theorem E⁺⁺₂ and Propositions UO and NP nothing else uses simplicity. The
algebraic approximant in the density corollaries does (§4). ∎

* **Theorem E⁺₂** (curvilinear) never needed simplicity for existence: its step 4 is Rouché in
  one variable on a circle around ω₀, and every root of a non-zero polynomial is isolated.
* So after Proposition IR the row "(M), non-curvilinear, any orders" of `ASSEMBLY_E2.md` §1 reads
  "a weight α ∈ (0, 1) whose initial system has an isolated root W₀ ≠ 0 …", and under (TQ)
  "simple" disappears from the rows of Theorem E⁺⁺₂ and Proposition UO. Theorem BP removes the
  root condition altogether (§§2, 9).

## 4. Density at branch charts

> **Corollary ZB (density at BP points) [P].** Assume Theorem BP. Put
> ā(ξ) := N_σ(ξ)^{−1}Im Ω_b(ξ) for ξ ∈ C′_ℝ near ξ̂₀.
> * **(a)** Suppose **(NT_b)**: for each d ∈ ℤ² ∖ 0, d·ā(ξ) does not vanish identically near ξ̂₀.
>   Then the exponential points of X × W are Zariski dense in X × W.
> * **(b)** If X is free, they are Zariski dense without (NT_b).

*Proof.* We follow `DENSITY_EM.md` §§2–5 and Corollaries Z⁺₂, Z⁺₂′.
1. **Approximants.** Step 2 of Theorem BP works for κ in a complex conic neighbourhood of
   Γ ∩ {|κ| ≥ R₁}, and the fixed point of a contraction depending holomorphically on κ is
   holomorphic. So y°(κ) := ξ°(κ) + ν_b(ξ°(κ)) is holomorphic there.
   * y°(κ) ∈ X and π(y°(κ)) = κ, where π := (E* − e₀)/2πi: X → ℂ² is a polynomial map. Its
     derivative at y°(κ) is invertible: on the branch, D(E*(ξ + ν_b)) = DΞ + O(K^{α−1}).
   * So y° is a local inverse of the dominant, generically finite map π, its coordinates are
     algebraic over ℂ(κ), and y° is a local biholomorphism onto an open subset of X. Since X is
     irreducible, a polynomial vanishing on y°(U′), U′ open, vanishes on X (Lemma 3 there).
   * By step 5 of Theorem BP, |y(κ) − y°(κ)| ≤ Ce^{−cK^α} at the lattice points.
2. **Expansion.** Let f ∈ ℂ[y, s^{±1}] vanish at all exponential points and not on X × W.
   Near the corner, f(y, u^Vh(u)) = Σ_j f_j(y)u^j with f_j polynomials of bounded degree,
   support in finitely many translates of ℕ², and ‖f_j‖ ≤ Mρ₁^{−|j|}, as in §3 of
   `DENSITY_EM.md`. supp_X := {j : f_j|_X ≢ 0} is non-empty, and 𝒩 := conv(supp_X) + ℝ²_{≥0}.
3. **Directions.** At the exponential points, log|u| = Re V*y − Re V*log h(u) = Re V*y + O(1),
   so by Theorem BP, −log|u^j| = 2πK^α⟨j, ā(ξ̂)⟩ + O(|j|K^a), with
   a := max(α − 1/k_b, 2α − 1, 0) < α, and ā(ξ̂) lies in a compact subset of the open quadrant.
   On an open subcone Γ″ the minimising face Δ of 𝒩 in the direction ā is constant, with a
   uniform gap ⟨j − j₀, ā⟩ ≥ δ₂ + c₃|j − j₀| for j ∈ supp_X ∖ Δ, j₀ a vertex of Δ.
4. **The estimate (★).** Divide f(y, e^y) = 0 by u^{j₀}. The terms off Δ add up to
   O(|κ|^De^{−δ₂K^α}). Put g_j(κ) := ⟨j − j₀, V*y°(κ) − V*log h(0)⟩ and c_j := f_j∘y°. For
   j ∈ Δ, ⟨j − j₀, ā⟩ ≡ 0 on Γ″, so Re g_j = O(K^a), and replacing (y, log u) by
   (y°, V*y° − V*log h(0)) changes u^{j−j₀} by a factor 1 + O(e^{−cK^α}) and |e^{g_j}| ≤ e^{O(K^a)}.
   So G(κ) := Σ_{j∈Δ} c_j(κ)e^{g_j(κ)} satisfies |G(κ)| ≤ C|κ|^{D′}e^{−c₄K^α} on Γ″ ∩ ℤ².
5. **(a), the vertex case.** Under (NT_b), d·ā ≢ 0 for the finitely many differences d of
   vertices of 𝒩, so on an open subcone Δ = {j₀}. Then G = c_{j₀}, an algebraic function that is
   super-polynomially small at the lattice points of an open cone. As in §4 of `DENSITY_EM.md`,
   the constant term of its minimal polynomial over ℂ[κ] is a non-zero polynomial bounded by
   poly(|κ|)|c_{j₀}(κ)| there, which is impossible. So c_{j₀} ≡ 0, and f_{j₀} vanishes on X by
   step 1, against j₀ ∈ supp_X.
6. **(b), the face case.** Check the hypotheses of Proposition Z_m′ with θ := α. Fix a line
   κ₀ + te, e ∈ ℤ² ∩ int Γ″. Along it V*y° is algebraic in t, so it has a Puiseux expansion at
   t = ∞ with finitely many terms of positive exponent and an analytic rest in t^{−1/N}.
   * The term of exponent 1 comes from 2πiV*ξ_ℝ(κ₀ + te) = 2πitV*ξ_ℝ(e) + (analytic in 1/t), by
     homogeneity; the rest of V*y° is O(t^α). So h_j(e) = ⟨j − j₀, 2πiV*ξ_ℝ(e)⟩ is purely
     imaginary.
   * For real t, Re g_j(κ₀ + te) = O(t^a) for j ∈ Δ, by step 4. In the Puiseux expansion the
     real parts of the coefficients of t^r with r > a therefore vanish. So Re P_j involves only
     exponents ≤ a < θ.
   * c_j(κ₀ + te) = f_j(y°(κ₀ + te)) is algebraic of polynomial growth, so it is t^Dĉ_j(t^{−1/N}).
   * (★) holds with e^{−c₄ℓ(κ)^θ}, by step 4.

   Proposition Z_m′ then excludes f when X is free. ∎

* **Density at isolated multiple roots.** Let ω₀ be an isolated root, of any multiplicity, in
  Theorem E⁺⁺₂ or Proposition UO or NP. By Lemma BIR(b) it is Ω_b(ξ̂₀) for a branch b, and
  Corollary ZB applies at b. So **Corollaries Z⁺⁺₂ and Z⁺⁺₂′ hold at isolated roots of any
  multiplicity**, with (NT⁺⁺) read for ā = N_σ^{−1}Im Ω_b, and Ω_b(ξ) the continuation of the
  root along the branch. The density of the exponential points of X × W is a property of all of
  them, so it does not matter which of the μ points over a lattice class is used.
* **Curvilinear components (Corollaries Z⁺₂, Z⁺₂′).** A root ω₀ of the edge polynomial E_ξ̂₀ of
  Theorem E⁺₂, of any multiplicity, is also the leading vector of a branch, with
  Ω_b(ξ̂₀) = ω₀·S_ξ̂₀v_*(ξ̂₀). The proof is that of Lemma BIR(b): the points of Theorem E⁺₂ have
  base point 2πiξ(p) shifted along span σ by O(K^{θ*}), and by uniqueness of the decomposition
  this moves the base point on C′ by O(K^{θ*}), which changes S_ξ̂ν_b by O(K^{2θ*−1}) = o(K^{θ*}).
  So Corollaries Z⁺₂ and Z⁺₂′ hold at multiple edge roots too, with (NT) unchanged, since there
  ā(ξ) is a positive multiple of β(ξ) for every branch.
* **Why the cluster causes no trouble.** At a multiple root the approximants of Corollary Z⁺⁺₂
  form a cluster of algebraic functions that may meet. On one branch, the approximant y° is the
  local inverse of π along that branch, which is étale there by step 1; that is all §§2–5 of
  `DENSITY_EM.md` use. The true point is then e^{−cK^α}-close to y° (Theorem BP, step 5), not
  only (e^{−cK^α})^{1/μ}-close to some point of the cluster.

## 5. Branches of weight ≤ 0: the Kronecker and log-scale charts on a branch

A branch of weight ≤ 0 stays at bounded distance from a translate of the cone. Near 2πiKξ₀ it
is the graph of a reduced smooth component, with a constant shifted by the branch and with
corrections in powers of K^{−1/k}.

> **Lemma NF (normal form on a branch) [P].** Let b be a branch of weight α_b ≤ 0 at a generic
> ξ̂₀ ∈ C′_ℝ, k := k_b. For ξ₀ ∈ C′_ℝ near ξ̂₀ with |ξ₀| = 1 put L := S_{ξ₀} (in gradient
> coordinates, L = (∇S₁(ξ₀); ∇S₂(ξ₀)), whose row space is the conormal of C′ at ξ₀, as for a
> reduced component). For y = 2πiKξ₀ + Z in the tube, y lies on the branch b iff
>
>   E_b(Z) := LZ + c_b + Σ_{0<i<k} K^{−i/k}c_{b,i} + K^{−1}N_b(Z) + R_b(K, Z) = 0,
>
> where c_b := −L a_{b,k}(ξ₀) (so c_b = 0 if α_b < 0), c_{b,i} := −(2πiℓ(ξ₀))^{−i/k}L a_{b,k+i}(ξ₀)
> are constants, N_b is a polynomial of degree ≤ 2 in Z, R_b is holomorphic in Z and
> R_b = O(K^{−1−1/k}(1 + |Z|)³) for |Z| ≤ K^{1/4}, uniformly for ξ₀ near ξ̂₀.

*Proof.* For y in the tube write y = ξ(y) + n(y) with ξ(y) ∈ C′, n(y) ∈ N (Lemma BI(b)). Both
maps are holomorphic and ℂ^×-equivariant, n vanishes on C′, and Dn(ξ) is the projection P_ξ onto
N along T_ξC′. y lies on the branch iff n(y) = ν_b(ξ(y)). Expand at ξ₀:
* n(2πiKξ₀ + Z) = 2πiK·n(ξ₀ + Z/2πiK) = P_{ξ₀}Z + (2πiK)^{−1}½D²n(ξ₀)[Z, Z] + O(|Z|³/K²);
* ξ_Z := ξ(2πiKξ₀ + Z) = 2πiKξ₀ + O(|Z|), with [ξ_Z] = [ξ₀] + O(|Z|/K) and
  ℓ(ξ_Z) = 2πiKℓ(ξ₀)(1 + O(|Z|/K)).
* In ν_b(ξ_Z) = Σ_j a_{b,j}([ξ_Z])ℓ(ξ_Z)^{1−j/k}, only j ≥ k occurs (α_b ≤ 0). The term j = k is
  a_{b,k}(ξ₀) + O(|Z|/K), with the O(|Z|/K) linear in Z up to O(|Z|²/K²). The terms
  j = k + i, 0 < i < k, are (2πiKℓ(ξ₀))^{−i/k}a_{b,k+i}(ξ₀) + O(K^{−1−i/k}|Z|). The term j = 2k is
  a constant times K^{−1}, up to O(K^{−2}|Z|), and the rest is O(K^{−1−1/k}).

Apply S_{ξ₀}, which kills T_{ξ₀}C′ and maps N isomorphically onto Q_{ξ₀}; then
S_{ξ₀}P_{ξ₀}Z = LZ. Collecting terms gives the stated form, with N_b collecting the quadratic term
of n, the linear term of a_{b,k} and the constant of j = 2k. ∎

* This is the form of `PRODUCTS_SURFACE.md` §3, E_i = L_i·Z + c_i + (2πiK)^{−1}N_i(Z) + …, with
  two changes: the constant c_b belongs to the branch, and constant terms K^{−i/k}c_{b,i} of
  fractional order may precede the K^{−1} term. They do not depend on Z, because along the branch
  the tangential position enters only through [ξ], at relative order 1/K.
* For a reduced component (k = 1) there are no fractional terms and c_b = (Φ_{1,d₁−1}(ξ₀),
  Φ_{2,d₂−1}(ξ₀)) up to the row normalisation.

> **Theorem B0 (the Kronecker chart on a branch) [P, Gal].** Let n ≥ 4, W ⊆ (ℂ^×)ⁿ a free
> irreducible surface, X ⊆ ℂⁿ irreducible of dimension n − 2, C′ a component of C with C′_ℝ
> Zariski dense, b a branch of weight ≤ 0 at a generic ξ̂₀ ∈ C′_ℝ, and ξ₀ ∈ C′_ℝ near ξ̂₀ generic.
> Suppose (E) holds for L = S_{ξ₀} on W, and either (F) holds for L or the coincidence value that
> Proposition BR attaches to (L, c_b) lies outside its exceptional set B. Then X × W has
> infinitely many exponential points y = 2πip + log s on the branch b, with |p − Kξ₀| bounded
> and s in a compact subset of W. For s(ξ₀) = 1, under the condition of Remark GG₁ (a component
> of the fibre over w* on which the remaining row is non-constant), Gallinaro's theorem is not
> used; for s = 2 it is not used either.

*Proof.* This is Theorem GK (`GENERAL_V.md` §2) and Corollary GG (`BOUNDARY_EAC.md` §6.2), with
the branch equation E_b of Lemma NF in place of the normalised equations of X.
1. **Expansion.** For p = Kξ₀ + δ, |δ| ≤ r, and τ in a compact subset of W, put
   Z := 2πiδ + log τ. Then E_b(Z) = 2πiLp + L log τ + c_b + O(K^{−1/k}), since Lξ₀ = 0 by Euler
   (ξ₀ ∈ T_{ξ₀}C′). This is step 1 of Theorem GK with c := c_b; condition (a) there concerns the
   limit fibre, which for a product is W itself.
2. **The boundary solution.** Theorem BG, or Proposition BR(c) when (F) fails, gives τ₀ ∈ W and
   g* in the closure H of Lℤⁿ with L log τ₀ + c_b + 2πig* = 0, at a point where L∘dlog is
   invertible on T_{τ₀}W (with Remark GG₁ in its case, and no equation left for s = 2).
3. **Kronecker and Rouché.** Steps 3 and 4 of Theorem GK choose p with |Lp − g*| < ε and
   |δ| ≤ r(ε), and solve E_b(2πiδ + log τ) = 0 for τ near τ₀ by Rouché, the limit map
   τ ↦ L log τ + c_b + 2πiLp being a local biholomorphism near τ₀. The zero τ_K gives
   y := 2πip + log τ_K, which lies on the branch, hence on X, with e^y = τ_K ∈ W. |y| ≍ K, so
   infinitely many are distinct. ∎

* No complete intersection, no condition (CI) and no smoothness of C at ξ₀ is used: the branch
  is a smooth graph near 2πiKξ₀, which is what Theorem GK needs from X.
* This contains Corollary KS₂ (weight 0, the branches of a root w₀ of g, §6) and Corollary KS₂⁺,
  without any condition on the root.

> **Corollary RTB (real non-reduced components with a branch of weight ≤ 0) [P; Gal when s = 0].**
> Let n = 4, W free and schön, X ⊆ ℂ⁴ an irreducible surface with X × W free and rotund, and C′ a
> real component of C (C′_ℝ contains an arc) along which C need not be reduced. Suppose some
> branch b over C′ has weight α_b ≤ 0.
> * **(a)** If C′ lies in no rational hyperplane, X × W has infinitely many exponential points.
> * **(b)** If C′ lies in a rational hyperplane q^⊥ and is not a plane, write
>   w*_b(ξ) := e^{−c_{b,M}(ξ)} for the coincidence value of the branch at ξ ∈ C′_ℝ (§3 of
>   `PRODUCTS_SURFACE.md`, with c_b). Then X × W has infinitely many exponential points,
>   without Gallinaro's theorem, unless w*_b is constant on an arc and either (b1) it is
>   attained and no component F of χ^{−1}(w*_b) has both χ submersive somewhere on F and h_F
>   non-constant, or (b2) it is omitted and (ν_b) of Proposition LSB below fails.

*Proof.* As Corollary RT (`PRODUCTS_SURFACE.md` §2i), whose steps use the reduced component
only through the chart at the chosen real point.
1. **The generic s.** Step 1 of Corollary RT uses only C′: s(ξ) = 0 at all but countably many
   points of an arc in case (a), and s(ξ) = 1 in case (b).
2. **(E) failing on an arc.** Lemmas EF and D2 use only ker L(ξ) = T_ξC′ and W (their proofs, in
   `PRODUCTS_SURFACE.md` §§1–2d). They give a rational R with C′ + R_ℂ = C′ and W fibred by
   curves in T_R-cosets. r = 2 would make C′ the rational plane R_ℂ, excluded in both cases. So
   r = 1, W is T_R-invariant, and Lemma CYL (with Theorem PCZ or Lemma AH) gives the points.
3. **(a).** Otherwise (E) holds on a subarc. At a point ξ₀ of it with s = 0, generic for Lemma BI,
   (F) holds, and Theorem B0 applies.
4. **(b).** If w*_b(ξ) is not constant on any arc, then, as in the bullet on irrational planes
   after Corollary RT, it is attained and outside the finite set B at generic ξ, and Theorem B0
   with Remark GG₁ applies at a component F of χ^{−1}(w*_b) on which χ is a submersion and h_F
   is not constant; h_F constant on such components for an arc of values makes W invariant
   under a one-dimensional subtorus (that bullet), and Lemma CYL applies. If w*_b is constant
   and omitted, Theorem GC, which uses only W, q and r, gives a coincidence curve in case (α) or
   a corner with the sign condition, and Proposition LSB gives the points under (ν_b); h_D is not
   constant by Lemma HD(c), which uses only W. If it is constant and attained, Theorem B0 with
   Remark GG₁ applies at a component F as in (b1), if there is one. What is left is (b1) and
   (b2). ∎

* Compare Corollary RT: for a reduced component the only branch has weight ≤ 0, and Corollary
  RTB(a) is Corollary RT(s = 0) for it.
* (b1) is the case of Proposition LSᵢ (non-reduced fibres of χ). I have not re-checked its proof
  on a branch, so (b1) is kept in the residue as it stands.

**The log-scale charts on a branch.** Let s(ξ₀) = 1, with row space ∩ ℚⁿ = ℚq, and row-reduce
E_b as in §3 of `PRODUCTS_SURFACE.md`: AL = [q; L₂′]. The first row of AE_b is

  q·Z + c_{b,M} + Σ_{0<i<k} K^{−i/k}c^{(1)}_{b,i} + K^{−1}N^{(1)}_b(Z) + O(K^{−1−1/k}(1 + |Z|)³),

and the second has the same form with L₂′, c″_b, c^{(2)}_{b,i} and N^{(2)}_b. Define the **first
coincidence exponent** e₁ ∈ (0, 1] and **coefficient** M_b:
* if some c^{(1)}_{b,i} ≠ 0, then e₁ := i₁/k for the least such i₁, and M_b := c^{(1)}_{b,i₁}, a
  non-zero constant (a *fractional drift* of the coincidence value);
* otherwise e₁ := 1 and M_b(Z) := N^{(1)}_b(Z) (up to the factor (2πi)^{−1} of §3).

**(ν_b)** means: M_b is not identically zero along the chart family. It holds automatically when
e₁ < 1.

> **Proposition LSB (the log-scale charts on a branch) [P].** In the setting of Theorem LS₂(α),
> LS₂(β) or LS₂c (`PRODUCTS_SURFACE.md` §§4, 4a), with the equations of X replaced by the branch
> equation E_b of a branch of weight ≤ 0 (so c := c_b, w* := w*_b), and (ν) replaced by (ν_b),
> the conclusions hold, with log K replaced by e₁ log K in the rates:
> * in (α) and (β), log|u| = −(e₁/k_D)log K + O(log log K), and O(1) when e₁ < 1;
> * at a corner, (Re log u₁, Re log u₂) = e₁ log K·(−Re(1/Λ), Re(ζ/Λ)) + O(log log K).
>
> (CC), the Kronecker condition of (α), the disc condition of (β), and the role of h_D and of
> Lemma HD are unchanged.

*Proof.* In the three proofs, the X-equations enter only through the two rows on the
coincidence branch q·p = −j₀, and only through:
* (i) the leading part LZ + c, which fixes j₀ and gives, on the coincidence branch, the exact
  identity q·Z + c_M = log(χ(s)/w*) and the second row 2πiL₂′·δ + (L₂′·v_ρ)L + h_D(γ) + c″ + O(u);
* (ii) the next term of row 1, (2πiK)^{−1}N₁′(Z), through its size K^{−1}·polylog, its
  non-vanishing along the chart family (ν), and the slow variation of log N₁′ in δ (case (β));
* (iii) errors smaller than the term of (ii) by a power of K, and o(1) errors in row 2.

For E_b, (i) holds with c_b. Row 1 reads

  κu^{k_D}(1 + O(u)) + K^{−e₁}M_b(Z) + O(K^{−e₁−η}polylog) = 0

for some η > 0 (the gap to the next exponent, or 1/k), with |Z| = O(log K). This is (ii) and
(iii) with K^{−e₁}M_b in place of (2πiK)^{−1}N₁′. When e₁ < 1, M_b is a non-zero constant, so
(ν_b) holds, log M_b does not depend on δ, and the Rouché circles of step 6 of Theorem LS have
|u|^{k_D} ≍ K^{−e₁} with an O(1) error in log|u|. The u-dependence of row 1 at order K^{−e₁}
enters only through the factor (1 + O(u)), and through N^{(1)}_b at order K^{−1}|u|; both are
negligible, so no condition (u-dom) is needed. The fractional terms of row 2 are o(1). The
comparison roots of Theorem LS₂c become
L₁⁰ = Λ^{−1}[log(−e^{−B′}K^{−e₁}M_b/κ̂(0, 0)) + 2πim] = −(e₁/Λ)log K + O(log log K). Every other
step is unchanged. ∎

* **Theorem GC** uses only W, q, r and the omitted value, so in case (γ) it supplies the
  coincidence curve or the corner for Proposition LSB.
* **What a fractional drift does.** For e₁ < 1 the coincidence value of the branch moves:
  q·Z + c_{b,M} + K^{−e₁}M_b + … = 0 says χ(s) = w*_b(1 − K^{−e₁}M_b + …). An omitted w*_b is then
  approached at the log scale |u|^{k_D} ≍ K^{−e₁}, and no next-order non-degeneracy is needed.
* **Not covered here.** e₁ = 1 with (ν_b) failing, where the deeper levels (exponents in
  (1/k)ℤ, > 1) would need Theorem LS₂⁺ and Proposition UD on a branch; their u-corrections
  compete with fractional levels, and I have not checked those proofs for this. And the s = 2
  charts (Theorem BC₂, Proposition BC₂ᵢ) on a branch, which arise only at rational planes.

## 6. The blind case of Corollary KS₂ at a multiple root of g

**Setting** (Corollary KS₂, `PRODUCTS_SURFACE.md` §2c). (E⁺₂1) and condition (c) hold:
F₁ = S^mT, Φ_{1,d₁−m+i} = S^iT_i (0 ≤ i ≤ m), g_ξ(w) := Σ_i T_i(ξ)w^i, ℓ₁ := ∇S(ξ₀),
ℓ₂ := ∇F₂(ξ₀), c₂ := Φ_{2,d₂−1}(ξ₀). Use the coordinates z = (ℓ₁·, ℓ₂·) on Q_{ξ₀}. As in step 1 of
Theorem K_S, (2πiK)^{−(d₁−m)}(Φ₁(2πiKξ₀ + Z) − x₁) = Σ_{j≥m}(2πiK)^{m−j}P_j(Z) with
P_j(Z) := Σ_i (1/i!)D^iΦ_{1,d₁−j+i}(ξ₀)[Z^i] and P_m(Z) = g_{ξ₀}(ℓ₁·Z). Let N be the complement
of Lemma BI and, for a root w₀ of g_{ξ₀}, let v₀ ∈ N be the vector with z(v₀) = (w₀, −c₂). Put
**n₀ := P_{m+1}(v₀)**.

> **Lemma KSB (the branches at a root of g) [P].** Let ξ̂₀ ∈ C′_ℝ be generic and ξ₀ near it.
> * **(a)** Every branch over C′ has weight ≤ 0, and z(ν_b(2πiKξ₀)) → (w_b, −c₂) with w_b a root of
>   g_{ξ₀}. A root w₀ of multiplicity μ is w_b for exactly μ branches. So c_b = (−w_b, c₂) is the
>   constant of Corollary KS₂ (up to sign conventions of the rows).
> * **(b)** Every fractional correction c_{b,i} (0 < i < k_b) of Lemma NF has zero ℓ₂-component.
> * **(c)** If μ ≥ 2 and n₀ ≠ 0, the μ branches at w₀ form one sheet with k = μ, and their first
>   fractional correction has exponent 1/μ, with ℓ₁-component ζ^r(−μ!n₀/(2πi g^{(μ)}(w₀)))^{1/μ},
>   r ∈ ℤ/μ. If μ = 1, the branch at w₀ has k = 1 and no fractional corrections.
> * **(d)** Let s(ξ₀) = 1, with rational q = aℓ₁ + bℓ₂ in the row space. The first coincidence
>   exponent of Proposition LSB of every branch at w₀ is e₁ = 1/μ, with M_b ≠ 0, when μ ≥ 2,
>   n₀ ≠ 0 and a ≠ 0, that is, q ∉ ℂ∇F₂(ξ₀). If a = 0, or if the branches at w₀ have no
>   fractional corrections, then e₁ = 1 and the q-row of every branch has the form of §3 of
>   `PRODUCTS_SURFACE.md`.
>
> The same holds for m = 2 without (c) when θ* ≤ 0, with the quadratic g of the last step of the
> proof of Corollary KS₂.

*Proof.*
1. **Bounded displacement.** Let y = 2πiKξ₀ + v ∈ X with v ∈ N, |v| ≤ K^{α′}, α′ < 1. As in step 1
   of Theorem K_S, by (c) each part Φ_{1,d₁−j}, j ≤ m, is S^{m−j}T_{m−j}, and
   S(y) = (2πiK)^{δ−1}(ℓ₁·v + O(|v|²/K)), T_i(y) = (2πiK)^{deg T_i}(T_i(ξ₀) + O(|v|/K)). So the
   normalised first equation is g_{ξ₀}(ℓ₁·v) + O((1 + |v|)^{m+1}/K) = 0. Since F₂(ξ₀) = 0 and
   ∇F₂(ξ₀) = ℓ₂, the second is ℓ₂·v + c₂ + O((1 + |v|)²/K) = 0.
   Since T(ξ₀) ≠ 0, |g(w)| ≥ c|w|^m for large |w|, so |v|^m ≤ C(1 + |v|^{m+1}/K + |v|^{2m}/K^m),
   and |v| is bounded. Every branch value ν_b(2πiKξ₀) is such a v (Lemma BI(b)), with
   |ν_b| ≤ CK^{α_b}, α_b < 1. So α_b ≤ 0, and every limit point of z(ν_b(2πiKξ₀)) is (w, −c₂) with
   g_{ξ₀}(w) = 0. By the Puiseux form the limit exists; call it (w_b, −c₂).
2. **Counting.** For K large and outside the finitely many K where two branch values coincide
   (the difference of two distinct Puiseux series has no zeros for large K), the points of
   X ∩ (2πiKξ₀ + N) in the tube are the m distinct values 2πiKξ₀ + ν_b(2πiKξ₀). By Lemma RIZ,
   applied to the normalised system in v near v₀, whose limit (g(ℓ₁·v), ℓ₂·v + c₂) has the
   isolated zero v₀ of local degree μ, those near v₀ number at most μ. So n(w₀) ≤ μ(w₀) for the
   number n(w₀) of branches with w_b = w₀. Since Σ n(w₀) = m = Σ μ(w₀) (Lemma BI(a)), equality
   holds. This proves (a).
3. **(b).** The second equation at y = 2πiKξ₀ + ν_b(2πiKξ₀) reads ℓ₂·ν_b = −c₂ + O(1/K), since
   ν_b is bounded. So the Puiseux terms of ℓ₂·ν_b with exponents in (−1, 0) vanish. By Lemma NF,
   these are the ℓ₂-components of the c_{b,i}, up to the factor (2πiℓ(ξ₀))^{−i/k}.
4. **(c).** Write g_{ξ₀}(w) = (w − w₀)^μe(w), e(w₀) = g^{(μ)}(w₀)/μ!. On a branch at w₀,
   v = v₀ + o(1) and ℓ₁·v − w₀ = o(1). The first equation is
   (ℓ₁·v − w₀)^μe(w₀)(1 + o(1)) + (2πiK)^{−1}(n₀ + o(1)) + O(K^{−2}) = 0, using
   P_{m+1}(v) = n₀ + o(1). With n₀ ≠ 0 this gives ℓ₁·v − w₀ = ζ^r(−n₀/(2πiKe(w₀)))^{1/μ}(1 + o(1)),
   one value of r for each of the μ branches. The μ values are permuted cyclically when arg K
   (that is, arg ℓ) goes once around, so they form one sheet with k = μ. For μ = 1 the implicit
   function theorem gives ℓ₁·v as a power series in 1/K, so k = 1.
5. **(d).** The q-row is a·(row 1) + b·(row 2), and by (b) and (c) its fractional terms are a
   times the ℓ₁-components. ∎

* **What the blind case at a multiple root becomes.** Let s = 1 with w* = w*_b omitted, at a root
  of multiplicity μ ≥ 2 (constant along C′, as in the remark after Corollary KS₂).
  * If n₀ ≠ 0 and q ∉ ℂ∇F₂(ξ₀), Proposition LSB applies with e₁ = 1/μ, after Theorem GC has
    supplied a coincidence curve in case (α) or a corner with the sign condition. **No
    next-order condition is needed**: the drift itself is the next order. The points approach the
    boundary at |u|^{k_D} ≍ K^{−1/μ}. This is the surface form of Theorem LS_S, whose first level
    has β* = 1/μ when the analogue of n₀ is non-zero.
  * Otherwise e₁ = 1 and each branch has the normal form of §3. Proposition LSB with e₁ = 1 is
    then Theorems LS₂ and LS₂c on the branch, under (ν_b).
  * With w* attained (and s = 1), Theorem B0 with Remark GG₁ applies at every root, simple or not.
* So the item "the blind case with an omitted rational coincidence at a multiple root of g" of
  `ASSEMBLY_E2.md` §3 item 6 shrinks to: **(ν_b) failing** at every branch of the root, when
  n₀ = 0 or q ∈ ℂ∇F₂(ξ₀) (deeper levels, as in Theorem LS₂⁺, are not checked on a branch); and the
  s = 2 case, which needs C′ to be a rational plane.
* The non-curvilinear weight-0 case (Corollary KS₂⁺ at a multiple root of G) is the same: by
  Lemma BIR(a) and Lemma NF, its branches have the normal form, and Proposition LSB applies to
  each, with e₁ read off the branch.

## 7. Where Theorem BP is blind; non-real reduced normals

> **Lemma HL (the image of Trop(W) off the ray half-lines) [P].** Let ξ ∈ C′_ℝ, and suppose
> S_ξ: ℝⁿ → Q_{ξ,ℝ} is proper on Trop(W) (Trop(W) ∩ T_ξC′_ℝ = {0}) and injective on the span of
> some maximal cone. Put B_ξ := ⋃_ρ S_ξ(ℝ_{≥0}v_ρ), a finite union of closed half-lines. Then
> every ϑ ∈ Q_{ξ,ℝ} ∖ B_ξ lies in S_ξ(relint σ) for some maximal cone σ with N_σ(ξ) invertible.

*Proof.* This is Lemma E⁺⁺₂ (`PRODUCTS_SURFACE.md` §2e), read off the half-lines instead of the
lines through them.
* If S_ξ has rank ≤ 1 on span σ, then S_ξ(σ) = cone(S_ξv₁, S_ξv₂) is {0}, a half-line
  S_ξ(ℝ_{≥0}v_i), or, if S_ξv₁ and S_ξv₂ point in opposite directions, the union of the two
  half-lines. In all cases S_ξ(σ) ⊆ B_ξ. If S_ξ has rank 2 on span σ, S_ξ(σ) ∖ S_ξ(relint σ) is
  the union of the two half-lines of its rays.
* So a point ϑ ∉ B_ξ lies in S_ξ(σ) only for σ with N_σ(ξ) invertible, and then in
  S_ξ(relint σ). The pushforward (S_ξ)_*[Trop W] has constant density on the complement of B_ξ,
  by the proof of Lemma E⁺⁺₂ (for rational S_ξ the tropical pushforward under a proper map; for
  irrational S_ξ by rational approximation, as in Lemma X_e of `CURVE_FIBRES.md` §7b, where the
  approximating preimages stay bounded by properness). The density is positive near the image of
  the injective cone, so every ϑ ∉ B_ξ has a preimage, in some relint σ with N_σ(ξ) invertible. ∎

> **Corollary BPB (when Theorem BP applies) [P].** Let W be free and schön, X irreducible, C′ a
> component of C with C′_ℝ Zariski dense, and b a branch of weight α ∈ (0, 1) at a generic
> ξ̂₀ ∈ C′_ℝ, with the rotation set R_b of Lemma ROT. Theorem BP gives infinitely many exponential
> points at some branch of the sheet of b, at ξ̂ or at −ξ̂, unless for every ξ̂ in a
> neighbourhood of ξ̂₀ in C′_ℝ one of the following holds:
> * **(P1)** S_ξ̂ is not proper on Trop(W), or is injective on no maximal cone;
> * **(P2)** Im(εΩ_b(ξ̂)) ∈ B_ξ̂ for every ε ∈ R_b.
>
> By analytic continuation along the real oval, (P1) on an open arc means: det(v₁, v₂, T(ξ̂)) ≡ 0
> along the arc for a cone σ meeting T(ξ̂) (or for every σ), or v_ρ ∈ T(ξ̂) for a ray ρ, which
> makes C′ invariant under ℂv_ρ (Lemma EI) and, for n = 4, a plane. (P2) means: for each ε with
> Im(εΩ_b) ≢ 0 there is a ray ρ(ε) with det(S_ξ̂v_{ρ(ε)}, Im(εΩ_b(ξ̂))) ≡ 0 along the arc, and the
> two vectors point the same way. By Lemma ROT some ε has Im(εΩ_b) ≢ 0.

*Proof.* If (P1) and (P2) fail at some ξ̂, Lemma HL puts Im(εΩ_b(ξ̂)) in S_ξ̂(relint σ) with
N_σ(ξ̂) invertible, that is N_σ(ξ̂)^{−1}Im(εΩ_b(ξ̂)) in the open quadrant. W is schön, so σ has a
regular corner (after a unimodular refinement, which does not change S_ξ̂(relint σ) up to the
added rays, and those are half-lines of B_ξ̂). εΩ_b(ξ̂) is the leading vector of a branch of the
same sheet at ±ξ̂ (Lemma ROT), and the open conditions hold near ξ̂, which may be taken generic.
Theorem BP applies there. The reformulations are analytic continuation of real-analytic
identities along the oval, and the argument of Lemma EI for a ray in every tangent plane. ∎

**Curvilinear components.** Let (E⁺₂1) hold, with F₂ possibly non-real, and r(ξ) := ∇F₂(ξ), which
lies in the complexified conormal of C′. Let n_r(ξ) ∈ Q_ξ span the kernel of r on Q_ξ. Call r
*real up to a scalar* if n_r is a complex multiple of a vector of Q_{ξ,ℝ}.

> **Corollary NRN (non-real reduced normals) [P].** In this setting, every branch b of positive
> weight α has Ω_b(ξ̂) = ω_b(ξ̂)n_r(ξ̂) with ω_b(ξ̂) ≠ 0.
> * **(a) r real up to a scalar.** Then Im(εΩ_b) = Im(εω_b)n_r, and Im(εω_b) takes both signs as
>   ε runs over R_b. So under properness (P2) says that both half-lines ℝ_{>0}n_r and ℝ_{<0}n_r
>   are images of rays: r(ξ̂) vanishes on two rays ρ₊, ρ₋ whose images lie on opposite sides of 0
>   in ℝn_r. Without properness the argument of Corollary E⁺₂′ applies instead: unless r(ξ̂)
>   vanishes on some ray, a cone with a strict sign change of r exists, its sector contains one of
>   the two half-lines, and Theorem BP applies there when N_σ is invertible.
> * **(b) r not real up to a scalar.** Then Re n_r and Im n_r are ℝ-independent, the map
>   φ ↦ Im(e^{iφ}ω_bn_r) is injective modulo 2π and traces a non-degenerate ellipse around 0,
>   and each half-line of B_ξ̂ meets it in exactly one point, at an angle φ_ρ(ξ̂). So (P2) says:
>   **arg(εω_b(ξ̂)) ∈ {φ_ρ(ξ̂) : ρ a ray} for every ε ∈ R_b**, an identity in ξ̂ along an arc for
>   each of the at least q ≥ 2 distinct values arg ε + arg ω_b. This is the condition on the
>   arguments of the edge roots that the remark after Corollary KS₂ anticipated; under (P1)
>   failing, nothing else is needed.

*Proof.*
* **Ω_b ∈ ℂn_r.** On the branch at 2πiKξ̂, the reduced equation Φ₂ = x₂, normalised by
  (2πiK)^{−(d₂−1)}, reads r(ξ̂)·ν_b + c₂ + O(|ν_b|²/K + |ν_b|/K) = 0, by Taylor expansion at the
  point 2πiKξ̂ of Z(F₂) (as in §3 of `PRODUCTS_SURFACE.md`). So r(ξ̂)·ν_b = O(1 + K^{2α−1}) =
  o(K^α), and the leading term satisfies r(ξ̂)·S_ξ̂A_b = 0 (r factors through Q_ξ̂). Hence
  Ω_b ∈ ℂn_r, and Ω_b ≠ 0 by Lemma BIR(a), or directly since A_b ≠ 0.
* **(a).** For q ≥ 3 the angles arg ε, ε ∈ μ_q, are spaced by 2π/q < π, so sin(arg ε + arg ω_b)
  takes both signs; for q = 2, R_b ⊇ {±1}. The rest is Corollary BPB and, without properness, the
  proof of Corollary E⁺₂′: a cone with (r·v₁)(r·v₂) < 0 has a point v_* ∈ relint σ with r·v_* = 0,
  and S_ξ̂v_* ∈ ℝn_r ∖ 0 when N_σ is invertible; both signs of Im(εω_b) are available.
* **(b).** Im(e^{iφ}ωn) = cos φ·Im(ωn) + sin φ·Re(ωn), and Re(ωn), Im(ωn) are ℝ-independent iff
  n is not a complex multiple of a real vector. A closed half-line from 0 meets a non-degenerate
  ellipse centred at 0 once. The distinct elements of R_b give distinct angles. ∎

* For real X the reduced normal is real, and (a) applies. So (b) is the "non-real reduced normal"
  of the remarks after Corollary KS₂ and at the end of §2c, and it is settled by Theorem BP up to
  the identity on the arguments.

## 8. Leading vectors on a ray half-line: the second order

Let b be a branch of weight α ∈ (0, 1), and suppose (P2) holds through a ray ρ₀ = ℝ_{≥0}v₀:
after replacing b by a branch of the same sheet, **Im Ω_b(ξ̂) = c(ξ̂)S_ξ̂v₀ with c > 0** for ξ̂
near ξ̂₀, and S_ξ̂v₀ ≠ 0. Fix a real area form det on Q_{ξ,ℝ}, continuous in ξ. Then
N_σ(ξ̂)^{−1}Im Ω_b = (c, 0) at every cone σ = cone(v₀, v), so the end coordinate along v₀ is
reached at rate K^α and the one along v is decided at lower order. Call the star of ρ₀
**S-flat** at ξ̂ if det(S_ξ̂v₀, S_ξ̂v) = 0 for every maximal cone cone(v₀, v).

**The transverse function.** T_b(K, ξ̂) := det(S_ξ̂v₀, Re S_ξ̂ν_b(2πiKξ̂)). By Lemma BI(c) it has
the expansion Σ_{i≥1} T_i(ξ̂)K^{α−i/k}, with
T_i(ξ̂) := det(S_ξ̂v₀, Re[S_ξ̂a_{b,j_b+i}(ξ̂)(2πiℓ(ξ̂))^{α−i/k}]); the term i = 0 vanishes because
Re(2πiK^αΩ_b) = −2πK^αIm Ω_b is parallel to S_ξ̂v₀.

> **Proposition SO (a transverse Puiseux term decides the side) [P].** In this setting let W be
> schön, and suppose some T_i ≢ 0 with α − i/k > max(0, 2α − 1); let i₁ be the least such i, and
> take ξ̂₀ with T_{i₁}(ξ̂₀) ≠ 0. If the star of ρ₀ is not S-flat at ξ̂₀, there is a maximal cone
> σ = cone(v₀, v) with det(S_ξ̂₀v₀, S_ξ̂₀v)·T_{i₁}(ξ̂₀) < 0, and X × W has infinitely many
> exponential points at the corner of σ, one for each κ in an open cone of ℤ², with end
> coordinates |u₁| ≤ e^{−cK^α} and |u₂| ≤ e^{−cK^{α−i₁/k}}.

*Proof.*
1. **A cone on the right side.** Fix a unimodular fan structure. Balancing at ρ₀ gives
   Σ_{σ∋ρ₀} m_σv_σ ∈ ℝv₀, with v_σ the other primitive ray of σ and m_σ > 0. Applying
   det(S_ξ̂₀v₀, S_ξ̂₀·) gives Σ m_σ det(S_ξ̂₀v₀, S_ξ̂₀v_σ) = 0. So if one term is non-zero, both
   signs occur, and we can choose σ with the stated sign; then N_σ(ξ̂₀) is invertible.
2. **The real part at the approximant.** Step 3 of Theorem BP, before its last two bullets,
   gives Re V*y° = Re[N_σ(ξ̂)^{−1}S_ξ̂ν_b(2πiKξ̂)] + O(1 + K^{2α−1}). For x ∈ Q_{ξ̂,ℝ},
   N_σ^{−1}x = (det(x, S v), det(S v₀, x))/det(S v₀, S v). Hence
   * (Re V*y°)₁ = −2πK^αc(ξ̂) + O(K^{α−1/k} + K^{2α−1} + 1),
   * (Re V*y°)₂ = T_b(K, ξ̂)/det(S_ξ̂v₀, S_ξ̂v) + O(1 + K^{2α−1})
     = K^{α−i₁/k}T_{i₁}(ξ̂)/det(S_ξ̂v₀, S_ξ̂v) + o(K^{α−i₁/k}),
   since α − i₁/k > max(0, 2α − 1). For κ in a small cone both tend to −∞, at the rates stated.
3. **The rest.** Steps 4–6 of Theorem BP use only that both coordinates of Re V*y° are below
   −cK^{e} for some e > 0, here e := α − i₁/k. ∎

* **Why only exponents above 2α − 1.** At exponent 2α − 1 the curvature of C′ and the tangential
  displacement of the base point enter, and step 3 of Theorem BP does not record them. Below 0
  the boundary data log h(0) enter. For the curvilinear case the term of order K^{2α−1} is
  computed next.

> **Proposition SO₂ (curvilinear components at a zero ray) [P].** Let (E⁺₂1) hold with F₂ real,
> r := ∇F₂, W schön, and let b be a branch of weight α ∈ (1/2, 1), so that Ω_b = ω_b n_r with n_r
> real (Corollary NRN(a)). Let ρ₀ be a ray with **r(ξ)·v₀ ≡ 0 on C′** and Im(ω_b)n_r ∈
> ℝ_{>0}S_ξ̂v₀. Put
>
>   H_b(ξ̂) := (Re ω_b(ξ̂)/Im ω_b(ξ̂))·∇²F₂(ξ̂)(v₀, v₀).
>
> If H_b(ξ̂₀) ≠ 0 and some neighbour v of v₀ has r(ξ̂₀)·v ≠ 0, then there is a maximal cone
> σ = cone(v₀, v) with (r(ξ̂₀)·v)·H_b(ξ̂₀) < 0, and X × W has infinitely many exponential points at
> its corner, with end coordinates |u₁| ≤ e^{−cK^α} and |u₂| ≤ e^{−cK^{2α−1}}.

*Proof.*
1. **The cone.** Balancing at ρ₀, paired with r(ξ̂₀), gives Σ m_σ(r·v_σ) = 0, so both signs of
   r·v occur among the neighbours. For σ = cone(v₀, v) with r·v ≠ 0, N_σ is invertible: in the
   coordinates (∇S, r) of Q, S v₀ = (s₀, 0) with s₀ ≠ 0, and S v has second coordinate r·v ≠ 0.
2. **An exact relation at the approximant.** Let y° be the approximant of step 2 of Theorem BP
   at σ, ξ̂ := ξ_ℝ(κ)/K and Z := y° − 2πiKξ̂, so |Z| = O(K^α). Since y° ∈ X, the reduced equation
   Φ₂(y°) = x₂, expanded at 2πiKξ̂ ∈ Z(F₂) and normalised, reads
   r(ξ̂)·Z + c₂ + (2πiK)^{−1}½∇²F₂(ξ̂)[Z, Z] + O(K^{α−1} + K^{3α−2}) = 0.
   Take real parts. Since F₂ is real, r(ξ̂) is real, and r(ξ̂)·Re Z = r(ξ̂)·Re y°. Also
   Re y° = V Re(V*y°) + E Re(E*y°) and E*y° = 2πiκ + e₀, so, as r(ξ̂)·v₀ = 0,
   r(ξ̂)·Re y° = (r(ξ̂)·v)(Re V*y°)₂ + O(1). Hence
   (r(ξ̂)·v)(Re V*y°)₂ = −Re[(2πiK)^{−1}½∇²F₂(ξ̂)[Z, Z]] + O(1 + K^{α−1} + K^{3α−2}).
3. **The leading part of Z.** By step 3 of Theorem BP, Re Z = Re y° = −2πK^αc v₀ + O(K^a) with
   a := max(α − 1/k, 2α − 1, 0) < α, and S_ξ̂Z = S_ξ̂ν_b(2πiKξ̂) + O(K^{2α−1}) = 2πiK^αΩ_b + O(K^a).
   So Z = 2πiK^αZ₁ + O(K^a) with Im Z₁ = cv₀ and S_ξ̂Z₁ = Ω_b = ω_bn_r. Write Z₁ = R + icv₀,
   R real; then S_ξ̂R = Re(ω_b)n_r, and with ñ ∈ ℝⁿ, S_ξ̂ñ = n_r, R = Re(ω_b)ñ + t with
   t ∈ T_ξ̂C′_ℝ.
4. **The Hessian term.** Since ∇F₂(ξ)·v₀ ≡ 0 on C′, its derivative along C′ vanishes:
   ∇²F₂(ξ̂)(t′, v₀) = 0 for t′ ∈ T_ξ̂C′. Write v₀ = λ₀ñ + t₀ with t₀ ∈ T_ξ̂C′_ℝ; then
   S_ξ̂v₀ = λ₀n_r, so λ₀ = Im(ω_b)/c ≠ 0, and ∇²F₂(v₀, v₀) = λ₀∇²F₂(ñ, v₀). Therefore
   Im ∇²F₂[Z₁, Z₁] = 2c∇²F₂(R, v₀) = 2cRe(ω_b)∇²F₂(ñ, v₀) = 2c²H_b(ξ̂).
   With (2πiK)^{−1}½(2πiK^α)² = πiK^{2α−1}, step 2 becomes
   (r(ξ̂)·v)(Re V*y°)₂ = 2πc²H_b(ξ̂)K^{2α−1} + O(K^{α+a−1} + 1 + K^{3α−2}).
   Since α + a − 1 < 2α − 1, 0 < 2α − 1 and 3α − 2 < 2α − 1, the leading term dominates, and
   (Re V*y°)₂ → −∞ like −cK^{2α−1} for the σ of step 1. (Re V*y°)₁ = −2πK^αc + o(K^α) as before.
5. Steps 4–6 of Theorem BP conclude. ∎

* This is the analogue for (M) components of Lemma E₂ρ: there the second-order term depends on
  v₀ alone up to 1/(r·v), here on v₀ and the edge root, up to 1/(r·v).
* **When H_b ≠ 0.** The computation of Lemma E⁺₂(c) uses of v_* only r·v_* = 0 and
  ∇S·v_* ≠ 0, so it applies with v₀ in place of v_*. For 2k < m it gives the leading vectors of
  the branches of weight (m − 1 − k)/(m − k) as Ω = ωS_ξ̂v₀, with
  ω^{m−k} = −U(ξ̂)/(2πi·T(ξ̂)(∇S(ξ̂)·v₀)^{m−k}). The condition Im Ω ∈ ℝ_{>0}S_ξ̂v₀ is Im ω > 0, and
  Re ω_b/Im ω_b = Re ω/Im ω. For real X the right side is in iℝ^× and m − k ≥ 2, so no root ω is
  real and at most one root in the upper half-plane is purely imaginary. For m − k = 2 the upper
  half-plane holds one root, of argument π/4 or 3π/4; for m − k ≥ 4 it holds at least two. So
  some branch has H_b ≠ 0 iff ∇²F₂(ξ̂)(v₀, v₀) ≠ 0, except when m − k = 3 and the upper
  half-plane holds only the imaginary root.
* **What is left at a zero ray of a curvilinear branch:** α ≤ 1/2, where the transverse
  coordinate stays bounded (a chart at the boundary curve D_{ρ₀} itself, of the type of Theorem
  LS₂(α) with h_D replaced by the pairing of the conormal of π₀(C′) with π₀ log h(0, ·), not
  written out); H_b ≡ 0; and an S-flat star.

## 9. The residue for real non-reduced components

**Setting.** n = 4, W free and schön, X ⊆ ℂ⁴ an irreducible surface with X × W free and rotund,
and C′ a component of C with C′_ℝ Zariski dense, m_{C′} ≥ 2, and C′ not a rational plane.
Rational planes, with (E) failing, condition D2 and the s = 2 charts, are not treated here.
"Along an arc" means for every ξ̂ in a non-empty open subset of C′_ℝ; every condition below is
an identity of real-analytic functions on C′_ℝ, so it is closed and can be checked on examples.

By §§2–8, X × W has infinitely many exponential points over C′ unless one of (A), (B) holds.
* **(A) Some branch over C′ has weight ≤ 0** (Lemma NF). Then (Theorem B0, Corollary RTB,
  Proposition LSB, Lemma KSB) C′ lies in a rational hyperplane q^⊥, and for **every** branch b of
  weight ≤ 0 the coincidence value w*_b is constant along an arc and
  * **(A1)** w*_b is attained, and no component F of χ^{−1}(w*_b) has χ submersive somewhere on F
    and h_F non-constant. This is the non-reduced-fibre case, Proposition LSᵢ, whose proof I have
    not checked on a branch; or
  * **(A2)** w*_b is omitted, the first coincidence exponent is e₁(b) = 1, and (ν_b) fails. The
    deeper levels (Theorem LS₂⁺, Proposition UD) are not checked on a branch. At a root of g of
    multiplicity μ ≥ 2 in Corollary KS₂ (or of G in Corollary KS₂⁺), e₁ = 1 forces n₀ = 0 or
    q ∈ ℂ∇F₂(ξ₀) (Lemma KSB(d)).
  When C′ lies in no rational hyperplane, (A) gives points outright (Corollary RTB(a), with
  Gallinaro's theorem).
* **(B) Every branch over C′ has positive weight.** Then, for every branch b along an arc:
  * **(B1)** S_ξ̂ is not proper on Trop(W), or it is injective on no maximal cone (Corollary BPB:
    determinant identities det(v₁, v₂, T(ξ̂)) ≡ 0); or
  * **(B2)** every rotated leading vector Im(εΩ_b), ε ∈ R_b, lies on a ray half-line
    S_ξ̂(ℝ_{≥0}v_ρ), and at each such ray ρ₀ the second order fails too:
    * in general (Proposition SO), every transverse coefficient T_i with exponent α − i/k in
      (max(0, 2α − 1), α) vanishes along the arc, or the star of ρ₀ is S-flat;
    * for a curvilinear component with F₂ real (Corollary NRN(a)), (B2) means that r vanishes
      along C′ on two rays ρ₊, ρ₋ whose images lie on opposite sides of 0 in ℝn_r. Then the
      transverse coefficients vanish automatically (T_b ∝ Re(r·ν_b) = O(1 + K^{2α−1})), and at
      both rays Proposition SO₂ fails: α ≤ 1/2, or H_b ≡ 0, or r vanishes on every neighbour of
      the ray in Trop(W);
    * for a curvilinear component with r not real up to a scalar (Corollary NRN(b)), (B2) is the
      identity arg(εω_b) ∈ {φ_ρ} for every ε ∈ R_b, and Proposition SO applies.

**Density.** Corollary ZB makes the points of Theorem BP Zariski dense under (NT_b), or when X is
free. For the points of Propositions SO and SO₂, of Theorem B0 and of Proposition LSB, density
is not treated here. The density statements of the notes (Corollary Z_KS₂′, Propositions
Z_LS₂, Z_LS₂c) are not re-proved on a branch.

**Not used.** The real-part-regime charts (Lemma E₂χ, Lemma W₄, Corollary W₅) and Theorem H were
not re-examined for (M) components, so they may give points in some residual cases. I have no
example of a real non-reduced component in which (A) or (B) actually holds. Such an example
would need either the identities of (B2) for every rotation of every branch, or a constant
omitted coincidence with a degenerate next order.

**Compared with the earlier (M) residue.**
* "No simple initial root at any weight" is replaced by the branch conditions above. Simplicity
  and isolatedness are not needed: Theorem BP needs a branch, and every positive-weight branch
  has a leading vector (Lemma BI).
* "The blind case of Corollary KS₂ at a multiple root of g" shrinks to (A2) with n₀ = 0 or
  q ∈ ℂ∇F₂, and to (A1).
* "Non-real reduced normals" is the argument identity in (B2) (Corollary NRN(b)).
* "Sign failures at every corner" is (B1) or (B2). In the curvilinear real case it needs
  **two** rays on which r vanishes identically along C′, on opposite sides, and then the
  second-order failure of Proposition SO₂ at both.

## 10. Numerics

All scripts are in `num/`, use mpmath (50–60 digits) and are run with Python 3. Each `.out` file is
the output of the script of the same name. The constants are arbitrary non-special complex numbers.

* **`e2pp_double_check.py`: Proposition IR at a double root of (#).** C′ = {y₁ = y₂ = 0},
  Φ₁ = (y₁ − y₂)² + l₁(y) + k₁, Φ₂ = y₁y₂ + l₂(y) + k₂, with l₂ = −l₁/4 on the (y₃, y₄) part, so
  that c₂ ≡ −c₁/4. Then (TQ) holds, and the two roots of (#) are double at every ξ, with
  Jacobian determinant 0; no simple root exists. W is a generic plane after the monomial change
  s ↦ (s₁, 1/s₂, s₃, s₄), so its regular corner sits on cone(e₁, −e₂), N_σ = diag(1, −1).
  Prediction: two exponential points per lattice point near the double root (local degree 2,
  Proposition IR(a) and Lemma RIZ). They split along (1, 1) as v = ±(ε*)^{1/2}K^{−1/4}, so
  |W − W₀| decays like K^{−1/4}, not K^{−1/2}. Output: two points for every K from 10² to 10¹²,
  residuals below 10⁻⁴⁰, Re y₁ → −∞ and Re y₂ → +∞ (both end coordinates → 0). The slope of
  log|W − W₀| is −0.2499 at K = 10¹². |W − W₀|K^{1/4} → 0.17605, predicted |ε*|^{1/2}/√2 =
  0.176095. The difference of the two points is a multiple of (1, 1), and
  |W₁,a − W₁,b|K^{1/4} → 0.249036 = |ε*|^{1/2}.
* **`bp_nonisolated_check.py`: Theorem BP where no weighted initial root is isolated.**
  Φ₁ = y₁² + l₁(y) + k₁, Φ₂ = y₁y₂y₃ + y₂³ + b(y), C = {y₁ = y₂ = 0} with multiplicity 6. The
  sheet of weight 3/4 (k = 4) has y₂ ≈ ±(−y₁y₃)^{1/2}, while I(3/4) = (W₁², ξ₃W₁W₂) has the root
  line {W₁ = 0} (rank-1 Jacobian), so Proposition NP does not apply. Corner cone(e₁ + e₂, −e₁),
  N_σ^{−1}(0, 1) = (1, 1). Prediction: on the two branches with Re(y₂ lead) < 0,
  Re V*y/K^{3/4} → (r, r) with error O(K^{−1/4}). Output: K = 10⁴…10¹⁶, residuals below 10⁻³⁰,
  Re z/K^{3/4} → −2.00804 and −3.81514 (predicted r = −2.008037, −3.815135), and the deviation
  times K^{1/4} tends to 3.7257: the error term O(K^{α−1/k}) of Theorem BP, at its predicted
  rate.
* **`lsb_drift_check.py`: Proposition LSB with a fractional drift, at a double root of g.**
  Φ₁ = y₃(y₁ − w₀)² + c₀, Φ₂ = y₂y₄ − √2y₃² + l(y) + c; C′ = {y₁ = 0, y₂y₄ = √2y₃²}, multiplicity
  2, real, not a plane, s = 1 with q = e₁; g = ξ₃(w − w₀)² has the double root w₀, n₀ = c₀ ≠ 0,
  so e₁ = 1/2 (Lemma KSB(c), (d)). W = {s₁ = e^{w₀}(1 + s₃), s₂ = 1 + s₃ + s₄} omits
  χ = s₁ = e^{w₀}.
  The coincidence curve D = {s₃ = 0} meets D′ = {s₂ = 0} at a regular corner, with λ = −2√2,
  λ′ = 1, Λ = 1, and (CC) holds. Prediction (corner form of Proposition LSB): for every p with
  p₁ = 0, |p − Kξ₀| bounded, and each of the two branches,
  (Re log u₁, Re log u₂) = (−½ log K, −√2 log K) + O(1). Without drift the rates would be twice as
  large. Output: K = 10⁴…10²⁰, residuals below 10⁻³⁰, and Re log u₁ + ½ log K → −1.07766
  (= ½ log|c₀/2π|) and Re log u₂ + √2 log K → −3.52381, both bounded. Also
  u₁(y₃/(−c₀))^{1/2} → ±1, the leading term of Lemma KSB(c).
* These check the charts, not the global hypotheses: freeness and rotundity of X × W are not
  verified for the three examples.
