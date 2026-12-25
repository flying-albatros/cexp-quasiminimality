# Boundary Kronecker problems are exponential closedness for "linear × algebraic"

**Status.**
* **[P], conditional on one published theorem.** Theorem BG, Proposition BR and Corollaries FG
  and GG are proved here. They rest on Gallinaro's Theorem 8.8 (*Exponential sums equations and
  tropical geometry*, Selecta Math. 29 (2023), paper 49; arXiv:2203.13767v2). Its statement, and
  the statements of his Proposition 3.8 and Lemma 3.9, were checked against the arXiv text. Every
  other step is proved below. Nothing here is machine-checked.
* **What it changes.** Theorem FK (degenerate contact, A4) and Theorem GK (real directions at
  infinity, A6) both end in the same question: does h = Λ·log γ + c′ meet −2πi·closure(Λℤ^N) at an
  étale point of a variety Γ? That question is literally exponential-algebraic closedness for the
  product of a linear space and a variety, the case Gallinaro proved. The answer is yes as soon as
  * h is étale at one point (condition (E), which is the same as rotundity), and
  * the row space of Λ contains no rational vector (condition (F), additive freeness),
  and a rational row space costs exactly one coincidence condition (Proposition BR).
* **What is no longer needed for existence:** the "subspace lemma" (`FACE_KRONECKER.md` §2c), the sign
  condition of FK3(b), Lemma H_e's transversality condition (i), the isolatedness (b′) of GK3,
  a non-degenerate end, and every condition on the real rank of Λ.
* **What it does not give:** Zariski density in V of the resulting exponential points (A8), the
  non-product version of FK (K-adic charts), chart completeness (A7). See §6.3 for the residue.

## 1. The boundary Kronecker problem

**Data.** Γ ⊆ (ℂ^×)^N irreducible of dimension r, a matrix Λ ∈ ℂ^{r×N}, and c′ ∈ ℂ^r.
* The **log-cover** is Γ̃ := {(γ, z) ∈ Γ × ℂ^N : e^z = γ}. Put h(γ, z) := Λz + c′.
* ℤ^N acts on Γ̃ by z ↦ z + 2πip, and then h ↦ h + 2πiΛp. So h(γ̃) ∈ −2πiΛℤ^N for one lift of γ
  iff h = 0 for another lift.
* FK and GK write h = Λ·log γ + c′ on a universal cover. A point of Γ̃ is such a point together
  with a choice of branch, and their Kronecker steps absorb the branch into the lattice point.

**Conditions.**
* **(E)** At some smooth point γ ∈ Γ, the map Λ∘dlog: T_γΓ → ℂ^r is an isomorphism. Here
  dlog(v) = v/γ coordinatewise.
  * Where it fails is a Zariski-closed subset of Γ. So (E) at one point gives (E) on a dense
    Zariski-open Γ° ⊆ Γ_reg, and h is étale exactly above Γ°.
  * (E) forces rank Λ = r.
* **(F)** The ℂ-row space of Λ contains no non-zero vector of ℚ^N.

**Problem BKP(Z).** Given a proper Zariski-closed Z ⊊ Γ, find (γ, z) ∈ Γ̃ with γ ∉ Z and
Λz + c′ = 0.

**Where it occurs.**

| Source | Γ | N, r | Λ | c′ |
|---|---|---|---|---|
| Theorem FK (`FACE_KRONECKER.md` §1–2) | a component of the boundary variety Γ_τ = W̄ ∩ O_τ | k + r, codim τ | ℓLE_τ | ℓc |
| Theorem GK (`GENERAL_V.md` §1–2) | a component of the limit fibre T₁(ξ₀) | n, e | L = (∇Φ_{k,top}(ξ₀))_k | c |
| Theorem K (`KRONECKER.md` §2) | the curve W | n, 1 | ℓ = ∇Φ_d(ξ₀) | c = Φ_{d−1}(ξ₀) |

* FK and GK need a point γ̃₀ with h(γ̃₀) ∈ −2πiH, where H := closure(Λℤ^N), at which h is étale
  and their condition (a) holds.
* A solution of BKP(Z), with Z ⊇ Γ ∖ Γ° and Z containing the locus where (a) fails, is such a
  point, with g* ∈ Λℤ^N ⊆ H.

