# Non-products in the real-part regime: the K-adic End–Rouché theorem and generic existence

This note extends the real-part theory from products X × W to general V. It addresses
`ROADMAP.md` §7.1, A5, for existence. Zariski density for non-products remains open (§6).

**Status.**
* **Theorem KGER [P], new.** The End–Rouché theorem with **K-adic boundary coordinates**. At an
  end of the fibres, the boundary coordinates are allowed to drift like K^v, v ∈ ℚ^{n−m}. This
  is needed even for generic non-products: when the fibre equations have coefficients of
  different y-degrees, GER's bounded ansatz can have no solution at an end where exponential
  points exist (§2).
* **Theorem G_V [P], new.** The analogue of Theorem G for non-products. Under the
  complete-intersection hypothesis, with C_X generically reduced and without real points, and a
  tropical regularity condition at infinity (TRI), V_A := {(Ay, s) : (y, s) ∈ V} has infinitely
  many exponential points for almost every A ∈ GL_n(ℝ). The fan that matters is
  Σ = Trop(V_y) of a generic fibre, and Theorem W supplies the contact.
* **Observation (§5).** In the real-part regime the sign condition costs nothing, for every V,
  because C_X = −C_X. So there the only residual class is degenerate contact (ROADMAP A4), plus
  failures of TRI.
* **Numerics:** `num/kger_check.py`, output `num/kger_check.out`, §7.
* Written and checked once, by the same author. It needs an independent check.

---

## 1. Setting

* **(CI)** V = Z(Φ₁, …, Φ_m, G_{m+1}, …, G_n) ⊆ ℂⁿ × (ℂ^×)ⁿ is irreducible of dimension n. Here
  Φ_j ∈ ℂ[y] cut out X, irreducible of dimension n − m, and G_j ∈ ℂ[y, s^{±1}] cut out the
  fibres. This is the setting of `GENERAL_V.md` §1, with e = m.
* **Fibres.** V_y := {s : G(y, s) = 0}. On a dense Zariski-open X° ⊆ X, V_y has pure dimension m
  and Trop(V_y) = Σ, a fixed balanced fan of dimension m. Σ is the tropical variety, for the
  trivial valuation, of the generic fibre over ℂ(X): Gröbner bases specialise on a dense open
  set.
* **The cone at infinity.** C_X := Z(Φ_top), assumed of pure dimension n − m. The real-part
  regime means C_X ∩ iℝⁿ = {0}.
* **Ends.** σ = cone(v₁, …, v_m) is unimodular, (V | E) is a ℤ-basis, and s = u^V τ^E as in
  `END_ROUCHE_GENERAL.md` §1. For j > m write
  G_j(y, u^Vτ^E) = u^{b_j}Ĝ_j(y, u, τ), with Ĝ_j polynomial in u and
  Ĝ_j(y, 0, τ) = Σ_{α∈A_j} c_{j,α}(y)τ^α ≢ 0.
  * Let D_{j,α} := deg c_{j,α}, and let c⁰_{j,α} be its top-degree form.
  * Such a factorisation always exists: Ĝ_j(y, 0, ·) is the initial form of G_j along σ.
* **K-adic initial forms.** For ζ ∈ ℂⁿ with c⁰_{j,α}(ζ) ≠ 0 for all α, and v ∈ ℚ^{n−m}, put
  M_j(v) := max_α (D_{j,α} + ⟨v, α⟩) and
  L_j^{(v)}(ζ, t) := Σ_{α : D_{j,α} + ⟨v,α⟩ = M_j(v)} c⁰_{j,α}(ζ)t^α,  t ∈ (ℂ^×)^{n−m}.

  These are the terms of Ĝ_j(Kζ, 0, K^v t) of highest order in K.

## 2. Why the bounded ansatz is not enough

Take n = 4 and fibre dimension m = 2:
* G₃ = y₃s₁ + s₂ + a₃s₃ + a₄s₄ − 1;
* G₄ = b₁s₁ + y₄s₂ + b₃s₃ + s₄ − 1;
* Φ₁, Φ₂ random quadrics.

For fixed y the fibre is a 2-plane in the torus. Σ is its Bergman fan, with flag cones
cone(e_i, e_i + e_j).

