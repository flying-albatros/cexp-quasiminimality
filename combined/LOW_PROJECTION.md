# The range 2 ≤ dim π₁(V) ≤ n/2: reduction to a real-algebraic intersection problem

**Summary.**
* **Why this range is different.** Here X = π₁(V) generically has **no real directions at
  infinity**. So the Kronecker mechanism of `KRONECKER.md` and `GENERAL_V.md` is unavailable,
  and every far-out point of X has |Re y| ≥ c|y|.
* **Lemma O.** It follows that exponential points can escape to infinity **only** on the
  exponential scale.
* **Theorem R.** For products this makes EAC, in its "infinitely many points" form, *equivalent*
  (up to a non-degeneracy condition) to a statement in real algebraic geometry:
  > the real part Re(C_X) of the asymptotic cone of X meets the tropical fan of the fibres.
* **Proved.**
  * Theorem RB: real parts of complex cones meet every complementary real subspace.
  * Theorem OD: in the top case dim π₁ = n/2, an asymptotic cone of **odd degree** has
    Re(C_X) = ℝⁿ, so EAC holds for all such products with tropically regular fibres.
* **Even degree.** There Re(C_X) genuinely misses directions.
  * *Update:* for **dim π₁ = 2**, Conjecture RI is now proved in its weak form, Re(C_X) ∩ Σ ≠ {0},
    for **every n ≥ 4 and every degree** (`RI_DIM2.md`, Theorem A).
  * Strong contact holds generically. For n = 4 it holds under a local condition on C_X alone.
  * For **dim π₁ ≥ 3**: weak RI is proved when W is a complete intersection with
    full-dimensional Newton polytopes, in every degree (`RI_HIGHER.md`, Theorem MA,
    potential theory).
  * Extended (`RI_NONCI.md`) to W = W₂ ∩ generic hypersurfaces, with W₂ of codimension 2.
  * Open: degenerate contact, and dim π₁ ≥ 3 with Trop W outside the class of
    `RI_NONCI.md` §6.
* **So EAC in this range comes down to Conjecture RI (§5).** If RI is false for one free rotund
  product, then EAC fails, and so does Zilber's conjecture ℂ_exp ≅ 𝔹 (not, by itself,
  quasiminimality).

All proofs are at paper level and none is machine-checked. The numerics are in
`num/realpart/` (§7).

---

## 1. Setting and why the earlier mechanisms are absent

* **Notation.** V ⊆ ℂⁿ × (ℂ^×)ⁿ, with k := dim π₁(V) and e := n − k the fibre dimension. In this
  range k ≤ n/2 ≤ e. X := closure of π₁(V), and C_X ⊆ ℂⁿ is its asymptotic cone: the limits of
  t·y with y ∈ X and t → 0⁺. C_X is a complex algebraic cone of dimension k.
* **Real directions at infinity.** These are nonzero points of C_X ∩ iℝⁿ (equivalently of
  C_X ∩ ℝⁿ, since C_X is a complex cone).
  * They are cut out by 2(n − k) real equations on ℝⁿ, of expected dimension 2k − n ≤ 0.
  * So for k ≤ n/2, **C_X ∩ iℝⁿ = {0} on an open dense set of coefficients**.
  * The exception is X with real structure, e.g. defined over ℝ. That case is covered by
    `GENERAL_V.md` (GK3).
* **Consequence.** If C_X ∩ iℝⁿ = {0}, compactness of the unit sphere of C_X gives c > 0 with
  |Re ζ| ≥ c|ζ| on C_X. Since y/|y| approaches the unit sphere of C_X as |y| → ∞, this gives
  |Re y| ≥ (c − o(1))|y| on X.
  * There is no bounded-real-part (Kronecker) regime and no logarithmic regime.
  * |e^y| is exponentially large or small in the direction Re y.

## 2. The obstruction, and the reduction

> **Lemma O (products).** Let X × W ⊆ ℂⁿ × (ℂ^×)ⁿ with C_X ∩ iℝⁿ = {0}, and let Σ := Trop(W).
> If (y_j) are exponential points with |y_j| → ∞, then every accumulation point of
> Re y_j/|Re y_j| lies in Re(C_X) ∩ Σ ∩ S^{n−1}. In particular, **if Re(C_X) ∩ Σ = {0}, then
> X × W has only finitely many exponential points.**

*Proof.*
* **The real parts converge into Re(C_X).** Pass to a subsequence with y_j/|y_j| → ζ ∈ C_X,
  |ζ| = 1. Then Re ζ ≠ 0, so Re y_j/|Re y_j| → Re ζ/|Re ζ| ∈ Re(C_X).