## 2. Gallinaro's theorem

Gallinaro's varieties are irreducible (his §3). For V ⊆ ℂ^N × (ℂ^×)^N (his Def. 3.1, 3.5):
* V is **additively free** if π₁(V) is not contained in a translate of a proper ℚ-linear subspace
  of ℂ^N.
* V is **rotund** if dim π_Q(V) ≥ N − dim Q for every ℚ-linear subspace Q ≤ ℂ^N. Here
  π_Q: ℂ^N × (ℂ^×)^N → ℂ^N/Q × (ℂ^×)^N/exp(Q) is the quotient map.
* The **δ-map** of V is δ(v₁, v₂) := v₂/exp(v₁). Exponential points are the points with δ = 1.

> **Theorem 8.8 (Gallinaro).** Let L × W be an additively free rotund variety, L a linear space.
> Then exp(L) ∩ W ≠ ∅.

**Multiplicative freeness is not assumed.** Kirby's survey (arXiv:2306.05811, §5) and
Aslanyan–Gallinaro (arXiv:2409.12860, Thm 3.6) state it with "free"; the paper itself needs
only additive freeness.

**Two auxiliary facts from the same paper.**
* *Proposition 3.8.* If the δ-map of L × W is open at one point, then L × W is rotund.
* *Lemma 3.9 (Rabinowitsch trick).* One may pass to (L × ℂ) × {(w, F(w))} so as to land where δ
  is open. Lemma 4 below uses the same trick to avoid an arbitrary closed set.

**How it is proved** (for orientation).
* If L is defined over ℝ, the proof uses Khovanskii's theorem and amoebas (his Thm 6.16).
* Otherwise it uses Kazarnovskii's results and tropical compactifications. It finds approximate
  solutions on an initial variety W_τ and lifts them to W (his Lemma 8.6, Prop. 8.7), by
  induction on dim W.
* Lemma 8.6 is an end–Rouché argument on an initial variety, the same mechanism as Theorem FK.

## 3. The dictionary

Assume rank Λ = r. Fix z_c ∈ ℂ^N with Λz_c = −c′, and put
* L₀ := ker_ℂ Λ, a linear space of dimension N − r;
* Γ_c := e^{−z_c}·Γ, a translate of Γ;
* V_Γ := L₀ × Γ_c ⊆ ℂ^N × (ℂ^×)^N, of dimension N.

> **Lemma 1 (dictionary).** The map (γ, z) ↦ (z − z_c, e^{−z_c}γ) is a bijection from the
> solutions of h = 0 on Γ̃ onto the exponential points of V_Γ.

*Proof.* Λz + c′ = 0 iff Λ(z − z_c) = 0. And e^{z − z_c} = e^{−z_c}γ lies in Γ_c iff γ ∈ Γ. ∎

> **Lemma 2 (additive freeness).** V_Γ is additively free iff (F) holds.

*Proof.* π₁(V_Γ) = L₀ contains 0. So it lies in a translate of a proper rational subspace Q iff
L₀ ⊆ Q. That happens iff some q ∈ ℚ^N ∖ {0} vanishes on L₀ = ker Λ, that is, iff q lies in the
row space of Λ. ∎

Multiplicative freeness of V_Γ would say that Γ lies in no coset of a proper subtorus. It is not
needed.

> **Lemma 3 (rotundity).**
> (i) V_Γ is rotund iff rank_ℂ(Λ|_Q) + dim(Γ·T_Q/T_Q) ≥ r for every rational subspace Q ≤ ℂ^N,
>     where T_Q := exp(Q).
> (ii) (E) implies that V_Γ is rotund.
> (iii) Conversely, if V_Γ is rotund then (E) holds.

*Proof.*
* **(i)** Put q := dim Q and δ_Q := dim(Γ·T_Q/T_Q). Then
  dim π_Q(V_Γ) = dim((L₀ + Q)/Q) + δ_Q = (N − r) − dim(L₀ ∩ Q) + δ_Q. Also L₀ ∩ Q = ker(Λ|_Q)
  has dimension q − rank(Λ|_Q). So dim π_Q(V_Γ) ≥ N − q iff rank(Λ|_Q) + δ_Q ≥ r.
