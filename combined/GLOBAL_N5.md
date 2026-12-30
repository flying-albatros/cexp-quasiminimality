# The analogue of Theorem N4 for n ≥ 5: cylinder directions, a puncture chart, and Theorem Nₙ

**State.** Setting: n ≥ 5, X ⊆ ℂⁿ an irreducible complete intersection of dimension n − 2 whose
cone C = Z(F₁, F₂) is generically reduced, W ⊆ (ℂ^×)ⁿ a free surface (schön where E_m charts are
used), X × W free and rotund. Like everything here, the statements are [P]: written out, not
checked by an outside expert.
* §1. What of the n = 4 argument holds for every n, and what has to be redone. The global part of
  Theorem N4 (Theorem H and its corollaries, Theorem HR, Lemma G4) is specific to n = 4.
* §2. Lemma FPₙ: two distinct minimal fibration subspaces of a free surface span ℝⁿ. For n ≥ 5 a
  free schön surface can have five of dimension n − 2 (Example M05), so Lemma FP does not
  generalise as a bound.
* §3. Theorem SR: if every component of C is cylindrical (C′ + R_ℂ = C′ for a fibration subspace
  R, which is what (E) failing gives), then one R serves all of them and C = π⁻¹(D). The proof
  uses Lemma FPₙ and the connectedness of complete-intersection curves; for n = 4 it is Lemma G4.
  For every n ≥ 5 such configurations exist, with every component bad for all the charts of
  `ASSEMBLY_E2.md` §1 (Example SR₅): the analogue of Lemma G4 is false.
* §4. Proposition D2_A and Lemma FT: a new chart for those configurations when dim R = 2 and
  π(X) is dense (case A). The sheet of the quotient is fixed, the quotient point runs into a
  puncture P of W′, and the fibre condition is an exponential sum in one variable whose terms
  tie along explicit arcs. It applies when v_P is a regular direction of X and a rank condition
  holds; Example SR₅ satisfies both (`num/d2a_check.py`).
* §5. Lemma E₂ᶠ: at a smooth real point with R = 0, or with R = ℝr at a cone where r changes
  sign, Theorem E_m applies near 2πiξ as soon as ξ is isolated in C ∩ (ξ + span_ℂ σ), without
  L(ξ)V_σ invertible. At generic real points this is Theorem E₂ again; it matters at real points
  of non-real components. Corollary E₂ᶠ₅: for n = 5 a real point with R = 0 is bad only on a ray
  of Trop(W) that disconnects the ray graph.
* §6. Corollary RTₙ (real components off rational hyperplanes are good or cylindrical) [P, Gal]
  and Corollary RPₙ (every rational (n − 2)-plane with (E) is good, for free X), for every n ≥ 4.
* §7. Theorem Nₙ [P, Gal]: the residue for n ≥ 5, component by component, with the global
  constraint of Theorem SR; Corollary Nₙ^ℝ: if every component is real and lies in no rational
  hyperplane or is a rational plane, only the one-direction cylinder configurations are left,
  and among them case A with r = 2 is settled by Proposition D2_A at a good puncture.
* §8. Numerics: `num/fpn_check.py`, `num/d2a_check.py`, `num/e2f_check.py`.

**Notation.** As in `PRODUCTS_SURFACE.md` §§1, 2d and `ASSEMBLY_E2.md` §1. A *rational subspace*
R ⊆ ℝⁿ is one spanned by integer vectors; R_ℂ is its complexification, T_R ⊆ (ℂ^×)ⁿ the subtorus
with Lie algebra R_ℂ, π: ℂⁿ → ℂⁿ/R_ℂ and [π]: (ℂ^×)ⁿ → (ℂ^×)ⁿ/T_R the quotient maps, r := dim R.
dlog T_pW ⊆ ℂⁿ is the image of T_pW under s ↦ ds/s. For a smooth real point ξ of C, L(ξ) is the
2 × n matrix of the rows ∇F_k(ξ), T_ξC = ker L(ξ), and R(ξ) := (row space of L(ξ)) ∩ ℝⁿ.

## 1. The residue for general n, and what of n = 4 carries over

A product X × W can be missed by Theorem M2_P only if every component of C is bad, through items
1–7 of `ASSEMBLY_E2.md` §3. Those items are stated for every n. For n = 4 they were narrowed by
results that use n = 4 in their proofs. Checking each proof gives the following.

| Result | Every n? | Where n = 4 enters, or why it holds |
|---|---|---|
| Lemma CYL, Lemma AH, Theorems PC, PCZ | yes | the r = 1 quotient: hypersurface × curve |
| Lemma EF, Lemma D2, Proposition D2_B | yes | Ax's theorem and a polynomial identity on C′_ℝ |
| Theorem RO₂, Lemma RO | yes | the limit system has two unknowns (w, η) for every n |
| Theorem E₂, Lemma E₂, Lemma EI | yes | Gordan's alternative, Cartwright–Payne |
| Corollary GG, Remark GG₁ | yes [Gal] | Theorem GK is for every n |
| Corollary KD₅ | yes | stated for n ≥ 4 |
| Lemma NC(c), Lemma HD(a), (b), (d) | yes | the union of chart families has dimension n − 2 |
| Lemma NC(b), Lemma HD(c), Lemma D2₀(c), (d) | no | rank-2 families fill X only if dim X = 2 |
| Lemma H, Theorem H, Corollaries H₀, H₂–H₆, H′ | no | lk(·, c_q) is a linking number in S³ |
| Lemmas RH, RL, LIN, W₄–W₈, E₂ρ, E₂π, E₂τ, E₂χ | no | T_ξC ∩ ℝ⁴ = ℝξ when dim R = 1 |
| Propositions HQ₂, HQ₄, Theorem HR | no | they use Corollary H₂ and steps 1–3 of Theorem H |
| Lemma FP, Corollary FP₁, Lemma G4 | no | replaced by Lemma FPₙ and Theorem SR (§§2–3) |
| Corollary RT | no | it uses r = 2 ⇒ plane; Corollary RTₙ (§6) |
| Corollary RP₂ | no | its last step uses Lemma NC(b); Corollary RPₙ (§6) |

* **Why Theorem H does not generalise.** For n ≥ 5, Γ = Trop(W) ∩ S^{n−1} is a graph and the great
  circles S(P_ζ) are curves in S^{n−1}, of dimension ≥ 4. Two 1-cycles in S^{n−1} do not link
  for n ≥ 5, so the invariant lk(x, c_q) of Lemma H and Corollary H₂, and with it the stable
  degree of Lemma L, has no analogue. Correspondingly the real planes P_ζ = Re(ℂζ) of the
  rulings form a family of real dimension 2(n − 3) in a Grassmannian of dimension 2(n − 2), and
  the planes meeting a 2-cone have codimension n − 3 ≥ 2: contacts are no longer forced by
  degree.
* **Why the far field of Theorem HR does not generalise.** Proposition HQ₂ works on one branch
  ζ(τ) = ξ + τ^m p + γ(τ), a curve germ in ℙ(C′), with E = span(ξ, p) and slices T_v, v ∈ N := E^⊥.
  For n ≥ 5, dim N = n − 2 and T_v ≠ ∅ only for v in the 2-dimensional set π_N(Trop W). The
  planes P_{ζ(τ)} form a 2-parameter family, which meets a 2-cone σ with span σ ∩ E = 0 in
  codimension n − 3 ≥ 2, so for generic data the branch has no contacts near ξ at all. The
  alternative "span σ ∩ E = 0 for some σ" was settled by Corollary H₂, which is a linking
  argument. So for n ≥ 5 one has to use the whole (n − 3)-dimensional family of rulings near ξ.
  That is Lemma E₂ᶠ (§5): at a real point with R = 0 the map ζ ↦ Re ζ is a submersion of C′ near
  2πiξ, and contacts exist in every maximal cone.
* **What remains of item 1 (N) for n ≥ 5.** Theorem W (Corollary W′) gives contacts at every
  component without real points; whether one of them is isolated is open. Nothing here changes
  that.

## 2. Fibration subspaces of a free surface (Lemma FPₙ)

A rational subspace 0 ≠ R ⊊ ℝⁿ is a *fibration subspace* of W if the closure B_R of [π](W) is a
curve, and *minimal* if no rational 0 ≠ R′ ⊊ R is one. Write 𝓡_min(W) for the set of minimal
ones, and ℓ_R(p) := dlog T_pW ∩ R_ℂ.

> **Lemma FPₙ (two minimal fibration subspaces span ℝⁿ) [P].** Let n ≥ 3 and W ⊆ (ℂ^×)ⁿ a free
> irreducible surface.
> * (a) Let R ∈ 𝓡_min(W). For generic p ∈ W, ℓ_R(p) is a line, and the component through p of
>   the fibre of W → B_R is a curve lying in no coset of a proper subtorus of T_R. r = 1 if and
>   only if W is T_R-invariant.
> * (b) If R₁ ≠ R₂ lie in 𝓡_min(W), then R₁ + R₂ = ℝⁿ, ℓ_{R₁}(p) ≠ ℓ_{R₂}(p) for generic p, and
>   dlog T_pW = ℓ_{R₁}(p) ⊕ ℓ_{R₂}(p).
> * (c) In (b), ψ := ([π₁], [π₂]): W → B_{R₁} × B_{R₂} is dominant and generically finite. W lies
>   in Ψ⁻¹(B_{R₁} × B_{R₂}), Ψ: (ℂ^×)ⁿ → (ℂ^×)ⁿ/T_{R₁} × (ℂ^×)ⁿ/T_{R₂}, which is surjective with
>   kernel of dimension dim(R₁ ∩ R₂) = r₁ + r₂ − n.
> * (d) If moreover r₁ + r₂ = n, then W is a product of two free curves up to isogeny, and every
>   fibration subspace of W contains R₁ or R₂ or is a hyperplane. So R₁ and R₂ are the only
>   minimal fibration subspaces of dimension ≤ n − 2.

*Proof.*
1. **(a), the line.** The fibre of W → B_R through a generic p is a curve, since dim B_R = 1, and
   dlog of its tangent lies in ℓ_R(p), so ℓ_R(p) ≠ 0. If dlog T_pW ⊆ R_ℂ for generic p, then for
   every m ∈ R^⊥ ∩ ℤⁿ, d log s^m = ⟨m, dlog s⟩ vanishes on W, so s^m is constant on W and W lies
   in a coset of T_R. Since R ≠ ℝⁿ this contradicts freeness. So ℓ_R(p) is a line.
