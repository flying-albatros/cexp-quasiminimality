# Degenerate contact: exponential points from contacts on lower faces (Theorem FK)

This note addresses `ROADMAP.md` §7.1, A4. After `FIBRE_FAN.md` §5, degenerate contact is the
only residual class of the real-part regime. "Degenerate" means that every contact of Re(C_X)
with the fan lies on a lower-dimensional face, or is not isolated.

**Status.**
* **Theorem FK [P], new.** Take a contact on a face τ of codimension r ≥ 1 of Trop(W) that is
  non-degenerate at next order. It produces exponential points if a Kronecker condition holds on
  the r-dimensional boundary variety Γ_τ = W̄ ∩ O_τ.
  * The theorem is a hybrid. It uses the exponential decay of Theorem E_m along τ, and the
    Kronecker mechanism of Theorem GK (`GENERAL_V.md`) on Γ_τ, which plays the role of the limit
    fibre.
* **Corollary FK′ (dense case) [P].** Suppose k ≥ r + 1 and the contact set at τ is not tangent to
  a rational hyperplane. Then the Kronecker condition holds as soon as a log-map on Γ_τ is étale
  at one point. So *irrational* degenerate contacts are not an obstruction.
* **Corollary FK1 (walls, r = 1) [P].** With KRONECKER's line lemma and a half-plane argument,
  FK applies at every wall contact. The one exception is rank-1 rational data, where a character
  must take a given value; this is the analogue of K2.
* **What is left of A4:**
  * rational (flat) contact sets on faces of codimension r ≥ 2, and on walls the rank-1
    rational case with an omitted value;
  * contacts on faces of codimension r ≥ k;
  * non-isolated contacts.

  These mirror the residual (B₀) of products with a curve (`KRONECKER.md` Theorem P′).
* **Numerics:** `num/fk_check.py`, output `num/fk_check.out`, §5.
* Written and checked once, by the same author. It needs an independent check.

---

## 1. Setting

* **X.** X = {Φ₁ = x₁, …, Φ_m = x_m} ⊆ ℂⁿ, with deg Φ_j = d_j. X is irreducible of dimension
  k = n − m, and C := Z(Φ_top) has pure dimension k. The real-part regime: C ∩ iℝⁿ = {0}.
* **W.** W ⊆ (ℂ^×)ⁿ is irreducible of dimension m.
* **The face.** τ is a unimodular cone of Trop(W) of dimension m − r, with 1 ≤ r ≤ m.
  * Its generators form V_τ (n × (m − r)). Complete them by E_τ (n × (k + r)) to a ℤ-basis.
  * Toric coordinates: s = u^{V_τ}τ^{E_τ}, with u ∈ (ℂ^×)^{m−r} and τ ∈ (ℂ^×)^{k+r}.
* **(a) Boundary variety.** Γ_τ := W̄ ∩ {u = 0} ⊆ (ℂ^×)^{k+r}, of dimension r.
  * Assume W̄ is smooth and transverse to {u = 0} along a non-empty open Γ_τ° ⊆ Γ_τ. This holds
    for schön W.
  * Then near Γ_τ°, W̄ = {τ = G(u, γ)}, with γ ∈ Γ_τ and G(0, γ) = γ. This gives the
    exponential family
    y = V_τw + E_τ(log G(e^w, γ) + 2πiκ),  κ ∈ ℤ^{k+r}.
* **The contact.** ζ₀ ∈ C with Re ζ₀ ∈ −relint τ. Write ζ₀ = V_τω₀ + 2πiE_τθ₀, with
  Re ω₀ < 0 componentwise and θ₀ ∈ ℝ^{k+r}.
* **(b) Non-degeneracy at next order.**
  * ζ₀ is a smooth point of the scheme Z(Φ_top).
  * L := DΦ_top(ζ₀), an m × n matrix, satisfies rank(LV_τ) = m − r.

  The leading system Φ_top(V_τω + 2πiθ) = 0 is overdetermined: m equations in m − r unknowns.
  Condition (b) says ω₀ is a non-degenerate solution of it.