* **(ii)** Let f := r − δ_Q, the generic dimension of the fibres of Γ → (ℂ^×)^N/T_Q.
  * Pick γ ∈ Γ° at which this fibre is smooth of dimension f. Both conditions hold on dense
    open subsets of Γ, so such γ exists.
  * The fibre lies in the coset γT_Q, so dlog of its tangent space is an f-dimensional subspace
    of dlog(T_γΓ) ∩ Q.
  * Λ is injective on dlog(T_γΓ) by (E), so rank(Λ|_Q) ≥ f. That is (i).
  * Equivalently, by (E) the δ-map of V_Γ is a submersion at (0, e^{−z_c}γ), because
    dlog(T_γΓ) + L₀ = ℂ^N. Hence δ is open there, and Gallinaro's Proposition 3.8 applies.
* **(iii)** By Kirby's Proposition 6.2 (*Blurred complex exponentiation*, Selecta Math. 25
  (2019); Gallinaro's Fact 3.6), δ is open on a dense open subset of V_Γ. An open holomorphic map
  between complex manifolds of the same dimension cannot have identically vanishing Jacobian
  determinant: otherwise its image would have measure zero. So δ is a submersion somewhere, and
  that is (E). ∎

Only (ii) is used below. Part (iii) shows that (E) is not an extra hypothesis: it *is* the
rotundity of the boundary data.

> **Lemma 4 (avoiding a closed set).** Let L × W ⊆ ℂ^N × (ℂ^×)^N, with L linear and W
> irreducible, be additively free. Suppose δ is open at every point of L × W° for some dense open
> W° ⊆ W. Then for every proper Zariski-closed Z ⊊ W, exp(L) ∩ (W ∖ Z) ≠ ∅.

*Proof.* This is Gallinaro's Lemma 3.9 with a different function.
* Choose a Laurent polynomial F that vanishes on Z but not on W. Put L′ := L × ℂ and
  W′ := {(w, F(w)) : w ∈ W, F(w) ≠ 0} ⊆ (ℂ^×)^{N+1}. Then W′ is closed and irreducible.
* **L′ × W′ is additively free.** A rational covector (q, q_{N+1}) vanishing on L × ℂ has
  q_{N+1} = 0, and then q vanishes on L, so q = 0.
* **L′ × W′ is rotund.**
  * Take w₀ ∈ W° with F(w₀) ≠ 0; it exists because W° is dense and F ≢ 0 on W. Its δ-map is
    δ′(l, t, w, F(w)) = (δ(l, w), F(w)e^{−t}).
  * It is open at (l₀, t₀, w₀, F(w₀)). Values near δ(l₀, w₀) are taken at points (l, w) near
    (l₀, w₀), since δ is open there. Then F(w) ≈ F(w₀) ≠ 0, so every value near F(w₀)e^{−t₀} is
    F(w)e^{−t} for some t near t₀.
  * By Proposition 3.8, L′ × W′ is rotund.
* Theorem 8.8 gives (l, t) ∈ L′ with (e^l, e^t) ∈ W′. So e^l ∈ W and F(e^l) = e^t ≠ 0, hence
  e^l ∉ Z. ∎

## 4. The theorem

> **Theorem BG.** Assume (E) and (F). Then for every proper Zariski-closed Z ⊊ Γ, the problem
> BKP(Z) has a solution: there are γ ∈ Γ ∖ Z and z ∈ ℂ^N with e^z = γ and Λz + c′ = 0.
> In particular h(γ̃) = 0 ∈ −2πiH at points γ̃ over Γ° ∖ Z, where h is étale.

*Proof.*
* By (E), rank Λ = r, so Lemma 1 applies.
* V_Γ = L₀ × Γ_c is additively free by Lemma 2.
* Put W° := e^{−z_c}Γ°. At every point of L₀ × W° the δ-map is a submersion, because
  dlog(T_γΓ) + L₀ = ℂ^N. Hence δ is open there.
* Lemma 4, applied to Z ∪ (Γ ∖ Γ°) translated by e^{−z_c}, gives an exponential point (u, e^u)
  of V_Γ with e^{z_c + u} ∉ Z ∪ (Γ ∖ Γ°).