2. **(a), the fibres.** For a rational R′ ⊆ R let Z_{R′} be the set of p ∈ W at which the fibre
   W ∩ p·T_{R′} of W → (ℂ^×)ⁿ/T_{R′} has local dimension ≥ 1. It is Zariski closed, by upper
   semicontinuity of fibre dimension. Suppose that for p in a dense subset of W the component
   through p of the fibre of W → B_R lies in a coset of T_{R′(p)}, R′(p) ⊊ R. That component is
   a curve, so R′(p) ≠ 0, and p ∈ Z_{R′(p)}. There are countably many R′, so by Baire one
   Z_{R′} with R′ ⊊ R contains a dense subset, hence equals W. Then every fibre of
   W → (ℂ^×)ⁿ/T_{R′} has dimension ≥ 1, the image is a curve (not a point, by freeness), and R′
   is a fibration subspace properly contained in R, against minimality. A curve in a coset of a
   one-dimensional torus is an open subset of it, so r = 1 makes the fibres cosets and W is
   T_R-invariant; conversely if W is T_v-invariant, ℚv is a minimal fibration subspace.
3. **(b), the two lines differ.** The set of p where ℓ_{R₁}(p) = ℓ_{R₂}(p) is analytic in the
   smooth locus of W. Suppose it contains an open set, hence the whole smooth locus. Then
   ℓ_{R₁}(p) ⊆ (R₁ ∩ R₂)_ℂ, and R₁ ∩ R₂ ≠ 0. The fibre components of W → B_{R₁} are integral curves
   of ℓ_{R₁}, so for m ∈ (R₁ ∩ R₂)^⊥ ∩ ℤⁿ the character s^m is constant on each of them: they
   lie in cosets of T_{R₁∩R₂}. By (a) for R₁, R₁ ∩ R₂ = R₁, so R₁ ⊆ R₂, and minimality of R₂ gives
   R₁ = R₂, a contradiction.
4. **(b), the sum.** So for generic p the two lines span the plane dlog T_pW, which therefore
   lies in (R₁ + R₂)_ℂ. As in step 1, W lies in a coset of T_{R₁+R₂}, and freeness gives
   R₁ + R₂ = ℝⁿ.
5. **(c).** A tangent vector in the kernel of dψ_p has its dlog in (R₁)_ℂ ∩ (R₂)_ℂ, hence in
   ℓ_{R₁}(p) ∩ ℓ_{R₂}(p) = 0. So ψ is generically finite, ψ(W) is 2-dimensional, and it is dense
   in the irreducible surface B_{R₁} × B_{R₂}. The kernel of Ψ is T_{R₁} ∩ T_{R₂}, of dimension
   dim(R₁ ∩ R₂) = r₁ + r₂ − n, so the image has dimension (n − r₁) + (n − r₂), and Ψ is onto.
6. **(d), the product.** Now Ψ is an isogeny, and μ: T_{R₁} × T_{R₂} → (ℂ^×)ⁿ, (a, b) ↦ ab, is an
   isogeny too. Ψ∘μ(a, b) = ([b], [a]), with [b] ∈ (ℂ^×)ⁿ/T_{R₁}, a finite quotient of T_{R₂}. So a
   component W̃ of μ⁻¹(W) lies in Γ₁′ × Γ₂′, with Γ₁′ ⊆ T_{R₁} the preimage of B_{R₂} and
   Γ₂′ ⊆ T_{R₂} that of B_{R₁}, both finite unions of curves. Being a surface, W̃ = Γ₁ × Γ₂ with
   irreducible curves Γ_i ⊆ T_{R_i}, which are free, since otherwise W would lie in a coset of a
   proper subtorus.
7. **(d), the fibration subspaces.** μ is the identity on Lie algebras, so W and W̃ have the same
   fibration subspaces. Let R be one, and φ: T_{R₁} × T_{R₂} → T′ := (ℂ^×)ⁿ/T_R the quotient
   composed with μ, so φ(a, b) = φ₁(a)φ₂(b) for homomorphisms φ_i, and the closure Γ of
   φ₁(Γ₁)φ₂(Γ₂) is a curve.
   * If φ₁(Γ₁) is a point, Γ₁ lies in a coset of the identity component of ker φ₁, which is then
     T_{R₁} as Γ₁ is free. So φ₁ is trivial on T_{R₁} and R₁ ⊆ R. Likewise for φ₂.
   * Otherwise both Γ_i′ := closure of φ_i(Γ_i) are curves. For γ ∈ φ₁(Γ₁), γΓ₂′ ⊆ Γ is a curve in
     the irreducible curve Γ, so γΓ₂′ = Γ. Hence the stabiliser H of Γ₂′ contains γ⁻¹γ′ for all
     γ, γ′ ∈ φ₁(Γ₁), and its identity component T₀ is positive-dimensional. The irreducible curve
     Γ₂′ is a union of T₀-cosets, so it is one coset and T₀ is a one-dimensional subtorus; and
     φ₁(Γ₁) lies in a coset of T₀, being irreducible inside γH.
   * Then Γ₁ lies in a coset of the identity component of φ₁⁻¹(T₀), which is T_{R₁} by freeness,
     so φ₁(T_{R₁}) ⊆ T₀. By the same argument with the factors exchanged, φ₂(T_{R₂}) ⊆ T₀. So the
     image of φ, which is T′, is T₀: R is a hyperplane. ∎

* For n = 4, (b) says that distinct minimal planes are transverse, and (d) applies; Lemma FP
  adds that there are at most two. For n ≥ 5 there is no such bound.

> **Example M05 (five minimal fibration subspaces, n = 5).** Let W ⊆ (ℂ^×)⁵ be the image of
> (a, b) ↦ (a, 1 − a, b, 1 − b, b − a), the complement of the braid arrangement, which is
> M_{0,5}. It is an open subset of a plane, so W is schön; it is free and not invariant under any
> one-dimensional subtorus. The five forgetful maps M_{0,5} → M_{0,4} are monomial maps onto
> lines in (ℂ^×)², with kernels
> * R₁ = span(e₃, e₄, e₅) (forget b: s ↦ (s₁, s₂)), R₂ = span(e₁, e₂, e₅) (forget a),
> * R₃ = {x₁ − x₂ − x₃ + x₄ = 0 = x₅ − x₂ − x₃} (forget ∞: s ↦ (s₁s₄/s₂s₃, s₅/s₂s₃)),
> * R₄ = {x₂ = x₄ = x₅} (forget 0: s ↦ (s₂/s₄, s₅/s₄)), R₅ = {x₁ = x₃ = x₅} (forget 1).
>
> Each is a minimal fibration subspace of dimension 3 = n − 2, and any two meet in a line and
> span ℝ⁵.

*Verification.* The cross-ratio identities (λ + μ = 1 for each image) are direct. The fibres
are punctured lines, free in T_{R_i}. The remaining claims are checked by `num/fpn_check.py` (§8):
rank 1 of the monomial maps on T_pW at random p, rank 3 of dlog along each fibre, pairwise sums
of rank 5, and that no non-zero integer vector lies in dlog T_pW for all p. ∎

* So among the planes of a free surface, more than two can carry the D2 structure once n ≥ 5. By
  Theorem SR below, at most one of them can be the cylinder direction of all components of C.

## 3. Cylindrical components share one direction (Theorem SR)

Call a component C′ of C *cylindrical* if C′ + R_ℂ = C′ for some fibration subspace R of W.
* A D2 component in the sense of Lemma D2 (real points Zariski dense, (E) failing on an open set
  of real points) is cylindrical, by Lemma D2(a), (b).
* Conversely, if C′ is cylindrical for R, then ℓ_R(p) ⊆ R_ℂ ⊆ T_ζC′ at every smooth point ζ of C′,
  so (E) fails at every smooth real point of C′, and for every maximal cone σ of Trop(W),
  span σ ∩ R ≠ 0, because the projection of Trop(W) along R is the 1-dimensional Trop(B_R). So
  T_ζC′ ∩ span_ℂ σ ⊇ span_ℂ σ ∩ R_ℂ ≠ 0, and ζ + (span_ℂ σ ∩ R_ℂ) ⊆ C′: no contact on C′ is an
  isolated root, at any cone. All the charts of Definition G₂ other than the D2 rows (Lemma CYL,
  Proposition D2_B, Theorem RO₂) are blind on a cylindrical component.

> **Theorem SR (one cylinder direction) [P].** Let n ≥ 4, W ⊆ (ℂ^×)ⁿ a free irreducible surface,
> and C = Z(F₁, F₂) ⊆ ℂⁿ, with F₁, F₂ forms, of pure dimension n − 2.
> * (a) A cylindrical component C′ is cylindrical for exactly one R ∈ 𝓡_min(W), written R(C′),
>   and dim R(C′) ≤ n − 2.
> * (b) If C′, C″ are cylindrical with R(C′) ≠ R(C″), then dim(C′ ∩ C″) ≤ n − 4.
> * (c) If every component of C is cylindrical, there is one R ∈ 𝓡_min(W) with R(C′) = R for all
>   C′. Then C + R_ℂ = C, and C = π⁻¹(D) for the cone D := π(C) ⊆ ℂⁿ/R_ℂ of pure dimension
>   n − 2 − r. If C is generically reduced, the ideal (F₁, F₂) is generated by two forms of
>   degrees d₁, d₂ in the coordinates of ℂⁿ/R_ℂ, so D is a complete intersection.
> * (d) In (c), if C is the cone of a free complete intersection X and C is generically reduced,
>   then r ≤ n − 3. If moreover W is not invariant under a one-dimensional subtorus, then r ≥ 2,
>   so n ≥ 5.
>
> For n = 4, (c) and (d) say that the D2 planes cannot make up a generically reduced C: this is
> Lemma G4, with the degree count replaced by connectedness.

*Proof.*
1. **(a).** If C′ is cylindrical for a fibration subspace R, it is cylindrical for every minimal
   R₀ ⊆ R, and one exists (descending chains of subspaces are finite). If it were cylindrical for
   two distinct R₁, R₂ ∈ 𝓡_min(W), it would be invariant under (R₁ + R₂)_ℂ = ℂⁿ (Lemma FPₙ(b)),
   but C′ ≠ ℂⁿ. And C′ ⊇ ζ + R_ℂ for any ζ ∈ C′, so r ≤ dim C′ = n − 2.
2. **(b).** Write R_i := R(C′), R_j := R(C″), r_i, r_j their dimensions, and π_i, π_j the
   quotient maps. Then C′ = π_i⁻¹(D′) and C″ = π_j⁻¹(D″) with D′ := π_i(C′), D″ := π_j(C″) closed
   cones of dimensions n − 2 − r_i and n − 2 − r_j. By Lemma FPₙ(b), R_i + R_j = ℝⁿ, so
   π_j restricted to (R_i)_ℂ is onto ℂⁿ/(R_j)_ℂ, with kernel of dimension r_i + r_j − n.
   * For y ∈ C′ the fibre of π_i|_{C′∩C″} through y is (y + (R_i)_ℂ) ∩ C″, since y + (R_i)_ℂ ⊆ C′.
     The affine map y + (R_i)_ℂ → ℂⁿ/(R_j)_ℂ is onto with fibres of dimension r_i + r_j − n, so the
     preimage of D″ in it has dimension (r_i + r_j − n) + (n − 2 − r_j) = r_i − 2.
   * The image π_i(C′ ∩ C″) lies in D′, of dimension n − 2 − r_i. So
     dim(C′ ∩ C″) ≤ (n − 2 − r_i) + (r_i − 2) = n − 4.
