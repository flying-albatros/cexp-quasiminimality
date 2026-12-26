# Good fans: isolated contact, hypersurface sections, and generic EAC for products

This note connects the weak forms of Conjecture RI (`RI_DIM2.md`, `RI_HIGHER.md`, `RI_NONCI.md`)
to actual exponential points. It also makes the goodness results inductive and much more general.

**Summary.** All of this is written out on paper only and is not machine-checked. §8 has the
numerical checks.
* **Corollary W (new; needs an independent check).** For 2 ≤ k ≤ n/2, *every* balanced fan of
  codimension k with positive weights is good. This is the weak form of Conjecture RI, in full.
  * *Review (REVIEW.md #A1–#A3):* checked once. Two gaps were repaired: Lemma T's incidence
    count, and the exceptional sets of the sheet currents. The proof does not use k ≤ n/2, so it
    gives 2 ≤ k ≤ n − 2 (§5c, Remark after Theorem SW).
  * The proof is by induction on k, through sweeps F ↦ F + ℝw (Theorem SW), starting from
    Theorem A.
  * It rests on a new local computation, Lemma T, which says that S sees only the tropical
    divisor along Σ′.
  * With Theorem G, X × W has exponential points for a.e. linear image of X, for *every* schön
    W.
  * The items below are the convex-only results, which do not depend on Lemma T.
* **Lemma W⇒I (proved).** If a fan Σ is good (weak RI), then for almost every A ∈ GL_n(ℝ),
  the cone AC has an *isolated* contact point with the relative interior of a maximal cone of
  Σ, or of any refinement of it.
  * Isolated contact is exactly the hypothesis of Theorem E_m. Weak RI alone never reached E_m
    before.
* **Theorem G (generic EAC for products, proved modulo Theorem E_m).** Let W be schön with
  Trop W good, and X = {Φ = x} a complete intersection whose asymptotic cone has no real points.
  * Then for a.e. real linear change of the additive coordinates, X × W has infinitely many
    exponential points, for every x.
  * The exceptional top forms lie in a relatively closed semialgebraic set with empty interior.
  * *Added after the review:* with Zariski density, for free X and generically reduced top
    forms (`DENSITY_EM.md` Corollary G_Z).
* **Proposition C (proved).** Good implies current-good. So the hypersurface-section theorems of
  `RI_NONCI.md` need only a *good* base fan.
* **Theorem P♭ (proved).** Let Σ′ be good, and Δ any polytope such that no maximal cone of Σ′
  lies in L_Δ := (Δ − Δ)^⊥. Then Σ′ ·_st Y(Δ) is good.
  * The zero-set hypothesis of Theorem P♯ is automatic away from such cones (Lemma D).
  * Consequences:
    * modifications along convex functions (Theorem M);
    * tropically **proper** complete intersections over any codimension-2 base, with no
      genericity (Corollary PP);
    * arbitrary, also degenerate, Newton polytopes.
* **Matroids.**
  * B(M) is good for every *principal-reducible* matroid, in every corank (Corollary MR).
  * Three corank-3 matroids have no principal element and no convex elementary lift:
    * the dual of the non-Fano plane (0 of its 23 lifts);
    * the dual of M(K₄) plus a point (0 of 55);
    * the dual of Pappus (0 of 157).

    They are the first test cases outside the reach of the convex methods. *Convex* sweeps cannot
    help (Remark S).
  * With Lemma T, a linear minorant of the modification function suffices (Corollary QM). This
    settles the M(K₄) case. The non-Fano and Pappus cases have no minorant element and are
    covered only by Corollary W.
* **Numerics.** W is the linear space of M_△ and X a random 3-fold of quadrics in ℂ⁷. The
  construction of Theorem G produces exponential points on fixed sheets. The full-system
  residual is ≤ 10⁻⁵⁶, and y − Kζ₀ = O(1) as predicted (§8).

---

## 1. Definitions

Conventions:
* C ⊆ ℂⁿ always denotes a complex algebraic cone of pure dimension k with C ∩ iℝⁿ = {0}.
* Σ is the support of a balanced rational fan with positive weights, of codimension j ≤ k.
* For a maximal cone σ, π_σ: ℂⁿ → ℂⁿ/span_ℂ σ ≅ ℂ^j.

The following properties are used:
* **Good.** Re(C) ∩ Σ ≠ {0} for every such C with k = j.
  * Goodness depends only on the support.
  * It is invariant under GL_n(ℝ): Re(C) ∩ AΣ = A(Re(A⁻¹C) ∩ Σ).
  * It depends only on supp Σ ∪ (−supp Σ), because Re(C) = −Re(C).
* **Isolated contact of C with σ.** There is a point ζ ∈ C with Re ζ ∈ relint σ, and ζ is an
  isolated point of C ∩ (ζ + span_ℂ σ). This requires k = j.
* **Current-good.** For every C with k ≥ j and a.e. A ∈ GL_n(ℝ), the weak limits S of [AC] ∧ T_ε
  are non-zero. Here T_ε is the real mollification of the tropical current (`RI_NONCI.md` §3,
  Step 1). Each such S is positive and closed, of bidimension (k − j, k − j), supported in
  AC ∩ Re⁻¹(Σ).

For a polytope Δ, put L_Δ := (Δ − Δ)^⊥, the lineality space of Y(Δ). For m ∈ relint Δ we have
h_Δ ≥ ⟨m, ·⟩, with equality exactly on L_Δ.

## 2. Lemma W⇒I

> **Lemma W⇒I.** Let Σ be good of codimension j, and let C have dimension j. Then for a.e.
> A ∈ GL_n(ℝ), AC has an isolated contact point with relint σ for some maximal cone σ of Σ.
> The same holds for maximal cones of any fixed refinement of the fan structure.

*Proof.*
* **Step 1: finiteness.**
  * For each maximal σ, AC ∩ span_ℂ σ = {0} iff C ∩ A⁻¹ span_ℂ σ = {0}.
  * A generic complex subspace of dimension n − j meets the j-dimensional cone C only at 0.
    Complexified real subspaces are Zariski dense among complex ones, so this holds for a.e. A.
  * Then π_σ|_{AC} is a finite map, being a proper cone map with fibre {0} over 0. So every
    point of AC is isolated in AC ∩ (ζ + span_ℂ σ).
* **Step 2: stratified transversality.**
  * Fix a Whitney stratification of C ∖ {0} by complex submanifolds S, and the relatively open
    faces τ of Σ.
  * The map GL_n(ℝ) × S → ℝⁿ, (A, ζ) ↦ A Re ζ, is a submersion, because Re ζ ≠ 0 on
    C ∖ {0}.
  * By parametric transversality, for a.e. A every map ψ_A := A Re(·)|_S is transverse to every
    relint τ.
* **Step 3: from any contact to maximal-cone contact.**
  * Fix such an A. Goodness gives ζ_A ∈ AC ∖ {0} with x_A := Re ζ_A ∈ Σ ∖ {0}. Let ζ_A lie in
    the stratum S and x_A in relint τ.
  * By transversality, dψ_A(T_{ζ_A}S) + span τ = ℝⁿ. So ψ_A modulo span τ is open near ζ_A.
  * Near x_A, Σ is x_A + (span τ × N), with N = ⋃_{σ ⊇ τ} π_Q(σ) for a complement Q of span τ.
  * Choose a maximal σ ⊇ τ and a small q ∈ relint π_Q(σ). Some ζ′ ∈ S near ζ_A has
    ψ_A(ζ′) − x_A ≡ q modulo span τ. Then ψ_A(ζ′) ∈ relint σ.
  * By Step 1, ζ′ is an isolated contact point.
* **Step 4: refinements.**
  * Let H_σ be the group of real linear maps that preserve span σ and fix a complement Q₀
    pointwise. For h ∈ H_σ, π_σ∘h = π_σ, so hζ′ is an isolated contact point of hAC with
    Re(hζ′) = h Re ζ′.
  * H_σ acts on span σ by all of GL(span σ). So for a.e. h near 1, h Re ζ′ avoids the finitely
    many walls of the refinement inside σ.
  * The set G_σ of A with an isolated contact in relint σ is open (openness, below).
  * So on every H_σ-orbit, the set of A ∈ G_σ with no contact off the walls is locally null.
  * Fubini over the orbits, and the union over the finitely many σ, finish the proof. ∎

**Openness.** Isolated contact with relint σ is an open condition on C.
* The system Φ_top(ζ) = 0, π_σ(ζ) = π_σ(ζ⁰) has an isolated zero at ζ⁰.
* Isolated zeros persist under perturbation (Rouché).
* The perturbed zero still has real part in span σ, close to Re ζ⁰, hence in relint σ.

## 3. Theorem G: generic EAC for products

> **Theorem G.** Let W ⊆ (ℂ^×)ⁿ be irreducible and schön of dimension m = n − k, with
> Trop W good. Let Φ = (Φ₁, …, Φ_m) have top forms cutting out a cone C := Z(Φ_top) of pure
> dimension k with C ∩ iℝⁿ = {0}.
> * **(a)** For a.e. A ∈ GL_n(ℝ) and every x ∈ ℂ^m, the product
>   {y : Φ(A⁻¹y) = x} × W has infinitely many exponential points.
> * **(b)** Let U be the open set of top-form tuples of the given degrees whose cone has pure
>   dimension k and no real points. The tuples in U for which this argument fails form a
>   relatively closed semialgebraic subset of U with empty interior. "Fails" means: no isolated
>   contact with relint of a maximal cone of a unimodular fan structure on Trop W.

*Proof.*
* **(a).**
  * Choose a unimodular fan structure on Trop W. Split any lineality line into two rays and use
    the half matching the sign of its coefficient. For Bergman fans, this corresponds to
    X(Σ) ≅ X(Σ₀) × ℙ¹ and W ≅ W₀ × ℂ^×.
  * For schön W, the closure in the smooth toric variety is smooth and transverse to the orbits
    (Tevelev, Hacking). So every maximal cone σ is a regular end in the sense of Theorem E_m.
  * By Lemma W⇒I, for a.e. A there is ζ₀ ∈ AC with Re ζ₀ = Va ∈ relint σ, a ∈ ℝ^m_{>0}, and
    ζ₀ isolated in AC ∩ (ζ₀ + span_ℂ σ).
  * Put ω₀ := a and θ := Im ζ₀/2π. Then ω₀ is an isolated root of
    Φ_top∘A⁻¹(Vω + 2πiθ) = 0, with Re ω₀ in the open positive orthant.
  * Theorem E_m (`END_ROUCHE_GENERAL.md` §3(c)) applies, for every x.
* **(b).**
  * The good set is open (§2) and semialgebraic.
  * U is GL_n(ℝ)-stable, and by Lemma W⇒I each orbit meets the bad set in a null set. ∎

*With Zariski density (added after the review):* `DENSITY_EM.md` Corollary G_Z. If C is
generically reduced, then for a.e. A, and every x for which {y : Φ(A⁻¹y) = x} is irreducible and
free, the exponential points in (a) are Zariski dense.

*Without schön (Lemma NS, `END_ROUCHE_GENERAL.md` §3(c)) [P].* Let W̃ be a log resolution of a
tropical compactification of any irreducible W. Its boundary complex gives cones
σ_I = cone(v_i : i ∈ I), which cover Trop(W), with a regular end at each m-dimensional one.
* Composing A with a real map that preserves span σ moves −Re ζ₀ freely in relint σ. So for a.e.
  A the contact lies in the relative interior of an m-dimensional σ_I.
* Theorem E_m applies there with V = (v_i)_{i∈I}, which need not be unimodular.
* So Theorem G holds for every irreducible W with Trop W good, schön or not.

**What Theorem G does not give.**
* **Bays–Kirby genericity.** A field-generic parameter can lie on a real semialgebraic set of
  positive codimension. So Theorem G covers exactly the product case outside the residual class
  "real loci" of `END_ROUCHE_GENERAL.md` §5–6.
* **Removing the exceptional set.** Contacts on lower faces, and non-isolated contacts, would
  need a degenerate version of E_m (`RI_HIGHER.md` §3). With it, goodness alone would give
  exponential points for *every* X with C_X ∩ iℝⁿ = {0}.
* **Zariski density.** Not claimed (Proposition Z of `END_ROUCHE_GENERAL.md` needs more).
* **Theorem E_m itself** is paper-level.

## 4. Proposition C: good implies current-good

> **Proposition C.** If Σ is good of codimension j, then Σ is current-good.

*Proof.* Let C have dimension k ≥ j, and fix a generic complex subspace M of codimension k − j.
Then C ∩ M is a j-dimensional cone without real points.
* **Contact on the slice.** By Lemma W⇒I, for a.e. A the cone A(C ∩ M) = AC ∩ AM has an
  isolated contact point ζ₀ with relint σ.
* **A finite local map.** Let q: ℂⁿ → ℂ^{k−j} be linear with ker q = AM. Then
  Π := (π_σ, q): AC → ℂ^k has ζ₀ as an isolated point of its fibre. So Π is finite near ζ₀,
  of local degree d ≥ 1.
* **Mass bounded below.** Near ζ₀ and for small ε, T_ε = m_σ π_σ^*Θ_ε. The projection formula
  gives
  ∫_U [AC] ∧ T_ε ∧ q^*ω₀^{k−j} = m_σ d ∫_{Π(U)} Θ_ε ⊗ ω₀^{k−j} ≥ c > 0.
  This holds because Π(U) is a neighbourhood of (π_σ(ζ₀), 0) and π_σ(ζ₀) ∈ iℝ^j.
* **Pass to the limit.** Since q^*ω₀^{k−j} ≤ C′ω^{k−j}, and mass on compact sets is upper
  semicontinuous under weak limits, S(Ū) ≥ c/C′ > 0. ∎

## 5. Hypersurface sections: Theorem P♭

> **Lemma D (when a convex divisor vanishes).** Let F be a balanced fan with positive weights,
> and Δ a polytope. Then div(h_Δ|_F) = 0 if and only if supp F ⊆ L_Δ.

*Proof.*
* **(⇐)** On L_Δ, h_Δ = ⟨m, ·⟩ for any m ∈ Δ, so h_Δ|_F is linear.
* **(⇒) Setup.** Suppose a maximal cone σ₀ (dim d) is not in L_Δ. Pick a generic
  x₀ ∈ relint σ₀ ∖ L_Δ and a generic rational subspace U ∋ x₀ of dimension n − d + 1 that is
  transverse to F.
* **Slice.** F·U = F ∩ U is a balanced 1-dimensional fan with positive weights w_i on rays r_i.
  One of these rays, the one through x₀, is not in L_Δ.
* **Divisors commute with slicing.** Taking divisors commutes with intersecting with U, since U
  is a product of hyperplane divisors (Allermann–Rau). Using Σ w_i r_i = 0,
  0 = div(h_Δ|_F)·U = div(h_Δ|_{F∩U}) = (Σ_i w_i h_Δ(r_i))[0].
* **Conclusion.** Take m ∈ relint Δ. Every term w_i (h_Δ(r_i) − ⟨m, r_i⟩) is ≥ 0, and their sum
  is 0. So h_Δ(r_i) = ⟨m, r_i⟩, that is r_i ∈ L_Δ, for every i. This is a contradiction. ∎

> **Theorem P♭.** Let Σ′ be good of codimension k − 1, and Δ a polytope with dim Δ ≥ 1.
> * Then supp(Σ′ ·_st Y(Δ)) ∪ ⋃{σ maximal in Σ′ : σ ⊆ L_Δ} is good.
> * In particular, if no maximal cone of Σ′ lies in L_Δ, then Σ′ ·_st Y(Δ) is good. This holds,
>   for example, whenever Σ′ meets Y(Δ) properly, or Δ is full-dimensional.

*Proof.*
* **Apply Theorem P♯.** Use Theorem P♯ of `RI_NONCI.md` §8, with "contact-good" weakened to
  "good" by Proposition C, and with ℓ := ⟨m, ·⟩ for m ∈ relint Δ.
* **The zero set.** Then h_Δ − ℓ ≥ 0 on ℝⁿ, with zero set L_Δ. So Z = Σ′ ∩ L_Δ, and it remains
  to place Z in the target.
* **Local structure at a point of Z.** Let x ∈ Z. Since x ∈ L_Δ, h_Δ(x + y) = h_Δ(x) + h_Δ(y)
  for all y. So near x the cycle Σ′ ·_st Y(Δ) = div(h_Δ|_{Σ′}) is
  x + div(h_Δ|_{star_x Σ′}).
* **Dichotomy.** A non-zero fan cycle contains its apex. So either
  x ∈ supp(Σ′ ·_st Y(Δ)), or div(h_Δ|_{star_x Σ′}) = 0. In the second case, star_x Σ′ ⊆ L_Δ by
  Lemma D, so every maximal cone through x lies in L_Δ. ∎

Theorem P♯'s positivity, the zero-set check of `RI_NONCI.md` Corollary M, and the exhaustion
condition of Theorem P are all absorbed into one transversality-type condition on cones.

**Corollaries.**

> **Theorem M (modifications).** If Σ″ ⊆ ℝ^{n−1} is good of codimension k − 1 and P is any
> polytope, then the modification (Σ″ × ℝ_v) ·_st Y(conv({e_v} ∪ P)) is good. Its support is
> graph(h_P|_{Σ″}) ∪ {(x′, t) : x′ ∈ supp div_{Σ″}(h_P), t ≤ h_P(x′)}.

*Proof.* Σ″ × ℝ is good (Lemma Cyl). For Δ = conv({e_v} ∪ P),
L_Δ = {x_v = ⟨p, x′⟩ for all p ∈ P}. This contains no cone σ″ × ℝ, since moving along e_v
changes x_v only. The support is the divisor calculus of Allermann–Rau. ∎

The same holds for Δ = conv({e_v + Δ_Q} ∪ Δ_P). There the section is the graph of h_P − h_Q,
together with div(h_P) × (down) and div(h_Q) × (up).

> **Corollary PP (tropically proper complete intersections).** Let W′ ⊆ (ℂ^×)ⁿ have Trop W′
> good of codimension k − 1, for example any W′ of codimension 2. Let g be a Laurent polynomial
> such that Trop W′ and Trop V(g) meet properly. Then Trop(W′ ∩ V(g)) is good.
>
> Iterating: W = W₂ ∩ V(g₃) ∩ ⋯ ∩ V(g_k) has good tropicalisation if each successive tropical
> intersection is proper. If W is irreducible, it then satisfies weak RI. If it is moreover
> schön, Theorem G applies.

*Proof.* For proper intersections, Trop(W′ ∩ V(g)) = Trop W′ ·_st Trop V(g) as sets
(Osserman–Payne, *Lifting tropical intersections*). Properness forbids a maximal cone of
Trop W′ inside Y(Δ_g) ⊇ L_{Δ_g}. Apply Theorem P♭. ∎

Compared with `RI_NONCI.md` Corollary P, the translates t_j need not be generic, and the Newton
polytopes may be degenerate. What is needed instead is tropical properness. It holds, for
instance, when no cone of the partial intersection is contained in the tropical hypersurface of
the next equation.

### 5b. Effective divisors of arbitrary PL functions: Lemma T and Theorem Q

Convexity of h_Δ was used for two things: to make u = (h_Δ − ℓ)∘Re psh, so that Lemma J
applies, and (through translations and fan displacement) to locate the contact on the *stable*
intersection. A local computation shows that the current S sees only the divisor of φ *along
Σ′*. That is enough for both purposes, for any PL function φ.

> **Lemma T (S sees only the divisor along Σ′).** Let Σ′ be balanced of codimension k − 1, and
> C a k-dimensional cone without real points. Let φ: ℝⁿ → ℝ be piecewise linear, that is, a
> difference of two convex PL functions. Refine Σ′ into cells on which φ is affine. Then for
> a.e. A ∈ GL_n(ℝ), every weak limit S of [AC] ∧ T_ε satisfies
>
> S ∧ dd^c(φ∘Re) = κ Σ_τ c_τ(φ) · 1_{Re⁻¹(relint τ)} (π_τ|_{AC})^*Θ_k,
>
> where:
> * τ runs over the codimension-1 cells of the refinement;
> * c_τ(φ) is the weight of div(φ|_{Σ′}) on τ;
> * π_τ: ℂⁿ → ℂⁿ/span_ℂ(τ − τ) ≅ ℂ^k;
> * Θ_k is the lattice-normalised Lebesgue measure on iℝ^k, and κ > 0 is a universal constant.
>
> The measures (π_τ|_{AC})^*Θ_k are positive. So S ∧ dd^c(φ∘Re) ≥ 0 whenever
> div(φ|_{Σ′}) ≥ 0, and it is carried by Re⁻¹(supp div(φ|_{Σ′})).

*Proof.*
* **Exceptional set.** E is the union of the following pieces:
  * AC ∩ Re⁻¹(cells of codimension ≥ 2 of the refined Σ′);
  * the singular points of AC over Σ′;
  * the points over relint τ where π_τ|_{AC} is not a local biholomorphism;
  * the points over relint σ, for maximal cells σ, where π_σ|_{AC} is not a submersion.

  For a.e. A, dim_ℝ E ≤ k − 1:
  * the first piece by transversality, since Re⁻¹(cell) has real codimension ≥ k + 1;
  * ~~the others by an incidence count over Hom(ℝⁿ, ℝ^k). A non-biholomorphic point imposes
    2 real conditions on π_τ∘A, and Re ζ ∈ span τ imposes k more.~~
    *Revised in review, REVIEW.md #A1: the struck-out count is false in general; see the
    corrected count below. The conclusion dim_ℝ E ≤ k − 1 stands.*
  * the singular points: Sing(AC) has real dimension ≤ 2k − 2, and transversality to the cells
    of Σ′ (codimension ≥ k − 1 in ℝⁿ) leaves dimension ≤ k − 1;
  * the critical points of π_τ|_{AC} over relint τ: by the corrected incidence count below;
  * the fourth piece is not needed. Over relint σ the argument below uses only that S is closed
    and supported where Re ζ ∈ σ, which holds at submersive and non-submersive points alike.

  *Corrected incidence count (review, REVIEW.md #A1).* Fix a cell τ of dimension n − k, let
  q: ℝⁿ → ℝⁿ/(τ − τ) ≅ ℝ^k, put B := q∘A and b := q(τ) (a point; b = 0 when τ is a cone). A
  point ζ = Aη over relint τ (η ∈ C_reg, x := Re η) is critical for π_τ|_{AC} iff Bx = b and
  f_η(B) := det(B_ℂ|_{T_ηC}) = 0. The conditions Bx = b are k independent affine conditions on B,
  because x ≠ 0. The struck-out sentence assumed that f_η = 0 then cuts out codimension 2. That
  fails in two ways:
  * f_η can be real up to a fixed phase on {B : Bx = b}, for instance when T_ηC contains a real
    vector; then f_η = 0 has codimension 1;
  * f_η can vanish **identically** on {B : Bx = b}. This happens exactly when b = 0 and
    x ∈ T_ηC (equivalently η̄ ∈ T_ηC): then B_ℂ kills x ∈ T_ηC for every such B. It includes
    every point whose tangent space is a complexified real subspace U ⊗ ℂ, since then x ∈ U. If
    b ≠ 0, or x ∉ T_ηC, a generic real kernel ker B is transverse to T_ηC, so f_η ≢ 0.
    Example (k = 2, n = 4): C = {(z₁²+z₂²)² + z₃⁴ + z₄⁴ + ε(z₃z₁³ + z₄z₂³) = 0, z₂z₃ = z₁z₄} has no
    real points, and at its smooth point η = (1, i, 0, 0) we have T_ηC = span_ℂ(e₁, e₂). So
    *every* A with A e₁ ∈ span τ makes Aη critical (`num/review/lemmaT_vacuous_point.py`).

  What rescues the count is a dimension bound on the vacuous locus:

  > **Lemma (review).** N := {η ∈ C_reg : Re η ∈ T_ηC} has empty interior in C_reg. Hence
  > dim_ℝ N ≤ 2k − 1.

  *Proof.* N is real-analytic in each component C₁,reg, which is connected, so if N contains an
  open subset of C₁,reg then N ⊇ C₁,reg. Then the linear vector field W(ζ) = i·Im ζ = (ζ − ζ̄)/2 is
  tangent to C₁,reg, since ζ, ζ̄ ∈ T_ζC. Its flow is g_s(x + iy) = x + i·s·y (s = e^t > 0). Let
  G := ⋃_{s>0} g_s(Sing C₁), of real dimension ≤ 2k − 1, and pick η ∈ C₁,reg ∖ (G ∪ {0}). The
  integral curve of W through η stays in C₁,reg for all t ≤ 0: if it left at a finite time, its
  limit point would lie in Sing C₁, putting η in G. Letting s → 0 gives Re η ∈ C₁, a real point
  of C. So Re η = 0, hence η ∈ C ∩ iℝⁿ = {0}, a contradiction. ∎

  Now let I := {(B, η) : η ∈ C_reg, Bx = b, f_η(B) = 0} ⊆ Hom(ℝⁿ, ℝ^k) × C_reg. Over η ∉ N the
  fibre has codimension ≥ k + 1; over η ∈ N it has codimension k. So
  dim I ≤ max(2k + nk − k − 1, (2k − 1) + nk − k) = nk + k − 1. By the semialgebraic
  fibre-dimension theorem, dim I_B ≤ k − 1 for B outside a null set, and A ↦ q∘A is a
  submersion. So the critical points over relint τ have dimension ≤ k − 1 for a.e. A.
  This count does not use 2k ≤ n.
* **No mass on E.**
  * mass(S, B_r(ζ)) ≤ C r^{k+1}, uniformly. The fibres of π_σ|_{AC} are algebraic curves of
    degree ≤ deg C, so they have area ≤ C r² in B_r. The parameters w whose fibres meet B_r
    have Θ_ε-mass ≤ C r^{k−1}.
  * Write φ = φ₁ − φ₂ with φ_i convex and Lipschitz. The Chern–Levine–Nirenberg inequality on
    B_r gives (S ∧ dd^c(φ_i∘Re))(B_r(ζ)) ≤ C r^{−2} · r · r^{k+1} = C r^k.
  * Covering E by O(r^{1−k}) balls shows that neither S nor S ∧ dd^c(φ_i∘Re) charges E.
* **Off E, over relint σ (σ a maximal cell).**
  * S = m_σ (π_σ|_{AC})^*Θ_{k−1} is an average of the curves AC ∩ π_σ⁻¹(w), w ∈ iℝ^{k−1}.
  * On these curves Re ζ ∈ span σ, so φ∘Re is pluriharmonic, and S ∧ dd^c(φ∘Re) = 0.
* **Off E, over relint τ: reduction to ℂ^k.**
  * Near ζ₀, π_τ|_{AC} is a biholomorphism onto an open subset of ℂ^k.
  * Let Γ ⊆ ℝ^k be the star of τ in ℝⁿ/span(τ − τ). It is a balanced 1-dimensional fan with
    primitive rays r_σ and weights m_σ.
  * T_ε = π_τ^*(T_Γ ∗ ρ′_ε) there, so S = (π_τ|_{AC})^*T_Γ near ζ₀.
  * On Σ′ near Re ζ₀, φ = ℓ_τ + ψ∘q, with ℓ_τ affine and ψ linear on each ray of Γ.
  * S ∧ dd^c u depends only on u on supp S, and S ∧ dd^c(ℓ_τ∘Re) = 0 because S is closed.
    Hence S ∧ dd^c(φ∘Re) = (π_τ|_{AC})^*(T_Γ ∧ dd^c(ψ∘Re)).
* **The one-dimensional computation.**
  * T_Γ = Σ_σ m_σ ∫ [w̃ + {λ r_σ : Re λ ≥ 0}] dΘ_{k−1}(w̃).
  * On each half-line, ψ∘Re = ψ(r_σ) max(Re λ, 0), whose dd^c is κψ(r_σ) δ(Re λ) dIm λ.
  * Integrating over w̃, each sheet contributes κ m_σ ψ(r_σ) Θ_k. Here r_σ is primitive, so
    the two normalised measures multiply to Θ_k.
  * By balancing (Σ m_σ r_σ = 0), the sum is κ c_τ Θ_k.

  This is the one-dimensional case of Babaee's formula T_Γ ∧ dd^c(ψ∘Re) = T_{div ψ}. ∎

> **Theorem Q (effective divisors).** Let Σ′ be good of codimension k − 1, and φ a homogeneous
> PL function on ℝⁿ with D := div(φ|_{Σ′}) ≥ 0. Let ℓ be linear with φ ≥ ℓ on Σ′, and put
> Z := {x ∈ Σ′ : φ(x) = ℓ(x)}. Then supp D ∪ Z is good. In particular, D is good if
> Z ⊆ supp D.

*Proof.* Fix C. By the limit argument, treat AC for a.e. A. Then S ≠ 0 (Proposition C), and
Lemma T holds for φ − ℓ and for every max(φ − ℓ, r), r > 0. By homogeneity, the cell
structures for different r are dilates of one another.
* **Case 1: Re(AC) ∩ Z ≠ {0}.** Done.
* **Case 2: otherwise.** Then u := (φ − ℓ)∘Re ≥ c|ζ| on supp S.
  * **Positivity.** By Lemma T, μ := S ∧ dd^c u ≥ 0, and S ∧ dd^c max(u, r) ≥ 0. Taking the
    max with a constant keeps divisors nonnegative: on a crease cell the weight is
    Σ m_σ max(s_σ, 0) ≥ 0.
  * **μ ≠ 0.** The proof of Lemma J uses only these two positivity statements, continuity and
    integration by parts. So μ ≠ 0.
  * **No mass at 0.** μ({0}) = 0, by Lemma N applied to φ₁ and φ₂.
  * **Contact.** By Lemma T, μ-almost every ζ has Re ζ ∈ relint τ with c_τ > 0. That is,
    Re ζ ∈ supp D ∖ {0}. ∎

**Remarks.**
* Theorem P♭ is the convex case: take φ = h_Δ and ℓ = ⟨m, ·⟩. Lemma D places Z in supp D,
  apart from the cones inside L_Δ.
* Theorem Q needs neither convexity, nor translates, nor fan displacement.
* **Status.** Lemma T is new. Its delicate points are:
  * the incidence count bounding dim E;
  * the no-mass estimate on E.

  Both are standard in kind but deserve an independent check.

  *Checked in review (REVIEW.md #A1).* The incidence count as first written was wrong. At points
  with Re ζ ∈ T_ζ(AC), which include all points with complexified-real tangent spaces, the
  non-biholomorphy condition is vacuous. The count has been repaired above with a dimension bound
  on that locus, and the conclusion dim E ≤ k − 1 holds. The no-mass estimate is correct as
  written: the mass bound r^{k+1} holds uniformly because every fibre of π_σ|_{AC} is a curve of
  degree ≤ deg C, and Chern–Levine–Nirenberg gives r^k per ball. The one-dimensional computation
  and the local reductions were re-derived and are correct. Lemma T is now [P].

> **Corollary QM (minorants suffice for matroids).** Let M be simple, and v a non-coloop whose
> modification function f_v = min_{C∋v} max_{C∖v} (max convention) has a *linear minorant* on
> B(M∖v), that is, P_v := {m : Σm = 1, Σ_{i∈H} m_i ≥ [H in the modular cut]} ≠ ∅. If B(M∖v)
> is good, so is B(M).
>
> So B(M) is good for every **minorant-reducible** M: corank ≤ 2, or a minorant element v with
> M∖v minorant-reducible. Principal and convex elements are minorant elements.

*Proof.* Apply Theorem Q with:
* Σ′ := B(M∖v) × ℝ, good by Lemma Cyl;
* φ := max(t, f_v(x′)), so that D = B(M) by Shaw and Allermann–Rau;
* ℓ := λt + (1 − λ)⟨m, x′⟩, with m ∈ P_v and 0 < λ < 1.

Minimising over t gives φ − ℓ ≥ (1 − λ)(f_v − ⟨m, ·⟩) ≥ 0. The zero set is
Z ⊆ graph(f_v) ⊆ B(M), as in `RI_NONCI.md` Corollary M. ∎

### 5c. Sweeps: weak RI for every balanced fan (new; needs an independent check)

Theorem Q with a *sheetwise* function gives an induction on the codimension that needs no
special structure at all.

> **Theorem SW (sweeps).** Let F ⊆ ℝⁿ be a balanced fan with positive weights, of codimension k,
> with 3 ≤ k ≤ ~~n/2~~ n − 2. Let w ∈ ℚⁿ be generic, and π: ℝⁿ → ℝⁿ/ℝw. If supp(π_*F) is good,
> as a balanced fan of codimension k − 1 in ℝ^{n−1}, then F is good.
>
> *Revised in review, REVIEW.md #A3: the range was 3 ≤ k ≤ n/2; see the Remark after the proof.*

> **Corollary W (the weak form of Conjecture RI, in full).** Let 2 ≤ k ≤ ~~n/2~~ n − 2. Every
> balanced fan F ⊆ ℝⁿ of codimension k with positive weights is good. In particular:
> * Re(C) ∩ Trop W ≠ {0} for every irreducible W ⊆ (ℂ^×)ⁿ of codimension k and every
>   k-dimensional cone C without real points.
> * Lemma O never applies to a product X × W in the range 2 ≤ dim X ≤ ~~n/2~~ n − 2, nor, by
>   Theorem RB, for dim X = n − 1.
> * Theorem G holds for **every** schön W.
>
> *Revised in review, REVIEW.md #A3: the range was 2 ≤ k ≤ n/2.*

*Proof of Corollary W.* Induction on k.
* k = 2 is Theorem A (n ≥ 4).
* For k ≥ 3, π_*F is balanced with positive weights (images of distinct cones add), of the same
  dimension n − k, and of codimension k − 1 in ℝ^{n−1}. Also ~~2(k − 1) ≤ n − 1~~
  k − 1 ≤ (n − 1) − 2 (review, #A3).
* So supp π_*F is good by induction, and Theorem SW applies. ∎

*Proof of Theorem SW.*
* **The swept fan.** Σ′ := F + ℝw = π⁻¹(supp π_*F) is the support of the balanced fan
  π^*π_*F, of codimension k − 1. It is good by Lemma Cyl.
  * Its maximal cones are the *sheets* σ + ℝw, for σ maximal in F.
  * Since 2(n − k) ≥ n, distinct sheets may cross. They do so along sets of codimension ≥ 1 in
    each sheet.
* **Sheet functions.**
  * For each σ, fix a linear μ_σ with μ_σ|_{span σ} = 0 and μ_σ(w) = 1. On the sheet, μ_σ is
    the coordinate s along w.
  * Put u_σ := |μ_σ∘Re|, a Lipschitz psh function on ℂⁿ.
  * On a common face τ + ℝw (τ a facet of F), all μ_σ with σ ⊃ τ coincide.
* **Currents.**
  * Write S = Σ_σ S_σ, with S_σ := lim [AC] ∧ (T_{σ+ℝw})_ε along a common subsequence. For
    a.e. A, S ≠ 0 by Proposition C, applied to Σ′.
  * Put μ := Σ_σ dd^c(u_σ S_σ) and μ_r := Σ_σ dd^c(max(u_σ, r) S_σ).
* **Lemma T, sheet by sheet.** For a.e. A:
  1. *Inside a sheet.* S_σ is woven by curves AC ∩ π_{σ+ℝw}⁻¹(w′), on which μ_σ∘Re is harmonic.
     So the only contribution is at the crease s = 0, that is over relint σ, where it equals
     2κ m_σ (π_σ|_{AC})^*Θ_k.
  2. *At a face τ + ℝw.* There the S_σ with σ ⊃ τ glue to a closed current, and s is a
     single-valued PL function of the form ℓ_τ + ψ∘q. Its divisor weight is
     c(s) = −μ_{σ₀}(Σ_σ m_σ v_σ) = 0, because F is balanced at τ (Σ m_σ v_σ ∈ span τ). So
     the face contributes nothing.
  3. *At crossings.* Each crossing sheet is separately closed there, so it is treated on its
     own.
  4. ~~*Exceptional sets* carry no mass, as in Lemma T.~~
     *Revised in review, REVIEW.md #A2.* This is not literally "as in Lemma T". The S_σ are not
     closed, and near cells of codimension ≥ 2 the u_σ need not glue to one function, so
     Chern–Levine–Nirenberg cannot be applied to dd^c(u_σ S_σ). A priori μ is only a
     distribution near E. Sheets of one star can cross arbitrarily close to such a cell when
     span σ₁ + span σ₂ = ℝⁿ. The replacement argument:
     * *Grouping.* Since w ∉ span σ for every σ, π|_F is finite-to-one. Fix ζ₀, put
       x₀ := Re ζ₀, and write π⁻¹(π(x₀)) ∩ F = {a₁, …, a_p} with a_j ∈ relint τ_j. If a_j and
       a_{j′} lie in one cone σ, then a_j − a_{j′} ∈ ℝw ∩ span σ = 0. So every sheet through x₀
       is σ + ℝw with σ ⊇ τ_j for exactly one j. Near ζ₀, S^{(j)} := Σ_{σ⊇τ_j} S_σ is closed,
       because star_F(τ_j) is balanced. On supp S_σ (σ ⊇ τ_j) one has u_σ(ζ₀) = |s_j|, where
       x₀ = a_j + s_j w, and |u_σ − |s_j|| ≤ L·r on B_{2r}(ζ₀).
     * *Estimate on adapted balls.* Take a ball B = B_{2r}(ζ₀) meeting only sheets through x₀.
       Balls centred on a cell δ at distance ≥ M·r from ∂δ have this property, for a constant M
       of the polyhedral complex. For χ ∈ C_c^∞(B),
       ⟨μ, χ⟩ = Σ_j Σ_{σ⊇τ_j} ⟨(u_σ − |s_j|) S_σ, dd^c χ⟩, since each ⟨|s_j| S^{(j)}, dd^c χ⟩ = 0.
       Hence |⟨μ, χ⟩| ≤ L r · mass(S, B) · ‖dd^c χ‖_∞ ≤ C r^k when ‖χ‖_{C²} ≤ C r^{−2}.
     * *Conclusion.* Let ν be the measure given by items 1–3 off E. It is locally finite and
       does not charge E. So μ − ν is a distribution supported on E. Cover E ∩ (compact) by
       N(r) = O(r^{1−k} log(1/r)) adapted balls, working down the strata of the cell complex.
       Take a partition of unity χ_i with ‖χ_i‖_{C²} ≤ C r^{−2} that equals 1 near E ∩ supp f,
       for a test function f. Then
       |⟨μ − ν, f⟩| ≤ Σ_i |⟨μ, fχ_i⟩| + ‖f‖_∞ ν(N_{Cr}(E)) ≤ C_f r log(1/r) + o(1) → 0.
       So μ = ν. The same argument applies verbatim to μ_r, since max(u_σ, r) is Lipschitz and
       equals max(|s_j|, r) + O(r) on each group. At the origin there is one group, all sheets
       with s = 0. This replaces the appeal to Lemma N, which needs a closed current.

  Hence μ = 2κ Σ_σ m_σ 1_{Re⁻¹(relint σ)} (π_σ|_{AC})^*Θ_k ≥ 0 is carried over F. Likewise
  μ_r ≥ 0: the creases at |s| = r are convex, and faces contribute 0.
* **Conclusion.** Suppose Re(AC) ∩ F = {0}.
  * Then μ = 0, using ~~Lemma N~~ item 4 at the origin (REVIEW.md #A2).
  * Each u_σ ≥ c|ζ| on supp S_σ, by compactness.
  * The proof of Lemma J goes through verbatim with uT replaced by Σ_σ u_σ S_σ. It uses only
    integration by parts against test functions and against |ζ|², the positivity of μ_r, and
    the exhaustion property.
    *Checked in review (REVIEW.md #A2).* Yes, once item 4 has shown that μ and μ_r are the
    measures ν and ν_r. Choose χ ∈ C_c^∞ equal to 1 on a large ball. Step 1:
    ⟨μ_r, χ⟩ = Σ_σ ⟨max(u_σ, r) S_σ, dd^c χ⟩ = Σ_σ ⟨u_σ S_σ, dd^c χ⟩ = ⟨μ, χ⟩ = 0, since dd^c χ
    is supported where u_σ > r on supp S_σ. As μ_r ≥ 0, μ_r = 0. Step 2:
    G := Σ_σ (max(u_σ, r) − u_σ) S_σ has compact support and dd^c G = μ_r − μ = 0. So
    Σ_σ ∫ (max(u_σ, r) − u_σ) ω ∧ S_σ = ⟨dd^c G, |ζ|²⟩ = 0, every term is ≥ 0, and each
    S_σ = 0 on {u_σ < r}, for every r. The boundary terms of the individual S_σ at faces never
    appear on their own: they sit inside the local computation of μ and μ_r, through the
    grouping of item 2 and the closedness of each S^{(j)} in item 4.
  * So S = 0, a contradiction. Hence Re(AC) ∩ F ≠ {0} for a.e. A, and for all A by the limit
    argument. ∎

**Remark (review, REVIEW.md #A3): the proof does not use k ≤ n/2.** With the repairs #A1 and
#A2, no step of Theorem SW, or of its inputs (Proposition C, Lemma W⇒I, Lemmas Cyl, J and T),
uses 2k ≤ n:
* the incidence count of #A1 is uniform in k;
* for a.e. A, the fibres of π_{σ+ℝw}|_{AC} are curves, since dim AC ∩ span_ℂ(σ, w) = 1, for
  every k, so the mass bound r^{k+1} holds;
* crossing sheets are treated sheet by sheet, and the grouping of #A2 needs only that π|_F is
  finite-to-one.

The sentence "since 2(n − k) ≥ n, distinct sheets may cross" says when crossings occur; it is
not used. The induction (n, k) → (n − 1, k − 1) of Corollary W ends at (n − k + 2, 2), where
Theorem A needs n − k + 2 ≥ 4. So the same proof gives Corollary W for **2 ≤ k ≤ n − 2**, and
k = n − 1 is Theorem RB (`LOW_PROJECTION.md`). This extension is [P]. It was found in review
and, like the rest of this section, needs an independent check.

**Why this is plausible, and where the complex structure enters.**
* The argument is a maximum principle. The contact set of AC with the swept fan carries a
  non-zero positive closed current (Proposition C). The sheetwise coordinate s along w is
  harmonic on it, because F is balanced. So s cannot keep one sign, and its zero set is
  F ∩ Re(AC).
* The complex structure is used in three places:
  * finite projections, in Proposition C;
  * pluriharmonicity of Re of holomorphic functions on the leaves, in Lemma T;
  * plurisubharmonicity, in Lemma J.

  The purely topological analogue is false (`LOW_PROJECTION.md` §3: a closed symmetric cone that
  meets every plane but misses a fan).

**Consistency check.** The same argument with k = 2 (n ≥ 4) starts from the trivial case
k = 1, where Re(ℂζ) is a 2-plane and every tropical hypersurface is good. It reproves Theorem A,
whose topological proof (linking numbers and Hopf fibres) is entirely different. So the sweep
argument contradicts nothing known; it is a pluripotential version of that linking argument.

**Status.** Theorem SW and Corollary W are new and paper-level. They supersede the special cases
of §5–6, *if* Lemma T and its sheetwise use are right. I have checked:
* the local computations: faces, creases, crossings;
* the exceptional-set dimensions, in the range 2k ≤ n;
* that Lemma J needs only the stated positivity.

Because the conclusion is so much stronger than everything before it, it needs an independent
check before it is relied on. The older, convex-only results (Theorems P♭ and M, Corollaries PP
and MR) do not depend on Lemma T.

*Review (REVIEW.md #A1–#A3).* One referee pass has now been made. Every step was re-derived:
* the face gluing (the divisor weight of the sheet coordinate is 0 by balancing at τ);
* crossings;
* creases;
* the J-argument;
* the inputs Proposition C, Lemma W⇒I, Lemma Cyl and Theorem A.

Two gaps were found and repaired: the incidence count of Lemma T (#A1), and the exceptional sets
for the non-closed sheet currents (#A2). After the repairs Theorem SW and Corollary W are [P].
The range extends to 2 ≤ k ≤ n − 2 (#A3).

**Closure properties of 𝔊.** The class 𝔊 of good fans:
* contains every balanced fan of codimension ≤ 2 (`RI_DIM2.md` Theorem A, n ≥ 4);
* is closed under real-linear automorphisms, larger supports, Hausdorff limits of supports,
  cylinders (Lemma Cyl) and Lemma Sub;
* is closed under stable hypersurface sections Σ′ ↦ Σ′ ·_st Y(Δ), provided no maximal cone of
  Σ′ lies in L_Δ (Theorem P♭).
* is closed under taking effective divisors D = div(φ|_{Σ′}) ≥ 0 of PL functions that have a
  linear minorant on Σ′ with contact set inside supp D (Theorem Q).

## 6. Matroids

*If Corollary W holds, every Bergman fan B(M) is good. This section records what the convex
(Theorem M) and minorant (Corollary QM) routes reach on their own.*

> **Corollary MR.** Call M *principal-reducible* if it has corank ≤ 2, or if some non-coloop v
> has a principal modular cut in M∖v (more generally, a convex modification function) with
> M∖v principal-reducible. Then B(M) is good.

*Proof.* Induction on the corank. The step uses `RI_NONCI.md` Proposition Q(a) and Theorem M
with P = Δ_{c∖v}. ∎

More generally, B(M) is good if M has an elementary lift N (M an elementary quotient of N)
satisfying three conditions:
* B(N) is good;
* the modification function f_N (div f_N = B(M) on B(N)) is the restriction of a support
  function h_P;
* no maximal cone of B(N) lies in L_P.

On a matroid fan, a rational function with given divisor is unique up to linear functions
(Francois–Rau). So for *matroidal* Σ′ = B(N), this LP test is exhaustive.

**Survey of corank-3 test cases** (`num/good_fans/principal_survey.py`, `num/good_fans/lift_lp.py`,
`num/good_fans/minorant_lp.py`).
Each M is the dual of a rank-3 configuration of points.

| configuration (= M*) | n | principal elements | elements with a linear minorant | lifts N with convex f_N | good by the convex route | good via Lemma T |
|---|---|---|---|---|---|---|
| triangle with side points and a generic point (M_△) | 7 | 1, 3, 5 | 1–6 | 3 of 81 | Corollary MR | yes |
| 3-point lines {1,2,3}, {1,4,5}, {1,6,7} concurrent at 1, a fourth line {3,5,6}, and a generic point | 8 | 1 | 1–7 | | Corollary MR | yes |
| 2 disjoint 3-point lines and 2 generic points | 8 | 1–6 | all | | Corollary MR | yes |
| 8 generic points (uniform) | 8 | all | all | | Corollary MR | yes |
| M(K₄) (complete quadrilateral, four 3-point lines) and a generic point | 7 | none | **1–6** | 0 of 55 | open | Corollary QM, and Corollary W |
| non-Fano plane (six 3-point lines) | 7 | none | none | 0 of 23 | open | Corollary W only |
| Pappus configuration (nine 3-point lines) | 9 | none | none | 0 of 157 | open | Corollary W only |

The minorant column is from `num/good_fans/minorant_lp.py`; P_v ≠ ∅ is tested by LP.

In the last three rows, no stable hypersurface section of any *matroidal* codimension-2 fan gives
B(M), whether convex or positive. By Theorem P♭ it would suffice to find any balanced codimension-2 fan Σ′ and polytope Δ
with Σ′ ·_st Y(Δ) = c·B(M), but Σ′ must be genuinely new.

> **Remark S (convex sweeps do not work).** Let F be a matroid fan of a simple matroid, and w
> generic. Then no convex function on Σ′ := F + ℝw has divisor supported on F. The sheetwise
> non-convex function |s| of Theorem SW does. The same holds for
> F + (tropical line in a plane).

*Proof.*
* **No kinks off F.** Off F the divisor vanishes, so by convexity φ is linear on each half
  σ + ℝ_{≥0}(±w).
* **Constant slope.** By continuity across codimension-1 faces, φ(x + sw) = φ(x) + c^± s, with
  constants c^±.
* **φ is linear on F.** The divisor at τ + ℝ_{>0}w equals div(φ|_F) at τ. So div(φ|_F) = 0, and
  φ|_F = λ is linear (Francois–Rau).
* **φ is globally linear.** φ − λ is convex, homogeneous and zero on F, and the convex hull of F
  is ℝⁿ (it contains every e_i and −𝟙). So φ − λ ≤ 0 everywhere, hence φ ≡ λ and the divisor is
  0. ∎

**Algebraic reformulation.** For W linear with matroid M, we want a variety W′ ⊇ W of one
dimension more and a polynomial g with two properties:
* W′ ∩ V(g) ∩ (ℂ^×)ⁿ = W;
* Trop W′ meets Y(Δ_g) properly.

Then Corollary PP gives B(M) good.
* Linear W′ never works, by the survey.
* The naive non-linear W′ = {ℓ₁ = 0, aℓ₂ + z₁ℓ₃ = 0}, with g = ℓ₂, does not work either. Its
  boundary component {ℓ₁ = ℓ₂ = z₁ = 0} produces a 5-dimensional cone of Trop W′ inside
  Y(Δ_{ℓ₂}), so the intersection is improper.

## 7. What Theorem G now covers

The products X × W in the range 2 ≤ dim X = codim W ≤ n/2 for which, for almost every real
linear image of X and every choice of constant terms, there are infinitely many exponential
points (modulo Theorem E_m). W must be schön.

| W | Why Trop W is good |
|---|---|
| **any W of dimension ≥ 2** (new, needs an independent check) | Corollary W (Theorem SW + Theorem A) |
| any W of codimension 2 | `RI_DIM2.md` Theorem A |
| generic complete intersections | `RI_HIGHER.md` Theorem MA |
| W₂ ∩ t₃V(g₃) ∩ ⋯ with generic translates (any Newton polytopes satisfying the L_Δ condition) | `RI_NONCI.md` Corollary P with Theorem P♭ |
| W₂ ∩ V(g₃) ∩ ⋯, each intersection tropically proper (no genericity) | Corollary PP |
| linear spaces with a principal-reducible matroid (M_△, uniform matroids, towers of principal extensions) | Corollary MR |

As far as I know, none of these is covered by the known cases of EAC:
* Brownawell–Masser need dim π₁ = n;
* Mantova–Masser need dim π₁ = 1;
* Gallinaro needs a linear additive factor.

## 8. Numerical checks

**Theorem G for X × W(M_△)** (`num/good_fans/eac_mtri.py`, `num/good_fans/eac_mtri_sheets.py`).
The setup:
* W = ker V ∩ (ℂ^×)⁷ is the 4-dimensional linear space of M_△ (`RI_NONCI.md` §7).
* X = {Φ = x} is cut out by 4 random complex quadrics with linear terms (seed 7), so C = Z(Φ_top)
  is a 3-dimensional cone in ℂ⁷.

The results:
1. **Contacts.** Isolated contacts of C with relint of maximal cones of B(M_△) were found for
   173 of the 174 maximal chains of flats.
   * The search used 6 bounded least-squares starts per chain, with a, |b| > 0.02 and
     det ≠ 0 for the Jacobian in ω.
   * For random C, contacts are abundant. So this checks the mechanism, not goodness, which
     concerns all C.
2. **Full system.** Starting at y₀ = K Re ζ₀ + 2πi·round(K Im ζ₀/2π) + δ, with δ the end point of
   W along the flag, 60-digit Newton on V e^y = 0, Φ(y) = x converges:
   * for K = 6–48, 4 flags and x ∈ {0, 3+4i, −50}, every run reached residual ≤ 10⁻⁴⁰;
   * at K = 48, |y/K − ζ₀| = 0.08–0.39. The full Newton may change sheet.
3. **Fixed sheets, in Theorem E_m's own coordinates.**
   * The coordinates are log s = V_log w + Eλ, with λ solving V s = 0 from the end point. The
     outer Newton runs in w ∈ ℂ⁴, with the sheet k = round(Kθ) held fixed.
   * Runs: 3 flags × 3 values of x × K ∈ {8, 16, 32, 64, 128}.
   * **27 of 27 runs with K ≥ 32 converge.** The 11 failures, out of 18 runs, are all at
     K ≤ 16, before the asymptotic regime.
   * The independent full-system residual is ≤ 10⁻⁵⁶.
   * K·|y/K − ζ₀| is 5.3–5.8 at K = 128 for all 9 pairs (flag, x). So y = Kζ₀ + O(1), as E_m
     predicts.
   * Different K give points at mutual distance ≥ 33.8, so these are distinct exponential points.

So the chain contact → isolated root → E_m → exponential points works numerically for a
non-complete-intersection W whose tropicalisation (a corank-3 matroid fan) is good only by
`RI_NONCI.md` §8 and this note.

**Matroid survey.** See §6 and `num/good_fans/*.out`. The control case M_△ reproduces
`num/matroid/quotient_lp.out`: 81 lifts, of which exactly the 3 vertex deletions are convex.

## 9. What remains

0. **An independent check of Lemma T, Theorem Q and Theorem SW.** If they hold, items 1 and 2
   below about goodness are settled. What then remains on the RI side is degenerate contact and
   real loci (items 2–3).
1. **(Without Lemma T.) The three open corank-3 matroids** of §6, and in general fans that are not stable
   hypersurface sections of good fans.
   * By Remark S, a convex route needs a genuinely new non-matroidal codimension-2 Σ′ ⊇ B(M).
   * Algebraically, one needs a tropically proper hypersurface section W = W′ ∩ V(g) that is
     exact in the torus.
   * Goodness depends only on supp Σ ∪ (−supp Σ). A good balanced fan inside
     B(M) ∪ −B(M) would also suffice.
2. **Degenerate contact** (lower faces, non-isolated contact). It would remove the exceptional
   set of Theorem G(b), and with it the "real loci" residue for products.
3. **Real loci in general**, for Bays–Kirby K-generic parameters (`END_ROUCHE_GENERAL.md` §6).
4. **Zariski density** in Theorem G, and **Theorem E_m** at the level of a referee check.