**At σ = cone(e₃, e₃ + e₄),** with τ = (s₁, s₂):
* The initial fibre system is y₃τ₁ + τ₂ = 1, b₁τ₁ + y₄τ₂ = 1. At y ≈ Kζ its solution is
  τ ≈ (1/(Kζ₃), 1/(Kζ₄)).
* GER's leading system keeps only the top y-degree. It reads ζ₃τ₁ = ζ₄τ₂ = 0, which has **no
  solution in the torus**. So GER says nothing at this end.
* With v = (−1, −1) the K-adic initial forms are ζ₃t₁ − 1 and ζ₄t₂ − 1. Their solution is
  isolated.
* The exponential points do exist (§7). Coordinates 1 and 2 sit on the logarithmic scale,
  Re y_i = −log K − log|ζ_i| + o(1), and coordinates 3 and 4 on the exponential scale.

This is the logarithmic chart of ROADMAP §6. At the exponential scale it enters only as a
lower-order shift, which the K-adic weights account for.

## 3. The K-adic End–Rouché theorem

> **Theorem KGER.** Assume (CI). Let θ ∈ ℝⁿ, let ω₀ ∈ ℂ^m with all Re ω₀,ᵢ < 0, put
> ζ₀ := Vω₀ + 2πiθ, and let v ∈ ℚ^{n−m}. Suppose:
> * (i) c⁰_{j,α}(ζ₀) ≠ 0 for all j > m and α ∈ A_j;
> * (ii) the system
>
>   Φ_top(Vω + 2πiθ) = 0,  L^{(v)}(Vω + 2πiθ, t) = 0,  in (ω, t) ∈ ℂ^m × (ℂ^×)^{n−m},
>
>   has an isolated solution (ω₀, t₀).
>
> Then for every large K with Kθ ∈ ℤⁿ, V has an exponential point
>
>   y_K = K(Vω_K + 2πiθ) + (log K)·Ev + E log t_K,  with (ω_K, t_K) → (ω₀, t₀).
>
> In particular V has infinitely many exponential points, and |y_K/K − ζ₀| = O(log K/K).

*Proof.* Fix a compact neighbourhood B of (ω₀, t₀) on which Re ω_i ≤ −c < 0, the c⁰_{j,α}(ζ)
do not vanish, and t stays in a compact subset of the torus. For (ω, t) ∈ B put
ζ := Vω + 2πiθ and define y by the formula above.
* *Exponentials.* Since Kθ ∈ ℤⁿ, e^y = u^V (K^v t)^E with u = e^{Kω}. So |u| ≤ e^{−cK} and
  τ = K^v t.
* *X-equations.* y = Kζ + O(log K), so K^{−d_j}(Φ_j(y) − x_j) = Φ_{j,top}(ζ) + O(log K/K).
* *Fibre equations.* c_{j,α}(y) = K^{D_{j,α}}c⁰_{j,α}(ζ)(1 + O(log K/K)), uniformly on B.
  Also τ^α = K^{⟨v,α⟩}t^α. Hence
  K^{−M_j}Ĝ_j(y, 0, τ) = L_j^{(v)}(ζ, t) + O(K^{−δ}) + O(log K/K),
  where δ > 0 is the smallest positive gap between the weights D_{j,α} + ⟨v, α⟩.
  The u-dependent terms are O(e^{−cK}K^{C}).
* *Rouché.* So the normalised system converges uniformly on B to the system in (ii), whose zero
  (ω₀, t₀) is isolated. Rouché's theorem for holomorphic maps (as in GER) gives a zero
  (ω_K, t_K) ∈ B for all large K. The corresponding y_K is an exponential point of V. ∎

For v = 0 and Ĝ_j(y, 0, τ) homogeneous of a single y-degree, this is GER. As in GER, θ may be
perturbed to a rational value, because isolated zeros persist.

## 4. Generic existence for non-products

> **(TRI) Tropical regularity at infinity along σ.** There is a ℂ^×-invariant proper Zariski-closed
> subset B_σ ⊊ C_X, proper on each component, such that every ζ ∈ C_X ∖ B_σ satisfies (i) of
> KGER, and the system L^{(v)}(ζ, ·) = 0 has an isolated solution in (ℂ^×)^{n−m} for some v.