3. **(c), one direction.** Group the components by R(C′), and suppose there are at least two
   groups. Let A be the union of the components of one group and B the union of the others. By
   (b), dim(A ∩ B) ≤ n − 4, so ℙ(A ∩ B) ⊆ ℙ^{n−1} has dimension ≤ n − 5.
   * Take a linear subspace Λ ⊆ ℂⁿ of dimension 4, generic (Λ = ℂ⁴ if n = 4). Then ℙ(Λ) ≅ ℙ³
     misses ℙ(A ∩ B), since it has codimension n − 4; it meets ℙ(A) and ℙ(B), which have dimension
     n − 3 ≥ n − 4; and Y := ℙ(C) ∩ ℙ(Λ) = Z(F₁|_Λ, F₂|_Λ) has pure dimension 1.
   * So Y is a complete intersection curve in ℙ³, and Y = (ℙ(A) ∩ ℙ(Λ)) ⊔ (ℙ(B) ∩ ℙ(Λ)) is the
     disjoint union of two non-empty closed sets.
   * But a complete intersection of positive dimension in ℙ^N is connected: the Koszul resolution
     of 𝒪_Y and H^i(ℙ^N, 𝒪(k)) = 0 for 0 < i < N give H⁰(Y, 𝒪_Y) = ℂ [lit; Hartshorne,
     *Algebraic Geometry*, Exercise III.5.5]. This contradiction leaves one group, with one R.
4. **(c), the cylinder.** Every component is invariant under R_ℂ, so C is. In coordinates
   y = (y′, z) with R_ℂ = {y′ = 0}, C = D × ℂ^r, D = π(C), of pure dimension n − 2 − r.
5. **(c), the ideal.** Let C be generically reduced, and I := (F₁, F₂) ⊆ ℂ[y].
   * I is generated by a regular sequence, so it is unmixed (Macaulay), and it is generically
     reduced. So its primary components are the primes of the components of C, and I = I(C).
   * I(C) is invariant under translation by R_ℂ. For f ∈ I(C), f(y′, z + v) ∈ I(C) for all
     v ∈ ℂ^r, and the coefficients of this polynomial in v are linear combinations of finitely
     many of its values, so ∂_z^α f ∈ I(C) for all α. Writing f = Σ_α f_α(y′)z^α, the coefficients
     of maximal |α| are constant multiples of ∂_z^α f, hence in I(C), and induction on the
     z-degree gives f_α ∈ J := I(C) ∩ ℂ[y′] for all α. So I = Jℂ[y].
   * ℂ[y] is free over ℂ[y′], so I/(y)I ≅ J/(y′)J as graded vector spaces. So J has two minimal
     homogeneous generators G₁, G₂, of degrees d₁, d₂, and (G₁, G₂)ℂ[y] = (F₁, F₂). Then
     D = Z(G₁, G₂).
6. **(d).** If r = n − 2, then dim D = 0, so D = {0} and C = R_ℂ is irreducible. Generic
   reducedness gives d₁d₂ = deg C = 1, so both equations of X are of degree 1, with top forms
   vanishing on R_ℂ, that is, linear combinations of the forms q·y with q ∈ R^⊥ ∩ ℤⁿ. Then some
   q·y is constant on X, and X is not free. So r ≤ n − 3. If W is not invariant under a
   one-dimensional subtorus, every fibration subspace has dimension ≥ 2 (Lemma FPₙ(a)). So
   2 ≤ r ≤ n − 3. ∎

* **What it uses.** Lemma FPₙ(b), the fibre-dimension count of step 2, and that a complete
  intersection curve in ℙ³ is connected. The connectedness of ℙ(C) itself (an ample divisor of
  X̄) is not enough: it does not survive removing the codimension-2 set ℙ(A ∩ B). Cutting by a
  generic ℙ³ first is what makes the intersections between groups disappear.
* **For n = 4.** (d) gives r ≤ 1. So if W is not invariant under a one-dimensional subtorus, the
  components of a generically reduced C are not all cylindrical: Lemma G4 again, now without the
  case analysis of the planes.
* **For n ≥ 5 the conclusion is not a contradiction.** It is a normal form: one fibration
  subspace R with 2 ≤ r ≤ n − 3, and C = π⁻¹(D) with D a complete intersection of codimension 2 in
  ℂ^{n−r}. These configurations exist.

> **Example SR₅ (every component cylindrical, n = 5) [P].** Let R = span(e₄, e₅), y′ = (y₁, y₂, y₃),
> and
> * F₁ := (y₁ + y₃)(y₁ − 2y₃)(y₁ − 3y₃), F₂ := (y₂ + 2y₃)(y₂ − 3y₃)(2y₂ − y₃),
> * X := {y₄ + F₁(y′) = 0, y₅ + F₂(y′) = 0}, the graph of z = −F(y′) over ℂ³,
> * W := {s₂ = 1 + s₁, s₃ = 2 + s₁, s₅ = s₁ + s₄}.
>
> Then X is a free complete intersection, C = D × ℂ² with D the nine real lines
> {y₁ = a y₃, y₂ = b y₃}, a ∈ {−1, 2, 3}, b ∈ {−2, 3, 1/2}, so C is reduced and its components
> are nine rational 3-planes; W is schön, free and not invariant under a one-dimensional
> subtorus, and fibred by free curves (lines) in T_R-cosets over the free curve
> W′ = {(t, 1 + t, 2 + t)}; X × W is free and rotund. Every component of C is cylindrical for R,
> and every chart of `ASSEMBLY_E2.md` §1 is blind on it:
> * the contacts are not isolated, and (E) fails, by the remark before Theorem SR;
> * Lemma CYL does not apply (r = 2), nor Proposition D2_B (π(X) = ℂ³, case A);
> * in Theorem RO₂, c(ζ) = (Φ_{k,2}(ζ))_k ≡ 0, so c̃ is constant along every R-orbit, the
>   Jacobian (h_ρ′ | c̃′) has a zero column, and Theorem RO₂ does not apply;
> * Lemma D2₀ needs C′ = R_ℂ.
>
> Proposition D2_A below gives infinitely many exponential points (`num/d2a_check.py`).

*Proof of the claims.* X is the graph of the polynomial map −F over ℂ³, so it is smooth,
irreducible and a complete intersection, with top forms F₁, F₂ (y₄, y₅ have degree 1 < 3). It is
free: a relation m′·y′ − m₄F₁ − m₅F₂ = const on ℂ³ forces m₄ = m₅ = 0 (F₁, F₂ are cubic and
linearly independent) and then m′ = 0. F₁ is a product of three forms in (y₁, y₃) and F₂ of three
in (y₂, y₃), so Z(F₁, F₂) ⊆ ℂ³ is the nine lines listed, which are distinct, and d₁d₂ = 9: C is
reduced. W is an open subset of an affine plane in ℂ⁵, hence schön, parametrised by
(a, c) ↦ (a, 1 + a, 2 + a, c, a + c).
* *Free.* If s^m is constant on W, then c^{m₄}(a + c)^{m₅} is constant in c, so m₄ = m₅ = 0, and
  then a^{m₁}(1 + a)^{m₂}(2 + a)^{m₃} is constant, so m = 0.
* *Not T_v-invariant.* If t^v·s ∈ W for all s ∈ W and t ∈ ℂ^×, then t^{v₂}s₂ − t^{v₁}s₁ = 1 for all
  t, with s₂ − s₁ = 1 and s₁, s₂ generic, forces v₁ = v₂ = 0; likewise v₃ = 0; and
  t^{v₅}(s₁ + s₄) − s₁ − t^{v₄}s₄ = 0 for all t forces v₄ = v₅ = 0.

Its image in (ℂ^×)⁵/T_R is W′, a free line, and the fibres {s₅ = t + s₄} are free lines in
T_R ≅ (ℂ^×)². Rotundity: by Proposition RS it can fail only through a rational R′ of codimension
≥ 2 with X + R′_ℂ = X, but X, the graph of a non-affine polynomial map, is invariant under no
translation. ∎

* The same construction works for every n ≥ 5: y′ ∈ ℂ^{n−2}, F₁, F₂ products of three rational
  linear forms in general position, W′ a generic line in (ℂ^×)^{n−2}, fibres {s_n = s₁ + s_{n−1}}.
  So Lemma G4 has no analogue for n ≥ 5: a global argument for n ≥ 5 must find points
  on cylindrical components. §4 does this for r = 2 in case A.

## 4. A chart for cylindrical configurations with r = 2 (Proposition D2_A)

**Setting of this section.** R ⊆ ℝⁿ is a rational plane (r = 2), and after a change of
coordinates by GL_n(ℤ), y = (y′, z) ∈ ℂ^{n−2} × ℂ² and s = (s′, s_R), with π(y) = y′.
* W is fibred by curves in T_R-cosets, with R minimal: W′, the closure of [π](W), is a free curve
  in (ℂ^×)^{n−2}, and the generic fibre W_{s′} := {s_R : (s′, s_R) ∈ W} is a free curve in (ℂ^×)²
  (Lemma FPₙ(a)).
* X ⊆ ℂⁿ is irreducible of dimension n − 2 and π(X) is dense in ℂ^{n−2} (case A of Lemma D2).
  So π|_X is generically finite. Write C for the cone of X.
* **Regular directions.** ζ′ ∈ ℂ^{n−2} ∖ 0 is *regular for X* if there are a convex
  neighbourhood N of ζ′, a real e > 1 and a holomorphic A: N → ℂ² ∖ 0 with the following
  property. For every M > 0 there is K₀ such that for K ≥ K₀ there is a holomorphic Z_K on a
  neighbourhood of 𝒩_K := {Kζ″ + d : ζ″ ∈ N, |d| ≤ M}, with (y′, Z_K(y′)) ∈ X there, and
  K^{−e}Z_K(Kζ″ + d) → A(ζ″) as K → ∞, uniformly for ζ″ ∈ N, |d| ≤ M. Call e the exponent and A
  the leading coefficient.

> **Lemma REG (regular directions) [P].** In this setting suppose that π(C) is not dense in
> ℂ^{n−2}. Then there is a proper Zariski-closed cone Σ_X ⊆ ℂ^{n−2}, invariant under ℂ^× and
> containing π(C), such that every ζ′ ∉ Σ_X is regular. Near such ζ′ the leading coefficient
> extends to a holomorphic function on any simply connected open cone avoiding Σ_X, homogeneous
> of degree e: A(cζ″) = c^eA(ζ″), for a continuous determination of c^e.
> * In the configuration of Theorem SR(c) with r = 2, π(C) = D has codimension 2.

*Proof.*
1. **The covering.** π|_X is dominant and generically finite, so there are δ ≥ 1 and a non-zero
   polynomial Δ on ℂ^{n−2} such that over U₀ := {Δ ≠ 0}, π: X ∩ π⁻¹(U₀) → U₀ is a finite étale
   covering of degree δ.
