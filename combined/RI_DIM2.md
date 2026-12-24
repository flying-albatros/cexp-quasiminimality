# Conjecture RI when dim π₁(V) = 2

This note continues `LOW_PROJECTION.md`. That note reduced EAC for products X × W in the range
2 ≤ k = dim X ≤ n/2, with X complex, to **Conjecture RI**: the real part Re(C_X) of the
asymptotic cone of X meets the tropical fan Trop(W).

**Summary.**
* **Theorem A (proved, every n ≥ 4).** If C ⊆ ℂⁿ is a complex algebraic cone of dimension 2 with
  no real points and Σ ⊆ ℝⁿ is any balanced fan of dimension n − 2 with positive weights, then
  **Re(C) ∩ Σ ≠ {0}**.
  * There is no hypothesis on the degree. This covers even degree, the top case n = 4, and the
    whole sub-top range k = 2 < n/2.
  * The proof is homological and short (§3). Two ingredients:
    * The great circles Re(ℂζ) ⊆ Re(C) are images of the Hopf fibres of S(C) → ℙ(C), whose
      class is **torsion** of order deg C.
    * Orienting each cone of Σ against a plane P, with weight W_σ·|det(σ,P)|, gives a cycle by
      balancing. It links the great circle S(P) with linking number equal to the stable
      intersection number, which is **positive**.
* **Consequence for EAC.** Lemma O, the only obstruction found in `LOW_PROJECTION.md`, never
  applies when dim π₁ = 2. **There is no counterexample to EAC of that kind with
  dim π₁(V) = 2.**
* **Theorem B (generic contact).** For almost every real linear image of C, Re(C) meets the
  *relative interior* of a maximal cone. By Lemma S, the transversality hypothesis of Theorem
  R(ii) then holds automatically, so X × W has infinitely many exponential points.
* **Theorem C (n = 4, convexity).** For cones C ⊆ ℂ⁴ satisfying a local condition (LC), every
  component of ℝ⁴ ∖ Re(C) is an open convex cone lying in a half-space.
  * (LC) concerns C alone, and I argue in §5 that it holds generically.
  * For such C, Re(C) meets every relevant fan at an **interior** point of Re(C), in the
    relative interior of a maximal cone.
  * Numerically, all 7 cones tested have convex complement components.
* **Open.**
  * Degenerate contact, where Re(C) meets Σ only along lower-dimensional faces. This is of
    positive codimension.
  * Every k ≥ 3 (§7).
  * Non-products.
* **Correction to `LOW_PROJECTION.md` §7.** For two complex quadrics, the "9% of directions
  missing" figure for one seed was wrong: least squares had missed witnesses with
  |Im ζ| ≈ 60·|Re ζ|. Exact slicing gives 0.5% (§8).

All proofs are written out on paper only and are not machine-checked. The identities used in §2
are checked numerically in `num/realpart/linkcheck.py`.

---

## 1. Setting

* **The cone.** C ⊆ ℂⁿ is a complex algebraic cone of pure dimension 2 with C ∩ ℝⁿ = {0}. Since C
  is a complex cone, this is equivalent to C ∩ iℝⁿ = {0}. So Re: C → ℝⁿ is proper and Re(C) is a
  closed cone.
* **The planes P_ζ.** For ζ ∈ C ∖ 0, put P_ζ := Re(ℂζ) = span_ℝ(Re ζ, Im ζ).
  * This is a 2-plane: if Re ζ and Im ζ were parallel, then ζ ∈ ℂ·v with v real, so v ∈ C.
  * **Re(C) = ⋃_{[ζ] ∈ ℙ(C)} P_ζ.**
  * Re: ℂζ → P_ζ is a real-linear isomorphism. So the unit circle of ℂζ maps homeomorphically
    onto the great circle S(P_ζ).
