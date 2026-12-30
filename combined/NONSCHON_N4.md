# W not schön: Theorem E_m, the ray contacts, Theorems H and HR, KD, FP and G4 on an snc model

Notation as in `PRODUCTS_SURFACE.md` §§1, 2h, 2i and `GLOBAL_N4.md` §2. The real-type charts for
non-schön W are in `SNC_REAL.md`. With them, Theorem N4 of `GLOBAL_N4.md` holds for every free W.
Every new statement is [P] or carries a lower label.

**Status.** For n = 4, X a free complete intersection and W any free surface, schön or not:
* **Theorem N4S [P]** (§8). A component of C along which C is generically reduced gives
  exponential points if it is not real, if it is real and not dividing (or dividing with the
  small branches of Corollary H₄, or as in Corollary H₂), or if it is a rational real plane with
  (E). If C is generically reduced and all its components are rational planes, X × W has
  infinitely many exponential points. The real-type charts behind Corollaries RT and RP, the
  rest of Theorem N4, hold for every free W by Corollary N4R of `SNC_REAL.md`.
* The tools, all [P]: the skeleton of an snc compactification (Lemma SK, §1); wall contacts at
  a boundary divisor, including coset-type divisors on lower rays inside a 2-dimensional cone
  (Lemma WD, Corollaries WD′, WD₂, §2); omitted values at corners of W̃, independent
  (Theorems LS_W, LS_W⁺ without unimodularity) or dependent, where a node chart needs no
  condition at all (Theorem LSD, §3); contacts pinned to a lower ray (Lemma PIN, §4); the local
  ray lemmas (Proposition WL, §5); Theorems H and HR with their corollaries (Theorem HS, §6);
  Theorem KD, Corollary RP₂, Lemmas FP and G4 (Proposition RPS, §7).
* The new configurations that schönness excluded, divisors of coset or point type on lower rays
  inside a cone, and boundary values of a character at a node of the boundary, never make a
  component bad for free X. For X not free one exception is left at dependent corners
  (residue in §8), outside Bays–Kirby's setting.
* Numerics (§9): a non-schön W with a tangency (Example TG) checks Theorem E_m at a corner of
  index 2, Lemma WD at a coset divisor with a pinned contact, and Theorem LSD(II.b); a W whose
  boundary has a node checks Theorem LSD(II.a), for free and non-free X. All agree with the proofs.

## 1. The skeleton of an snc compactification

**Setting.** W ⊆ (ℂ^×)ⁿ is a free irreducible surface. Fix a smooth complete surface W̃ ⊇ W whose
boundary W̃ ∖ W = D₁ ∪ ⋯ ∪ D_N is a simple normal crossings divisor: smooth components that meet
transversally, with no triple points. It exists by resolution of singularities, for instance as a
log resolution of a tropical compactification (Lemma NS of `END_ROUCHE_GENERAL.md`).
* v_i := (ord_{D_i}s₁, …, ord_{D_i}s_n) ∈ ℤⁿ. It may be non-primitive.
* A *corner* is a point P ∈ D_i ∩ D_j, i ≠ j. It is *independent* if v_i, v_j are linearly
  independent and *dependent* otherwise; σ_P := cone(v_i, v_j).
* D_i° := D_i minus its corners. For p ∈ D_i° and a local equation u of D_i at p, s = u^{v_i}h
  with h a unit near p (Lemma NS(a)). The class γ_i(p) of h(p) in O_i := (ℂ^×)ⁿ/T_{v_i} does not
  depend on u. This is the *boundary map* γ_i: D_i° → O_i. Its image is the *boundary curve* of
  D_i (a curve, a coset or a point, by (d) below).
* T₂ := the union of relint σ_P over the independent corners P. A *lower ray* is a ray
  ℝ₊v_i that meets Trop(W) ∖ T₂ outside 0. A fan structure on Trop(W) is *adapted* if every
  ℝ₊v_i is one of its rays. Adapted fan structures exist: refine any fan structure by the
  finitely many rays ℝ₊v_i (a 2-dimensional cone is cut by rays into 2-dimensional cones).

> **Lemma SK (the skeleton of an snc compactification) [P].** In this setting:
> * **(a)** v_i ≠ 0 for every i.
> * **(b)** Trop(W) = {0} ∪ ⋃_i ℝ₊v_i ∪ ⋃_P σ_P, and Trop(W) ∖ ({0} ∪ T₂) lies in the union of
>   the lower rays, which are finitely many.
> * **(c) Star balancing.** For every i, Σ_P v_{j(P)} + (D_i·D_i)v_i = 0, the sum over the
>   corners P ∈ D_i ∩ D_{j(P)} on D_i. So Σ_P ν(v_{j(P)}) = 0 for every linear form ν with
>   ν(v_i) = 0.
> * **(d) Types of boundary curve.** For m ∈ ℤⁿ with ⟨m, v_i⟩ = 0, s^m restricts to a rational
>   function on D_i with divisor Σ_P ⟨m, v_{j(P)}⟩·P. So γ_i extends to the dependent corners,
>   and:
>   * γ_i is constant (*point type*) if and only if every corner on D_i is dependent;
>   * with U_i := span(v_i, v_{j(P)} : P a corner on D_i), γ_i(D_i°) lies in a coset of the
>     subtorus T_{U_i}/T_{v_i}. If dim U_i = 2, γ_i(D_i°) is a dense open part of a coset of a
>     one-dimensional torus (*coset type*). If v_i lies in the relative interior of a
>     2-dimensional cone of a fan structure on Trop(W), then dim U_i ≤ 2, so D_i is of coset or
>     point type.
> * **(e)** Every lower ray carries a divisor with an independent corner: some D_i with
>   v_i ∈ ρ has an independent corner.
> * **(f) Neighbours.** Let Σ be adapted, ρ ∈ Σ a ray and τ ∈ Σ a 2-dimensional cone with face ρ.
>   Then some independent corner P has ρ ⊆ σ_P and dim(σ_P ∩ τ) = 2. If ρ is a lower ray, P lies
>   on a divisor D_i with v_i ∈ ρ, and the other generator v_j of σ_P lies in span τ, on the side
>   of the line span ρ that contains τ. If ρ is not a lower ray, every point of relint ρ lies in
>   T₂.
> * **(g)** If Σ is adapted, the relative interior of every 2-dimensional cone of Σ lies in T₂.

*Proof.*
1. **(a).** Suppose v_i = 0. Then every s_j is a unit at the generic point of D_i, so the
   inclusion W → (ℂ^×)ⁿ extends to a morphism f on W ∪ U, for a dense open U ⊆ D_i. As W is
   closed in (ℂ^×)ⁿ, f(U) ⊆ W. The two morphisms id and f from W ∪ U to the separated W̃ agree
   on the dense open W, so they agree on U, and U ⊆ W: a contradiction.
2. **(b).** The first statement is Lemma NS(b), since σ_I is ℝ₊v_i for I = {i}, and σ_P for
   I = {i, j}, P ∈ D_i ∩ D_j (a ray if P is dependent). A point of σ_P outside relint σ_P and 0
   lies on ℝ₊v_i or ℝ₊v_j. So every x ∈ Trop(W) ∖ ({0} ∪ T₂) lies on some ℝ₊v_i, and these are
   finitely many.
3. **(c).** s^m is a unit on W, so div(s^m) = Σ_j ⟨m, v_j⟩D_j on W̃. A principal divisor has
   degree 0 on the complete curve D_i: Σ_j ⟨m, v_j⟩(D_j·D_i) = 0. For j ≠ i, D_j·D_i is the
   number of points of D_j ∩ D_i, as the crossings are transverse. This holds for every m.
4. **(d), the divisor.** Near a corner P ∈ D_i ∩ D_j with local equations u_i, u_j, Lemma NS(a)
   gives s = u_i^{v_i}u_j^{v_j}h with h a unit. So s^m|_{D_i} = u_j^{⟨m,v_j⟩}·(unit) near P when
   ⟨m, v_i⟩ = 0, and s^m|_{D_i} is a unit near every point of D_i°.
   * The characters of O_i are the s^m with ⟨m, v_i⟩ = 0. At a dependent corner ⟨m, v_j⟩ = 0
     for all of them, so each s^m|_{D_i} is a unit there and γ_i extends.
   * If every corner on D_i is dependent, every such s^m|_{D_i} is regular and nowhere zero on the
     complete curve D_i, hence constant, and γ_i is constant. If P is independent, choose m with
     ⟨m, v_i⟩ = 0 ≠ ⟨m, v_j⟩, which exists since v_j ∉ ℝv_i. Then s^m|_{D_i} has a zero or a pole
     at P and is not constant.
   * For m ∈ ℤⁿ ∩ U_i^⊥, s^m|_{D_i} has no zero and no pole, so it is constant. Hence γ_i lands in
     a coset of the subtorus of O_i on which these characters are constant, which is
     T_{U_i}/T_{v_i}. If dim U_i = 2 that subtorus has dimension 1, and γ_i is not constant,
     since some corner is independent.
   * Let v_i ∈ relint τ for a 2-dimensional cone τ of a fan structure. A cone of the fan
     structure that meets a small ball B around v_i contains v_i, so it contains τ as a face, and
     is τ. Hence Trop(W) ∩ B = τ ∩ B ⊆ span τ. Each σ_P at D_i contains the segment from v_i
     towards v_{j(P)}, which lies in Trop(W) by (b), so v_{j(P)} ∈ span τ. So U_i ⊆ span τ, and
     dim U_i = 2 as soon as D_i has an independent corner. If it has none it is of point type.
