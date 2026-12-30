# Non-reduced D2 planes for n = 4: the global lemma, the structure of C = mΠ_ℂ, and case B

**State.** The unpinned ends of a non-reduced D2 plane are in `MULT_UNPINNED.md`; this note has
the global lemma, case B and the pinned ends.
* §1. Condition (E) at a component of any multiplicity is read off the conormal of the reduced
  component (Lemma EC). Lemmas EF, D2, FP and Corollary FP₁ use nothing else, so they hold at
  non-reduced components. With connectedness of hyperplane sections (Enriques–Severi–Zariski),
  Lemma G4m: if every component of C is a rational plane where (E) fails, then C = m·Π_ℂ for one
  rational plane Π, with m = deg X ≥ 2. No complete-intersection or reducedness hypothesis.
* §2. Proposition SP: for C = m·Π_ℂ the projection along a complementary rational plane is finite
  of degree m, X is the graph of an m-valued algebraic map Y′ on Π_ℂ with |Y′(z)| = o(|z|), and
  Y′ has growth exponents θ ∈ ℚ ∩ (0, 1); case A (π(X) dense) or case B (π(X) a curve).
* §3. Case B. The fibres of W over W′ are free curves with a fixed tropical fan over a dense
  open set (Lemma FW). Proposition D2_B uses nothing about C (Proposition DBM), and also gives
  density when the fibres of X are lines of a constant irrational direction. When (B2) fails
  the generic fibres are unions of lines (Lemma LF). Varying directions give points
  (Proposition VD): the countability issue of the remark after D2_B disappears for existence,
  because only finitely many rational directions can carry omitted values. A constant rational
  direction v reduces to X/ℂv times a surface in n = 3, which is T_u-invariant here, and gives
  points unless the omitted values of one character catch every quotient point (Proposition CD,
  Question OV). Theorem NR collects this.
* §4. Pinned ends (Proposition PN, Corollary PN₁): near a direction of a non-reduced D2 plane,
  the ends on which y′ stays bounded are finitely many sheets with Puiseux expansions in
  |z|^{−1/e}. Lemma D2₀(a), (b), Proposition D2₀⁺ (with sublinear corrections) and the R-orbit
  chart of Theorem RO₂ (Proposition PN₂) apply sheet by sheet. The Weierstrass preparation theorem
  removes the condition on the order of the zero, so the case "B = 0 at a multiple zero" is not part
  of the residue, for reduced D2₀ components too. What is new is listed after Corollary PN₁.
* §5. The twisted cubic times a line is not a complete intersection. Example CI is one, with
  C = 3·Π_ℂ, (E) failing, leading count 0, W schön, Zariski-dense exponential points, and
  ≍ R^{5/3} of them in B_R (numerically).
* §6. Numerical checks: `num/ciex_check.py`, `num/lines_check.py`, `num/pinned_check.py`.
* §7. The residue.

## 0. Setting

n = 4. X ⊆ ℂ⁴ is an irreducible surface, W ⊆ (ℂ^×)⁴ a free irreducible surface, and
X × W is free and rotund (Bays–Kirby, Def. 7.1; so X is additively free and W multiplicatively
free). X̄ ⊆ ℙ⁴ is the closure of X and H_∞ the hyperplane at infinity. Coordinates and notation
for D2 are those of `PRODUCTS_SURFACE.md` §2d: for a rational plane Π ⊆ ℝ⁴, π: ℂ⁴ → ℂ⁴/Π_ℂ and
[π] are the quotient maps; after a change of coordinates in GL₄(ℤ), Π = span(e₃, e₄),
y = (y′, z) with y′ = (y₁, y₂), z = (y₃, y₄), and s = (s′, s_Π).

**The cone at infinity, without equations.** For f ∈ ℂ[y] let f_top be its top-degree form. The
*cone at infinity* is the affine cone C ⊆ ℂ⁴ over the scheme ℙ(C) := X̄ ∩ H_∞ ⊆ H_∞ ≅ ℙ³, whose
ideal is in(I(X)) := (f_top : f ∈ I(X)) (the homogenisation of I(X) restricted to y₀ = 0).
* Since X̄ ⊄ H_∞, every component of ℙ(C) has dimension 1 (Krull), and the components C_i of
  C_red are cones of dimension 2. The *multiplicity* m_i of C_i is the length of the local ring
  of ℙ(C) at the generic point of ℙ(C_i); embedded points are ignored.
* **Degree.** Σ_i m_i deg ℙ(C_i) = deg X (Bézout for a hyperplane section: Hartshorne,
  *Algebraic Geometry*, Thm. I.7.7).
* As a set, C is the set of limits of y_k/t_k with y_k ∈ X, t_k > 0, t_k → ∞, and y_k/t_k
  convergent.
* When I(X) = (Φ₁ − x₁, Φ₂ − x₂) and Z(F₁, F₂) (F_i = Φ_{i,top}) has pure dimension 2, the F_i
  form a regular sequence in ℂ[y], so their syzygies are Koszul and lift, and in(I(X)) = (F₁, F₂):
  C = Z(F₁, F₂) as in the notes. In general in(I(X)) needs more generators: for
  X = {y₂ = y₁², y₃ = y₁³} it is (y₁², y₁y₂, y₂² − y₁y₃) (§5).

## 1. (E) at components of any multiplicity, and Lemma G4m

In the notes L(ξ₀) is the matrix of rows ∇F_i(ξ₀) at a smooth point of C (Theorem PS₀(iii)). At a
non-reduced component C has no smooth points, and the notes use the conormal of the reduced
component instead (Corollary KS₂⁺: L := (∇S₁(ξ₀); ∇S₂(ξ₀)) with C′ = Z(S₁, S₂) near ξ₀; Lemma
E₂′: L′ with rows spanning the conormal space of C′). We make this the definition.

**Definition.** Let C′ be a component of C_red and ξ ∈ C′ ∖ 0 a point at which C′ is smooth. Let
L′(ξ): ℂ⁴ → ℂ² be a linear map with kernel T_ξC′. **(E) holds at ξ** if L′(ξ)∘dlog has rank 2 on
T_sW for generic s ∈ W. This does not depend on the choice of L′(ξ).

> **Lemma EC (condition (E) at a component of any multiplicity) [P].**
> * (a) If C = Z(F₁, F₂) is smooth at ξ (so C is reduced along C′ near ξ), the definition is the
>   (E) of the notes for L(ξ).
> * (b) If C′ = Π_ℂ for a rational plane Π, then L′(ξ) = π up to GL₂(ℂ), for every ξ. So (E)
>   fails at one point of Π_ℂ iff it fails at all of them, iff the closure of [π](W) is a curve,
>   that is, iff Π ∈ 𝓡(W) in the notation of Lemma FP.
> * (c) The proofs of Lemma EF, Lemma D2, Lemma FP and Corollary FP₁ use L(ξ) only through ker L(ξ),
>   and C′ only through T_ξC′ = ker L(ξ) at smooth real points of C′. They use neither the two
>   global equations of X nor multiplicities. So they hold, with the same proofs, for components
>   of any multiplicity and X not a complete intersection, with "smooth real points of C′_red"
>   for "smooth real points of C" and L′ for L.

*Proof.*
* (a) At a smooth point of C, ∇F₁(ξ), ∇F₂(ξ) are independent and vanish on T_ξC = T_ξC′.
* (b) T_ξΠ_ℂ = Π_ℂ = ker π. For s ∈ W, π∘dlog restricted to T_sW is the differential of
  [π]|_W at s (in logarithmic coordinates), so at generic s its rank is the dimension of the
  closure of [π](W) (generic smoothness in characteristic 0). That dimension is ≥ 1, since a
  point would put W in a coset of T_Π, against freeness. So (E) fails iff it is 1.
* (c) We go through the proofs.
  * *Lemma EF.* The statement uses ξ₀ only to define L. The proof uses the line field
    T_s log W ∩ ker L, Ax's theorem for its integral curves, and the countability of rational
    subspaces. Nothing else about X or C enters.
  * *Lemma D2.* The first step applies Lemma EF at each ξ₀ of an open set U of smooth real
    points, then Baire. (a) uses only W and R. (b) uses that L(ξ)v = 0 is a polynomial condition
    on ξ and that U is Zariski dense in C′, and concludes that v ∈ T_ξC′ = ker L(ξ). With L′,
    the condition v ∈ T_ξC′ reads dg_j(ξ)v = 0 for generators g_j of the ideal of C′_red, which is
    polynomial; U is Zariski dense in C′ because it is a non-empty open subset of the smooth real
    locus of the irreducible C′, whose real points are Zariski dense by hypothesis. (c) uses
    only rotundity.
  * *Lemma FP* is a statement about W alone.
  * *Corollary FP₁.* Part (a) is Lemma D2 for the component, then the remark that r = 1 makes W
    invariant under a one-dimensional subtorus; part (b) and the conclusion use Lemma FP and the
    tropicalisation of W. ∎

* So the D2 planes of items 2 and 5 of `MISSING.md` §2.4 make sense at non-reduced components,
  and by (b) a rational plane Π_ℂ ⊆ C is a D2 plane exactly when Π ∈ 𝓡(W), whatever its
  multiplicity. Lemma D2₀ and Proposition D2₀⁺, by contrast, use M(ζ) = ∂_{y′}(F₁, F₂), which is
  invertible only where C is reduced; §4 replaces them at non-reduced planes.

> **Lemma G4m (the D2 planes cannot make up C unless C = m·Π_ℂ) [P].** Let n = 4, X ⊆ ℂ⁴ an
> irreducible additively free surface, and W ⊆ (ℂ^×)⁴ a free irreducible surface that is not
> invariant under any one-dimensional subtorus. Suppose every component of C (of any
> multiplicity) is a rational plane at which (E) fails. Then C = m·Π_ℂ for one rational plane Π,
> with m = deg X ≥ 2. No complete-intersection or reducedness hypothesis is made.