* **The fan.** Σ ⊆ ℝⁿ is a polyhedral fan of pure dimension n − 2 with positive weights W_σ,
  balanced in the metric sense: for every (n−3)-face τ,
  Σ_{σ⊃τ} W_σ ν_{σ,τ} = 0,
  where ν_{σ,τ} is the unit vector in span σ, orthogonal to span τ, pointing into σ.
  * A rational fan balanced with integer weights m_σ in the usual tropical sense satisfies this
    with W_σ = m_σ·covol(ℤⁿ ∩ span σ).
  * To see this, note that the lattice normal u_{σ/τ} has component (covol Λ_σ / covol Λ_τ)·ν_{σ,τ}
    orthogonal to span τ. Project the tropical balancing condition orthogonally to span τ.
* **The link.** Γ := Σ ∩ S^{n−1} is the link of Σ, of dimension n − 3.

## 2. Three lemmas

> **Lemma T (Hopf torsion).** Let Z₁ be an irreducible component of ℙ(C), of degree δ₁ ≥ 1, with
> normalisation Ẑ₁ → Z₁. Let Ŝ₁ → Ẑ₁ be the unit circle bundle of the pull-back of 𝒪(−1). Then
> the class f of a fibre satisfies δ₁·f = 0 in H_1(Ŝ₁; ℤ).

*Proof.* The Euler number of Ŝ₁ is the degree of the pulled-back 𝒪(−1), namely −δ₁. In the Gysin
sequence H_2(Ẑ₁) → H_0(Ẑ₁) → H_1(Ŝ₁), the first map is multiplication by ±δ₁. The second map
sends the point class to f. ∎

The map F̂: Ŝ₁ → S^{n−1}, (p, ζ) ↦ Re ζ/|Re ζ|, is well defined and continuous because
C ∩ iℝⁿ = {0}. It sends the fibre over p homeomorphically onto the great circle S(P_ζ).

> **Lemma B (the tropical cycle oriented against a plane).** Fix an oriented real 2-plane
> P ⊆ ℝⁿ. For each maximal cone σ:
> * set w_σ(P) := W_σ·|det(σ, P)|, the volume of the parallelotope spanned by orthonormal bases of
>   span σ and of P. This is 0 if span σ ∩ P ≠ 0;
> * when w_σ(P) ≠ 0, orient σ so that [σ] ∧ [P] = [ℝⁿ].
>
> Then Σ_P := Σ_σ w_σ(P)·[σ] is a locally finite cycle in ℝⁿ, with real coefficients.

*Proof.* Fix an (n−3)-face τ and an orientation o_τ of it.
* **Degenerate case.** If span τ ∩ P ≠ 0, every cone σ ⊃ τ has w_σ(P) = 0, and there is nothing
  to check.
* **Setup.** Otherwise V := span τ ⊕ P is a hyperplane. Let η be its unit normal.
* **Weights.** Write ν_σ := ν_{σ,τ}. Since span σ = span τ ⊕ ℝν_σ, we get
  |det(σ,P)| = |det(τ,P)|·|⟨ν_σ, η⟩|.
* **Orientations.** The cone σ, oriented as above, equals ε_σ·(ν_σ ∧ o_τ). Since
  (ν_σ ∧ o_τ) ∧ [P] = sign⟨ν_σ,η⟩·(η ∧ o_τ ∧ [P]), we get ε_σ = s₀·sign⟨ν_σ, η⟩, where s₀ does
  not depend on σ.
* **Boundary at τ.** Up to a global sign, the boundary of Σ_P at τ is
  Σ_σ w_σ(P) ε_σ = s₀ |det(τ,P)| Σ_σ W_σ ⟨ν_σ, η⟩ = s₀ |det(τ,P)| ⟨Σ_σ W_σ ν_σ, η⟩.
  This vanishes by balancing. ∎

> **Lemma L (linking equals stable degree).** Let P be an oriented 2-plane with P ∩ Σ = {0}, and
> set c_P := Σ_P ∩ S^{n−1}. This is an (n−3)-cycle supported in Γ. Then
> lk_{S^{n−1}}(S(P), c_P) = ± deg_P(Σ),
> with a universal sign. Here deg_P(Σ) := Σ w_{σ(x)}(P), summed over the points
> x ∈ (P + v) ∩ Σ, for v outside a nowhere-dense set. Moreover deg_P(Σ) ≥ w_{σ₀}(P) for every
> σ₀ with span σ₀ ⊕ P = ℝⁿ.