5. **(f).** Let x ∈ relint ρ and B_ε the ball of radius ε about x. Trop(W) is pure of dimension 2
   (Bieri–Groves), and so is τ ∩ B_ε. By (b) and (g) below, relint τ ∩ B_ε is covered by the
   finitely many closed sets σ_P. So one of them has interior in relint τ ∩ B_ε. Some P occurs
   for a sequence ε → 0. Then x ∈ σ_P, so ρ ⊆ σ_P, and dim(σ_P ∩ τ) = 2.
   * If ρ is a lower ray, x ∉ T₂, so x is not in relint σ_P, and ρ is a boundary ray of σ_P.
     So σ_P = cone(v_i, v_j) with v_i ∈ ρ, and P lies on D_i. As σ_P ∩ τ is 2-dimensional,
     span σ_P = span τ, and v_j lies on the side of τ.
   * If ρ is not a lower ray, relint ρ ∩ Trop(W) misses Trop(W) ∖ ({0} ∪ T₂) by definition.
6. **(e).** Let ρ be a lower ray. Choose an adapted Σ. Trop(W) is pure of dimension 2, so ρ is a
   face of a 2-dimensional cone τ ∈ Σ, and (f) gives the divisor.
7. **(g).** Let τ ∈ Σ be 2-dimensional and x ∈ relint τ. If x ∈ ℝ₊v_i, the ray ℝ₊v_i ∈ Σ meets
   τ in a face of τ containing x, which is τ itself: impossible. So x lies on no ℝ₊v_i, and
   x ∈ T₂ by (b). ∎

* (f) is used with linear forms: if ν vanishes on ρ and not on τ, the corner P of (f) has
  ν(v_j) ≠ 0, with the sign of ν on τ. With (c), the corners of D_i then carry both signs of ν.
* *The new configurations.* For schön W and the tropical compactification in a unimodular fan,
  W̃ := W̄ has no dependent corners and no lower rays inside 2-dimensional cones. In general:
  * a lower ray can lie inside a 2-dimensional cone of Trop(W). Its divisors are then of coset
    or point type (d), and a contact on it is not reached by Theorem E_m (§4);
  * a boundary value of a character can sit at a dependent corner, a node of the boundary, with
    no 2-dimensional cone in the kernel of the character (§3).
* *Balancing of Trop(W)* with its tropical multiplicities holds for every irreducible W, and
  Trop(W) is connected through codimension one (Structure Theorem, Maclagan–Sturmfels,
  *Introduction to tropical geometry*, Thm 3.3.5; Cartwright–Payne 2012). The arguments below
  use these with any positive integer weights; they never use the multiplicity of a cone.
  (For the record, the multiplicity of a 2-dimensional cone at a generic point w of it is the
  sum of the indices [ℤⁿ ∩ span σ_P : ℤv_i + ℤv_j] over the independent corners with
  w ∈ relint σ_P; this is standard and not used here. Example TG in §9 checks one case.)

## 2. Wall contacts at a boundary divisor (Lemma WD, Corollaries WD′ and WD₂)

**Setting of §§2–3.** n = 4, X = {Φ₁ = x₁, Φ₂ = x₂} with C = Z(F₁, F₂) of pure dimension 2, and W,
W̃ as in §1. D is one of the divisors D_i, and v := v_D. ζ₀ ∈ C′ is a smooth point of C, on no
other component, at which C is reduced, not a multiple of a real vector, with
Re ζ₀ ∈ −ℝ_{>0}v and R(ζ₀) = ℝn₀ for a real n₀ ≠ 0. As in Lemma W₈:
* L := L(ζ₀) has Lv ≠ 0 (step 1 of Lemma W₈), and Euler gives n₀·v = 0 = n₀·Im ζ₀.
* ℓ is the row with ℓL = n₀, c := (Φ_{k,d_k−1}(ζ₀))_k (minus x_k if d_k = 1), and c′ := ℓc.
* When n₀ ∈ ℝq for a primitive q ∈ ℤ⁴ we normalise n₀ = q. Then χ := s^q, and w* := e^{−c′}.
  As q·v = 0, χ|_D is a rational function on D, regular and non-zero on D° (Lemma SK(d)).

> **Lemma WD (wall contacts at a boundary divisor) [P].** In this setting X × W has infinitely
> many exponential points y_K = Kζ₀ + O(1), with e^{y_K} tending to points of D°, unless
> * (i)_D every corner P ∈ D ∩ D_{j(P)} has n₀(v_{j(P)}) = 0; or
> * (ii)_D n₀ = q is rational (after scaling) and w* is not a value of χ on D°.
>
> If (i)_D fails and n₀ is not a real multiple of a rational covector, there is no exception.

*Proof.*
1. **The family.** Near p ∈ D° there are coordinates (u, γ) with D = {u = 0} and s = u^v g(u, γ),
   g a unit (Lemma NS(a)). So y = vw + log g(e^w, γ) + 2πiκ, κ ∈ ℤ⁴, lies in exp⁻¹(W) for
   Re w ≪ 0. Write ζ₀ = vω₀ + 2πiθ₀ with ω₀ < 0 real and θ₀ := Im ζ₀/2π. Then n₀·θ₀ = 0.
2. **Theorem FK on D°.** Put h(γ̃) := n₀·log g(0, γ) + c′ on the universal cover of D°. Since
   n₀·v = 0, h does not depend on the choice of u, and it is well defined along D°. Let H be the
   closure of n₀·ℤ⁴ in ℝ ⊂ ℂ. *Claim: if h is not constant and h(γ̃₀) ∈ −2πiH for some γ̃₀,
   the exponential points exist.* This is the proof of Theorem FK (`FACE_KRONECKER.md` §2) with
   r = 1, E_τθ₀ replaced by θ₀ and ℤ^{k+r} by ℤ⁴:
   * with w = Kω₀ + ŵ, κ = Kθ₀ + δ and y = Kζ₀ + η, η = vŵ + log g(0, γ) + 2πiδ + O(e^{−cK}),
     and K^{−(d_j−1)}(Φ_j(y) − x_j) = L_jη + c_j + O((1 + |η|²)/K);
   * a row ℓ′ with ℓ′Lv ≠ 0 determines ŵ by the implicit function theorem, and the ℓ-row reads
     h(γ̃) + 2πin₀·κ = 0, as n₀·θ₀ = 0 and n₀·v = 0;
   * step 3 of Theorem FK, which uses only n₀·θ₀ = 0, gives for every ε > 0 and every large K a
     κ with |κ − Kθ₀| ≤ R(ε) and |n₀·κ − g*| < ε, where h(γ̃₀) + 2πig* = 0;
   * h is not constant, so the zero γ̃₀ of h + 2πig* is isolated, and Rouché's theorem for
     holomorphic maps on a small polydisc in (ŵ, γ) gives a zero of the full system, since it
     differs from the limit system by O(ε) + O(1/K) uniformly for |δ| ≤ R(ε). This is the
     refinement of step 4 of Lemma W₈: critical points of h are allowed.
3. **h near a corner.** At P ∈ D ∩ D_j, with a local equation γ_P of P on D, Lemma NS(a) gives
   g(0, γ) = γ_P^{v_j}·(unit), so h = a_P log γ_P + b_P + O(γ_P) with a_P := n₀(v_j) ∈ ℝ.
   * If (i)_D fails, some a_P ≠ 0, h is not constant, and Σ_P a_P = 0 by Lemma SK(c).
   * Conversely, if every a_P = 0, then h is constant. Indeed n₀ vanishes on U_D (notation of
     Lemma SK(d)), and γ_D lands in a coset of T_{U_D}/T_v, so dh = n₀·dlog g(0, ·) = 0.
4. **The Kronecker condition.** Let (i)_D fail.
   * *n₀ ∉ ℝ·ℚ⁴.* Then n₀·ℤ⁴ is a finitely generated subgroup of ℝ that is not cyclic, so H = ℝ
     and −2πiH = iℝ. Re h = n₀·log|g(0, γ)| + Re c′ is a well-defined continuous function on the
     connected D°, equal to a_P log|γ_P| + O(1) near P. Since the a_P are real, sum to 0, and not
     all vanish, Re h tends to +∞ at some corner and to −∞ at another. So it vanishes somewhere.
   * *n₀ = q.* Then H = ℤ, h = log χ + c′ for a branch of log χ, and h(γ̃₀) ∈ −2πiℤ for some γ̃₀
     iff χ takes the value w* on D°. ∎

* This is Lemma W₈ with the boundary curve Γ_{ρ₀} replaced by D°, the neighbours of v₀ by the
  corners of D, and balancing at ρ₀ by the balancing of the star of D (Lemma SK(c)). For schön W
  and W̃ the tropical compactification in a unimodular fan, the divisors over ρ₀ are the
  components of Γ_{ρ₀}, there are no dependent corners, and Lemma WD is Lemma W₈ (applied to
  each component of Γ_{ρ₀}).
* Corners with v_{j(P)} ∈ ℝv (dependent) have a_P = 0: they are not punctures of h.

**Reading the exceptions on Trop(W).** Let Σ be an adapted fan and ρ₀ := ℝ₊v ∈ Σ.