*Why TRI is natural.*
* Let ζ ∈ C_X be generic, and let Γ ⊂ X be an algebraic curve tending to infinity in
  direction ζ, through generic points.
* Since σ ⊆ Σ, the initial degeneration in_σ(V_y) is non-empty for y ∈ Γ. Its points mod the
  σ-torus are algebraic functions of y along Γ. They have Puiseux expansions K^v t₀(1 + o(1)),
  and t₀ solves L^{(v)}(ζ, ·) = 0.
* So solutions always exist. TRI asks for one of them to be isolated. This is a Zariski-open
  condition, which holds in the example of §2 at every flag cone checked.
* B_σ is ℂ^×-invariant because L^{(v)}(λζ, t) = λ^{M_j}L^{(v)}(ζ, λ^{−v}t), for a local branch of
  λ^{−v}.

> **Theorem G_V (generic existence for non-products).** Assume (CI). Assume that C_X is
> generically reduced, of pure dimension n − m, with C_X ∩ iℝⁿ = {0}. Fix a unimodular fan
> structure on Σ, and assume TRI along each of its maximal cones. Then for almost every
> A ∈ GL_n(ℝ), V_A := {(Ay, s) : (y, s) ∈ V} has infinitely many exponential points.

*Proof.*
1. **V_A is of the same kind.** It satisfies (CI), with Φ∘A⁻¹ and G(A⁻¹y, s). Its fibre over Ay
   is V_y, so it has the same fan Σ. Its cone at infinity is AC_X. TRI for V_A at ζ is TRI for V
   at A⁻¹ζ, because the top forms become c⁰_{j,α}(A⁻¹ζ).
2. **Contact.** Σ is a balanced fan of codimension n − m = dim C_X. By Theorem W (ROADMAP §4.4,
   [P] in every codimension), Re(AC_X) ∩ Σ ≠ {0} for every A. By Lemma W⇒I (`GOOD_FANS.md` §2),
   for A outside a null set there is a contact ζ₀ ∈ AC_X with Re ζ₀ ∈ relint σ, for a maximal
   cone σ of the fixed structure, isolated in AC_X ∩ (ζ₀ + span_ℂ σ).
3. **A generic contact nearby.** Apply the argument of `DENSITY_EM.md` Lemma 8 to the finite map
   AC_X → ℂⁿ/span_ℂ σ near ζ₀. Let B be the union of: the singular and non-reduced points of
   AC_X, the critical points of the map, and A·B_σ. B is a proper analytic subset near ζ₀, so its
   image cannot contain the real neighbourhood of the image of ζ₀. This gives a contact ζ₁ near
   ζ₀, with Re ζ₁ ∈ relint σ, that is a simple root of the X-part, and with A⁻¹ζ₁ ∉ B_σ.
4. **Sign.** The end along σ needs Re ζ ∈ −relint σ. Since AC_X is a complex cone, −ζ₁ ∈ AC_X,
   with Re(−ζ₁) ∈ −relint σ. B_σ is ℂ^×-invariant, so TRI holds at −A⁻¹ζ₁. Write
   −ζ₁ = Vω₁ + 2πiθ₁ with Re ω₁ < 0.
5. **KGER.** The system of KGER(ii) at −ζ₁ is block triangular:
   * the X-part involves ω alone and has the simple root ω₁;
   * the fibre part L^{(v)}(−ζ₁, t) = 0 has an isolated solution t₁ by TRI.

   So (ω₁, t₁) is isolated, and KGER gives infinitely many exponential points of V_A. ∎

*Since then (Corollary W′, ROADMAP §4.4).* The hypothesis C_X ∩ iℝⁿ = {0} can be weakened to:
some component C′ of C_X, generically reduced, has no real points. Theorem W applies to C′, and
the contact of step 2 is taken on C′, off the other components.

## 5. Consequences

* **The sign condition is free in the real-part regime.** By step 4, any contact in
  ±relint σ can be used, for products as for non-products. So the "real loci" residual class
  of `END_ROUCHE_GENERAL.md` §5, where the sign condition fails, belongs entirely to the
  imaginary regime. In the real-part regime, a K-generic parameter can fail only through:
  * degenerate contact: every contact lies on a lower face or is not isolated (ROADMAP A4);
  * failure of TRI, or of reducedness of C_X, at every contact.
