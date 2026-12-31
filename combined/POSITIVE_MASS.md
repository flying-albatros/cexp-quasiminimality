# When does a component of the cone carry leading mass? The structure theorem for n ≤ 5

**State.** Setting: W ⊆ (ℂ^×)ⁿ a free irreducible surface, Z ⊆ ℂⁿ an irreducible complex cone of
dimension n − 2 (a component of the cone at infinity of X), and μ_F(Z) the mass on Z of the
tropical current of F := Trop(W), Kazarnovskii's leading count (`GLOBAL_N4.md` §1.1). All proofs
are written out here and not checked by an outside expert.
* §1. Lemma RDE: (E) fails at a complex point of Z iff it fails on every maximal cone, and if it
  fails on Z, then Z is cylindrical along a fibration subspace of W. No real points are needed.
* §2. The mass μ_F(Z): it is weakly continuous in Z, does not charge small sets, and is locally
  conserved when F is translated.
* §3. Lemmas SMP and SG: if the mass vanishes near a contact on a ray ρ, then Z contains, near
  that contact, a hypersurface of the translate of span star(ρ). This is a strong minimum
  principle on the leaves of the tropical current.
* §4. Proposition NRP: a non-real Z with (E) whose real points all lie in its real lineality space
  has μ_F(Z) ≠ 0. With the continuity of the mass, so has every Z with a smooth real point at
  which (E) holds (Corollary SRP), for every n.
* §5. Propositions HB, PF, FF: μ_F(Z) ≠ 0 when the image of Z along a fibration subspace R is a
  hypersurface, or is dense with dim R = 2, or when R_ℂ is a component of a tangent cone of Z at a
  real point, dim R = n − 2.
* §6. **Theorem PM.** For n ≤ 5: μ_F(Z) = 0 ⟺ (E) fails on Z ⟺ Z is cylindrical along a
  fibration subspace of W. For n ≥ 6 one configuration is left (Question EX).
* §7. Consequences. Theorem NMP: for n = 5 and X free, non-real components with (E) give
  exponential points, so the kind-1 components of Theorem Nₙ (`GLOBAL_N5.md`) are cylindrical.
  Question MP of `GLOBAL_N4.md` has answer yes for n = 4 and no for n = 5 (Example SR₅), and for
  n = 5 the leading count of C vanishes exactly in the one-direction cylinder configurations.
* §8. Numerics: `num/pmass_check.py`.

**Notation.** ℂⁿ = ℝⁿ ⊗ ℂ. For a real subspace U ⊆ ℝⁿ, U_ℂ := U ⊗ ℂ. A closed algebraic
cone Z is *real* if its real points are Zariski dense in it. Lin(Z) is the largest real subspace
V ⊆ ℝⁿ with Z + V_ℂ = Z. At a smooth point ζ of Z, L(ζ) is a 2 × n matrix with kernel T_ζZ; (E)
holds at ζ if L(ζ)∘dlog has rank 2 at the generic point of W, and (E) *holds on Z* if it holds at
the generic point of Z. Fibration subspaces, 𝓡_min(W) and Lemma FPₙ are as in `GLOBAL_N5.md` §2.
Z is *cylindrical* if Z + R_ℂ = Z for a fibration subspace R of W, which may be taken in
𝓡_min(W).

**The boundary complex.** Let W̃ → W̄ be a smooth projective surface with an open part W̃° → W a
resolution of singularities, W̃ ∖ W̃° = ⋃_{i∈I} D_i with simple normal crossings and the s_j
rational functions on W̃ without zeros and poles on W̃°. Put v_i := (ord_{D_i} s_j)_j ∈ ℤⁿ. K is the
graph with vertex set I and an edge ij whenever D_i ∩ D_j ≠ ∅, i ≠ j, and w_ij := D_i·D_j, also for
i = j. Since div(s^m)·D_i = 0 for every m ∈ ℤⁿ,
  (Bal) Σ_{j ∈ I} w_ij v_j = 0, that is, Σ_{j ≠ i} w_ij v_j = −w_ii v_i.
F = Trop(W) is the union of the cones σ_ij := cone(v_i, v_j) over the edges. An edge is
*degenerate* if v_i, v_j are dependent. If W is schön, K can be taken to be a unimodular fan
structure on F.

## 1. Residues decide (E)

> **Lemma RDE (residues decide (E)) [P].** Let L be a complex 2 × n matrix of rank 2.
> * (a) L∘dlog has rank ≤ 1 at every smooth point of W if and only if det(Lv_i, Lv_j) = 0 for
>   every edge ij of K.
> * (b) If (E) fails on Z, then Z is cylindrical: there is R ∈ 𝓡_min(W) with Z + R_ℂ = Z.

*Proof.*
1. **(a), the form.** Let M := L₁ ∧ L₂, a complex alternating form on ℚⁿ ⊗ ℂ, and
   Ω := L₁(dlog s) ∧ L₂(dlog s) = Σ_{a<b} M_ab dlog s_a ∧ dlog s_b, a 2-form on W̃ with logarithmic
   poles. L∘dlog has rank ≤ 1 on W iff Ω = 0. The residue of Ω at a point of D_i ∩ D_j is
   ±M(v_i, v_j) = ±det(Lv_i, Lv_j), so Ω = 0 implies the vanishing.
2. **(a), reduction to rational M.** Choose a ℚ-basis (γ_l) of the ℚ-span of the entries of M,
   M = Σγ_l M^{(l)} with M^{(l)} rational. As v_i, v_j are integral, M(v_i, v_j) = 0 gives
   M^{(l)}(v_i, v_j) = 0 for every l. So suppose M is rational.
3. **(a), no residues.** The residue of Ω along D_i is, up to sign, the 1-form c(dlog s)|_{D_i} with
   c := M(v_i, ·) ∈ ℚⁿ. Since c(v_i) = 0, a multiple Nc gives a function s^{Nc} that restricts to a
   rational function on D_i, of order Nc(v_j)·w_ij = 0 at the points of D_i ∩ D_j, and without zeros
   and poles elsewhere. So it is constant on D_i, and the residue vanishes. Hence Ω is a
   holomorphic 2-form on W̃.
4. **(a), Ω = 0.** The class of dlog s_a ∧ dlog s_b in H²(W̃°, ℂ) is (2πi)² times an integral
   class, so the class of Ω on W̃° is real, and Ω − Ω̄ is exact on W̃°. The kernel of
   H²(W̃) → H²(W̃°) is spanned by the classes of the D_i, of type (1, 1), while Ω − Ω̄ has type
   (2, 0) + (0, 2). So [Ω] = 0 in H²(W̃), ∫Ω ∧ Ω̄ = 0 and Ω = 0.
5. **(b), at one point.** Let (E) fail at the smooth point ζ. Put ω_k := L_k(ζ)(dlog s), closed
   1-forms on W. For a row ℓ ≠ 0 the form ℓ(dlog s) is not 0 on W: the spaces dlog T_pW span ℂⁿ,
   as W is free. So ω₂ ≠ 0, and ω₁ = fω₂ with f a rational function on W, not a constant.
   0 = dω₁ = df ∧ ω₂, so ω₂ and ω₁ vanish on the fibres of f. Let c be a component of a generic
   fibre, and R(c) ⊆ ℝⁿ the span of the vectors of orders v_P(c) of s at its punctures. If m ∈ ℤⁿ
   kills R(c), s^m is constant on c, so c lies in a coset of T_{R(c)}; and L(ζ)v_P(c) = 0, as the
   residue at P of L(ζ)(dlog s)|_c = 0. So R(c) ≠ 0 is rational and R(c)_ℂ ⊆ ker L(ζ) = T_ζZ.
   There are countably many rational subspaces, so one R_ζ is R(c) for a set of fibres that is
   Zariski dense in W. Then the image of W in (ℂ^×)ⁿ/T_{R_ζ} is a curve (it is not a point, as W
   is free): R_ζ is a fibration subspace.
6. **(b), on Z.** (E) fails at every smooth point of Z (a closed condition). For a rational R the
   set {ζ ∈ Z_reg : R_ℂ ⊆ T_ζZ} is analytic, and countably many of them, with R a fibration
   subspace, cover the connected manifold Z_reg. By Baire one of them has interior, so it is
   Z_reg. Then Z + R_ℂ = Z. Replace R by a minimal fibration subspace contained in it. ∎

* For real points (b) is Lemma D2 of `PRODUCTS_SURFACE.md`; here Z may have no real points.
* Conversely, if Z is cylindrical along R, (E) fails on Z: L(ζ) factors through ℂⁿ/R_ℂ, and the
  image of W there is a curve.

## 2. The mass

**Balanced complexes.** For §§2–5 we need F modulo a real, possibly irrational, subspace, and its
stars. Let E be a real vector space of dimension m with a Lebesgue measure dθ.
* *Dimension 2.* Let v̄_i ∈ E be the images of the v_i under a linear map ℝⁿ → E. For an edge ij
  with v̄_i, v̄_j independent put
    T_ij := ∫ [iθ + {av̄_i + bv̄_j : Re a, Re b ≥ 0}] dm_ij(θ), θ ∈ E/span(v̄_i, v̄_j),
  a current of bidimension (2, 2) on E_ℂ, where dm_ij is normalised by dθ = dm_ij(θ) ds_a ds_b in
  θ + s_av̄_i + s_bv̄_j. Put T_ij := 0 if they are dependent, and T := Σ_{i<j} w_ijT_ij.
* *Dimension 1.* Let u_j ∈ E ∖ 0 and w_j > 0 be finitely many, with Σw_ju_j = 0, and
    T := Σ_j w_j ∫ [iθ + {τu_j : Re τ ≥ 0}] dm_j(θ), θ ∈ E/ℝu_j, dθ = dm_j(θ) ds.