> **Corollary WD′ (the exceptions of Lemma W₈ without schönness) [P].** In the setting of
> Lemma WD, X × W has infinitely many exponential points, by Theorem E_m or Lemma WD, unless:
> * (i) every 2-dimensional cone of Σ at ρ₀ lies in the hyperplane n₀^⊥ (this is (i) of Lemma
>   W₈); or
> * (ii) n₀ = q is rational, and for every independent corner P with ρ₀ ⊆ σ_P ⊄ q^⊥, ρ₀ is a
>   boundary ray of σ_P (so P lies on a divisor D′ with v_{D′} ∈ ρ₀) and w* is not a value of χ
>   on D′°.

*Proof.* Suppose (i) fails: some 2-dimensional τ ∈ Σ at ρ₀ has τ ⊄ n₀^⊥. By Lemma SK(f) there is
an independent corner P with ρ₀ ⊆ σ_P and span σ_P = span τ ⊄ n₀^⊥. Let v′ ∈ span σ_P with
n₀(v′) ≠ 0.
* *ρ₀ ⊆ relint σ_P.* The columns Lv and Lv′ of LV_P are independent: if Lv′ = cLv, then
  n₀(v′) = ℓLv′ = cℓLv = cn₀(v) = 0. So ζ₀ is a non-degenerate, hence isolated, root of
  F(V_Pω + 2πiθ₀) = 0, and −Re ζ₀ ∈ relint σ_P ⊆ T₂. Theorem E_m applies (Lemma NS(d)).
* *ρ₀ a boundary ray of σ_P.* Then P lies on a divisor D′ over ρ₀ whose other corner vector
  v_{j(P)} spans span σ_P with v, so n₀(v_{j(P)}) ≠ 0 and (i)_{D′} fails. The setting of Lemma
  WD holds for D′ (it depends on D only through v ∈ ρ₀, up to a positive multiple). If n₀ is
  not rational, Lemma WD applies. If n₀ = q, it applies unless w* is omitted on D′°.
* So the points exist unless n₀ = q and every such P is of the second kind with w* omitted. If
  σ_P ⊆ q^⊥, then n₀ vanishes on σ_P, so such P do not enter. ∎

* For schön W there are no σ_P with ρ₀ in their relative interior, unless ρ₀ is a ray of the
  fan inside a 2-dimensional cone of the coarsest fan structure, and (ii) is (ii) of Lemma W₈.
  Without schönness the omitted value can sit at a dependent corner of D′ (Lemma SK and §3), and
  then no 2-dimensional cone of Trop(W) need lie in q^⊥. Theorem LSD below treats it.

**Arcs of wall contacts.** The global arguments apply Lemma W₈ along an arc of contacts over one
ray. On an arc the exceptions of Corollary WD′ are met only at countably many points, or force a
real hyperplane.

> **Corollary WD₂ (arcs of wall contacts) [P].** Let Σ be adapted, ρ₀ = ℝ₊v ∈ Σ, and
> γ: (0, 1) → C′ a real-analytic arc of contacts with Re γ(s) = −v, on infinitely many rulings,
> at smooth points of C on no other component, with C reduced there, and R(γ(s)) = ℝφ_s.
> * (A) If ⋂_s ker φ_s = ℝv, X × W has infinitely many exponential points, by Theorem E_m at a
>   2-dimensional σ_P with ρ₀ ⊆ relint σ_P, or by Lemma WD at a divisor over ρ₀.
> * (B) If φ_s ≡ φ is constant, H := ker φ, some 2-dimensional cone of Σ at ρ₀ is not in H, X is
>   free and C′ is not a real plane, then X × W has infinitely many exponential points, by
>   Theorem E_m, Lemma WD or Theorem LSD.

*Proof.* The arc meets the finitely many special rulings and singular points only finitely often,
so the setting of Lemma WD holds at γ(s) for all but finitely many s.
1. **(A), ρ₀ not a lower ray.** Then v ∈ relint σ_P for an independent corner P (Lemma SK(f)).
   A contact at σ_P that is not isolated lies on one of the finitely many rulings of C′ in
   span_ℂ σ_P, or C′ lies in a hyperplane through span_ℂ σ_P (proof of Corollary W₄′). A real
   hyperplane H′ ⊇ C′ would give its conormal in every R(γ(s)), so φ_s ∈ ℝφ′ for all s, against
   ⋂ ker φ_s = ℝv. A non-real one puts every contact at σ_P on such a ruling (Lemma W₇(a), whose
   proof does not use the absence of real points), against the infinitely many rulings. So
   γ(s) is isolated for all but finitely many s, and Theorem E_m applies.
2. **(A), ρ₀ a lower ray.** By Lemma SK(e) some divisor D over ρ₀ has an independent corner P,
   with v_{j(P)} ∉ ℝv. s ↦ φ_s(v_{j(P)}) is real-analytic (after a real-analytic choice of φ_s)
   and not ≡ 0, since otherwise v_{j(P)} ∈ ⋂ ker φ_s. So (i)_D fails for all but finitely many s.
   [φ_s] is not constant, so φ_s ∈ ℝ·ℚ⁴ for at most countably many s. At any other s Lemma WD
   applies with no exception.
3. **(B).** By Lemma SK(f), the cone τ ⊄ H at ρ₀ gives an independent corner P with ρ₀ ⊆ σ_P and
   span σ_P = span τ ⊄ H. If ρ₀ ⊆ relint σ_P, the first case of the proof of Corollary WD′
   gives Theorem E_m at every γ(s) off finitely many s. Otherwise P lies on a divisor D over ρ₀,
   with φ(v_{j(P)}) ≠ 0, so (i)_D fails. If φ ∉ ℝ·ℚ⁴, Lemma WD applies. Let φ = q.
   * c′(γ(s)) is a rational function of degree 0 on ℙ(C′) (§2h: ℓ(ζ) is rational in ζ and scales
     inversely to c(ζ)), restricted to an arc. If it is not constant there, it takes infinitely
     many values, and χ|_{D°} omits only finitely many (it is non-constant, as (i)_D fails). So
     Lemma WD applies at some γ(s).
   * If it is constant, w* is constant. If w* ∈ χ(D°), Lemma WD applies. Otherwise Theorem LSD
     applies at the corner P* of D with χ(P*) = w*: in case (I) it asks γ(s) ∉ span_ℂ σ_{P*}, and
     in case (II) that γ(s) lie in no Π_ℂ with Π a rational plane through v in q^⊥. C′ is not a
     real plane, so each of these planes meets C′ in finitely many rulings, and they are
     countably many. So all but countably many s qualify. ∎

## 3. An omitted value at a corner of W̃ (Theorem LSD)

Let n₀ = q in the setting of §2, and suppose (i)_D fails and w* ∉ χ(D°). Then χ|_D is not constant
(a corner with q·v_{j(P)} ≠ 0 is a zero or a pole), so χ|_D: D → ℙ¹ is onto, and w* = χ(P) for a
corner P ∈ D ∩ D′. Near P, s = u^v t^{v′}h(u, t) with D = {u = 0}, D′ = {t = 0}, v′ := v_{D′} and
h a unit, so χ = h^q·u^{q·v}t^{q·v′} and χ(P) ∈ ℂ^× forces q·v′ = 0. Two cases:
* **(I)** P is independent: σ_P = cone(v, v′) is 2-dimensional and lies in q^⊥. This is the
  corner of Theorem LS_W.
* **(II)** P is dependent: v = av̄, v′ = bv̄ with v̄ ∈ ℤ⁴ primitive and a, b ≥ 1. Such corners do
  not occur for schön W in its tropical compactification.

**Notation.** f(u, t) := log(χ/w*), the branch with f(0, 0) = 0, so f(0, t) = βt^k(1 + O(t)) with
β ≠ 0 and k ≥ 1. A ∈ GL₂(ℂ) makes the rows of AL equal to q and L′, with L′v ≠ 0 (as Lv ≠ 0 and
q·v = 0); ℓ_q is the first row of A, c″ the second row of Ac. Fix a branch of log h near P, put
log w* := q·log h(0, 0), and fix n* ∈ ℤ with log w* + 2πin* + c′ = 0. Write ζ₀ = vω₀ + 2πiθ₀ as in
Lemma WD. Call δ ∈ ℝ⁴ *admissible* if it is a limit of κ − Kθ₀ with κ ∈ ℤ⁴, q·κ = n* and K → ∞
real. Admissible δ exist: {q·κ = n*} is a translate of the rank-3 lattice q^⊥ ∩ ℤ⁴, which is
co-compact in q^⊥ ∋ θ₀. Let N be the next-order term, K^{−(d_j−1)}(Φ_j(Kζ₀ + η) − x_j) =
L_jη + c_j + K^{−1}N_j(η) + O(|η|³/K²), with N_j(η) = ½ηᵀ∇²F_j(ζ₀)η + ∇Φ_{j,d_j−1}(ζ₀)·η +
Φ_{j,d_j−2}(ζ₀) (minus x_j if d_j = 2), as in §3 of `PRODUCTS_SURFACE.md`.
* In case (I) put e := v′ − (L′v′/L′v)v, so Le = 0 and e ∈ T_{ζ₀}C′ ∩ span_ℂ σ_P, and
  η₀(δ) := v·ŵ₀(δ) + log h(0, 0) + 2πiδ with ŵ₀(δ) := −(L′(log h(0, 0) + 2πiδ) + c″)/L′v.
  (ν_P): for some admissible δ the polynomial ν_δ(z) := ℓ_qN(ze + η₀(δ)) is not ≡ 0.
* In case (II) put η₀(δ) as above (with v) and (ν_P): ν_δ := ℓ_qN(η₀(δ)) ≠ 0 for some
  admissible δ. Here ν_δ is a number: the chart family has no free direction at first order.

