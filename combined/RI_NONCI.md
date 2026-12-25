# Conjecture RI for W that is not a complete intersection

This note continues `RI_HIGHER.md`, whose Theorem MA needed Trop W to be the stable intersection
of k tropical hypersurfaces with **full-dimensional** Newton polytopes. Here it is extended in
three directions. A precise description of what remains is in §6.

**Notation.**
* C ⊆ ℂⁿ is always a complex algebraic cone of pure dimension k with C ∩ iℝⁿ = {0}.
* A balanced fan Σ (positive weights) of codimension k is called **good** if Re(C) ∩ Σ ≠ {0} for
  every such C. This is weak RI for Σ.
* For a polytope Δ of dimension ≥ 1, Y(Δ) is the codimension-1 skeleton of its normal fan. This
  is the tropical hypersurface of any Laurent polynomial with Newton polytope Δ and constant
  coefficients.

**Summary of results.** All of these are written out on paper only and are not
machine-checked. There are no numerics.
* **Theorem P (propagation, proved).** Let Σ′ be a fan of codimension j ≤ k that is
  *contact-good*: for a.e. A ∈ GL_n(ℝ), AC has a submersive contact point with Σ′ (§3). Then
  every fan containing Σ′ ·_st Y(Δ_{j+1}) ⋯ Y(Δ_k), with Δ_i full-dimensional, is good.
  * Contact-good base cases: ℝⁿ, linear subspaces, and **every balanced codimension-2 fan**
    (by `RI_DIM2.md` Theorem B). So rationality and realisability are not needed.
  * The proof goes through:
    * a mollified tropical current;
    * Lemma J of `RI_HIGHER.md`;
    * a non-concentration estimate at the origin;
    * the fan displacement rule.
* **Corollary P.** Weak RI holds for Trop W whenever W = W₂ ∩ t₃V(g₃) ∩ ⋯ ∩ t_kV(g_k), where:
  * W₂ ⊆ (ℂ^×)ⁿ is any subvariety of codimension 2;
  * the g_i have full-dimensional Newton polytopes;
  * the t_i ∈ (ℂ^×)ⁿ are generic.

  In particular this covers linear spaces whose matroid is an iterated truncation of a corank-2
  matroid.
* **Theorem AP (degenerate polytopes, proved).** A fan whose support contains a *set-theoretic*
  intersection Σ′ ∩ Y(Δ_{j+1}) ∩ ⋯ ∩ Y(Δ_k) is good, for Σ′ contact-good and polytopes of any
  dimension ≥ 1.
  * Examples: linear spaces (a new proof of RB), and products of tropical hypersurfaces in
    complementary coordinates.
  * Key step: Lemma AP approximates Y(Δ) from inside by Y(Δ′) with Δ′ full-dimensional.
* **Reductions (proved).**
  * Lemma Sub: a fan inside a subspace L is good if it is good in L. This covers W inside a
    subtorus coset, which is never free.
  * Lemma Cyl: cylinders over good fans are good.
  * Goodness passes to larger supports and to Hausdorff limits.
* **What remains (§6, §7).** Fans of codimension k ≥ 3 that are not, support-wise, of the
  form above.
  * §7: with *positive* polytopes, matroid fans reach a corank-3 Bergman fan only for
    truncations (Lemmas E and M, Propositions Q and T). The test case there is M_△, the dual of
    a triangle with three side points.
  * **§8 (proved): weak RI for B(M_△).** Theorem P♯ drops positivity: it only needs the zero
    set of h_Δ − ℓ to lie in the target fan.
    * So every corank-3 matroid with a *principal* element is covered (Corollary M).
    * M_△ has one: each vertex of the triangle.

---

## 1. Lemma J recalled, and the non-concentration estimate

From `RI_HIGHER.md`:

> **Lemma J.** Let T be a positive closed current with supp T ⊆ Y, and let φ be a continuous psh
> function with Y ∩ {φ < r} compact for all r. If dd^c φ ∧ T = 0, then T = 0.

> **Lemma N (no mass at the origin).** Let S be a positive closed current of bidimension (p,p)
> near 0 ∈ ℂⁿ, and let u₁, …, u_p be continuous psh functions. Then
> (S ∧ dd^c u₁ ∧ ⋯ ∧ dd^c u_p)({0}) = 0.

*Proof.*
* **Rescale.** Let δ_r(z) = rz and S_r := r^{−2p} δ_r^* S. Then
  ∫_{B_r} S ∧ ⋀ dd^c u_i = ∫_{B_1} S_r ∧ ⋀ dd^c (u_i∘δ_r − u_i(0)).