In both cases T is a positive current, invariant under translations by iE and closed. In
dimension 2 the boundary terms on {Re b = 0} along v̄_i evaluate a 3-form on
(iΣ_{j≠i}w_ijv̄_j, v̄_i, iv̄_i), and Σ_{j≠i}w_ijv̄_j is a multiple of v̄_i by (Bal). In dimension 1
the boundary terms evaluate a 1-form on iΣw_ju_j = 0. The support of T is Re⁻¹(F̄), with F̄ the
union of the non-degenerate cones, respectively of the rays. For E = ℝⁿ, T =: T_F is the tropical
current of Trop(W). T is *spanning* if F̄ spans E.

**Definition.** Let T be as above, of dimension q ∈ {1, 2}, and Z a positive analytic cycle of
dimension m − q in an open set Ω ⊆ E_ℂ. Then T ∧ [Z] is the measure μ_T(Z) on Ω given by
  ∫χ dμ_T(Z)·∫g dθ = c_m ∫ χ(y)g(Im x) (T(x) ⊗ [Z](y)) ∧ ⋀_{l=1}^m dd^c max(Re x_l, Re y_l)
for χ ∈ C_c(Ω), g ∈ C_c(E) (coordinates of E). For T_F and Z ⊆ ℂⁿ we write μ_F(Z).

> **Lemma KZM (the mass) [P].** With the right constant c_m:
> * (a) μ_T(Z) is a well-defined positive measure, additive in T and Z, and it is the limit of the
>   smooth intersections (T ∗ ρ_ε) ∧ [Z] for mollifiers ρ_ε on E. It is weakly continuous: if
>   T_l → T and Z_l → Z weakly, then μ_{T_l}(Z_l) → μ_T(Z).
> * (b) For A ∈ GL(E), μ_{A_*T}(A_*Z) = A_*μ_T(Z). If Z is a cone and T comes from a fan as above,
>   μ_T(Z)(λB) = λ^{m−q}μ_T(Z)(B) for λ > 0.
> * (c) μ_T(Z)(B(y, r)) ≤ Cr^{m−q}, locally uniformly. So μ_T(Z) charges no set of zero
>   (m − q)-dimensional Hausdorff measure. It charges no nowhere dense analytic subset of Z.
> * (d) Let σ be a maximal cone of F̄ and P_σ: E_ℂ → E_ℂ/span_ℂσ. If P_σ|_Z has an isolated point ζ
>   in its fibre and Re ζ ∈ relint σ, then ζ ∈ supp μ_T(Z). Conversely, if μ_T(Z) charges
>   Re⁻¹(relint σ) for a cone σ, there is such a point ζ at which Z is smooth and P_σ|_Z is étale,
>   outside any given nowhere dense analytic subset.
> * (e) (*Conservation.*) For a ∈ E let T^a be the translate of T by a. If B is open and relatively
>   compact in Ω, and ∂B ∩ Z ∩ Re⁻¹(F̄ + ta) = ∅ for t ∈ [0, 1], then μ_{T^a}(Z)(B) = μ_T(Z)(B).
> * (f) (*Quotients.*) Let V ⊆ ℝⁿ be a real subspace, q: ℝⁿ → E := ℝⁿ/V, T the 2-dimensional
>   current on E_ℂ of the images q(v_i), and Z = q⁻¹(Z₀) with Z₀ ⊆ E_ℂ an algebraic cycle of
>   codimension 2. Then μ_F(Z) ≠ 0 if and only if μ_T(Z₀) ≠ 0.

*Proof.*
1. **(a).** T ⊗ [Z] is a closed positive current of bidimension (m, m) on E_ℂ × Ω, and the
   functions max(Re x_l, Re y_l) are continuous and plurisubharmonic. So the product is a well
   defined positive measure, and it is continuous along weakly convergent closed positive currents
   [lit: Bedford–Taylor; Demailly, *Complex analytic and differential geometry*, III.3]. Since
   max(Re x, Re y) = Re y + max(Re(x − y), 0) and dd^c max(Re w, 0) = c∫[w = is]ds, the product of
   the dd^c's is c∫[x = y + iθ]dθ. For T smooth and invariant under iE this turns the right-hand
   side into ∫χ T ∧ [Z]·∫g dθ. The general case follows by T ∗ ρ_ε → T.
2. **(b)** is clear from (a); real dilations map T to a positive multiple of itself, with factor
   λ^{−(m−q)} from dθ, and preserve [Z].
3. **(c), growth.** The mass of T in a ball of radius r is O(r^{(m−q)+2q}), that of [Z] is
   O(r^{2(m−q)}), and the potentials oscillate by O(r). The Chern–Levine–Nirenberg inequality
   gives O(r^{−2m}·r^m·r^{m+q}·r^{2(m−q)}) = O(r^{2m−q}) for the measure on B_r × B_r, which is
   μ_T(Z)(B_r) times c·r^m.
4. **(c), analytic sets.** Let g be holomorphic, not 0 on any component of Z, u := log|g(y)|.
   u is integrable for the trace measure of T ⊗ [Z]. The same inequality with an L¹ weight,
   ∫_K |u| dd^cv ∧ S ≤ C‖v‖_∞ ∫_{K′}|u| dtr(S) for S closed and positive (integrate by parts, as in
   Demailly, III.3.11), applied m times, shows that u is integrable for the measure. So {g = 0}
   carries no mass.
5. **(d).** Over relint σ, T is a positive multiple of P_σ^*Θ, where Θ is Lebesgue measure on the
   imaginary part of E_ℂ/span_ℂσ ≅ ℂ^{m−q}, and Θ = c⋀dd^c max(Re p_l, 0). So μ_T(Z) is there a
   multiple of ⋀dd^c max(Re p_l∘P_σ, 0) on Z: where P_σ|_Z is étale it is the pull-back of Θ, and
   by (c) the locus where it is not étale carries no mass if P_σ|_Z is generically étale; if P_σ|_Z
   is nowhere étale, the mass is 0 on Z_reg by the regularisation in (a), hence 0. If ζ is isolated
   in its fibre, P_σ|_Z is open and finite near ζ, so every neighbourhood of ζ contains étale
   points ζ′ with P_σ(ζ′) imaginary, for a set of values of positive measure; then
   Re ζ′ ∈ span σ is near Re ζ, hence in relint σ.
6. **(e).** By the homotopy formula T^a − T = dG with G := ∫₀¹ (τ_{ta})_*(ι_aT) dt, supported in
   ⋃_t Re⁻¹(F̄ + ta). Take χ ∈ C_c^∞(B) equal to 1 on a neighbourhood of the compact set
   B̄ ∩ Z ∩ ⋃_t Re⁻¹(F̄ + ta). With T ∗ ρ_ε for T and small ε,
   ∫χ (T^a − T) ∗ ρ_ε ∧ [Z] = ∓∫dχ ∧ (G ∗ ρ_ε) ∧ [Z] = 0. Let ε → 0.
7. **(f).** For almost every a ∈ ℝⁿ, Z₀ ∩ Re⁻¹(ray + q(a)) has dimension ≤ m − 3 for each of the
   finitely many rays (count dimensions of {(ζ, a) : Re ζ − q(a) ∈ ray}), so by (c), (d) the
   measure of the translate T^{q(a)} on Z₀ is carried by the étale contacts over the relint
   (σ̄_ij + q(a)); likewise for T_F^a and Z. Edges that are degenerate mod V give no étale contact
   on Z = Z + V_ℂ. Over a non-degenerate one, split ℝⁿ = E ⊕ V. A contact ζ₀ ∈ Z₀,
   ζ₀ = iθ + q(a) + z₁v̄_i + z₂v̄_j, lifts exactly to the points of Z over ζ₀ whose V-part has real
   part a_V + (Re z₁)v_{i,V} + (Re z₂)v_{j,V}, with any imaginary part. So for B ⊆ E_ℂ and B_V ⊆ V
   bounded, μ_{T_F^a}(Z)({q(y) ∈ B, Im y_V ∈ B_V}) = c·vol(B_V)·μ_{T^{q(a)}}(Z₀)(B), the points y in
   question staying in a bounded set. Let a → 0 and use (a). ∎

**Tangent cones.** For ξ ∈ ℝⁿ ∩ Z put TC_ξZ for the tangent cone, a positive cycle of dimension
n − 2. As Z is a cone, iξ ∈ Z, TC_{iξ}Z = TC_ξZ, and it is invariant under ℂξ. Since
t^{−1}(Z − iξ) → TC_ξZ as cycles for t → 0⁺ and T_F is invariant under translations by iℝⁿ and,
up to a factor, under dilations, (a) and (b) give
  (TC) μ_F(TC_ξZ) ≠ 0 ⟹ μ_F(Z) ≠ 0, with mass in every neighbourhood of iξ.

## 3. Without mass, contacts spread

> **Lemma SMP (strong minimum principle) [P].** Let T be a 1-dimensional current as in §2, on a
> real vector space U, with rays u_j and weights w_j, and p₁ = iθ₁, θ₁ ∈ U. Let Λ ≥ 0 be a
> continuous function near p₁ on Re⁻¹(⋃ℝ_{≥0}u_j) with dd^c(ΛT) = 0 there. If Λ(p₁) = 0, there is
> r > 0, depending only on the size of the neighbourhood, with Λ(p₁ + τu_j) = 0 for all j and all
> |τ| < r, Re τ ≥ 0.