2. **The coordinates.** z₁ and z₂ are algebraic over ℂ(y′). Let P_j(y′, w) = Σ_m p_{jm}(y′)w^m be
   the minimal polynomial of z_j, cleared of denominators. Over U₀ every local branch of z_j is a
   root of P_j(y′, ·).
3. **Newton polygons in K.** For ζ″ in a compact set and |d| ≤ M,
   p_{jm}(Kζ″ + d) = K^{D_{jm}}(top(p_{jm})(ζ″) + O(1/K)), D_{jm} := deg p_{jm}, top the top-degree
   part. Let Σ_j be the union of the zero sets of the top(p_{jm}) that are not ≡ 0. For ζ″ ∉ Σ_j
   the Newton polygon of P_j(Kζ″ + d, w) in the variables (K, w) is that of the points
   (m, D_{jm}), and does not depend on ζ″ or d. Every root w satisfies w = K^{e′}(a(ζ″) + o(1))
   uniformly, where −e′ is the slope of an edge and a(ζ″) ≠ 0 a root of the edge polynomial
   Σ_{edge} top(p_{jm})(ζ″)a^m. The d-dependence enters only in the O(1/K) terms, so a does not
   depend on d.
   * The edge polynomial is weighted homogeneous: D_{jm} + e′m is constant on the edge, so its
     roots satisfy a(cζ″) = c^{e′}a(ζ″).
   * Off a further proper Zariski-closed cone (where distinct roots of an edge polynomial
     collide), the distinct roots a are holomorphic in ζ″ with constant multiplicities.
4. **The branches of X.** Let Σ_X be the union of the closure of π(C), the zero set of top(Δ),
   the Σ_j and the cones of step 3; it is a proper Zariski-closed cone, invariant under ℂ^×. Let
   N be a convex neighbourhood of ζ′ ∉ Σ_X with N̄ ∩ Σ_X = ∅. Then
   Δ(Kζ″ + d) = K^{deg Δ}(top(Δ)(ζ″) + O(1/K)) ≠ 0 on 𝒩_K for K ≥ K₀, so 𝒩 := ⋃_{K≥K₀}𝒩_K ⊆ U₀.
   𝒩 is convex (a convex combination of K₁ζ₁ + d₁ and K₂ζ₂ + d₂ is K₃ζ₃ + d₃ with K₃ ≥ K₀,
   ζ₃ ∈ N, |d₃| ≤ M), so X ∩ π⁻¹(𝒩) is the union of δ graphs of holomorphic maps Z = (z₁, z₂).
   Each coordinate of each graph is a root of P_j, hence of the form K^{e_j}(a_j(ζ″) + o(1)) for a
   root function a_j; by continuity and connectedness of 𝒩 it is the same root function on all
   of it. Fix one graph and put
   e := max(e₁, e₂) and A := (a₁[e₁ = e], a₂[e₂ = e]) ≠ 0. Homogeneity of A is step 3.
5. **e > 1.** If e ≤ 1, then |Z_K(Kζ′)| = O(K), and the points (Kζ′, Z_K(Kζ′)) ∈ X have, after
   division by K, a limit point (ζ′, b), which lies in the cone C. So ζ′ ∈ π(C) ⊆ Σ_X, against
   the choice of ζ′.
6. **The last bullet.** In Theorem SR(c), C = π⁻¹(D) with dim D = n − 4. ∎

Near a puncture P of W′ write the end of W′ and the fibres as follows. At the point of the
normalisation of the closure of W′ over P there is a coordinate u, |u| < u₀, with
s′ = u^{v_P}h′(u), v_P ∈ ℤ^{n−2} ∖ 0 and h′ holomorphic and non-vanishing. The generic fibre is the
zero set of some g ∈ ℂ(W′)[s_R^{±1}]; after multiplication by a power of u,
g(u, s_R) = Σ_{λ∈S} a_λ(u)s_R^λ, with a_λ holomorphic for |u| < u₀, a_λ ≢ 0 exactly for λ ∈ S ⊆ ℤ²,
and W_{s′(u)} = {g(u, ·) = 0} for 0 < |u| < u₀ (shrinking u₀ removes the finitely many special
fibres). S lies on no line, since the generic fibre is free. Write a_λ(u) = u^{m_λ}β_λ(u) with
β_λ(0) ≠ 0.

> **Proposition D2_A (a chart at a puncture of W′, r = 2, case A) [P].** In this setting let
> κ ∈ ℝ^{n−2} and λ̃₀ ∈ ℂ with Re λ̃₀ < 0, and suppose:
> * (Reg) ζ′₀ := λ̃₀v_P + 2πiκ is regular for X, with exponent e > 1 and leading coefficient A;
> * (Tie) the set F of the λ ∈ S that maximise Re(λ·A(ζ′₀)) has at least two elements and lies
>   on a line λ_a + ℝw, with w ∈ ℤ² primitive, and w·DA(ζ′₀)v_P ≠ 0.
>
> Then X × W has infinitely many exponential points. For every ρ₁ > 0 and every large K there
> are exponential points
> y = (y′, z), y′ = Kλ̃v_P + log h′(e^{Kλ̃}) + 2πik, z = K^e(A(λ̃v_P + 2πiκ) + o(1)),
> with |λ̃ − λ̃₀| < ρ₁ and k ∈ ℤ^{n−2}, |k − Kκ| ≤ √n. So e^{y′} → P, and |z|/|y′| → ∞; there are
> at least cK^e such points for each large K, for some c > 0.

*Proof.*
1. **The family.** For K large put k := k_K with |k − Kκ| ≤ √n, let Δ := {|λ̃ − λ̃₀| ≤ ρ₁}, with
   ρ₁ < |Re λ̃₀|/2 small (fixed below), and for λ̃ ∈ Δ put u := e^{Kλ̃}, so
   |u| ≤ e^{K Re λ̃₀/2} < u₀. Put y′(λ̃) := Kλ̃v_P + log h′(u) + 2πik = K(λ̃v_P + 2πiκ) + d_K(λ̃),
   with a branch of log h′ on |u| < u₀, so |d_K| ≤ M := sup|log h′| + π√n. Then
   e^{y′(λ̃)} = u^{v_P}h′(u) ∈ W′. By (Reg), for ρ₁ small, z(λ̃) := Z_K(y′(λ̃)) is holomorphic on
   Δ, (y′(λ̃), z(λ̃)) ∈ X, and
   K^{−e}z(λ̃) = a(λ̃) + o(1) uniformly on Δ, with a(λ̃) := A(λ̃v_P + 2πiκ). The point y(λ̃) is an
   exponential point exactly when
   G_K(λ̃) := g(u, e^{z(λ̃)}) = Σ_{λ∈S} a_λ(u)e^{λ·z(λ̃)} = 0.
2. **Choice of ρ₁.** Put f := w·a. Then f′(λ̃₀) = w·DA(ζ′₀)v_P ≠ 0, and Re f(λ̃₀) = 0, since λ_a and
   λ_a + jw ∈ F, j ≠ 0, have the same value of Re(λ·a(λ̃₀)). Take ρ₁ so small that f is univalent
   on Δ, and that for some η > 0, max_{c∈F}Re(λ_c·a(λ̃)) − Re(λ·a(λ̃)) ≥ 3η for all λ ∈ S ∖ F and
   λ̃ ∈ Δ (the inequality is strict at λ̃₀).
3. **The edge.** Write F = {λ_c = λ_a + j_cw}, with min j_c = 0 and J := max j_c ≥ 1. Take a
   non-vertical edge of the lower boundary of the convex hull of the points (j_c, m_c), c ∈ F; it
   exists as two values of j occur. Let m = m̄ + μj be its line, F_E the set of c on it (at least
   two, with distinct j_c), and ε₁ := min over c ∈ F ∖ F_E of m_c − m̄ − μj_c > 0 (∞ if empty).
4. **Factorisation.** Put τ(λ̃) := w·z(λ̃) + μKλ̃ and Ω := e^τ, and write u^ν := e^{νKλ̃} for
   real ν. Then
   G_K = e^{λ_a·z}u^{m̄}[P_E(Ω) + R₁ + R₂], P_E(Ω) := Σ_{c∈F_E} β_c(0)Ω^{j_c},
   with R₁ := Σ_{c∈F_E}(β_c(u) − β_c(0))Ω^{j_c} + Σ_{c∈F∖F_E}β_c(u)u^{m_c−m̄−μj_c}Ω^{j_c} and
   R₂ := Σ_{λ∉F}β_λ(u)u^{m_λ−m̄}e^{(λ−λ_a)·z}. The prefactor does not vanish.
5. **The errors.** Fix T > 0 and let Δ_T := {λ̃ ∈ Δ : |Re τ(λ̃)| ≤ T}. On Δ_T, |Ω| ∈ [e^{−T}, e^T].
   * |R₁| ≤ C_T(e^{K Re λ̃} + e^{−ε₁K|Re λ̃|}) ≤ C_Te^{−cK}, with c := min(1, ε₁)|Re λ̃₀|/2.
   * Re τ = K^e(Re f + o(1)) + O(K), so |Re f| = o(1) on Δ_T. Then for c ∈ F,
     Re((λ_c − λ_a)·a) = j_c Re f = o(1), and by step 2, Re((λ − λ_a)·a) ≤ −2η for λ ∉ F and K
     large. As |β_λu^{m_λ−m̄}| ≤ Ce^{C₁K}, |R₂| ≤ Ce^{C₁K − 2ηK^e + o(K^e)} ≤ e^{−ηK^e}, since
     e > 1.
6. **τ is a good coordinate.** τ = K^e(f + o(1)) uniformly on Δ, as μK = o(K^e). Choose r₀ > 0 so
   that f⁻¹ of the disc of radius r₀ about f(λ̃₀) lies in {|λ̃ − λ̃₀| < ρ₁/4}. By Rouché, for K
   large and every t with |t/K^e − f(λ̃₀)| < r₀, τ − t has exactly one zero in
   {|λ̃ − λ̃₀| < ρ₁/2}. So τ maps an open set onto each such disc of t bijectively.
7. **Zeros.** P_E has at least two terms with distinct exponents, so it has a root Ω* ≠ 0. Put
   t_m := log Ω* + 2πim, and choose r₂ ∈ (0, 1) such that P_E(e^t) ≠ 0 for 0 < |t − t_m| ≤ r₂, and
   c₆ := min_{|t−t_m|=r₂}|P_E(e^t)| > 0; both are independent of m, by periodicity. As
   Re f(λ̃₀) = 0 and Re t_m is bounded, |t/K^e − f(λ̃₀)| < r₀ on the discs |t − t_m| ≤ r₂ for
   ≍ r₀K^e values of m. For each of them let D_m be the preimage under τ of {|t − t_m| < r₂}
   (step 6). On ∂D_m, |Re τ| ≤ |log|Ω*|| + 1 =: T, so ∂D_m ⊆ Δ_T, |P_E(e^τ)| = c₆ and
   |R₁ + R₂| ≤ C_Te^{−cK} + e^{−ηK^e} < c₆ for K large. By Rouché, P_E(e^τ) + R₁ + R₂ has a zero
   λ̃* in D_m, so G_K(λ̃*) = 0.