* **The rescaled current has bounded mass.** The mass of S_r on B_2 is the Lelong ratio
  ν(S, 0, 2r), which is bounded as r → 0 by monotonicity.
* **The rescaled potentials go to zero.** sup_{B_2} |u_i∘δ_r − u_i(0)| = osc_{B_{2r}} u_i → 0,
  by continuity.
* **Conclude.** The Chern–Levine–Nirenberg inequality bounds the integral by a constant times
  the product of these sup-norms times the mass of S_r on B_2. So it tends to 0. ∎

## 2. Theorem MA's support lemma, without homogeneity

For t ∈ ℝⁿ and a full-dimensional Δ with a ∈ int Δ, put u^{Δ,t}(ζ) := h_{Δ−a}(Re ζ − t).

* **Exhaustion.** It is continuous and psh, and it is an exhaustion on C, since
  h_{Δ−a}(x − t) ≥ c|x| − c′.
* **Support lemma (proof unchanged).** The argument in `RI_HIGHER.md` §2 is local and does not
  use homogeneity. For any positive closed current R supported on C,
  R ∧ ⋀_{i∈I} dd^c u^{Δ_i,t} is supported over the support of the stable intersection
  ⋂_st (Y(Δ_i) + t). That support is {x : dim Σ_{i∈J} span(F_i(x−t) − F_i(x−t)) ≥ |J| ∀J}.

## 3. Theorem P

**Tropical current.** Let Σ′ be a balanced fan of codimension j with positive weights m_σ, and
Θ the Lebesgue measure on iℝ^j, viewed as a positive closed (j,j)-current on ℂ^j. The tropical
current is

> T = Σ_σ m_σ 1_{Re⁻¹(σ)} π_σ^*Θ, where π_σ: ℂⁿ → ℂⁿ/span_ℂ σ ≅ ℂ^j.

It is positive and closed by balancing (Babaee).

**Contact.** A *submersive contact point* of C with Σ′ is a smooth ζ ∈ C with Re ζ ∈ relint σ,
for a maximal σ, such that π_σ|_C is a submersion at ζ. When dim C = j, this is the strong
contact of `RI_DIM2.md` §4. Σ′ is **contact-good** if for every C of dimension k ≥ j and a.e.
A ∈ GL_n(ℝ), AC has a submersive contact point with Σ′.

> **Theorem P.** Let Σ′ be contact-good of codimension j ≤ k, and let Δ_{j+1}, …, Δ_k be
> full-dimensional. Then Σ := Σ′ ·_st Y(Δ_{j+1}) ⋯ Y(Δ_k), and every fan containing its
> support, is good.

*Proof.* Fix C. By the limit argument of `RI_DIM2.md` §3, Step 0 (Re(C) is closed, and
x_A ∈ Re(AC) ∩ Σ ∩ S^{n−1} gives A⁻¹x_A ∈ Re(C)), it suffices to treat AC for a.e. A. So we may
assume C itself has a submersive contact point ζ₀ with Σ′.

* **Step 1: a limit current S.**
  * Set T_ε := ρ_ε ∗ T, the convolution in the real directions. Real translations are
    biholomorphic, so T_ε is a smooth positive closed form.
  * *Mass bound.* T ≤ Σ m_σ π_σ^*Θ, so T_ε ≤ Σ m_σ π_σ^*Θ_ε, where Θ_ε = ψ_ε(Re w)·dV(Im w)
    and ∫ψ_ε = 1.
    * Hence mass([C] ∧ T_ε, B_R) ≤ Σ m_σ ∫ Θ_ε(w) g_R(w), where g_R(w) is the
      2(k−j)-dimensional volume of C ∩ π_σ⁻¹(w) ∩ B_R. Components of C not dominating ℂ^j
      contribute nothing.
    * Since g_R ≤ 4^{k−j}·deg C·vol(B^{2(k−j)}_R) a.e., the mass is bounded uniformly in ε.
  * *A limit exists.* So a subsequence [C] ∧ T_ε → S weakly. Then S is positive, closed, of
    bidimension (k−j, k−j), and supported in C ∩ Re⁻¹(Σ′).
  * *S ≠ 0.* Near ζ₀, for small ε, T_ε = m_σ π_σ^*Θ_ε. Pull-back by the submersion π_σ|_C is
    continuous, so S = m_σ (π_σ|_C)^*Θ there. This is non-zero because π_σ(ζ₀) ∈ iℝ^j.