*Proof.*
1. **Leaves.** For δ > 0 let Λ_δ(p) := ∫Λ(p + iθ)ρ_δ(θ)dθ, ρ_δ a mollifier on U. T is invariant
   under iU, so dd^c(Λ_δT) = 0. Put f_{j,θ}(τ) := Λ_δ(iθ + τu_j) for Re τ ≥ 0. Testing over the open
   ray, f_{j,θ} is harmonic in Re τ > 0, for almost every θ and by continuity for every θ. It is
   smooth in Im τ on Re τ = 0, hence C¹ up to that line. By Green's formula, for a test function φ,
     0 = ⟨dd^c(Λ_δT), φ⟩ = c∫_U [φ(iθ)Σ_jw_j∂_tf_{j,θ}(0) − Λ_δ(iθ)Σ_jw_j dφ_{iθ}(u_j)] dθ,
   t := Re τ. The second sum is 0 as Σw_ju_j = 0. So
     (K) Σ_j w_j ∂_tf_{j,θ}(0) = 0 for every θ.
2. **The normal derivative.** For f harmonic in H_r := {|τ| < r, Re τ > 0}, continuous on the
   closure and C² along the diameter near 0,
     ∂_tf(0) = p.v.∫_{∂H_r}(f(τ) − f(0))N(τ)|dτ|, N(is) = (1/π)(s^{−2} − r^{−2}), and
     N(re^{iφ}) = 2cos φ/(πr²).
   N is positive, and even on the diameter.
3. **Near the minimum.** Let φ_δ(θ) := Λ_δ(iθ), φ(θ) := Λ(iθ), ν > 0. On a ball |θ − θ₁| ≤ R let
   φ_δ + ν|θ − θ₁|² have its minimum at θ_δ. As φ_δ → φ uniformly, φ ≥ 0 = φ(θ₁), θ_δ → θ₁ and
   φ_δ(θ_δ) → 0. For |s| ≤ r, with r max|u_j| ≤ R/2,
     φ_δ(θ_δ + su_j) − φ_δ(θ_δ) ≥ −ν(2s⟨u_j, θ_δ − θ₁⟩ + s²|u_j|²).
   Insert this for |s| < η in (K) at θ_δ, with step 2: the odd term drops out, and
     0 ≥ −Cνη + Σ_jw_j{∫_{η<|s|<r}(φ_δ(θ_δ + su_j) − φ_δ(θ_δ))N ds + ∫_{arc}(f_{j,θ_δ} −
     φ_δ(θ_δ))N}.
   Let δ → 0, then ν → 0, then η → 0: Σ_jw_j∫_{∂H_r}Λ(p₁ + τu_j)N(τ)|dτ| ≤ 0. As Λ ≥ 0 and
   N > 0, Λ(p₁ + τu_j) = 0 on ∂H_r, hence on H_r, where it is harmonic. ∎

> **Lemma SG (star growth) [P].** Let T be a 1-dimensional current as in §2 on a real vector space
> U, S := span_ℝ{u_j}, and Y ⊆ U_ℂ an analytic hypersurface near p₁ = iθ₁ ∈ Y. If μ_T(Y) = 0 near
> p₁, then Y ⊇ p₁ + S_ℂ near p₁. In particular, if T is spanning, every hypersurface Y with a
> point in iU has μ_T(Y) ≠ 0 near that point.

*Proof.* Let h = 0 be a reduced equation of Y near p₁, and u ∈ U with h(p₁ + su) ≢ 0. For p near p₁
let a₁(p), …, a_d(p) be the small roots s of h(p + su) = 0, with multiplicity; all are 0 at p₁.
1. Λ_±(p) := Σ_l max(±Re a_l(p), 0) are continuous and ≥ 0. As dd^c max(Re w, 0) = c∫[w = is]ds,
   dd^cΛ_± = c∫_ℝ [Y − isu] ds near p₁. T is invariant under iU, so T ∧ [Y − isu] is the translate
   of T ∧ [Y] = 0, and dd^c(Λ_±T) = T ∧ dd^cΛ_± = 0.
2. Let 𝒪 be the set of θ near θ₁ at which all a_l(iθ) = 0. For θ ∈ 𝒪, Lemma SMP for Λ_+ and Λ_−
   shows that all a_l are imaginary on the half-discs iθ + τu_j, |τ| < r. The elementary symmetric
   functions of the −ia_l are holomorphic in τ and real there, so they are constant, equal to
   their value 0 at τ = 0. So θ + su_j ∈ 𝒪 for |s| < r. With r uniform near θ₁, finitely many such
   steps show that 𝒪 contains a neighbourhood of θ₁ in θ₁ + S.
3. So h = 0 on p₁ + iS near p₁, and by the identity theorem on p₁ + S_ℂ near p₁. ∎

**Along a ray.** Let E = ℝⁿ/V, with v̄_i the images of the v_i, Z₀ ⊆ E_ℂ an analytic cycle of
dimension m − 2 near ζ₁, Re ζ₁ = xv̄_i with v̄_i ≠ 0, x > 0, and suppose that ζ₁ + ℂv̄_i ⊄ Z₀ near
ζ₁. Let π_i: E_ℂ → E_ℂ/ℂv̄_i. Near ζ₁, π_i|_{Z₀} is finite onto a hypersurface Y near
p₁ = π_i(ζ₁) ∈ i(E/ℝv̄_i). The terms w_ijT_ij of T, j ≠ i, add up near Re⁻¹(ℝ_{>0}v̄_i) to
the pull-back under π_i of the 1-dimensional current T_{(i)} with rays v̄_j mod v̄_i and weights
w_ij (those j with v̄_j ∉ ℝv̄_i), which is balanced by (Bal). T_{(i)} and the rest of T are closed
and positive there. So with A_i := span{v̄_i, v̄_j : w_ij > 0}, Lemma SG gives
  (SG_i) if μ_T(Z₀) = 0 near ζ₁, then Y ⊇ p₁ + (A_i/ℝv̄_i)_ℂ near p₁.

> **Lemma TR (traversing a cone) [P].** Let Z₀ ⊆ E_ℂ be a closed algebraic cone with
> Z₀ ∩ iE = {0}, v̄₁, v̄₂ ∈ E independent and σ := cone(v̄₁, v̄₂). Let ζ ∈ Z₀, Re ζ ∈ relint σ, and
> let G be an irreducible component of positive dimension of Z₀ ∩ (ζ + span_ℂσ) through ζ. Then G
> is a curve, and it contains points ζ′, ζ″ with Re ζ′ ∈ ℝ_{>0}v̄₁, Re ζ″ ∈ ℝ_{>0}v̄₂.

*Proof.* Write points of ζ + span_ℂσ as iθ + z₁v̄₁ + z₂v̄₂, with θ fixed and real parts Re z₁v̄₁ +
Re z₂v̄₂. Limits of ζ_l/λ_l, with ζ_l ∈ Z₀ and λ_l ∈ ℂ, |λ_l| → ∞, lie in Z₀. So Z₀ contains no
non-zero real vector as such a limit; hence G is not the whole plane, and not a line in direction
v̄₁ or v̄₂. In particular z₁ and z₂ are not constant on G. By symmetry it suffices to find ζ″.
1. Let Ĝ → G be the normalisation, an affine curve, and 𝒢 ⊆ Ĝ a component of
   {Re z₁ > 0, Re z₂ > 0} whose image contains ζ. Suppose that no point of the closure of 𝒢 in Ĝ
   has Re z₁ = 0 < Re z₂. Then Re z₂ = 0 on ∂𝒢.
2. If z₂ had no pole at the finitely many points at infinity of Ĝ in the closure of 𝒢, the
   function Re z₂ would be bounded and harmonic on 𝒢, with boundary values 0 off finitely many
   points; so Re z₂ ≤ 0, a contradiction. So there is a point P at infinity, a coordinate t at P
   with z₂ = t^{−b}, b ≥ 1, and 𝒢 has points with t → 0.
3. Near P the set {Re z₂ > 0} is a union of sectors of opening π/b. If 𝒢 meets a sector 𝒮, then
   𝒢 ⊇ 𝒮, since ∂𝒢 has no point with Re z₂ > 0. So Re z₁ > 0 on 𝒮. Let z₁ = c₁t^{−a}(1 + o(1)),
   c₁ ≠ 0. If a > b, Re z₁ changes sign on 𝒮. If a = b, z₁ = c₁z₂(1 + o(1)), with Re z₁ > 0 where
   Re z₂ > 0, so c₁ > 0. So z₁/z₂ → c ∈ ℝ_{≥0} at P, and dividing by z₂ → ∞ gives the real vector
   cv̄₁ + v̄₂ ∈ Z₀, against Z₀ ∩ iE = {0}. ∎

## 4. Components whose real points lie in the lineality space

> **Lemma HI (one two-dimensional piece) [P].** Let V ⊆ ℝⁿ be a real subspace, E := ℝⁿ/V, and
> suppose some edge of K is non-degenerate mod V. Delete from K the vertices i with v_i ∈ V. Then
> exactly one connected component Δ of the rest has an edge that is non-degenerate mod V, and
> the images v̄_i, i ∈ Δ, span E.

*Proof.* Let q be the quadratic form Q ↦ (Σc_iD_i)² on ℝ^I, and Δ₁, Δ₂, … the components of the
graph that is left. For m ∈ V^⊥ ⊆ (ℝⁿ)^* put D(m) := Σ_i m(v_i)D_i, a real combination of principal
divisors, so D(m)·D_i = 0 for all i. The coefficient of D_i is 0 if v_i ∈ V, so
D(m) = Σ_aD_a(m) with D_a(m) supported on Δ_a.
1. For i ∈ Δ_a, D_b(m)·D_i = 0 for b ≠ a, as the components are not joined by edges. So
   D_a(m)·D_i = D(m)·D_i = 0: D_a(m) lies in the radical of q|_{ℝ^{Δ_a}}.
2. *Existence.* An edge that is non-degenerate mod V joins two vertices outside V, so it lies in
   some Δ_a.