> **Theorem LSD (log-scale and node charts at a corner of W̃) [P].** In this setting X × W has
> infinitely many exponential points with e^{y_K} → P in each of the following cases.
> * **(I.a)** P independent and (ν_P): y_K = Kζ₀ + O(log K), log|t| = −(1/k)log K + O(log log K)
>   (this is Theorem LS_W, without schönness and without unimodularity of σ_P).
> * **(I.b)** P independent, X free and ζ₀ ∉ span_ℂ σ_P: |t| = K^{−a*}(log K)^{O(1)} for a
>   rational a* > 0 (Theorem LS_W⁺).
> * **(II.a)** P dependent and χ|_{D′} not constant: y_K = Kζ₀ + O(1). No condition on X, not
>   even freeness, and none on the next order.
> * **(II.b)** P dependent, χ|_{D′} constant (≡ w*) and (ν_P): y_K = Kζ₀ + O(1) and |t| ≍ K^{−1/k}.
> * **(II.c)** P dependent, χ|_{D′} constant, X free, and ζ₀ ∉ Π_ℂ for every rational 2-plane Π
>   with v ∈ Π ⊆ q^⊥: y_K = Kζ₀ + O(1) and |t| ≍ K^{−a*} for a rational a* > 0.
>
> A point-type D′ (Lemma SK(d)) always falls under (II.b)–(II.c).

*Proof.* Throughout, κ ∈ ℤ⁴ with q·κ = n*, δ := κ − Kθ₀ bounded, and y = Kζ₀ + η. As q·ζ₀ = 0
(Euler), q·v = q·v′ = 0 and q·δ = n*, the q-row of AE is
f(u, t) + K^{−1}ℓ_qN(η) + O(|η|³/K²) = 0 whenever q·η + c′ = log(χ(u, t)/w*), which holds on the
families below.
1. **(I.a).** The family is y = vw₀ + v′w₁ + log h(e^{w₀}, e^{w₁}) + 2πiκ, with w₀ = Kω₀ + ŵ₀ and
   w₁ = log t, |Im w₁| ≤ π. It lies in exp⁻¹(W) because e^y = u^v t^{v′}h; neither primitivity
   nor unimodularity of (v, v′) is needed, since κ runs over all of ℤ⁴. Then
   η = vŵ₀ + v′w₁ + log h(u, t) + 2πiδ with u = O(e^{−cK}). The L′-row, L′η + c″ + O(|η|²/K) = 0,
   determines ŵ₀ by the implicit function theorem (L′v ≠ 0), and then
   η = w₁e + η₀(δ) + O(t) + O(u) + O(|η|²/K), as in step 3 of Theorem LS_W. The q-row becomes
   βt^k(1 + O(t)) + K^{−1}ν_δ(log t) + O(log³K/K²) = 0. Steps 4–6 of Theorem LS
   (`CHART_COMPLETENESS.md` §2.2) and step 4 of Theorem LS_W conclude: choose κ with δ near an
   admissible δ₁ with ν_{δ₁} ≢ 0, Rouché on the circles about the k-th roots of
   −ν_δ(−(log K)/k)/(βK), combined with the implicit function theorem for ŵ₀ into a
   two-variable Rouché argument.
2. **(I.b).** Steps 1–3 of the proof of Theorem LS_W⁺ with this family. The reduced row is
   R = Σ_{m,j} c_{m,j}(w₁; δ)t^mK^{−j} + O(u), c_{m,0} = 0 for m < k, c_{k,0} = β. If some
   c_{0,j}(·; δ₁) ≢ 0, j ≥ 1, at an admissible δ₁, Proposition UD (steps 2–3, case (α), with
   w₁ = log t in place of L) gives the points. Otherwise the deleted family
   y_del(K, z, δ) := Kζ₀ + vŵ₀ + v′z + log h(0, 0) + 2πiδ satisfies both rows identically, so it
   lies in X, and on it q·y = log w* + 2πin* = −c′.
   * The coefficients are unchanged under δ ↦ δ + λv + λ′v′ (λ, λ′ ∈ ℝ), which is absorbed by
     ŵ₀ ↦ ŵ₀ − 2πiλ and z ↦ z − 2πiλ′. So only the class of δ in q^⊥/span σ_P ≅ ℝ matters.
   * ζ₀ ∉ span_ℂ σ_P means θ₀ ∉ span σ_P (ζ₀ − 2πiθ₀ ∈ ℂv), so θ₀ has a non-zero class θ̄₀ in
     q^⊥/span σ_P. The classes of κ form a coset of a lattice there, and −Kθ̄₀ sweeps a period as
     K runs over an interval. So every class is admissible, the identities hold for all real δ
     with q·δ = n*, and, being analytic, for complex δ.
   * The family then contains, modulo v, the directions v′ (from z) and all of q^⊥ (from δ), and
     the L′-row cuts one dimension: it has dimension 2, so X ⊆ {q·y = −c′}, and X is not free.
3. **(II), the family.** With u = e^{w_u}, t = e^{w_t} and W := aw_u + bw_t,
   y = v̄W + log h(u, t) + 2πiκ lies in exp⁻¹(W). Put ζ₀ = v̄ω̄₀ + 2πiθ₀ (ω̄₀ = aω₀) and
   W = Kω̄₀ + ŵ. Then η = v̄ŵ + log h(u, t) + 2πiδ, where u, t only satisfy u^a t^b = e^W.
   * The L′-row reads (L′v̄)ŵ + L′(log h(u, t) + 2πiδ) + c″ + O(|η|²/K) = 0 and determines ŵ,
     holomorphically in (u, t, 1/K), with ŵ = ŵ*(δ) + O(|u| + |t|) + O(1/K).
   * The q-row reads f(u, t) + K^{−1}ℓ_qN(η) + O(|η|³/K²) = 0. Unlike case (I), η has no log t
     term: the factor t^b is absorbed in the ray. So the next-order term at P is a number.
4. **(II.a), the node chart.** Put t = τ^a and u = e^{(Kω̄₀+ŵ)/a}τ^{−b}, so that u^a t^b = e^W.
   Fix r > 0 small and ρ₁ > 0, and let Ω_K := {|ŵ − ŵ*(δ)| ≤ ρ₁} × A_K, where the annulus A_K in
   τ is bounded by |t| = r and by the circle on which |u| = r for the largest |e^{ŵ/a}| on the
   disc. On Ω_K, |u|, |t| ≤ r and η is bounded. Let F₀ := ((L′v̄)ŵ + L′(log h(u, t) + 2πiδ) + c″,
   f(u, t)), and F the full pair of rows; F − F₀ = O(1/K) uniformly on Ω_K.
   * On |ŵ − ŵ*| = ρ₁ the first component has modulus ≥ |L′v̄|ρ₁ − Cr ≥ |L′v̄|ρ₁/2 for r small.
   * On the outer circle, u = O(e^{−cK}) and |f| = |f(0, t)| + O(|u|) ≥ c₁r^k.
   * On the inner circle |u| ∈ [re^{−2ρ₁/a}, r] and t = O(e^{−cK}). χ|_{D′} is not constant, so
     f(u, 0) = β′u^{k′}(1 + O(u)) with β′ ≠ 0, k′ ≥ 1, and |f| ≥ c₂r^{k′}.
   * So |F₀| ≥ m > 0 on ∂Ω_K, with m independent of K. Homotoping the first component to
     (L′v̄)(ŵ − ŵ*) and then f(u(ŵ, τ), τ^a) to f(u(ŵ*, τ), τ^a) keeps it non-zero on ∂Ω_K, so
     deg(F₀, Ω_K) is the number of zeros of τ ↦ f(u(ŵ*, τ), τ^a) in A_K. By the argument
     principle that is (winding on the outer circle) − (winding on the inner circle)
     = ak − (−bk′) = ak + bk′ > 0.
   * Rouché's theorem for holomorphic maps gives a zero of F in Ω_K for all large K. η is
     bounded, so y_K = Kζ₀ + O(1), and u, t → 0. No property of X beyond the setting was used.
5. **(II.b).** On the part of the family with K^{−M} ≤ |t| ≤ r, u = O(e^{−cK}), and the q-row is
   f(0, t) + K^{−1}ν(δ, t) + O(K^{−2}) + O(u) = 0 with ν(δ, t) := ℓ_qN(η) at u = 0, holomorphic in t
   and equal to ν_δ at t = 0. Under (ν_P), step 6 of Theorem LS with D = 0 (u⁰ a k-th root of
   −ν_δ/(βK)), combined with the implicit function theorem for ŵ, gives the points, with
   |t| ≍ K^{−1/k}.
6. **(II.c).** The reduced row is R = Σ_{m,j} c_{m,j}(δ)t^mK^{−j} + O(u), holomorphic in t, with
   c_{m,0} = 0 for m < k and c_{k,0} = β. If some c_{0,j}(δ₁) ≠ 0, j ≥ 1, at an admissible δ₁, the
   Newton polygon of R in (t, 1/K) gives the points (steps 2–3 of Proposition UD; the edge
   function is a polynomial in the scaled t). Otherwise y_del(K, δ) := Kζ₀ + v̄ŵ +
   log h(0, 0) + 2πiδ lies in X for all admissible δ, with q·y_del = −c′.
   * The coefficients depend on δ only modulo ℝv̄. The image L̄ of q^⊥ ∩ ℤ⁴ in q^⊥/ℝv̄ is a
     lattice of rank 2, and the classes of κ − Kθ₀ are a coset of L̄ minus Kθ̄₀.
   * If ζ₀ lies in no Π_ℂ as in (II.c), θ̄₀ is not a real multiple of a vector of L̄ ⊗ ℚ: indeed
     θ₀ = λr + μv̄ with r ∈ ℚ⁴ ∩ q^⊥ would put ζ₀ in span_ℂ(v̄, r). Then {−Kθ̄₀ mod L̄ : K ≥ K₀}
     is dense in the 2-torus, every class is admissible, and the identities hold on
     {q·δ = n*} ⊗ ℂ.
   * The family then contains, modulo v̄, all directions of q^⊥, and the L′-row cuts one: it
     has dimension 2, X ⊆ {q·y = −c′}, and X is not free.