* **Step 2: translated sections.**
  * Fix a generic t ∈ ℝⁿ and put u_i^s := u^{Δ_i, st}, R_s := [C] ∧ ⋀_{i>j} dd^c u_i^s and
    μ_s := S ∧ ⋀_{i>j} dd^c u_i^s.
  * Bedford–Taylor products with continuous potentials are weakly continuous in the current,
    and T_ε is smooth and closed. So μ_s = lim_ε T_ε ∧ R_s.
  * Since supp R_s ⊆ Re⁻¹(Γ + st) by §2, where Γ := Y(Δ_{j+1}) ⋯ Y(Δ_k), we get
    supp μ_s ⊆ Re⁻¹(Σ′ ∩ (Γ + st)).
* **Step 3: mass away from the origin.**
  * μ₀ ≠ 0 by Lemma J, applied k − j times to S. Also μ₀({0}) = 0 by Lemma N.
  * Pick an annulus U = {δ < |ζ| < ρ} with μ₀(U) > 0. As s → 0, u_i^s → u_i^0 locally
    uniformly, so μ_s → μ₀.
  * Hence μ_s(U) > 0 for small s. This gives ζ_s ∈ C ∩ U with x_s := Re ζ_s ∈ Σ′ ∩ (Γ + st)
    and |x_s| ≥ cδ.
* **Step 4: fan displacement.**
  * Pass to a subsequence with x_s ∈ σ ∩ (γ + st) for fixed cones σ ∈ Σ′, γ ∈ Γ. By
    genericity of t, span σ + span γ = ℝⁿ, and σ ∩ (γ + st) ≠ ∅ for all small s > 0.
  * By the fan displacement rule (Fulton–Sturmfels, Jensen–Yu), with positive weights so that
    nothing cancels, σ_max ∩ γ_max lies in supp(Σ′ ·_st Γ).
  * So a limit point x* of x_s lies in Re(C) ∩ supp Σ, with |x*| ≥ cδ. ∎

**Base cases.**
* **ℝⁿ (j = 0).** Take S = [C]. This reproves Theorem MA.
* **Linear L of codimension j ≤ k.** For a.e. real A, π_L∘A|_C is dominant, because real
  matrices are Zariski dense. By generic smoothness, there is a Zariski-open U ⊆ ℂ^j over which
  the smooth locus maps submersively onto U. U meets iℝ^j, and π_L(ζ) ∈ iℝ^j means Re ζ ∈ L.
* **Every balanced codimension-2 fan Σ₂.** Fix a generic complex subspace M of codimension
  k − 2. Then C ∩ M is a 2-dimensional cone without real points.
  * For a.e. A, `RI_DIM2.md` Theorem B and Lemma S give a smooth point ζ of A(C ∩ M) with
    Re ζ ∈ relint σ and T_ζ(A(C∩M)) ⊕ span_ℂ σ = ℂⁿ.
  * Smooth points of the reduced slice C ∩ M are smooth on C, because Zariski tangent spaces
    satisfy T(C∩M) = TC ∩ M.
  * So π_σ|_{AC} is submersive at ζ.

> **Corollary P.** Let W₂ ⊆ (ℂ^×)ⁿ have codimension 2, let g₃, …, g_k have full-dimensional
> Newton polytopes, and let t₃, …, t_k ∈ (ℂ^×)ⁿ be generic. Then
> W := W₂ ∩ t₃V(g₃) ∩ ⋯ ∩ t_kV(g_k) satisfies weak RI. The reason is that
> Trop W = Trop W₂ ·_st Y(Δ₃) ⋯ (Maclagan–Sturmfels Thm 3.6.10; (ℂ^×)ⁿ is Zariski dense in
> the torus over a valued field). So Lemma O never applies to X × W.
>
> The same holds with W₂ replaced by a codimension-j subvariety whose tropical variety is
> contact-good.

**Example: tropical linear spaces.** Let W be a linear space with matroid M, and H a generic
hyperplane. Then W ∩ H has matroid T(M) (truncation), and the polytope of H is the standard
simplex. That simplex is full-dimensional modulo the lineality ℝ𝟙, which Lemma Cyl absorbs.
So B(T^{k−2}(N)) is good for every realisable N of corank 2. Uniform matroids are iterated
truncations of the free matroid, which is the complete-intersection case.

## 4. Degenerate Newton polytopes

