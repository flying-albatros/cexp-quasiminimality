# W not schön: the real-type charts and the D2 machinery on an snc compactification

The real-type charts of `PRODUCTS_SURFACE.md` and `ASSEMBLY_E2.md` for W not schön. The ray
lemmas and the global steps for non-schön W are in `NONSCHON_N4.md`. Everything here is [P]
unless marked.

**Status, stated plainly.**
* **The real-type rows of Theorem PS hold for every free irreducible surface W**, read on an
  snc compactification W̃ (§§3–5, Theorem PSR). No new residue appears in them. The key new
  statements are Lemma QR (an omitted value on W̃, including the sign statement of Lemma Q for
  the cones of Trop(W)) and Theorem GCR (Theorem GC on W̃, in a stronger form: it always
  produces a corner with the sign condition or a coincidence divisor with non-constant h_D, for
  every n, so Lemma HD(a) is no longer needed there).
* **The D2 machinery** (Lemmas EF, D2, D2₀, Propositions D2_B, D2₀⁺, Theorem RO₂, Lemma RO) holds
  for every free W (§6, Proposition TD). On a suitable W̃ there is always a divisor in R that is
  horizontal over the quotient curve W′ (Lemma OD), so "vertical boundary curves, or no rays in
  R" is not a residue item.
* **The E₂ family** (§2, Proposition TE) holds for every free W when Trop(W) is given the fan
  structure Σ̃ of the resolution (Lemma RF). The only new configurations are the old
  exceptional ones at the finitely many *interior rays* of Σ̃ (rays inside a 2-cone of
  Trop(W)), where the star is flat. They are listed after Proposition TE. In each of them the
  remaining contacts lie on the interior ray (for an arc of contacts, Lemma AR), so they belong
  to the ray-contact lemmas at resolution rays (Lemma W₈ and Corollary W₈′, which Proposition WL
  of `NONSCHON_N4.md` proves for every free W).
  Corollary W₅R is Corollary W₅ at the 2-cones of Σ̃.
* **For n = 4** (Corollary N4R): at a real component with a real arc, along which C is
  generically reduced, the conclusions of Corollaries RT, RP and RP₀ hold for every free W, X a
  free complete intersection, with the same labels as there.
* **Numerics** (`num/gcr_check.py`, §7): a free non-schön W whose closure meets a 2-dimensional
  orbit non-transversally, with an exceptional coincidence divisor E₂ of
  multiplicity 2 in the interior of a 2-cone. The corner charts of W̃ at E₂ ∩ D₁ and E₂ ∩ D₂,
  and the case-(α) chart at E₂ itself, give exponential points of a real-type X × W at the
  predicted rates, for K up to 10¹².

**Contents.** §1 setting and the resolution fan (Lemmas DB, RF). §2 the E₂ family (Proposition
TE, Lemma AR, Corollary W₅R). §3 omitted values on W̃ (Lemma QR, Lemma CR). §4 Theorem GCR. §5
the remaining real-type rows and the assembly (Theorem PSR, Corollary N4R). §6 the D2 machinery
(Proposition TD, Lemma OD). §7 numerics. §8 the residue.

## 1. Setting: an snc compactification and the resolution fan

**Notation.**
* W ⊆ T := (ℂ^×)ⁿ is an irreducible surface, free unless said otherwise. For v ∈ ℤⁿ ∖ 0,
  T_v is the image of t ↦ t^v; for a rational subspace P, T_P is the subtorus with cocharacter
  lattice P ∩ ℤⁿ. The characters of T/T_v are the s^m with m·v = 0.
* W̃ ⊇ W is a smooth complete surface whose boundary W̃ ∖ W is a simple normal crossings divisor
  with components E (the *divisors*). It exists by resolution of singularities (Lemma NS of
  `END_ROUCHE_GENERAL.md`). We may blow up W̃ further at boundary points; the result is again
  such a compactification, and we use this freedom below.
* v_E := (ord_E s₁, …, ord_E s_n) ∈ ℤⁿ, possibly non-primitive. E° := E minus the other
  divisors. A *crossing* is a point of E ∩ E′; E(P) denotes the other divisor through a
  crossing P of E. For I a set of divisors with E_I := ⋂_{E∈I} E ≠ ∅, σ_I := cone(v_E : E ∈ I).
* Near a point of E°, s = u^{v_E}g(u, w) with g a unit and E = {u = 0}; near a crossing
  P = E ∩ E′, s = u^{v_E}u′^{v_{E′}}g with g a unit (Lemma NS(a)). The map
  γ_E: E° → T/T_{v_E}, γ_E := [g(0, ·)], does not depend on the choice of u. E is
  **horizontal** if γ_E is not constant and **vertical** if it is.