7. **Point type.** If D′ is of point type, χ|_{D′} is constant, equal to χ(P) = w*. ∎

* **What is new.** For schön W only case (I) occurs (Theorem LS_W; Theorem LS_W⁺ for free X).
  A dependent corner is a node of the boundary over one ray. When the character is not constant
  on either branch, the node is no obstruction at all (II.a): the annulus u^a t^b = e^W joins
  the two branches, and χ − w* has ak + bk′ zeros on it. When it is constant on one branch, the
  node behaves like the end of a coincidence curve, with a log-scale chart along the other
  branch.
* **What is left for X not free** at a dependent corner: χ|_{D′} ≡ w* and (ν_P) failing. Then
  Theorem LS′-type iterations (`CHART_COMPLETENESS.md`) would be needed; not written out.
* `num/node_check.py` (§9) checks (II.a), including a non-free X, and `num/tg_check.py` Part 3
  checks (II.b) at a point-type D′.

## 4. Contacts in a 2-dimensional cone (Theorem E_m, Lemma PIN)

**Theorem E_m without schönness.** By Lemma NS(d) and Lemma SK(g): if ζ₀ ∈ C with −Re ζ₀ ∈ relint τ
for a 2-dimensional cone τ of an adapted fan Σ, and ζ₀ is isolated in C ∩ (ζ₀ + span_ℂ τ), then
−Re ζ₀ ∈ relint σ_P for an independent corner P (span σ_P = span τ), Theorem E_m applies at a
point of D_i ∩ D_j = P with V := (v_i, v_j), and y = Vw + log h(e^w) + 2πip, p ∈ ℤ⁴, gives
exponential points y_K = Kζ₀ + O(1). Neither primitivity nor unimodularity of V is used.
`num/tg_check.py` Part 1 checks this at a corner of index 2 with a non-primitive v_i.

The one new configuration is a contact that cannot be moved off a lower ray inside a
2-dimensional cone of the coarsest fan structure: the boundary curves there are cosets or points
(Lemma SK(d)), and Theorem E_m is not available on the ray.

> **Lemma PIN (contacts on a lower ray inside a cone) [P].** Let n = 4, W free, and C′ a
> component of C along which C is generically reduced. Let σ be a 2-dimensional cone of a fan
> structure on Trop(W), ρ₀ = ℝ₊v ⊆ relint σ a lower ray, and ζ₀ ∈ C′ a smooth point of C, on no
> other component, with C reduced there, not a multiple of a real vector, with −Re ζ₀ ∈ ρ₀ and ζ₀
> isolated in C ∩ (ζ₀ + span_ℂ σ). Then one of the following holds.
> * **(a)** Arbitrarily near ζ₀ there are contacts ζ, isolated in C ∩ (ζ + span_ℂ σ), with
>   −Re ζ ∈ relint σ ∖ ρ₀ ⊆ T₂ near ρ₀. Theorem E_m applies.
> * **(b)** The contacts at σ near ζ₀ all lie over ρ₀ (they are *pinned*), and those with
>   Re ζ = Re ζ₀ contain a real-analytic arc through ζ₀, on infinitely many rulings.
>
> In case (b) X × W has infinitely many exponential points, unless C′ lies in a real hyperplane
> H ⊗ ℂ with H ∩ span σ = ℝv, H = q^⊥ is rational, X is not free, c′ is constant on C′,
> w* = e^{−c′} is omitted on D° by χ = s^q for every divisor D over ρ₀ with an independent
> corner, and every corner P = D ∩ D′ with χ(P) = w* is dependent with χ|_{D′} ≡ w* and (ν_P)
> failing. In particular pinned contacts are never an obstruction for free X.

*Proof.*
1. **No ruling of C′ in span_ℂ σ through ζ₀, no hyperplane.** If C′ lay in a hyperplane
   H′ ⊇ span_ℂ σ, then ζ₀ + span_ℂ σ ⊆ H′, and the surface C′ and the plane would meet in a set
   of dimension ≥ 1 at ζ₀ inside the 3-space H′. So C′ lies in no such hyperplane, C′ is not
   span_ℂ σ, and the contacts at σ that are not isolated lie on the finitely many rulings of
   C′ ∩ span_ℂ σ (proof of Corollary W₄′). None of them contains ζ₀, so near ζ₀ every contact at
   σ is isolated.
2. **Many contacts at σ.** Let π_σ: ℂ⁴ → ℂ⁴/span_ℂ σ ≅ ℂ². ζ₀ is isolated in its fibre of π_σ|_{C′},
   so π_σ is finite on a neighbourhood of ζ₀ in C′, hence open there (Remmert's open mapping
   theorem). The fibre of π_σ over π_σ(2πiθ) is 2πiθ + span_ℂ σ, whose points have real part in
   span σ. So S := {ζ ∈ C′ near ζ₀ : Re ζ ∈ span σ} contains a point over π_σ(2πiθ) for every
   θ ∈ ℝ⁴ near θ₀ := Im ζ₀/2π, and ζ ↦ Im ζ mod span σ maps S onto a neighbourhood of θ₀ mod
   span σ in ℝ⁴/span σ ≅ ℝ².
3. **The dichotomy.** Near −Re ζ₀, the only lower ray in relint σ is ρ₀, and relint σ minus the
   lower rays lies in T₂ (Lemma SK(b)). If some ζ ∈ S near ζ₀ has −Re ζ ∉ ρ₀, we are in (a), by
   step 1. Otherwise Re ζ ∈ −ρ₀ for all ζ ∈ S near ζ₀.
4. **An arc.** In the second case put S′ := {ζ ∈ C′ : Re ζ = Re ζ₀}, a real semialgebraic set.
   For ζ ∈ S near ζ₀, Re ζ = λ Re ζ₀ with λ > 0 near 1, and ζ/λ ∈ S′. If ζ₀ were isolated in
   S′, every ζ ∈ S near ζ₀ would be a positive multiple of ζ₀, and the image of S in
   ℝ⁴/span σ would lie in a line, against step 2. So S′ has dimension ≥ 1 at ζ₀, and by the
   curve selection lemma it contains a real-analytic arc γ through ζ₀.
   A ruling ℂζ meets Re ζ₀ + iℝ⁴ at most once, since λ ↦ Re(λζ) is injective for ζ not a
   multiple of a real vector. So γ meets infinitely many rulings.
5. **Case (b), the projection from v.** This is the situation of step 2 of Theorem H. Let
   π: ℂ⁴ → ℂ⁴/ℂv and write γ(s) = Re ζ₀ + iη(s).
   * [π(η(s))] is not constant: otherwise γ lies in C′ ∩ span_ℂ(v, η(0)), which is finitely many
     rulings unless C′ = span_ℂ(v, η(0)); and then v ∈ C′, so ζ₀ + ℂv ⊆ C′ ∩ (ζ₀ + span_ℂ σ),
     against isolatedness. So D := π(C′) is a real cone, as in step 2 of Theorem H.
   * C′ is not a plane through v (same argument), so R(γ(s)) = ℝφ_s for all but finitely many s,
     with ker φ_s = H_s := π⁻¹(T_{y(s)}D_ℝ) (step 2 of Theorem H).
6. **ℙ(D) not a line.** The tangent lines of ℙ(D) along an arc have no common point, so
   ⋂_s H_s = ℝv, and Corollary WD₂(A) gives the points.
7. **ℙ(D) a line.** Then C′ ⊆ H ⊗ ℂ with H := π⁻¹(D_ℝ) a real hyperplane through v, and φ_s ≡ φ.
   span σ ⊄ H, since otherwise ζ₀ + span_ℂ σ ⊆ H ⊗ ℂ meets C′ in a curve; so H ∩ span σ = ℝv, and
   a 2-dimensional cone of an adapted fan inside σ at ρ₀ is not in H.
   * For X free, Corollary WD₂(B) gives the points. C′ is not a real plane: a real plane P_ℂ ∋ ζ₀
     with P ∩ span σ ⊇ ℝv would meet ζ₀ + span_ℂ σ in a line.
   * For X not free, the proof of Corollary WD₂(B) gives the points unless H = q^⊥ is rational,
     c′ is constant along γ, hence on C′, and w* is omitted on D° for every D over ρ₀ with an
     independent corner. The corner P of such a D with χ(P) = w* is dependent: an independent one
     has v_{j(P)} ∈ span σ ∩ q^⊥ = ℝv (Lemma SK(d)), which is absurd. Theorem LSD(II.a), (II.b)
     then give the points unless χ|_{D′} ≡ w* and (ν_P) fails. ∎

* In the language of §1: a pinned contact is a contact whose direction is forced onto a lower
  cone of the resolution, the case that `END_ROUCHE_GENERAL.md` §3(c) left to Theorem FK. On an
  arc the exceptions of Lemma WD are met only on a countable set, so the wall chart at the coset
  divisor always works; `num/tg_check.py` Part 2 checks it.