*Proof.*
* **Push-forward.** Let π: ℝⁿ → ℝⁿ/P. Orient ℝⁿ/P compatibly with [ℝⁿ] = [ℝⁿ/P] ∧ [P].
  * Every cone with w_σ(P) ≠ 0 maps injectively and orientation-preservingly onto a full cone.
  * So π_*Σ_P is a top-dimensional cycle in ℝⁿ/P, hence of constant density λ.
  * λ is a sum of non-negative terms, and the term from σ₀ appears over int π(σ₀).
  * Generic v avoids the images of the cones with w = 0 and of lower faces.
* **Linking.** In a large ball B_R take two chains:
  * D := (P + v) ∩ B_R, with |v| ≪ R. Its boundary is isotopic to R·S(P) in S_R ∖ R·c_P,
    because S(P) is at positive distance from Γ;
  * E := Σ_P ∩ B_R.

  They meet transversally at the points of (P + v) ∩ Σ, each with sign +1, because
  [P] ∧ [σ] = [σ] ∧ [P] (2(n−2) is even).
* The standard identity lk_{∂B}(∂D, ∂E) = ±D·E gives the claim. ∎

**Numerical check** (`num/realpart/linkcheck.py`). On 6 random balanced 2-fans in ℝ⁴ (products of
tropical lines and Bergman fans of planes, under integer maps) with random P:
* the boundary of Σ_P at every ray vanishes to 10⁻¹⁴;
* the linking number, computed independently by counting crossings with a hemisphere bounded by
  S(P), equals −deg_P(Σ) exactly. The sign is a convention.

## 3. Theorem A: weak RI in complex dimension 2

> **Theorem A.** Let n ≥ 4, let C ⊆ ℂⁿ be a complex algebraic cone of pure dimension 2 with
> C ∩ ℝⁿ = {0}, and let Σ ⊆ ℝⁿ be a balanced fan (metric sense, positive weights) of pure dimension
> n − 2. Then Re(C) ∩ Σ ≠ {0}.

*Proof.*
* **Step 0 (a convenient position).** Real linear maps commute with Re and preserve the
  hypotheses: Re(AC) = A·Re(C) and AC ∩ ℝⁿ = A(C ∩ ℝⁿ) = 0.
  * The statement passes to limits. If x_j are unit vectors in A_j Re(C) ∩ Σ with A_j → I, then
    a limit point of A_j⁻¹x_j/|A_j⁻¹x_j| lies in Re(C) ∩ Σ.
  * Moving C by such A moves a plane P_{ζ₁} (ζ₁ ∈ C₁ := cone over Z₁) to any nearby plane.
  * So we may assume P₁ := P_{ζ₁} satisfies span σ₀ ⊕ P₁ = ℝⁿ for some maximal cone σ₀.
* **Step 1.** Suppose Re(C) ∩ Σ = {0}. Then F̂(Ŝ₁) ⊆ S^{n−1} ∖ Γ.
* **Step 2.** By Lemma T, δ₁·[S(P₁)] = F̂_*(δ₁ f) = 0 in H_1(S^{n−1} ∖ Γ; ℤ).
* **Step 3.** The cycle c_{P₁} is supported in Γ.
  * Since n − 1 ≥ 3, lk(·, c_{P₁}) is a well-defined homomorphism H_1(S^{n−1} ∖ Γ; ℤ) → ℝ.
  * By Step 2, δ₁·lk(S(P₁), c_{P₁}) = 0.
  * By Lemma L, |lk(S(P₁), c_{P₁})| = deg_{P₁}(Σ) ≥ w_{σ₀}(P₁) > 0. Contradiction. ∎

**Remarks.**
* **Theorem RB is the special case** where Σ is a single (n−2)-plane U, for k = 2.
* **A tropical counterpart, by the same proof.** A balanced fan of dimension d meets every linear
  subspace L of dimension > n − d nontrivially. Choose P ⊆ L of dimension n − d transverse to a
  cone; then S(P) bounds in S(L) ⊆ S^{n−1} ∖ Γ.