*Proof.*
1. **At most two planes, transverse if two.** Let the components be (Π_i)_ℂ. By Lemma EC(b),
   each Π_i lies in 𝓡(W). By Lemma FP, 𝓡(W) has at most two members, and if it has two,
   R₁, R₂, then R₁ ∩ R₂ = 0.
2. **Connectedness.** ℙ(C)_red = (X̄ ∩ H_∞)_red is connected.
   * Let ν: X̃ → X̄ be the normalisation. ν is finite and surjective, and X̃ is a normal projective
     surface.
   * X̄ ⊄ H_∞, so H_∞ restricts to an effective Cartier divisor on the integral X̄, and its pull
     back D := ν*(H_∞ ∩ X̄) is an effective Cartier divisor on X̃ in the linear system of ν*O(1).
     That sheaf is ample, since ν is finite. So D is an effective ample divisor.
   * The support of an effective ample divisor on a normal projective variety of dimension ≥ 2 is
     connected (Hartshorne, Cor. III.7.9, from the lemma of Enriques–Severi–Zariski). The support
     of D is ν^{−1}(X̄ ∩ H_∞), and its image under ν is X̄ ∩ H_∞, which is therefore connected.
3. **One plane.** If there were two transverse planes R₁ ⊕ R₂ = ℂ⁴, the lines ℙ((R₁)_ℂ) and
   ℙ((R₂)_ℂ) of H_∞ ≅ ℙ³ would be disjoint, and ℙ(C)_red would be their disjoint union, against
   step 2. So C_red = Π_ℂ for one rational plane Π.
4. **The multiplicity.** By the degree formula, m·deg ℙ(Π_ℂ) = m = deg X.
5. **m ≥ 2.** If m = 1, then deg X̄ = 1, so X̄ is a projective plane and X an affine plane. Its
   points at infinity are ℙ(Π_ℂ), so X = a + Π_ℂ for some a ∈ ℂ⁴. For a rational q ≠ 0 with
   q(Π) = 0, X lies in {q·y = q·a}, and X is not free. ∎

* **With Lemma CYL.** If W is invariant under a one-dimensional subtorus, Lemma CYL gives
  infinitely many exponential points (for X × W free and rotund). So in an all-D2 cone the only
  case left is C = m·Π_ℂ, m ≥ 2: a single non-reduced plane.
* **r = 2 excludes invariant subtori.** If W is free and T_u-invariant, every Π ∈ 𝓡(W) contains u
  (if u ∉ Π, the image of W in (ℂ^×)⁴/T_Π is a union of cosets of the image of T_u, hence a coset,
  and W is not free), so ℚu serves in Lemma D2 and r = 1 there. So "every component is a D2 plane
  with r = 2" already gives the hypothesis on W of Lemma G4m.
* **Lemma G4 again.** If C is generically reduced, m ≥ 2 is impossible, which is Lemma G4 of
  `ASSEMBLY_E2.md` §3a. The proof there used d₁d₂ = deg C, so the two equations of X. The
  connectedness step replaces it, and it also excludes C = a·(R₁)_ℂ + b·(R₂)_ℂ for all a, b ≥ 1,
  which the degree count excludes only for a = b = 1.
* **Theorem N4.** Its last step (all components D2 planes) now needs neither the complete
  intersection nor reducedness: C = m·Π_ℂ with m ≥ 2, the configuration of §§2–4. Reducedness
  is still used in Theorem N4 through item 4 of `MISSING.md` §2.4 (other non-reduced components).

## 2. The structure of C = m·Π_ℂ

By Lemma G4m the configuration left by an all-D2 cone is C = m·Π_ℂ, m ≥ 2. Choose coordinates
in GL₄(ℤ) with Π = span(e₃, e₄), put Q := span(e₁, e₂), a complementary rational plane, and
write y = (y′, z). Let p: ℂ⁴ → Π_ℂ, (y′, z) ↦ z, be the projection along Q_ℂ, and
π: ℂ⁴ → ℂ⁴/Π_ℂ ≅ ℂ², y ↦ y′, the quotient map.

> **Proposition SP (the structure of C = m·Π_ℂ) [P].** Let X ⊆ ℂ⁴ be an irreducible additively
> free surface with C = m·Π_ℂ, Π a rational plane, and coordinates as above.
> * (a) p|_X: X → Π_ℂ ≅ ℂ² is finite and surjective, of degree m. So X is the graph of an
>   m-valued algebraic map Y′: Π_ℂ → ℂ⁴/Π_ℂ ≅ ℂ², the values of Y′(z) being the y′ with
>   (y′, z) ∈ X, counted with multiplicity. Every polynomial in y′ is integral over ℂ[z] on X.
> * (b) |Y′(z)| = o(|z|): for every ε > 0 there is R_ε with |y′| ≤ ε|z| whenever (y′, z) ∈ X and
>   |z| ≥ R_ε.
> * (c) Let λ be a linear form on ℂ² with λ(y′) not constant on X; every rational λ ≠ 0 is such.
>   Let P_λ(T) = T^k + a₁T^{k−1} + ⋯ + a_k be the minimal polynomial of λ(y′) over ℂ(z), and
>   θ_λ := max_i deg(a_i)/i. Then a_i ∈ ℂ[z], θ_λ ∈ ℚ ∩ (0, 1), and
>   |λ(y′)| ≤ C(1 + |z|)^{θ_λ} on X. For ζ ∈ Π_ℂ outside finitely many directions, some branch of
>   λ(y′) along z = tζ has |λ(y′)| ≍ |t|^{θ_λ} as t → ∞. In particular Y′ is unbounded, and its
>   growth exponent θ(X) := max(θ_{y₁}, θ_{y₂}) is a rational number in (0, 1).
> * (d) Either π(X) is dense in ℂ² (case A), or its closure X′ is an irreducible additively free
>   curve (case B). In case B, X ⊆ X′ × Π_ℂ, and for y′ in a dense open subset of X′ the fibre
>   X_{y′} := {z : (y′, z) ∈ X} is a curve in Π_ℂ.

*Proof.*
* (a) Let ℓ_Q := ℙ(Q_ℂ) ⊆ H_∞, and let p̄: ℙ⁴ ∖ ℓ_Q → ℙ², [y₀ : y′ : z] ↦ [y₀ : z], be the
  projection from ℓ_Q.
  * X̄ ∩ ℓ_Q ⊆ (X̄ ∩ H_∞) ∩ ℓ_Q = ℙ(Π_ℂ) ∩ ℙ(Q_ℂ) = ∅, since Π ∩ Q = 0. So p̄ restricts to a
    morphism X̄ → ℙ², and a projection from a linear centre disjoint from a projective variety
    is finite (Shafarevich, *Basic Algebraic Geometry 1*, Ch. I, §5.3, Thm. 7). Its image is
    closed of dimension 2, so p̄(X̄) = ℙ².
  * *Degree.* Take a point P ∈ ℙ² outside the branch locus of p̄ and outside p̄(Sing X̄); then
    p̄^{−1}(P) is deg p̄ points at which X̄ is smooth and p̄ is étale. The closure Λ of the fibre is
    the plane spanned by ℓ_Q and a point over P. At each of these points, ker dp̄ = T Λ meets T X̄
    in 0, so Λ meets X̄ transversally there; and X̄ ∩ Λ = p̄^{−1}(P), since X̄ ∩ ℓ_Q = ∅. Writing
    Λ = H₁ ∩ H₂ for two hyperplanes through ℓ_Q and applying Bézout for hyperplane sections twice
    (to X̄, then to each component of X̄ ∩ H₁ with its multiplicity), the number of points of
    X̄ ∩ Λ counted with intersection multiplicity is deg X̄. So deg p̄ = deg X̄ = m, by the degree
    formula of §0.
  * p̄ preserves {y₀ = 0}, so p̄^{−1}(ℙ² ∖ {y₀ = 0}) = X̄ ∖ H_∞ = X, and p|_X is the restriction of
    p̄ over the affine plane {y₀ ≠ 0} = Π_ℂ: finite, surjective, of degree m. Finiteness means that
    ℂ[X] is a finite ℂ[z]-module, so y₁, y₂ are integral over ℂ[z].
* (b) Otherwise there are ε > 0 and (y′_k, z_k) ∈ X with |z_k| → ∞ and |y′_k| ≥ ε|z_k|. Then
  |y_k| → ∞, and a limit point η of y_k/|y_k| lies in C = Π_ℂ (the setting), so η′ = 0. But
  |y′_k|/|y_k| ≥ |y′_k|/(|y′_k| + |z_k|) ≥ ε/(1 + ε). A contradiction.
