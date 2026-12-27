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
* **Corollary FK2 (any codimension, co-compact case) [P].** What FK needs is that the subgroup H
  be co-compact, not dense. Suppose Λ has full real rank 2r, which is generic whenever τ carries
  contacts, and some end of Γ_τ is non-degenerate. Then FK applies with no coincidence condition,
  for rational contact sets as well.
* **Corollary FK3 (real-rank-deficient Λ) [P].**
  * In the fully real case, GENERAL_V's amoeba–plane Lemma H_e gives the solution, under its
    transversality condition and isolatedness, exactly as for Corollary GK3.
  * In mixed real rank, a local argument at one end works under a sign condition.
* **Consequence: A4 and A6 are one problem.** What is left of degenerate contact is the open part
  of the real case of Theorem GK (§2d).
* **Update (`BOUNDARY_EAC.md`) [P, conditional on Gallinaro's Theorem 8.8].**
  * The Kronecker condition of Theorem FK is exponential-algebraic closedness for
    ker Λ × Γ_τ, a linear space times a variety. Gallinaro proved that case.
  * So FK applies as soon as two conditions hold: (E) h is étale somewhere on Γ_τ, which is
    equivalent to rotundity of ker Λ × Γ_τ; and (F) the row space of Λ contains no rational
    vector. When (F) fails, a single coincidence condition decides (Corollary FG,
    Proposition BR).
  * This contains FK′, FK1, FK2 and FK3(a). For existence it makes the following unnecessary:
    the sign condition of FK3(b), the subspace lemma of §2c, Lemma H_e's condition (i), the
    isolatedness, and a non-degenerate end.
* **What is left of A4:**
  * ~~mixed real rank without an end satisfying the sign condition; fully real Λ where Lemma
    H_e's condition (i) or isolatedness fails; rational coincidences. On walls the only residue
    is the rank-1 rational case with an omitted value;~~
  * ~~contacts on faces of codimension r ≥ k;~~ *covered by Corollary FG whenever such a contact
    exists and satisfies (b);*
  * *Update (`BOUNDARY_EAC.md` §6.3).* Two cases are left:
    * non-rotund boundary data, where (E) fails on every component of Γ_τ;
    * rational coincidences, where the row space of Λ contains rational vectors and the
      coincidence value w* lies in an exceptional proper closed set B.

    On walls this is again the rank-1 rational case with an omitted value.
  * non-isolated contacts.
  * *Closed as a mechanism (`BOUNDARY_EAC.md` §8).*
    * FK's limit problem is A_X × in_τ(W), an affine space times the initial degeneration of W.
      (b) and (E) together are exactly its rotundity, so non-isolated contacts at smooth points of
      C are non-rotund limits.
    * Every remaining case is a degenerate next-order limit: a singular contact, a non-rotund
      limit, a non-reduced boundary, or a rigid coincidence. These are moved to A7 (chart
      completeness).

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

* *Refinement (`PRODUCTS_SURFACE.md`, Lemma W₈, step 4) [P].* "Non-critical" can be dropped. For
  r = 1 the γ̃-equation of Theorem FK is scalar once ŵ is eliminated, and its zero at a critical
  point of h is isolated, since h is not constant. Rouché's theorem replaces the inverse
  function theorem in step 4 there, uniformly since δ is bounded. So the exception is only that
  e^{−c′/μ} is one of the finitely many values that γ^q omits on Γ_τ.
* *Since then (`PRODUCTS_SURFACE.md`, Theorem LS_W) [P]:* for n = 4 and W a surface, the omitted
  value is not an exception either, under a next-order condition (ν_W). It is the value of γ^q at
  a puncture of Γ_τ, a corner of W̄ over a cone in q^⊥, and a log-scale chart there, as in Theorem
  LS for curves, gives the points.

So **for walls the residue of A4 is the rank-1 rational case**, λ ∈ ℂ·ℚ^{k+1}, with an omitted
value. It is the exact analogue of Corollary K2 and of the residual (B₀) for products with a
curve. In particular, the rank-2 rational case, which Corollary FK′ does not cover, needs no
condition at all.

### 2c. Any codimension: what matters is co-compactness, not density

The half-plane argument of §2b works in every codimension. In Theorem FK, H need not be dense.
It suffices that H is **co-compact**, which is the generic situation whenever the face carries
contacts at all.

> **Corollary FK2 (co-compact case).** Assume (b), and let W be schön. Suppose:
> * (i) Λ, as an ℝ-linear map ℝ^{k+r} → ℂ^r, has real rank 2r;
> * (ii) some maximal cone ρ of a unimodular fan structure on Trop(Γ_τ), with generators
>   V_ρ ∈ ℤ^{(k+r)×r}, has ΛV_ρ invertible.
>
> Then the hypothesis of Theorem FK holds, so X × W has infinitely many exponential points. **No
> coincidence condition is needed**, and the contact set at τ may be rational.

*Proof.*
1. **H is co-compact.** By (i), Λ(ℝ^{k+r}) = ℂ^r. Since ℝ^{k+r} = ℤ^{k+r} + [0, 1)^{k+r},
   ℂ^r = Λℤ^{k+r} + Λ[0, 1)^{k+r}. So every closed ball of radius D₀ := diam Λ[0, 1]^{k+r}
   meets every coset of Λℤ^{k+r}, and hence of H, in particular −2πiH.
2. **Γ_τ has a regular end along ρ.** W is schön, so W̄ is smooth and transverse to all orbits.
   Hence the closure of Γ_τ in the orbit closure of τ is smooth and transverse to that variety's
   orbits, which correspond to the cones σ ⊃ τ. So near the orbit of ρ, Γ_τ is parametrised as in
   Theorem E_m:
   log γ = V_ρw + E_ρ log g_ρ(e^w),  Re w_i ≪ 0.
   Here (V_ρ | E_ρ) is a ℤ-basis of ℤ^{k+r}, and g_ρ is holomorphic with g_ρ(0) ∈ (ℂ^×)^k.
3. **The image of h near this end.** There h(w) = ΛV_ρw + b + O(|e^w|), with
   b := ΛE_ρ log g_ρ(0) + c′.
   * Let s₀ > 0 be the smallest singular value of ΛV_ρ.
   * For w* with Re w*_i ≤ −R − 1, consider the sphere |w − w*| = 1. On it
     |ΛV_ρ(w − w*)| ≥ s₀, while the error term is O(e^{−R}) < s₀ for R large.
   * So by Rouché h takes the value ΛV_ρw* + b near w*, and dh = ΛV_ρ + O(e^{−R}) is invertible
     there.
   * Hence h(Γ̃_τ) ⊇ Ω := b + ΛV_ρ(Q), where Q := {Re w_i ≤ −R − 1 for all i}, and h is étale
     above Ω.
4. **Large balls.** Q contains the ball of radius T around (−R − 1 − T, …, −R − 1 − T). Its
   image under ΛV_ρ contains a ball of radius s₀T. Take s₀T > D₀. Then Ω contains a point of
   −2πiH, by step 1, and it is an étale value of h. ∎

**When the hypotheses hold.**
* The contact set at τ has expected dimension k − r (§3). Since it is a cone, contacts on τ
  exist in general position only if k − r ≥ 1.
* Then k + r ≥ 2r + 1, and real rank 2r is the generic case. Condition (ii) is also generic.
* So FK2 covers generic degenerate contacts, rational or not.
* FK′ and FK2 overlap without either containing the other. FK′ needs density but only étaleness
  of h somewhere. FK2 needs a non-degenerate end but allows rational contact sets.

**What fails without (i).** If Λ has real rank < 2r, then H spans a proper real subspace S of
ℂ^r. The question becomes whether h(Γ̃_τ) meets the coset −2πiH, a translate of a lower-dimensional
set.
* Near an end, h(Γ̃_τ) ⊇ b + M + C_ρ. Here M := ΛV_ρ(iℝ^r) is a real r-dimensional subspace, and
  C_ρ := ΛV_ρ(ℝ^r_{≤−R−1}) is a simplicial cone in the complementary subspace ΛV_ρ(ℝ^r).
* Write −b = s₁ + m₁ with s₁ ∈ ΛV_ρ(ℝ^r) and m₁ ∈ M. Then this end meets iS iff the affine
  subspace s₁ + i(S ∩ M) meets C_ρ. That is a *sign condition* on the end data. At minimal real
  rank r it reduces to s₁ ∈ C_ρ.
* For r = 1 the line lemma combines two ends of opposite signs (Σ_P a_P = 0) with connectedness.
  For r ≥ 2 the analogous statement would be a "subspace lemma": h(Γ̃_τ) meets every translate of
  iS. It would have to come from the balancing of Trop(Γ_τ), presumably through a degree
  argument. It is open.
* *Update: the subspace lemma is not needed.* Theorem BG of `BOUNDARY_EAC.md` gives FK's
  hypothesis directly from Gallinaro's theorem, under (E) and additive freeness (F) of
  ker Λ × Γ_τ, whatever the real rank of Λ. Without (F), Proposition BR reduces the problem to a
  single coincidence condition.

### 2d. Real-rank-deficient Λ: the same problem as the real case of Theorem GK

Let ρ_ℝ := dim_ℝ Λ(ℝ^{k+r}), with r ≤ ρ_ℝ ≤ 2r. The lower bound holds as soon as some ΛV_ρ is
invertible. Put S := Λ(ℝ^{k+r}).
* H is co-compact in S, so −2πiH is co-compact in the real subspace iS.
* The real functionals vanishing on iS are z ↦ Im(bᵀz) with bᵀΛ = iβ for some real covector β.
  Let G be a real (2r − ρ_ℝ) × (k + r) matrix whose rows span these β.
* For such b, Im(bᵀh) = β·Log|γ| + Im(bᵀc′). So FK's condition h(γ̃) ∈ −2πiH splits in two:
  * (1) an **amoeba condition**, G·Log|γ| = c″ for a fixed c″ ∈ ℝ^{2r−ρ_ℝ};
  * (2) inside iS, hitting the co-compact coset −2πiH.

> **Corollary FK3.** Assume (b), let W be schön, and let ρ_e be a maximal cone of
> Trop(Γ_τ) with ΛV_{ρ_e} invertible.
> * **(a) Fully real case, ρ_ℝ = r.** Then Λ = DG with D := ΛV_{ρ_e} ∈ GL_r(ℂ) and G := D⁻¹Λ
>   real. Suppose Trop(Γ_τ) ∩ ker G = {0}, and Gℤ^{k+r} is dense in ℝ^r. Then some γ₀ ∈ Γ_τ has
>   h(γ̃₀) ∈ −2πiH. If moreover γ̃₀ is isolated in its h-fibre, X × W has infinitely many
>   exponential points.
> * **(b) Mixed case, r < ρ_ℝ ≤ 2r, with an end sign condition.** Suppose GV_{ρ_e} maps onto
>   ℝ^{2r−ρ_ℝ}, and its kernel meets the open negative orthant ℝ^r_{<0}. Then FK's hypothesis
>   holds, with h étale at the solution. For ρ_ℝ = 2r, G is empty and this is Corollary FK2.

*Proof.*
* **(a)** S ⊇ ΛV_{ρ_e}(ℝ^r) = D(ℝ^r), and both have real dimension r, so S = D(ℝ^r). Hence
  D⁻¹Λ maps ℝ^{k+r} into ℝ^r and is real.
  * Then D⁻¹h = G log γ + D⁻¹c′. By density, H = D(ℝ^r), so the condition becomes
    Re(D⁻¹h) = 0, that is, G·Log|γ| = −Re(D⁻¹c′).
  * Lemma H_e (`GENERAL_V.md` §5) applies to Γ_τ ⊆ (ℂ^×)^{k+r} with E = ker G. Its condition (i)
    is assumed. Its condition (ii) holds at ρ_e, because GV_{ρ_e} = D⁻¹ΛV_{ρ_e} is invertible.
    So the amoeba of Γ_τ meets every translate of ker G.
  * Isolatedness replaces étaleness in the Rouché step of Theorem FK, as in Corollary GK3.
* **(b)** Near the end ρ_e, h = ΛV_{ρ_e}w + b₀ + O(|e^w|) with w = a + ib, a ≤ −R.
  * Condition (1) becomes GV_{ρ_e}a = c‴ for a fixed c‴.
  * Since GV_{ρ_e} is onto, this affine slice is non-empty. Since its kernel meets ℝ^r_{<0},
    adding large multiples of a kernel vector in ℝ^r_{<0} moves solutions into {a ≤ −R}. The
    resulting set contains arbitrarily large balls of the slice.
  * As b ranges over ℝ^r, the values ΛV_{ρ_e}(a + ib) + b₀ fill a region of iS, of dimension
    (ρ_ℝ − r) + r = ρ_ℝ. It contains arbitrarily large balls of iS, because ΛV_{ρ_e} is
    injective.
  * Such a ball meets the co-compact coset −2πiH. By Rouché, as in FK2, h takes that value near
    the corresponding w, and is étale there. ∎

**The rational fully real case.** If G is rational, (a) becomes a coincidence condition: a
character map χ: Γ_τ → (ℂ^×)^r must hit a specific point. χ is dominant under (ii) (`GENERAL_V.md`
§5, step 1), so this fails only on a proper Zariski-closed set of values. This is the analogue of
Corollary K2.

**The residue of A4 is the open part of A6.** Combining FK, FK′, FK1, FK2 and FK3, a degenerate
contact fails to give exponential points only in one of these cases:
* **mixed real rank**, r < ρ_ℝ < 2r, without an end satisfying the sign condition of FK3(b);
* **fully real** Λ, where Lemma H_e's transversality condition (i) fails, or the isolatedness
  needed for Rouché fails;
* **rational coincidences**: a character map omits the required point;
* **no non-degenerate end**, or a non-isolated contact.

These are exactly the open items of `GENERAL_V.md` §5 for Theorem GK in the imaginary regime:
mixed subgroups, failures of (i), the isolatedness (b′), and rational coincidences. There the
variety is the limit fibre T₁(ξ₀). Here it is the boundary variety Γ_τ. So **degenerate contact
(A4) and the uniform Kronecker lemma (A6) are one problem**: Kronecker density on a variety with
mixed real and complex structure. Both should be attacked together.

*Update (`BOUNDARY_EAC.md`).* The common problem is exponential-algebraic closedness for
ker Λ × Γ, which Gallinaro proved (Selecta Math. 2023, Thm 8.8). Of the list above, only two items
remain:
* (E) fails on every component of Γ, so the boundary data are not rotund;
* rational coincidences: (F) fails and the coincidence value lies in an exceptional closed set
  (Proposition BR).

Mixed real rank, failures of Lemma H_e's condition (i), isolatedness and the absence of a
non-degenerate end are no longer obstacles to existence. Non-isolated contacts remain.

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
1. ~~**Rational contact sets**, where H ≠ ℂ^r at every contact. Then FK needs its coincidence
   condition h(γ̃₀) ∈ −2πiH.~~ *Settled by Corollary FK2 when Λ has real rank 2r and some end of
   Γ_τ is non-degenerate.* What remains is:
   * **real-rank-deficient Λ** (real rank < 2r). This is the true analogue of K2 and of the
     residual (B₀) of `KRONECKER.md`.
     * *On walls (r = 1) it is settled by Corollary FK1*, except for the rank-1 rational case
       λ ∈ ℂ·ℚ^{k+1}. There a character must take a given value, which fails for at most
       finitely many values.
     * For r ≥ 2 it needs the subspace lemma of §2c, which is open.
   * **no non-degenerate end**: ΛV_ρ is singular for every maximal cone ρ of Trop(Γ_τ).
2. **Faces of codimension r ≥ k.** There the contact set at τ has expected dimension k − r ≤ 0.
   Since it is a cone, such contacts occur only in special position, and Λ has real rank
   ≤ k + r ≤ 2r, so (i) can hold only for r = k. Example: X a curve (k = 1), where
   Mantova–Masser apply.
3. **Non-isolated contacts**, where LV_τ is rank-deficient, or ζ₀ is singular.
4. **h nowhere étale.**

*Update (`BOUNDARY_EAC.md`, Corollary FG).*
* Item 1 is settled when the row space of Λ contains no rational vector. Otherwise one
  coincidence condition is left (Proposition BR).
* Item 2 is settled whenever such a contact exists and satisfies (b).
* Item 4 is exactly the failure of rotundity of ker Λ × Γ_τ (Lemma 3 there).
* Item 3 is unchanged.

Non-products need the K-adic charts of `FIBRE_FAN.md` in place of the exponential family. That
case is not written out.

*Density.* For products, the exponential points of Theorem FK are Zariski dense in X × W whenever
Im ζ₀ has ℚ-linearly independent coordinates (`DENSITY_IRRATIONAL.md`, Theorem ZI).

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

### 5b. The co-compact case (`num/fk2_check.py`, output `num/fk2_check.out`)

This checks Corollary FK2 at a **rational** contact ray on a face of codimension r = 2, where FK′
does not apply.

**The example.**
* n = 6. W = {As = 1} with A a random complex 3 × 6 matrix: a linear space of dimension m = 3,
  so schön. X = three quadrics (k = 3).
* τ = ray(e₆), so r = 2. The boundary variety Γ_τ = {A′s′ = 1} ⊂ (ℂ^×)⁵ is a plane.

**The contact.**
* θ₀ = (1, −2, 1, 3, −1) ∈ ℤ⁵ and ω₀ = −1 + 2i are prescribed, and the quadrics are adjusted so
  that ζ₀ = (2πiθ₀, ω₀) ∈ C.
* The contact set is the rational ray through ζ₀. So H = Λℤ⁵ is a lattice in ℂ², not dense.
* Λθ₀ = 0 holds to 3·10⁻³⁶, and Λ has real rank 4 = 2r.

**The construction.**
* The end ρ = cone(e₁, e₁ + e₂) of Γ_τ has |det ΛV_ρ| ≈ 3·10⁷.
* The script picks κ* ∈ ℤ⁵ with w* := (ΛV_ρ)⁻¹(−2πiΛκ* − b) inside the end region, and solves
  h(w) = −2πiΛκ* there. Newton moves w* by only 8·10⁻¹⁰: the end approximation is very good.
* For each K it takes κ = Kθ₀ + κ*. Then Λκ = Λκ* exactly, by Euler.

**Result.**
* Newton on the full system of six equations converges for K = 20, …, 20480, with residuals
  ≤ 7·10⁻³⁰.
* |y − y_pred| decreases like 1/K, from 27.6 at K = 20 to 0.022 at K = 20480.
* Re y = (−29.87, −24.58, −1.11, 0.06, −0.84, −20461.5) at K = 20480. That is a point deep in
  the ρ-end of Γ_τ in coordinates 1–5, and decay along τ in coordinate 6. And y/K → ζ₀.
* In this example the achievable end points Re w* form a coarse lattice, which forces
  Re w* ≈ (−5.3, −24.6). So the next-order shift η is large (|η| ≈ 30), and the asymptotic
  regime starts only around K ≈ 10³. For smaller K, Newton converges to other exponential
  points.

## 6. Non-products: K-adic face charts (Theorem FK_V)

*Added with `CURVE_FIBRES.md`.* For a non-product V the boundary variety Γ_τ = W̄ ∩ {u = 0} is
replaced by the K-adic initial degeneration of the fibre along τ, as KGER (`FIBRE_FAN.md`) does
at maximal cones. Theorem FK then transfers in the way Theorem GK did (Theorem GKK).
`DENSITY_IRRATIONAL.md` §6 lists this ("non-product FK") as missing.

**Setting.**
* (CI): V = Z(Φ₁, …, Φ_m, G_{m+1}, …, G_n), with fibres of dimension m and fibre fan Σ
  (`FIBRE_FAN.md` §1), in the real-part regime C ∩ iℝⁿ = {0}.
* τ is a unimodular cone of dimension m − r of a fan structure on Σ, regular for G. Coordinates
  s = u^{V_τ}τ^{E_τ} as in §1.
* Write Ĝ_j(y, 0, τ) = Σ_{α∈A_j} c_{j,α}(y)τ^α for the initial forms along τ. For v′ ∈ ℝ^{k+r}
  let L_j^{(v′)}(ζ, t) be their K-adic initial forms (`FIBRE_FAN.md` §1), and
  Γ^{(v′)} := {t ∈ (ℂ^×)^{k+r} : L^{(v′)}(ζ₀, t) = 0}, the **K-adic boundary variety**.
* The contact ζ₀ = V_τω₀ + 2πiE_τθ₀ ∈ C with Re ω₀ < 0, condition (b) of §1, and the next-order
  data ℓ, Λ = ℓLE_τ, c′ = ℓc and H are as in §1. Assume c⁰_{j,α}(ζ₀) ≠ 0 for α ∈ A_j.

> **Theorem FK_V.** Let v′ ∈ ℝ^{k+r} with **Λv′ = 0**. Suppose there is t₀ ∈ Γ^{(v′)} at which
> Γ^{(v′)} is smooth of dimension r, cut out transversally by the L_j^{(v′)}, and such that
> h := Λ·log t + c′ has dh(t̃₀) invertible on T_{t₀}Γ^{(v′)} and h(t̃₀) ∈ −2πiH. Then V has
> infinitely many exponential points
>
>   y_K = V_τ(Kω₀ + ŵ_K) + E_τ(v′·log K + log t_K + 2πiκ_K),  t_K → t₀, |κ_K − Kθ₀| ≤ R,
>
> with ŵ_K = O(log K). In particular y_K = Kζ₀ + O(log K).

*Proof.* This is the proof of Theorem FK, with KGER's normalisation.
1. **Expansion.** Put η := V_τŵ + E_τ(v′·log K + log t + 2πiδ), so |η| = O(log K).
   * The X-rows give K^{−(d_j−1)}(Φ_j − x_j) = L_jη + c_j + O((log K)²/K).
   * Since |u| = |e^{Kω₀+ŵ}| ≤ e^{−cK}K^C, the u-dependent terms of the fibre equations are
     negligible. The τ-rows give
     K^{−M_j}Ĝ_j(y, 0, K^{v′}t) = L_j^{(v′)}(ζ₀, t) + O(K^{−η′} + log K/K),
     as in the proof of KGER.
2. **The limit system.** Split ℂ^m as range(LV_τ) ⊕ (a complement), as in FK.
   * The range component, including the range part of LE_τv′·log K, fixes ŵ uniquely, because
     LV_τ is injective. Hence ŵ = O(log K).
   * The ℓ-component is Λ(v′·log K + log t + 2πiδ) + c′ = h(t̃) + 2πiΛδ, because Λv′ = 0.
   * Together with L^{(v′)}(ζ₀, t) = 0, the Jacobian is block triangular with invertible blocks
     LV_τ and (∂_tL^{(v′)}, dh).
3. **Kronecker** as in step 3 of FK, using Λθ₀ = 0. **Rouché** as in step 4. ∎

> **Corollary FK_V(2) (dense case, any weight).** If Λ: ℝ^{k+r} → ℂ^r is onto and Λℤ^{k+r} is
> dense in ℂ^r (the case of Corollary FK′), the conclusion of Theorem FK_V holds for every
> v′ ∈ ℝ^{k+r}, without Λv′ = 0. Then κ_K lies near Kθ₀ + b·log K, where b ∈ ℝ^{k+r} is any
> solution of Λ(v′ + 2πib) = 0.

*Proof.* Write κ = Kθ₀ + b·log K + δ′. The ℓ-component of the X-equation becomes
Λ·log t + c′ + 2πiΛδ′, because Λ(v′ + 2πib) = 0. In the dense case, Λ(ℤ^{k+r} − s̃) is dense in
ℂ^r for every shift s̃, so step 3 of FK works along the shifted sequence Kθ₀ + b·log K. The
remaining steps are unchanged, since |η| = O(log K). ∎

> **Corollary FK_V-cell.** If Γ^{(v′)} contains an r-dimensional orbit of the subtorus T_U along
> which the L_j^{(v′)} are transversal, and Λ restricted to U ⊗ ℂ is invertible, then every
> κ ∈ ℤ^{k+r} with |κ − Kθ₀| ≤ R carries an exponential point. No Kronecker condition is
> needed.

*Proof.* As Corollary EK_e of `CURVE_FIBRES.md`: on the orbit, h takes every value in ℂ^r. ∎

> **Corollary FG_K [P, conditional on Gallinaro's Theorem 8.8].** If (E) holds for Λ on an
> r-dimensional component of Γ^{(v′)} (Λ∘dlog an isomorphism at a smooth point), and (F) holds
> for Λ, or more generally w* ∉ B of Proposition BR, then V has infinitely many exponential
> points.

*Proof.* Theorem BG of `BOUNDARY_EAC.md` supplies the point t₀ of Theorem FK_V. ∎

**Where v′ comes from.**
* For each ζ near ζ₀, the boundary fibre over y = Kζ (the u = 0 part) is an r-dimensional
  variety over the Puiseux field 𝕂 of `CURVE_FIBRES.md` §1. Its tropicalization T_τ(ζ₀) ⊆ ℝ^{k+r}
  is an r-dimensional balanced complex, and its initial degenerations are the Γ^{(v′)}.
* If Λ = MG with G real of rank r, Lemma X_e of `CURVE_FIBRES.md` (with n replaced by k + r and
  e by r) gives v′ ∈ ker G ∩ T_τ(ζ₀) under its recession conditions. At a transverse cell,
  Corollary FK_V-cell applies.
* For products, T_τ is the fan Trop(Γ_τ), v′ = 0 is always available, and Theorem FK_V is
  Theorem FK.

**Status.** [P]. The proof combines the proofs of FK and KGER, both checked numerically
(`fk_check.py`, `kger_check.py`), with the K-adic weight condition Λv′ = 0 of Theorem GKK. It
has no numerical check of its own. It supplies existence at non-product face contacts, which
`DENSITY_IRRATIONAL.md` §6 lists as missing. Density there is Theorem ZI_FK below.

**Density at non-product face charts.** Theorem ZI (`DENSITY_IRRATIONAL.md` §3) treats face
contacts of products, and Theorem ZI_K (§5b there) treats the K-adic charts of non-products at
maximal cones. Their proofs combine.

> **Theorem ZI_FK (density at FK_V points) [P].** In the setting of Theorem FK_V, let Γ be an
> r-dimensional component of Γ^{(v′)}. Assume that at generic points of Γ, the L_j^{(v′)} cut Γ out
> transversally and dh is invertible on TΓ. Assume that the accumulation set
> Σ := {(η, t) ∈ A × Γ : |e^{b(η)}t^{−1}| = 1} is non-empty. This holds under the hypotheses of
> Theorem FK_V, or of Corollary FG_K. Then the exponential points of V are Zariski dense in V if
> either (I) holds (Im ζ₀ has ℚ-linearly independent coordinates), or (ZR) holds for the limit
> problem A × in_τ(Γ) (`DENSITY_IRRATIONAL.md` §5).

*Proof.* This is the FK case of Theorem ZI, with four changes taken from Theorem ZI_K.
* **Normalisation.** Since Λv′ = 0, LE_τv′ lies in the range of LV_τ. So there is
  w₀ := E_τv′ − V_τ(LV_τ)⁺LE_τv′ with Lw₀ = 0, where (LV_τ)⁺ inverts LV_τ on its range. Write
  y = ζ₀/ε + log(1/ε)·w₀ + η̃. The scaled X-equations are then Lη̃ + c + O(ε log²(1/ε)) = 0, as
  in step 1 of Theorem ZI_K.
* **The fibre near the stratum.** Write s = u^{V_τ}τ^{E_τ} with τ = ε^{−v′}t. The u-terms are
  exponentially small, and the normalised boundary equations are
  L^{(v′)}(ζ₀, t) + O(ε^{η′} + ε log(1/ε)), as in step 1 of Theorem FK_V. By transversality,
  near a generic point of Γ the fibre is a graph t = T(ε, η̃, u, γ) over (u, γ), with γ ∈ Γ and
  T → γ. T has a convergent expansion in powers ε^ρ(log ε)^b, as in Theorem ZI_KK.
* **The exponential condition.** As in step 2 of Theorem ZI, the u-part is solved by a normalised
  ũ = e^{a(η̃)}. The rest reads Ψ_ε(η̃, γ) := e^{b(η̃)}T(…)^{−1} = e^{−2πiθ_E/ε}.
  * Ψ_ε → Ψ₀ := e^{b(η)}γ^{−1} in C¹.
  * Ψ₀ is a local biholomorphism on A × Γ° because dh is invertible on TΓ (Proposition C1 of
    `BOUNDARY_EAC.md`). So Σ is maximal totally real.
  * The twist (e^{−2πiθ_E/ε}, φ(ε)), with φ(ε) := e^{i Im α₀/ε} the fast phases, is dense in the
    compact torus by (I). Under (ZR) it is dense in the subtorus K of Theorem ZR.
* **Expansion and phases.** F = Σ_j F̂_j(y, γ)u^j on V near the stratum.
  * Along the normalisation, ε^D F̂_j has an expansion Σ ε^ρ(log ε)^b f_{j,ρ,b}(η̃, γ).
  * The leading u-exponents form the face J₀ of Theorem ZI, step 3. The factors ε^{−j·a_w} carry
    the slow phases of Theorem ZI_K, step 4.
  * The induction of Theorem ZI, step 4, runs with the pairs (ρ, b) ordered as in Theorem ZI_K.
    At each stage the coefficient is a Laurent polynomial in the fast phases times slow phases,
    and it vanishes on the closure of the joint phase. So each f_{j,ρ,b} vanishes on Σ, hence
    near the chart by total reality. Under (ZR), Theorem ZR's algebraicity step replaces total
    reality. ∎

* For products, v′ = 0 and Γ is a component of Γ_τ. Theorem ZI_FK is then the FK case of Theorem
  ZI.
* **Status.** [P]. It is a transcription of Theorems ZI and ZI_K, and it has no numerical check of
  its own.