* So for free X, Theorem E_m together with Lemma WD and Theorem LSD reaches every isolated
  contact in a 2-dimensional cone of Trop(W), schön or not.

## 5. The local ray lemmas of `PRODUCTS_SURFACE.md` §§2f–2h (Proposition WL)

**Reading.** Fix W̃ and an adapted fan Σ with the tropical weights. *Maximal cone* means a
2-dimensional cone of Σ, *ray* a ray of Σ, *neighbour of ρ* a 2-dimensional cone of Σ at ρ, and
*balancing* is that of Trop(W) (Structure Theorem). Resolution rays (Lemma NS) are rays of Σ.

> **Proposition WL (the local ray lemmas on an snc model) [P].** Let n = 4 and W free, not
> necessarily schön. In this reading:
> * **(a)** Lemma W₄ and Corollary W₄′ hold as stated.
> * **(b)** Corollary W₆′ and its proof hold as stated, with "the two neighbours" of a resolution
>   ray ρ inside a 2-dimensional cone σ of the coarsest fan structure read as the two half-planes
>   of span σ at ρ. Lemma W₆, Proposition W₆ and Lemma W₇ do not involve W beyond the support and
>   balancing of Trop(W).
> * **(c)** Lemma W₈ holds with (ii) replaced by (ii) of Corollary WD′; equivalently, per
>   divisor, Lemma WD.
> * **(d)** Corollary W₈′ holds with "e^{−c′} omitted by s^q on Γ_ρ" replaced by (ii) of Corollary
>   WD′. For free X its second exception is void: X × W has infinitely many exponential points
>   unless C′ lies in H_ρ ⊗ ℂ and every neighbour of ρ lies in H_ρ, or C′ is a real plane.
> * **(e)** Theorems LS_W and LS_W⁺ hold at every independent corner of W̃ with χ(P) = w*, as
>   Theorem LSD(I); at a dependent corner Theorem LSD(II) replaces them.

*Proof.*
1. **(a).** Lemma W₄ uses W through (α) regular ends at the cones σ ∋ ρ₀ and (β) balancing at
   ρ₀ (step 6). For (β), balancing of Trop(W) at a ray of Σ holds for every W. For (α): in case (a)
   the contacts near ζ₀ at σ have Re ω filling an open set (the image of Im M is ℝ², step 2), and
   in case (b) the map (scaling, transverse coordinate τ) ↦ (Re w₀, Re w) ≈ (−a₀c, κcτ²/2n₀·v)
   (steps 4–5) fills an open set {Re w₀ near −a₀c, 0 < ±Re w < ε}. So in both cases the contacts
   found have −Re ζ in an open subset of relint σ, which lies in T₂ (Lemma SK(g)), and Lemma
   NS(d) gives the regular end. Corollary W₄′ uses only Lemma W₄ and Theorem E_m in relint σ.
2. **(b).** Step 1 of Corollary W₆′ is Lemma NS(c),(d). In step 2, at a resolution ray ρ inside
   a 2-dimensional cone σ of the coarsest structure, Trop(W) near ρ is the plane span σ
   (proof of Lemma SK(d)), and ν ⊥ ρ. The neighbourhood or half-space given by Lemma W₆ contains
   an open subset of span σ near Re ζ in both cases: a half-plane if ν|_{span σ} ≠ 0, all of
   span σ near Re ζ if ν ⊥ span σ. Points of it off the finitely many rays give step 1.
   Proposition W₆ assumes only a balanced fan connected through codimension one.
3. **(c).** Corollary WD′, whose proof uses Lemma SK(f) for the neighbours and Lemma WD at each
   divisor.
4. **(d).** Steps 1–3 of Corollary W₈′ do not use W. In step 3, "a neighbour off H_s" now gives,
   by Corollary WD′ and Lemma SK(f), either Theorem E_m at a σ_P with ρ ⊆ relint σ_P or a divisor
   D over ρ with (i)_D failing. Step 4 and the conclusion are Corollary WD₂: the points ζ(s) form a
   real-analytic arc of contacts over ρ on infinitely many rulings (they tend to the direction of
   ξ₀ ∉ ℝv_ρ along a non-constant curve), R(ζ(s)) = ℝφ_s with ker φ_s = H_s by step 2 there, and
   ⋂_s H_s = ℝv_ρ unless C′ ⊆ H_ρ ⊗ ℂ. So Corollary WD₂(A) applies off H_ρ, and in H_ρ (φ_s
   constant) Corollary WD₂(B) applies for free X when some neighbour of ρ is off H_ρ and C′ is not
   a real plane. Without freeness, the exception is (ii) of Corollary WD′ at the arc.
5. **(e).** Theorem LSD(I.a), (I.b) are Theorems LS_W and LS_W⁺ with the non-unimodular family;
   the corner exists by the argument at the start of §3, which replaces step 1 of Theorem LS_W
   (smoothness of Γ and the graph form at the puncture). ∎

* In (d), for free X, the exception "H_ρ rational, c′ constant, e^{−c′} omitted" of Corollary W₈′
  disappears even for schön W: Theorem LS_W⁺ (Theorem LSD(I.b)) applies at a generic point of the
  arc of contacts, which avoids the finitely many rulings of C′ in span_ℂ σ_P. The notes applied
  Theorem LS_W⁺ along arcs in Corollary H′, but not in Corollary W₈′.

## 6. The global arguments without schönness (Theorem HS)

> **Theorem HS (Theorems H and HR on an snc model) [P].** Let n = 4 and W free, not necessarily
> schön. Fix W̃ and an adapted fan Σ with the tropical weights, and read *maximal cone*, *ray*
> and *neighbour* in Σ, as in §5. Then the following hold as stated in the notes, with "Lemma
> W₈" read as Corollary WD₂ and "Theorem LS_W⁺" as Theorem LSD:
> * **(a)** Lemma H, Theorem H, Corollaries H₀, H₃, H₄, H₅, H₅⁺, H₆ and Corollary H₂
>   (`PRODUCTS_SURFACE.md` §2i);
> * **(b)** Lemmas RH, RL, LIN, and Corollary H′ for free X. For X not free, Corollary H′ holds
>   when no 2-dimensional cone of Trop(W) lies in H, except possibly when H = q^⊥ is rational,
>   c′ is constant on C′, and at every ray of H with a neighbour off H the value w* is omitted on
>   D° for every divisor D over the ray with a corner off H, and attained on D only at dependent
>   corners P = D ∩ D′ with χ|_{D′} ≡ w* at which (ν_P) fails along the arcs of Lemma RH;
> * **(c)** Lemma TB, Proposition HF, Corollary HF₁, Lemma HT, Theorem HQ, Lemma HF₂,
>   Propositions HQ₂, HQ₄ and Theorem HR (`GLOBAL_N4.md` §2).
>
> In particular, for free X, every component C′ of C along which C is generically reduced and
> which is not real gives exponential points, and so does every real C′ that is not dividing, or
> dividing with the small branches of Corollary H₄.

*Proof.* The statements use W only through the following inputs; each holds for every free W.
1. **The support.** Trop(W) is pure of dimension 2, spans ℝ⁴ and is connected through
   codimension one (Structure Theorem; Cartwright–Payne); it lies in no closed half-space
   (balancing). These give Lemmas LIN and RL, the existence of relevant directions in Corollary
   H′, step 4 of Theorem H and step 2 of Proposition HQ₂(a). Conditions such as "span σ ∩ P = 0"
   or "every maximal cone has ξ in its span" (Corollary H₂, Lemma LIN, Theorem HR step 1) depend
   only on the 2-dimensional pieces of the support, not on the fan structure.
2. **Balancing with positive integer weights.** Lemma B and Lemma L of `RI_DIM2.md` (the cycles
   c_P, c_q and the stable degree deg_P(F) > 0), Lemma TB, Proposition HF, Corollary H₆
   (integrality), Proposition HQ₂(a) step 1, Lemma RL step 2 and Theorem HR step 2 (the stars
   S_r) use a balanced fan with positive integer weights. The tropical multiplicities are such
   weights for every W. At a ray of Σ inside a plane piece of Trop(W) the two cones have equal
   weight and opposite normals, so the added rays change nothing: at such an r ∈ E in Theorem HR
   step 2, S_r is the line π(span σ) ∖ 0, as for r in the relative interior of σ.
3. **Theorem E_m in a maximal cone.** Step 1 of Theorem H, the crossing cones of Corollary H′,
   step 5 of Proposition HQ₂(b) and Proposition HQ₄(a) apply Theorem E_m at isolated contacts
   with −Re ζ in the relative interior of a 2-dimensional cone of Σ. By Lemma SK(g) these lie in
   T₂, and §4 applies. In Proposition HQ₂(b) the contact points (u + t_ρr, v) lie on a half-line
   off 0, which meets each ray of Σ at most once, so all but finitely many lie in relint σ.
4. **Lemma W₈ over a ray.** Step 2 of Theorem H applies Lemma W₈ to an infinite A_p over a ray
   ρ = ℝ₊v₀ of Σ. Its proof produces an arc γ(s) of contacts over −v₀ on infinitely many rulings
   with R(γ(s)) = ℝφ_s and, if ℙ(D) is not a line, ⋂_s ker φ_s = ⋂_s H_s = ℝv₀. That is the
   hypothesis of Corollary WD₂(A), which gives the points; ℙ(D) a line puts C′ in a real
   hyperplane, as in the notes. Proposition HQ₄(a) and Corollary H₂ reach Lemma W₈ only through
   step 2 of Theorem H. So step 3 of Theorem H (A is a finite graph whose cycles are fibres)
   holds, with the vertices p of Γ the directions of all rays of Σ.
