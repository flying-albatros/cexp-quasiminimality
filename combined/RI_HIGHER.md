# Conjecture RI when dim π₁(V) ≥ 3

This note continues `RI_DIM2.md`, which proved weak RI for k = dim π₁ = 2, for every fan. For
k ≥ 3 the linking argument of that note breaks down, and §5 explains why this is unavoidable.
This note gives a different, **potential-theoretic** argument that works for every k when W is a
complete intersection.

**Summary.**
* **Theorem MA (proved, every k).** Let C ⊆ ℂⁿ be a complex algebraic cone of pure dimension k
  with C ∩ iℝⁿ = {0}. Let Σ be the stable intersection of k tropical hypersurfaces with
  full-dimensional Newton polytopes Δ₁, …, Δ_k. Then Re(C) ∩ Σ ≠ {0}.
  * Σ = Trop(W) for every generic complete intersection W = {f₁ = … = f_k = 0} with these
    Newton polytopes.
  * There is no hypothesis on degree or parity, and it covers both the top case n = 2k and the
    sub-top case k < n/2.
* **Mechanism.** Each h_{Δ_j}∘Re is a continuous plurisubharmonic function that is an
  exhaustion on C. A Lelong–Jensen argument (Lemma J) shows that the mixed Monge–Ampère
  measure [C] ∧ dd^c u₁ ∧ … ∧ dd^c u_k cannot vanish. Its support lies over Σ.
* **Strong contact comes almost free.** Near maximal cones, the measure is a pull-back by the
  projection π_σ, so it automatically lives where T_ζC ∩ span_ℂ σ = 0. It can only concentrate
  over lower faces in an explicit degenerate situation: π_τ(C) is a complexified real subspace.
  Outside that, Theorem R(ii) applies.
* **Consequence for EAC.** Take products X × W with X complex of any dimension k ≤ n/2 and W a
  generic complete intersection with full-dimensional Newton polytopes. The finiteness
  obstruction of Lemma O never applies, and with non-degenerate contact there are infinitely
  many exponential points.
* **Also (§4).** Weak RI holds for every Σ when C contains a complex linear subspace of dimension
  ≥ k/2. For dimension exactly k/2 this needs ℙ(C) smooth (hard Lefschetz).
* **Open.** k ≥ 3 with W **not** a complete intersection, and the degenerate contact cases.
  *Update:* `RI_NONCI.md` extends Theorem MA to W₂ ∩ (generic hypersurfaces) with W₂ of
  codimension 2, and to degenerate Newton polytopes.

All proofs here are written out on paper only and are not machine-checked. There are no new
numerics this round.

---

## 1. Lemma J: exhaustions cannot be Monge–Ampère-flat

Notation: ω := dd^c|ζ|², and products of currents with continuous psh functions are in the
Bedford–Taylor sense.

> **Lemma J.** Let T be a positive closed current on ℂⁿ of bidimension (p,p), p ≥ 1, supported in
> a closed set Y. Let φ be a continuous psh function on ℂⁿ such that Y ∩ {φ < r} is compact for
> every r. If dd^c φ ∧ T = 0, then T = 0.

*Proof.*
* **Reduction to p = 1.** Replace T by T ∧ ω^{p−1}, which is positive closed of bidimension
  (1,1) and still satisfies dd^c φ ∧ (T ∧ ω^{p−1}) = 0. Since T ∧ ω^p is the trace measure of T,
  showing T ∧ ω^{p−1} = 0 gives T = 0.
* **Step 1: dd^c φ_r ∧ T = 0, where φ_r := max(φ, r).** Fix R > r. Take χ ∈ C_c^∞ with
  0 ≤ χ ≤ 1 and χ = 1 near Y ∩ {φ ≤ R+1}. Then φ_r = φ on supp dχ ∩ Y. Integrating by parts,
  ∫χ dd^c φ_r ∧ T = ∫φ_r dd^c χ ∧ T = ∫φ dd^c χ ∧ T = ∫χ dd^c φ ∧ T = 0.
  Positivity gives dd^c φ_r ∧ T = 0 on {φ < R}, for every R.
* **Step 2.** The function g := φ_r − φ = max(r − φ, 0) is continuous, ≥ 0, a difference of
  continuous psh functions, and compactly supported on Y.
  * Since dd^c g ∧ T = 0 by Step 1, ∫ g ω ∧ T = ∫|ζ|² dd^c g ∧ T = 0.
  * So ω ∧ T = 0 on {φ < r}, for every r. Hence T = 0. ∎

> **Corollary J.** Let C ⊆ ℂⁿ be a pure k-dimensional analytic set, and let u₁, …, u_k be
> continuous psh functions on ℂⁿ that are exhaustions on C. Then
> μ := [C] ∧ dd^c u₁ ∧ … ∧ dd^c u_k is a non-zero positive measure. It does not charge
> pluripolar sets, in particular points.

*Proof.* Apply Lemma J k times to T_j := [C] ∧ dd^c u_k ∧ … ∧ dd^c u_{k−j+1}. Bedford–Taylor
measures of locally bounded psh functions do not charge pluripolar sets. ∎