* Σ₀ is the fan structure on Trop(W) that the notes use ("the rays and maximal cones of
  Trop(W)"); its 2-cones are called the 2-cones of Trop(W). By Lemma NS(b),
  Trop(W) = ⋃ σ_I.
* An **interior direction** is a ray ℝ₊w contained in the relative interior of a 2-cone σ₀ of
  Σ₀ such that w lies in the relative interior of no 2-dimensional σ_I. There are finitely
  many: such a w lies on a boundary ray of a 2-dimensional σ_I or in a σ_I of dimension 1,
  and there are finitely many of these rays.
* The **resolution fan** Σ̃ is Σ₀ with each 2-cone subdivided along its interior directions.
  Its rays are the rays of Σ₀ and the **interior rays**. Each 2-cone of Σ̃ lies in one 2-cone of
  Σ₀, and carries its weight.

For schön W one may take W̃ := W̄, the tropical compactification for a unimodular fan, and then
Σ̃ = Σ₀ has no interior rays: every 2-cone of the fan is some σ_I.

> **Lemma DB (divisor balancing) [P].** Let E be a divisor of W̃.
> * **(a)** For every m ∈ ℤⁿ, Σ_P (m·v_{E(P)}) + (m·v_E)(E·E) = 0, the sum over the crossings
>   P of E. So Σ_P v_{E(P)} = −(E·E)·v_E.
> * **(b)** If m·v_E = 0, then γ_E^m extends to a rational function on E with divisor
>   Σ_P (m·v_{E(P)})[P].
> * **(c)** E is vertical iff v_{E(P)} ∈ ℝv_E for every crossing P of E.

*Proof.*
1. **(a)** s^m is a unit on W, so its divisor on W̃ is Σ_{E′}(m·v_{E′})E′. A principal divisor has
   degree 0 on the complete curve E, since O(div s^m) is trivial. By snc, E′ ≠ E meets E
   transversally in its crossings with E, so E′·E is their number.
2. **(b)** Near a crossing P, s^m = u^{m·v_E}u′^{m·v_{E′}}g = u′^{m·v_{E′}}g, and u′ restricts to
   a local coordinate of E at P, by transversality. So γ_E^m = (u′^{m·v_{E′}}g)|_E has order
   m·v_{E′} at P. On E° it is the unit g^m(0, ·).
3. **(c)** γ_E is constant iff γ_E^m is constant for every m ⊥ v_E. A rational function on the
   complete curve E is constant iff it has no zeros or poles. By (b) this says m·v_{E(P)} = 0
   for every P and every m ⊥ v_E, that is, v_{E(P)} ∈ ℝv_E. ∎

> **Lemma RF (the resolution fan) [P].** Let W be free, and W̃, Σ₀, Σ̃ as above ((a), (b) and
> (e) do not use freeness).
> * **(a)** v_E ≠ 0 for every divisor E. If v_E lies in the relative interior of a 2-cone σ₀
>   of Σ₀, then every divisor meeting E has v_{E′} ∈ span σ₀, and γ_E takes its values in one
>   coset of the 1-dimensional torus T_{span σ₀}/T_{v_E}.
> * **(b)** Every point x of the relative interior of a 2-cone τ of Σ̃ lies in the relative
>   interior of a 2-dimensional σ_I, I = {E, E′} with E ∩ E′ ≠ ∅ and v_E, v_{E′} independent.
> * **(c) Regular ends.** Let ζ₀ be a contact with −Re ζ₀ in the relative interior of a 2-cone
>   τ of Σ̃, an isolated root of F(V_τω + 2πiθ₀) = 0. Then Theorem E_m applies at ζ₀, at a
>   point of E ∩ E′ as in (b), and Theorem Z_m applies under its own hypotheses.
> * **(d)** Σ̃ with these weights is balanced. Its graph of rays and 2-cones is connected. Its
>   rays span ℝⁿ, and Trop(W) lies in no closed half-space {r ≥ 0}, r ∈ ℝⁿ ∖ 0.
> * **(e) Interior rays.** Let ℝ₊w ⊆ relint σ₀ be an interior ray. Its star in Σ̃ is two
>   2-cones cone(w, a), cone(w, b) with a, b ∈ span σ₀ on opposite sides of ℝw (a *flat star*).
>   Some horizontal divisor E has v_E ∈ ℝ₊w, and it meets divisors whose vectors lie on both
>   sides of ℝw in span σ₀.

*Proof.*
1. **v_E ≠ 0.** Otherwise every s_j is a unit at the generic point of E. Then s is a morphism
   from a neighbourhood U of a generic p ∈ E to T. As s is the identity on the dense U ∩ W and
   W is closed in T, s(U) ⊆ W. So ι∘s: U → W̃ (ι the inclusion of W) and the inclusion U → W̃
   agree on U ∩ W. W̃ is separated and U reduced, so they agree on U, and p = ι(s(p)) ∈ W, a
   contradiction.
2. **(a), the neighbours.** Let E′ meet E. By Lemma NS(b), cone(v_E, v_{E′}) ⊆ Trop(W).
   * Near v_E, Trop(W) is contained in σ₀. Indeed, a cone σ′ of Σ₀ meets σ₀ in a common face;
     if σ′ contained points converging to v_E, then v_E ∈ σ′ ∩ σ₀, a proper face of σ₀ unless
     σ′ ⊆ σ₀, against v_E ∈ relint σ₀.
   * So v_E + εv_{E′} ∈ σ₀ for small ε > 0, and v_{E′} ∈ span σ₀.
3. **(a), the coset.** For m ⊥ span σ₀, Lemma DB(b) gives γ_E^m a divisor
   Σ_P(m·v_{E(P)})[P] = 0. So γ_E^m is constant on E. Hence γ_E maps into one fibre of
   T/T_{v_E} → T/T_{span σ₀}, which is a coset of T_{span σ₀}/T_{v_E}.
4. **(b)** x is not an interior direction, since relint τ meets no ray of Σ̃. So by definition
   x ∈ relint σ_I for a 2-dimensional σ_I. A surface with snc boundary has no triple points, so
   |I| = 2, and dim σ_I = 2 makes the two vectors independent.
5. **(c)** Take I = {E, E′} as in (b) for x := −Re ζ₀, and V_I := (v_E | v_{E′}). It has the
   same span as V_τ, so V_I = V_τA with A ∈ GL₂(ℝ). The root of F(V_Iω′ + 2πiθ₀) = 0 at ζ₀ is
   ω′ = A^{−1}ω₀, isolated, and Re ω′ lies in the open negative orthant iff
   −Re ζ₀ ∈ relint σ_I. Lemma NS(d) then gives Theorems E_m and Z_m at a point of E ∩ E′.
6. **(d), balancing and connectivity.** Trop(W) with its weights is balanced for Σ₀. At an
   interior ray the two adjacent 2-cones lie in one plane, carry the same weight, and have
   opposite primitive normal vectors modulo ℝw, so balancing holds there too. Trop(W) is
   connected through codimension one (Cartwright–Payne, *Connectivity of tropicalizations*,
   2012), and subdividing a 2-cone along a ray keeps the graph connected.
7. **(d), spanning and half-spaces.** If Trop(W) ⊆ {r ≥ 0} for some r ∈ ℝⁿ ∖ 0, the linear
   forms that are ≥ 0 on Trop(W) form the dual of the rational polyhedral cone generated by
   Trop(W). It is a non-zero rational polyhedral cone, so it contains some m ∈ ℤⁿ ∖ 0. Then s^m
   has order m·v_E ≥ 0 along every divisor (v_E ∈ Trop(W) by Lemma NS(b)), so it is regular on
   the complete normal surface W̃, hence constant, against freeness. A rational hyperplane
   containing Trop(W) gives such an m with both signs, so the rays span ℝⁿ (the span of a
   rational fan is rational).
8. **(e), the star.** The cones of Σ̃ containing w are the two pieces of σ₀ next to ℝ₊w.
9. **(e), the divisor.** Take a small open sector of σ₀ next to ℝ₊w, on one side, containing
   no other ray of Σ̃ and meeting no σ_I of dimension 1. Its points lie in relative interiors of
   2-dimensional σ_I (step 4), finitely many of them; one of them, σ_I, contains points of the
   sector converging to w. So w ∈ σ_I, but w ∉ relint σ_I, so w lies on a boundary ray:
   I = {E, E′} with v_E ∈ ℝ₊w and v_{E′} on that side. By Lemma DB(c), E is horizontal. By
   Lemma DB(a) and step 2, the vectors v_{E(P)} lie in span σ₀ and sum to a multiple of w, so
   some of them lie on the other side of ℝw as well. ∎

* **What the interior rays are.** An interior ray w carries horizontal divisors E, whose γ_E is
  a finite map of E onto the closure of a coset ℂ^× of T_{span σ₀}/T_{v_E} (Lemma RF(a)), and
  possibly vertical ones. If W̃ dominates a tropical compactification W̄, these are exceptional
  curves over a point of W̄ ∩ O_{σ₀} at which W̄ is singular or not transverse to O_{σ₀}.
* **What Σ̃ replaces.** In every statement of `PRODUCTS_SURFACE.md` that says "W schön" in order
  to have a regular end at a maximal cone, Lemma RF(c) supplies it at the 2-cones of Σ̃. Lemma
  RF(d) supplies the tropical facts the proofs use: balancing at a ray, connectivity, spanning,
  and no half-space.

## 2. The E₂ family for free W (Proposition TE, Lemma AR)

> **Proposition TE (the E₂ family on the resolution fan) [P].** Let W be free, and W̃, Σ̃ as in
> §1. In Lemmas E₂, E₂′, E₂X, E₂ρ, E₂τ, E₂τ⁺, E₂τ′, E₂β, E₂κ, E₂κ⁺, E₂π, E₂π′, E₂χ, TC and
> Theorem E₂ of `PRODUCTS_SURFACE.md`, delete "W schön" and "regular for W" (or "W has a
> regular end along σ"), read "ray of Trop(W)" as "ray of Σ̃", and "maximal cone of Trop(W)"
> as "2-cone of Σ̃". Then each statement holds, with its proof.

*Proof.* The proofs use W and Trop(W) only through the following facts, each of which holds for
Σ̃.
* **(T1) Regular ends.** An isolated root of F(V_σω + 2πiθ) = 0 with Re ω in the open negative
  orthant, at a maximal cone σ, gives Theorem E_m, and Theorem Z_m under its hypotheses (Lemma
  E₂ step 4, and every lemma that cites it). For a 2-cone of Σ̃ this is Lemma RF(c).
* **(T2) Balancing at a ray**, paired with a linear form vanishing on the ray: Lemma E₂ρ step 6,
  Lemma E₂π step 7, Lemma E₂π′ step 5; and the push-forward by π_T with weights
  m_σ|det(π_T|_{span σ})|, which balancing makes a constant-degree fan on ℝ² (Lemma E₂τ step 4,
  used by Lemmas E₂τ⁺(c), E₂κ(b), E₂κ⁺). Lemma RF(d).
* **(T3) Connectivity through codimension one** (Theorem E₂(b), Lemmas EI, E₂ρ(c)) and **(T4)**
  the rays span ℝⁿ and Trop(W) lies in no closed half-space (Theorem E₂(b), Lemma EI). Lemma
  RF(d).
* **(T5)** In Lemma E₂X, a component Γ of a generic level curve of s^{r′} on W has
  Trop(Γ) ⊆ Trop(W) ∩ r′^⊥, which holds for every W; and, when r′ vanishes on no ray of Σ̃,
  Trop(W) ∩ r′^⊥ is 0 and one ray in the relative interior of each 2-cone of Σ̃ where r′ changes
  sign. Steps 2–5 there then use only Γ and W.
* **(T6)** In Lemma TC, π_*Trop(W) is a balanced fan (T2), and the contact is read at a 2-cone
  of Σ̃.
* **(T7)** Isolatedness of a contact (step 2 of Lemma E₂′, step 1 of Lemma E₂β, step 5 of Lemma
  E₂χ via the proof of Corollary W₄′) is a statement about C′ and span_ℂ σ alone.

Nothing else about W enters: the computations of Re ω are in C′ and its Puiseux data. ∎

**What is new: the interior rays.** A 2-cone σ₀ of Σ₀ is a union of 2-cones of Σ̃. So a contact
with −Re ζ ∈ relint σ₀ that avoids the interior rays already satisfies (T1). The only new
exceptional configurations are those of the original statements at the finitely many interior
rays ρ = ℝ₊w ⊆ relint σ₀. There the star is flat: two neighbours a, b ∈ P := span σ₀ on opposite
sides of ℝw (Lemma RF(e)). Write T_ℝ, H_ρ, j₀(ϵ), j_b as in Lemmas E₂τ, E₂π, E₂π′, and note that
a cone σ ⊆ σ₀ is usable in those lemmas only if span σ₀ ∩ T_ℝ = 0 (or T_B ∩ span_ℂ σ₀ = 0), in
particular ξ₀ ∉ P.
* **r vanishing on ρ (Theorem E₂(b), Lemma E₂X).** If r ⊥ P, r vanishes on the rays of σ₀ too,
  an old exception. Otherwise r changes sign across ρ inside P, so r·a and r·b have opposite
  signs, and the conclusion of Lemma E₂ρ(c) holds at ρ with v₊, v₋ ∈ {a, b}. What is left is
  (q-deg) at ρ: q(w) = 0 or w ∈ ℝξ₀.
* **q(w) = 0 at an interior zero ray (Lemma E₂ρ, then E₂π).** (H) holds with H_ρ = r^⊥, and
  P ⊄ r^⊥, so a neighbour lies off H_ρ and Lemma E₂π(b) gives contacts unless j₀(ϵ) = ∞ for the
  half-branches with j₁ < ∞, that is, unless the half-branch of π_ρ(B) is real (Lemma E₂π(c)).
* **A leading direction on π_T(w) (Lemmas E₂τ⁺, E₂τ′, E₂κ, E₂κ⁺).** By Lemma E₂π: if P ⊄ H_ρ,
  contacts exist unless the projected half-branch from [w] is real. If P ⊆ H_ρ the star is flat
  in the sense of Lemma E₂π′, and its exception "every neighbour in span(ξ₀, w)" means ξ₀ ∈ P,
  which excludes σ₀ from the start; so only j_b = j₀ and the degenerate case of step 3 of Lemma
  E₂π′ are left.
* **The crossing of Lemma E₂χ on an interior ray.** If x₀ ∈ ℝ₊w, the contacts ζ(s) of Lemma E₂χ
  form a real-analytic arc with −Re ζ(s) = sx₀ + O(s³). The functions s ↦ det_P(Re ζ(s), w) are
  real-analytic, so either −Re ζ(s) ∉ ℝw for all small s ≠ 0, and (T1) holds at a 2-cone of Σ̃
  next to ρ, or the whole arc lies on ℝw. By Lemma AR below the second case needs the projection
  of ℙ(C′) from [w] to be non-birational onto its image.
* **Lemma TC (n ≥ 5).** If Re w′ lies on π of an interior ray, a generic linear position moves it
  off the finitely many such rays, as in the remark after Lemma NS. For n = 4, Lemma E₂β
  replaces Lemma TC.

So, at interior rays, the residue of the E₂ family consists of real projected half-branches, flat
stars with j_b = j₀ (or the step-3 degeneracy of Lemma E₂π′), and arcs of contacts on the ray.
These are the exceptions that `ASSEMBLY_E2.md` §3a lists at rays with a flat star, now also at
the interior rays. In each case the contacts that remain lie on the ray ℝ₊w: they are wall
contacts at a resolution ray, the subject of Lemma W₈ and Corollary W₈′ at resolution rays
(Proposition WL(c), (d) of `NONSCHON_N4.md`).

> **Lemma AR (an arc of contacts on one ray) [P].** Let n = 4, C′ an irreducible component of
> the cone C, and w ∈ ℝ⁴ ∖ 0. Let ζ: (0, ε) → C′ be continuous, with Re ζ(s) ∈ ℝw, ζ(s) not a
> complex multiple of a real vector, and [ζ(s)] ∈ ℙ³ taking infinitely many values. Let
> π_w: ℙ³ ⇢ ℙ² be the projection from [w]. Then π_w(ℙ(C̄′)) = π_w(ℙ(C′)). If C′ is real, the map
> π_w: ℙ(C′) ⇢ π_w(ℙ(C′)) is not birational.

*Proof.*
* Write ζ(s) = a(s)w + iη(s) with a(s) ∈ ℝ and η(s) ∈ ℝ⁴. If η(s) ∈ ℝw, ζ(s) ∈ ℂw is a multiple
  of a real vector; so η(s) ∉ ℝw. Then ζ(s) and ζ̄(s) = a(s)w − iη(s) are independent, since
  span_ℂ(w, η(s)) has dimension 2, so [ζ(s)] ≠ [ζ̄(s)]. Both lie on the line through [w] and
  [η(s)], so π_w[ζ(s)] = π_w[ζ̄(s)] = π_w[η(s)].
* If the points π_w[ζ(s)] are finitely many, infinitely many [ζ(s)] lie on one line through [w],
  which is then ℙ(C′). So C′ = span_ℂ(w, η(s₀)) is a real plane, C̄′ = C′, and π_w maps ℙ(C′) to
  a point: both claims hold.
* Otherwise the irreducible curves π_w(ℙ(C′)) and π_w(ℙ(C̄′)) share infinitely many points, so
  they are equal. If C′ is real, ζ̄(s) ∈ C′, and π_w identifies the distinct points [ζ(s)] and
  [ζ̄(s)] of ℙ(C′) for infinitely many values of [ζ(s)]. A birational map from a curve onto its
  image is injective off a finite set (on the normalisation it is an isomorphism off the
  preimage of the singular points). So π_w is not birational on ℙ(C′). ∎

* **For C′ not real** the condition is that of Lemma E₂π(c): C̄′ ⊆ C′ + ℂw. **For C′ real** it
  says that ℙ(C′) lies on a cone with vertex [w] over a plane curve, with degree ≥ 2 onto it: for
  instance C′ in a real hyperplane through w, or ℙ(C′) on a quadric cone with vertex [w]. Both
  are closed conditions on (C′, w), and there are finitely many interior rays.

> **Corollary W₅R (Corollary W₅ at the 2-cones of Σ̃) [P].** Let n = 4, W free, schön or not,
> and C′ a component of C along which C is generically reduced, with or without real points.
> Suppose some contact ζ ∈ C′, not a multiple of a real vector, has −Re ζ ∈ relint τ for a
> 2-cone τ of Σ̃, and is isolated: C′ does not lie in a hyperplane containing span_ℂ τ and ζ, and
> ζ lies on no ruling of C′ inside span_ℂ τ. Then C′ gives exponential points of X × W, Zariski
> dense by Theorem Z_m when X is free.

*Proof.* As in the proof of Corollary W₄′ for a contact in a maximal cone, the two conditions
make ζ an isolated root of F(V_τω + 2πiθ) = 0 with Re ω in the open negative orthant; they
concern only C′ and span_ℂ τ ((T7) above). The end of W along τ is regular (Lemma RF(c)), so
Theorem E_m gives the points and Theorem Z_m their density. ∎

* **Ray contacts.** Corollary W₅ also counts contacts on rays that are not degenerate in the
  sense of Corollary W₄′. For W not schön that part rests on Lemma W₄ and Corollary W₄′ at the
  rays of Σ̃, which Proposition WL(a) of `NONSCHON_N4.md` gives. At an interior ray the star is
  flat, so the last alternative of Lemma W₄(b), "every neighbour of v₀ in n₀^⊥", reads
  P ⊆ n₀^⊥.

## 3. An omitted value on W̃ (Lemmas QR and CR)

The setting is that of §3 of `PRODUCTS_SURFACE.md`: χ := s^q with q ∈ ℤⁿ primitive, and a value
w* ∈ ℂ^× that χ omits on W. A **coincidence divisor** is a divisor D of W̃ with q·v_D = 0 and
γ_D^q ≡ w*, that is, χ ≡ w* on D. For schön W and W̃ = W̄ these are the coincidence curves of
Lemma B.

> **Lemma QR (an omitted value on an snc compactification) [P].** Let W ⊆ T be an irreducible
> surface (free or not), W̃ an snc compactification, q ∈ ℤⁿ, and suppose χ = s^q omits w* ∈ ℂ^×
> on W.
> * **(a)** No crossing E ∩ E′ of W̃ has (q·v_E)(q·v_{E′}) < 0. So χ extends to a morphism
>   χ̃: W̃ → ℙ¹.
> * **(b)** If χ is not constant on W, χ̃^{−1}(w*) is non-empty and is the union of the
>   coincidence divisors. Every divisor E that meets a coincidence divisor D has q·v_E = 0. At a
>   crossing P = D ∩ E, χ − w* = u_D^ku_E^{k′}κ̂ with κ̂(P) ≠ 0, k ≥ 1, k′ ≥ 0, and k′ > 0 iff E
>   is a coincidence divisor. Near points of D°, χ = w*(1 + κ(γ)u^k + O(u^{k+1})) with κ
>   without zeros on D°.
> * **(c)** q changes sign strictly on no 2-cone of Trop(W): every 2-cone of Σ₀, and so every
>   2-cone of Σ̃, lies in {q ≥ 0} or in {q ≤ 0}.
> * **(d)** If a coincidence divisor D has v_D in the relative interior of a 2-cone σ₀ of Σ₀,
>   then σ₀ ⊆ q^⊥.

(a)–(c) are the three bullets of Lemma Q, for every W. (b) contains Lemma B (on W̃), Lemma C
at every crossing of W̃, and the first bullet of Lemma HD.

*Proof.*
1. **(a)** Let P = E ∩ E′ with q·v_E = a > 0 > q·v_{E′} = −b, and coordinates (u, u′) at P with
   χ = u^au′^{−b}g, g(P) ≠ 0. Fix a small ε ≠ 0. On |u| = δ, |u^ag(u, ε)| ≥ δ^a min|g| >
   |w*||ε|^b for ε small, so by Rouché u^ag(u, ε) = w*ε^b has a roots in |u| < δ, all non-zero.
   At such a root (u, ε) lies on no divisor, so in W, and χ = w* there: a contradiction.
   * χ is a rational function on the smooth surface W̃. Near a boundary point it is a unit
     times u^{q·v_E}, or u^{q·v_E}u′^{q·v_{E′}} at a crossing, and a unit on W. Its
     indeterminacy points are therefore crossings with strictly opposite signs, and there are
     none.
2. **(b)** A non-constant morphism from the irreducible complete surface W̃ to ℙ¹ is onto, with
   fibres of pure dimension 1. The fibre over w* misses W, so it is a union of divisors D with
   χ̃|_D ≡ w*; then q·v_D = 0 (otherwise χ̃|_D ≡ 0 or ∞) and γ_D^q ≡ w*.
   * At a crossing P = D ∩ E, χ = u_E^{q·v_E}g, and χ|_D ≡ w* ∈ ℂ^× forces q·v_E = 0.
   * The zero set of χ − w* near P lies in the boundary, so in D ∪ E. Hence
     χ − w* = u_D^ku_E^{k′}κ̂ with κ̂(P) ≠ 0, and k′ > 0 iff χ ≡ w* on E. The same argument at a
     point of D° shows that κ has no zeros there.
3. **(c), an isogeny.** Suppose q changes sign strictly on a 2-cone σ₀ of Σ₀. The zero ray of q
   on σ₀ lies in relint σ₀. Take a rational cone σ = cone(v₁, v₂) with v₁, v₂ primitive,
   relint σ ⊆ relint σ₀, and q·v₁ > 0 > q·v₂. Complete v₁, v₂ to a basis v₁, v₂, e₃′, …, e_n′ of
   a sublattice N₀ ⊆ ℤⁿ of finite index. The induced homomorphism φ: T₀ := N₀ ⊗ ℂ^× → T is
   onto, with finite kernel, and in the coordinates (u₁, u₂, τ₃, …, τ_n) of T₀ for this basis,
   χ∘φ = u₁^au₂^{−b}τ^c with a := q·v₁ > 0, b := −q·v₂ > 0, c_k := q·e_k′.
   * φ^{−1}(W) → W is a finite étale cover. The kernel of φ permutes its irreducible components
     transitively, so each component W₀ maps onto W. χ∘φ omits w* on W₀.
   * Trop(W₀) = Trop(W) in N₀ ⊗ ℝ = ℝⁿ: every real valuation of ℂ(W) extends to the finite
     extension ℂ(W₀), restrictions of valuations of ℂ(W₀) are valuations of ℂ(W), and
     ν(φ(s₀)) = ν(s₀) under this identification (Bieri–Groves). So Σ₀ is a fan structure on
     Trop(W₀) too.
4. **(c), the corner.** In N₀, σ is the cone of the first two basis vectors, so it is a cone of
   the fan of X′ := (ℙ¹)ⁿ, whose chart U_σ ≅ ℂ²_{u₁,u₂} × (ℂ^×)^{n−2} contains O_σ = {u = 0}.
   Let W̄₀ be the closure of W₀ in X′, and W̃₀ → W̄₀ a resolution with snc boundary.
   * *W̄₀ ∩ O_σ is finite.* For a valuation ν with vector v := ν(s₀), the centre on X′ lies in
     U_σ iff ν ≥ 0 on the characters of σ^∨, that is, iff v ∈ σ, and then in O_σ iff ν > 0 on
     those of σ^∨ ∖ σ^⊥, that is, iff v ∈ relint σ. If W̄₀ ∩ O_σ contained a curve, a divisor
     E of W̃₀ would map onto it, with v_E ∈ relint σ ⊆ relint σ₀. The map E → O_σ ≅ T₀/T_{span σ}
     is given by the γ_E^m with m ⊥ span σ, which are constant by Lemma RF(a) for W₀. So E maps
     to a point, a contradiction. The other points of the boundary of W̃₀ map to finitely many
     points.
   * *It is not empty.* By Lemma NS(b),(c) for W̃₀, some crossing P of W̃₀ has a
     2-dimensional σ_I meeting relint σ in a 2-dimensional set. A monomial valuation at P with
     vector in relint σ ∩ relint σ_I has its centre at P on W̃₀, hence at the image P₀ of P on
     W̄₀, and that centre lies in O_σ.
5. **(c), a local cover.** Near P₀ the projection p := (u₁, u₂): W̄₀ ∩ U_σ → ℂ² has P₀ isolated in
   its fibre over 0, so it is finite near P₀. Let Y be an irreducible component of the germ
   (W̄₀, P₀); it has dimension 2. A finite holomorphic map from an irreducible 2-dimensional germ
   to (ℂ², 0) is open (Remmert's open mapping theorem), so p(Y) contains a polydisc Δ_δ², and,
   shrinking Y, |τ^c/τ(P₀)^c − 1| < 1/2 on Y.
   * Fix ε ≠ 0. The curve Y ∩ {u₂ = ε} maps finitely onto the disc |u₁| < δ; take a component
     that maps onto it, and its normalisation Ỹ, with the proper map u₁: Ỹ → Δ_δ. Fix r < δ off
     the finitely many branch values' moduli, and put Ỹ_r := u₁^{−1}(|u₁| ≤ r), a compact
     bordered Riemann surface.
   * On f := χ∘φ = u₁^aε^{−b}τ^c, |f| ≥ r^a|ε|^{−b}|τ(P₀)^c|/2 on ∂Ỹ_r, which is > |w*| once ε is
     small. By the argument principle on Ỹ_r, f − w* has as many zeros in Ỹ_r as f, and f
     vanishes at the points over u₁ = 0. So f = w* somewhere on Ỹ_r, at a point with u₁ ≠ 0
     (as f ≠ 0 there) and u₂ = ε ≠ 0. That point lies in the open torus orbit, so in W₀, and
     χ = w* at its image in W: a contradiction.
   * The 2-cones of Σ̃ lie in those of Σ₀.
6. **(d)** By (c), q ≥ 0 or q ≤ 0 on σ₀. A linear form of one sign on σ₀ that vanishes at
   v_D ∈ relint σ₀ vanishes on span σ₀. ∎

* **Compared with the proof of Lemma Q.** There, toric blow-ups at a regular corner produced an
  exceptional curve on which χ is a non-constant monomial. For non-schön W the corner of W̄
  over σ₀ can be singular or non-transverse, and then the curves over the zero ray of q in W̃
  can be vertical, or meet coincidence divisors exactly where χ = w* (step 2). Step 5 avoids
  the resolution: it only uses that W̄ covers a neighbourhood of the corner in the (u₁, u₂)-plane.
* **Consequence for (T2).** Lemma QR(c) restores, for every W, the statement used after Lemma
  E₂ρ and in Theorem PS: with w* omitted, the rays in q^⊥ carry every sign change of q, and by
  (d) these are rays of Σ₀, or interior rays of a 2-cone inside q^⊥.

> **Lemma CR (the coincidence data on W̃) [P].** In the setting of §3 of `PRODUCTS_SURFACE.md`
> (ξ₀, (E), s = 1, w* omitted), let W be free, W̃ an snc compactification and D a coincidence
> divisor. Define, as for a coincidence curve, h_D := L₂′·log g(0, γ) on the universal cover of
> D°, λ := L₂′·v_D, and Θ := κe^{−kh_D/λ} when λ ≠ 0. At a crossing P put λ_P := L₂′·v_{E(P)}
> and let k_P be the order of χ − w* along E(P).
> * **(a) Lemma HD(a), (b)** hold verbatim, with the crossings of D as its corners: h_D (case
>   (α)) is constant iff λ_P = 0 at every crossing iff L₂′ ∈ ℂR_D, and then rank R_D ≥ 3; Θ
>   (case (β)) is constant iff kλ_P = k_Pλ at every crossing iff (−kL₂′/λ, 1) ∈ ℂR̂_D, and
>   then rank R_D ≥ 2.
> * **(b) Lemma HD(c) for n = 4.** If D is horizontal, h_D is never constant in case (α), and
>   Θ is constant in case (β) only if γ_D(D°) is dense in a coset of a 1-dimensional subtorus of
>   T/T_{v_D}; then every v_{E(P)} lies in one plane through v_D. If D is vertical, h_D is
>   constant (in case (α)) and Θ = κ·const.
> * **(c) Lemma HD(d)** holds verbatim, except that "V ≠ 0 if D embeds in O_ρ" becomes "V ≠ 0
>   if the map ẑ of its proof is not constant", which holds if D is horizontal or κ is not
>   constant.
> * **(d) Lemma DD and Corollary BC.** k_D·(D·D) = −Σ_P k_P, so D·D ≤ 0, with equality iff no
>   other coincidence divisor meets D; and Σ_P v_{E(P)} = −(D·D)·v_D.

*Proof.*
* **(a)** The proof of Lemma HD uses: that κ has no zeros on D° (Lemma QR(b)); the change of
  transversal coordinate, which is local; the residues at the corners, which use the local form
  s = u_D^{v_D}u_E^{v_E}g at a crossing (Lemma NS(a)), so h_D = λ_P log u_E + (holomorphic) and
  κ = κ̂(0, u_E)u_E^{k_P} with κ̂(P) ≠ 0 (Lemma QR(b)); and the map
  ẑ: D° → (ℂ^×)^n given by the s^μ(χ/w* − 1)^m with μ·v_D + mk = 0, which restrict to units on
  D°, together with the fact that a rational function on the complete curve D without zeros
  or poles is constant. The rank bounds are linear algebra with s = 1. None of this uses
  schönness.
* **(b)** In Lemma HD(c) the embedding D ⊆ O_ρ is used only to know that the image of D in
  T/T_{v_D} is a curve, which is what "D horizontal" says. That image lies in a coset of the
  subtorus cut out by R_D, of dimension n − 1 − rank R_D ≥ 1, so rank R_D ≤ 2 for n = 4. This
  excludes case (a) of (a), and in case (b) forces rank R_D = 2, a coset T_u of dimension 1.
  The valuation vectors of the punctures of the curve γ_D(D°) are the images of the v_{E(P)}
  in ℝⁿ/ℝv_D (Lemma DB(b)) and lie in the tropicalisation ℝū of the coset, so
  v_{E(P)} ∈ span(v_D, u). If D is vertical, γ_D is constant, so h_D is constant and
  Θ = κe^{−kh_D/λ} is a constant multiple of κ.
* **(c)** In the proof of Lemma HD(d) the embedding is used only to say that the image of ẑ is a
  curve, so that rank R̂_D ≤ n − 1. ẑ determines γ_D (take m = 0) and κ (on D, the function
  s^μ(χ/w* − 1)^m restricts to γ_D^μκ^m), so its image is a curve if either is not constant.
* **(d)** t := χ/w* − 1 is a morphism W̃ → ℙ¹ by Lemma QR(a). It has no zeros or poles on W.
  Its zero divisor is Σ k_E·E over the coincidence divisors E, and its poles lie on divisors
  with q·v_E < 0, which do not meet D by Lemma QR(b). Restricting div t to D, where its degree
  is 0, gives k_D(D·D) + Σ_P k_P = 0, as the crossings are transverse. The second identity is
  Lemma DB(a). ∎

* So the constancy degeneracies of Lemma HD are, for non-schön W, those of schön W at
  horizontal coincidence divisors, plus vertical coincidence divisors, where h_D is always
  constant. Theorem GCR below never needs a vertical one.

## 4. Good corners on W̃ (Theorem GCR)

Theorem GC found, in case (γ), a corner with the sign condition or a coincidence curve D with
r·v_D = 0, and needed Lemma HD(a) (n = 4, D in its orbit) to know that h_D is not constant at
that D. On W̃ the same resolution argument, run with the value of the second character,
produces a non-degenerate D directly, for every n and every free W.

> **Theorem GCR (good corners or a non-degenerate coincidence divisor) [P].** Assume the
> setting of §3 of `PRODUCTS_SURFACE.md`: a smooth real point ξ₀, (E) for L(ξ₀), s = 1, and w*
> omitted. Assume case (γ): L₂′ ≡ a·r modulo q, with r ∈ ℝⁿ and a ∈ ℂ^×. Let W be free and W̃
> an snc compactification. Then at least one of the following holds:
> * **(i)** some crossing P = D ∩ E of W̃, with D a coincidence divisor, has
>   (r·v_D)(r·v_E) < 0;
> * **(ii)** some coincidence divisor D has r·v_D = 0 and a crossing P with r·v_{E(P)} ≠ 0.
>
> In case (i), Theorem LS₂c applies at P (its (CC) is the sign condition), given (ν), or (ν⁺)
> through Theorem LS₂⁺ and Proposition UD. In case (ii), D is in case (α) of Theorem LS₂, h_D is
> not constant, and the Kronecker condition of Theorem LS₂(α) holds at a point γ₀ ∈ D° with
> h_D′(γ₀) ≠ 0; so Theorem LS₂(α) applies at D, given (ν), or (ν⁺) through Theorem LS₂⁺ and
> Proposition UD. No condition on n, on D·D or on the position of D is needed.

*Proof.*
1. **(E) means r ∉ N_q** (step 1 of Theorem GC), where
   N_q := {r ∈ ℝⁿ : dlog s^q ∧ (r·dlog s) ≡ 0 on W}, a linear subspace. This step does not use
   the compactification.
2. **Rational r.** Let r ∈ ℤⁿ ∖ N_q. Then Ψ := (s^q, s^r): W → (ℂ^×)² has rank 2 somewhere, so
   it is dominant.
   * By Lemma QR(a), χ = s^q is a morphism W̃ → ℙ¹. The indeterminacy points of s^r on W̃ are
     crossings with (r·v_E)(r·v_{E′}) < 0. Let π: Ŵ → W̃ be a sequence of blow-ups over these
     points that makes s^r∘π a morphism; π is an isomorphism elsewhere. Then
     Ψ̂ := (χ∘π, s^r∘π): Ŵ → ℙ¹ × ℙ¹ is proper with dense image, hence onto.
   * Let S be the finite set of the constant values of s^r on those coincidence divisors D with
     r·v_D = 0 on which s^r is constant, and let c ∈ ℂ^× ∖ S. Take x ∈ Ψ̂^{−1}(w*, c) and
     P := π(x). As w* is omitted, P ∉ W, and P lies on a coincidence divisor D (Lemma QR(b)).
   * If P is an indeterminacy point of s^r, it is a crossing D ∩ E with (r·v_D)(r·v_E) < 0:
     this is (i).
   * Otherwise s^r(P) = c ∈ ℂ^×. Near P, s^r is a unit times u_D^{r·v_D}, times u_E^{r·v_E} if
     P is a crossing; a finite non-zero determinate value forces r·v_D = 0, and r·v_E = 0.
     So s^r|_D takes the value c, and as c ∉ S, s^r|_D = γ_D^r is not constant. By Lemma DB(b)
     some crossing of D has r·v_{E(P)} ≠ 0: this is (ii).
3. **Real r.** Let 𝒮 be the set of r ∈ ℝⁿ for which neither (i) nor (ii) holds. Whether r ∈ 𝒮
   depends only on the signs of the numbers r·v_E, E running over the divisors. So 𝒮 is a union
   of cells of the arrangement of the rational hyperplanes v_E^⊥. A non-empty cell is a
   relatively open convex cone in a rational subspace (the intersection of the v_E^⊥ on which
   it vanishes), so its rational points are dense in it. By step 2 they lie in N_q, which is
   closed. So 𝒮 ⊆ N_q. As r = r(ξ₀) ∉ N_q by step 1, (i) or (ii) holds.
4. **Case (i).** ζ := λ/λ′ = (r·v_D)/(r·v_E) is real and negative, and λ′ = a(r·v_E) ≠ 0. So
   Λ = k − k′ζ > 0, and both inequalities of (CC) hold (Theorem LS₂c, last bullet). The corner
   chart uses only the local form of W at P (Lemma NS(a)) and Lemma QR(b) in place of Lemma C.
5. **Case (ii), h_D.** L₂′·v_D = a(r·v_D) = 0, which is case (α). On D, q·log γ_D is constant,
   as γ_D^q ≡ w*, so h_D = a·r·log γ_D + const on the universal cover of D°. By Lemma DB(b),
   f := Re(h_D/a) = r·log|γ_D| + const is harmonic on D°, with f = (r·v_{E(P)})log|u_E| + O(1)
   at a crossing P. At a crossing with r·v_{E(P)} ≠ 0, f is unbounded, so h_D is not constant.
6. **Case (ii), the Kronecker condition.** Since s = 1, the closure G of
   L₂′·(q^⊥ ∩ ℤⁿ) = a·r·(q^⊥ ∩ ℤⁿ) is the whole line aℝ: a discrete closure would make r a real
   multiple of a rational vector modulo q, and the row space rational (s = 2). Write
   L₂′ = ar + bq. The closure of the coset L₂′·{p : q·p = −j₀} is then the line aℝ − bj₀, so
   the condition of Theorem LS₂(α) reads f(γ₀) = c* for one real constant c* (fixed by c″, j₀
   and b). Let D′ be D minus the crossings with r·v_{E(P)} ≠ 0. On D′, f extends harmonically
   across the other crossings and tends to ±∞ at each puncture. By Lemma DB(a),
   Σ_P r·v_{E(P)} = −(D·D)(r·v_D) = 0, so both signs occur, and f: D′ → ℝ is proper and onto.
   Its level set f = c* is non-empty and, f being harmonic and not
   constant, a real-analytic curve, so it contains infinitely many points. The critical points
   of f and the crossings are isolated, so the level set contains a point γ₀ ∈ D° with
   dh_D(γ₀) ≠ 0. That is the Kronecker point.
7. **Case (ii), the chart.** The proof of Theorem LS₂(α) uses the local form
   s = u^{v_D}g(u, γ) near γ₀ ∈ D° (Lemma NS(a)), with any v_D ∈ ℤⁿ ∖ 0, the expansion
   χ = w*(1 + κu^k + …) with κ(γ₀) ≠ 0 (Lemma QR(b)), the Kronecker condition, and
   h_D′(γ₀) ≠ 0 for Rouché in γ. All hold. ∎

* **What changes.** In the real-type row "s = 1, w* omitted" of Theorem PS and of Definition
  G₂, the condition "h_D non-constant (automatic for n = 4 and schön W, Lemma HD(a))" is now
  automatic for every n and every free W: Theorem GCR chooses the coincidence divisor. What is
  left there is (ν⁺) (Lemma NC) and nothing else.
* **The Kronecker condition in the remark after Theorem GC.** Its discrete case does not occur
  for s = 1 (step 6). So the remark needs no winding argument: a point of the right level set
  suffices.
* **Which divisors occur.** D in (i) or (ii) can be a horizontal divisor over a ray of Σ₀ with
  v_D non-primitive (W̄ tangent to O_ρ along D), the strict transform of a singular boundary
  curve (D not embedded in O_ρ), or an exceptional curve over a corner of W̄ whose vector lies
  in the interior of a 2-cone σ₀ ⊆ q^⊥ (Lemma QR(d)). A vertical divisor never occurs in (ii),
  by Lemma DB(c). `num/gcr_check.py` (§7) has the third kind, with v_D = 2(e₁ + e₂).
* **Theorem GC for schön W** is the case W̃ = W̄, with (ii) in place of "r·v_D = 0". So the
  remark after Theorem GC, and Lemma HD(a) in Corollaries RT, RP and RP₀, are no longer needed
  for existence.

## 5. The real-type rows for every free W (Theorem PSR, Corollary N4R)

> **Theorem PSR (the real-type rows of Theorem PS for free W) [P; Gal where marked].** Let
> X = {Φ₁ = x₁, Φ₂ = x₂} ⊆ ℂⁿ be a complete intersection of dimension n − 2 and W ⊆ (ℂ^×)ⁿ a free
> irreducible surface, schön or not, with X × W rotund. Let ξ₀ be a smooth real point of C of
> real type (dim R(ξ₀) = 2). Then X × W has infinitely many exponential points in each of the
> following cases.
>
> | Case at ξ₀ | Chart | Conditions |
> |---|---|---|
> | s = 0 | Corollary GG [Gal] | (E) |
> | s = 1, w* attained | Corollary GG [Gal]; without Gallinaro, Remark GG₁ or Proposition LSᵢ | (E);
> h_F non-constant on a component F of χ^{−1}(w*), and (ν⁺) for LSᵢ | | s = 1, w* omitted (case γ) |
> Theorem GCR, then Theorem LS₂c at a crossing of W̃ or Theorem LS₂(α) at a coincidence divisor of
> W̃ | (E), (ν⁺) | | s = 2, w* attained | Corollary GG | (E) | | s = 2, w* omitted | Theorem BC₂ on
> an snc compactification Ŵ on which χ = (s^{q₁}, s^{q₂}) is a morphism | its transversality
> conditions, read on Ŵ | | (E) fails | Lemmas EF and CYL (r = 1), Proposition D2_B, Theorem RO₂ at
> a divisor of W̃ in R (§6) | as in `PRODUCTS_SURFACE.md` §2d |
>
> (ν⁺) holds at the generic real points of a real-type component for free X (Lemma NC(c)), and
> (ν) may replace it, with (u-dom) not needed (Proposition UD; ζ is real in case (γ)). The E_m
> rows of Theorem PS and the lemmas of §§2a–2b, 2g hold in the reading of §2 below.

*Proof.* Row by row; for each, the inputs that concern W.
1. **Corollary GG.** For a product, the limit fibre T₁(ξ₀) of Theorem GK is W itself, and
   condition (a) holds at its smooth points. Proposition BR defines B from W, χ and a closed
   Z ⊊ W. So Corollary GG, with Proposition BR(c), does not involve a compactification.
2. **Remark GG₁ and Proposition LSᵢ.** Both work on a curve F ⊆ χ^{−1}(w*) ∩ W: Lemma H of
   `KRONECKER.md` on F, with the punctures of F itself, and the residue argument on the
   completion of F; and, for LSᵢ, the local form χ = w*(1 + κt^k + …) at a generic point of F,
   in W. None uses a compactification of W.
3. **s = 1, w* omitted.** Theorem GCR. Its charts are those of Theorems LS₂c and LS₂(α), whose
   proofs use only the local form of W̃ at the chart point and the data of Lemma QR(b). The
   cancellation statements (Theorem LS₂⁺, Propositions UD and UD_c) are local in the same way:
   they use κ ≠ 0 on D° and κ̂(P) ≠ 0 at a crossing, which Lemma QR(b) gives.
4. **Lemma NC.** Step 1 uses q·V = 0 on the chart family and q·log h(x) = log w* on the
   boundary: Lemma QR(b) at a coincidence divisor or crossing of W̃, and Lemma P for BC₂. Steps
   2–4 are unchanged. So (a)–(c) hold, with v_D in place of v_ρ in the list of exceptional
   directions.
5. **s = 2, w* omitted.** In the setting of §4b, blow up W̃ at the indeterminacy points of the
   two characters; these are crossings, so the result Ŵ is again an snc compactification, and
   χ̂: Ŵ → (ℙ¹)² is proper and onto. Lemma P and the proof of Theorem BC₂ use the local form at
   a point P of χ̂^{−1}(w*): a generic boundary point or a crossing of Ŵ, both regular in the
   sense of Lemma NS(a). Proposition BC₂ᵢ works on a curve inside W.
6. **(E) failing.** §6 below. ∎

* **What changed.** Only the row "s = 1, w* omitted": h_D non-constant is no longer a
  condition (Theorem GCR), and its charts live on W̃ rather than on W̄.
* **The s = 2 row for n = 4.** The components with s = 2 on an open set of real points are
  rational planes (the remark after Corollary KD₅ of `GLOBAL_N4.md`); for them the rows above
  are superseded by Corollaries KD₄ and RP₂ (Proposition RPS of `NONSCHON_N4.md` for free W).
  Theorem BC₂ is not needed for
  Theorem N4.

> **Corollary N4R (real components for n = 4, W not schön) [P; Gal in (a) off rational
> hyperplanes].** Let n = 4, X ⊆ ℂ⁴ a complete intersection, W ⊆ (ℂ^×)⁴ an irreducible surface,
> with X × W free and rotund (so X and W are free). Let C′ be a real component of C, along
> which C is generically reduced, whose real locus contains an arc.
> * **(a)** (Corollary RT.) If C′ is not a plane, or is a plane in no rational hyperplane,
>   X × W has infinitely many exponential points. Gallinaro's theorem is used only when C′ lies
>   in no rational hyperplane.
> * **(b)** (Corollary RP.) If C′ = Q_ℂ with Q an irrational real plane in a rational
>   hyperplane, X × W has infinitely many exponential points, without Gallinaro's theorem.
> * **(c)** (Corollary RP₀.) The conclusion of Corollary RP₀ holds at a smooth real point of real
>   type with s = 1 of any component, with the exceptional directions ξ₀ ∈ ℝv_D (D a
>   coincidence divisor of W̃) and ξ₀ ∈ ℝ(v_D − ζv_E) at a crossing D ∩ E with ζ real.
>
> So for n = 4 a real component with a real arc can be bad only if it is a rational real plane,
> as for schön W.

*Proof.*
1. **(a).** Run the proof of Corollary RT.
   * Step 1 (the generic s) and step 2 ((E) failing on an arc: Lemma D2 gives r = 1, and Lemma
     CYL applies) do not involve W̄.
   * Step 3, s = 0: Corollary GG (Theorem PSR, step 1). s = 1, w* attained: Remark GG₁ or
     Proposition LSᵢ (step 2 there), with (ν⁺) from Lemma NC. s = 1, w* omitted: Theorem GCR, in
     place of Theorem GC and Lemma HD(c).
   * *One chart on a subarc.* Along an open arc J of real points with (E) and the generic s,
     the real normal r(ξ) is real-analytic, and so are the finitely many functions ξ ↦ r(ξ)·v_E.
     Each is identically zero on J or has isolated zeros there. On a subarc J′ where none of the
     latter vanishes, the sign vector (sign r(ξ)·v_E)_E is constant, so the alternative of
     Theorem GCR, (i) at one crossing or (ii) at one divisor, is the same at every ξ ∈ J′. Lemma
     NC(c) on J′ then gives a point of J′ with (ν⁺) at that chart, as X is free.
   * *Constant data* in step 3 of Corollary RT concerns h_F for attained values, on curves in
     W; its argument is unchanged.
2. **(b).** Run the proof of Corollary RP. Steps 1–3 use Lemmas D2, CYL, NC(c), Remark GG₁ and
   the finiteness of the T_{v₀}-cosets in W; none involves W̄. Step 4 is Theorem GCR. In step 5,
   Lemma FC uses the closure of W in ℙ¹ × O, not a tropical compactification, and gives a curve
   D ⊆ O_ρ with χ ≡ w* on it. At a generic point of D the normalisation of that closure is
   smooth, with s = u^{kv₀}g(u, γ), k ≥ 1 (Lemma B). As D is a curve in O_ρ, the rank argument of
   Lemma CR(b) gives rank R_D ≤ 2, so h_D is not constant (Lemma CR(a)). The Kronecker
   condition is a level set of Re h_D, as in step 6 of Theorem GCR (G is dense in its line,
   s = 1), and the point γ₀ can be chosen off the finitely many zeros of κ on D°. Then the proof
   of Theorem LS₂(α) applies, as in step 5 of Corollary RP.
3. **(c).** The proof of Corollary RP₀ uses Lemmas EF and CYL, Theorem GC (now GCR), Remark GG₁,
   Proposition LSᵢ, Lemma FC (as in (b)) and Lemma NC(b) (Theorem PSR, step 4). ∎

* **What is left at real components for n = 4.** Real components without a real arc are not
  dividing, and Corollary H₃ with Corollary H′ settles them for free X; those belong to Theorem H
  and its corollaries, which Theorem HS of `NONSCHON_N4.md` gives for every free W. Rational
  real planes are the D2 planes (items 2 and 5 of `MISSING.md` §2.4, Lemma G4) and the planes
  with (E) (Corollaries KD₄ and RP₂). The real-type rows add nothing to this list.

## 6. The D2 machinery for free W (Proposition TD, Lemma OD)

Notation of `PRODUCTS_SURFACE.md` §2d: (E) fails on an open set of real points of a component
C′, Lemma D2 gives a rational R of dimension r ≥ 1 with W fibred by curves in T_R-cosets over
the free curve W′ := closure of [π](W), and C′ + R_ℂ = C′.

> **Lemma OD (a divisor in R over the base curve) [P].** In this setting, let W̃ be an snc
> compactification of W on which [π] extends to a morphism f: W̃ → W̄′, W̄′ the smooth completion
> of the normalisation of W′. (Such a W̃ exists: blow up the finitely many points of
> indeterminacy.) Then some divisor E of W̃ has v_E ∈ R ∖ 0 and is **horizontal over W′**:
> f|_E is not constant, so f maps E onto W̄′. For such an E the vectors π(v_{E(P)}), over the
> crossings P of E, span ℝ^{n−r}.

*Proof.*
1. **Fibres reach the boundary.** For w′ ∈ W′ generic, f^{−1}(w′) is a complete curve that
   contains the closure of the fibre W_{w′}, a closed curve in a coset of T_R, hence affine and
   not complete. So f^{−1}(w′) meets the boundary. Each crossing lies in one fibre, so for
   generic w′ these boundary points lie in the E° of divisors E not contained in a fibre.
2. **v_E ∈ R.** For m ⊥ R the character s^m is f^*(s′^m), and s′^m is a unit near w′ ∈ W′. So
   ord_E s^m = 0 at such a point x ∈ E°, for every m ⊥ R, that is, v_E ∈ (R^⊥)^⊥ = R ⊗ ℝ; and
   v_E ≠ 0 (Lemma RF(a)). Also f(x) = w′.
3. **Horizontal.** Finitely many divisors occur, and each generic w′ is the image of a point of
   one of them. So some E has f|_E non-constant, and f(E) = W̄′.
4. **Spanning.** A puncture Q ∈ W̄′ ∖ W′ has preimages on E, at points where some s′^m, m ⊥ R,
   has a zero or a pole; these are crossings P (Lemma DB(b)). There
   m·v_{E(P)} = ord_P(γ_E^m) = e_P·ord_Q(s′^m), with e_P the ramification index of f|_E. So
   π(v_{E(P)}) = e_P·val_Q, val_Q the valuation vector of Q. These span ℝ^{n−r}: otherwise some
   m ≠ 0 kills every val_Q, and s′^m has no zeros or poles on W̄′, so it is constant, against
   freeness of W′. ∎

> **Proposition TD (the D2 machinery for free W) [P].** Let W be free, schön or not.
> * **(a)** Lemmas EF, D2 and D2₀, and Propositions D2_B and D2₀⁺ (with the degenerate cases
>   after it) hold as stated, with their proofs.
> * **(b)** Theorem RO₂ holds with D_ρ replaced by a divisor E of an snc compactification W̃
>   with v := v_E ∈ R ∖ 0 (v_E need not be primitive), D_ρ° by E°, its corners by the crossings
>   of E, and ζ_η := 2πiξ₀ + ηv_E.
> * **(c)** Lemma RO holds for such an E, with the vectors Lv_{E(P)} over its crossings in place
>   of the Lv_{ρ′}. Its spanning hypothesis holds when E is horizontal over W′ and L = L′∘π.
> * **(d)** So, by Lemma OD, Theorem RO₂ and Lemma RO always have a divisor to run on: "rays of
>   R whose boundary curves are vertical, or the absence of rays in R" is not an obstruction,
>   for schön W either.

*Proof.*
1. **(a).** Lemma EF is Ax's theorem on an integral curve of a line field on W. Lemma D2 adds
   Baire's theorem and rotundity. Proposition D2_B applies Theorems PC and PCZ to X′ × W′ and to
   the fibres X_{y′} × W_{e^{y′}}, products with free curves, with Chevalley's theorem. Lemma D2₀
   uses the expansion of X near C′ = R_ℂ and that W′ is closed in (ℂ^×)². Proposition D2₀⁺ uses a
   local equation G(s′, s_R) of W over a neighbourhood of w′₀ in W′, a Laurent polynomial in s_R,
   and the Ax–Lindemann theorem. None of these involves a compactification of W.
2. **(b).** Near a point of E°, s = u^{v_E}g(u, w) with g a unit (Lemma NS(a)), so
   y = 2πip + Kηv_E + log g(e^{Kη}, w) lies in exp⁻¹(W). Lv_E = 0 as v_E ∈ R, so
   h_E(w) := L log g(0, w) is well defined on the universal cover of E°, and C′ + ℂv_E = C′
   (Lemma D2(b)). Steps 1–5 of Theorem RO₂ use exactly these facts, with v_E for v.
3. **(c).** At a crossing P, s = u^{v_E}u′^{v_{E(P)}}g, so h_E = (log u′)Lv_{E(P)} + (holomorphic
   in u′), and going round P adds 2πiLv_{E(P)}: the tentacles. Lemma DB(a) gives
   Σ_P Lv_{E(P)} = −(E·E)Lv_E = 0: the balancing. The rest of the proof concerns the function
   h_E on E°. If E is horizontal over W′, Lemma OD gives the spanning of the π(v_{E(P)}), hence
   of the Lv_{E(P)} = L′π(v_{E(P)}), as L′ is onto ℝ² in the real case.
4. **(d).** Lemma OD. For schön W, take W̃ to be a blow-up of the tropical compactification at
   the base points of [π]; E may then be an exceptional curve, with v_E in the interior of a
   2-cone of Trop(W) meeting R in a line. ∎

* **What is left of D2**, for every free W: c̃ constant along the R-orbits (Lemma D2₀ and
  Proposition D2₀⁺: for n = 4 empty components unless e^{−b₀} ∈ W′, and then points outside
  the degenerate case of coset fibres in the zero direction, by Corollary PN₁ of
  `MULT_PLANES.md`);
  non-affine c̃ without a root of the limit system; hyperplane fibres in case B; density at RO₂
  points. "Vertical boundary curves" is no longer on the list. c̃ depends on the direction v_E
  only through the scaling η ↦ η·|v_E|/|v|, so the choice of E does not matter for the first
  item.

## 7. Numerics: an exceptional coincidence divisor (`num/gcr_check.py`) [N]

`num/gcr_check.py` (mpmath at 80 digits, sympy), output `num/gcr_check.out`.
* **W.** W = {s₁ = (s₃ − c)² + s₂, s₄ = 1 + s₁} ⊆ (ℂ^×)⁴, c = 0.8 + 0.3i, the graph of a map of
  the (s₂, s₃)-plane. It is free: s^m restricted to W has divisor Σ m_i·{f_i = 0} with
  f = (s₂ + (s₃ − c)², s₂, s₃, 1 + s₂ + (s₃ − c)²) pairwise non-associate irreducibles of
  ℂ[s₂, s₃], so it is constant only for m = 0. Part 0 computes a
  Gröbner basis of W̄ ∩ {s₁ = s₂ = 0}: the ideal (s₁, s₂, (s₃ − c)², s₄ − 1), of length 2. So the
  closure of W meets the orbit of σ = cone(e₁, e₂) non-transversally, and W is not schön: the
  boundary curves D₁ = {s₁ = 0} and D₂ = {s₂ = 0} are tangent at P₀ = (0, 0, c, 1).
* **W̃.** Two blow-ups at P₀ give an snc compactification with chart s = (z²(1 + w), z²w, c + z,
  1 + z²(1 + w)) near the second exceptional curve E₂ = {z = 0}, v_{E₂} = 2(e₁ + e₂) ∈ relint σ,
  and crossings E₂ ∩ D₁ = {w = −1}, E₂ ∩ D₂ = {w = 0}. The first exceptional curve E₁ is
  vertical with v_{E₁} = e₁ + e₂. So ℝ₊(e₁ + e₂) is an interior ray of Σ̃ (Lemma RF(e)).
* **The omitted value.** χ = s₄ omits w* = 1 on W, and χ − 1 = s₁ = z²(1 + w). So D₁, E₁
  (k = 1) and E₂ (k = 2) are coincidence divisors (Lemma QR(b)). E₂ is exceptional and lies over
  the interior of the 2-cone σ.
* **X.** Φ₁ = y₄ℓ(y) + c₁, ℓ = y₁ + 0.6y₂ + 0.9y₃, and Φ₂ = y₁² + y₂² − y₃² + 0.35y₁y₄ + m·y + c₂,
  with c₁, c₂, m fixed complex and real numbers. Then C′ = {y₄ = 0, y₁² + y₂² = y₃²} is a real
  quadric cone in q^⊥, q = e₄. At ξ₀ = (−t, 1, √(1 + t²), 0), t > 0, it is of real type with
  s = 1, case (γ), real normal r = (−2t, 2, −2√(1 + t²), −0.35t), so r·v_{D₁} = −2t,
  r·v_{E₂} = 4(1 − t), r·v_{D₂} = 2.
* **Predictions of Theorem GCR.** For t < 1 the corner D₁ ∩ E₂ has (r·v_{D₁})(r·v_{E₂}) < 0:
  alternative (i), Theorem LS₂c, with |1 + w| ≍ K^{−(1−t)} and |z| ≍ K^{−t/2}. For t > 1 the
  corner E₂ ∩ D₂: |z| ≍ K^{−1/2}, |w| ≍ K^{−(t−1)}. For t = 1, r·v_{E₂} = 0 and E₂ has crossings
  with r·v_{E(P)} ≠ 0: alternative (ii), Theorem LS₂(α) at E₂, with z → 0 and w on the level set
  f = c* of f = r·log|γ_{E₂}| = 2 log|w/(1 + w)| + const, that is |w/(1 + w)| = A₂/A₁. Here
  A₁ = |c₁|/(2π|ℓ(ξ₀)|) = lim |s₁|K and A₂ = A₁^t exp(−(r₃ log|c| + m·ξ₀)/r₂) = lim |s₂|K^t,
  from the two rows of the system.
* **Method.** On the sheet p = round(Kξ₀) with p₄ = 0 (the coincidence branch), unknowns
  (log s₁, log s₂) and z = ±√(s₁ − s₂); Newton from the leading-order prediction, first for the
  model with s₃ = c, then for the full system y = Log s + 2πip. Residuals of Φ and of the
  equations of W are below 10⁻⁵⁵ throughout.

| t | chart | quantity | predicted | K = 10⁴ | K = 10⁸ | K = 10¹² (two points) |
|---|---|---|---|---|---|---|
| 1/2 | D₁ ∩ E₂ | \|1 + w\|K^{1/2} | 0.3526313 | 0.329, 0.376 | 0.3513, 0.3540 | 0.35251, 0.35275 |
| 1/2 | | \|z\|K^{1/4} | 0.5735287 | 0.594, 0.556 | 0.5746, 0.5724 | 0.57363, 0.57343 |
| 1 | E₂, case (α) | \|w/(1 + w)\| | 0.9964064 | 1.0004, 0.9929 | 0.99647, 0.99634 | 0.9964066, 0.9964061 |
| 2 | E₂ ∩ D₂ | \|z\|K^{1/2} | 0.4577192 | 0.457670 | 0.45771919 | 0.45771919 |
| 2 | | \|w\|K | 0.2106492 | 0.2137, 0.2087 | 0.21067, 0.21062 | 0.2106494, 0.2106489 |

* **What it shows.** Each sheet with p₄ = 0 and |p − Kξ₀| bounded carries two exponential points
  near P₀ (z and −z, the multiplicity 2 of the tangency), at the corner or divisor of W̃ that
  Theorem GCR selects, at the predicted rates and with the predicted constants. The two points
  differ at relative order |z|, from the term z in s₃ = c + z. Six sheets at t = 1/2, K = 10⁸,
  all give two points with |1 + w|K^{1/2} within 1% of the limit. For t = 1 the point w moves
  along the level curve |w/(1 + w)| = A₂/A₁ as K changes (w = −0.50 − 0.48i at K = 10⁸,
  −0.47 − 2.94i at K = 10¹²), as the Kronecker condition on a level set of Re h_{E₂} predicts.
* **Control.** On sheets with p₄ = 1, Newton from the analogous start does not converge (K = 10⁴,
  10⁸). This is weak evidence only: it shows that the start is not near a root, not that there is
  none.
* **What it does not test.** The proofs of Theorems LS₂c and LS₂(α) (Rouché on the chart), and
  the case where no corner has the sign condition, which by Theorem GCR does not occur.

## 8. The residue

For W not schön, the statements of this note leave the following, each a precise condition.
Items 1 and 2 are new; 3 and 4 are the old items, shortened.
1. **Interior-ray configurations of the E₂ family** (§2). At an interior ray ρ = ℝ₊w of Σ̃,
   inside a 2-cone σ₀ of Trop(W) with P = span σ₀ and ξ₀ ∉ P, the E₂ family fails to give a chart
   only if
   * (q-deg) holds at ρ (q(w) = 0 or w ∈ ℝξ₀) and the projected half-branch from [w] is real
     (Lemma E₂π(c), j₀ = ∞); or
   * P ⊆ H_ρ and j_b = j₀, or the degenerate case of step 3 of Lemma E₂π′; or
   * the contacts of Lemma E₂χ form an arc on ℝw, which by Lemma AR needs C̄′ ⊆ C′ + ℂw, or, for
     C′ real, π_w: ℙ(C′) ⇢ ℙ² not birational onto its image.

   These are closed conditions on (C′, w), at finitely many directions w fixed by W. In each
   case the contacts that remain lie on ρ, so they fall under Lemma W₈ and Corollary W₈′ at
   resolution rays (Proposition WL of `NONSCHON_N4.md`). Theorem N4 does not use the E₂ family:
   Theorems H, HR and their corollaries reach points through Theorem E_m and Lemma W₈ (Theorem
   HS there), and Corollary N4R does not use it at real components with a real arc.
2. **Ray contacts in Corollary W₅**: Lemma W₄ and Corollary W₄′ at the rays of Σ̃ hold by
   Proposition WL(a) of `NONSCHON_N4.md`. Contacts in the relative interior of 2-cones of Σ̃ are
   Corollary W₅R.
3. **D2, for every free W**: c̃ constant along the R-orbits, in the degenerate cases of
   Proposition D2₀⁺ (coset fibres in the zero direction); non-affine c̃ without a root; density at
   RO₂ points. (Theorems QA and QB of `STRUCTURE_QUOTIENT.md` hold for every free W, and settle
   existence when C = m·Π_ℂ.) Vertical boundary curves and the absence of rays in R are not
   obstructions (Lemma OD, Proposition TD(d)).
4. **s = 2, w* omitted**: the transversality conditions of Theorem BC₂, read on Ŵ. For n = 4
   these components are rational planes, treated by Corollaries KD₄ and RP₂, so this is not
   needed for Theorem N4.

**Real-type rows.** Theorem PSR adds nothing to this list: the real-type rows hold for every free
W with the same conditions as for schön W, and the row "s = 1, w* omitted" with fewer (h_D
non-constant is automatic, by Theorem GCR, for every n).

**For the n = 4 test case** (X a free complete intersection, C generically reduced), the
hypothesis "W schön" is not needed at real components with a real arc (Corollary N4R). With
Theorem N4S of `NONSCHON_N4.md` for the other components, it is not needed at all: Theorem N4 of
`GLOBAL_N4.md` holds for every free W.