* **They also converge into Σ.** Log|e^{y_j}| = Re y_j lies in the amoeba of W and tends to
  infinity. By Bergman and Bieri–Groves (Maclagan–Sturmfels §1.4), its directions accumulate
  only in Σ ∩ S^{n−1}.
* **Finiteness.** If the two limit sets are disjoint, the exponential points are bounded. A
  bounded set of exponential points is finite: they form an analytic set, and a positive-
  dimensional component would be a compact analytic curve in ℂⁿ. ∎

For general V the same argument works with Σ replaced by the tropical variety of the fibres V_y
over generic points of X, together with finitely many strata of X where that variety jumps. I
have written out only the product case.

The converse direction is Theorem E_m (`END_ROUCHE_GENERAL.md` §3(c)), with m = e. It applies on
a maximal cone σ of a unimodular fan structure on Trop(W) at a regular end (W schön suffices).
Its hypothesis is a root ω₀ of Φ_top(Vω + 2πiθ) = 0 with Re ω₀ in an open orthant. In other
words: a point ζ₀ = Vω₀ + 2πiθ ∈ C_X with **Re ζ₀ ∈ ±relint σ** that is isolated, i.e.
T_{ζ₀}C_X ∩ span_ℂ σ = {0}.

> **Theorem R (reduction, products).** Let X ⊆ ℂⁿ be a complete intersection of codimension e
> whose top forms Φ_{1,top}, …, Φ_{e,top} cut out C_X (reduced at the points used), with
> C_X ∩ iℝⁿ = {0}. Let W ⊆ (ℂ^×)ⁿ be schön of dimension e.
>   (i) If Re(C_X) ∩ Trop(W) = {0}, then X × W has finitely many exponential points.
>   (ii) Suppose some smooth ζ₀ ∈ C_X has Re ζ₀ ∈ relint σ, for a maximal cone σ, with
>   T_{ζ₀}C_X ∩ span_ℂ σ = {0}. Then X × W has infinitely many exponential points, for every
>   value of the constant terms of X's equations.

Between (i) and (ii) lie only boundary configurations: contact only in lower-dimensional cones,
or tangency. These are of positive codimension.

So, **for complex X in this range, whether exponential points are infinite in number is decided
by real algebraic geometry**: does the real-part cone Re(C_X), of real dimension 2k, meet the
balanced fan Trop(W), of dimension e = n − k?
* The expected dimension of the intersection is 2k + e − n = k ≥ 2, so intersection is
  "expected".
* It is not forced by homology: the relevant pairings vanish for dimension reasons.

## 3. What is forced: complementary subspaces

> **Theorem RB.** Let C ⊆ ℂⁿ be a complex algebraic cone of dimension k with C ∩ iℝⁿ = {0}, and
> let U ⊆ ℝⁿ be a real linear subspace with dim U ≥ n − k. Then Re(C) ∩ U ≠ {0}. Moreover, if
> dim U = n − k and C ∩ U_ℂ = {0}, then {ζ ∈ C : Re ζ ∈ U} is a real cone of dimension k.

*Proof.*
* **If C ∩ U_ℂ contains ζ ≠ 0** (with U_ℂ = U ⊗ ℂ): then Re ζ ∈ U, and Re ζ ≠ 0 because
  C ∩ iℝⁿ = {0}.
* **Otherwise.** Necessarily dim U = n − k, by dimension count. Let π: ℂⁿ → ℂⁿ/U_ℂ ≅ ℂ^k be the
  quotient, which is defined over ℝ.
  * Since C ∩ ker π = {0}, π|_C is a finite map of k-dimensional cones, hence onto.
  * Pick ζ with π(ζ) = i·u, with u real and nonzero. Then π(Re ζ) = Re π(ζ) = 0, so Re ζ ∈ U.
  * Again Re ζ ≠ 0.
  * The set π|_C^{−1}(iℝ^k) is a real k-dimensional cone. ∎

So Re(C_X) meets the **span** of every maximal cone of Trop(W). The difficulty is entirely in
landing in the **open cone** itself. A purely topological strengthening is false: a closed
symmetric cone in ℝ⁴ can meet every 2-plane yet miss a given balanced 2-fan. Take the complement
of a thin neighbourhood of Σ ∪ −Σ, for Σ a product of two tropical lines. So any proof must use
more of the complex structure.

## 4. What is forced in the top case: odd degree