**Next-order data.**
* Let ℓ be an r × m matrix of rank r with ℓLV_τ = 0.
* Put Λ := ℓLE_τ ∈ ℂ^{r×(k+r)}.
* Put c_j := Φ_{j,d_j−1}(ζ₀), minus x_j if d_j = 1, and c′ := ℓc.
* On the universal cover Γ̃_τ° put h(γ̃) := Λ·log γ + c′ ∈ ℂ^r.
* Let H := the closure of Λℤ^{k+r} in ℂ^r.

**Euler's identity: Λθ₀ = 0.** Indeed Lζ₀ = (d_jΦ_{j,top}(ζ₀))_j = 0, so
0 = ℓL(V_τω₀ + 2πiE_τθ₀) = 2πiΛθ₀.

## 2. The theorem

> **Theorem FK.** Assume (a) and (b). Suppose there is γ̃₀ ∈ Γ̃_τ° with dh(γ̃₀) invertible and
> h(γ̃₀) ∈ −2πiH. Then X × W has infinitely many exponential points.
>
> More precisely, there is R such that for every large K there is an exponential point
>   y_K = V_τ(Kω₀ + ŵ_K) + E_τ(log γ_K + 2πiκ_K),
> with κ_K ∈ ℤ^{k+r}, |κ_K − Kθ₀| ≤ R, γ_K near γ₀ on Γ_τ, and ŵ_K bounded. In particular
> y_K = Kζ₀ + O(1).

*Proof.* Write κ = Kθ₀ + δ, with δ bounded, and y = Kζ₀ + η, where
η := V_τŵ + E_τ(log γ + 2πiδ) + O(|e^w|), and w = Kω₀ + ŵ.
1. **Expansion.** Φ_top(ζ₀) = 0, so for each j,
   K^{−(d_j−1)}(Φ_j(y) − x_j) = L_jη + c_j + O((1 + |η|²)/K).
   The term O(|e^w|) is O(e^{−cK}).
2. **The limit system** is N(ŵ, γ̃; δ) := LV_τŵ + LE_τ(log γ + 2πiδ) + c = 0. Split ℂ^m as
   range(LV_τ) ⊕ (a complement):
   * the range component determines ŵ uniquely, because LV_τ is injective by (b);
   * the ℓ-component reads h(γ̃) + 2πiΛδ = 0. Since Λθ₀ = 0, this is h(γ̃) + 2πiΛκ = 0.

   The Jacobian in (ŵ, γ̃) is block triangular, with blocks LV_τ and dh. So it is invertible
   near γ̃₀.
3. **Kronecker, uniformly in K.** Let g* ∈ H with h(γ̃₀) + 2πig* = 0. For every ε > 0 there is
   R(ε) such that for every K some κ ∈ ℤ^{k+r} has |κ − Kθ₀| ≤ R(ε) and |Λκ − g*| < ε.
   * Let S be the closure of {Kθ₀ mod ℤ^{k+r} : K > 0} in the torus ℝ^{k+r}/ℤ^{k+r}. It is
     compact.
   * For s ∈ S with lift s̃, Λs̃ is a limit of points Λ(Kθ₀ − p) = −Λp with p ∈ ℤ^{k+r}, again
     by Λθ₀ = 0. So Λs̃ ∈ H, and Λ(ℤ^{k+r} − s̃) = Λℤ^{k+r} − Λs̃ is dense in H.
   * So for each s ∈ S some lattice point of ℤ^{k+r} − s̃ has its Λ-image within ε/2 of g*. It
     stays within ε for nearby shifts.
   * Finitely many such neighbourhoods cover S. R(ε) is the largest |δ| used.
   * This step uses only shifts in S. For a general shift s, Λ(ℤ^{k+r} − s̃) need not come near
     g*.
4. **Rouché.** For such κ, the limit system has a non-degenerate zero within O(ε) of
   (ŵ*(δ), γ̃₀), by the inverse function theorem. Since δ ranges over a bounded set, the margin
   is uniform. The full system differs from it by O(1/K) + O(e^{−cK}). Rouché's theorem for
   holomorphic maps gives a zero for all large K. ∎

> **Corollary FK′ (dense case).** Assume (a) and (b). Suppose:
> * Λ, as an ℝ-linear map ℝ^{k+r} → ℂ^r ≅ ℝ^{2r}, is onto;
> * no non-zero integer covector vanishes on its kernel.
>
> Then H = ℂ^r. So X × W has infinitely many exponential points as soon as h is étale at one point
> of Γ̃_τ°. The kernel has dimension k − r, so this case needs **k ≥ r + 1**.