* **What the proof does not use.**
  * The degree or its parity: the torsion order δ₁ can be any positive integer.
  * Rationality, connectedness or irreducibility of Σ.
  * Anything about C beyond the circle bundle Ŝ₁ with non-zero Euler number whose fibres map to
    great circles.
* **Why the purely topological version fails.** In `LOW_PROJECTION.md` §3, a closed symmetric cone
  meets every plane but misses a fan. Such a cone is not a union of a *circle bundle's worth* of
  planes with non-zero Euler number. This is precisely what the complex structure adds.

## 4. From weak to strong contact

Theorem R(ii) needs a smooth ζ₀ ∈ C with Re ζ₀ ∈ relint σ, for a maximal cone σ, and
T_{ζ₀}C ∩ span_ℂ σ = {0}. The transversality part comes for free.

> **Lemma S.** Let σ be a maximal cone with Re(C) ∩ relint σ ≠ ∅ and C ∩ span_ℂ σ = {0}. Then
> some smooth ζ₀ ∈ C has Re ζ₀ ∈ relint σ and T_{ζ₀}C ∩ span_ℂ σ = {0}.

*Proof.*
* **Finiteness.** The projection π_σ: C → ℂⁿ/span_ℂ σ ≅ ℂ² is defined over ℝ and finite, so open.
* **Bad points.** The bad points (singular, or critical for π_σ) form a finite union of complex
  lines ℂη.
* **The real cone R_σ.** Points over relint σ lie in R_σ := π_σ⁻¹(iℝ²). Because π_σ is open,
  R_σ has real dimension ≥ 2 near each of its points.
* **Bad lines meet R_σ in little.** Each bad line meets R_σ in at most a real line, since
  π_σ(η) ≠ 0.
* **Conclusion.** The set Re⁻¹(relint σ) ∩ C is non-empty and open in R_σ, so it contains a good
  point. ∎

> **Theorem B (generic contact).** Fix C and Σ as in Theorem A. For almost every A ∈ GL_n(ℝ),
> Re(AC) meets relint σ for some maximal cone σ, and AC ∩ span_ℂ σ = {0} for all σ. So Lemma S
> applies to AC.

*Proof.*
* **Transversality.** The map (A, p) ↦ A Re ζ/|A Re ζ| on GL_n(ℝ) × Ŝ_i is a submersion. By
  parametric transversality, for almost every A the map F̂_A is transverse to every stratum of
  Γ: the links of relative interiors of faces, over every component Z_i.
* **Dimension count.** A stratum of codimension c in S^{n−1} has a preimage of dimension 3 − c.
  So faces of dimension ≤ n − 4 are missed.
* **Codimension-3 strata are not enough.** Suppose Theorem A's contact point lies only on an
  (n−3)-face τ.
  * There F̂_A is an embedding of a 3-disc transverse to the stratum.
  * Near the contact point, Γ is (link of τ) × (the rays of the star of τ in the normal 3-space).
  * So the disc also meets the adjacent maximal strata.
* **The condition AC ∩ span_ℂ σ = 0.** It fails only on a proper real-algebraic set of A:
  complexified real subspaces are Zariski dense among complex ones. ∎

The transverse contact of Theorem B is stable under small perturbations of C. So strong contact
holds on an open dense set within any family of cones stable under GL_n(ℝ). An example is the
asymptotic cones of complete intersections of fixed degrees. What remains is **degenerate
contact**, where Re(C) ∩ Σ lies in faces of dimension ≤ n − 3, or touches maximal cones only
tangentially. It is of positive codimension, but not excluded.

## 5. n = 4: the complement of Re(C) is convex

For n = 4 there is a second, independent argument. It gives more, an interior contact point,
under a condition on C alone that does not refer to Σ.