3. *A positive vector.* Suppose Δ_a has an edge ij non-degenerate mod V. Then m ↦ D_a(m) has rank
   ≥ 2 on V^⊥, so q|_{ℝ^{Δ_a}} has a radical of dimension ≥ 2. Its matrix has off-diagonal
   entries ≥ 0 and is irreducible (Δ_a is connected), so its largest eigenvalue is simple
   (Perron–Frobenius). It is therefore not 0, nor negative, and there is P_a ∈ ℝ^{Δ_a} with
   P_a² > 0.
4. *Uniqueness.* If Δ_a ≠ Δ_b both had such an edge, P_a and P_b would be orthogonal of positive
   square, against the Hodge index theorem on W̃.
5. *Span.* Let Δ = Δ₁ be the component of 2, and m ∈ V^⊥ with m(v_i) = 0 for i ∈ Δ. For b ≠ 1,
   N := D_b(m) is orthogonal to P₁ and N² = 0, so N is numerically trivial (Hodge index). Write
   N = N₊ − N₋ with effective real divisors without common components. N₊ ≡ N₋, so
   N₊² = N₊·N₋ ≥ 0, and N₊·P₁ = 0, so N₊ ≡ 0; an effective divisor that is numerically trivial is
   0. Likewise N₋ = 0. So m(v_i) = 0 for all i ∈ I. The v_i span ℝⁿ, since an integral m that
   kills all of them makes s^m constant on W, against freeness. So m = 0. ∎

> **Proposition NRP (no real points off the lineality space) [P].** Let W be a free surface, Z an
> irreducible cone of dimension n − 2 with Z ∩ ℝⁿ ⊆ V := Lin(Z) and Z ≠ V_ℂ, and suppose (E) holds
> on Z. Then μ_F(Z) ≠ 0.

*Proof.* Put E := ℝⁿ/V, m := dim E. Z = Z₀ + V_ℂ with Z₀ ⊆ E_ℂ an irreducible cone of dimension
m − 2 ≥ 1 (Z ≠ V_ℂ), and Z₀ ∩ E = {0}, so Z₀ ∩ iE = {0}. Let T be the 2-dimensional current on E_ℂ
of the images v̄_i, as in §2.
1. **Contacts exist.** Suppose μ_F(Z) = 0. By Lemma KZM(f), μ_T(Z₀) = 0. Suppose also that
   Z₀ ∩ Re⁻¹(F̄) = {0}. Then for small a ∈ E no point of Z₀ ∩ Re⁻¹(F̄ + ta), t ∈ [0, 1], has
   1 ≤ |ζ| ≤ 2 (compactness), so μ_{T^a}(Z₀) has no mass in the unit ball by Lemma KZM(e), and none
   on Z₀ by scaling. By scaling again this holds for all a ∈ E. Let ij be an edge that is
   non-degenerate mod V, and suppose P_{σ̄_ij}|_{Z₀} were étale at some ζ. With
   a := Re ζ − v̄_i − v̄_j, ζ would be an isolated contact in relint(σ̄_ij + a), against Lemma
   KZM(d). So P_{σ̄_ij}|_{Z₀} is nowhere étale, that is, det(L(ζ)v_i, L(ζ)v_j) = 0 on Z (L(ζ) kills
   V); for degenerate edges this holds anyway. By Lemma RDE(a), (E) fails on Z, a contradiction. So
   there is ζ₁ ∈ Z₀ with 0 ≠ Re ζ₁ ∈ F̄. (That there is a non-degenerate edge follows in the same
   way from Lemma RDE(a).)
2. **The set-up.** Let Δ be the component of Lemma HI. All non-degenerate cones have their rays in
   Δ. For i ∈ Δ let A_i := span{v̄_i, v̄_j : ij an edge}. For a subspace A ⊇ A_i of E let ℋ(A, i) be
   the statement: *there are ζ ∈ Z₀ with Re ζ ∈ ℝ_{>0}v̄_i and an irreducible algebraic subset
   Q ∋ ζ of Z₀ ∩ (ζ + A_ℂ) with dim Q = dim A − 1.* Note that for i ∈ Δ no line ζ + ℂv̄_i lies
   in Z₀, since then v̄_i ∈ Z₀ would be a non-zero real point.
3. **Start: ℋ(A_i, i) for some i ∈ Δ.** ζ₁ lies in a cone σ̄_ij, i, j ∈ Δ. If Re ζ₁ ∈ relint σ̄_ij,
   ζ₁ is not isolated in Z₀ ∩ (ζ₁ + span_ℂσ̄_ij) by Lemma KZM(d), and Lemma TR gives a contact on
   ℝ_{>0}v̄_i. So we may suppose Re ζ₁ ∈ ℝ_{>0}v̄_i. By (SG_i), π_i(Z₀) ⊇ p₁ + (A_i/ℝv̄_i)_ℂ near
   p₁. The preimage in Z₀ near ζ₁ lies in ζ₁ + (A_i)_ℂ and is finite over it, so one of its
   components has dimension dim A_i − 1; it contains a contact with real part in ℝ_{>0}v̄_i near Re
   ζ₁, over a suitable imaginary point. Its Zariski closure lies in an irreducible component Q of
   Z₀ ∩ (ζ₁ + (A_i)_ℂ), and Q ≠ ζ₁ + (A_i)_ℂ, as the latter contains lines in direction v̄_i.
4. **Step: ℋ(A, i) and an edge ij, j ∈ Δ, give ℋ(A + A_j, j).** Let ζ, Q be as in 2.
   * *A contact on ℝ_{>0}v̄_j in Q (or −Q).* If v̄_j = cv̄_i with c > 0, it is ζ. If c < 0, replace
     Q and ζ by −Q and −ζ; Z₀ = −Z₀. If ij is non-degenerate, σ̄_ij ⊆ A, and Q is a hypersurface of
     ζ + A_ℂ, so Q ∩ (ζ + span_ℂσ̄_ij) has an irreducible component G of positive dimension through
     ζ. In coordinates z₁v̄_i + z₂v̄_j, z₂ is not constant on G, as G is not a line in direction
     v̄_i. So Re z₂ > 0 at some points of G near ζ, where Re z₁ > 0, and Lemma TR gives ζ′ ∈ G ⊆ Q
     with Re ζ′ ∈ ℝ_{>0}v̄_j.
   * *Growth.* Let p′ := π_j(ζ′) and A̅ := A/ℝv̄_j. π_j|_Q is finite near ζ′, as Q contains no line
     in direction v̄_j, and dim Q = dim A̅, so π_j(Q) ⊇ p′ + A̅_ℂ near p′. Let Y be the image under
     π_j of Z₀ near ζ′. For θ ∈ A̅ small, p′ + iθ ∈ Y lies under a contact near ζ′ with real part in
     ℝ_{>0}v̄_j, so by (SG_j) Y contains a neighbourhood of p′ + iθ in p′ + iθ + S_ℂ,
     S := A_j/ℝv̄_j. The size of this neighbourhood may depend on θ, but by Baire it is bounded
     below on a set of θ that is dense in some open O ⊆ A̅, hence on O. So Y contains an open
     subset of the totally real space p′ + i(A̅ + S), and therefore an open subset of
     p′ + (A̅ + S)_ℂ near some p″ = p′ + iθ₀.
   * As in 3, the preimage of the latter in Z₀ has a component of dimension
     dim(A̅ + S) = dim(A + A_j) − 1 that contains a contact with real part in ℝ_{>0}v̄_j, and its
     closure lies in an irreducible Q′ as required.
5. **End.** Δ is connected. Walking through all its vertices, repeating if needed, gives ℋ(A, i)
   with A ⊇ Σ_{j∈Δ}ℝv̄_j = E (Lemma HI). Then dim Z₀ ≥ dim Q = m − 1 > m − 2, a contradiction. ∎

> **Corollary SRP (a smooth real point with (E)) [P].** For every n: if Z has a smooth real point ξ
> at which (E) holds, then μ_F(Z) ≠ 0.

*Proof.* TC_ξZ = T_ξZ =: T is a complex linear space of dimension n − 2 on which (E) holds, and
its real points form Lin(T). If T is not real, Proposition NRP gives μ_F(T) ≠ 0. If T = V_ℂ with V
real, E = ℝⁿ/V has dimension 2, the current T of §2 on E_ℂ is a closed current of bidimension
(2, 2), so it is a constant multiple of [E_ℂ], and the constant is not 0, as some edge is
non-degenerate mod V by Lemma RDE(a). So μ_F(T) ≠ 0 by Lemma KZM(f). Now use (TC). ∎

* For linear Z this is Gallinaro's Lemma 7.9 (rotund ⟹ non-empty stable intersection), for
  dim W = 2, with a proof that does not go through mixed pseudo-volumes.
* For n = 4 it contains Theorem HR of `GLOBAL_N4.md` without linking numbers: see §7.

## 5. Fibration subspaces and tangent cones

Let R ∈ 𝓡_min(W), r := dim R, π: ℂⁿ → ℂⁿ/R_ℂ, and write ℝⁿ = N ⊕ R for a real complement N,
y = (y′, z). After blowing up W̃, the map W → B_R extends to a morphism f: W̃ → B̄ onto a smooth
projective curve. A divisor D_i is *vertical* over p ∈ B̄ if f(D_i) = p, and then
v_i = (m_iu_p, z_i), with m_i > 0 its multiplicity in f*(p) and u_p ∈ N the vector of orders at
p of the coordinates of (ℂ^×)ⁿ/T_R; it is *horizontal* if it dominates B̄, and then v_i ∈ R. Put
  F′ := Σ_p ℝ_{≥0}u_p (over the p with u_p ≠ 0, weights 1), F_R := Σ_{i horizontal} e_i ℝ_{≥0}v_i,
  e_i := D_i·f*(p).