## 2. Theorem MA

Notation for the tropical side:
* Δ₁, …, Δ_k ⊆ ℝⁿ are full-dimensional polytopes, and N is the normal fan of Δ₁ + … + Δ_k.
* For x ∈ ℝⁿ, F_j(x) is the face of Δ_j on which ⟨·, x⟩ is maximal, and
  V_J(x) := Σ_{j∈J} span(F_j(x) − F_j(x)).
* The stable intersection Σ := Trop(Δ₁) ·_st ⋯ ·_st Trop(Δ_k) is a balanced (n−k)-fan.
  * Its weight on a codimension-k cone is the mixed volume MV(F₁, …, F_k) of the dual faces.
  * Its support is {x : dim V_J(x) ≥ |J| for all J} (positivity criterion for mixed volumes).
* It equals Trop(W) for W = {f₁ = … = f_k = 0} with supp f_j = Δ_j ∩ ℤⁿ and generic
  coefficients (Maclagan–Sturmfels, Thm 3.6.10).

> **Theorem MA.** Let C ⊆ ℂⁿ be a complex algebraic cone of pure dimension k with
> C ∩ iℝⁿ = {0}, and let Σ be as above. Then Re(C) ∩ Σ ≠ {0}.

*Proof.*
* **Exhaustions.** Pick a_j ∈ int Δ_j and put u_j := h_{Δ_j − a_j}∘Re = h_{Δ_j}∘Re − Re⟨a_j, ·⟩.
  * Each u_j is continuous and psh on ℂⁿ: it is a max of real parts of linear holomorphic
    functions.
  * h_{Δ_j − a_j}(x) ≥ c|x| because 0 is interior. Also |Re ζ| ≥ c′|ζ| on C because
    C ∩ iℝⁿ = {0}. So u_j is an exhaustion on C.
* **Non-vanishing.** By Corollary J, μ := [C] ∧ ⋀_j dd^c u_j ≠ 0, and μ({0}) = 0.
* **Support (claim): supp μ ⊆ Re⁻¹(Σ).** Let ζ₀ ∈ C with x := Re ζ₀ ∉ Σ. Then there is a set J of
  indices with d := dim V_J(x) < |J|.
  * Near x, h_{Δ_j}(x + y) = h_{Δ_j}(x) + h_{F_j(x)}(y). Since x ⊥ V_{{j}}(x), near ζ₀ each u_j
    is a pluriharmonic function plus v_j∘Φ.
  * Here Φ: ℂⁿ → V_J(x)_ℂ ≅ ℂ^d is the complexified orthogonal projection, and the v_j are
    continuous psh functions on ℂ^d.
  * So, near ζ₀, ⋀_{j∈J} dd^c u_j|_C = (Φ|_C)^*(⋀_{j∈J} dd^c v_j) = 0, since |J| > d. This
    holds for smooth v_j, then by Bedford–Taylor continuity.
  * By commutativity of Bedford–Taylor products, μ = 0 near ζ₀.
* **Conclusion.** μ is a non-zero measure on C ∖ {0} supported in Re⁻¹(Σ). ∎

**Remarks.**
* For k = 2 this reproves `RI_DIM2.md` Theorem A in the complete-intersection case, by a
  completely different method.
* Pure powers (all Δ_j equal) already give something new for k ≥ 3: Re(C) meets the
  codimension-k skeleton of the normal fan of any full-dimensional polytope.
* The argument nowhere uses k ≤ n/2, only C ∩ iℝⁿ = {0}.
  * *Correction (later round).* An earlier version added "which forces k ≤ n/2 anyway". That is
    true only for **linear** C. The quadric cone {z₁² + ⋯ + z_n² = 0} has dimension n − 1 and no
    real points.
  * So Theorem MA also covers the real-part regime with k > n/2. The other RI results, including
    `GOOD_FANS.md` Corollary W, are stated only for k ≤ n/2 (`ROADMAP.md` §4.5).

## 3. Strong contact

* **Near maximal cones.** Take ζ₀ with Re ζ₀ in relint σ, for σ a maximal cone of Σ. Near ζ₀:
  * the function u_j depends, modulo pluriharmonic terms, on π_σ(ζ) ∈ ℂⁿ/span_ℂ σ ≅ ℂ^k;
  * the measure there is MV(F)·(π_σ|_C)^*(λ), where λ is Lebesgue measure on iℝ^k.

  So μ lives on the points where π_σ|_C has rank k, that is, smooth points with
  T_ζC ∩ span_ℂ σ = {0}. **If μ charges Re⁻¹(relint σ), the hypothesis of Theorem R(ii) holds
  at some point, with no further assumption.** This is the analogue of `RI_DIM2.md` Lemma S, but
  automatic here.
* **Near lower faces.** μ can charge C ∩ Re⁻¹(τ), for a face τ of codimension c > k, only if
  that set is non-pluripolar.
  * The set is (π_τ|_C)⁻¹(iℝ^c). It is non-pluripolar only if π_τ(C) contains a totally real
    k-dimensional piece of iℝ^c, i.e. is locally a complexified real subspace.
  * This does happen, for example when C lies in (π_τ⁻¹V)_ℂ with π_τ(C) = V_ℂ. Then
    [V_ℂ] ∧ T_{Σ_τ} = (V · Σ_τ)·Lebesgue(iV) sits over the origin.
  * It is a closed condition of positive codimension on C.