> **Lemma F (folds are convex from outside).** Let C ⊆ ℂ⁴ be as above, and let ζ₀ ∈ C be a smooth
> point where Re|_C has a fold. Near y₀ = Re ζ₀, take linear coordinates (x′, t) with
> t = ⟨ν, x − y₀⟩. In them, the image of a neighbourhood of ζ₀ is {t ≤ ψ(x′)} with ψ convex. So
> the complement of this local image is locally convex.

*Proof.*
* **Two expressions for one Hessian.** h := t∘Re is the real part of the linear holomorphic
  function ⟨ν, ·⟩ on C, and it is critical at ζ₀.
  * In fold coordinates, h = ψ(x′) − s², so Hess_{ζ₀}(h|_C) = Hess ψ(0) ⊕ (−2).
  * Intrinsically, Hess_{ζ₀}(h|_C) = Re q, where q is the holomorphic Hessian on T_{ζ₀}C ≅ ℂ².
* **Rank of q.** Since C is a cone, q(ζ₀, ·) = 0: parametrise C by λζ(s); then
  ⟨ν, λζ(s)⟩ = λ g(s) with g(0) = g′(0) = 0. So rank q ≤ 1.
* **Signature.** Re q ≠ 0 (it has the −2), so Re q has signature exactly (1, 1). Hence Hess ψ(0)
  is positive semi-definite of rank 1. The null directions are the plane P_{ζ₀}, which consists of
  critical points with constant tangent hyperplane.
* **Convexity of ψ.** The same holds at every fold point near ζ₀. So the fold sheet has
  positive semi-definite second fundamental form towards the complement, and ψ is convex. ∎

At a cusp, the normal height along the kernel curve has a non-zero cubic term, and the local
image is a full neighbourhood. This follows by the intermediate value theorem, uniformly for
nearby fibres.

**Condition (LC).** Every boundary point y ≠ 0 of Re(C) has a neighbourhood N with N ∖ Re(C)
convex.

(LC) holds if C satisfies the following conditions (G):
* (G1) C ∩ C̄ = {0}. Then every fibre of Re|_C is finite, since it lies in C ∩ (2y − C̄).
* (G2) ℙ(C) is smooth.
* (G3) Every critical point is a fold or a non-degenerate cusp, and T_ζC ∩ ℝ⁴ has dimension
  ≤ 1.

Under (G), near a boundary point Re(C) is a finite union of fold images {t_i ≤ ψ_i}. Regular
and cusp preimages would make y interior. So N ∖ Re(C) = ⋂_i {t_i > ψ_i} is convex.

**(G) is generic (sketch only).** The failures have positive codimension:
* a real osculating plane of ℙ(C) gives order-3 contact: 3 conditions on a 2-dimensional
  family;
* a tangent plane with 2-dimensional real part: 4 conditions on 2;
* a degenerate cusp: 1 condition on a finite set.

Folds and cusps are stable, so (G) is open. I have not written out the full transversality
argument.

> **Lemma T′ (Tietze for cones).** Let Ũ ⊆ ℝ^m ∖ {0}, with m ≥ 3, be an open connected cone such
> that every boundary point y ≠ 0 has a neighbourhood N with N ∩ Ũ convex. Suppose ℝ^m ∖ Ũ is not
> contained in a line. Then Ũ ∪ {0} is convex and Ũ lies in an open half-space.

*Proof.*
1. **Every x ∈ Ũ sees all of Ũ ∖ ℝ_{<0}x.** The set S_x := {y ∈ Ũ : [x,y] ⊆ Ũ} is open. It is
   also closed in the connected set Ũ ∖ ℝ_{<0}x:
   * if y_j → y with y_j ∈ S_x and [x,y] ⊄ Ũ, let p be the first point of [x,y] outside Ũ. Then
     p ≠ 0, since y ∉ ℝ_{≤0}x;
   * take a ∈ [x,p) ∩ N and q ∈ (p,y] ∩ N, where N is a convex-neighbourhood ball at p. Then q is
     a limit of points of the open convex set O = N ∩ Ũ;
   * so [a,q) ⊆ O, and p ∈ Ũ, a contradiction.