5. **Corollary H′, rays and crossing points.** Let v be relevant and not exceptional, so the
   contacts over −v contain an arc on infinitely many points of Ẑ (Lemma RH), with R(ζ) = ℝφ off
   finitely many points (φ the conormal of H). If v lies in the relative interior of a
   2-dimensional cone of Σ crossing H, step 3 applies. If ℝ₊v is a ray of Σ with a neighbour off
   H, Corollary WD₂(B) applies for free X (C′ is not a real plane by hypothesis). This replaces
   the "Rays" and "Crossing points" bullets of the proof of Corollary H′; in particular the
   assertion there that an omitted value forces a maximal cone into H holds only at independent
   corners. For X not free, the proof of Corollary WD₂(B) and Theorem LSD(II.a), (II.b) leave
   exactly the exception stated in (b).
6. **Lemma CYL.** Theorem HR, Corollary H′ (with Lemma RL) and Corollary H₂ end in Lemma CYL
   when W is invariant under a one-dimensional subtorus. Lemma CYL, Theorem PCZ and Lemma AH
   concern free curves W′ = W/T_v and use the punctures of the normalisation of W′, so they hold
   for every free W (§7).
7. **The rest.** Lemma H, Corollaries H₀, H₃–H₅⁺, HF₁, Lemma HT, Theorem HQ, Lemma HF₂ and Lemma RH
   are statements about C′, the circle bundle and the balanced fan, and use Trop(W) only
   through 1–2.
8. **The last sentence.** A non-real C′ in no real hyperplane: Theorem H if it has no real point,
   Theorem HR if it has one (with Lemma CYL when W is T_v-invariant). In a real hyperplane:
   Corollary H′, since a non-real C′ has at most one exceptional line ℝv₀ (Lemma RH), and if
   every relevant direction lies on it, Lemma RL makes W T_{v₀}-invariant and Lemma CYL applies.
   A real non-dividing C′: Corollary H₃, and in a real hyperplane Corollary H′, as it has no
   exceptional direction (Lemma RH). A real dividing C′ with small branches: Corollary H₄. ∎

* **Where schönness entered before.** Only through steps 3–5: Theorem E_m needs a regular end at
  the contact (Lemma NS supplies it off the lower rays, Lemma PIN on them), and Lemma W₈ and
  Theorem LS_W need the boundary curves (Lemma WD, Theorem LSD). The note of `GLOBAL_N4.md` §5
  (next step 2) that "Theorem H then uses the fan refined by the resolution rays of Lemma NS" is
  correct; what it needed in addition is Lemma WD at divisors whose boundary curve is a coset,
  and Theorem LSD at dependent corners.

## 7. Rational planes and fibrations (Proposition RPS)

> **Proposition RPS (the rational-plane and fibration steps for every free W) [P].** Let n = 4,
> W ⊆ (ℂ^×)⁴ a free irreducible surface, not necessarily schön, and X × W free and rotund.
> * **(a)** Theorem KD, Proposition KD₂ and Corollaries KD₃, KD₄, KD₅ of `GLOBAL_N4.md` §4 hold
>   as stated. In particular a rigid rational plane with (E), along which C is generically
>   reduced, gives ≳ R² exponential points (Corollary KD₄).
> * **(b)** Corollary RP₂ holds with "W as in Corollary RT" replaced by "W free". In step 4(ii)
>   the boundary curve D is a divisor of an snc compactification W̃′ on which χ is a morphism.
> * **(c)** Lemmas EF, D2, D2₀, CYL, AH, FP, Corollary FP₁ and Lemma G4 hold as stated.
>
> So every rational plane Π with (E) along which C is generically reduced gives exponential
> points, for free X; and if every component of C is a rational plane and C is generically
> reduced, X × W has infinitely many exponential points.

*Proof.*
1. **(a).** Theorem KD and Proposition KD₂ use W only through a projective compactification W̄
   on which χ extends to a morphism χ̄ (the closure of the graph), the degree d of χ, the bad set
   B (the image of W̄ ∖ W, of Sing W, of the ramification and of the positive-dimensional
   fibres), and the Łojasiewicz inequality on W̄. None of these needs schönness; the remark after
   Theorem KD says so. Corollary KD₄ combines them. Corollary KD₃ adds Ax's theorem and
   o-minimality on the end of X, and Corollary KD₅ changes only the dimension of Π.
2. **(b), steps 1–4(i).** Step 1 concerns X. Steps 2, 3 and 4(i) use Corollary GG at point
   coincidences in W (interior points, with multivariable Rouché counting local degrees), Ax's
   theorem for c₁, c₂, and the components of χ′^{−1}(κ) ∩ W; no boundary.
3. **(b), step 4(ii).** Take an snc compactification W̃ and resolve the indeterminacy of χ by
   blowing up corners: at a corner χ is a monomial in (u_i, u_j) times a unit, so finitely many
   toric blow-ups of corners make it a morphism and keep the boundary snc. Call the result W̃′.
   * A boundary point p with χ̄(p) ∈ (ℂ^×)² lies on D° with q₁·v_D = q₂·v_D = 0, or at a corner
     with this for both divisors (Lemma P of `PRODUCTS_SURFACE.md` §4b, whose proof is the
     local form of Lemma NS(a)). So v_D ∈ Π.
   * Infinitely many values w*(ξ) are omitted, with disjoint fibres of boundary points, and
     there are finitely many corners and divisors; so one divisor D meets infinitely many of
     these fibres at points of D°. Then χ̄(D) is a curve meeting E_κ in infinitely many points,
     so χ′ ≡ κ on D and χ″|_D is not constant; χ″|_{D°} is regular and non-zero (Lemma SK(d)),
     with cofinite image.
   * The chart of Theorem LS₂(α) with the rational second row χ″ is set at a point γ₀ ∈ D° with
     χ″(γ₀) = w″*(ξ₀), dχ″(γ₀) ≠ 0 and κ̃(γ₀) ≠ 0. Its proof (steps 1–2 of Theorem LS₂, the
     Kronecker step of Theorem K on D°, Rouché in (u, γ)), Theorem LS₂⁺ and Proposition UD in case
     (α), and the rank-2 argument of Lemma NC(a), (b) for (ν⁺), use only the local form
     s = u^{v_D}h(u, γ) near γ₀ and the chart family there. So step 4(ii) holds on W̃′.
4. **(c).** Lemmas EF and D2 use Ax's theorem on integral curves of a line field on W and the
   tropical dimension count; Lemma D2₀ concerns the end of X and W′ ⊆ (ℂ^×)². Lemma CYL reduces
   to a free curve W′, where Theorem PCZ and Lemma AH work with the punctures of the
   normalisation of W′, and never with a compactification of W. Lemma FP uses the dlog-tangent
   lines of fibrations and Ax; Corollary FP₁ uses Lemma D2 and, in (b), the projection of the
   support of Trop(W) along Re T_ξ with Bieri–Groves. Lemma G4 uses Lemma FP's structure and the
   degree deg X̄ of ℙ(C) (Lemma CSX of `NONCI_N4.md`).
5. **The last sentence.** A rational plane with (E): Corollary KD₄ if the coincidence value is
   constant, Corollary RP₂ if it moves. If every component is a rational plane, those with (E)
   give points; those without are D2 planes (Lemma D2: r = 1 gives Lemma CYL, r = 2 gives
   C′ = R_ℂ), and by Lemma G4 not all of them have r = 2. ∎

* So the rational-plane steps of Theorem N4 (items 1, 2, 5 of `MISSING.md` §2.4, Lemma G4) never
  used schönness, except through the boundary curve in the moving-value case, which is local.

## 8. The test case n = 4 without schönness, and what is left

> **Theorem N4S (the non-real and rational-plane steps of Theorem N4 for every free W)
> [P].** Let n = 4, X ⊆ ℂ⁴ an irreducible surface that is a complete intersection with
> C = Z(F₁, F₂) of pure dimension 2, and W ⊆ (ℂ^×)⁴ a free irreducible surface, not necessarily
> schön, with X × W free and rotund. Let C′ be a component of C along which C is generically
> reduced. X × W has infinitely many exponential points if C′ is
> * **(a)** not real (with or without real points, in a real hyperplane or not); or
> * **(b)** real and not dividing; or real and dividing, with the small branches of Corollary H₄,
>   or with an isolated real point that has a transverse tangent limit plane (Corollary H₂); or
> * **(c)** a rational real plane at which (E) holds.
>
> If moreover C is generically reduced and every component of C is a rational plane, X × W has
> infinitely many exponential points. So, for C generically reduced, if X × W has no exponential
> points then every component of C is real, each is a rational plane without (E) or a real
> component of the two kinds of the residue below, and not all are rational planes.

*Proof.* (a) and (b): Theorem HS, last sentence, with Corollary H₂ from Theorem HS(a). X is free
as part of the freeness of X × W. (c) and the second sentence: Proposition RPS. The third
sentence follows: a component outside (a)–(c) is real; if it is a plane it is rational without
(E), or irrational. ∎

* **What it rests on.** Lemma NS and Theorem E_m (`END_ROUCHE_GENERAL.md`), Lemma SK, Lemma WD,
  Corollaries WD′, WD₂, Theorem LSD, Lemma PIN (this note); Theorem H and its corollaries,
  Lemmas RH, RL, LIN (`PRODUCTS_SURFACE.md` §2i), Theorem HR with Propositions HQ₂, HQ₄
  (`GLOBAL_N4.md` §2), Theorem KD, Proposition KD₂, Corollary KD₄ (§4 there), Corollary RP₂,
  Lemmas CYL, AH, D2, FP, Corollary FP₁ and Lemma G4. Gallinaro's theorem is not used.