> **Corollary MA.** Let n ≥ 2k, let X ⊆ ℂⁿ be a complete intersection as in Theorem R with
> C_X ∩ iℝⁿ = {0}, and let W be a generic complete intersection with full-dimensional Newton
> polytopes Δ₁, …, Δ_k. Generic complete intersections are schön.
> * Re(C_X) ∩ Trop(W) ≠ {0}, so Lemma O never applies.
> * Unless every π_τ(C_X), for faces τ of codimension > k, meets iℝ^c in a totally real
>   k-dimensional piece, X × W has infinitely many exponential points for every value of X's
>   constant terms (Theorem R(ii)).

Theorem R(ii) rests on Theorem E_m of the earlier rounds, which is also paper-level.

## 4. Cones containing linear subspaces

> **Proposition L.** Let C be as in Theorem MA, and Σ any balanced (n−k)-fan.
> * (a) If C contains a complex linear subspace Λ with dim Λ > k/2, then Re(C) ∩ Σ ≠ {0}.
> * (b) The same holds if dim Λ = k/2 and ℙ(C) is smooth.

*Proof.*
* **(a).** Re(Λ) is a real subspace of dimension > k = codim Σ. A balanced fan meets every
  subspace of dimension > its codimension (`RI_DIM2.md` §3, remark).
* **(b), setup.** Suppose Re(C) ∩ Σ = {0}. Let λ_Q := lk(·, c_Q), with Q := Re(Λ) and c_Q the
  oriented cycle of `RI_DIM2.md` Lemma B, now with a k-plane Q.
* **The pulled-back class vanishes on transfer classes.** In the Gysin sequence of
  π: S(C) → Z := ℙ(C), π_*F̂^*λ_Q ∈ H^{k−2}(Z; ℝ) is killed by ∪h.
  * Hard Lefschetz, ∪h: H^{k−2} ≅ H^k with dim Z = k − 1, gives π_*F̂^*λ_Q = 0.
  * So F̂^*λ_Q = π^*α for some α.
  * Hence F̂^*λ_Q vanishes on every class π^!b, the circle bundle over a (k−2)-cycle b.
* **Contradiction.** For b = [ℙ(Λ)], we have π^!b = [S(Λ)], which maps homeomorphically to
  S(Q). Its linking number is deg_Q(Σ) > 0 after a real linear perturbation (`RI_DIM2.md`
  Lemma L). ∎

For k = 2, Λ is any line, and (b) is Theorem A when ℙ(C) is smooth. For k ≥ 3, generic
complete intersections of degree ≥ 3 contain no such Λ.

## 5. Why topology alone cannot do k odd

Let Z = ℙ(C) be a smooth complete intersection and k odd.
* **No transfer classes.** By Lefschetz, H_{k−2}(Z; ℚ) = 0. So the transfer classes π^!b are
  rationally zero.
* **Linking is unconstrained.** Every linking functional F̂^*λ_Q is of the form π^*α, for some
  α in the middle cohomology H^{k−1}(Z). Topology puts no constraint on α.
* **So no linking contradiction is possible.** It would need a (k−1)-cycle on which F̂^*λ_Q is
  computable and non-zero, but every cycle with computable value is rationally a boundary.
  * For k = 3, H_2(S(C); ℤ) is torsion-free and isomorphic to the primitive part of H_2(Z).

This is why `RI_DIM2.md`'s method stops at k = 2 (and at Proposition L). A proof for general W
must use potential theory or geometry, as Theorem MA does.

The obstacle to extending Theorem MA itself is that a general tropical cycle of codimension
k ≥ 2 is not the stable intersection of tropical hypersurfaces with positive coefficients. Its
class is a polynomial in divisors only with signs, so Corollary J has nothing to act on. Some
non-complete-intersection fans are still covered, namely any Σ whose support contains the
support of a complete-intersection fan.

## 6. Next steps

1. **Non-complete-intersection W for k ≥ 3.** Partly done in `RI_NONCI.md`.
   * Find a positive closed current S with supp S ⊆ Re⁻¹(Σ) that can be built by Lemma J-type
     steps.
   * Alternatively, use a degeneration of W to a complete intersection that keeps
     Trop W ⊇ supp(complete-intersection fan).
2. **Count exponential points directly.** For W = {f_j = 0}, the exponential points of X × W
   are the zeros on X of f_j∘exp. Their counting current is [X] ∧ ⋀ dd^c log|f_j∘exp|, while
   log|f_j∘exp| ≈ h_{Δ_j}∘Re. A comparison of Monge–Ampère masses at infinity would give
   #(exponential points in B_R) ≍ R^k·μ(B₁) and bypass Theorem E_m. The difficulty is that the
   difference is not bounded near the zero set.
3. **Degenerate contact.** This is the case where π_τ(C) is a complexified real subspace, and
   its analogue in `RI_DIM2.md` §4.