*Proof.* The closure of ℤ^{k+r} + ker Λ is ℝ^{k+r} exactly when no non-zero integer covector
vanishes on ker Λ. ∎

### 2b. Walls (r = 1): the line lemma removes all but a rational residue

For r = 1, Γ_τ is a curve and Λ =: λ ∈ ℂ^{1×(k+1)}.
* The punctures P of the smooth completion of Γ_τ have valuation vectors v_P ∈ ℤ^{k+1}. These are
  the primitive images in ℝⁿ/span τ of the maximal cones σ ⊃ τ, so Trop(Γ_τ) is the star of τ.
* This fan is balanced, so Σ_P v_P = 0, counted with multiplicity.
* Put a_P := λ·v_P.

> **Corollary FK1 (walls).** Let r = 1, assume (b), and let W be schön, so that (a) holds along
> all of Γ_τ. Suppose a_P ≠ 0 for some puncture P; otherwise h is constant on Γ_τ. Then X × W
> has infinitely many exponential points, with one possible exception: λ = μq with μ ∈ ℂ^× and
> q ∈ ℤ^{k+1} primitive. In that case they exist iff the character γ^q takes the value e^{−c′/μ}
> at a non-critical point of Γ_τ. That fails only if e^{−c′/μ} is one of the finitely many values
> that γ^q omits on Γ_τ, or one of its finitely many critical values.

*Proof.* Near a puncture P, log γ = v_P w + α_P + O(e^{Re w}) on a half-plane Re w ≪ 0. So
h = a_P w + b_P + O(e^{Re w}). If a_P ≠ 0, Rouché on unit discs shows that h maps a region near P
étale onto a half-plane H_P = {Re((z − b_P)/a_P) < −R_P} (`KRONECKER.md`, Lemma H). Consider the
closed subgroup H = closure(λℤ^{k+1}) ⊆ ℂ.
* *H not discrete.* Then H contains a real line ρℝ. Lemma H applies unchanged. Its proof uses
  only that some a_P ≠ 0, that Σ_P a_P = 0, and that h is open. So h(Γ̃_τ) meets −2πiρℝ in a
  relatively open set. That set contains a point of −2πiH that is not a critical value. ✓
* *H a lattice.* The half-plane H_P contains a fundamental domain of the lattice 2πiH, so it
  contains a point of −2πiH, and h is étale above H_P. ✓
* *H discrete of rank 1.* Then λ = μq with q primitive. As in Corollary K2,
  h(γ̃) + 2πiμk = 0 for some k ∈ ℤ iff γ^q(γ̃) = e^{−c′/μ}, and every branch occurs.
* *H = {0}* is excluded by a_P ≠ 0. ∎

So **for walls the residue of A4 is the rank-1 rational case**, λ ∈ ℂ·ℚ^{k+1}, with an omitted
value. It is the exact analogue of Corollary K2 and of the residual (B₀) for products with a
curve. In particular, the rank-2 rational case, which Corollary FK′ does not cover, needs no
condition at all.

## 3. What the dense condition means: contact sets

* **The contact set at τ** is Γ_C(τ) := {ζ ∈ C : Re ζ ∈ span τ}.
* **Its dimension.** Suppose also that ζ ↦ Re ζ mod span τ maps T_{ζ₀}C onto ℝⁿ/span τ. Then
  near ζ₀, Γ_C(τ) is a real manifold of dimension 2k − (k + r) = k − r, and Re ζ stays in
  −relint τ on it.
* **Its tangent directions lie in ker Λ.** Write a tangent vector as V_τdω + 2πiE_τdθ. Then
  L(V_τdω + 2πiE_τdθ) = 0, and applying ℓ gives Λdθ = 0. So ker_ℝΛ contains the tangent space of
  the θ-projection of Γ_C(τ). When Λ is onto over ℝ, the two have the same dimension k − r, so
  they are equal.
* **So the dense condition** says that the contact set at τ is not tangent at ζ₀ to a rational
  hyperplane, in the coordinates θ. As ζ₀ moves along a contact set of dimension k − r ≥ 1, this
  fails only if every tangent space is rational. That happens for rationally flat pieces, and
  for configurations cut out by countably many real-analytic conditions.