8. **Conclusion.** y(λ̃*) is an exponential point, with the stated asymptotics. Distinct m give
   distinct λ̃*, hence distinct z, and |y′(λ̃*)| ≍ K → ∞, so there are infinitely many. ∎

* **What the chart uses.** No Kronecker condition, no (E), no coincidence value: the quotient
  sheet k is arbitrary, and all the freedom is the variable λ̃ of the fibre condition. The
  polynomial growth |z| ≍ |y′|^e with e > 1, which comes from ζ′₀ ∉ π(C), makes the terms of
  the fibre equation separate at the scale K^e, while the linear terms m_λKλ̃ from the end of W′
  are of lower order.
* **Where the points go.** e^{y′} → P, and z/|z| tends to the direction of A(ζ′₀) in R_ℂ ⊆ C:
  the points accumulate at the singular subspace R_ℂ of the cylinder configuration, not at a
  generic direction of any component. This is why no chart of `ASSEMBLY_E2.md` §1 sees them.
* It applies to any cylindrical C′ with r = 2 in case A, not only in the configuration of
  Theorem SR(c), as long as π(C) is not dense. For n = 4 with C′ = R_ℂ this needs v_P off π(C″)
  for the other components C″, a condition Lemma D2₀ does not see.

The hypothesis (Tie) holds near the end of a ray, under a condition on the leading coefficient
at v_P.

> **Lemma FT (ties at the far end of a puncture) [P].** In the setting of Proposition D2_A,
> suppose that an open cone 𝒞 ∋ v_P consists of regular directions, with one exponent e > 1 and
> one leading coefficient A, holomorphic on 𝒞 and homogeneous of degree e (by Lemma REG this
> holds if v_P ∉ Σ_X). Put α := A(v_P) ≠ 0 and β(κ) := DA(v_P)κ for κ ∈ ℝ^{n−2}. Then (Reg)
> and (Tie) hold at some λ̃₀ with Re λ̃₀ < 0 in each of the following cases.
> * (a) α is not a complex multiple of a real vector. Then this holds for every κ.
> * (b) α = c·a with c ∈ ℂ^× and a ∈ ℝ², and b(κ) ∉ ℝa for some κ, where
>   b(κ) := Re(2πie^{i(e−1)φ*}β(κ)) ∈ ℝ² and φ* ∈ (π/2, 3π/2) is an angle with Re(ce^{ieφ*}) = 0
>   (one exists, as eπ > π).
>
> If α ∈ ℝ² and DA(v_P) is real, as for X defined over ℝ and a branch real at v_P, then (b) holds
> (with c = 1) if and only if DA(v_P) has rank 2.
>
> So, if some puncture P of W′ has such a cone and (a) or (b) holds, X × W has infinitely many
> exponential points.

*Proof.*
1. **Expansion.** For λ̃ = ρe^{iφ} with ρ large and φ ∈ (π/2, 3π/2),
   λ̃v_P + 2πiκ = λ̃(v_P + 2πiκ/λ̃), which lies in the open cone 𝒞 for ρ large; so (Reg) holds
   there. By homogeneity and Taylor's formula at v_P,
   A(λ̃v_P + 2πiκ) = λ̃^eα + 2πiλ̃^{e−1}β(κ) + O(ρ^{e−2}), so for λ ∈ S
   g_λ(ρ, φ) := Re(λ·A(ρe^{iφ}v_P + 2πiκ))
   = ρ^e Re((λ·α)e^{ieφ}) + ρ^{e−1}Re(2πie^{i(e−1)φ}λ·β(κ)) + O(ρ^{e−2}),
   and likewise for the φ-derivatives (Cauchy estimates).
2. **A tie from a crossing of maximisers.** Suppose that on an interval I = [φ₋, φ₊] all g_λ
   with λ ∉ F₁ stay below max_{λ∈F₁} g_λ, that F₁ lies on a line λ_a + ℝw, and that at φ₋ only
   λ₋ ∈ F₁ and at φ₊ only λ₊ ≠ λ₋ maximise g over F₁. Let φ₀ := sup{φ ∈ I : λ₋ maximises g(ρ, φ)
   over F₁}. By continuity λ₋ is a maximiser at φ₀, and so is some other element of F₁, otherwise
   λ₋ would stay the only one slightly beyond φ₀. So at λ̃₀ := ρe^{iφ₀} the maximiser set F lies
   in F₁, is collinear and has at least two elements.
3. **Case (a).** x ↦ x·α is an ℝ-linear isomorphism ℝ² → ℂ, so P := conv{λ·α : λ ∈ S} is a
   polygon with non-empty interior. Re(μe^{ieφ}) = ⟨μ, e^{−ieφ}⟩ for the real inner product on
   ℂ ≅ ℝ². The outer unit normals of the edges of P positively span ℝ², so they do not lie in a
   closed half-circle, while {e^{−ieφ} : π/2 < φ < 3π/2} is an open arc of length eπ > π. So it
   contains the outer normal e^{−ieφ*} of an edge. Let F₁ := {λ ∈ S : λ·α on that edge}: it is
   collinear, with two endpoints λ₋ ≠ λ₊. For φ near φ* the leading term ρ^eRe((λ·α)e^{ieφ}) is
   maximal only on F₁ (with a margin for λ ∉ F₁), at φ* − δ only at one endpoint and at φ* + δ only
   at the other. For ρ large the same holds for g, by step 1, and step 2 gives λ̃₀. The derivative:
   w·DA(λ̃₀v_P + 2πiκ)v_P = (d/dλ̃)(w·A(λ̃v_P + 2πiκ)) = eλ̃₀^{e−1}(w·α + O(1/ρ)), and w·α ≠ 0
   as the map x ↦ x·α is injective. So (Tie) holds for ρ large.
4. **Case (b).** Let b := b(κ) ∉ ℝa, and σ₀ := −e Im(ce^{ieφ*}), which is ±e|c| ≠ 0. For
   φ = φ* + s/ρ, |s| ≤ s₀, step 1 gives ρ^{1−e}g_λ = ℓ_λ(s) + O((1 + s²)/ρ), with the lines
   ℓ_λ(s) := σ₀(λ·a)s + λ·b. As a, b are independent, λ ↦ (λ·a, λ·b) is injective, so distinct λ
   give distinct lines. Their slopes are not all equal (a ≠ 0, S on no line), so the upper
   envelope has a breakpoint s₁. The lines through the envelope point (s₁, y₁) are those of
   F₁ := {λ : λ·(σ₀s₁a + b) = y₁}, which is collinear, as σ₀s₁a + b ≠ 0, with at least two elements,
   of distinct slopes. So step 2 applies on [φ* + (s₁ − δ)/ρ, φ* + (s₁ + δ)/ρ] for δ small and ρ
   large, with λ₋, λ₊ the elements of F₁ of smallest and largest slope. The direction w of F₁
   satisfies w·(σ₀s₁a + b) = 0; if w·a = 0 then w·b = 0 and w = 0. So w·α = c(w·a) ≠ 0, and the
   derivative is non-zero as in step 3.
5. **The real case.** For real x ∈ ℝ², Re(2πie^{iθ}x) = −2π sin θ·x. Here eφ* ≡ π/2 (mod π), so
   sin((e − 1)φ*) = ±cos φ*, which is non-zero for φ* ∈ (π/2, 3π/2). So b(κ) = ∓2π cos φ*·DA(v_P)κ,
   and b(κ) ∉ ℝα for some κ if and only if the image of DA(v_P) is not ℝα. It contains
   DA(v_P)v_P = eα, by homogeneity. So the condition is rank DA(v_P) = 2. ∎

* **In Example SR₅.** Take the puncture t → ∞ of W′ = {(t, 1 + t, 2 + t)}: u = 1/t,
  v_P = −(1, 1, 1), h′(u) = (1, 1 + u, 1 + 2u), and g = us₅ − us₄ − 1, so
  S = {(0, 1), (1, 0), (0, 0)} with m = (1, 1, 0). X is the graph of −F, so every ζ′ with F(ζ′) ≠ 0
  is regular with e = 3 and A = −F (directly from the definition), and F(v_P) = (−4, 6) ≠ 0. Then
  α = F(1, 1, 1) = (4, −6) is real, and DA(v_P) = −DF(1, 1, 1) = (4, 0, −16; 0, 11, 7) has rank 2.
  So Lemma FT(b) and Proposition D2_A apply, and Example SR₅ has infinitely many exponential
  points. `num/d2a_check.py` (§8.2) finds them.
* **What is left in case A with r = 2:** every puncture P of W′ with v_P ∈ Σ_X, or with
  α ∈ ℂ·a and b(κ) ∈ ℝa for every κ (for real data: rank DA(v_P) ≤ 1). These are closed
  conditions on X and W′. Then the tie is decided by the linear terms m_λKλ̃ or by later Puiseux
  terms, which Proposition D2_A does not use; `num/d2a_check.py` part 3 shows a sheet (κ = 0, where
  b(κ) = 0) on which the points still exist.

## 5. Contacts at a real point without an invertible cone (Lemma E₂ᶠ)

Theorem E₂ asks for a maximal cone σ with L(ξ₀)V_σ invertible. What Theorem E_m needs is weaker:
an isolated root. The following lemma uses only that.

> **Lemma E₂ᶠ (contacts from isolated fibres) [P].** Let X be a complete intersection with cone
> C = Z(F₁, F₂), and let ξ₀ be a real point at which C is smooth (rank L(ξ₀) = 2), on the component
> C′. Let σ = cone(v₁, v₂), with v₁, v₂ independent and V := (v₁ | v₂), be of one of two kinds:
> * (S) W is schön and σ is a maximal cone of a unimodular tropical fan of W;
> * (NS) σ = σ_I with |I| = 2 and E_I ≠ ∅, for a log resolution W̃ of W as in Lemma NS.
>
> Suppose:
> * (Iso_σ) ξ₀ is an isolated point of C ∩ (ξ₀ + span_ℂσ);
> * and either (i) R(ξ₀) = 0, or (ii) R(ξ₀) = ℝr with (r·v₁)(r·v₂) < 0, and in case (NS) the
>   vector w_σ := |r·v₂|v₁ + |r·v₁|v₂ spans no ray ℝ_{≥0}v_j of the resolution.
>
> Then X × W has infinitely many exponential points, from Theorem E_m (Lemma NS(d) in case (NS))
> at contacts ζ near 2πiξ₀ with Re ζ ∈ −relint σ. They are Zariski dense in X × W whenever
> Theorem Z_m applies, for instance for free X.