* By Lemma 1, z := z_c + u solves BKP(Z), at a point of Γ°. ∎

**Remarks.**
* No condition on the real rank of Λ, on density of Λℤ^N, on transversality at infinity or on the
  sign of end data enters. Neither do multiplicative freeness or a non-degenerate end.
* (E) is necessary for étale solutions, and by Lemma 3 it is the rotundity of V_Γ.
* (F) cannot be dropped: see §5. When it fails, solutions exist iff a coincidence condition
  holds.
* The proof rests on Gallinaro's theorem, so it is not constructive. The end constructions FK′,
  FK1–FK3, GK2 and GK3 keep their value: they locate solutions near ends of Γ, and the numerics
  use them.

## 5. Rational row spaces: one coincidence condition

**Set-up.**
* Let M := (row space of Λ) ∩ ℚ^N, a ℚ-space of dimension s ≤ r. Then s = 0 is (F).
* Choose a ℤ-basis q₁, …, q_s of the saturated lattice M ∩ ℤ^N, and let Q_M ∈ ℤ^{s×N} have
  rows q_i.
* Change basis in the target: A ∈ GL_r(ℂ) with AΛ = [Q_M; Λ″] and Ac′ = [c′_M; c″]. This
  replaces h by Ah and does not change the equation h = 0.
* The **character map** is χ: (ℂ^×)^N → (ℂ^×)^s, γ ↦ (γ^{q₁}, …, γ^{q_s}).
  * Q_M: ℤ^N → ℤ^s is onto, because the lattice is saturated.
  * So ker χ is the connected subtorus T′ := exp(Q′), where Q′ := ker_ℂ Q_M has dimension N − s.
* The **coincidence value** is w* := e^{−c′_M} ∈ (ℂ^×)^s.

> **Proposition BR.** Assume (E).
> * (a) χ|_Γ is dominant.
> * (b) Every solution (γ, z) of h = 0 has χ(γ) = w*.
> * (c) There is a proper Zariski-closed B ⊊ (ℂ^×)^s, depending on Γ, Λ and Z but **not on c′**,
>   such that BKP(Z) has a solution whenever w* ∉ B, and that solution lies over Γ°.
> * (d) The problem on the fibre χ^{−1}(w*) is automatically additively free, so no further
>   rational relations appear.

*Proof.*
* **(a)** V_Γ is rotund (Lemma 3(ii)). Apply this at Q = Q′.
  * Each q_i lies in the row space of Λ, so it vanishes on L₀. Hence L₀ ⊆ Q′ and π_{Q′}(L₀) = 0.
  * So the closure of χ(Γ) has dimension dim π_{Q′}(V_Γ) ≥ N − dim Q′ = s.