> **Lemma AP.** For a polytope Δ with dim Δ ≥ 1 and ε > 0, there is a full-dimensional Δ′ with
> Y(Δ′) ⊆ N_ε(Y(Δ)), the cone over the ε-neighbourhood on S^{n−1}.

*Proof.*
* **Setup.** Translate so that 0 ∈ relint Δ, and let U := span(Δ − Δ)^⊥. Then U ⊆ Y(Δ), since
  every x ∈ U is maximised on all of Δ.
  * Take Δ′ := conv(MΔ ∪ P), where P ⊆ U is full-dimensional in U with 0 ∈ int_U P. Its support
    function is max(M h_Δ, h_P).
* **Points far from Y(Δ).** If |x| = 1 and dist(x, Y(Δ)) ≥ ε:
  * h_Δ is linear on B(x, ε/2), and it is ≥ c_ε > 0 there, because h_Δ vanishes only on U.
  * For M large (uniformly, by compactness), max(M h_Δ, h_P) = M h_Δ on B(x, ε/2). So
    x ∉ Y(Δ′). ∎

> **Theorem AP.** Let Σ′ be contact-good of codimension j (ℝⁿ allowed), and let
> Δ_{j+1}, …, Δ_k have dimension ≥ 1. If supp Σ ⊇ Σ′ ∩ Y(Δ_{j+1}) ∩ ⋯ ∩ Y(Δ_k), then Σ is good.

*Proof.*
* **Approximate.** Take Δ′_i from Lemma AP. Theorem P gives x_ε ∈ Re(C) ∩ Σ′ ∩ ⋂_i Y(Δ′_i),
  with |x_ε| = 1.
* **Pass to the limit.** Re(C), Σ′ and the Y(Δ_i) are closed, and x_ε ∈ N_ε(Y(Δ_i)). So a limit
  point lies in Re(C) ∩ Σ′ ∩ ⋂_i Y(Δ_i) ∩ S^{n−1}. ∎

**Examples.**
* **Linear spaces.** ⋂_{i≤k} ν_i^⊥ = ⋂ Y([0, ν_i]). This reproves RB (`LOW_PROJECTION.md`).
* **Products.** W = W₁ × ⋯ × W_r with each W_l a hypersurface in its own coordinate torus. Then
  Trop W = ⋂_l Y(Δ_l × 0).
* **Mixed.** Σ′ × Y(Δ) with Σ′ a codimension-2 fan.
* **Caution.** A hypersurface inside a subtorus coset is **not** an example. Trop(V(f) ∩ gH) can
  be strictly smaller than Y(Δ) ∩ Trop H: for f = 1 + z₁ + z₂ and H = {z₁ = c}, the tropical
  variety is a point, while the set-theoretic intersection is a ray. Lemma Sub handles these.

## 5. Reductions

> **Lemma Sub.** Let L ⊆ ℝⁿ be a subspace of codimension j < k, and Σ ⊆ L a fan that is
> balanced of codimension k − j in L. If Σ is good in L, it is good in ℝⁿ.

*Proof.*
* **Dimension of the slice.** C ∩ L_ℂ is the fibre over 0 of C → ℂⁿ/L_ℂ ≅ ℂ^j. So every
  component through 0 has dimension ≥ k − j ≥ 1.
* **Reduce.** A generic linear slice inside L_ℂ gives a cone A ⊆ L_ℂ of pure dimension k − j,
  without real points, with Re(A) ⊆ L. Goodness in L gives Re(A) ∩ Σ ≠ {0}. ∎

For irreducible W, Trop W ⊆ L holds iff W lies in a coset of the subtorus with tropicalisation
L. The reason is that a character with trivial tropicalisation on W is constant on W. Such W are
never free, so Lemma Sub is a statement about fans and is not needed for EAC.

> **Lemma Cyl.** Let B: ℝⁿ → ℝ^m be a linear surjection and Σ′ ⊆ ℝ^m a good fan. Then B⁻¹(Σ′) is
> good.

*Proof.*
* **C meets ker B_ℂ.** If ζ ∈ C ∩ ker B_ℂ is non-zero, then Re ζ ∈ ker B ⊆ B⁻¹(Σ′).
* **The image has a real point.** If B_ℂζ is real and non-zero, write ζ = x + iy. Then By = 0 and
  y ≠ 0, so Re(iζ) = −y ∈ ker B.
* **Otherwise.** B_ℂ(C) is a k-dimensional cone without real points. Goodness of Σ′ gives ζ with
  B Re ζ ∈ Σ′ ∖ 0. ∎