> **Theorem OD.** Let C ⊆ ℂⁿ be a complex algebraic cone of pure dimension k = n/2 and degree δ,
> with C ∩ C̄ = {0}. Then, for generic v ∈ ℝⁿ, #{ζ ∈ C : Re ζ = v} ≡ δ² (mod 2). Hence **if δ
> is odd, Re(C) = ℝⁿ.**

*Proof.*
* **Reformulation.** Re ζ = v means ζ̄ = 2v − ζ. So the solutions are the fixed points of the
  antiholomorphic involution ι(ζ) = 2v − ζ̄ on Z_v := C ∩ (2v − C̄). (ι maps Z_v to itself.)
* **Counting Z_v.** C and 2v − C̄ have complementary dimensions k + k = n. At infinity they meet
  ℙ(C) and ℙ(C̄), which are disjoint because C ∩ C̄ = {0}. So by Bézout, Z_v is finite and
  affine, of total multiplicity δ².
  * The translates making the intersection non-transverse form a proper Zariski-closed subset of
    ℂⁿ (Kleiman, for the translation action), and real points are Zariski dense. So for generic
    real v the intersection is transverse.
* **Parity.** Non-fixed points pair up, so #Fix(ι) ≡ δ² (mod 2).
* **Conclusion.** For odd δ there is a solution for generic v. Re|_C is proper, since
  C ∩ iℝⁿ ⊆ C ∩ C̄ = {0}, so Re(C) is closed. Hence Re(C) = ℝⁿ. ∎