* (c) λ(y′) is integral over ℂ[z] by (a), and ℂ[z] is integrally closed, so the minimal
  polynomial of λ(y′) over ℂ(z) has coefficients in ℂ[z]; k ≤ m.
  * *θ_λ > 0.* If every a_i were constant, λ(y′) would take finitely many values on the
    irreducible X, hence be constant. For rational λ ≠ 0, λ(y′) = c on X is a rational affine
    relation, excluded by freeness.
  * *Upper bound.* Every root T of P_λ satisfies |T| ≤ 2 max_i |a_i|^{1/i} (Fujiwara's bound), and
    |a_i(z)| ≤ C(1 + |z|)^{deg a_i} ≤ C(1 + |z|)^{iθ_λ}.
  * *Lower bound.* Exclude the finitely many directions [ζ] at which the top form of some
    non-zero a_i vanishes. Along z = tζ, a_i(tζ) = α_it^{deg a_i}(1 + O(1/t)) with α_i ≠ 0 (or
    a_i ≡ 0). By Newton–Puiseux at t = ∞, the roots of P_λ(T; t) are Puiseux series in t^{−1/N},
    and their growth exponents are the slopes of the Newton polygon of the points (i, deg a_i),
    0 ≤ i ≤ k; the largest is max_i deg(a_i)/i = θ_λ. So some branch has |λ(y′)| ≍ |t|^{θ_λ}.
  * *θ_λ < 1.* On that branch |λ(y′)| ≤ ‖λ‖·|y′| = o(|t|) by (b).
  * θ_λ is a quotient of integers. Y′ is unbounded since θ_{y₁} > 0.
* (d) π(X) is not a point: X ⊆ {y′ = c} would make X the plane c + Π_ℂ, which lies in the
  rational hyperplane {y₁ = c₁}. So the closure X′ of π(X) has dimension 2 or 1. In case B it is
  irreducible as the closure of the image of an irreducible variety, and additively free since a
  rational relation r·y′ = c on X′ is one on X. X ⊆ π^{−1}(X′) = X′ × Π_ℂ, and by the fibre
  dimension theorem the fibres of X → X′ have dimension dim X − dim X′ = 1 over a dense open
  subset. ∎

* **Rotundity** gives nothing more here: Lemma D2(c) also says that X′ is ℂ² or a curve.
* **Examples.** The complete intersection of §5 has θ = 2/3 and is of case B. The case-A
  example X = {y₁³ = G₁(y), y₂³ = G₂(y)} with deg G_k ≤ 2 (`num/unpinned_check.py`, described
  in `MULT_UNPINNED.md`) has C = 9·Π_ℂ and θ = 2/3.
* **Every all-D2 cone has unpinned ends.** By (c), along generic lines z = tζ some branch of Y′
  grows like |t|^θ with θ > 0. So, when C = m·Π_ℂ, X always has ends over Π on which y′ → ∞
  (unpinned, the subject of Proposition UP of `MULT_UNPINNED.md`); it may also have pinned
  ends (§4), as for T³ − y₃T + 1, the minimal polynomial of y₁ on X = {y₁³ − y₃y₁ + 1 = 0,
  y₂ = √2y₁}, which has a branch y₁ ≈ 1/y₃ → 0 and two branches y₁ ≈ ±y₃^{1/2}.

## 3. Case B at a non-reduced plane

Setting of §2 with C = m·Π_ℂ, m ≥ 2, Π ∈ 𝓡(W) (Lemma EC(b)), W free and not invariant under
a one-dimensional subtorus, X × W free and rotund, and case B: X′ = closure of π(X) is a curve.
W′ := closure of [π](W) ⊆ (ℂ^×)², and W_{w′} := {s_Π : (w′, s_Π) ∈ W} ⊆ (ℂ^×)² for w′ ∈ W′. E is
the set of exponential points of X′ × W′, that is, of y′ ∈ X′ with e^{y′} ∈ W′. Then

  y = (y′, z) ∈ X with e^y ∈ W  ⟺  y′ ∈ E, z ∈ X_{y′} and e^z ∈ W_{e^{y′}}.     (3.1)

### 3a. The fibres of W

> **Lemma FW (the fibres of W over W′) [P].** Let W ⊆ (ℂ^×)⁴ be a free irreducible surface, not
> invariant under any one-dimensional subtorus, with Π ∈ 𝓡(W). Then W′ is a free irreducible
> curve, and there is a dense open U_W ⊆ W′ with these properties.
> * (a) U_W ⊆ [π](W), and for w′ ∈ U_W the fibre W_{w′} is a non-empty curve whose components
>   are free curves in (ℂ^×)² (none lies in a coset of a one-dimensional subtorus).
> * (b) W_{w′} = Z(G(w′, ·)) for a Laurent polynomial G(w′, ·) with coefficients regular on U_W
>   and a Newton polygon N independent of w′. So the rays of Trop(W_{w′}) are the inner normal
>   rays of the edges of N, the same set 𝒱 of rational rays for every w′ ∈ U_W.
> * (c) Let q be a primitive integer covector on Π ∩ ℤ⁴ and Γ a component of W_{w′}, w′ ∈ U_W.
>   The character s^q is non-constant on Γ, and every value it omits on Γ is its value at a
>   puncture of Γ whose valuation vector lies on ker q. So if no ray of 𝒱 lies on ker q, s^q maps
>   Γ onto ℂ^×.
> * (d) Shrinking U_W, the values of s^q at the punctures of (c) are given locally on U_W by
>   finitely many holomorphic functions with values in ℂ^×. So the set O_q(w′) of values omitted
>   by s^q on every component of W_{w′} is finite, and it stays in a compact subset of ℂ^× when
>   w′ stays in a compact subset of U_W.

*Proof.*
* W′ is the closure of the image of an irreducible variety, of dimension 1 since Π ∈ 𝓡(W).
  A coset of a proper subtorus containing W′ would pull back to one containing W.
* [π](W) is constructible and dense in W′, so it contains a dense open subset. Every non-empty
  fibre of [π]|_W has all its components of dimension ≥ dim W − dim W′ = 1. A fibre of dimension 2
  would be all of the irreducible W, which would then lie in a coset of T_Π.
* (b) Let K := ℂ(W′). The generic fibre of W → W′ is a curve in 𝔾²_{m,K}, and K[s_Π^{±1}] is a
  unique factorisation domain, so it is Z(G) for one G; clearing denominators, G has
  coefficients in ℂ[U] for an affine open U ⊆ W′. W ∩ [π]^{−1}(U) and Z(G) have the same generic
  fibre, so the constructible set over which they differ misses the generic point of W′ and is
  finite. The coefficients of G at the vertices of N are non-zero regular functions on U, so
  they do not vanish on a smaller dense open. For a Laurent polynomial g in two variables,
  Trop(Z(g)) (trivial valuation) is the union of the inner normal cones of the edges of the
  Newton polygon of g, and its rays are the directions of the valuation vectors of the
  punctures of Z(g).
* (a), freeness of the components. Let u ∈ Π ∩ ℤ⁴ be primitive. The set W^{(u)} := {s ∈ W :
  s·T_u ⊆ W} is closed, and A_u := [π](W^{(u)}) is the set of w′ over which W_{w′} has a component
  that is a T_u-coset. If A_u were infinite, it would be cofinite in W′, W^{(u)} would have
  dimension 2, W^{(u)} = W, and W would be T_u-invariant. So each A_u is finite. Over U, a T_u-coset
  component of Z(G(w′, ·)) is Z(s^{u^⊥} − c) for a primitive u^⊥ with u^⊥(u) = 0, so the binomial
  divides G(w′, ·), and N contains a translate of the segment [0, u^⊥]. Only finitely many u
  satisfy this, so the union of the A_u over U is finite. Remove it.
* (c) s^q is constant on Γ only if Γ lies in a coset of the subtorus T_{ker q}, which (a)
  excludes. Let Γ̂ be the smooth completion of the normalisation of Γ. s^q extends to a
  non-constant rational function on Γ̂, hence onto ℙ¹. At a puncture P with valuation vector v_P
  its order is q(v_P). A value t ∈ ℂ^× is omitted on Γ iff all its preimages in Γ̂ are punctures,
  and a puncture with q(v_P) ≠ 0 maps to 0 or ∞.
* (d) For an edge e of N with inner normal v_e, the edge polynomial G_e(w′, ·) is, after a
  monomial change of coordinates, a polynomial in one variable on the torus orbit O_e ≅ ℂ^×,
  with coefficients regular on U_W. Shrink U_W so that, for every edge, the extreme coefficients
  of G_e(w′, ·) do not vanish and the number of its distinct roots is constant; then these roots
  are, locally on U_W, holomorphic functions of w′ with values in ℂ^×. In the toric surface of N
  the closure of Z(G(w′, ·)) misses the fixed points (the vertex coefficients do not vanish) and
  meets O_e exactly at the roots of G_e(w′, ·). Every puncture lies over one of these boundary
  points, with valuation vector a positive multiple of v_e for the edge e of that orbit. If
  q(v_e) = 0, the character s^q restricts to a coordinate of O_e (up to inversion), so its value
  at such a puncture is the corresponding root. So O_q(w′) lies in the finite set of roots of the
  edge polynomials of the edges with q(v_e) = 0, which are holomorphic and non-vanishing in w′. ∎

### 3b. Proposition D2_B at non-reduced planes

> **Proposition DBM (Proposition D2_B at a non-reduced plane) [P].** In the setting of §3 (case B),
> suppose (B2) holds: for y′ in a dense open subset of X′, every component of X_{y′} is a curve of
> degree ≥ 2 in Π_ℂ ≅ ℂ². Then the exponential points of X × W are Zariski dense in X × W. The
> same holds if instead every component of X_{y′}, for y′ in a dense open subset of X′, is a line
> whose direction is not a complex multiple of a rational vector.

*Proof.* We check that the proof of Proposition D2_B (`PRODUCTS_SURFACE.md` §2d) applies.
* *Its hypotheses.* X and W free, X × W rotund: yes. W fibred by curves in T_Π-cosets as in Lemma
  D2(a), with r = 2 = n − 2: Lemma FW(a). X′ a hypersurface of ℂ²: case B. (B2): assumed.
* *Step 1* uses only X′ × W′: X′ is an irreducible additively free plane curve (Proposition
  SP(d)) and W′ a free curve (Lemma FW). If deg X′ ≥ 2, Theorem PCZ (`DENSITY_CURVE.md` §3, n = 2)
  gives Zariski density of E in X′ × W′. If X′ is a line {ℓ·y′ = c}, freeness means ℓ ∉ ℂ·ℚ², and
  Corollary PCZ₁ gives the same. (For existence alone Lemma AH, Gallinaro's Theorem 8.8 for
  "linear × curve", or Mantova–Masser's Theorem 1.2(c) for n = 2 would do.)
* *Step 2* uses (3.1) and, over a point of 𝒢 := U_X × U_W (U_X the open set of (B2) intersected
  with π(X), U_W from Lemma FW), Theorem PCZ for each pair (component K of X_{y′}, component Γ
  of W_{w′}). K is an irreducible plane curve of degree ≥ 2, so additively free, and Γ is free by
  Lemma FW(a). Under the second hypothesis K is a line {μ·z = c} with μ ∉ ℂ·ℚ², and Corollary
  PCZ₁ replaces Theorem PCZ.
* *Step 3* (Chevalley) uses only steps 1 and 2.
* Neither the cone C, nor its multiplicities, nor two global equations of X enter. ∎

* The remark after Proposition D2_B says that Theorem PC applies to a hyperplane fibre
  {μ·z = c} with μ ∉ ℝ·ℚ^r. The right condition is μ ∉ ℂ·ℚ^r: for μ = i·(1, 0) the fibre {z₁ = −ic}
  is a rational line, and the fibre problem is the n = 1 problem of §3c below.

### 3c. Line fibres

> **Lemma LF (line fibres) [P].** In case B, either (B2) holds, or there are a cofinite open
> U_X ⊆ X′ ∩ π(X) and an irreducible curve I₀ ⊆ X′ × 𝒜, 𝒜 the variety of affine lines in Π_ℂ, such
> that:
> * for y′ ∈ U_X, every component of X_{y′} is a line, and these lines are the ℓ with (y′, ℓ) ∈ I₀;
> * I₀ → X′ is finite over U_X, and X is the closure of the union of the lines of I₀;
> * the direction map δ: I₀ → ℙ(Π_ℂ), (y′, ℓ) ↦ [direction of ℓ], is either constant or dominant
>   with finite fibres.

*Proof.* Let J := {(y′, ℓ) ∈ X′ × 𝒜 : ℓ ⊆ X_{y′}}, a closed set, and L := its image in X′, which
is constructible, so finite or cofinite. (B2) holds iff L is finite. Let L be cofinite, and let U
be a cofinite open subset of X′ ∩ π(X) over which X_{y′} is a curve, so that J is finite over U.
* *Irreducibility.* For a component J_i of J dominating X′, the union S_i of the lines of J_i over
  U is a constructible subset of X of dimension 2 (a one-parameter family of lines lying in
  distinct fibres), so it contains a dense open subset of X. If J₁ ≠ J₂ both dominate X′, then
  J₁ ∩ J₂ is finite, so for y′ outside a finite set the lines of J₁ and J₂ over y′ are distinct,
  and S₁ ∩ S₂ meets each such fibre in a finite set. Then dim(S₁ ∩ S₂) ≤ 1, though it contains a
  dense open subset of X. So exactly one component I₀ dominates X′.
* *All components are lines.* Let S_J be the union of the lines of J over U, and N := X_U ∖ S_J,
  where X_U is the part of X over U; both are constructible. A component of X_{y′} that is not a
  line meets the lines of X_{y′} in finitely many points, so all but finitely many of its points
  lie in N. Since N ∩ S₀ = ∅ (S₀ the union of the lines of I₀) and S₀ contains a dense open
  subset of the irreducible X, N is not dense, so it lies in a closed subset of dimension ≤ 1.
  Hence the components of fibres that are not lines lie over finitely many y′. The components of
  J other than I₀ do not dominate X′, so they too lie over finitely many y′. Removing both finite
  sets from U gives U_X.
* *δ.* The direction of an affine line is a regular function 𝒜 → ℙ¹, and a regular map from an
  irreducible curve to ℙ¹ is constant or dominant with finite fibres. ∎

> **Proposition VD (varying directions) [P].** In case B, suppose (B2) fails and δ is not
> constant. Then X × W has infinitely many exponential points.

*Proof.*
1. **The exceptional directions.** Call a direction [v] ∈ ℙ(Π_ℂ) exceptional if it is rational
   and ℝv contains a ray of the set 𝒱 of Lemma FW(b). There are finitely many. Since δ has
   finite fibres, the set F_δ ⊆ X′ of y′ over which some line of I₀ has an exceptional direction
   is finite.
2. **A base point.** E is Zariski dense in X′ × W′ (step 1 of Proposition DBM), so it has a point
   y′ with y′ ∈ U_X ∖ F_δ and w′ := e^{y′} ∈ U_W.
3. **The fibre.** Let ℓ = {μ·z = c} be a component of X_{y′} and Γ a component of W_{w′}, a free
   curve by Lemma FW(a).
   * If μ ∉ ℂ·ℚ², Corollary PCZ₁ (n = 2, applied to ℓ × Γ) gives infinitely many z ∈ ℓ with
     e^z ∈ Γ.
   * Otherwise μ = κq with q a primitive integer covector and κ ∈ ℂ^×, and the direction of ℓ is
     the rational direction ker q, which is not exceptional. By Lemma FW(c), s^q maps Γ onto
     ℂ^×, so some s ∈ Γ has s^q = e^{c/κ}. For any z₀ with e^{z₀} = s, q·z₀ − c/κ ∈ 2πiℤ, and as q
     is primitive there is k ∈ ℤ² with z := z₀ + 2πik on ℓ. Then z + 2πijv, j ∈ ℤ, with v a
     primitive vector of ker q, are infinitely many points of ℓ with e^z = s ∈ Γ.
4. By (3.1), the points (y′, z) are exponential points of X × W. ∎

* **The countability issue** of the remark after Proposition D2_B is resolved for existence:
  rational directions occur over countably many y′, but only the finitely many exceptional
  ones can carry omitted values, and δ meets them finitely often.
* **Density** is not claimed. Over a base point whose lines are rational and not exceptional,
  the exponential points lie on (line) × (finite set): not dense in the fibre. Step 3 of
  Proposition D2_B therefore needs the base points with an irrational line to be Zariski dense in
  X′ × W′ (condition (DV), §7).

### 3d. A constant direction

> **Proposition CD (a constant direction) [P].** In case B, suppose (B2) fails and δ ≡ [v] is
> constant.
> * (a) X + ℂv = X.
> * (b) If v is not a complex multiple of a rational vector, the exponential points of X × W are
>   Zariski dense (Proposition DBM).
> * (c) Let v be rational. Change coordinates in GL₂(ℤ) on Π so that v = e₄, and put q := e₃*. Then
>   X = X̄ × ℂ with X̄ ⊆ ℂ³ (coordinates y′, y₃) an irreducible additively free curve, and the
>   closure W̄ of the image of W under (s₁, s₂, s₃) is W′ × ℂ^×. The exponential points of X × W are
>   the (ȳ, y₄) with ȳ ∈ X̄, e^{ȳ} ∈ [π_v](W) (π_v := (s₁, s₂, s₃); the image itself, not its
>   closure) and (e^{ȳ}, e^{y₄}) ∈ W. Each such ȳ gives infinitely many of them, y₄ ∈ y₄⁰ + 2πiℤ.
> * (d) The exponential points of X̄ × W̄ are the ȳ = (y′, y₃) ∈ X̄ with y′ ∈ E. If no ray of 𝒱
>   (Lemma FW(b)) lies on ℝe₄, then X × W has infinitely many exponential points.
> * (e) In general X × W has infinitely many exponential points as soon as some (y′, y₃) ∈ X̄
>   with y′ ∈ E ∩ U_X and e^{y′} ∈ U_W has e^{y₃} ∉ O_q(e^{y′}) (Lemma FW(d)). This holds if there
>   are y′_k ∈ E ∩ U_X with e^{y′_k} → w* ∈ U_W and (y′_k, t_k) ∈ X̄ with |Re t_k| → ∞.

*Proof.*
* (a) The set {y ∈ X : y + ℂv ⊆ X} = ∩_{t∈ℂ}(X − tv) is closed and contains the union of the lines
  of I₀, which is dense in X (Lemma LF). So it is X.
* (b) A line with direction v is {μ·z = c} with μ(v) = 0, and μ ∈ ℂ·ℚ² iff v ∈ ℂ·ℚ².
* (c) By (a), X = X̄ × ℂ with X̄ := {(y′, y₃) : (y′, y₃, 0) ∈ X}, closed, irreducible, of dimension
  1, and additively free since a relation on X̄ is one on X. The image of W lies in W′ × ℂ^×, which
  is irreducible of dimension 2. It has dimension 2: otherwise the generic fibre of W over it would
  be one-dimensional, an open part of a T_{e₄}-coset, and W, the closure of the union of these
  cosets, would be T_{e₄}-invariant. So W̄ = W′ × ℂ^×. For y = (ȳ, y₄): y ∈ X iff ȳ ∈ X̄, and e^y ∈
  W iff (e^{ȳ}, e^{y₄}) ∈ W, which needs e^{ȳ} ∈ [π_v](W); conversely, for any s₄ with (e^{ȳ}, s₄) ∈
  W, every logarithm y₄ of s₄ works.
* (d) (e^{y′}, e^{y₃}) ∈ W′ × ℂ^× iff e^{y′} ∈ W′, and π(X̄) ⊆ X′. For the second statement, E is
  Zariski dense in X′ × W′ (step 1 of Proposition DBM), so some y′ ∈ E has y′ ∈ U_X and
  w′ := e^{y′} ∈ U_W. Over it X_{y′} is a union of lines {y₃ = c_j}. For a component Γ of W_{w′},
  s^q = s₃ maps Γ onto ℂ^× (Lemma FW(c), as ker q = ℝe₄ contains no ray of 𝒱). So some s ∈ Γ has
  s₃ = e^{c_j}, and ȳ := (y′, c_j) has e^{ȳ} = (w′, s₃) ∈ [π_v](W). Conclude by (c).
* (e) As in (d), with the value e^{y₃} not omitted on some component. For the criterion: by
  Lemma FW(d), O_q(e^{y′_k}) stays in a compact subset of ℂ^× for large k, while e^{t_k} tends to
  0 or ∞ along a subsequence. ∎

**What the literature gives for X̄ × W̄.** This is a curve times a surface in n = 3, the class
"dim π₁(V) = 1" of `MISSING.md` §0.
* Mantova–Masser (Proc. London Math. Soc. 129 (2024) e12627, arXiv:2303.05592, Thm. 1.1): if
  V ⊆ ℂⁿ × (ℂ^×)ⁿ is irreducible, dim V ≥ n, the closure of π₁(V) is a curve, and no relation
  m·y = c (m ∈ ℤⁿ ∖ 0) holds on V, then V has an exponential point. Neither rotundity nor
  multiplicative freeness is assumed. Their proof gives exponential points whose projections are
  Zariski dense in the curve. For V = X̄ × W̄ the conditions hold (dim V = 3, X̄ additively free).
  (Aslanyan–Kirby–Mantova, IMRN 2023, treat the dominant case dim π₁(V) = n, not this class.)
* Here this gives nothing new: W̄ = W′ × ℂ^× is T_{e₃}-invariant, so the exponential points of
  X̄ × W̄ are E lifted to X̄, which Theorem PCZ already gives with density. What is needed is that
  some of them have e^{ȳ} in the constructible set [π_v](W), whose complement in W̄ is the curve
  of omitted values. Avoiding a given curve of W̄ is a Zariski-density statement in V, not in
  π₁(V), and Mantova–Masser note (end of their §1) that density in V is unclear already for
  n = 2, in their case (c).

> **Question OV (omitted values catch the quotient points) [C].** In case B, with (B2) failing,
> δ ≡ [e₄] rational, and a ray of 𝒱 on ℝe₄: can every ȳ = (y′, t) ∈ X̄ with y′ ∈ E ∩ U_X and
> e^{y′} ∈ U_W satisfy e^t ∈ O_{e₃*}(e^{y′})?

* A positive answer would need, by Proposition CD(e), Re t bounded on every branch of X̄ over
  every sequence of quotient points with e^{y′} converging in U_W, while |t| ≫ |y′| on X̄
  (Proposition SP(b): the cone of X̄ at infinity is ℂe₃). Each quotient point imposes one
  further transcendental equation, e^t = ω(e^{y′}) for one of the omitted values ω.
* In the examples checked it fails (`num/lines_check.py`, §6.2): there Re t → ±∞ along E.
* A proof would need the location of E from the charts of Theorem PCZ (Kronecker or end
  points), and the growth of Re t along them. Not done.

### 3e. Case B, assembled

> **Theorem NR (non-reduced D2 planes, case B) [P].** Let n = 4, X × W free and rotund, and W not
> invariant under a one-dimensional subtorus. Suppose every component of C is a rational plane at
> which (E) fails. Then C = m·Π_ℂ for one rational plane Π, with m = deg X ≥ 2, and X is the graph
> of an m-valued algebraic map Y′ on Π_ℂ with growth exponent θ ∈ ℚ ∩ (0, 1) (Lemma G4m,
> Proposition SP). Suppose π(X) is a curve X′ (case B). Then:
> * (a) under (B2), or if the generic fibres of X → X′ are lines with a constant direction that is
>   not a complex multiple of a rational vector, the exponential points of X × W are Zariski
>   dense (Proposition DBM);
> * (b) if the generic fibres are lines whose direction varies, X × W has infinitely many
>   exponential points (Proposition VD);
> * (c) if they are lines with a constant rational direction v, X × W has infinitely many
>   exponential points unless ℝv contains a ray of the generic fibre Trop(W_{w′}) and Question
>   OV has a positive answer for X × W (Proposition CD).
>
> No complete-intersection, schön or reducedness hypothesis is made.

*Proof.* Lemma G4m and Proposition SP give the first part. By Lemma LF, either (B2) holds or the
generic fibres are lines with δ constant or not. The three cases are Propositions DBM, VD and
CD. ∎

* **Not covered.** Existence: Question OV. Density: case (b) without (DV), and case (c), where
  over each quotient point the exponential points lie on finitely many lines y + ℂv, each with a
  single value of e^y (§7).
* **Case A** (π(X) dense in ℂ²): the unpinned ends are treated in `MULT_UNPINNED.md`
  (Corollaries UP₄, UP₅); §4 supplies the pinned part, which is also what a non-reduced D2 plane
  looks like when it is not all of C.

## 4. Pinned ends at a non-reduced D2 plane

**Setting.** C′ = Π_ℂ is a component of C of multiplicity m′ ≥ 1 (C may have other components),
Π rational, coordinates y = (y′, z) as in §2, and Π ∈ 𝓡(W). Let X̂ be the closure of X in
ℂ²_{y′} × ℙ²_z, where ℙ²_z ⊇ Π_ℂ has the line at infinity ℓ_∞ = ℙ(Π_ℂ), and let q: X̂ → ℙ²_z be
the projection. B := X̂ ∩ (ℂ² × ℓ_∞) is the set of *pinned limits*. An end of X over Π, that is,
a sequence y_k ∈ X with |y_k| → ∞ and [y_k] → [ζ₀] ∈ ℙ(Π_ℂ), is *pinned* if y′_k stays bounded;
its limit points then lie in B.
* p|_X: X → Π_ℂ is dominant: if p(X) were a curve, C would lie in a finite union of the spaces
  ℓ + Q_ℂ, ℓ a line, and C ⊇ Π_ℂ would force Π ∩ Q ≠ 0.
* So the set D of critical values of p|_X (the images of Sing X and of the points where p|_X is
  not étale) lies in an affine curve of Π_ℂ, whose closure meets ℓ_∞ in a finite set D_∞.
* B is a proper closed subset of the irreducible surface X̂, of dimension ≤ 1. Let Σ ⊆ ℓ_∞ be the
  finite set made of D_∞, the images of the isolated points of B, and the points of ℓ_∞ under the
  components of B contained in a single fibre ℂ² × {pt}.

> **Proposition PN (pinned sheets) [P].** In this setting let [ζ₀] ∈ ℓ_∞ ∖ Σ and p₀ ∈ B over
> [ζ₀]. Write z = wζ₀ + tζ₂ with ζ₂ ∉ ℂζ₀, and u := 1/w, σ := t/w, so that (u, σ) are coordinates of
> ℙ²_z near [ζ₀] with ℓ_∞ = {u = 0}. Then there are neighbourhoods U of p₀ in X̂ and V = D_ε × D_ε
> of (0, 0) such that:
> * (a) q: U → V is finite and surjective, and unramified over V ∖ ℓ_∞;
> * (b) U ∖ q^{−1}(ℓ_∞) is a finite disjoint union of *pinned sheets* S, each a connected cyclic
>   covering of D_ε^* × D_ε of some degree e = e(S) ≥ 1;
> * (c) on a sheet S, y′ = Σ_{j≥0} a_j(σ) ũ^j, with ũ^e = u, the a_j holomorphic on D_ε and
>   a₀(0) = y′(p₀); in terms of z, y′ = β₀([z]) + Σ_{j≥1} β_{j/e}(z), with β₀ := a₀ of degree 0
>   (the *pinned value*) and β_{j/e} homogeneous of degree −j/e on the e-fold cover;
> * (d) every pinned end of X with [y_k] → [ζ₀] and y′_k → y′(p₀) eventually lies on one of
>   these sheets, and every point of X over V ∖ ℓ_∞ near p₀ lies on one of them.
>
> The germ (X̂, p₀) may be singular and reducible; its local irreducible components are the
> closures of the sheets.

*Proof.*
* (a) Since [ζ₀] ∉ Σ, p₀ is isolated in q^{−1}([ζ₀]) ∩ B, and q^{−1}([ζ₀]) ∩ X̂ ∩ (ℂ² × ℓ_∞) =
  q^{−1}([ζ₀]) ∩ B; so p₀ is isolated in its fibre. A holomorphic map from a pure 2-dimensional
  space to ℂ² with an isolated point in a fibre is, on small neighbourhoods, finite and surjective
  (local parametrisation; Grauert–Remmert, *Coherent analytic sheaves*, §3.1, or Gunning–Rossi,
  III.B). Shrinking V, V ∩ D = ∅ since [ζ₀] ∉ D_∞, so over V ∖ ℓ_∞ every point of U lies in the
  smooth part of X, where q = p is étale. A proper local homeomorphism is a covering map.
* (b) π₁(D_ε^* × D_ε) = ℤ, so each connected component of a finite covering of D_ε^* × D_ε is the
  cyclic covering (ũ, σ) ↦ (ũ^e, σ) for some e ≥ 1.
* (c) On S, y′ is holomorphic in (ũ, σ) for ũ ≠ 0, and bounded (it is continuous on X̂ near p₀). By
  Riemann's extension theorem it is holomorphic on D_{ε^{1/e}} × D_ε. With u = 1/w and σ = t/w,
  a_j(σ)ũ^j is homogeneous of degree −j/e under z ↦ λz (w, t ↦ λw, λt, σ fixed).
* (d) A pinned end with these limits eventually enters U, and U ∖ q^{−1}(ℓ_∞) is the union of the
  sheets. ∎

* **Reduced planes.** If C is reduced along Π_ℂ and smooth at [ζ₀], then (Lemma D2₀(a)) there is
  one pinned sheet over [ζ₀], with e = 1 and β₀ = −b. In general the m′ points of X over z (near
  direction [ζ₀], counted with multiplicity) split into pinned branches, grouped into sheets, and
  unpinned branches, with y′ → ∞ (§2 and Proposition UP of `MULT_UNPINNED.md`).
* **Examples.** For Φ₁ = y₁(y₁ − 1)y₃ − 1 (top form y₁²y₃), the two branches y₁ = −1/y₃ + ⋯ and y₁ =
  1 + 1/y₃ + ⋯ are two pinned sheets with e = 1, at y₁ = 0 and y₁ = 1. For Φ₁ = y₁²L₁(z) − 1 the two
  branches y₁ = ±L₁^{−1/2} form one sheet with e = 2. For X = {y₁²L₁ = 1, (y₂ − 1)²L₂ = a₂} (L₁, L₂
  independent linear forms in z), the germ at (y′, [ζ₀]) = ((0, 1), [ζ₀]) is {y₁² = u/L₁(ζ₀ + σζ₂),
  (y₂ − 1)² = a₂u/L₂(ζ₀ + σζ₂)}: singular, with two local components y₂ − 1 = ±(a₂L₁/L₂)^{1/2}y₁,
  each a sheet with e = 2 (§6.3).

On a pinned sheet the quotient coordinates are pinned at the O(1) scale, as on a reduced D2₀
component, so Lemma D2₀ and Proposition D2₀⁺ apply sheet by sheet. Let S be a pinned sheet,
continued over a compact connected set Θ ⊆ ℓ_∞ ∖ Σ of directions (on its e-fold cover where
needed).

> **Corollary PN₁ (Lemma D2₀ and Proposition D2₀⁺ on a pinned sheet) [P].** Let X be additively
> free and W free, with Π ∈ 𝓡(W).
> * (a) On S, y′ = β₀([z]) + O(|z|^{−1/e}).
> * (b) If e^{β₀(ζ)} ∉ W′ for every [ζ] ∈ Θ, no exponential point of X × W with |y| large lies on S
>   over Θ.
> * (c) β₀ is the restriction of an algebraic function on ℓ_∞ (the coordinate y′ on a component of
>   B that dominates ℓ_∞). It is constant on S, say β₀ ≡ −b₀, or it is non-constant.
> * (d) Let β₀ ≡ −b₀ with w′₀ := e^{−b₀} ∈ W′, let ψ be a local equation of a branch of log W′ at
>   −b₀ (a Puiseux equation if W′ is singular there), and write ψ(y′(z)) = Σ_{j≥j₀} f_{j/e}(z) on S
>   with f_{j/e} homogeneous of degree −j/e and f_{j₀/e} ≢ 0 (it exists). Suppose f_{j₀/e} has a
>   zero direction [ζ₁] ∈ Θ, and near w′₀ write W = {s′ ∈ W′, G(s′, s_Π) = 0} with G holomorphic in
>   s′ and a Laurent polynomial in s_Π. Put μ_λ := λ·ζ₁ for λ in the support of G(w′₀, ·), and
>   suppose the convex hull of the μ_λ has an edge [μ_a, μ_b], μ_a ≠ μ_b, such that the λ with μ_λ
>   on it are collinear in ℤ² (automatic if ζ₁ is not a complex multiple of a real vector). Then X ×
>   W has infinitely many exponential points on S, with y′ → −b₀ and [y] → [ζ₁].
> * (e) No condition on the order of the zero of f_{j₀/e} at ζ₁, or on the next term, is needed.

*Proof.*
* (a) Proposition PN(c), uniformly on the compact Θ.
* (b) As Lemma D2₀(b): at an exponential point, e^{y′} ∈ W′, so by (a) e^{β₀(ζ)} lies within
  O(|y|^{−1/e}) of W′ for some [ζ] ∈ Θ, and that distance is bounded below on the compact Θ.
* (c) S lies over a component of B through p₀ that is not in a fibre ℂ² × {pt} (as [ζ₀] ∉ Σ), so
  it dominates ℓ_∞, and β₀ is the coordinate y′ on it: a (multivalued) algebraic function.
* (d) *ψ∘y′ ≢ 0 on S.* Otherwise e^{y′} ∈ W′ on an open subset of X. If π(X) is dense in ℂ², an
  open subset of ℂ² lies in the curve log W′: impossible. If π(X) is a curve X′, an open piece of
  X′ lies in log W′, and by the Ax–Lindemann theorem for exp (an algebraic curve whose image
  under exp is contained in an algebraic curve is a translate of a rational line), X′ is a
  rational line, against freeness. If y′ were constant on S, X would contain an open subset of a
  translate of Π_ℂ and would equal it, against freeness. So the expansion has a first non-zero
  term f_{j₀/e}.
  * *The curve Σ.* In the coordinates (ũ, σ) of Proposition PN around ζ₁ (σ = t/w for z = wζ₁ +
    tζ₂), F(σ, ũ) := ũ^{−j₀}ψ(y′) is holomorphic near (0, 0), and F(σ, 0) = f_{j₀/e}(ζ₁ + σζ₂) has a
    zero of some order k ≥ 1 at σ = 0. By the Weierstrass preparation theorem, F(·, ũ) has k zeros
    σ_i(ũ) → 0 as ũ → 0, given by convergent Puiseux series in ũ^{1/N} with no constant term. Take
    one, σ(ũ), and put t(w) := w·σ(w^{−1/e}) = Σ_{r≥1} c_r w^{1−r/(eN)}, which is o(|w|). The points
    y(w) := (y′(z(w)), z(w)) of S, with z(w) := wζ₁ + t(w)ζ₂, have ψ(y′(w)) = 0, so e^{y′(w)} ∈ W′
    and e^{y′(w)} → w′₀. (This replaces step 1 of Proposition D2₀⁺, which assumed a simple zero and
    e = 1, where t(w) → t₀.)
  * *The fibre condition.* Write t(w) = τ(w) + t₀ + o(1), with τ(w) the sum of the terms with
    exponent in (0, 1) and t₀ the constant term. As in step 2 of Proposition D2₀⁺,
    F(w) := G(e^{y′(w)}, e^{z(w)}) = Σ_λ c_λ(e^{y′(w)})e^{λ·z(w)} agrees term by term with
    F₀(w) := Σ_λ a_λ exp(μ_λw + κ_λτ(w)) up to factors 1 + o(1), with κ_λ := λ·ζ₂ and
    a_λ := c_λ(w′₀)e^{t₀κ_λ} ≠ 0.
  * *Zeros.* Let λ_a, λ_b give the edge, and put φ(w) := (μ_b − μ_a)w + (κ_b − κ_a)τ(w). The λ on
    the edge are λ_a + r(λ_b − λ_a) with r ∈ [0, 1] ∩ (1/M)ℤ, and κ is affine on that line, so the
    edge terms are a_ae^{μ_aw+κ_aτ}·P(e^{φ/M}) with P a polynomial with at least two terms, which
    has a non-zero root ρ. On the half-line where the edge is extremal, the other terms are smaller
    by e^{−c|w|}, and τ = o(|w|) does not change that within distance o(|w|) of it. Since φ′(w) =
    (μ_b − μ_a)(1 + o(1)) (Cauchy's estimate for τ), φ is univalent on discs of radius ≍ |w| there,
    and φ(w) = M(log ρ + 2πij) has a root w_j with w_j = M(log ρ + 2πij)/(μ_b − μ_a) + o(|j|), for
    every large j of the sign that moves w_j along the half-line. On a circle |w − w_j| = r₀ with r₀
    small and fixed, |P(e^{φ/M})| is bounded below, so Rouché's theorem gives a zero of F in the
    disc.
  * *Conclusion* as in step 4 of Proposition D2₀⁺: at such a zero, y(w) ∈ X, e^{y′} ∈ W′ and
    G(e^{y′}, e^z) = 0, so e^y ∈ W; the zeros are distinct and [y(w)] → [ζ₁].
* (e) is what the Weierstrass step gives. ∎

* **The degenerate case "B = 0 at a multiple zero"** of the remark after Proposition D2₀⁺ is
  covered by (d)–(e), on reduced D2₀ components as well (there S is the D2₀ sheet, e = 1): the
  scaling t = τw^{1−1/m} used there is one Puiseux exponent, and when B = 0 the Weierstrass
  preparation theorem supplies the next ones. So that case is not part of the residue.

**Moving pinned values.** If β₀ is not constant on S, the R-orbit chart of Theorem RO₂ works on S,
with β₀ in place of −b and the graph of Proposition PN(c) in place of the equations of X. Its
limit system has a root exactly when e^{β₀} meets W′ at a non-real direction.

> **Proposition PN₂ (the R-orbit chart on a pinned sheet) [P].** In the setting of Corollary
> PN₁, suppose β₀ is not constant on S. Let W̃ be an snc compactification of W on which [π]
> extends to a morphism f: W̃ → W̄′ (W̄′ the smooth completion of the normalisation of W′), and E a
> divisor of W̃ with v := v_E ∈ Π ∖ 0 that is horizontal over W′ (Lemma OD of `SNC_REAL.md`). Let
> F_E ⊆ W′ be the finite set of points of W′ over which f(E°) has no point. Suppose that some
> direction [ζ₁] in the interior of Θ, not that of a complex multiple of a real vector, has
> w′₁ := e^{β₀([ζ₁])} ∈ W′ ∖ F_E, for a branch of β₀ near [ζ₁]. Then X × W has infinitely many
> exponential points y_K on S, with [y_K] → [ζ₁] and y′_K → β₀([ζ₁]). They have the form
> y_K = 2πip + Kη_Kv + log g(e^{Kη_K}, γ_K) with p ∈ ℤ⁴, |p − Kξ₀| bounded for a real ξ₀ ∈ Π,
> Re η_K → −1, and γ_K → γ₀ ∈ E° with f(γ₀) over w′₁. So e^{y_K} → γ₀ at an exponential rate.

*Proof.*
1. **The divisor.** Take γ₀ ∈ E° with f(γ₀) over w′₁. Near γ₀, s = u^v g(u, γ) with u = 0 on E,
   γ a coordinate on E and g a unit (Lemma NS(a)). As π(v) = 0, [π](s) = g′(u, γ) := [π](g(u, γ)),
   so f is given by g′ near γ₀, and g′(0, ·) is not constant, since E is horizontal. Fix a branch
   of log g near (0, γ₀) and put log g′ := π(log g).
2. **The orbit.** Re ζ₁ and Im ζ₁ span Π, since ζ₁ is not a complex multiple of a real vector.
   So there is λ ∈ ℂ^× with Re(λζ₁) = −v. Put ξ₀ := Im(λζ₁)/2π ∈ Π and ζ_η := 2πiξ₀ + ηv, so
   that ζ_{−1} = λζ₁. Here ξ₀ ∉ ℝv, since otherwise λζ₁ ∈ ℂv; so η ↦ [ζ_η] is a Möbius map from
   ℂ onto ℓ_∞ ∖ {[v]}.
3. **The limit system.** As e^{log g′(0,γ₀)} = w′₁ = e^{β₀([ζ₁])}, there is g* ∈ ℤ² with
   log g′(0, γ₀) + 2πig* = β₀([ζ₁]). So G(γ, η) := log g′(0, γ) + 2πig* − β₀([ζ_η]) vanishes at
   (γ₀, −1). This zero is isolated.
   * Suppose not. Then G vanishes on a curve germ through (γ₀, −1). On it η is not constant,
     since g′(0, ·) has finite fibres. So η covers a neighbourhood of −1, and e^{β₀([ζ_η])} ∈ W′
     for all η near −1.
   * β₀ is algebraic and not constant, so a non-empty open subset of an irreducible algebraic
     curve B′ ⊆ ℂ² would map into W′ under exp. By analytic continuation and the Ax–Lindemann
     theorem for exp (as in the proof of Corollary PN₁(d)), B′ would be a translate of a rational
     line, and W′ the coset exp(B′): against freeness of W′.
4. **Rouché data.** Take a ball B ∋ (γ₀, −1) whose closure is inside the chart of step 1 and
   inside {Re η < −1/2}, with (γ₀, −1) the only zero of G on B̄, and with [ζ_η] in a compact disc
   Θ₁ ⊆ int Θ for (γ, η) ∈ B̄. Then m := min_{∂B}|G| > 0.
5. **The points.** For K large choose p ∈ ℤ⁴ with π(p) = g* and |p − Kξ₀| ≤ r₀, r₀ independent of
   K: π^{−1}(g*) ∩ ℤ⁴ is a translate of the lattice Π ∩ ℤ⁴ of Π ∋ Kξ₀. For (γ, η) ∈ B put
   u := e^{Kη}, so |u| ≤ e^{−K/2}, and y := 2πip + Kηv + log g(u, γ). Then e^y = u^v g(u, γ) ∈ W.
   * y′ = π(y) = 2πig* + log g′(u, γ), since π(v) = π(ξ₀) = 0.
   * z = Kζ_η + O(1), uniformly on B, as p − Kξ₀ and log g are bounded. So |z| ≍ K and
     [z] = [ζ_η] + O(1/K) lies in a compact disc Θ₂ ⊆ int Θ containing Θ₁, for K large.
   * For each K the values w of z = wζ₁′ + tζ₂ (coordinates of Proposition PN near Θ₂) lie in a
     small sector, which is simply connected. Choose there one of the e branches of the sheet:
     a holomorphic Y′ with (Y′(z), z) ∈ S and Y′(z) = β₀([z]) + O(|z|^{−1/e}), uniformly over Θ₂
     (Proposition PN(c), Corollary PN₁(a)).
   * So y ∈ S as soon as G(γ, η) + E_K(γ, η) = 0, where
     E_K := (log g′(u, γ) − log g′(0, γ)) − (Y′(z) − β₀([z])) − (β₀([z]) − β₀([ζ_η]))
     is holomorphic on B and O(e^{−K/2}) + O(K^{−1/e}) + O(1/K) there, uniformly in p with
     |p − Kξ₀| ≤ r₀.
6. **Rouché.** For K large, |E_K| < m on ∂B, so G + E_K has a zero (γ_K, η_K) in B (Rouché's
   theorem for holomorphic maps ℂ² → ℂ²; an isolated zero of any multiplicity has positive local
   degree). The corresponding y_K lies on S ⊆ X with e^{y_K} ∈ W. As |y_K| ≍ K these points are
   distinct. Letting B shrink as K grows gives (γ_K, η_K) → (γ₀, −1), so [y_K] → [ζ_{−1}] = [ζ₁]
   and y′_K → β₀([ζ₁]). ∎

* **Comparison with Theorem RO₂.** The limit system is that of Theorem RO₂ with c̃(η) =
  −β₀([ζ_η]) and H = π(ℤ⁴) = ℤ², a lattice, so the Kronecker step is exact. Step 1 of Theorem RO₂,
  the linearisation through ∇F_k, is replaced by the graph Y′ of the sheet, with error O(K^{−1/e})
  in place of O(1/K). The invertible Jacobian of Theorem RO₂ is replaced by isolatedness, which
  freeness of W′ supplies here.
* **The condition is intrinsic.** It does not depend on v or ξ₀: by step 2 every direction that is
  not that of a complex multiple of a real vector is [ζ_η] with Re η < 0, for every v ∈ Π ∖ 0.
  Real directions need Re η = 0, so u would stay away from 0: those are interior points of W, not
  reached by this chart.
* **When the condition fails.** e^{β₀} has to meet W′ at a non-real direction of ℓ_∞ ∖ Σ. Let B′
  be the algebraic curve closure of β₀(ℓ_∞). On a compact part of B′ only finitely many b have
  e^b ∈ W′ (step 3). The infinitely many that Theorem PC gives when B′ × W′ is free tend to
  infinity on B′, towards the poles of β₀, where the sheet is not uniform. So the condition is a
  genuine hypothesis. Lemma RO(b) gives a root of the limit system when X is real and
  η ↦ β₀([ζ_η]) is affine; it serves here if that root lies over Θ.

**What is new at pinned sheets**, compared with the reduced D2₀ component.
1. Ramification e ≥ 2: the expansions are in |z|^{−1/e}, and Σ has a sublinear correction even at a
   simple zero. Covered by Corollary PN₁(d).
2. Singular and reducible germs of X̂ at a pinned point, and several sheets with the same pinned
   value: each sheet is treated separately.
3. "No zero" is more frequent: for X = {y₁²L₁ = 1, y₂L₂ = a₂} at (0, 0) with w′₀ = (1, 1) ∈ W′,
   f_{1/2} = ±L₁^{−1/2} has no zero, so |ψ∘y′| ≥ c_Θ|z|^{−1/2} over Θ and that sheet carries no
   exponential points there (the "no zero" case after Proposition D2₀⁺, at order 1/2).
4. Moving pinned values: Proposition PN₂ gives points as soon as e^{β₀} meets W′ at a non-real
   direction of Θ, off a finite subset of W′. That need not happen: the root of the limit system
   is a hypothesis unless η ↦ β₀([ζ_η]) is affine and X real (Lemma RO(b)).
5. The finitely many directions of Σ, where sheets branch or meet other components of C.

What is not new: fibres over w′₀ made of T_v-cosets in the zero direction (all μ_λ equal), and,
when ζ₁ is a complex multiple of a real vector, edges whose λ are not collinear; these are the
degenerate cases of Proposition D2₀⁺ sheet by sheet, and stay in the residue.

## 5. The twisted cubic times a line, and a complete intersection with C = 3·Π_ℂ

**The twisted cubic times a line is not a complete intersection.** X₀ := {y₂ = y₁², y₃ = y₁³}
(twisted cubic times ℂe₄) has in(I(X₀)) = (y₁², y₁y₂, y₂² − y₁y₃) (Gröbner basis in grevlex;
`num/ciex_check.py` A1): three quadrics and no linear form. As a cycle C = 3·Π_ℂ, Π = span(e₃, e₄),
so the claims C = 3·Π_ℂ, free, rotund, (E) failing and ≍ R^{5/3} points are right. But the top forms
−y₁², −y₁³ of the given equations cut out {y₁ = 0}, of dimension 3, and no two equations of X₀ have
top forms cutting out C: two forms F₁, F₂ with Z(F₁, F₂) of pure dimension 2 and degree 3 have
degrees {1, 3}, and in(I(X₀)) contains no linear form. So X₀ is outside "X a complete intersection"
as well as outside reducedness, and does not show that reducedness alone is what fails. (Its fibres
over X′₀ = {y₂ = y₁²} are lines of the exceptional direction e₄, the case of Proposition CD(e): the
formula s ∈ Log(e^t + e^{t³}) + 2πiℤ needs e^{t³} ≠ −e^t, the omitted value.)

> **Example CI (a complete intersection with C = 3·Π_ℂ, (E) failing, leading count 0) [P].**
> The count ≍ R^{5/3} is [N]. Let
>
>   X := {y₂ = −√2·y₁,  y₁³ = y₃² + y₄² + y₃},   W := {w₂ = w₁ + 2,  w₄ = w₁ + w₃}.
>
> * (a) X is an irreducible surface, a complete intersection in the notes' sense, with
>   C = Z(y₂ + √2y₁, y₁³) = 3·Π_ℂ, Π = span(e₃, e₄), and deg X = 3.
> * (b) X is additively free, W is free, schön, and not invariant under any one-dimensional
>   subtorus, and X × W is rotund.
> * (c) Π ∈ 𝓡(W): (E) fails on all of C, so the leading count of `GLOBAL_N4.md` §1.1 is 0.
> * (d) π(X) = X′ := {y₂ = −√2y₁} is a free line (case B), and for y₁³ ≠ −1/4 the fibre X_{y′} is
>   the smooth conic (y₃ + 1/2)² + y₄² = y₁³ + 1/4: (B2) holds. So the exponential points of
>   X × W are Zariski dense (Proposition DBM).
> * (e) [N] The number N(R) of exponential points with |y| ≤ R satisfies N(R) ≍ R^{5/3}.

*Proof.*
* (a) X ≅ {y₄² = y₁³ − y₃² − y₃} ⊆ ℂ³. The right side has degree 3 in y₁, so it is not a square,
  and y₄² − (y₁³ − y₃² − y₃) is irreducible; the ideal (y₂ + √2y₁, y₁³ − y₃² − y₄² − y₃) is prime.
  The top forms y₂ + √2y₁ and y₁³ define the plane {y₁ = y₂ = 0} with multiplicity 3, of pure
  dimension 2, so they form a regular sequence, generate in(I(X)) (§0), and C = 3·Π_ℂ; deg X = 3
  by the degree formula (`num/ciex_check.py` A1, A2).
* (b) *X free.* The cubic surface {y₁³ = y₃² + y₄² + y₃} spans ℂ³ affinely, so the affine-linear
  functions vanishing on X are the multiples of y₂ + √2y₁, and (√2, 1, 0, 0) is not a complex
  multiple of a rational vector (A3).
  * *W free.* W is parametrised by (w₁, w₃) ↦ (w₁, w₁ + 2, w₃, w₁ + w₃). A monomial relation
    w₁^{r₁}(w₁ + 2)^{r₂}w₃^{r₃}(w₁ + w₃)^{r₄} = c would contradict unique factorisation in
    ℂ[w₁, w₃], the four factors being pairwise non-associate irreducibles.
  * *Schön.* W is the intersection of the torus with an affine plane, the complement of an
    arrangement of lines in its intrinsic torus. The circuits of a linear ideal form a tropical
    basis (Maclagan–Sturmfels, *Introduction to tropical geometry*, §4.1), so every initial ideal
    of the homogenised ideal is generated by linear forms, and every initial degeneration of W is
    an open subset of a linear space, hence smooth: W is schön (op. cit. §6.4).
  * *No invariant subtorus.* If W·T_u = W, then λ^{u₂}(w₁ + 2) − λ^{u₁}w₁ = 2 for all w₁ and λ,
    so u₁ = u₂ = 0; then λ^{u₄}(w₁ + w₃) = w₁ + λ^{u₃}w₃ gives u₃ = u₄ = 0.
  * *Rotund.* By Proposition RS, X × W is rotund unless X + R = X for a non-zero rational
    subspace R. Invariance of {y₂ = −√2y₁} forces R ⊆ Π_ℂ (as √2 ∉ ℚ), and y₃² + y₄² + y₃ is not
    invariant under any non-zero translation in (y₃, y₄) (A4).
* (c) On W, dlog w₁ = dw₁/w₁ and dlog w₂ = dw₁/(w₁ + 2) are proportional, so [π](W) is the curve
  W′ = {w₂ = w₁ + 2} (A5), and Lemma EC(b) applies. C has no other component.
* (d) π(X) = X′ by the first equation, freeness of X′ is (b), and the fibre is as stated (A6).
  Over w′ = (w₁, w₁ + 2), W_{w′} = {w₄ = w₁ + w₃} is a free line in (ℂ^×)². Proposition DBM applies.
* (e) is not proved; the numerical check below supports it, with this heuristic. The quotient points
  are the zeros of g(y₁) = e^{−√2y₁} − e^{y₁} − 2, an exponential polynomial with real frequencies
  {−√2, 0, 1}; they lie in a vertical strip (|Re y₁| < 6; numerically in [−0.66, 0.84]) and there
  are (1 + √2)T/π + O(1) of them with |Im y₁| ≤ T. A point of X with |y| ≤ R has |y₁|^{3/2} ≲ R,
  since |y₃ + 1/2|² + |y₄|² ≥ |y₁³ + 1/4|. Parametrise the conic by τ ∈ ℂ^×: y₃ + 1/2 = ρ(τ +
  τ^{−1})/2, y₄ = ρ(τ − τ^{−1})/2i with ρ² = y₁³ + 1/4. At each end the fibre equation e^{y₄} =
  e^{y₁} + e^{y₃} is asymptotic to an exponential polynomial in ω = ρτ^{±1}/2 with frequencies {∓i,
  0, 1}, whose zeros in |ω| ≤ r number (2 + √2)r/2π + O(1). So a fibre with |ρ| ≪ R carries ≈
  0.7685·R exponential points with |y| ≤ R, and N(R) ≍ R^{2/3}·R. ∎

* **Numerics** (`num/ciex_check.py`, §6.1). N(R)/R^{5/3} = 0.498, 0.516, 0.519, 0.530, 0.533 for
  R = 100, 200, 400, 800, 1600; the local exponents are 1.71, 1.68, 1.70, 1.68; N(R)/R² falls
  from 0.107 to 0.046. One fibre carries 0.7688·R points for R = 1600 (prediction 0.7685).
* So Example CI satisfies every hypothesis of Theorem N4 except generic reducedness of C, its
  only component carries no leading count, and X × W has Zariski-dense exponential points, about
  R^{5/3} of them in B_R. It is the example Question MP needs.

## 6. Numerical checks

### 6.1 `num/ciex_check.py` (output `num/ciex_check.out`)
* Part A (sympy): the cone ideals of X and of the old X₀ (A1), deg X = 3 (A2), the affine
  relations on X (A3, numerical rank on 12 points: one null vector (0, √2, 1, 0, 0)), no rational
  translation invariance (A4), (E) failing at Π and the fibres of W (A5), the fibre conics (A6).
* Part B: 47 quotient zeros with |Im y₁| ≤ 60 (Newton and the argument principle agree;
  (1 + √2)·60/π = 46.1); per-fibre counts by the argument principle on the annulus of τ that
  corresponds to |y| ≤ R (norm 3|y₁|² + |y₃ + 1/2|² + |y₄|², equal to |y|² up to a bounded shift);
  N(R) for R = 25, …, 1600 as quoted in §5; 9 exponential points polished on the full 4 × 4
  system at 50 digits, residuals ≤ 4·10⁻³¹.

### 6.2 `num/lines_check.py` (output `num/lines_check.out`)
* (CR) X_c = {y₂ = −√2y₁, y₃ = y₁³}: C = 3·Π_ℂ, X_c + ℂe₄ = X_c, fibres the lines {y₃ = y₁³} of the
  exceptional direction e₄, omitted value −w₁ of s₃ on W_{w′}. Over the 307 quotient points with
  |Im y₁| ≤ 400, the distance of y₁³ − y₁ to iπ(2ℤ + 1) is at least 3.16, and |Re(y₁³ − y₁)| ≥ 662
  once |Im y₁| > 50: Proposition CD(e) applies, and no quotient point is bad (Question OV has a
  negative answer here). Exponential points y = (y₁, −√2y₁, y₁³, log(e^{y₁} + e^{y₁³}) + 2πik),
  residuals ≤ 3·10⁻⁴⁰.
* (VD) X_v = {y₂ = −√2y₁, y₃ + y₁y₄ = y₁³}: C = 3·Π_ℂ, line directions (−y₁, 1), exceptional only at
  y₁ ∈ {0, −1}, which are not quotient points. The fibre function h(y₄) = e^{y₄} − e^{y₁} − e^{y₁³ −
  y₁y₄} has 15, 31, 63 (resp. 61, 120, 242 and 82, 164, 330) zeros in |y₄| ≤ 50, 100, 200 over three
  quotient points; seven exponential points polished on the full system, residuals ≤ 5·10⁻³⁸. (All
  quotient points are transcendental by Lindemann–Weierstrass, so here every line over a quotient
  point has an irrational direction.)

### 6.3 `num/pinned_check.py` (output `num/pinned_check.out`)
* W = {s₁ + s₂ = c, s₁ + s₃ + s₄ = 0}, L₁ = y₃ + αy₄, L₂ = y₄ + γy₃ with α = 0.3 + 0.2i,
  γ = −0.4 + 0.5i, a₂ = 0.7 − 0.3i. In both examples Π_ℂ has multiplicity 4 in C, and the sheet
  has pinned value (0, 1), with e^{(0,1)} ∈ W′ iff c = 1 + e.
* (P1) X₁ = {y₁(y₁ − 1)L₁ = 1, y₂(y₂ − 1)L₂ = a₂}, sheet y₁ → 0, y₂ → 1, e = 1. Following Σ and the
  edge 1 + e^{z₃} = 0, the script finds exponential points for j = 5, …, 640 (|z| up to 3.6·10⁴),
  residuals ≤ 3·10⁻⁵¹; |y′ − (0, 1)|·|z| → 2.327, t(w) bounded, and the angle between z and ζ₁ falls
  like 1/|z|.
* (P2) X₂ = {y₁²L₁ = 1, (y₂ − 1)²L₂ = a₂}, a sheet with e = 2 (the germ at the pinned point is
  singular and reducible). Points for j = 5, …, 640, residuals ≤ 3·10⁻⁵¹;
  |y′ − (0, 1)|·|z|^{1/2} → 2.41, |t/w| → 0 while |t/w^{1/2}| = 8.88, 8.64, …, 8.09, tending to the
  predicted |τ₀| = 8.017: the sublinear correction of Corollary PN₁(d).
* Controls: with c = 1 + e + 0.1 Newton's method converges from none of the starting points, as
  Corollary PN₁(b) predicts.

## 7. The residue

For n = 4, X × W free and rotund, W not invariant under a one-dimensional subtorus, and every
component of C a rational plane where (E) fails: C = m·Π_ℂ, m = deg X ≥ 2 (Lemma G4m), with no
complete-intersection, schön or reducedness hypothesis. What is not covered:
1. **Question OV** (existence, case B): the generic fibres of X → X′ are lines of a constant
   rational direction v, ℝv contains a ray of the generic fibre tropical curve of W → W′, and the
   values e^t of the lines over all quotient points are omitted by the character s^q on the fibres
   of W. Not covered because it is a statement about the location of the exponential points of the
   curve product X′ × W′ (Proposition CD(e) settles it when Re t is unbounded along a sequence of
   them with e^{y′} converging in U_W).
2. **(DV)** (density, case B, varying directions): the quotient points over which X_{y′} has a line
   of irrational direction are Zariski dense in X′ × W′. Not covered: they are the complement of a
   countable set in the countable set E.
3. **Density, case B, constant rational direction**: over each quotient point the exponential
   points lie on finitely many lines y + ℂv with fixed e^y; density in X × W is a Zariski-density
   statement for the exponential points of X̄ × W̄ lifted to W, of the kind Mantova–Masser call
   unclear already for n = 2.
4. **Case A** (π(X) dense in ℂ²): the unpinned ends (Proposition UP of `MULT_UNPINNED.md`), and
   on the pinned sheets the degenerate cases of Corollary PN₁: no zero direction of the first term
   of ψ∘y′ in Θ (the sheet is then empty over Θ), fibres over w′₀ made of T_v-cosets in the zero
   direction, edges whose λ are not collinear when ζ₁ is a complex multiple of a real vector, moving
   pinned values β₀ with e^{β₀([ζ])} ∉ W′ ∖ F_E at every non-real direction [ζ] ∈ Θ (Proposition
   PN₂), and the finitely many directions of Σ.
5. Outside this note: non-reduced components that are not D2 planes (`BRANCHES_M.md`,
   `MULT_GLOBAL.md`; Theorem N4MR there combines them with this note).