* **(b)** Q_M z = −c′_M gives χ(e^z) = e^{Q_M z} = w*.
* **(c)** Fix z₁ with Q_M z₁ = −c′_M. Then χ^{−1}(w*) = e^{z₁}T′.
  * *Reduction.* Let γ ∈ Γ with χ(γ) = w*. The z with e^z = γ and Q_M z = −c′_M are exactly
    z = z₁ + u with u ∈ Q′ and e^u = e^{−z₁}γ. Such a z solves h = 0 iff
    Λ‴u = −c‴, where Λ‴ := Λ″|_{Q′}: Q′ → ℂ^{r−s} and c‴ := c″ + Λ″z₁.
  * So, after a ℤ-basis of Q′ ∩ ℤ^N identifies T′ ≅ (ℂ^×)^{N−s}, this is a boundary Kronecker
    problem in T′. Its varieties are the closures F of the components of
    e^{−z₁}(Γ_reg ∩ χ^{−1}(w*)).
  * *Freeness, part (d).* Suppose νᵀΛ‴ is a rational functional on Q′. Extend it to q ∈ ℚ^N.
    * Then νᵀΛ″ − q vanishes on Q′ = ker Q_M, so νᵀΛ″ − q = aᵀQ_M for some a ∈ ℂ^s.
    * Hence q = νᵀΛ″ − aᵀQ_M lies in (row space of Λ) ∩ ℚ^N = M, which is spanned by the q_i.
    * So νᵀΛ″ lies in span_ℂ(q_i). Since [Q_M; Λ″] has rank r, this forces ν = 0.
    * So (F) holds for (Λ‴, Q′).
  * *(E) on generic fibres.*
    * By (a) and generic smoothness (characteristic 0) there is a dense open U ⊆ (ℂ^×)^s,
      contained in χ(Γ_reg), over which χ: Γ_reg ∩ χ^{−1}(U) → U is smooth, with non-empty
      fibres of pure dimension r − s.
    * At a point γ of such a fibre, χ is a submersion on Γ_reg, so dlog of the tangent space of
      the fibre is dlog(T_γΓ) ∩ ker Q_M = dlog(T_γΓ) ∩ Q′. On Q′, AΛ = [0; Λ‴]. So if γ ∈ Γ°,
      Λ‴ is injective on it, which is (E) for the fibre at its smooth point γ.
    * Put Z₁ := Z ∪ (Γ ∖ Γ°), a closed set of dimension ≤ r − 1. By the fibre-dimension theorem
      (Chevalley), the set E of w with dim(Z₁ ∩ χ^{−1}(w)) ≥ r − s is constructible of dimension
      ≤ (r − 1) − (r − s) = s − 1.
    * Let B be the union of (ℂ^×)^s ∖ U and the closure of E. If w* ∉ B, no component of
      Γ_reg ∩ χ^{−1}(w*) lies inside Z₁, since each has dimension r − s. So every F meets
      e^{−z₁}(Γ° ∖ Z) at smooth points of F.
  * *Conclusion.*
    * If s < r, apply Theorem BG in T′ to one such F, with Λ‴ and the closed set
      F ∩ e^{−z₁}Z₁. It gives u ∈ Q′ with e^u ∈ F ∖ e^{−z₁}Z₁ and Λ‴u = −c‴.
    * If s = r, the fibre is finite and there is no equation left. Any u ∈ Q′ with e^u ∈ F works.
    * In both cases z := z₁ + u solves h = 0, with e^z ∈ Γ° ∖ Z. ∎

**Special cases.**
* **r = 1 (walls, curves).** Here s = 1 iff Λ = μq with q ∈ ℤ^N primitive. Then χ = γ^q and
  w* = e^{−c′/μ}. This is the exceptional case of Corollary FK1, word for word, and of
  Corollary K2.
* **s = r (fully rational).** χ is the full character map and the condition is w* ∈ χ(Γ° ∖ Z).
  This is the "rational case" of `GENERAL_V.md` §5, where dominance of χ needed Lemma H_e (ii).
  Here it follows from (E) alone.
* **FK3(b) and B.** FK3(b) also covers some non-free cases. There its end argument shows that w*
  is attained near an end for every c′, so B is empty in those cases. Proposition BR only claims
  that B is contained in a proper closed set.

## 6. Consequences

### 6.1 Degenerate contact (A4)

> **Corollary FG.** Assume (b) of `FACE_KRONECKER.md` §1 at the contact ζ₀, on a face τ of
> codimension r. Let Γ be an irreducible component of Γ_τ = W̄ ∩ O_τ of dimension r, along which
> condition (a) holds at a generic point (for instance W schön). Suppose (E) holds for
> Λ = ℓLE_τ on Γ. If (F) holds, or more generally if w* ∉ B (Proposition BR), then X × W has
> infinitely many exponential points y_K = Kζ₀ + O(1).

*Proof.* Take Z := (Γ ∖ Γ°) ∪ {points where (a) fails}. Theorem BG, or Proposition BR(c), gives
γ̃₀ with h(γ̃₀) = 0 ∈ −2πiH, with dh(γ̃₀) invertible and (a) at γ₀. That is the hypothesis of
Theorem FK. ∎

**What this contains.**
* (E) is "h étale somewhere on Γ_τ", which FK′ assumed. A non-degenerate end (ΛV_ρ invertible,
  as in FK2 and FK3) implies (E).
* **FK2.** If Λ has full real rank 2r, then (F) holds. Indeed, if μᵀΛ = q is rational, the real
  functional Im(μᵀ·) vanishes on Λ(ℝ^N). So FK2 is contained in FG.