> **Corollary OD.** Let n = 2k, and let X be a complete intersection of codimension k whose
> asymptotic cone C_X has odd degree and C_X ∩ C̄_X = {0}. Then for every schön W of dimension k,
> the hypothesis of Theorem R(ii) holds on **every** maximal cone σ of Trop(W)
> *with C_X ∩ span_ℂ σ = {0}* (added in review, REVIEW.md #A5), at generic points.
> So X × W has infinitely many exponential points, for every value of X's constant terms, as soon as
> one such σ exists. This holds for C_X in general position, for instance after a generic real
> linear change of coordinates (`GOOD_FANS.md` Lemma W⇒I, Step 1).
>
> "Generic points": Re|_C is proper and onto, so Re^{−1}(relint σ) is a nonempty open subset of
> C. The points where T_ζC meets span_ℂ σ form the ramification locus of the finite projection
> C → ℂⁿ/span_ℂ σ, a proper subvariety.
>
> *Review (REVIEW.md #A5).* Without the added hypothesis the projection need not be finite or even
> dominant, and the claim fails. Example: C = span_ℂ(η, ξ) ⊂ ℂ⁴ with η = (1 + i, 1, 1, 1) and ξ
> generic, so that C ∩ C̄ = {0} and deg C = 1, and σ a cone with span σ = span(𝟙, e₁). Then
> η ∈ C ∩ span_ℂ σ = T_ζC ∩ span_ℂ σ for every ζ ∈ C, so no point over relint σ is isolated.
>
> Example: X = {cubic = a, linear = b} in ℂ⁴ with generic complex coefficients.

The same holds when C_X is a complex linear k-space with no real points: then Re(C_X) = ℝⁿ
(signed degree ±1). For linear C_X and k < n/2, Re(C_X) is a real 2k-subspace. It meets the
relative interiors of maximal cones whenever it is transverse to Trop(W) and the stable
intersection is nonzero. This is the mechanism behind Gallinaro's L × W.

**Even degree.** In the parity statement, even δ allows zero solutions, and Re(C_X) ≠ ℝⁿ really
happens (§7). Two observations:
* If C ∩ C̄ ≠ {0}, every η ∈ C ∩ C̄ gives two sheets of C, through ℂη and ℂη̄ (both lines lie
  in C), mapping onto the same real plane Re(ℂη) with opposite orientations. If Re|_C is
  submersive along these lines, Re(C) contains an open neighbourhood of that "fold plane". In experiments, this is where fans optimised to avoid Re(C) still meet it.
* If C ∩ C̄ = {0} and δ is even, there are no fold planes, and the gaps of Re(C) are larger.

## 5. The conjecture this range reduces to

> **Conjecture RI (real-part intersection).** Let C ⊆ ℂⁿ be a complex algebraic cone of
> dimension k with C ∩ iℝⁿ = {0}. Let W ⊆ (ℂ^×)ⁿ be an irreducible variety of dimension n − k
> that is not in a coset of a proper subtorus. Then Re(C) meets the relative interior of some
> maximal cone of Trop(W).

**Consequences.**
* **RI implies EAC here, up to non-degeneracy.** RI, plus the generic transversality
  T_{ζ₀}C ∩ span_ℂ σ = {0}, gives by Theorem R(ii) infinitely many exponential points on every
  free rotund product X × W with complex X in this range.
* **A counterexample to RI would refute EAC.** Take C = C_X of a free rotund product with
  Re(C_X) ∩ Trop(W) = {0}. By Lemma O, X × W has only finitely many exponential points, so they
  are not Zariski dense. That would disprove EAC for ℂ_exp, hence Zilber's conjecture ℂ_exp ≅ 𝔹.
  * Quasiminimality itself would not be refuted by this alone. Whether such a V can occur in
    Bays–Kirby's Definition 11.1, and so affect their sufficient condition, I have not checked.
  * Rotundity and freeness of such products are easy to arrange (checked in §7 for the
    examples).
* **What is proved.** RI holds:
  * for linear C (transverse, nonzero stable intersection);
  * for n = 2k with δ odd and C ∩ C̄ = {0} (Theorem OD);
  * for **k = 2 and every n ≥ 4** in the weak form Re(C) ∩ Σ ≠ {0}, and in the strong form for
    generic contact (`RI_DIM2.md`, Theorems A–C).

  Theorem RB proves the weaker "span" version in general.

## 6. A cautionary note on numerics

Re(C) has thin features: fins and folds, mostly near the planes Re(ℂη) for η ∈ C ∩ C̄. Coarse
sampling gives false negatives. In this work an apparent "plane missing Re(C)", which would have
been the start of a counterexample, came from 90-point sampling. At 200 001 points the plane met
Re(C) in a window 0.4% wide (`num/realpart/fine.py`). Every claim in §7 was therefore confirmed
by direct, independent root-finding, or by fine sampling with a robust margin.

## 7. Numerical evidence (`num/realpart/`)

**Quadric cones in a hyperplane** (n = 4, k = 2): C_X = {Σzᵢ² = 0, z₄ = a·z′}, so C ∩ C̄ ≠ 0.
* Re(C_X) covers between 6% and 70% of directions, depending on a. A closed-form test, checked
  against brute-force least squares, agreed on 300 of 300 random directions.
* **240 random balanced 2-fans** met Re(C_X), with none missing. These were products of two
  tropical lines and Bergman fans of generic planes, under random integer maps.
* **Adversarial optimisation.** I ran a robust margin over 30 restarts for each fan type. The
  optimised fans looked clear at 400 samples per cone, but at 200 001 samples per cone they still
  met Re(C_X), at points with margin ≈ −1, near fold planes.

**Two complex quadrics** (n = 4, k = 2, degree 4, C ∩ C̄ = {0}):
* coverage of 81–98% from a quick search;
* after a wide search, 1% (seed 0) and 0.5% (seed 2) of directions are genuinely missing.
  *Corrected:* an earlier version of this note said 9% for seed 2. That figure included
  directions whose witnesses have |Im ζ| ≈ 60·|Re ζ|, which least squares missed. Exact
  great-circle slicing settles it (`RI_DIM2.md` §8);
* **30 random fans: all met Re(C).**

**Cubic plus linear** (n = 4, k = 2, degree 3, C ∩ C̄ = {0}):
* coverage is **100%**, as Theorem OD predicts. One seed needed |Im ζ| up to 19, so a quick
  search had reported 96%;
* 20 random fans: all met Re(C).

**Three complex quadrics in ℂ⁵** (k = 2 < n/2 = 2.5, Re C is 4-dimensional in ℝ⁵):
* **18 random balanced 3-fans met Re(C).** These were Bergman fans of generic 3-spaces, and
  (tropical line) × (tropical plane), under random integer maps.
* This is the sub-range where neither degree nor parity arguments apply.

## 8. Next steps

1. **Done for k = 2** (`RI_DIM2.md`), in every n ≥ 4 including k < n/2. The mechanism is
   Hopf torsion of the circles Re(ℂζ) ⊆ Re(C) against positive linking with the tropical cycle
   oriented against a plane. Remaining for k = 2: degenerate contact.
2. **Prove RI for k ≥ 3.** `RI_DIM2.md` §7 explains why neither the linking argument nor
   convexity extends directly.
3. **Search for counterexamples among products.** The best candidates are even-degree cones with
   C ∩ C̄ = {0} and large gaps, against fans tuned to their gaps, with exact algebraic
   certification of any miss.
4. **Remove the product assumption** in Lemma O and Theorem R, using the fibre fan of V over X.
   *Done after the review for the existence direction:* `FIBRE_FAN.md` (Theorems KGER and G_V).
   The mechanism needs K-adic boundary coordinates. The necessity direction (Lemma O) is still
   only sketched there.