Larger supports, and Hausdorff limits of supports, preserve goodness by compactness.

## 6. What remains

The proved class is generated as follows:
* start from contact-good fans: ℝⁿ, linear spaces, and codimension-2 fans;
* take stable sections by full-dimensional tropical hypersurfaces (Theorem P), or set-theoretic
  sections by arbitrary ones (Theorem AP);
* apply cylinders, subspaces, enlargement and limits.

**Uncovered fans.** For an irreducible tropical variety Σ, such as the Bergman fan of a
connected matroid, every balanced fan supported in Σ has support Σ. So Σ is covered only if Σ
itself, support-wise, is in the class.

**Test case: Bergman fans of non-erectible matroids.** Crapo ("Erecting geometries", 1970)
showed that not every matroid is a truncation, i.e. not every matroid has an erection.
* A realisable connected matroid of corank k ≥ 3 that is not an iterated truncation of a
  corank-2 matroid, with n − 1 ≥ 2k (so n ≥ 7 for k = 3), gives a Bergman fan not covered by
  Corollary P.
* Whether it is covered by Theorem AP depends on whether it is a set-theoretic intersection of
  B(N) ∩ Y's, which is open.
* For such W, the exponential points of X × W solve linear relations among the e^{y_i} on X.
  These are exponential sums.

**Why the projection approach falls short.** Generic projections write Trop W as an intersection
of k + 1 hypersurface cylinders (Hept–Theobald). Our method needs at most k positive factors,
because on a k-dimensional cone a (k+1)-fold product of dd^c vanishes.

**Why topology falls short.** `RI_HIGHER.md` §5 shows that homology gives no constraint for odd k.

## 7. Matroid fans: what positive polytopes reach

**Conventions.**
* Max convention throughout. For a loopless matroid N on E, B(N) ⊆ ℝ^E/ℝ𝟙 has rays −e_G, for G
  a proper non-empty flat, and cones over chains of flats (Ardila–Klivans).
* For A ⊆ E, Δ_A := conv{e_i : i ∈ A}, so h_{Δ_A}(x) = max_{i∈A} x_i.
* U_Δ := (Δ − Δ)^⊥, the directions along which h_Δ is linear.

> **Lemma E (only the restriction matters).** By Allermann–Rau,
> Σ ·_st Y(Δ) = div_Σ(h_Δ|_Σ), so it depends only on h_Δ|_Σ.
>
> Call Δ **Σ-positive** if some linear ℓ has h_Δ − ℓ > 0 on Σ ∖ {0}, working modulo ℝ𝟙 in
> the matroid setting. Then P := {m : ⟨m,x⟩ ≤ h_Δ(x) ∀x ∈ Σ}, cut by a large box if
> span Σ ≠ ℝⁿ, is full-dimensional with h_P = h_Δ on Σ.
>
> Hence Theorem P extends to **degenerate** Δ_i, provided each Δ_i is positive on the partial
> product Σ′·Y(Δ_{j+1})⋯Y(Δ_{i−1}). This gives the *stable* intersection, where Theorem AP
> only gave the set-theoretic one.
>
> **Criterion:** Δ is Σ-positive iff the cone generated by Σ ∩ U_Δ contains no line.

*Proof of the criterion.*
* **Setup.** For a ∈ relint Δ, g := h_Δ − a is ≥ 0 and vanishes exactly on U_Δ.
* **If the cone K := cone(Σ ∩ U_Δ) is pointed.** Pick v < 0 on K ∖ 0. Then g − δv > 0 on
  the link of Σ for small δ, because g grows linearly away from Σ ∩ U_Δ.
* **If K contains a line ±w.** Then h_Δ − ℓ, which is linear on U_Δ, cannot be > 0 at points
  summing to w and to −w. ∎

> **Lemma M (simplices on matroid fans).** Let N be simple and ∅ ≠ A ⊆ E. Then Δ_A is
> B(N)-positive iff A spans N.

*Proof.*
* **Points of B(N) ∩ U_A.** A point x = −Σ_t λ_t e_{G_t} + s𝟙 over a chain has x_i equal on A
  iff every G_t with λ_t > 0 contains A or is disjoint from A. This follows from nestedness.
* **Lines are exact covers.** So a line in the cone is the same as a relation
  Σ λ_G e_G = s𝟙, s > 0, over proper flats each ⊇ A or disjoint from A: an exact fractional
  cover of E.
* **If cl(A) ≠ E.** cl(A) together with the singletons {j}, j ∉ cl(A), is such a cover. The
  singletons are flats because N is simple.