* **FK′.** The dense case implies (F): a rational q = μᵀΛ would vanish on ker_ℝΛ.
* **FK3(a).** In the fully real case Λ = DG, (F) holds iff Gℤ^N is dense in ℝ^r. Lemma H_e's
  condition (i) and the isolatedness are not needed.
* **FK1.** On walls, (F) means λ ∉ ℂ·ℚ^{k+1}.
* **Faces of codimension r ≥ k** (`FACE_KRONECKER.md` §4, item 2). FG applies there too,
  whenever such a contact exists and satisfies (b).

### 6.2 Real directions at infinity (A6)

> **Corollary GG.** Assume (CI), and let ξ₀ be a real direction at infinity of X. Let T be an
> irreducible component of T₁(ξ₀) of dimension e, along which condition (a) of Theorem GK holds
> at a generic point. Suppose (E) holds for L on T. If (F) holds for L, that is, no rational
> vector lies in the ℂ-span of the gradients ∇Φ_{k,top}(ξ₀), or more generally if w* ∉ B, then V
> has infinitely many exponential points.

*Proof.* As for FG, with Theorem GK in place of Theorem FK. ∎

* This contains GK2 (density implies (F)) and GK3 (for real L, (F) iff Gℤⁿ is dense). It also
  contains the "mixed subgroups H" that `GENERAL_V.md` §5 left open.
* So in the imaginary regime, including the range 2 ≤ dim π₁(V) ≤ n/2, V has exponential
  points as soon as some real direction at infinity ξ₀ satisfies (CI), (a) and (E), together
  with (F) or w* ∉ B.

### 6.3 What is left of A4 and A6

1. **Non-rotund boundary data: (E) fails** on every component of the boundary variety Γ_τ, or of
   the limit fibre T₁(ξ₀).
   * By Lemma 3(i) and (iii), this means some rational Q has rank(Λ|_Q) + dim(Γ/T_Q) < r.
     Then along the T_Q-cosets, Γ has fibres on which h has positive-dimensional level sets.
   * It is a Zariski-closed condition on the data.
   * This is where rotundity of the original V should enter. The natural conjecture: for free
     rotund V at a K-generic parameter, some contact or real direction has rotund boundary data.
     It is not proved.
2. **Rational coincidences:** s ≥ 1 and w* ∈ B.
   * Here w* = e^{−c′_M} is the exponential of algebraic data. So the Zariski genericity of a
     K-generic parameter does not exclude w* ∈ B by itself.
   * When the contact ζ₀, or the direction ξ₀, moves in a positive-dimensional family on which M
     stays constant, w* moves with it. The condition then fails only if w* stays inside B along
     the family. Not analysed.
3. **A4 only:**
   * non-isolated contacts, where (b) fails;
   * components of Γ_τ along which (a) fails generically, when W is not schön;
   * non-products, where FK needs the K-adic charts of `FIBRE_FAN.md`.

   **A6 only:** (CI), and non-reduced limit fibres.
4. **Density in V** of the points of FK and GK (A8) is not addressed.

So the two problems that `FACE_KRONECKER.md` §2d merged, degenerate contact (A4) and the uniform
Kronecker lemma (A6), now come down to one thing: **freeness and rotundity of the boundary
data**. This is natural, since at infinity X looks like its tangent data, which is linear.

## 7. Checks

* **Gallinaro's running example** (his Example 3.4: iz₁ − z₂ = 0, w₁ + w₂ + 1 = 0) is BKP with
  N = 2, r = 1, Γ = {γ₁ + γ₂ + 1 = 0}, Λ = (i, −1) and c′ = 0.
  * (F) holds, since ℂ·(i, −1) contains no rational vector.
  * (E) holds, since along Γ, Λ∘dlog sends the tangent vector (1, −1) to i/γ₁ + 1/γ₂ ≢ 0.
* **Walls.** For r = 1, Theorem BG with Proposition BR reproduces Corollary FK1 exactly.
* **Earlier numerics.** The examples of `num/fk_check.py`, `num/fk2_check.py` and
  `num/general_kronecker_check.py` satisfy (E) and (F), so they are instances of FG and GG.
* **No new numerics.** The new content is a reduction to a published theorem, and those checks
  already exercise the analytic part (Theorems FK and GK).
* *An independent check is advisable* of Lemma 4 and of the fibre argument in Proposition
  BR(c).