*Proof.*
1. **Contacts and roots.** Let ζ ∈ C with Re ζ ∈ −relint σ. Then Re ζ = Vω₀ with ω₀ ∈ ℝ² in the
   open negative orthant; put θ := Im ζ/2π, so ζ = Vω₀ + 2πiθ. The map ω ↦ Vω + 2πiθ is an
   isomorphism of ℂ² onto ζ + span_ℂσ, and F(Vω + 2πiθ) = 0 iff Vω + 2πiθ ∈ C. So ω₀ is an
   isolated root of the top-form system of Theorem E_m iff ζ is isolated in C ∩ (ζ + span_ℂσ).
   In case (S) Theorem E_m then gives the points; in case (NS), Lemma NS(d) does, when −Re ζ lies
   in the open dense subset G_σ of σ of Lemma NS(c), that is, off the rays ℝ_{≥0}v_j. Density:
   Theorem Z_m.
2. **Isolatedness persists.** Let P: ℂⁿ → ℂⁿ/span_ℂσ be the quotient map. ζ ∈ C is isolated in
   C ∩ (ζ + span_ℂσ) iff the fibre of P|_C through ζ has dimension 0 at ζ. C and span_ℂσ are
   invariant under ℂ^×, so (Iso_σ) says this at p₀ := 2πiξ₀. The points of C where the fibre
   of P|_C has local dimension ≥ 1 form a closed analytic subset of C (Cartan–Remmert). So there
   is a neighbourhood U of p₀ such that every ζ ∈ C ∩ U is isolated in its fibre. Shrinking U,
   C ∩ U is a complex submanifold of dimension n − 2 with tangent space T := ker L(ξ₀) at p₀
   (L(p₀) differs from L(ξ₀) by non-zero factors on the rows).
3. **Re T = R(ξ₀)^⊥.** For r ∈ ℝⁿ: r ⊥ Re T iff Re(r·t) = 0 for all t ∈ T iff r·t = 0 for all
   t ∈ T (as T = iT) iff r lies in the row space of L(ξ₀). So (Re T)^⊥ = R(ξ₀).
4. **Case (i).** Re: C ∩ U → ℝⁿ has surjective differential at p₀, by step 3. By the submersion
   theorem its image contains a ball B about Re p₀ = 0. The cone −G_σ (in case (S), −relint σ)
   meets B. Take ζ ∈ C ∩ U with Re ζ in it, and apply steps 1 and 2.
5. **Case (ii).** Consider Π_σ: C ∩ U → ℝⁿ/span_ℝσ, ζ ↦ Re ζ mod span_ℝσ. By step 3 its
   differential at p₀ has image (r^⊥ + span_ℝσ)/span_ℝσ, which is everything, as r·v₁ ≠ 0. So
   N := Π_σ⁻¹(0) is, near p₀, a real submanifold of dimension n − 2 with
   T_{p₀}N = {t ∈ T : Re t ∈ span_ℝσ}, and Re maps T_{p₀}N onto Re T ∩ span_ℝσ = r^⊥ ∩ span_ℝσ.
   This line contains w_σ, since r·w_σ = |r·v₂|(r·v₁) + |r·v₁|(r·v₂) = 0 when the two signs differ,
   and w_σ ∈ relint σ. Take a C¹ curve γ in N with γ(0) = p₀ and Re γ′(0) = −w_σ. Then
   Re γ(t) ∈ span_ℝσ and Re γ(t) = −tw_σ + O(t²). As −w_σ lies in the open subset −relint σ of
   span_ℝσ (in case (NS), in the open set −G_σ, since w_σ spans no ray v_j), so does Re γ(t) for
   small t > 0. Apply steps 1 and 2 to ζ := γ(t). ∎

* **Relation to Theorem E₂.** If L(ξ₀)V_σ is invertible, then T ∩ span_ℂσ = 0 and (Iso_σ) holds,
  with a transversal intersection: Theorem E₂ is that case. (Iso_σ) allows T ∩ span_ℂσ ≠ 0, as
  long as the higher-order terms of C separate it.
* **At generic points it adds nothing.** Let C′_ℝ be Zariski dense in C′. If det(L(ξ)V_σ) = 0 on a
  non-empty open subset of C′_ℝ, it vanishes on C′. Then the map C′ × span_ℂσ → ℂⁿ,
  (ζ, v) ↦ ζ + v, has differential of rank < n everywhere (its image is T_ζC′ + span_ℂσ), so
  P(C′) has dimension < n − 2, every fibre of P|_{C′} has positive dimension, and (Iso_σ) fails at
  every point. So on open sets of real points (Iso_σ) is equivalent to the invertibility of
  Theorem E₂, and Lemma EI decides it. The lemma matters at real points that are not generic: the
  real points of components whose real locus is not Zariski dense (item 1 (N) and item 3 of
  `ASSEMBLY_E2.md` §3), where every L(ξ₀)V_σ can be singular while the fibres are finite.

> **Corollary E₂ᶠ₅ (real points with R = 0, n = 5) [P].** Let n = 5, W schön with a fixed
> unimodular tropical fan, X a complete intersection, and ξ₀ a real point of C at which C is
> smooth, with R(ξ₀) = 0. Then X × W has infinitely many exponential points, unless:
> * ±ξ₀ spans a ray ρ of the fan, and deleting the rays ℝ_{≥0}ξ₀ and ℝ_{≥0}(−ξ₀) from the graph Γ
>   whose vertices are the rays and whose edges are the maximal cones disconnects it; and
> * (Iso_σ) fails at ξ₀ for every maximal cone σ that contains neither ξ₀ nor −ξ₀. (For a cone
>   containing ±ξ₀ it always fails.)

*Proof.* Write the rows of L(ξ₀) as ℓ₁, ℓ₂. A non-trivial real relation
a Re ℓ₁ + b Im ℓ₁ + c Re ℓ₂ + d Im ℓ₂ = 0 means that (a − ib)ℓ₁ + (c − id)ℓ₂, which is non-zero,
is purely imaginary, so i times it is a real vector of the row space. So R(ξ₀) = 0 iff the four
real vectors Re ℓ_k, Im ℓ_k are independent, and then ker L(ξ₀) ∩ ℝ⁵ is a line, which is ℝξ₀ by
Euler's relation L(ξ₀)ξ₀ = 0.
* If some σ has L(ξ₀)V_σ invertible, Lemma E₂ (Theorem E₂(a)) gives the points.
* Otherwise, by Lemma EI some ray lies in ker L(ξ₀) ∩ ℝ⁵ = ℝξ₀, so ±ξ₀ spans a ray. Delete the
  rays in ker L(ξ₀), which are among ℝ_{≥0}(±ξ₀). By Lemma EI, L maps the rays of each component
  of what is left into one complex line, different components into different lines, and not all
  into one line. So Γ minus those rays is disconnected.
* For σ containing ±ξ₀, ξ₀ + span_ℂσ = span_ℂσ ⊇ ℂξ₀ ⊆ C, so (Iso_σ) fails. If (Iso_σ) holds at
  some other σ, Lemma E₂ᶠ(i) gives the points. ∎

* So for n = 5 a real point with R = 0 is bad only on the finitely many rays that disconnect Γ.
  For instance, let W be a generic affine plane in ℂ⁵ intersected with (ℂ^×)⁵. Trop(W) is the
  Bergman fan of U_{3,6}, with the fine fan: rays e_i (0 ≤ i ≤ 5, e₀ := −(e₁ + … + e₅)) and
  e_i + e_j, and maximal cones cone(e_i, e_i + e_j). The negative of a ray is never a ray, and
  deleting one vertex leaves Γ connected (each e_i + e_j keeps its other neighbour e_j, and the
  e_j stay joined through the e_j + e_k). So every real point of C with R = 0 at which C is smooth
  gives exponential points.
* For n ≥ 6, ker L(ξ₀) ∩ ℝⁿ has dimension n − 4 ≥ 2, and the condition becomes: a ray of Γ lies
  in this kernel, with the same disconnection, and (Iso_σ) fails at the other cones.

## 6. Real components and rational planes for every n (Corollaries RTₙ, RPₙ)

**Real points.** For a component C′ along which C is generically reduced, let Ω(C′) be the set of
real points of C′ at which C is smooth and which lie on no other component. If C′_ℝ is Zariski
dense in C′, then Ω(C′) is a non-empty real-analytic manifold of dimension n − 2, and every
non-empty open subset U of Ω(C′) is Zariski dense in C′.
* Ω(C′) = C′_ℝ ∖ Z for the proper Zariski-closed set Z where rank L < 2 or another component
  meets C′. C′ is the union of the Zariski closures of Ω(C′) and of Z ∩ C′, and is irreducible, so
  the first is C′. At ξ ∈ Ω(C′) the real points of C′ form a manifold of dimension n − 2, as C′ is
  smooth there and defined by real equations up to GL₂(ℂ) (the real implicit function theorem).
* A polynomial vanishing on an open subset of a connected component Ω₀ of Ω(C′) vanishes on Ω₀
  (real-analytic identity theorem). The Zariski closure of Ω₀ has complex dimension ≥ n − 2, as
  the real points of a complex variety of dimension d form a set of real dimension ≤ d; so it is
  C′.
* For n ≥ 5, R(ξ) = (Re T_ξC′)^⊥ = (T_ξC′ ∩ ℝⁿ)^⊥ has dimension 2 at ξ ∈ Ω(C′) (real type), as for
  n = 4. s(ξ) := dim_ℚ(row space of L(ξ) ∩ ℚⁿ) ∈ {0, 1, 2}.

> **Corollary RTₙ (real components off rational hyperplanes) [P, Gal].** Let n ≥ 4, X a complete
> intersection and W free and schön, with X × W free and rotund. Let C′ be a component of C
> along which C is generically reduced, with C′_ℝ Zariski dense in C′, and lying in no rational
> hyperplane. Then X × W has infinitely many exponential points, unless (E) fails on all of C′.
> In that case there is a rational R ∈ 𝓡_min(W) with C′ + R_ℂ = C′, 2 ≤ r ≤ n − 3, and W fibred
> by curves in T_R-cosets as in Lemma D2: C′ is cylindrical.

*Proof.*
1. **s = 0 off a meagre set.** For q ∈ ℚⁿ ∖ 0 let U_q := {ξ ∈ Ω(C′) : q ∈ row space of L(ξ)}, a
   closed algebraic condition (rank(L(ξ); q) ≤ 2). Suppose U_q has interior. Then the condition
   holds on C′, by Zariski density, so q ⊥ T_ξC′ at every smooth point. Hence d(q·ζ) = 0 along
   the smooth locus of C′, which is connected (C′ irreducible), so q·ζ is constant on C′; as C′
   is a cone, q·ζ = 0 on C′, and C′ lies in the rational hyperplane q^⊥ ⊗ ℂ, a contradiction. So
   each U_q is closed and nowhere dense, and by Baire s(ξ) = 0 off the meagre set ⋃_q U_q.
2. **(E) failing.** The set where (E) fails is closed and algebraic in ξ: det(L(ξ)·dlog T_pW) = 0
   for all p. If it has interior in Ω(C′), it is all of C′ (Zariski density), and Lemma D2 gives
   a rational R, which may be taken in 𝓡_min(W) (Lemma D2 takes R minimal), with C′ + R_ℂ = C′ and
   W fibred by curves in T_R-cosets. If r = 1, W is T_R-invariant (Lemma FPₙ(a)) and Lemma CYL,
   with Theorem PCZ or Lemma AH, gives the points. r = n − 2 would make C′ = R_ℂ, which lies in a
   rational hyperplane; r ≤ n − 2 always (Lemma D2). So 2 ≤ r ≤ n − 3.