* **Transfer.** Regularity, isolatedness, TRI and reducedness are Zariski-open, defined over K.
  So at a K-generic parameter with a non-degenerate contact that satisfies them, V has
  infinitely many exponential points.
* **Necessity (a remark, not proved here).** One expects the analogue of Lemma O: escaping
  exponential points have real directions in Re(C_X) ∩ Σ.
  * The amoeba of V_y lies within O(log(2 + |y|)) of Trop(V_y), since the coefficients are
    polynomials in y. So at the scale |y| only Σ is visible.
  * The exception is exponential points that approach the locus X ∖ X°, where a coefficient
    vanishes, exponentially fast. There a coefficient of size e^{−a|y|} acts like a valuation,
    and the limit directions lie in a valued tropical variety.
  * Theorem G_V does not need this direction.

## 6. What remains open

* **Zariski density for non-products.** *Since then:* Theorem ZI_K (`DENSITY_IRRATIONAL.md` §5b)
  gives density at non-degenerate end charts under (I), and Lemma ZR_V (`SURFACE_FIBRES.md` §2)
  removes (I) unless the component of C_X lies in a rational hyperplane. What follows concerns
  that last case, where a non-product Theorem Z_m would be needed. The approximants of
  `DENSITY_EM.md` are no longer algebraic. They involve (log K)·Ev and log t(ζ), i.e. logarithms
  of algebraic functions.
  * The vertex case of Theorem Z_m should survive. Along each line the functions are
    t^D(log t)^i·(analytic in t^{−1/N}), and such a function cannot be exponentially small at
    all large integers without vanishing. Vanishing on all lattice lines in all rational
    directions of a cone then forces it to vanish identically.
  * The face case needs Lindemann–Weierstrass over a field containing logarithms (Ax). There,
    e^{γ} ∈ 𝔽 no longer forces γ to be constant. The resulting identity e^{⟨q,w̃⟩} = (algebraic)·
    e^{2πi⟨p,κ⟩} would have to be excluded by freeness and rotundity together. Not done in
    general.
  * *Since then (`SURFACE_FIBRES.md` §2b, Proposition Z_q).* When the face comes from the rational
    hyperplane itself, the identity is excluded. This covers every case for e = 2, and e ≥ 3
    under a condition (OPEN). The oscillating factors along the face are 1 on a sublattice, the
    vertex-case tameness puts the tie on all of U, and the logarithms enter only through the end
    value γ, whose exponential is algebraic. The tie is then a polynomial in e^{q·y/m₀} over
    algebraic functions on X, which one-variable Lindemann–Weierstrass and freeness exclude.
* **Degenerate contact** (A4), as for products.
* **Failures of TRI**, where the K-adic system at every contact has non-isolated solutions.
  These need further log scales or next-order terms, i.e. chart completeness (A7).
* **Without (CI).** Replace the equations by the scheme-theoretic closure of V at infinity
  (`GENERAL_V.md` §8, item 4).

## 7. Numerical check (`num/kger_check.py`, output `num/kger_check.out`)

The example of §2, with random coefficients (seed 3). For each end, the script finds θ ∈ ℤ⁴ and
a root ω₀ with Re ω₀ < 0, starts Newton at the K-adic prediction, and reports the following.

* **End A, σ = cone(e₃, e₃ + e₄), v = (−1, −1).**
  * Exponential points are found for K = 4, …, 128, with residuals ≤ 3·10⁻³⁴.
  * Re y₁, Re y₂ = −log K − 2.80 and −log K − 1.56. The shifts are −log|ζ₃| and −log|ζ₄|.
  * τ/(K^v t₀) → 1 at rate 1/K: 1.0005 + 0.0034i and 1.0032 + 0.0049i at K = 128.
  * |y/K − ζ₀| = 0.064 at K = 128, decreasing like (log K)/K.
* **End B, σ = cone(e₁, e₁ + e₃), v = (−1, 0).** The same convergence:
  * one logarithmic coordinate, Re y₂ ≈ −log K − 1.70;
  * one bounded coordinate, Re y₄ → 0.35, since s₄ → 1/a₄;
  * two exponential-scale coordinates.

At end A, GER's bounded leading system has no solution, so these points are invisible to GER.