* **If cl(A) = E.** No proper flat contains A, so elements of A cannot be covered. ∎

> **Proposition Q (single-element extensions).** Let M be simple and d ∈ E not a coloop. Let
> 𝓜 be the modular cut of M∖d defining d: the flats H of M∖d with d ∈ cl_M(H). Then
> B(M) is the modification of B(M∖d) along the function f, which is linear on chain cones with
> f(−e_H) = −[H ∈ 𝓜] (Shaw).
> * **(a) Principal cut.** If 𝓜 is principal, generated by G, take a circuit c ∋ d with
>   c ∖ d ⊆ G; then cl(c ∖ d) = G. Then h_{Δ_{c∖d}} = f on B(M∖d), so
>   B(M) = (B(M∖d) × ℝ_d) ·_st Y(Δ_c).
> * **(b) Positivity.** Δ_c is positive on B(M∖d) × ℝ iff G = E ∖ d, i.e. d is a *free*
>   extension and M = T((M∖d) ⊕ d). This is the truncation case of Corollary P.
> * **(c) No convex modification function.** Suppose 𝓜 contains G₁, G₂ with G₁ ∪ G₂ a flat
>   and G₁ ∩ G₂ ∉ 𝓜. Then f is not the restriction of any sublinear function. So B(M) is not
>   (B(M∖d) × ℝ) ·_st Y(Δ) for any polytope Δ.

*Proof.*
* **(a).** f and h_{Δ_{c∖d}} take the same value −[H ⊇ G] on rays, and both are linear on
  chain cones. The modification along F|_Σ is (Σ × ℝ) ·_st Γ_F, and Γ_F = Y(Δ_c) here.
* **(b).** (y, t) ↦ y identifies (B(M∖d) × ℝ) ∩ U_{Δ_c} with B(M∖d) ∩ U_{c∖d}. Then apply
  Lemma M, noting cl(c ∖ d) = G.
* **(c).** We have −e_{G₁} − e_{G₂} = −e_{G₁∩G₂} − e_{G₁∪G₂}, which is a point of B(M∖d).
  Sublinearity would give −1 = f(this point) ≤ f(−e_{G₁}) + f(−e_{G₂}) = −2, which is false. ∎

**The same holds dually for quotients.** For an elementary quotient M of N with principal cut
⟨G⟩, B(M) = B(N) ·_st Y(Δ_G), and Δ_G is positive iff cl G = E, iff M = T(N). Identifying
h_Δ|_{B(N)} with f_𝓜 in general would need "functions on B(N) with zero divisor are linear".
I have not checked this, so the converse direction through B(N) is stated only for Δ_G.

**Conclusion for corank 3, with positive polytopes only.** Through matroid fans, either as a
cylinder over a deletion or as a corank-2 B(N) cut by a simplex, Theorem P with a *positive*
polytope reaches B(M) only when M is a truncation of a corank-2 matroid. *Superseded by §8:*
positivity can be dropped (Theorem P♯), and principal extensions suffice.

> **Proposition T (truncations in corank 3).** Let M have corank 3 with M* simple, so M* has
> rank 3 and can be read as points in a plane. Then M = T(N) for some N iff the lines of M*
> with ≥ 3 points are pairwise disjoint or all pass through one common point.

*Proof.*
* **Translate to a rank-2 matroid.** M = T(N) forces r(N) = r(M) + 1, so N* has rank 2: its
  non-loops form parallel classes P_i, and L is its set of loops.
* **Bases of M*.** A triple J is a basis of M* iff E∖J is independent in N, iff J spans N*,
  iff J ⊄ P_i ∪ L for all i. So the collinear triples of M* are exactly the triples inside some
  P_i ∪ L.
* **Simplicity bounds L.** Two lines of M* share at most one point. So either there is at most
  one line with ≥ 3 points, or |L| ≤ 1, giving disjoint lines (L = ∅) or concurrent lines
  (L = {p}).
* **Conversely**, such lines define N* (L = ∅ or {p}, P_i = line minus L, other points as
  singletons), and T(N) = M. ∎

**The smallest open test case.**
* **The configuration M*_△.** Points 1, 3, 5 are the vertices of a triangle, 2, 4, 6 lie on
  its sides, and 7 is generic. Coordinates: columns of
  V = [[1,1,0,0,0,1,1],[0,1,1,1,0,0,3],[0,0,0,1,1,2,7]].
  * The only collinear triples are {1,2,3}, {3,4,5}, {1,5,6}. These lines meet pairwise in 1,
    3, 5 and are not concurrent. This was checked by a determinant scan of all 35 triples
    (`num/matroid/triangle_config.py`).
  * So M_△ := (M*_△)* is **not a truncation** (Proposition T).