Both are balanced: Σ_pu_p = 0 on B̄, and Σe_iv_i = 0, as div(s^m)·f*(p) = 0. F′ spans N since W is
free, and F_R spans R: an integral form on R that kills all v_i gives a character that is constant
on the generic fibre of f, which lies in no coset of a proper subtorus of T_R (Lemma FPₙ(a)). Let
T_{F′} and T_{F_R} be the 1-dimensional currents of §2 on N_ℂ and R_ℂ.

> **Lemma PZ (the product limit) [P].** Let A_M(y′, z) := (y′, z/M). For M → ∞,
> M^{1−r}(A_M)_*T_F converges weakly to a positive multiple of T_{F′} ⊗ T_{F_R}. So if Z_l are
> cycles of dimension n − 2 with μ_F(Z_l) = 0 on open sets Ω_l, and M_l → ∞ are such that
> (A_{M_l})_*Z_l → Z_∞ on an open set contained in all A_{M_l}(Ω_l), then
> T_{F′} ⊗ T_{F_R} ∧ [Z_∞] = 0 there.

*Proof.* Write T_{(v,v′)} for the current T_ij of §2 with v̄_i = v, v̄_j = v′. From the
normalisation of dm_ij, T_{(cv, c′v′)} = cc′T_{(v,v′)} for c, c′ > 0, and for A ∈ GL(E),
A_*T_{(v,v′)} = |det A|^{−1}T_{(Av,Av′)}. So |det A_M|·(A_M)_*T_F = Σw_ijT_{(A_Mv_i, A_Mv_j)}.
* *i horizontal, j vertical over p, u_p ≠ 0.* The term is
  M^{−1}w_ijT_{(v_i, (m_ju_p, z_j/M))} = M^{−1}(w_ijm_jT_{(v_i,u_p)} + o(1)).
* *Both horizontal.* The term is M^{−2}w_ijT_{(v_i,v_j)}.
* *Both vertical* (then over the same p). If u_p ≠ 0, the cone A_Mσ_ij has angle O(1/M), so its
  area in a ball is O(1/M), and the normalised measure dm_ij is O(1/M) times a fixed one as
  |A_Mv_i ∧ A_Mv_j| = O(1/M). So the term is O(M^{−2}). If u_p = 0, both vectors lie in R, and it is
  O(M^{−2}).
* *i horizontal, j vertical with u_p = 0.* Both lie in R: O(M^{−2}).

As |det A_M| = M^{−r}, M^{1−r}(A_M)_*T_F → Σ_p Σ_{i hor.}(Σ_{j over p}w_ijm_j)T_{(v_i,u_p)} =
Σ_pΣ_ie_iT_{(v_i,u_p)}, which is T_{F′} ⊗ T_{F_R} up to a constant. The second statement follows by
Lemma KZM(a), (b). ∎

> **Proposition HB (the image is a hypersurface) [P].** Let Z be an irreducible cone of dimension
> n − 2 and R ∈ 𝓡_min(W). If the closure Y of π(Z) is a hypersurface of ℂⁿ/R_ℂ, then
> μ_F(Z) ≠ 0.

*Proof.* The generic fibre of Z → Y is a hypersurface {g(y′, ·) = 0} of R_ℂ, g ∈ ℂ[Y][z]. Let g_d be
the leading form of g in z, d ≥ 1, and Y° ⊆ Y the open set of smooth points y′ where g_d(y′, ·) ≠ 0
and g(y′, ·) is an equation of the fibre cycle. Over Y°, (A_M)_*Z → Z_∞ := {g_d(y′, z) = 0}. Suppose
μ_F(Z) = 0. A_M fixes y′, so by Lemma PZ T_{F′} ⊗ T_{F_R} ∧ [Z_∞] = 0 over Y°.
1. This measure is the integral of the fibre measures: for χ ∈ C_c(Y°), κ ∈ C_c(R_ℂ),
     ⟨T_{F′} ⊗ T_{F_R} ∧ [Z_∞], χκ⟩ = c∫_{Y°} χ(y′)M(y′) dμ_{T_{F′}}(Y)(y′),
     M(y′) := ∫κ dμ_{T_{F_R}}({g_d(y′, ·) = 0}).
   For T_{F_R} ∗ ρ_ε this is Fubini's theorem, with M_ε(y′) continuous. By Lemma KZM(a), jointly in
   the current and in y′, M_ε → M uniformly on compact sets, and M is continuous.
2. {g_d(y′, ·) = 0} is a cone, so it contains 0, and F_R spans R. By Lemma SG its mass is not 0,
   and by scaling it is not 0 near 0. So M > 0 if κ > 0 near 0.
3. Y is a cone and F′ spans N, so μ_{T_{F′}}(Y) ≠ 0 by Lemma SG, and by Lemma KZM(c) it charges Y°.
   So the integral is > 0 for suitable χ, a contradiction. ∎

> **Proposition FF (a tangent cone that contains R_ℂ, r = n − 2) [P].** Let Z be an irreducible
> cone of dimension n − 2, R ∈ 𝓡_min(W) with dim R = n − 2, Z ≠ R_ℂ, and ξ a real point of Z such
> that R_ℂ is a component of TC_ξZ, and every other component of TC_ξZ meets R_ℂ in dimension
> ≤ n − 4. Then μ_F(Z) ≠ 0.

*Proof.* Suppose μ_F(Z) = 0. ξ ∈ R, since TC_ξZ is invariant under ℂξ. Take the complement N of R
with N_ℂ ∩ TC_ξZ = {0}; so Z is finite over R_ℂ near iξ, via z.
1. **The sheets tangent to R.** Let B ⊆ R_ℂ be the union of the Z_i ∩ R_ℂ, Z_i the other components
   of TC_ξZ, a cone of dimension ≤ n − 4. Let 𝒦 ⊆ R_ℂ ∖ B be compact and ε → 0. Over iξ + ε𝒦 the
   sheets of Z near iξ have y′ = O(ε), and those with y′ = o(ε) are separated from the others, by
   distances ≥ cε. Let Y₁, …, Y_N be the former, as functions of z = iξ + εz″. For a linear form λ
   on N_ℂ the elementary symmetric functions e_l^λ(ε, z″) of the λ(Y_m) are holomorphic in (ε, z″),
   |ε| small and complex, z″ near 𝒦, with e_l^λ = o(ε^l), and e_l^λ(ε, cz″) = e_l^λ(cε, z″). Not all
   of them are identically 0, since otherwise Z ⊇ R_ℂ. Let β be the minimum of ord_ε(e_l^λ)/l; so
   1 < β < ∞. The limits ē_l^λ := lim ε^{−lβ}e_l^λ are holomorphic on R_ℂ ∖ B, homogeneous of degree
   lβ, and not all 0. B has codimension ≥ 2 in R_ℂ, so by Hartogs they are polynomials.
2. **The limit cycle.** So under (y′, z) ↦ (ε^{−β}y′, ε^{−1}(z − iξ)) these sheets converge over
   R_ℂ ∖ B to a cycle Z_∞ = {y′ = q_m(z), m = 1, …, N}, the q_m being algebraic functions with the
   symmetric functions ē_l^λ. They are bounded on compact subsets of R_ℂ, homogeneous of degree β,
   q_m(0) = 0, and not all are 0. As T_F is invariant under translations by iξ and dilations, the
   map is A_M followed by a dilation, M := ε^{−(β−1)} → ∞. By Lemma PZ,
   T_{F′} ⊗ T_{F_R} ∧ [Z_∞] = 0 over R_ℂ ∖ B.
3. **A harmonic function.** N has dimension 2, and F′ is a balanced fan of rays that spans it. So
   there is a convex piecewise linear φ′: N → ℝ with corner locus F′: T_{F′} = c·dd^c(φ′∘Re).
   Subtracting a linear function we may suppose φ′ ≥ ε₀|·|, ε₀ > 0 (0 becomes an interior point of
   the dual polygon). Put U(z) := Σ_mφ′(Re q_m(z)), continuous and plurisubharmonic on R_ℂ. The
   image of the measure of 2 under the finite projection to z is c·T_{F_R} ∧ dd^cU, so this is 0
   off B, and also on B, since T_{F_R} ∧ dd^cU charges no nowhere dense analytic subset of R_ℂ
   (Lemma KZM(c), whose proof applies). So dd^c(UT_{F_R}) = 0, U ≥ 0 and U(0) = 0.
4. **End.** By Lemma SMP, U = 0 on the leaves through 0 near 0, so U(isv_i) = 0 for the rays v_i of
   F_R and small real s. Apply the lemma again at these points. Finitely many steps give U = 0 on
   iR near 0, since the v_i span R, and on the leaves through these points. There Re q_m = 0 for
   all m. The symmetric functions of the −iλ(q_m), λ real, are holomorphic on the leaves and real
   there, so constant; so they are constant on iR near 0, and equal to their value 0 at 0. By the
   identity theorem all ē_l^λ = 0 for real λ, hence for all λ, a contradiction. ∎

**The case r = 2.** Let r = 2, k := n − 2 = dim N. The generic fibre of W → B_R is an irreducible
curve in T_R ≅ (ℂ^×)², given by f_p(s) = Σ_λc_λ(p)s^λ, c_λ ∈ ℂ(B̄), λ ∈ ℤ². Let P be the convex hull
of {λ : c_λ ≠ 0}, a polygon with interior since F_R spans R, and h_P(x) := max_{λ∈P}⟨λ, x⟩.

> **Lemma TP (F as a divisor) [P].** There is a continuous function φ on F′ × R, homogeneous of
> degree 1 and piecewise linear, with φ(0, x) = h_P(x), convex on each ℝ_{≥0}u_p × R, such that
> T_F = c·dd^c(φ∘Re · T_{F′ × R}), where T_{F′ × R} := T_{F′} ⊗ [R_ℂ].