* **When h is étale.** dh = Λ∘dlog on TΓ_τ. It fails to be an isomorphism everywhere only in a
  special position: by Ax's theorem, Γ_τ would then lie in a coset of a subtorus on which Λ∘dlog
  degenerates.

**Relation to the known mechanisms.**
* r = 0 is Theorem E_m. There is no Λ, and the contact itself is the solution.
* At a real direction at infinity, σ = 0 and the boundary variety is the limit fibre T₁. That
  is Theorem GK, with its dense case GK2, which needs n ≥ 2e + 1. Here the analogue is
  k + r ≥ 2r + 1.
* Theorem FK interpolates: exponential decay in the m − r directions of τ, and Kronecker
  density on Γ_τ in the remaining ones.

## 4. Consequences for A4

At a K-generic parameter in the real-part regime, the remaining case is degenerate contact.

**Theorem FK handles it** whenever:
* some face τ of codimension r ≤ k − 1 carries a contact that is non-degenerate at next order
  (b);
* the contact set is not tangent to a rational hyperplane there;
* h is étale somewhere on Γ_τ.

The conditions (a), (b) and étaleness are Zariski-open. The irrationality of the tangent space
is generic along a contact set of positive dimension.

**What is left of A4:**
1. **Rational contact sets**, where H ≠ ℂ^r at every contact. Then FK needs its coincidence
   condition h(γ̃₀) ∈ −2πiH. This is the analogue of case K2 and of the residual (B₀) of
   `KRONECKER.md`.
   * *On walls (r = 1) this is settled by Corollary FK1*, except for the rank-1 rational case
     λ ∈ ℂ·ℚ^{k+1}. There the condition is that a character takes a given value, which fails for
     at most finitely many values.
   * For r ≥ 2 the rational cases are open. They need a higher-dimensional half-space argument,
     as in `GENERAL_V.md` GK3.
2. **Faces of codimension r ≥ k.** There the contact set at τ has dimension ≤ 0, so Λℤ^{k+r} is
   a lattice at best. Example: X a curve (k = 1), where Mantova–Masser apply.
3. **Non-isolated contacts**, where LV_τ is rank-deficient, or ζ₀ is singular.
4. **h nowhere étale.**

Non-products need the K-adic charts of `FIBRE_FAN.md` in place of the exponential family. That
case is not written out.

## 5. Numerical check (`num/fk_check.py`, output `num/fk_check.out`)

**The example.**
* n = 4. W = {a·s = 1, b·s = 1} (schön, dimension 2). X = {Φ₁ = x₁, Φ₂ = x₂} with random
  quadrics (k = 2).
* The wall τ = ray(e₄), r = 1, where s₄ → 0 alone. Then V_τ = [e₄] and E_τ = [e₁, e₂, e₃].
* The boundary curve Γ_τ is the line {a₁s₁ + a₂s₂ + a₃s₃ = 1, b₁s₁ + b₂s₂ + b₃s₃ = 1} in
  (ℂ^×)³.

**The contact.**
* Here k − r = 1, so the contact set at τ is a single real ray, θ₀ = (−0.784, −0.410, 0.466),
  with ω₀ = −0.868 + 1.699i.
* Euler's identity Λθ₀ = 0 holds to 10⁻³⁵.
* θ₀ has an irrational direction, so this is the dense case.

**The construction.** For each K the script:
* takes the lattice point κ within distance 12 of Kθ₀ for which Λκ is closest to
  g* = −h(γ₀)/2πi;
* solves the one-dimensional equation h(γ) + 2πiΛκ = 0 on Γ_τ near γ₀, and gets ŵ from the
  range equation;
* runs Newton on the full exponential system from the predicted point.

**Result.**
* For K = 20, 40, …, 640 Newton converges, with residuals ≤ 3·10⁻³³.
* |y − y_pred| decreases like 1/K: from 0.70 at K = 20 to 0.022 at K = 640.
* Re y₁, Re y₂, Re y₃ stay at about (−1.6, −0.47, −1.1), a point of Γ_τ. Re y₄ ≈ −0.87K
  decays along the wall.
* y/K → ζ₀.

These points lie at the wall, which Theorem E_m does not use. The theorem only needs the
construction to work at this contact, so the check does not depend on whether non-degenerate
contacts exist elsewhere in this example.