* **Theorem N4 for non-schön W** follows from Theorem N4S and Corollary N4R of `SNC_REAL.md`,
  which gives points at the two kinds of real components left, for every free W:
  * real components with a real arc that are not planes, or are planes in no rational
    hyperplane (Corollary RT, [Gal] when s = 0), and dividing real components in a real
    hyperplane with every relevant direction exceptional (also Corollary RT);
  * irrational real planes in a rational hyperplane (Corollary RP).

  These use the real-type rows of Theorem PS (Corollary GG, Remark GG₁, Proposition LSᵢ,
  Theorems GC, LS₂(α), LS₂c, Lemma HD(c)); Theorem PSR of `SNC_REAL.md` reads them on W̃.

**The precise residue of this note.**
1. **Dependent corners for X not free.** Theorem LSD(II) leaves the case χ|_{D′} ≡ w* with (ν_P)
   failing at every admissible δ. It enters Corollary WD′(ii), Lemma PIN and Corollary H′ only
   for X not free, so not in Bays–Kirby's setting. Reason: the deleted family then lies in
   {q·y = −c′}, which is allowed when X is not free, and an iteration as in Theorem LS′ for curves
   is not written out.
2. **Single prescribed contacts.** As charts at one given contact, Theorem LSD(I.b) needs
   ζ₀ ∉ span_ℂ σ_P and (II.c) needs ζ₀ in no Π_ℂ, Π a rational plane through v in q^⊥. Reason: the
   admissible offsets then fill only lines, and the deleted family is a finite union of curves
   in X ∩ {q·y = −c′}, which freeness does not exclude. Every use in the global arguments is on
   an arc of contacts, where these conditions hold off a countable set.
3. **Density** at the points of Lemma WD, Lemma PIN and Theorem LSD is not claimed, as for Lemma W₈
   and Theorem LS_W. At the E_m points on W̃, Theorem Z_m applies by Lemma NS(d).

## 9. Example TG and the numerical checks

**Example TG (a tangency).** W := {s₃ = s₂ − 2s₁ + 1, s₄ = s₂ − s₁²}, the graph over
(a, b) = (s₁, s₂) of f := b − 2a + 1 and g := b − a². It is a free surface: no monomial in
a, b, f, g is constant. V(f) and V(g) are tangent at (1, 1) and meet nowhere else in the torus.
* *Not schön.* For w = (0, 0, w₃, w₄) with w₃, w₄ > 0, the ideal of W contains
  s₃ − s₄ − (s₁ − 1)², whose initial form is −(s₁ − 1)². So in_w(W) is the coset
  {s₁ = s₂ = 1} with multiplicity 2, not reduced.
* *An snc model near (1, 1).* In α := a − 1 and φ := b − 2a + 1, f = φ and g = φ − α². Blow up
  the tangency point twice:
  * chart A, φ = α²φ₂: s = (1 + α, 1 + 2α + α²φ₂, α²φ₂, α²(φ₂ − 1));
  * chart B, φ = φ₁²ψ, α = φ₁ψ: s = (1 + φ₁ψ, 1 + 2φ₁ψ + φ₁²ψ, φ₁²ψ, φ₁²ψ(1 − ψ)).
  The divisors are Ṽf = {φ₂ = 0} (v = e₃), Ṽg = {φ₂ = 1} (v = e₄), E₂ = {α = 0} = {φ₁ = 0}
  (v = 2(e₃ + e₄)) and Ẽ = {ψ = 0} (v = e₃ + e₄), with E₂² = −1 and Ẽ² = −2.
* *Lemma SK in this example.* The corners of E₂ are Ṽf, Ṽg (independent, index 2 each) and Ẽ
  (dependent). Star balancing at E₂: e₃ + e₄ + (e₃ + e₄) − 2(e₃ + e₄) = 0. E₂ is of coset type:
  γ_{E₂} = (1, 1, φ₂/(φ₂ − 1)) in coordinates (s₁, s₂, s₃/s₄) of O_{E₂}. Ẽ is of point type, with
  γ_Ẽ = (1, 1, 1). The ray ℝ₊(e₃ + e₄) is a lower ray inside the cone span₊(e₃, e₄) of Trop(W):
  the two independent 2-cones cone(e₃, 2(e₃ + e₄)) and cone(e₄, 2(e₃ + e₄)) only touch it.
* *An omitted value at a dependent corner.* χ := s₃/s₄ = s^q, q = e₃* − e₄*, is φ₂/(φ₂ − 1) on
  E₂, which omits 1 on E₂°; the value 1 is taken at the dependent corner E₂ ∩ Ẽ, and χ ≡ 1 on Ẽ.
  In chart B, χ = 1/(1 − ψ), so log χ = ψ·(unit): Theorem LSD(II.b), not (II.a). No 2-dimensional
  cone of Trop(W) near span(e₃, e₄) lies in q^⊥.

**`num/tg_check.py`** (output `num/tg_check.out`), 80 digits, `mpmath.findroot`.
* *Part 0.* Both charts lie on W (residual 0). Over (s₃, s₄) = (c₃t³, c₄t), t → 0, W has exactly 2
  points near (1, 1), with val(α) → 1/2 and val(φ₂) → 2, i.e. w = ½·2(e₃ + e₄) + 2e₃ = (0,0,3,1):
  the multiplicity 2 equals the index [ℤ² : ℤ·2(e₃ + e₄) + ℤe₃].
* *Part 1, Theorem E_m at the corner Ṽf ∩ E₂.* X = {ℓ·y = x₁, Q(y) + λ·y = x₂} through
  ζ₀ = 2(e₃+e₄)ω₁ + e₃ω₂ + 2πiθ, −Re ζ₀ = (0, 0, 1.8, 1.0) inside cone(e₃, e₃ + e₄); the leading
  system is non-degenerate (|det| = 9.2). For K = 10, …, 320 Newton on y = V w + log h(e^w) + 2πip,
  p = round(Kθ), converges: residuals ≤ 5·10⁻⁷⁵ on X and ≤ 8·10⁻⁷⁹ on W, |α| down to 2·10⁻⁷⁰,
  and K|y/K − ζ₀| between 4.6 and 12 (bounded, as Theorem E_m predicts; it depends on p − Kθ).
* *Part 2, Lemma WD at the coset divisor E₂, a pinned contact.* X = {n₀·y = x₁, Q(y) + λ·y = x₂}
  with n₀ = (√2, √3, 1, −1), so Re(C) ⊆ n₀^⊥ meets span(e₃, e₄) only in ℝ(e₃ + e₄): no E_m contact
  exists at that cone. At ζ₀ = 2(e₃+e₄)ω₀ + 2πiθ, θ ⊥ n₀, Re ω₀ = −0.6, the wall chart gives
  points for K = 10, …, 320 with residuals ≤ 10⁻⁷⁵, |α| = |e^w| down to 10⁻⁸³, φ₂ in a compact
  part of E₂°, and Re y/K → (0, 0, −1.193, −1.195) → −1.2(e₃ + e₄). At every point |χ(φ₂)| equals
  e^{Re x₁} to 8 digits: the limits run along a level curve of Re h on E₂°, as in step 4 of the
  proof of Lemma WD.
* *Part 3, Theorem LSD(II.b) at E₂ ∩ Ẽ.* X = {(y₃ − y₄)ℓ₁(y) = 1, Q(y) + λ·y = x₂}, free, with
  q·y → 0 = −c′, at ζ₀ = (e₃+e₄)ω₀ + 2πiθ, θ₃ = θ₄. On the coincidence branch κ₃ = κ₄, points for
  K = 10, …, 640: residuals ≤ 2·10⁻⁷⁵, |φ₁| down to 4·10⁻⁹⁶, and Kψ → 1/ℓ₁(ζ₀) =
  −0.37080 − 0.03083i (Kψ = −0.37122 − 0.03070i at K = 640), so |ψ| ≍ 1/K, k = 1.

**`num/node_check.py`** (output `num/node_check.out`), 200 digits. W := {s₁ = (s₂ − 1)(s₃ − 1),
s₄ = s₂ + s₃}. Over e₁ the boundary {s₂ = 1} ∪ {s₃ = 1} has a node at (s₂, s₃) = (1, 1), a
dependent corner of two divisors with v = e₁ (W is snc there as it stands). χ = s₂s₃/s₄ is
(1 + t)/(2 + t) and (1 + u)/(2 + u) on the two branches, so w* = 1/2 is omitted off the node,
and log(2χ) = (u + t)/2 + ⋯: Theorem LSD(II.a), with ak + bk′ = 2.
* *Variant N, X not free:* X = {y₂ + y₃ − y₄ + log 2 = 0, Q(y) + λ·y = x₂}. Points for
  K = 10, …, 320, residuals ≤ 2·10⁻¹⁹⁵, with |u| = |t| = e^{Re W/2} to 4 digits (down to 3·10⁻⁶³):
  they run into the node, both coordinates exponentially small. Freeness and (ν) play no role.
* *Variant F, X free:* q·y + log 2 = 1/ℓ₁(y). Points with Ku → 2/ℓ₁(ζ₀) = 0.5158 + 0.8098i
  (0.5179 + 0.8115i at K = 320) and |t| exponentially small (2.7·10⁻¹²³): the log-scale end of the
  same annulus.