* **Basic properties.** M_△ is realisable over ℚ and has rank 4 on 7 elements, corank 3.
  * It is simple: M*_△ has no cocircuits of size ≤ 2.
  * It is connected.
  * Its Bergman fan lives in ℝ⁶. This is the top case 2k = 6. An eighth generic point gives the
    sub-top case.
* **The variety.** W = ker V ∩ (ℂ^×)⁷. For a 3-dimensional X, the exponential points of X × W
  are the y ∈ X with:
  * e^{y₁} + e^{y₂} + e^{y₆} + e^{y₇} = 0,
  * e^{y₂} + e^{y₃} + e^{y₄} + 3e^{y₇} = 0,
  * e^{y₄} + e^{y₅} + 2e^{y₆} + 7e^{y₇} = 0.
* **Status.** B(M_△) is not reached by any matroid-fan route of this note (Propositions Q and
  T). It could still be reached through a non-matroidal codimension-2 fan, which I have not
  ruled out. Freeness and rotundity of X × W also still need to be checked.

## 8. Weak RI for B(M_△): positivity is not needed, only a zero set inside the target

The only use of positivity in Theorem P is to make u = (h_Δ − ℓ)∘Re an exhaustion on supp S.
When it fails, the zero set of h_Δ − ℓ either meets Re(AC), or it does not and Theorem P runs
unchanged.

> **Theorem P♯.** Let Σ′ be a contact-good fan of codimension k − 1 (for example any balanced
> codimension-2 fan, when k = 3). Let Δ be a polytope of dimension ≥ 1, and ℓ a linear form
> with h_Δ − ℓ ≥ 0 on Σ′. Let Z := {x ∈ Σ′ : h_Δ(x) = ℓ(x)}. If
>
> supp Σ ⊇ supp(Σ′ ·_st Y(Δ)) ∪ Z,
>
> then Σ is good.
>
> When Δ is Σ′-positive one can take Z = {0}, which recovers Lemma E.

*Proof.* Fix C. By the limit argument it suffices to treat AC for a.e. A, and to assume that AC
carries the non-zero current S of Theorem P, Step 1, supported in AC ∩ Re⁻¹(Σ′).
* **Case 1: Re(AC) ∩ Z ≠ {0}.** Since Z ⊆ supp Σ, we are done.
* **Case 2: Re(AC) ∩ Z = {0}.** Re(AC) ∩ Σ′ is a closed cone, and h_Δ − ℓ is ≥ 0 on it and
  vanishes only at 0. So h_Δ − ℓ ≥ c|x| there.
  * Hence u := (h_Δ − ℓ)∘Re ≥ c′|ζ| on AC ∩ Re⁻¹(Σ′) ⊇ supp S. It is a continuous psh
    exhaustion on supp S, because ℓ∘Re is pluriharmonic.
  * The rest is Theorem P, Steps 2–4, with u^s(ζ) := h_Δ(Re ζ − st) − ℓ(Re ζ):
    * u^s is still an exhaustion on supp S;
    * S ∧ dd^c u^s is supported over Σ′ ∩ (Y(Δ) + st) by the local support lemma, which holds
      for any Δ;
    * μ₀ = S ∧ dd^c u ≠ 0 by Lemma J, and μ₀({0}) = 0 by Lemma N;
    * the fan displacement rule gives a point of Re(AC) ∩ supp(Σ′ ·_st Y(Δ)) ∖ {0}. ∎

> **Corollary M.** Let M be a simple matroid of corank 3, and v ∈ E not a coloop. Suppose the
> modular cut of v in M∖v is principal. More generally, it suffices that the modification
> function f_v is the restriction to B(M∖v) of a support function h_P. Then B(M) is good.

*Proof.* Take:
* Σ′ := B(M∖v) × ℝ_v, a balanced codimension-2 fan, hence contact-good (§3).
* Δ := conv({e_v} ∪ P), where P = Δ_{c∖v} for a circuit c ∋ v with cl(c∖v) equal to the
  generator. So h_Δ(y, t) = max(t, h_P(y)).
* ℓ := λe_v + (1 − λ)m₀, with 0 < λ < 1 and m₀ ∈ relint P. For instance m₀ is the barycentre.