*Proof.* On ℝ_{≥0}u_p × R (u_p ≠ 0) put φ₀(tu_p, x) := max_λ(−t·ord_p(c_λ) + ⟨λ, x⟩). For t > 0 the
slice of F over tu_p is the tropical curve of f_p over the valued field at p, which is the
corner locus of φ₀(tu_p, ·) with its weights (Kapranov's theorem [lit]); and φ₀(0, x) = h_P(x) for
every p. So T′ := dd^c(φ₀∘Re · T_{F′ × R}) and T_F agree, up to one constant c, over F′ ∖ 0. The
difference T_F − cT′ is closed, of bidimension (2, 2), and supported over {0} × R. Besides the
closures of their parts over F′ ∖ 0, T_F has there the cones of F in R, and T′ the terms
Σ_p∂_tφ₀(0⁺, x) (the others cancel as Σu_p = 0). So the difference is κ(x)T_R with
T_R := ∫[iθ + R_ℂ]dθ and κ piecewise constant, and being closed it has κ constant. Adding κ_pt to φ₀
on one ray changes T′ by a constant multiple of T_R, and makes κ = 0.
If several p have the same ray ℝ_{≥0}u, say u_p = m_pu, their terms in T′ are dd^c of
Σ_pm_pφ₀^{(p)} times the current of that ray. On such a ray take φ := Σm_pφ₀^{(p)}/Σm_p, which is
again convex, piecewise linear and equal to h_P at 0. ∎

> **Lemma LV (Liouville) [P].** Let T be a spanning 1-dimensional current as in §2 on ℝ^k, Ψ
> a continuous function on Re⁻¹(⋃ℝ_{≥0}u_j), homogeneous of degree 1 under positive dilations,
> with dd^c(ΨT) = 0. Suppose w(θ) := Ψ(iθ) is ≥ 0, and Hölder continuous on the unit sphere. Then
> w = 0.

*Proof.*
1. **Leaves.** f(τ) := Ψ(iθ + τu_j) is harmonic in Re τ > 0 (step 1 of Lemma SMP), continuous on
   the closure, |f| ≤ C(1 + |τ|), and f(is) = w(θ + su_j) ≥ 0. Comparing with the Poisson integrals
   over half-discs of radius ϱ → ∞, ∫w(θ + su_j)(1 + s²)^{−1}ds < ∞, and by Phragmén–Lindelöf f is
   the Poisson integral of w(θ + su_j) plus c_j·Re τ. The Poisson integral is o(t) at τ = t → ∞, and
   f(t)/t = Ψ(iθ/t + u_j) → Ψ(u_j). So c_j = Ψ(u_j) does not depend on θ.
2. **The equation.** Let w_δ be a mollification of w. By (K) and step 1,
     𝓛w_δ = −Σ_jw_jΨ(u_j) =: κ, 𝓛g(θ) := Σ_j(w_j/π) p.v.∫_ℝ(g(θ + su_j) − g(θ))s^{−2}ds.
   For a ∈ ℝ^k let g(θ) := w_δ(θ + a) − w_δ(θ). Then 𝓛g = 0, g is smooth, and
   |g(θ)| ≤ C(1 + |θ|)^{1−β}, where β > 0 is a Hölder exponent of w: use
   w(θ + a) = |θ|w(θ/|θ| + a/|θ|).
3. **Liouville.** 𝓛 generates the convolution semigroup of the laws p_t(y)dy of Σ_jw_jtC_ju_j, with
   independent standard Cauchy variables C_j; p_t(y) = t^{−k}p₁(y/t), and
   ∫(1 + |y|)^{1−β}(p₁ + |∇p₁|)dy < ∞, because k of the u_j form a basis. So g ∗ p_t = g for all
   t > 0, and |∇g(θ)| ≤ ∫|g(θ − y)||∇p_t(y)|dy ≤ C t^{−1}(1 + |θ| + t)^{1−β} → 0 as t → ∞. (This is
   a case of the Liouville theorem for stable operators of Ros-Oton and Serra, *Regularity theory
   for general stable operators*, J. Differential Equations 260 (2016), Theorem 2.1.) So g is
   constant for every a, and w_δ is affine. So w is affine. As w(0) = 0 and w ≥ 0, w = 0. ∎

> **Proposition PF (dense image, r = 2) [P].** Let Z be an irreducible cone of dimension n − 2 and
> R ∈ 𝓡_min(W) with dim R = 2, such that π(Z) is dense in ℂⁿ/R_ℂ. If μ_F(Z) = 0, then Z is real.

*Proof.* Z → N_ℂ = ℂ^k is generically finite, with sheets z = Z_j(y′), j ≤ N, homogeneous of degree
1. Let q ∈ ℂ[y′] be a reduced form such that Z is finite over {q ≠ 0} and at the generic point of
   each
component of {q = 0} some sheet is unbounded. Choose φ as in Lemma TP. Subtracting from φ a linear
form in x, whose pull-back to Z is pluriharmonic, we may suppose that 0 ∈ int P; so
h_P ≥ ε₀|·| on R with ε₀ > 0. (Then T_F = c·dd^c(φ∘Re·T_{F′×R}) still holds, as T_{F′×R} is closed.)
1. **A harmonic function on the base.** Let 𝒳′ := Re⁻¹(F′) and
     U(y′) := Σ_jφ(Re y′, Re Z_j(y′)), y′ ∈ 𝒳′, q(y′) ≠ 0,
   a continuous function. φ is the restriction of a difference of two convex piecewise linear
   functions on ℝⁿ, so T_F ∧ [Z] = c·dd^c(φ∘Re · (T_{F′×R} ∧ [Z])), by the continuity of these
   products as in Lemma KZM(a). This is 0. Push it forward to {q ≠ 0}: dd^c(U T_{F′}) = 0 there.
2. **There are no poles: q is constant.** Otherwise let Y_a := {q_a = 0} be a component of {q = 0}.
   F′ spans N, so μ_{T_{F′}}(Y_a) ≠ 0 by Lemma SG, and it charges no nowhere dense analytic subset
   of Y_a. So there is a point y₀ of its support that is a smooth point of {q = 0}, near which
   the sheets are holomorphic functions of (q_a^{1/e}, y′) with pole orders and leading
   coefficients locally constant in kind: with α > 0 the maximal pole order in q_a, the sheets of
   that order are Z_j = c_j(y′)q_a^{−α}(1 + o(1)), c_j(y₀) ∈ ℂ² ∖ 0, for the various branches of
   q_a^{−α}. Let ℓ := dq_a(y₀), and let F″ be the star of F′ at Re y₀: the line ℝu_p if
   Re y₀ ∈ ℝ_{>0}u_p, and F′ if Re y₀ = 0. We can choose y₀ so that ℓ(u) ≠ 0 for some direction u
   of F″: otherwise Y_a would be invariant under these directions near a set that is Zariski
   dense in Y_a, and the mass would be 0 there. If Re y₀ = 0 we can also suppose that ℓ is real up
   to a factor, absorbed in q_a: then the support contains a set of real dimension k − 1 in iN, so
   Y_a is real.
   * *Zoom.* y′ = y₀ + εy″, z = ε^{−α}z″. As φ is homogeneous and φ(0, ·) = h_P,
     ε^αU(y₀ + εy″) → g(ℓ(y″)), g(ω) := Σ_jh_P(Re(c_jω^{−α})), locally uniformly on {ℓ ≠ 0}, the sum
     over all branches; g is continuous and ≥ 0 on ℂ^×, homogeneous of degree −α, and not 0.
     The limit satisfies dd^c(g(ℓ)T_{F″}) = 0 on {ℓ ≠ 0}.
   * *g is harmonic on ℂ^×.* If F″ is a line, T_{F″} is an average of the lines iθ + ℂu_p, and ℓ
     maps them onto ℂ. Suppose F″ = F′, ℓ real. ω = iℓ(θ) + τℓ(u_p) on the leaves. If ℓ(u_p) > 0
     they cover {Re ω > 0}, if ℓ(u_p) < 0, {Re ω < 0}, and both signs occur, as Σℓ(u_p) = 0. So g is
     harmonic for Re ω ≠ 0. Mollify g in Im ω. Then (K) at points with ℓ(θ) ≠ 0 reads
     Σ_pℓ(u_p)∂_{Re ω}g(±0, ·) = 0, with + if ℓ(u_p) > 0 and − if < 0, that is
     b(∂_{Re ω}g(+0, ·) − ∂_{Re ω}g(−0, ·)) = 0, b := Σ_{ℓ(u_p)>0}ℓ(u_p) > 0. So the mollified g is
     C¹ across Re ω = 0, hence harmonic, and so is g.
   * Then g(e^x) is harmonic and ≥ 0 on ℂ, so constant (Liouville). A constant that is homogeneous
     of degree −α < 0 is 0, a contradiction.
3. **End.** So q is constant and Z is finite over ℂ^k: the coordinates of z on Z are integral over
   ℂ[y′]. U is continuous on 𝒳′, homogeneous of degree 1, and dd^c(UT_{F′}) = 0.
   w(θ) = U(iθ) = Σ_jh_P(Re Z_j(iθ)) ≥ 0 is Hölder continuous on compact sets, as roots of monic
   polynomials are Hölder functions of the coefficients. By Lemma LV, w = 0. So Re Z_j(iθ) = 0 for
   all j and θ ∈ N. So Z ∩ iℝⁿ maps onto iN, it is Zariski dense in Z, and Z = −iZ is real. ∎

## 6. The structure theorem

> **Theorem PM (positivity of the mass) [P].** Let W ⊆ (ℂ^×)ⁿ be a free irreducible surface and Z ⊆
> ℂⁿ an irreducible cone of dimension n − 2 ≥ 1.
> * (a) If Z is cylindrical, equivalently if (E) fails on Z, then μ_F(Z) = 0.
> * (b) If n ≤ 5, the converse holds: μ_F(Z) = 0 if and only if (E) fails on Z, if and only if
>   Z + R_ℂ = Z for some R ∈ 𝓡_min(W).
> * (c) For every n, if (E) holds on Z and μ_F(Z) = 0, then Z is not real, (E) fails at every
>   smooth real point of Z, and Z has real points outside Lin(Z). If moreover dim Lin(Z) is
>   maximal among such cones (n and W fixed), then for every real ξ ∈ Z ∖ Lin(Z) every component
>   Z′ of TC_ξZ is cylindrical along some R ∈ 𝓡_min(W) with 3 ≤ dim R ≤ n − 3, and π_R(Z) is
>   dense in ℂⁿ/R_ℂ for each of these R.

*Proof.*
1. **(a).** The equivalence is Lemma RDE(b) with its converse. If (E) fails on Z, no P_{σ_ij}|_Z is
   étale at any point (L(ζ) is singular on span σ_ij, Lemma RDE(a)), and the same holds for the
   translates of F. So μ_{T_F^a}(Z) charges no open cone, hence is 0 for almost every a (Lemma
   KZM(c), (d), as in step 7 of its proof), and a → 0 gives μ_F(Z) = 0.
2. **(c), first part.** Let (E) hold on Z and μ_F(Z) = 0. (E) fails at every smooth real point by
   Corollary SRP. (E) holds on a non-empty Zariski-open set, so the real points are not dense: Z is
   not real, in particular Z ≠ Lin(Z)_ℂ. By Proposition NRP, Z has a real point ξ ∉ V := Lin(Z).
3. **(c), tangent cones.** Let Z′ be a component of TC_ξZ. Z′ is invariant under V_ℂ and ℂξ, so
   dim Lin(Z′) > dim V, and μ_F(Z′) = 0 by (TC). By maximality (E) fails on Z′, so Z′ is cylindrical
   along some R ∈ 𝓡_min(W), and r := dim R ≤ n − 2. π_R(Z) has codimension ≤ 2, and Z is not
   cylindrical along R, so its codimension is 0 or 1. It is not 1 by Proposition HB. So π_R(Z) is
   dense, and r ≥ 2, as the fibres of Z → ℂⁿ/R_ℂ have dimension r − 2. r = 2 is excluded by
   Proposition PF, as Z is not real.
4. **(c), r = n − 2.** Then Z′ = R_ℂ. Let Z″ be another component of TC_ξZ. It is cylindrical along
   some R″ ∈ 𝓡_min(W), and R″ ≠ R since Z″ ≠ R_ℂ. By Lemma FPₙ(b), R + R″ = ℝⁿ. So
   Z″ = π_{R″}^{−1}(D″) with D″ of codimension 2, and R_ℂ → ℂⁿ/R″_ℂ is onto; so
   dim(Z″ ∩ R_ℂ) = r − 2 = n − 4. Proposition FF gives μ_F(Z) ≠ 0, a contradiction. So r ≤ n − 3.
5. **(b).** If n ≤ 5, there is no r with 3 ≤ r ≤ n − 3. So there is no cone Z with (E) and
   μ_F(Z) = 0, as one with dim Lin(Z) maximal would contradict (c). ∎

> **Question EX (exceptional cones for n ≥ 6) [C].** Are there, for some n ≥ 6, a free surface W
> and an irreducible cone Z of dimension n − 2 on which (E) holds, with μ_F(Z) = 0? By Theorem
> PM(c) one of maximal lineality is non-real, and each of its tangent cones at real points
> ξ ∉ Lin(Z) is a union of cylinders along subspaces R ∈ 𝓡_min(W), 3 ≤ dim R ≤ n − 3, with
> π_R(Z) dense.

* **Where the argument stops.** For 3 ≤ r ≤ n − 3 and π_R(Z) dense the fibres of Z → ℂⁿ/R_ℂ have
  codimension 2 in R_ℂ and dimension r − 2 ≥ 1, so F restricted to a fibre is not a divisor and
  there is no function φ as in Lemma TP; and the base has dimension ≥ 3, so a tangent cylinder
  need not contain a whole N_ℂ-neighbourhood, as R_ℂ does for r = n − 2. A purely local argument at
  ξ cannot suffice when no contact of Z near iξ exists, for instance when Z is close to a cylinder
  π⁻¹(D′) with Re D′ ∩ F′ = {0} near π(iξ).
* The first case is n = 6, r = 3: Z → ℂ³ with curves as fibres.

## 7. Consequences

### 7.1 From mass to exponential points

Here X = {Φ₁ = x₁, Φ₂ = x₂} ⊆ ℂⁿ is a complete intersection with cone C = Z(F₁, F₂), n ≥ 4, W is a
free schön surface with a unimodular fan structure on F, and Z = C′ is a component of C.

> **Lemma MC (mass on a non-real component gives a good contact) [P].** Let Z be non-real with
> μ_F(Z) ≠ 0, and A ⊆ Z a nowhere dense algebraic subset. Then one of the following holds.
> * (i) There are a maximal cone σ and ζ ∈ Z ∖ A with Re ζ ∈ relint σ, isolated in
>   Z ∩ (ζ + span_ℂσ).
> * (ii) There is a ray ρ = ℝ_{≥0}v_ρ such that the closure Y_ρ of π_ρ(Z), π_ρ: ℂⁿ → ℂⁿ/ℂv_ρ, is a
>   real hypersurface, not invariant under all v_{ρ′}, ρ′ a neighbour of ρ. Then there is a
>   non-empty open subset P of the manifold of real points of Y_ρ, such that every p ∈ P is
>   π_ρ(ζ)/i for some ζ ∈ Z ∖ A with Re ζ ∈ ℝ_{>0}v_ρ, at which Z is smooth and π_ρ|_Z is étale onto
>   Y_ρ, and such that the real conormal r(p) ∈ v_ρ^⊥ of Y_ρ satisfies r(p)·v_{ρ′} ≠ 0 for some
>   neighbour ρ′ of ρ.

*Proof.* If μ_F(Z) charges Re⁻¹(relint σ), Lemma KZM(d) gives (i). It does not charge Re⁻¹(0): by
Lemma KZM(c), Z ∩ iℝⁿ would have dimension ≥ n − 2, and Z would be real. So suppose it charges
Re⁻¹(ℝ_{>0}v_ρ), where T_F is the pull-back under π_ρ of the 1-dimensional current T_{(ρ)} of the
star of ρ.
* Z is not invariant under v_ρ: otherwise (T_F ∗ ρ_ε) ∧ [Z] is, near Re⁻¹(ℝ_{>0}v_ρ), the pull-back
  of a form of degree 2(n − 2) from a variety of dimension n − 3, so it is 0. So π_ρ|_Z is
  generically finite onto its image, Y_ρ is a hypersurface, and by Lemma KZM(c) the measure
  charges the set B of points ζ ∈ Z ∖ A with Re ζ ∈ ℝ_{>0}v_ρ at which Z is smooth and π_ρ|_Z is
  étale onto the smooth part of Y_ρ, and dim B ≥ n − 2. π_ρ maps B with finite fibres into
  i·(real points of Y_ρ). So Y_ρ is real, and π_ρ(B)/i has interior in the real points of Y_ρ.
* If r(p)·v_{ρ′} = 0 for all ρ′ and all p in an open set, Y_ρ is invariant under the rays of
  T_{(ρ)}, and T_{(ρ)} ∧ [Y_ρ] = 0 (no translate has an étale contact), a contradiction. So the
  condition on r(p) holds on a non-empty open set. ∎

> **Theorem LSₙ (the log-scale chart at a wall in a rational hyperplane) [P].** Let n ≥ 4, X free, W
> schön, and C′ a component of C along which C is generically reduced, C′ ⊆ q^⊥ ⊗ ℂ with
> q ∈ ℤⁿ primitive. Let ρ be a ray of F in q^⊥ with a neighbour outside q^⊥, C′ not invariant under
> v_ρ, and suppose that the points ζ ∈ C′ with Re ζ ∈ ℝ_{>0}v_ρ are Zariski dense in C′. Then X × W
> has infinitely many exponential points.

*Proof.*
1. **The wall data.** Put v₀ := v_ρ, and let E₀ complete v₀ to a ℤ-basis. For ζ in the dense set,
   off a nowhere dense subset, C is smooth and reduced at ζ, on no other component, and
   L(ζ)v₀ ≠ 0, so condition (b) of `FACE_KRONECKER.md` §1 holds. π_ρ(C′) = (q^⊥/ρ)_ℂ, so the row of
   L(ζ) that kills v₀ is a multiple of q; let ℓL(ζ) = q, c′(ζ) := ℓc(ζ), a rational function on C′.
   Λ = qE₀ is primitive. Some component Γ of the boundary curve Γ_ρ has a puncture over a cone
   (ρ, ρ′) with q·v_{ρ′} ≠ 0, and χ := s^q is not constant on Γ. By Corollary FK1 there, applied to
   Γ, with its refinement that critical points are allowed, X × W has infinitely many exponential
   points unless e^{−c′(ζ)} is omitted by χ|_Γ.
2. **A constant omitted value.** So suppose that e^{−c′(ζ)} is one of the finitely many omitted
   values, for all ζ in the dense set. Then c′ takes countably many values on a set of real
   dimension n − 2 that is Zariski dense in C′, so it is constant on an open part of this set
   and hence on C′. Let w* := e^{−c′}. χ|_Γ: Γ̄ → ℙ¹ is onto, so w* is its value at a puncture P of
   Γ, over a cone σ = cone(v₀, v₁), and q·v₁ = 0, as the value is in ℂ^×. As in step 1 of Theorem
   LS_W, near P W̄ is the graph s = u₀^{v₀}u₁^{v₁}τ^E, τ = G(u₀, u₁), with (v₀, v₁, E) a ℤ-basis,
   and χ = w*(1 + βu₁^k + O(u₁^{k+1}) + O(u₀)), β ≠ 0, k ≥ 1.
3. **A generic contact.** Write a contact as ζ₀ = v₀ω₀ + 2πi(θ₁v₁ + Eθ_E), Re ω₀ < 0 after a change
   of sign. As π_ρ(C′) = (q^⊥/ρ)_ℂ, (θ₁, θ_E) runs over a set that is dense in an open subset of
   ℝ × ker(qE), ker(qE) ⊆ ℝ^{n−2} of dimension n − 3. Choose ζ₀ with θ_E in no proper rational
   subspace of ker(qE). Fix n* ∈ ℤ with log w* + 2πin* + c′ = 0. By Kronecker's theorem in the torus
   ker(qE)/(ker(qE) ∩ ℤ^{n−2}), every δ in ℓ_* := {δ ∈ ℝ^{n−2} : qE·δ = n*} is a limit of
   κ − Kθ_E with κ ∈ ℤ^{n−2}, qE·κ = n*, K → ∞: every δ ∈ ℓ_* is admissible in the sense of
   Theorem LS_W.
4. **The reduced row.** Steps 2 and 3 of the proof of Theorem LS_W and step 1 of that of Theorem
   LS_W⁺ do not use n = 4. They solve the second row for ŵ₀ and leave
     R = Σ_{m,j≥0} c_{m,j}(ŵ₁, δ)u₁^mK^{−j} + O(e^{−cK}), u₁ = e^{ŵ₁ + 2πiKθ₁},
   with c_{m,j} polynomial in ŵ₁ and analytic in δ, c_{m,0} = 0 for m < k and c_{k,0} = β.
5. **Not every order vanishes.** Suppose c_{0,j} ≡ 0 on ℂ × ℓ_* for all j ≥ 1. Then the family
     y_del(K, ŵ₁, δ) := Kζ₀ + v₀ŵ₀ + v₁ŵ₁ + E(log τ(P) + 2πiδ), δ ∈ ℓ_* ⊗ ℂ,
   with ŵ₀ from step 4 at u = 0, lies in X, as in step 2 of Theorem LS_W⁺. Modulo v₀, its
   derivatives in ŵ₁ and in δ span v₁ and E·ker(qE)_ℂ, of dimension 1 + (n − 3) = n − 2 = dim X. So
   its closure is X. On it q·y = log w* + 2πin* = −c′ is constant, since q kills ζ₀, v₀, v₁. So X is
   not free, a contradiction.
6. **The balance.** So a* := min{j/(k − m) : c_{m,j} ≢ 0 on ℂ × ℓ_*, j ≥ 1, m < k} is finite. Take
   δ₁ ∈ ℓ_* outside the zeros of the leading coefficients in ŵ₁ of the finitely many c_{m,j} on
   the line j = a*(k − m), and κ, K → ∞ with κ − Kθ_E → δ₁. The terms below this line vanish
   identically in δ, so they do not reappear at δ = κ − Kθ_E ≠ δ₁. Steps 2 and 3 of
   Proposition UD, case (α), give a zero u₁ of R with |u₁| = K^{−a*}(log K)^{O(1)}, and with the
   second row a two-variable Rouché argument as in step 4 of Theorem LS_W gives exponential
   points y = Kζ₀ + O(log K). ∎

> **Theorem NMP (non-real components with mass) [P].** Let n ≥ 4, X a free complete intersection,
> W free and schön, and C′ a non-real component of C along which C is generically reduced. If
> μ_F(C′) ≠ 0, then X × W has infinitely many exponential points. For n ≤ 5 it suffices that (E)
> holds on C′. For every n it suffices that (E) holds at some smooth real point of C′.

*Proof.* The last two sentences are Theorem PM(b) and Corollary SRP. Let A ⊆ C′ be the set of points
that lie on another component or where C is not smooth and reduced, and apply Lemma MC.
* *Case (i).* ζ is an isolated point of C ∩ (ζ + span_ℂσ), so Theorem E_m
  (`END_ROUCHE_GENERAL.md`) applies, as in step 1 of Lemma E₂ᶠ, with C = −C for the sign.
* *Case (ii).* At the points ζ over P, condition (b) of `FACE_KRONECKER.md` §1 holds for
  the ray ρ, and Λ is a multiple of r(p), with r(p)·v_{ρ′} ≠ 0 for some neighbour ρ′. Corollary FK1
  gives the points if r(p) is not a multiple of a rational covector for some p ∈ P. If it is one
  for every p ∈ P, then by Baire and analyticity its direction is constant, r(p) ∈ ℝq with q ∈ ℤⁿ
  primitive, on an open subset of P. So Y_ρ = (q^⊥/ρ)_ℂ and C′ ⊆ q^⊥ ⊗ ℂ. The contacts over P are
  Zariski dense in C′, as they have dimension n − 2 and map to a Zariski-dense subset of Y_ρ. So
  Theorem LSₙ applies. ∎

* So the first item of the residue ℛ₅ of `GLOBAL_N5.md` §7 is reduced to cylinders: *for n = 5, X
  free and W schön, a bad non-real component along which C is generically reduced is cylindrical,
  with dim R ≤ 2, and dim R = 2 if W is not invariant under a one-dimensional subtorus* (if
  dim R = 3, C′ = R_ℂ is real). This is the structure statement (S) at a single component, and
  Theorem SR globalises it.
* No theorem of Gallinaro is used, and no hypothesis on the real points of C′.
* For n ≥ 6 the same holds unless C′ is an exceptional cone (Question EX).

### 7.2 The leading count of C

> **Corollary MP₄₅ (the leading count for n = 4, 5) [P].** Let X × W be free, with X a complete
> intersection whose cone C is generically reduced and W not invariant under a one-dimensional
> subtorus.
> * (a) For n = 4 some component of C has μ_F ≠ 0. This holds for every free irreducible surface
>   X ⊆ ℂ⁴ with C generically reduced. So Question MP of `GLOBAL_N4.md` has answer yes.
> * (b) For n = 5, μ_F vanishes on every component of C if and only if C = π_R^{−1}(D) for one
>   R ∈ 𝓡_min(W) with dim R = 2. This occurs for free and rotund X × W with W schön (Example SR₅ of
>   `GLOBAL_N5.md`, nine rational 3-planes without (E)). So the analogue of Question MP for n = 5
>   has answer no.

*Proof.* If μ_F = 0 on every component, all components are cylindrical by Theorem PM(b). By Theorem
SR(c), (d) there is one R ∈ 𝓡_min(W) for all, 2 ≤ dim R ≤ n − 3 and C = π_R^{−1}(D). For n = 4 this
is impossible, and for n = 5 dim R = 2. The converse in (b) is Theorem PM(a). In Example SR₅ the
nine components are cylindrical for R = span(e₄, e₅), C is reduced, X × W is free and rotund, and W
is not invariant under a one-dimensional subtorus.
For the second sentence of (a), let μ_F = 0 on every component. Each one is cylindrical along some
R ∈ 𝓡_min(W) of dimension 2, so it is R_ℂ. By Lemma FP of `GLOBAL_N4.md` there are at most two such
R, so deg X = deg C ≤ 2. If deg X = 1, X is a translate of R_ℂ, against freeness. If deg X = 2, X
lies in a hyperplane, as an irreducible surface in ℙ⁴ in no hyperplane has degree ≥ 3; so X is a
complete intersection of a hyperplane and a quadric, and the first part applies. ∎

* So for n = 5 rotundity and reducedness do not force a positive leading count, and the obstruction
  is exactly the normal form of Theorem SR(c). There the points come from the quotient
  (Proposition D2_A of `GLOBAL_N5.md`, Theorems QA and QB of `STRUCTURE_QUOTIENT.md`).
* For n = 4 Corollary MP₄₅(a) and Theorem NMP give another proof that non-real components are no
  obstruction (Theorem HR, Theorem H), without linking numbers.

## 8. Numerics [N]

`num/pmass_check.py` works in double precision, with the boundary complexes of three surfaces: that
of Example SR₅, an analogous one for n = 6 (base a generic line in (ℂ^×)⁴, fibres
{s₆ = t + s₅}), and a generic affine plane in ℂ⁵.
* *Part 1.* (Bal) holds with the self-intersections, and the intersection matrix of the boundary
  has exactly one positive eigenvalue. On Example SR₅, det(LV_σ) = 0 for all 9 components and all 13
  cones, so the leading count is 0 at every component. The two sides of Lemma RDE(a) agree for 200
  random L, half of them cylindrical.
* *Part 2.* For linear Z = ker L, n = 5, with R(ξ) = 0, with R(ξ) a line, and with a ray of F in Z,
  a contact exists for at least 98% of the imaginary parts θ, for every sampled L with (E). For L
  cylindrical along span(e₄, e₅) there is none on the surface of SR₅, and there are contacts on the
  generic plane, for which this is no fibration subspace.
* *Part 3.* For two random non-real quadrics through a real point ξ, the contacts within distance
  10 of iKξ are in number those of the tangent space, for 40 random θ, except for at most three θ,
  where a contact crosses the boundary of its cone or of the ball: this is (TC).
* *Part 4.* The cone {B(z)y₂₁ = A(z)y₁₁, B(z)y₂₂ = A(z)y₁₂}, n = 6, has π_R(Z) = {y₁₁y₂₂ = y₁₂y₂₁},
  a real quadric, and the rays of F′ are matrices of rank one. For translates F + a, a → 0, the
  mean number of contacts in a ball converges to a positive number, as Proposition HB says.
* *Part 5.* Two non-real cones that are finite over ℂⁿ/R_ℂ, dim R = 2, have contacts for all sampled
  θ (Proposition PF).

The script supports the statements; it proves none of them. The step that no numerical check here
touches is the uniqueness part of Lemma LV, and Theorem LSₙ was not tested.
