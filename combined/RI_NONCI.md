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
* **What remains (§6).** Fans of codimension k ≥ 3 that are not, support-wise, of the form
  above. Bergman fans of non-erectible matroids of corank ≥ 3 are natural candidates to test.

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

## 7. Next steps

1. **Test the smallest candidate.** Take the smallest realisable non-erectible connected matroid
   of corank 3 (n ≥ 7), and check whether its Bergman fan is in the class of §6, for example by
   a set-theoretic decomposition B(N) ∩ Y(Δ).
2. **Prove contact-goodness directly for more fans.** Theorem P only needs a submersive contact
   point. So any new contact-good fan of codimension 3, say a Bergman fan, propagates at once to
   all its hypersurface sections. For irreducible fans, contact-goodness is equivalent to strong
   RI, which suggests looking for a degree argument on the link.
3. **Degenerate contact.** This is the case where π_τ(C) is a complexified real subspace
   (`RI_HIGHER.md` §3).