Then:
* **Nonnegativity.** Minimising over t,
  h_Δ − ℓ ≥ min_t[max(t, h_P(y)) − λt] − (1 − λ)⟨m₀, y⟩ = (1 − λ)(h_P(y) − ⟨m₀, y⟩) ≥ 0,
  everywhere.
* **The zero set lies in B(M).** On Σ′ the zero set is Z = {(y, h_P(y)) : y ∈ B(M∖v),
  h_P(y) = ⟨m₀, y⟩}. Every point (y, f_v(y)), y ∈ B(M∖v), lies in B(M): lift the chain of
  flats of M∖v carrying y to the chain of flats of M obtained by adding v to the members of the
  modular cut. So Z ⊆ graph(f_v) ⊆ B(M).
* **The stable intersection is B(M).** Σ′ ·_st Y(Δ) = div_{Σ′}(max(t, f_v)) is the modification
  of B(M∖v) along f_v. This is B(M) (Shaw). ∎

> **Theorem (weak RI for M_△).** Re(C) ∩ B(M_△) ≠ {0} for every 3-dimensional cone
> C ⊆ ℂ⁶ without real points. Through the graph trick and Lemma Cyl, the same holds in ℝ⁷
> with the lineality ℝ𝟙. So for every 3-dimensional X with C_X ∩ iℝ⁷ = {0}, Lemma O never
> applies to X × W, with W = ker V ∩ (ℂ^×)⁷ as in §7.

*Proof.* Take v = a vertex of the triangle (element 1, 3 or 5).
* **The cut is principal.** The circuits of M_△ through 1 are {1,2,6,7} and 5-sets. Every 5-set
  minus 1 spans M∖1, because no 2-point line of M*_△ lies inside the 3-point line {3,4,5}. So
  the modular cut of 1 is generated by cl({2,6,7}).
* **Apply Corollary M** with c = {1,2,6,7}. ∎

**Checks** (`num/matroid/verify_dichotomy.py`, `num/matroid/quotient_lp.py`).
* **(A) The cut.** The modular cut of vertex 1 is {cl{2,6,7}}.
* **(B) The stable intersection.** For three generic displacement vectors, all 215–227 cone
  pairs selected by the fan displacement rule lie in B(M_△). Each pair was tested with 40
  random points.
* **(C) The zero set.** 2880 sampled points of Z lie in B(M_△).
* **(D) Control.** The *set-theoretic* Σ′ ∩ Y(Δ_c) has points outside B(M_△) in 48 cone
  pairs. So the stable intersection, and Theorem P♯ rather than Theorem AP, is what makes the
  argument work.
* **(E) The 81 candidates.** Over all 81 matroids N with M_△ as elementary quotient:
  * only the three vertex deletions give a convex modification function;
  * none is positive (maximal LP slack 0). So Lemma E alone could not do it.

**Correction to §7.** The "Conclusion for corank 3" in §7 is superseded. It is correct only for
*positive* polytopes. With Theorem P♯, a principal single-element extension of any corank-2
matroid suffices; truncations are the special case of the free extension.

**What weak RI does not give.** Theorem R(ii) needs *strong* contact. Case 1 of Theorem P♯ only
produces a point of Z, so it gives no transversality. Strong RI for B(M_△) remains open, as
does the step from RI to infinitely many exponential points, which still rests on Theorem E_m.

## 9. Next steps

*Update (round 11, `GOOD_FANS.md`).* Items 1 and 2 are largely addressed there.
* Theorem P♭ removes the zero-set condition, except for cones inside L_Δ.
* Proposition C shows good ⇒ current-good, which settles the base of item 2 (the cylinder over
  B(M∖v) is current-good).
* Corollary MR covers principal-reducible matroids in every corank.
* The survey there lists three corank-3 matroids where no element is principal and no elementary
  lift is convex.

The list below is kept as written in round 10.

1. **Corank-3 matroids where no element is principal.**
   * In M_△ the side points and 7 are non-principal. A matroid in which *every* deletion has a
     non-convex modification function, for example one with a dual configuration that has no
     "principal" point, is the next test case.
   * For such M, Theorem P♯ with a non-matroidal Σ′, or several hypersurfaces, is the remaining
     route.
2. **Corank ≥ 4.** Theorem P♯ needs a contact-good (or current-good) Σ′ of codimension k − 1.
   The cylinder over B(M∖v) is only known to be good, not current-good.
3. **Strong contact for B(M_△)**, as input to Theorem R(ii).
4. **Degenerate contact** (`RI_HIGHER.md` §3).