2. **No antipodal pairs.** If −x ∈ Ũ, the segments from x to points near −x sweep a punctured
   neighbourhood of 0 minus the line ℝx. Then Ũ ⊇ ℝ^m ∖ ℝx, which is excluded.
3. **Conclusion.** So Ũ ∩ −Ũ = ∅. By step 1, Ũ is convex. An open convex cone not containing 0
   lies in an open half-space. ∎

> **Theorem C.** Let C ⊆ ℂ⁴ satisfy (LC), for instance (G). Then:
> * every connected component of ℝ⁴ ∖ Re(C) is an open convex cone in an open half-space;
> * let Σ be a balanced 2-fan whose link has a component Γ₀ not contained in a great 2-sphere.
>   This holds for Trop(W) with W irreducible and not in a coset of a proper subtorus. Then Γ₀
>   meets the interior of S(Re C). In particular Re(C) meets relint σ for some maximal σ, at an
>   interior point of Re(C).

*Proof.*
* **Convex components.** The first claim is Lemma T′ with m = 4. Re(C) contains planes, so its
  complement is not contained in a line.
* **Setup for the second claim.** Suppose Γ₀ ∩ int K = ∅, where K := S(Re C).
* **Γ₀ sees only one component.**
  * At each point g ∈ Γ₀ ∩ ∂K, (LC) gives a neighbourhood whose complement part is convex,
    hence lies in one component.
  * So g ↦ (component of S³ ∖ K at g) is locally constant on Γ₀.
  * Hence Γ₀ lies in the closure of a single component 𝒰 ⊆ {⟨·,e⟩ > 0}.
* **Barycenter.** Γ₀ is a balanced geodesic network. On each arc, the coordinate function f =
  ⟨·,e⟩ satisfies f″ = −f. Summing W_σ ∫f″ over the arcs gives Σ_vertices Σ W_σ ∂_t f, which is
  0 by balancing.
* **Contradiction.** So ∫_{Γ₀} f = 0 with f ≥ 0 on Γ₀. This forces Γ₀ ⊆ e^⊥, which is
  excluded. ∎

Combined with Lemma S (if C ∩ span_ℂ σ = 0) and Theorem R(ii), this gives the following for
n = 4: if C_X satisfies (LC), then X × W has infinitely many exponential points for every schön
W of dimension 2 not in a coset of a proper subtorus. Here W need not be in general position
with respect to C_X, apart from C_X ∩ span_ℂ σ = 0.

**Numerical check** (`num/realpart/convex_quadric.py`, `convex_twoquadrics.py`). Seven cones
were tested:
* four degree-2 cones, with Re(C) covering 16–64% of directions;
* three degree-4 cones, each cut out by two generic complex quadrics (so C ∩ C̄ = 0 and ℙ(C) is
  an elliptic curve), covering 66–92%.

The degree-2 cones violate (G1), because C ∩ C̄ ≠ 0 always holds in degree 2. They still have
convex complement components, which suggests that (LC) holds more widely than (G).

In every case the complement splits into antipodal pairs of components: 2 components, or 4 for
one degree-4 cone. Each component lies in an open hemisphere and contains no antipodal points.
Across about 27 000 random pairs within a component, not one geodesic met Re(C).

One degree-2 cone first showed a single non-convex component at a coarse resolution. At a finer
resolution (1.2 M points, 80 checks per edge) it split into two convex components. The degree-4
tests use exact great-circle slicing (§8), so their visibility edges are not sampled.

## 6. What this gives for EAC

> **Corollary.** Let n ≥ 4, let X ⊆ ℂⁿ be a complete-intersection surface as in Theorem R, with
> C_X ∩ iℝⁿ = {0}, and let W ⊆ (ℂ^×)ⁿ be schön of dimension n − 2.
> * Re(C_X) ∩ Trop(W) ≠ {0}. So the finiteness mechanism of Lemma O never applies.
> * If the contact is strong (Theorem B: true for almost every real linear image of C_X; for
>   n = 4 true whenever C_X satisfies (LC)) and C_X ∩ span_ℂ σ = {0}, then X × W has infinitely
>   many exponential points for every value of X's constant terms.