3. **Otherwise** (E) holds on a dense open subset of Ω(C′), and by step 1 there is ξ₀ in it with
   s(ξ₀) = 0. There C is smooth and reduced (ξ₀ ∈ Ω(C′)), so (CI) holds, and (F) holds since no
   rational vector lies in the row space. Corollary GG (`BOUNDARY_EAC.md` §6.2), which needs only
   (E), (F) and Gallinaro's theorem, gives the points. This is step 3, case s = 0, of Corollary
   RT, where n = 4 is not used. ∎

* For n = 4 the residue is empty: r ≤ n − 3 = 1. That is step 2 of Corollary RT. For n ≥ 5 it is
  the cylinder case of §§3–4, now possibly at a component in no rational hyperplane.

> **Corollary RPₙ (rational (n − 2)-planes with (E)) [P].** Let n ≥ 4, X a free complete
> intersection and W free and schön, with X × W free and rotund. Let C′ = Π_ℂ be a component of C
> along which C is generically reduced, with Π ⊆ ℝⁿ a rational (n − 2)-plane, and let q₁, q₂ be a
> basis of Π^⊥ ∩ ℤⁿ. Suppose (E) holds at Π: χ := (s^{q₁}, s^{q₂}) is dominant on W. Then X × W has
> infinitely many exponential points. No Gallinaro theorem is used.

*Proof.* If the coincidence value w*(ξ) = (e^{−c₁(ξ)}, e^{−c₂(ξ)}) is constant on Π, this is
Corollary KD₅ (`GLOBAL_N4.md` §4), with density. So let it move. We follow the proof of Corollary
RP₂ and mark the changes.
1. **The data.** c₁, c₂ are rational functions on Π_ℂ, homogeneous of degree 0. Let Π° be the set
   of real points of Π off their poles, a dense open subset of Π.
2. **Good values** (step 2 of RP₂, unchanged). The values that χ omits or over which its fibre
   is positive-dimensional lie in an algebraic curve E ⊆ (ℂ^×)². At any other value the point
   coincidences are isolated and have positive local degree, and Corollary GG applies (s = 2: no
   equation is left, Proposition BR(c), so no Gallinaro theorem).
3. **w* Zariski dense** (step 3 of RP₂, for every n). Suppose c₁, c₂ are ℚ-linearly independent
   modulo constants. Expand at a point of Π°. Ax's theorem gives
   tr.deg_ℂ ℂ(c₁, c₂, e^{c₁}, e^{c₂}) ≥ 2 + rank(∂c), and tr.deg_ℂ ℂ(c₁, c₂) = rank(∂c) (Jacobian
   criterion). So e^{c₁}, e^{c₂} are algebraically independent over ℂ. Let g = 0 define E. Then
   g(e^{−c₁}, e^{−c₂}) is holomorphic on a connected open subset of Π_ℂ containing Π° and not
   identically zero, so it does not vanish identically on any open subset of the totally real
   Π° (identity theorem). Hence w*(ξ) ∉ E on a dense open subset of Π°, and step 2 applies.
4. **w* in a coset.** Otherwise, as in RP₂, m₁c₁ + m₂c₂ is constant for a primitive m ∈ ℤ²;
   q′ := m₁q₁ + m₂q₂, a complement q″, χ′ := s^{q′}, χ″ := s^{q″}; the value of χ′ is a constant
   κ, that of χ″ is e^{−c″(ξ)} with c″ not constant.
   * *(i)* If some component F of χ′^{−1}(κ) ∩ W has χ″|_F non-constant, χ(F) is E_κ minus a
     finite set, and the values on E_κ over which the fibre of χ is positive-dimensional are
     finitely many (their fibres are components of χ′^{−1}(κ) ∩ W on which χ″ is constant). So
     only finitely many values on E_κ are bad. A non-constant rational c″ takes each value on
     a nowhere dense subset of Π°, so step 2 applies at a generic ξ ∈ Π°.
   * *(ii)* Otherwise every component of χ′^{−1}(κ) ∩ W lies in a coset of T_Π, w*(ξ) is omitted
     for generic ξ, and, as in RP₂ (Lemma P of `PRODUCTS_SURFACE.md` §4b, which holds for every n),
     some boundary curve D of the resolved compactification has χ′ ≡ κ on D, χ″|_D non-constant,
     and v_D ∈ Π, so q″·v_D = 0. The chart is that of Theorem LS₂(α) with L₂′ := q″ and the
     discrete group G = q″·(q′^⊥ ∩ ℤⁿ) = ℤ (q′, q″ is a basis of a saturated lattice), and the
     Kronecker condition is χ″(γ₀) = e^{−c″(ξ₀)}. For ξ₀ off a nowhere dense subset of Π° it has a
     root γ₀ ∈ D° with dχ″(γ₀) ≠ 0 and κ̃(γ₀) ≠ 0, since χ″(D) is cofinite in ℂ^×. Theorem LS₂(α)
     and Theorem LS₂⁺ and Proposition UD (§§4, 4a there) do not use n = 4.
   * *(ν⁺), the change.* RP₂ obtains (ν⁺) from Lemma NC(a), (b), which needs n = 4. Here use Lemma
     NC(c) instead. Its proof needs: Π real type (yes), a chart family depending holomorphically
     on ξ (the root γ₀(ξ) of χ″(γ) = e^{−c″(ξ)} does, near a root with dχ″ ≠ 0), and a constant
     c₀ in the coincidence row. NC(c) takes c₀ constant because w* is omitted for every ξ; here
     the coincidence row is the q′-row, with c₀ = log κ − 2πij₀, constant because c′ is. With
     these, step 3 of NC(c) shows: if (ν⁺) failed at every ξ of a non-empty open subset of Π°,
     then X ⊆ {q′·y = c₀}, against freeness of X. The failure set is a countable union, over the
     offsets δ, of closed sets, so by Baire (ν⁺) holds at some ξ₀ in the dense open set of the
     previous bullet, and Theorem LS₂⁺ gives the points. ∎

* So for every n ≥ 4, a rational (n − 2)-plane component along which C is generically reduced
  and at which (E) holds gives exponential points, for free X. What is left at rational planes
  is the failure of (E): Lemma D2 with R ⊆ Π, a cylindrical component (§§3–4).
* Density is as for RP₂: Corollary KD₅ gives it for a constant w*, step 3 as in the remark after
  Proposition KD₂ of `GLOBAL_N4.md`; case 4(ii) has no density statement.
* **Real components in one rational hyperplane** (s = 1 at generic real points, not a plane) are
  not settled here for n ≥ 5. The s = 1 rows of Corollary RT (Remark GG₁, Proposition LSᵢ,
  Theorems GC, LS₂, LS₂c) do not use n = 4, but the non-constancy of h_D in case (α) does (Lemma
  HD(c)). By Lemma HD(d), which holds for every n, the data are constant on an open set of real
  points only if C′ + V = C′ for a rational V ≠ 0 of dimension ≤ n − 3, with v_ρ ∈ V in case (α).
  Such a V need not be a fibration subspace of W.

## 7. Theorem Nₙ and the precise residue

Kinds of components, for n ≥ 5 (C′ a component of C, C generically reduced along it):
* *real*: C′_ℝ is Zariski dense in C′; then s(ξ) takes one value s(C′) ∈ {0, 1, 2} off a meagre
  subset of Ω(C′): 0 if C′ lies in no rational hyperplane, 2 if C′ is a rational plane, 1
  otherwise (step 1 of Corollary RTₙ; C′ in two independent rational hyperplanes is the rational
  plane they cut out, and s = 2 on an open set makes C′ a rational plane, by the remark after
  Corollary KD₅);
* *cylindrical*: as in §3, C′ + R_ℂ = C′ for a fibration subspace R of W, which may be taken in
  𝓡_min(W) (Theorem SR(a)); write r for dim R(C′). Then (E) fails on C′ (§3). For real C′ this is
  what Lemma D2 gives when (E) fails on an open set of real points;
* *non-real*: C′_ℝ is not Zariski dense in C′.

> **Theorem Nₙ (products with a surface, n ≥ 5, generically reduced cone) [P, Gal].** Let n ≥ 5,
> X ⊆ ℂⁿ an irreducible complete intersection of dimension n − 2 whose cone C is generically
> reduced, and W ⊆ (ℂ^×)ⁿ a schön surface, with X × W free and rotund. Suppose X × W has only
> finitely many exponential points. Then:
> * **(A)** W is invariant under no one-dimensional subtorus.
> * **(B)** Every real component C′ is of one of two kinds:
>   * (B1) cylindrical, with 2 ≤ r ≤ n − 2 (r = n − 2 exactly when C′ = R_ℂ is a rational plane);
>   * (B2) s(C′) = 1, C′ is not a plane, (E) holds on a dense open subset of Ω(C′), and the s = 1
>     data are constant on a non-empty open subset of Ω(C′) (h_F constant at an attained value,
>     or h_D constant on the coincidence curve of Theorem GC at an omitted one). Then
>     C′ + V = C′ for a rational V ≠ 0 with dim V ≤ n − 3 (Lemma HD(d)).
> * **(C)** Every non-real component C′ has: every contact degenerate (item 1 (N) of
>   `ASSEMBLY_E2.md` §3), and at every real point ξ of C′ at which C is smooth one of
>   * R(ξ) = 0 and (Iso_σ) fails for every maximal cone σ of a unimodular tropical fan; for n = 5
>     this needs ±ξ to span a ray whose deletion disconnects the ray graph Γ (Corollary E₂ᶠ₅);
>   * R(ξ) = ℝr and (Iso_σ) fails at every maximal cone σ on which r changes sign (vacuous if
>     there is none);
>   * dim R(ξ) = 2, and the real-type rows (items 2–4 of `ASSEMBLY_E2.md` §3) fail at ξ;
>
>   and at the real points where C is singular the iterated tangent cones are degenerate (item 5
>   (T)).
> * **(D)** Two cylindrical components with different R meet in dimension ≤ n − 4. If every
>   component is cylindrical, then one R serves all of them, 2 ≤ r ≤ n − 3, C = π⁻¹(D) with D a
>   complete intersection cone in ℂ^{n−r}, and (E) fails on C. Moreover:
>   * in case A (π(X) dense) with r = 2: at every puncture P of W′, no open cone of regular
>     directions with a homogeneous leading coefficient contains v_P (so v_P ∈ Σ_X), or A(v_P) = c·a
>     with a ∈ ℝ² and b(κ) ∈ ℝa for every κ ∈ ℝ^{n−2} (for real data: rank DA(v_P) ≤ 1);
>   * in case B (π(X) a hypersurface): condition (B2) of Proposition D2_B fails;
>   * in either case, Theorem RO₂ does not apply.