So, for dim π₁ = 2 and complex X, the products for which existence of infinitely many
exponential points is still open are those with degenerate contact. These are of positive
codimension. Theorem R(ii) itself rests on Theorem E_m of the earlier rounds, which is also
paper-level.

## 7. Why k ≥ 3 is different

* **Circles no longer link.** For k ≥ 3, Γ has codimension k ≥ 3 in S^{n−1}. So the circles
  S(P_ζ) are null-homotopic in the complement. The argument needs (k−1)-cycles from C.
* **The Gysin mechanism generalises, positivity does not.**
  * Let b be any k-cycle in ℙ(C). The circle bundle over its hyperplane section is
    null-homologous in S(C): it is the kernel of π^! in the Gysin sequence. For k = 2 these are
    the δ fibres.
  * Its image is the link of Re(C ∩ M ∩ H_ℂ), the real part of a complex (k/2)-dimensional cone.
  * When that cone is a union of complex linear spaces, Lemmas B and L apply verbatim and give
    RI.
  * In general it is curved, and its intersection signs with Σ_P need not be positive.
* **Convexity fails.** At a fold of Re|_C with k ≥ 3, the argument of Lemma F gives Hess ψ of
  signature (m, m−1) with m ≤ k − 1.
  * So the complement can have concave directions as soon as m ≥ 2.
  * It is not even (k−1)-mean-convex, so there is no barrier for minimal (k−1)-dimensional links.
* **Complex slicing loses complementarity.** Cutting C and Σ by a generic subspace lowers both
  dimensions by the same amount.

So the linking method stops at k = 2. *Update:* `RI_HIGHER.md` handles k ≥ 3 by potential theory.
It gives weak RI for every k when W is a complete intersection with full-dimensional Newton
polytopes (Theorem MA), and for any W when C contains a linear subspace of dimension ≥ k/2
(Proposition L). It also explains why no linking argument can work for odd k.

## 8. Numerics and a correction

* **Exact great-circle slices** (`num/realpart/slice.py`). For C = {Q₁ = Q₂ = 0} and a 2-plane Q,
  the set K ∩ S(Q) is swept by the lines P_ζ ∩ Q as the real hyperplanes containing Q rotate.
  Each hyperplane cuts C in 4 complex lines, found from a quartic resultant.
  * The four roots are matched between consecutive steps.
  * A first version did not match them, and reported spurious coverage of 100%. This was caught
    because membership changed with the choice of plane through x. After the fix, membership is
    plane-independent: 0 of 600 test points disagree.
  * Membership agrees with brute-force least squares on 600 of 600 points
    (`slice_vs_bruteforce.py`).
  * Witnesses extracted from the slices satisfy |Q_j(ζ)| ≤ 10⁻¹² and Re ζ ∥ x to 10⁻¹⁴
    (`witness.py`). Some have |Im ζ| ≈ 60·|Re ζ|.
* **Correction to `LOW_PROJECTION.md` §7.** For the two-quadric cones of `ci.py`, the genuinely
  missing fractions are 1.0% (seed 0) and 0.5% (seed 2), not 1% and 9%. The 9% included
  directions whose witnesses have such large imaginary parts that least squares did not find
  them.
* **Larger gaps exist at even degree.** The three two-quadric cones of §5 leave 8%, 10% and 34%
  of directions uncovered (`convex_twoquadrics_*.out`). They still behave exactly as Theorems A
  and C require.

## 9. Next steps

1. **Degenerate contact.** Either show that contact confined to faces of dimension ≤ n − 3
   still yields exponential points, which needs Theorem E at a non-maximal cone, or find an
   example where it does not.
2. **k ≥ 3.**
   * Find torsion (k−1)-cycles in S(C) whose real parts pair positively with Σ_P.
   * Or find a counterexample. The first candidate is n = 6, k = 3, even degree, near a fold with
     m = 2.
3. **Non-products.** Replace Trop(W) by the fibre fan of V over X (`LOW_PROJECTION.md` §2).