*Proof.* Suppose X × W has finitely many exponential points.
1. **(A)** is Lemma CYL (with Theorem PCZ or Lemma AH).
2. **(B).** Let C′ be real. If (E) fails on a non-empty open subset of Ω(C′), Lemma D2 gives R
   with C′ + R_ℂ = C′; r = 1 is excluded by (A) and Lemma FPₙ(a); so C′ is cylindrical, and
   r ≤ n − 2 with equality iff C′ = R_ℂ. Otherwise (E) holds on a dense open subset of Ω(C′).
   * s(C′) = 0: Corollary RTₙ gives points.
   * s(C′) = 2: C′ is a rational (n − 2)-plane, and Corollary RPₙ gives points (X is free, as
     X × W is).
   * s(C′) = 1: at a generic point of Ω(C′) the s = 1 rows of step 3 of Corollary RT apply. That
     step uses n = 4 only through Lemma HD(c) (non-constancy of h_D) and through the conclusion
     "C′ would be a plane" for constant data; Remark GG₁, Proposition LSᵢ, Theorems GC, LS₂,
     LS₂c, LS₂⁺, Propositions UD, UD_c and Lemma NC(c) do not use it. So the rows give points
     unless the data are constant on an open set, and then Lemma HD(d), and the same argument for
     h_F in step 3 of Corollary RT, give C′ + V = C′ with V = (R_F)^⊥ ⊗ ℂ or (R_D)^⊥ ⊗ ℂ, rational
     and non-zero. dim V = n − 2 would make C′ = V a rational plane, where s = 2.
3. **(C)** is the residue of `ASSEMBLY_E2.md` §3 at a non-real component, narrowed at smooth
   real points by Lemma E₂ᶠ (cases (i), (ii)), with Corollary E₂ᶠ₅ for n = 5.
4. **(D)** is Theorem SR, with (A) for r ≥ 2; in case A with r = 2, Lemma REG (π(C) = D has
   codimension 2), Proposition D2_A and Lemma FT; in case B, Proposition D2_B; and Theorem RO₂. ∎

> **Corollary Nₙ^ℝ (all components real, off rational hyperplanes or rational planes)
> [P, Gal].** In the setting of Theorem Nₙ, suppose every component of C is real, and either lies
> in no rational hyperplane or is a rational (n − 2)-plane. Then X × W has infinitely many
> exponential points, unless the configuration of Theorem Nₙ(D) occurs: one R ∈ 𝓡_min(W) with
> 2 ≤ r ≤ n − 3, C = π⁻¹(D), (E) failing on C, and the conditions listed in (D).

*Proof.* Under the hypothesis no component has s(C′) = 1, so by Theorem Nₙ(B) every component is
cylindrical, and Theorem Nₙ(D) applies. ∎

**The residue ℛₙ, stated as current state.** For n ≥ 5, X a complete intersection with
generically reduced cone, W schön, X × W free and rotund, a product without infinitely many
exponential points must have every component of C in the following list, with the global
constraint (D).
1. *Non-real components* with every contact degenerate and every smooth real point bad in the
   sense of Theorem Nₙ(C). The n = 4 tools (Theorems H, HR) have no analogue (§1); Lemma E₂ᶠ
   narrows the real points. Whether a non-real component always has a non-degenerate contact is
   open for n ≥ 5.
2. *Real components in one rational hyperplane* with constant s = 1 data: cylinders C′ + V = C′
   along a rational V, 1 ≤ dim V ≤ n − 3, not necessarily a fibration subspace of W.
3. *Cylindrical components* (D2 with r ≥ 2). If all components are cylindrical they share one R
   (Theorem SR), and the configuration is bad only if: in case A with r = 2, every puncture of W′
   is irregular for X or has degenerate tie data (Lemma FT); in case A with r ≥ 3, the fibre
   condition is r − 1 equations in the one quotient variable and the r − 2 fibre coordinates of
   X, for which no chart is written; in case B, (B2) fails. Such configurations exist for every
   n ≥ 5 with all the charts of `ASSEMBLY_E2.md` §1 blind (Example SR₅), and Proposition D2_A
   finds the points of that example.

* **What would finish n ≥ 5 for this class** (X a complete intersection, C generically reduced, W
  schön): (i) a non-degenerate contact or a good real point at non-real components (item 1);
  (ii) the s = 1 cylinders of item 2; (iii) the D2_A chart for r ≥ 3 and for the degenerate
  punctures (v_P ∈ Σ_X, or rank DA(v_P) ≤ 1), where the tie is decided by the linear terms
  m_λKλ̃ or later Puiseux terms; (iv) mixed configurations, where cylindrical components with
  different R, or with components of items 1–2, make up C. Theorem SR excludes only the
  configurations in which all components are cylindrical with different R.
* **Where rotundity is used.** In Lemma D2(c) (case A or B), in Proposition D2_B, and through
  freeness of X in Corollaries RPₙ, KD₅ and Theorem SR(d). Lemma FPₙ and Theorem SR use only that
  W is free. Rotundity of X × W does not exclude the configurations of Theorem Nₙ(D): Example SR₅
  is rotund.

## 8. Numerics [N]

All scripts are in this folder, use mpmath at 40–60 digits, and their outputs are the `.out` files
of the same name, produced by running them.

**8.1 `num/fpn_check.py` (Example M05, Lemma FPₙ).** At five random points of W = M_{0,5} it checks:
for each of the five subspaces R_i, that the image of T_pW in ℂⁿ/R_ℂ has rank 1 (relation residual ≤
1.2·10⁻⁴¹); that dlog of the tangents along a fibre spans R_i (rank 3, residual ≤ 8·10⁻⁴²); for all
ten pairs, dim(R_i + R_j) = 5 and dim(R_i ∩ R_j) = 1, with the lines ℓ_{R_i}(p) pairwise distinct
(smallest ratio of singular values 0.133); that dlog T_pW over four points spans ℂ⁵ (free) and that
no vector lies in all of them (smallest singular value 0.257: W is invariant under no
one-dimensional subtorus). All pass.

**8.2 `num/d2a_check.py` (Example SR₅, Proposition D2_A, Lemma FT).**
* Part 0: the nine lines of D = π(C) (all real, rational), none in {y₃ = 0}; rank 5 of (y₁, y₂, y₃,
  F₁, F₂) modulo constants (X free); dlog T_pW of rank 5 over four points (W free) and no common
  vector (smallest singular value 0.348); det(L(ξ)·dlog T_sW) = 0 exactly at points of all three
  kinds of components ((E) fails); no quadratic part (c ≡ 0, so Theorem RO₂ has nothing to solve
  with).
* Part 1: e = 3, α = A(v_P) = (4, −6), DA(v_P) = (4, 0, −16; 0, 11, 7) of rank 2, and at φ* = 5π/6,
  7π/6 (where cos 3φ* = 0) b(e₃) = ∓(87.06, −38.09), with det(α, b(e₃)) = ∓370 ≠ 0: Lemma FT(b)
  holds for κ = e₃.
* Part 2: on the sheets k = (0, 0, k₃), k₃ ∈ {1, −1, 2}, near |L| = ρ ∈ {50, 200, 800}, it computes
  the predicted ties (the breakpoints s₁ of the upper envelope of the lines ℓ_λ, step 4 of Lemma FT)
  and then the zeros of the full fibre equation G(L) = ue^{z₅} − ue^{z₄} − 1, u = e^L, y′ = v_PL +
  log h′(u) + 2πik, z = −F(y′), by Newton from the roots of the two-term tie equations. Every one of
  the 7 tie values tried for each predicted tie gives a zero; e^y ∈ W to relative accuracy ≤ 2·10⁻⁵¹
  and y ∈ X exactly (z = −F(y′)); |z|/|y′| ≥ 8·10³; Re L ≤ −34; the third term is smaller than the
  tied two by a factor ≤ 10^{−4·10⁴}. The observed ρ(arg L − φ*) converges to the predicted s₁ as ρ
  grows, for instance for k₃ = 1 at φ* = 5π/6: −7.427, −7.291, −7.264 → s₁ = −7.255 (tie of −ue^{z₄}
  with −1) and −2.493, −2.209, −2.139 → s₁ = −2.116 (tie of ue^{z₅} with −1); at φ* = 7π/6: −4.054,
  −4.140, −4.164 → −4.172 (tie of the two u-terms). For k₃ = −1 the two angles exchange roles
  (complex conjugation), and for k₃ = 2 the s₁ double, as b(κ) is linear in κ.
* Part 3: the sheet k = 0, where b(κ) = 0 and Lemma FT does not apply. Zeros still exist, with arg L
  → ±5π/6 and all three ties occurring: there the tie is decided by the linear terms m_λL of the
  fibre equation, which Proposition D2_A does not use (§7, item 3).

**8.3 `num/e2f_check.py` (Lemma E₂ᶠ).** n = 5, F₁ = y₅(y₁ + iy₃) + y₂², F₂ = y₅(y₂ + iy₄) + y₁², ξ₀
= e₅, σ = cone(e₁, e₃). C is irreducible and reduced (a graph over y₅ ≠ 0, plus a plane of dimension
2), and non-real.
* Part 1: R(ξ₀) = 0 (the four real rows have singular values 1, 1, 1, 1); det L(ξ₀)V = 0, so Theorem
  E₂ does not apply at σ; the slice C ∩ (ξ₀ + span σ) is {a + ib = 0, a² = 0}, with Gröbner basis {a
  + ib, b²}: an isolated point of multiplicity 2, so (Iso_σ) holds.
* Part 2: contacts ζ ∈ C with Re ζ = −ε(e₁ + 2e₃) ∈ −relint σ and Im ζ₅ = 2π, for ε = 0.1, 0.01,
  0.001, at distance ≍ 3ε from 2πiξ₀, as step 4 of the proof predicts. det L(ζ)V ≈ ε(−12.6 + 25.1i)
  ≠ 0: each is a simple root, as step 2 predicts (finite fibres near 2πiξ₀).
* Part 3: W the generic affine plane {s = (a, 1 + a + 2b, b, 2 − a + b, 3 + 2a − b)} (six lines in
  general position, so Trop(W) is the Bergman fan of U_{3,6} and cone(e₁, e₃) carries the regular
  end s = (u₁, 1 + u₁ + 2u₂, u₂, 2 − u₁ + u₂, 3 + 2u₁ − u₂)), X = {F₁ = 1, F₂ = 2}. From the contact
  with ε = 0.1, Newton on the E_m family y = Vw + log h(e^w) + 2πik, k the nearest integer vector to
  Kθ, finds exponential points for K = 10³, …, 10⁷ with |F(y) − x| ≤ 10⁻²⁷, e^y ∈ W to 10⁻³³,
  bounded offset K|y/K − ζ₀| ∈ [16, 42], and Re w/K → (−0.1, −0.2) = Re ζ₀ in V-coordinates. Here
  another cone, cone(e₁, e₂), has L(ξ₀)V invertible, so this illustrates the mechanism of Lemma E₂ᶠ
  rather than a case where it is needed.
