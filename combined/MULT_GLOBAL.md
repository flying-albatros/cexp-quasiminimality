# Components of multiplicity ≥ 2 in the global steps for n = 4 (Theorems H, HR, KD)

**State.** This note removes generic reducedness of C from the global steps of Theorem N4
(`GLOBAL_N4.md` §5) at two kinds of component: non-real components (Theorems H, HR and
their corollaries, `PRODUCTS_SURFACE.md` §§2f–2i, `GLOBAL_N4.md` §2) and
rational planes with (E) (Theorem KD, Proposition KD₂, Corollaries KD₁–KD₅, RP₂,
`GLOBAL_N4.md` §4). Like every [P] result of the repository it has not been checked by
an outside expert. The real-type (M) rows, the D2 planes and Lemma G4 with multiplicities are
treated in `BRANCHES_M.md`, `MULT_PLANES.md` and `MULT_UNPINNED.md`; §6 states what is needed
from them as named hypotheses, and Theorem N4MR combines everything.
* §0 sets up the local structure of C at a component of multiplicity m (Lemma MS): a transverse
  plane meets C in a root of multiplicity exactly m, and at curvilinear points C has the normal
  form (N₂, N₁^m).
* §1. Theorem E_m needs only an isolated root, and isolation is a condition on the reduced cone
  (Lemma EM). The root has multiplicity m, and Rouché works on spheres of radius ≍ K^{−1/m}.
* §2. At multiplicity m ≥ 2 a ray contact does not need a wall chart. Its root splits into m
  roots at distance ≍ K^{−1/m} (or K^{−2/m}) from the face of a neighbouring cone, and by
  balancing at the ray one of them leaves the face on the inner side (Proposition BS,
  Corollary BS₂). The points tend to a corner of W̄. This replaces Lemma W₈ and Theorem LS_W⁺.
* §3. With these, Theorem H, Corollaries H′, H₂–H₆, Propositions HQ₂, HQ₄ and Theorem HR hold
  at every multiplicity (Lemma TM, Theorems HM, HRM), outside an explicit closed condition along
  an arc of ray contacts: the exceptions (E1)–(E3) of Corollary BS₂, non-curvilinear C′, or the
  next-order invariant a ≡ 0 on C′.
* §4. Over a rational plane Π_ℂ of multiplicity m the end of X is a union of m branches with
  Puiseux expansions of degree < 1 (Lemma ME). On a bounded branch Theorem KD, Proposition KD₂
  and Corollaries KD₃, RP₂ apply verbatim. On a branch whose real part escapes, a corner chart
  found by the tropical degree of χ (Sturmfels–Tevelev) gives ≍ R² points with no sign
  condition (Proposition KE). On a branch with bounded real part and rotating phase a
  moving-target fixed point gives infinitely many (Proposition KO). What is left is listed in
  Theorem KDM: three kinds of degenerate branch, (R1)–(R3).
* §5. Numerical checks: corner points by root splitting at a non-real component of multiplicity
  2, the K^{−1/2} splitting of Lemma EM, and the corner chart of Proposition KE at a double
  rational plane.
* §6. What Theorem N4 without generic reducedness needs (Corollary N4M): the three named
  hypotheses (RM), (D2_m), (G4_m), and the residue left here (blind arcs, and the degenerate
  branches (R1)–(R3) of Theorem KDM). A free complete intersection with C = 4Π_ℂ for one
  rational D2 plane shows that (G4_m) needs points on that plane, not only a contradiction.
  Theorem N4MR states Theorem N4 for every cone, with the hypotheses supplied by the other notes
  outside their residues.

## 0. Setting and the local structure at a multiple component

**Setting.** As in `PRODUCTS_SURFACE.md` §1 and `GLOBAL_N4.md`:
* n = 4, X = {Φ₁ = x₁, Φ₂ = x₂} ⊆ ℂ⁴ an irreducible surface, F_j := Φ_{j,top} of degree d_j, and
  C := Z(F₁, F₂) of pure dimension 2, as a scheme. F_{(1)} := (Φ_{1,d₁−1}, Φ_{2,d₂−1}), where
  Φ_{j,0} includes −x_j.
* W ⊆ (ℂ^×)⁴ a free schön surface, with a unimodular fan structure on Trop(W) (valuation
  vectors). Near a corner point P ∈ W̄ ∩ O_σ, σ = cone(v₁, v₂), W̄ is the graph s = u^V h(u),
  V = (v₁ | v₂), h holomorphic and non-vanishing on a polydisc |u_i| < r₀. The exponential
  points near P are y = Vw + log h(e^w) + 2πik, k ∈ ℤ⁴, with e^w in the polydisc; then
  Re y ∈ −σ up to O(1). A *contact* is ζ ∈ C ∖ 0 with Re ζ ∈ −Trop(W).
* X × W free and rotund.
* C′ is an irreducible component of C_red, and m ≥ 1 the multiplicity of C along C′: the length
  of the local ring of C at the generic point of C′.

**Conventions on the reduced cone.** Everything geometric is read on the reduced cone C′.
* T_ζ := T_ζC′ at a smooth point ζ of C′, N*_ζ ⊆ (ℂ⁴)* its conormal space (dimension 2), and
  R(ζ) := N*_ζ ∩ (ℝ⁴)*, the real covectors that vanish on T_ζ. Every λ ∈ N*_ζ has λ(ζ) = 0
  (Euler: ζ ∈ T_ζ, as C′ is a cone).
* For m = 1 and ζ smooth on C, the rows of L(ζ) = dF(ζ) span N*_ζ, so R(ζ) is the R(ζ) of the
  notes. For m ≥ 2 the rows of dF(ζ) span at most a line (Lemma MS(b)), and the notes' R would be
  wrong; R(ζ) is always meant in the sense above.
* ζ ∈ C′ ∖ 0 is *m-generic* if it is a smooth point of C′ and lies on no other component of
  C_red. The other points lie on finitely many rulings: Sing C′ and C′ ∩ C″ are cones of
  dimension ≤ 1. These are the *special rulings*. (For m = 1 they are the special rulings of the
  proof of Theorem H.)
* C′ is *curvilinear* if dF has rank 1 at a generic point of C′. Then rank dF = 1 at all
  m-generic points off finitely many rulings; for m ≥ 2 the rank is never 2 on C′.

> **Lemma MS (a component of multiplicity m) [P].** Let ζ be an m-generic point of C′.
> * (a) For every complex 2-plane Λ with Λ ∩ T_ζ = 0, ζ is an isolated zero of F on the affine
>   plane ζ + Λ, of multiplicity exactly m.
> * (b) Let m ≥ 2 and rank dF(ζ) = 1. Then there are holomorphic N₁, N₂ near ζ, with dN₁(ζ),
>   dN₂(ζ) independent and C′ = {N₁ = N₂ = 0} near ζ, and an invertible holomorphic 2 × 2 matrix
>   A with F = A·(N₂, N₁^m)ᵀ near ζ (a *normal form* at ζ). Then N*_ζ = span(dN₁(ζ), dN₂(ζ)),
>   Im dF(ζ) = ℂA(ζ)e₁ and ker dF(ζ) = ker dN₂(ζ).
> * (c) In (b) let a(ζ) be the class of F_{(1)}(ζ) in the line ℂ²/Im dF(ζ). It vanishes iff
>   a_A(ζ) := (A(ζ)⁻¹F_{(1)}(ζ))₂ = 0. The points of the curvilinear locus with a = 0 form a
>   cone, Zariski closed in it. So either a ≡ 0 on C′, or a ≠ 0 at all m-generic curvilinear
>   points off finitely many rulings.
> * (d) Two normal forms at ζ are related by (N₂′, N₁′^m)ᵀ = P(N₂, N₁^m)ᵀ with P holomorphic and
>   invertible, and then N₂′ = P₁₁N₂ + P₁₂N₁^m, N₁′ = ϑP₂₂^{1/m}N₁ + gN₂ for an m-th root of
>   unity ϑ and some g, and P₂₁(ζ) = 0. So a_{A′}(ζ) = P₂₂(ζ)a_A(ζ).

*Proof.*
1. **(a), Cohen–Macaulay.** Let O := O_{ℂ⁴,ζ}/(F₁, F₂), the analytic local ring of C at ζ. Since C
   has pure dimension 2, F₁, F₂ is a regular sequence, so O is Cohen–Macaulay of dimension 2 and
   has no embedded primes. The germ of C_red at ζ is the germ of C′, which is smooth, hence
   irreducible; let 𝔭 ⊆ O be its prime.
2. **(a), the multiplicity along C′.** The algebraic local ring of C at ζ maps faithfully flatly
   to O, and the prime of C′ extends to 𝔭, since the analytic germ of C′ is irreducible. So the
   length of O_𝔭 is the length of the algebraic local ring at the generic point of C′, namely m.
3. **(a), the slice.** Let ℓ₁, ℓ₂ be affine equations of ζ + Λ. Their restrictions to the germ of
   C′ generate its maximal ideal, as Λ ∩ T_ζ = 0. So (ℓ₁, ℓ₂) is a system of parameters of O, and
   O/(ℓ) has finite length, which is the multiplicity of the zero ζ of F restricted to ζ + Λ.
   * As O is Cohen–Macaulay, ℓ(O/(ℓ)) = e((ℓ), O) (Serre, *Local algebra*, Ch. IV, Thm 1).
   * By the associativity formula, e((ℓ), O) = ℓ(O_𝔭)·e((ℓ), O/𝔭), over the single minimal
     prime 𝔭 (Matsumura, *Commutative ring theory*, Thm 14.7).
   * O/𝔭 is the regular local ring of C′ at ζ and (ℓ) is its maximal ideal, so e((ℓ), O/𝔭) = 1.
     Hence ℓ(O/(ℓ)) = m.
4. **(b).** Choose P₀ ∈ GL₂(ℂ) such that G := P₀F has dG₁(ζ) = 0 ≠ dG₂(ζ).
   * Y := {G₂ = 0} is a smooth hypersurface germ, and C ⊆ Y as schemes, with O_C = O_Y/(g),
     g := G₁|_Y. The zero set of g is the germ of C′, a smooth hypersurface of Y. O_Y is a
     unique factorisation domain, so g = u·n^e with n a reduced equation of C′ in Y and u a unit.
     Localising at the generic point of C′, O_{Y,(n)}/(n^e) has length e, so e = m by step 2.
   * Extend n and u to Ñ and ũ near ζ, put N₁ := ũ^{1/m}Ñ and N₂ := G₂. Then G₁ − N₁^m vanishes
     on Y, so G₁ = N₁^m + hN₂, and F = A(N₂, N₁^m)ᵀ with A := P₀⁻¹ [[h, 1], [1, 0]], of
     determinant −det P₀⁻¹ ≠ 0.
   * dN₂(ζ) = dG₂(ζ) ≠ 0, and dN₁(ζ) does not vanish on ker dN₂(ζ) = T_ζY, as n is a reduced
     equation of a smooth hypersurface of Y. So the differentials are independent, and they
     span N*_ζ. At ζ, N₁ = N₂ = 0 and m ≥ 2, so dF(ζ) = A(ζ)(dN₂(ζ), 0)ᵀ. This gives Im dF(ζ)
     and ker dF(ζ).
5. **(c).** Im dF(ζ) = ℂA(ζ)e₁, so F_{(1)}(ζ) ∈ Im dF(ζ) iff the second coordinate of
   A(ζ)⁻¹F_{(1)}(ζ) vanishes. The condition rank [dF(ζ) | F_{(1)}(ζ)] ≤ 1 is algebraic, and it is
   invariant under ζ ↦ tζ, since F_{(1)}(tζ) and dF(tζ) are multiplied by the same matrix
   diag(t^{d₁−1}, t^{d₂−1}). An algebraic cone in the surface C′ that is not all of it is a
   finite union of rulings.
6. **(d).** The two normal forms generate the same ideal, and both pairs are minimal generators,
   so the transition matrix P is invertible. N₂′ = P₁₁N₂ + P₁₂N₁^m is its first row. On
   Y = {N₂ = 0} the second row gives N₁′|_Y^m = P₂₂|_Y N₁|_Y^m, so N₁′ − ϑP₂₂^{1/m}N₁ vanishes on
   Y, which is N₁′ = ϑP₂₂^{1/m}N₁ + gN₂. Expanding N₁′^m, P₂₁N₂ = N₁′^m − P₂₂N₁^m is a sum of
   terms divisible by N₁^{m−1}N₂ or by N₂², so P₂₁ is divisible by N₁^{m−1} modulo N₂, and
   P₂₁(ζ) = 0 as m ≥ 2. Finally A′ = AP⁻¹, so A′⁻¹F_{(1)} = P·A⁻¹F_{(1)}, whose second coordinate
   at ζ is P₂₂(ζ)a_A(ζ). ∎

* **The size of the displacement.** In the normal form, X/K is
  {N₂ + εb_red = 0, N₁^m + εb_mult = 0} up to O(ε²), with ε := 1/K and
  (b_red, b_mult) := A⁻¹F_{(1)}, so b_mult(ζ) = a_A(ζ). At a curvilinear point with a ≠ 0 the m
  sheets of X lie at distance ≍ K^{1−1/m} from KC′, in the direction ker dF(ζ)
  modulo T_ζ, and at distance O(1) in the other normal direction. This is the normal
  displacement R^θ, θ = 1 − 1/m, of a multiple component. Where a ≡ 0 the weight is smaller, as
  in Proposition NP of `PRODUCTS_SURFACE.md`.
* For m = 1 at an m-generic point, C is generically reduced and Cohen–Macaulay along C′, hence
  reduced near ζ, and smooth: rank dF(ζ) = 2.

## 1. Contacts in a maximal cone: Theorem E_m at any multiplicity

> **Lemma EM (Theorem E_m at a multiple component) [P].** Let σ be a maximal cone of Trop(W)
> with a regular end, θ₀ ∈ ℝ⁴ and ω₀ ∈ ℂ² with Re ω₀ in the open negative orthant, and suppose
> ζ₀ := V_σω₀ + 2πiθ₀ ∈ C is an isolated point of the *set* C ∩ (ζ₀ + span_ℂσ).
> * (a) ω₀ is an isolated zero of f(ω) := F(V_σω + 2πiθ₀), of some multiplicity μ ≥ 1, and
>   X × W has infinitely many exponential points (Theorem E_m).
> * (b) If ζ₀ is an m-generic point of a component C′ and span_ℂσ ∩ T_{ζ₀} = 0, then μ = m.
> * (c) If θ₀ ∈ ℚ⁴, then for K in the arithmetic progression of Theorem GER the points can be
>   taken as y_K = KV_σω_K + E log g(e^{Kω_K}) + 2πiKθ₀ with |ω_K − ω₀| ≤ C₀K^{−1/μ}.
> * (d) ζ₀ fails to be isolated in C ∩ (ζ₀ + span_ℂσ) only if a component of C through ζ₀ lies
>   in a hyperplane containing span_ℂσ and ζ₀, or ζ₀ lies on a ruling of C inside span_ℂσ.

*Proof.*
1. **(a).** The zero set of f near ω₀ is the preimage of C ∩ (ζ₀ + span_ℂσ) under the affine
   isomorphism ω ↦ V_σω + 2πiθ₀, so ω₀ is an isolated zero, with a finite local algebra of
   dimension μ ≥ 1. The proof of Theorem E_m (`END_ROUCHE_GENERAL.md` §3(c), with Theorem GER)
   uses only that: K^{−d}(Φ(K(V_σω + 2πiθ) + E log g(e^{Kω})) − x) = f(ω) + O(1/K) uniformly on
   a closed ball B ∋ ω₀ on which ω₀ is the only zero of f (after the reduction to rational θ in
   the first step of GER, which keeps the zeros in B, with total multiplicity μ). Rouché's
   theorem for holomorphic maps then gives a zero in B of the perturbed system, since
   min_{∂B}|f| > 0 is fixed and the perturbation is O(1/K).
2. **(b).** Apply Lemma MS(a) with Λ := span_ℂσ: the local algebra of f at ω₀ is that of F
   restricted to ζ₀ + Λ at ζ₀.
3. **(c).** Let 𝔪 be the maximal ideal of O_{ℂ²,ω₀} and J := (f₁, f₂), of colength μ. The chain
   J + 𝔪^k (k ≥ 0) is decreasing, and while it decreases strictly the colength rises by at least
   one at each step; so it is stationary from k = μ on, J + 𝔪^μ = J + 𝔪^{μ+1}, and 𝔪^μ ⊆ J by
   Nakayama's lemma. So every monomial (ω − ω₀)^α with |α| = μ is g_{α,1}f₁ + g_{α,2}f₂ with
   g_{α,j} holomorphic near ω₀, and |ω − ω₀|^μ ≤ C₁|f(ω)| on a small ball.
   * With θ = θ₀ fixed, the perturbation in step 1 is at most C₂/K on that ball. On the sphere
     |ω − ω₀| = r_K := (2C₁C₂/K)^{1/μ}, |f| ≥ r_K^μ/C₁ = 2C₂/K exceeds it, so Rouché's theorem
     gives a zero inside the sphere.
4. **(d).** The criterion in the proof of Corollary W₄′ is set-theoretic: if the point is not
   isolated, C ∩ (ζ₀ + span_ℂσ) contains a curve through ζ₀, and the cone over it is a
   component of C through ζ₀; if θ₀ ∉ span σ it lies in the hyperplane span_ℂσ + ℂθ₀, and
   otherwise the curve lies in C ∩ span_ℂσ, a union of rulings. ∎

* **The radius.** For existence the ball B of step 1 can be fixed; the shrinking spheres of
  (c) only give the rate. At a curvilinear point with a ≠ 0 the rate K^{−1/m} is sharp, by the
  displacement remark after Lemma MS. A sphere of radius ≍ K^{−1/(2m)}, larger than needed,
  works a fortiori.
* **Density.** Theorem Z_m uses its hypothesis (d), C reduced along the component, so Lemma EM
  gives no density. Density is not needed for Theorem N4.
* **What it transfers.** Every chart of the notes that is "Theorem E_m at an isolated contact"
  works at every multiplicity, with isolation read on C_red. In particular the proofs of
  Corollaries W₄′, W₅, W₆′, Lemmas W₄, W₆, W₇, E₂χ, RH and step 1 of Theorem H, which produce
  such contacts from the geometry of C′ alone (Lemma TM below).

## 2. Ray contacts at a multiple component: the root leaves the face

At a reduced component a contact on a ray ρ₀ is a root on the face of each cone at ρ₀, and
the lower-order terms of X move it by O(1/K) in ω, which keeps e^y on the boundary curve
Γ_{ρ₀}. That is why Lemma W₈ needs a wall chart. At a component of multiplicity m ≥ 2 the root
has multiplicity m, and the lower-order terms move it by ≍ K^{−1/m} in ω. So w = Kω moves by
≍ K^{1−1/m} → ∞, and if the move points into the cone, e^y tends to a corner of W̄ and Rouché
applies there. Which way the m roots move is decided by the normal form; balancing at ρ₀ then
provides a cone on the right side.

**Setting BS.** σ = cone(v₀, v₂) is a maximal cone of Trop(W), P ∈ W̄ ∩ O_σ a corner point, and
s = u^V h(u) near P, V = (v₀ | v₂). ζ₀ is an m-generic point of C′, m ≥ 2, with rank dF(ζ₀) = 1
and a(ζ₀) ≠ 0, and Re ζ₀ = −a₀v₀ with a₀ > 0. Fix a normal form (N₁, N₂, A) at ζ₀ (Lemma MS),
and put
* M₀ := (dN_i(ζ₀)(v_k))_{i = 1,2; k = 0,2}, and suppose det M₀ ≠ 0, that is, span_ℂσ ∩ T_{ζ₀} = 0;
* a := a_A(ζ₀) ≠ 0, and ν₁, …, ν_m the m-th roots of −a;
* β_j := −dN₂(ζ₀)(v₀)·ν_j / det M₀, and, when dN₂(ζ₀)(v₀) = 0,
  τ_j := −Q(v₀, v₀)ν_j² / (2 dN₁(ζ₀)(v₀)² dN₂(ζ₀)(v₂)), with Q := ∇²N₂(ζ₀).

> **Proposition BS (a multiple ray contact splits into a corner) [P].** In Setting BS:
> * (a) If Re β_j < 0 for some j, then X × W has infinitely many exponential points
>   y = Vw + log h(e^w) + 2πik (k ∈ ℤ⁴), one for each large real K, with y/K → ζ₀, e^y → P and
>   Re w₂ = K^{1−1/m}(Re β_j + o(1)), Re w₁ = −a₀K(1 + o(1)).
> * (b) If dN₂(ζ₀)(v₀) = 0, m ≥ 3 and Re τ_j < 0 for some j, the same holds with
>   Re w₂ = K^{1−2/m}(Re τ_j + o(1)).
> * (c) The sets {β_j} and {τ_j} do not depend on the normal form.

*Proof.* Write ζ₀ = −a₀v₀ + iη₀ with η₀ ∈ ℝ⁴, complete V to a ℤ-basis (V | E), and write
η₀/2π = Vθ_V + Eθ_E. Put ω₀ := −a₀e₁ + 2πiθ_V ∈ ℂ², so Re ω₀ = (−a₀, 0) and
ζ₀ = Vω₀ + 2πiEθ_E. Let ε := 1/K.
1. **The ansatz.** For large real K let κ_K ∈ ℤ² be the componentwise rounding of Kθ_E and
   δ_K := κ_K − Kθ_E ∈ [−½, ½]². For k := Eκ_K and w := K(ω₀ + ω̂),
   y = Vw + log h(e^w) + 2πik = K(ζ₀ + Vω̂) + η, with η := log h(e^w) + 2πiEδ_K.
   * Such a y is an exponential point of X × W, with e^y near P, as soon as e^w lies in the
     polydisc of the chart and Φ(y) = x.
   * |e^{w₁}| = e^{−a₀K + K Re ω̂₁} and |e^{w₂}| = e^{K Re ω̂₂}. So on any set where
     |ω̂| ≤ a₀/2 and Re ω̂₂ ≤ −c₁ε^γ for some γ < 1, |e^w| ≤ e^{−c₁K^{1−γ}}, and
     η = η*_K + O(e^{−c₁K^{1−γ}}) with η*_K := log h(0) + 2πiEδ_K bounded. The error is
     holomorphic in ω̂.
2. **The system.** Put z := ζ₀ + Vω̂ + εη, with |ω̂| ≤ c₀ small. Since K^{−d_j}Φ_j(Kz) =
   F_j(z) + εΦ_{j,d_j−1}(z) + O(ε²) uniformly, the equations K^{−d_j}(Φ_j(y) − x_j) = 0,
   multiplied by A(z)⁻¹, read
   * (red) N₂(z) + εb_red(z) + O(ε²) = 0,  (mult) N₁(z)^m + εb_mult(z) + O(ε²) = 0,
   with (b_red, b_mult) := A⁻¹F_{(1)} holomorphic, b_mult(ζ₀) = a. Moreover N_i(z) = N_i(ζ₀ + Vω̂) +
   ε dN_i(ζ₀)(η) + O(ε|ω̂| + ε²).
   * Use the linear coordinates n := M₀ω̂ on ℂ², so n_i = dN_i(ζ₀)(Vω̂), and
     N_i(ζ₀ + Vω̂) = n_i + O(|n|²).
3. **(a), rescaling.** Fix j with Re β_j < 0 and r > 0 so small that ν_j is the only root of
   ν^m + a in |ν − ν_j| ≤ r, and |ν^m + a| ≥ c_r > 0 on |ν − ν_j| = r. Let 𝒫_K be the polydisc
   n₁ = ε^{1/m}ν, |ν − ν_j| ≤ r, |n₂| ≤ ε^{3/(2m)}.
   * On 𝒫_K, ω̂ = M₀⁻¹n and (M₀⁻¹)₂₁ = −dN₂(ζ₀)(v₀)/det M₀, so ω̂₂ = ε^{1/m}(β_j + O(r)) +
     O(ε^{3/(2m)}). For r small and K large, Re ω̂₂ ≤ ε^{1/m}Re β_j/2, so step 1 applies with
     γ = 1/m.
   * Let G := ((red)/ε^{3/(2m)}, (mult)/ε), as functions of (ν, n₂) on 𝒫_K, and
     g(ν, n₂) := (n₂/ε^{3/(2m)}, ν^m + a). By step 2, |n| = O(ε^{1/m}) on 𝒫_K, so
     (red) = n₂ + O(ε^{2/m}) + O(ε) and (mult) = (ε^{1/m}ν + O(ε^{2/m}))^m + εa + O(ε^{1+1/m}) =
     ε(ν^m + a + O(ε^{1/m})), the error terms including those of step 1. Hence
     |G − g| = O(ε^{1/(2m)}) on 𝒫_K, as 2/m − 3/(2m) = 1/(2m) and 1 − 3/(2m) ≥ 1/(2m) for m ≥ 2.
   * On ∂𝒫_K either |n₂| = ε^{3/(2m)}, where |g₁| = 1, or |ν − ν_j| = r, where |g₂| ≥ c_r. So
     |G − g| < |g| on ∂𝒫_K for K large. g has the single zero (ν_j, 0) in 𝒫_K, a simple one.
     By Rouché's theorem for holomorphic maps G has exactly one zero in 𝒫_K.
   * It gives an exponential point. Its w has Re w₂ = K Re ω̂₂ = K^{1−1/m}(Re β_j + O(r)) and
     Re w₁ = −a₀K + O(K^{1−1/m}); as r can be taken arbitrarily small for K large, Re w₂ =
     K^{1−1/m}(Re β_j + o(1)). |y| ≍ K, so points for K far enough apart are distinct.
4. **(b).** Now dN₂(ζ₀)(v₀) = 0, so det M₀ = α₁β₂ with α₁ := dN₁(ζ₀)(v₀) and
   β₂ := dN₂(ζ₀)(v₂), both non-zero, and n₂ = β₂ω̂₂. Use the variables (ν, τ) with
   ω̂₁ = ε^{1/m}ν/α₁ − (α₂/α₁)ε^{2/m}τ, ω̂₂ = ε^{2/m}τ, where α₂ := dN₁(ζ₀)(v₂); so
   n₁ = ε^{1/m}ν exactly. Fix j with Re τ_j < 0 and the polydisc |ν − ν_j| ≤ r, |τ − τ_j| ≤ r.
   * There ω̂₂ = ε^{2/m}(τ_j + O(r)), so step 1 applies with γ = 2/m < 1, as m ≥ 3.
   * (red): N₂(ζ₀ + Vω̂) = β₂ω̂₂ + ½Q(Vω̂, Vω̂) + O(|ω̂|³), and Vω̂ = ε^{1/m}(ν/α₁)v₀ + O(ε^{2/m}).
     So (red)/ε^{2/m} = β₂τ + Q(v₀, v₀)ν²/(2α₁²) + O(ε^{1/m}) + O(ε^{1−2/m}).
   * (mult)/ε = ν^m + a + O(ε^{1/m}), as in step 3.
   * The leading map (β₂τ + Q(v₀, v₀)ν²/(2α₁²), ν^m + a) has the simple zero (ν_j, τ_j) in the
     polydisc, since its Jacobian determinant is β₂mν_j^{m−1} ≠ 0. The errors are o(1) as
     m ≥ 3. Rouché's theorem concludes as in step 3, with Re w₂ = K^{1−2/m}(Re τ_j + o(1)).
5. **(c).** Let (N₁′, N₂′) be another normal form, related by P as in Lemma MS(d), and put
   ϖ := ϑP₂₂(ζ₀)^{1/m}, p := P₁₁(ζ₀). Then the roots of −a_{A′} are ϖ times those of −a_A, by
   Lemma MS(d). At ζ₀, dN₂′ = p dN₂ and dN₁′ = ϖdN₁ + g(ζ₀)dN₂. Hence det M₀′ = pϖ det M₀, and
   β_j′ = −p dN₂(v₀)ϖν_j/(pϖ det M₀) = β_j. If dN₂(ζ₀)(v₀) = 0, then dN₁′(v₀) = ϖdN₁(v₀),
   dN₂′(v₂) = p dN₂(v₂) and, for m ≥ 3, ∇²N₂′(ζ₀)(v₀, v₀) = pQ(v₀, v₀): the term P₁₂N₁^m has no
   second derivative at ζ₀, and the cross term 2dP₁₁(v₀)dN₂(v₀) vanishes. So τ_j′ = τ_j. ∎

* **What β_j measures.** Let D_j ∈ ℂ⁴/T_{ζ₀} be the leading normal displacement of the j-th
  sheet of X near Kζ₀ (the remark after Lemma MS). If R(ζ₀) = ℝφ, then w₂ ≈ φ(D_j)/φ(v₂), with
  φ extended ℂ-linearly: φ kills T_{ζ₀} and v₀, so applying it to the relation
  D_j ≡ w₁v₀ + w₂v₂ (mod T_{ζ₀}) isolates w₂. So the root leaves the face as soon as the
  displacement of X is large in a normal direction not killed by φ, and φ(D_j) has a real
  part that grows. Proposition BS(b) is the case where the leading displacement lies along v₀
  modulo T_{ζ₀}; then the curvature of the reduced equation decides.
* **The case m = 1** is excluded: there w₂ = O(1), e^y stays on the boundary curve, and Lemma W₈
  is the right chart.

**Balancing at the ray.** Let ρ₀ = ℝ₊v₀ be a ray of Trop(W) and σ_i = cone(v₀, v^{(i)}),
i = 1, …, r, the maximal cones at ρ₀ (unimodular), with weights W_i. Balancing at ρ₀ gives
Σ_i W_i v^{(i)} ∈ ℝv₀.

> **Corollary BS₂ (multiple ray contacts) [P].** Let ζ₀ be an m-generic point of C′, m ≥ 2, with
> rank dF(ζ₀) = 1 and a(ζ₀) ≠ 0. Suppose Re ζ₀ ∈ −relint ρ₀, ζ₀ is not a multiple of a real
> vector, R(ζ₀) = ℝφ, and φ(v^{(i)}) ≠ 0 for some i (that is, (i) of Lemma W₈ fails). Then:
> * φ(v₀) = 0, v₀ ∉ T_{ζ₀}, and λ := dN₁(ζ₀)(v₀)dN₂(ζ₀) − dN₂(ζ₀)(v₀)dN₁(ζ₀) = cφ with c ≠ 0;
> * for every i with φ(v^{(i)}) ≠ 0, Setting BS holds at σ_i, with β_j(σ_i) = B_j/φ(v^{(i)})
>   and, if dN₂(ζ₀)(v₀) = 0, τ_j(σ_i) = B_j′/φ(v^{(i)}), where
>   B_j := −dN₂(ζ₀)(v₀)ν_j/c and B_j′ := −Q(v₀, v₀)ν_j²/(2c dN₁(ζ₀)(v₀)) do not depend on i.
>
> So X × W has infinitely many exponential points, tending to a corner of some σ_i, unless one of
> the following holds:
> * **(E1)** dN₂(ζ₀)(v₀) ≠ 0, m = 2 and Re B₁ = 0;
> * **(E2)** dN₂(ζ₀)(v₀) = 0 and m = 2;
> * **(E3)** dN₂(ζ₀)(v₀) = 0, m ≥ 3, and either Q(v₀, v₀) = 0, or m = 4 and Re B₁′ = 0.
>
> dN₂(ζ₀)(v₀) = 0 means dF(ζ₀)v₀ = 0, and in (E3) Q(v₀, v₀) is the second fundamental form, in
> the direction v₀, of the hypersurface {N₂ = 0}, which is determined up to order m ≥ 3 by C.

*Proof.*
1. **The covector.** By Euler φ(ζ₀) = 0, so φ(Re ζ₀) = 0 and φ(v₀) = 0. If v₀ ∈ T_{ζ₀}, Euler
   puts ζ₀ in T_{ζ₀}, hence Im ζ₀, which is not in ℝv₀ as ζ₀ is not a multiple of a real vector;
   so T_{ζ₀} = span_ℂ(v₀, Im ζ₀) would be real and dim R(ζ₀) = 2 (step 1 of Lemma W₈). So
   μ ↦ μ(v₀) is a non-zero linear form on N*_{ζ₀}, with kernel ℂφ. λ lies in that kernel, and
   λ ≠ 0 because dN₁(ζ₀), dN₂(ζ₀) are independent and (dN₁(ζ₀)(v₀), dN₂(ζ₀)(v₀)) ≠ 0.
2. **The cones.** det M₀(σ_i) = dN₁(v₀)dN₂(v^{(i)}) − dN₂(v₀)dN₁(v^{(i)}) = λ(v^{(i)}) =
   cφ(v^{(i)}), non-zero when φ(v^{(i)}) ≠ 0, which gives β_j(σ_i). If dN₂(ζ₀)(v₀) = 0, then
   λ = dN₁(ζ₀)(v₀)dN₂(ζ₀), so dN₂(ζ₀)(v^{(i)}) = cφ(v^{(i)})/dN₁(ζ₀)(v₀), which gives τ_j(σ_i).
   Setting BS holds at σ_i: every maximal cone of Trop(W) has a corner point P ∈ W̄ ∩ O_{σ_i},
   regular since W is schön.
3. **Both signs of φ.** Applying φ to the balancing relation, Σ_i W_iφ(v^{(i)}) = 0 with W_i > 0.
   As some φ(v^{(i)}) ≠ 0, there are i₊, i₋ with φ(v^{(i₊)}) > 0 > φ(v^{(i₋)}).
4. **Both signs of the numerators.** If dN₂(ζ₀)(v₀) ≠ 0, then B_j = B₁e^{2πi(j−1)/m} with B₁ ≠ 0
   (as a ≠ 0). For m ≥ 3 at most two of the B_j lie on iℝ, and Σ_j Re B_j = 0, so Re B_j takes
   both signs; for m = 2, B₂ = −B₁, and both signs occur unless Re B₁ = 0, which is (E1). If
   dN₂(ζ₀)(v₀) = 0 and Q(v₀, v₀) ≠ 0, then B_j′ = B₁′e^{4πi(j−1)/m} with B₁′ ≠ 0. The numbers
   e^{4πi(j−1)/m} run through the m-th roots of unity if m is odd and the (m/2)-th roots if m is
   even; for m ≥ 3 these are at least three equally spaced points, except {1, −1} for m = 4. So
   Re B_j′ takes both signs unless (E3).
5. **Conclusion.** Outside (E1)–(E3), take j with Re B_j ≠ 0 (resp. Re B_j′ ≠ 0) and the cone
   σ_i, i ∈ {i₊, i₋}, with φ(v^{(i)}) of the sign opposite to it. Then Re β_j(σ_i) < 0 (resp.
   Re τ_j(σ_i) < 0), and Proposition BS(a) (resp. (b), where m ≥ 3) gives the points. ∎

* **Nothing is asked of the boundary curve.** Unlike Lemma W₈, Corollary BS₂ uses neither the
  character s^q on Γ_{ρ₀} nor the value e^{−c′}. So its exception (ii) (n₀ rational with an
  omitted value), and the chart of Theorems LS_W and LS_W⁺ built for it, do not arise at
  multiplicity m ≥ 2, outside (E2).
* **(E2) is the wall case.** There the leading displacement lies along v₀ modulo T_{ζ₀} and is
  absorbed by w₁, and w₂ = O(1): the points have e^y near Γ_{ρ₀}. For m = 2 Proposition BW
  below gives them with the wall chart of Lemma W₈, applied to a square root of the system.
* **(E1)** says that the two roots move along iℝ at leading order; the next order then decides,
  at Re w₂ = O(1) or larger. That analysis is not written out.
* **Where a ≡ 0 or C′ is not curvilinear,** the displacement has a smaller weight, and the
  analysis is that of a weighted initial system, as in Proposition NP of `PRODUCTS_SURFACE.md`.
  For instance, at a point where the ideal of C is (N₂², N₁²) and both next-order terms
  b_red, b_mult are non-zero, the four roots have
  w₂ ≈ K^{1/2}(±dN₁(v₀)(−b_red)^{1/2} ∓ dN₂(v₀)(−b_mult)^{1/2})/(cφ(v^{(i)})), with all four sign
  choices, so the same balancing works unless all four have real part 0. These cases are not
  written out.

**The wall case (E2) for m = 2.** At such a point the two sheets of X near Kζ₀ are, after
removing a shift of size K^{1/2} along v₀, at bounded distance from KC′, and each is cut out by
a reduced system. Lemma W₈ applies to that system.

> **Proposition BW (the wall case at m = 2) [P].** In Corollary BS₂ let m = 2 and
> dN₂(ζ₀)(v₀) = 0, so α₁ := dN₁(ζ₀)(v₀) ≠ 0 and dN₂(ζ₀) = (c/α₁)φ. Put
> c₂ := b_red(ζ₀) − a Q(v₀, v₀)/(2α₁²), with b_red as in step 2 of Proposition BS. Then
> X × W has infinitely many exponential points y_K = Kζ₀ + O(K^{1/2}), with e^{y_K} tending to a
> point of the boundary curve Γ_{ρ₀}, unless
> * (ii′) φ is a multiple of a primitive q ∈ ℤ⁴, and e^{−c′} is one of the finitely many values
>   that s^q omits on Γ_{ρ₀}, where c′ := (α₁t/c)c₂ and t ∈ ℝ^× is defined by q = tφ.

*Proof.* Use the notation of Proposition BS and of `FACE_KRONECKER.md` §1 for the face τ = ρ₀:
V_τ = v₀, E_τ completing v₀ to a ℤ-basis, the family y = v₀w + E_τ(log G(e^w, γ) + 2πiκ) with
γ on Γ_{ρ₀}°, κ = Kθ₀ + δ, and ε = 1/K.
1. **A square root.** Since K^{−d_j}Φ_j(Kz) is a polynomial in (z, ε), the system of step 2 of
   Proposition BS is exactly N₂(z) + εB_red(z, ε) = 0, N₁(z)² + εB_mult(z, ε) = 0, with
   B_red, B_mult holomorphic near (ζ₀, 0), B_red(ζ₀, 0) = b_red(ζ₀) and B_mult(ζ₀, 0) = a. As
   a ≠ 0, the second equation is equivalent to N₁(z) = ϑε^{1/2}(−B_mult(z, ε))^{1/2} for one sign
   ϑ ∈ {±1}, with a fixed holomorphic branch of the square root near (ζ₀, 0). Fix ϑ.
2. **The shift.** Put μ := (−a)^{1/2}/α₁ for that branch, and w := Kω₀₁ + ϑK^{1/2}μ + ŵ, with ŵ
   bounded; here ζ₀ = v₀ω₀₁ + 2πiE_τθ₀ with Re ω₀₁ = −a₀. Then y = Kζ₀ + ϑK^{1/2}μv₀ + ξ +
   O(e^{−cK}) with ξ := v₀ŵ + E_τ(log γ + 2πiδ) bounded, and z := y/K = ζ₀ + ε^{1/2}ϑμv₀ + εξ.
3. **Expansion.** Taylor expansion at ζ₀, with dN₂(ζ₀)(v₀) = 0 and α₁μ = (−a)^{1/2}, gives,
   uniformly for bounded ŵ, δ and γ in a compact part of Γ_{ρ₀}°,
   * ε⁻¹(N₁(z) − ϑε^{1/2}(−B_mult(z, ε))^{1/2}) = dN₁(ζ₀)(ξ) + c₁ + O(ε^{1/2}), with
     c₁ := ½μ²∇²N₁(ζ₀)(v₀, v₀) + ½μ(−a)^{−1/2}d_zB_mult(ζ₀, 0)(v₀): the terms of order ε^{1/2}
     cancel, and ϑ² = 1;
   * ε⁻¹(N₂(z) + εB_red(z, ε)) = dN₂(ζ₀)(ξ) + c₂ + O(ε^{1/2}), the quadratic term giving
     ½μ²Q(v₀, v₀) = −aQ(v₀, v₀)/(2α₁²).
4. **Theorem FK.** This is the expansion of step 1 of Theorem FK for the system of step 1, with
   L := (dN₁(ζ₀); dN₂(ζ₀)) of rank 2, next-order vector (c₁, c₂), and error O(K^{−1/2}) in place
   of O(1/K). Its condition (b) holds: LV_τ = (α₁, 0)ᵀ is injective. The covector ℓ = (0, α₁t/c)
   has ℓLV_τ = 0 and ℓL = q (or = tφ for any t ≠ 0 if φ is irrational), so Λ = ℓLE_τ = qE_τ is
   real, and c′ = ℓ(c₁, c₂) = (α₁t/c)c₂. Euler's identity Λθ₀ = 0 holds because q kills ζ₀ and
   v₀. The proofs of Theorem FK (steps 2–4), Corollary FK1 and Lemma W₈ (steps 2–4) use only
   the limit system, uniform bounds and Rouché's theorem for holomorphic maps, so they apply
   with the error O(K^{−1/2}).
   * Lemma W₈'s exception (i) is excluded by hypothesis, and (ii) is (ii′).
5. **The point.** A zero (ŵ, γ, δ) gives y_K = Kζ₀ + O(K^{1/2}), with Re w = −a₀K + O(K^{1/2}),
   so e^w → 0 and e^{y_K} tends to a point of Γ_{ρ₀}. ∎

* **(ii′) on an arc.** Along an arc of contacts φ = φ_s moves unless C′ lies in the real
  hyperplane φ^⊥ ⊗ ℂ; it is then rational for at most countably many s, and (ii′) fails at the
  others. In φ^⊥ ⊗ ℂ with φ = q rational, (ii′) at every point of an arc needs c′ constant on
  C′ and e^{−c′} omitted, as in the real hyperplane case of §2h of `PRODUCTS_SURFACE.md`. The
  log-scale chart of Theorem LS_W⁺ for that case uses expansions in 1/K to all orders; for the
  system of step 1 they are expansions in K^{−1/2}, and that version is not written out.

## 3. Theorems H and HR at every multiplicity

**Where the global steps use reducedness.** The global steps for non-real components produce
points in two ways only:
* Theorem E_m at an isolated contact in the relative interior of a maximal cone, off the
  special rulings (step 1 of Theorem H; Proposition HQ₂(b); the crossing cones of Corollary H′;
  Lemmas W₄, W₆, W₇, E₂χ);
* Lemma W₈, and in Corollary H′ Theorem LS_W⁺, at an arc of contacts over one ray (step 2 of
  Theorem H, and through it Corollaries H₂–H₆, Proposition HQ₄(a) and Theorem HR).

Everything else is about the reduced cone C′, the fan Trop(W) and the circle bundle Ŝ: the
topology of Lemma H, Lemma L and the cycles c_q, the far field of Propositions HQ₂, HQ₄ (the
Puiseux expansion there is that of a branch of ℙ(C′) at a real point, not of X), the
balancing of the slices T_v and the stars S_r, Lemmas RH, RL, LIN, TB, HT, Proposition HF,
Corollary HF₁ and Theorem HQ. The expansion of X enters only inside the two charts. So the
normal displacement R^θ of a multiple component changes the charts, not the far field.

**Blind arcs.** Let ρ₀ = ℝ₊v₀ be a ray of Trop(W). An *arc of contacts over ρ₀* is a
real-analytic γ: (0, 1) → C′ with Re γ(s) = −v₀, γ(s) not a multiple of a real vector, and
[γ(s)] not constant. For m ≥ 2 call it *blind* if at all but finitely many s, γ(s) is
m-generic, R(γ(s)) = ℝφ_s with φ_s(v^{(i)}) ≠ 0 for some neighbour v^{(i)} of v₀, and one of
the following holds at ζ₀ = γ(s):
* **(B0)** rank dF(ζ₀) = 0 (C′ not curvilinear), or a(ζ₀) = 0;
* **(E1)** or **(E3)** of Corollary BS₂;
* **(E2)** of Corollary BS₂ with m = 2 and (ii′) of Proposition BW.

By Lemma MS(c), (B0) on an arc means that C′ is not curvilinear or a ≡ 0 on C′; (E2) on an
arc means dF(ζ)v₀ = 0 for every ζ ∈ C′ (an algebraic condition on C′ vanishing at infinitely
many rulings). For m = 1 the notion is not used: there Lemma W₈ is the chart.

> **Lemma TM (what transfers verbatim) [P].** Let C′ be a component of C of any multiplicity m,
> with R(ζ), T_ζ, smooth points, the second fundamental form and the special rulings read on the
> reduced cone C′ as in §0. Then the following hold as stated in the notes, with the hypothesis
> "C generically reduced along C′" deleted, with "Theorem E_m" read as Lemma EM, and with the
> density claims (Theorem Z_m) deleted: Lemmas W₄, W₆, W₇, E₂χ, RH, RL, LIN, H, TB, HT,
> Corollaries W₄′, W₅, W₆′, HF₁, Proposition W₆, Proposition HF and Theorem HQ (the last three
> in the setting of `GLOBAL_N4.md` §2, with "bad" meaning that neither Lemma EM nor the chart
> of step 2 of Theorem HM below applies).

*Proof.* Each proof was checked for its use of the equations of X.
1. **Lemmas W₄ and E₂χ** solve F(V_σω + 2πiθ) = 0 near a smooth point ζ₀ by the implicit
   function theorem, with L := L(ζ₀) and LV_σ invertible. Replace F by local equations
   N = (N₁, N₂) of the smooth germ of C′ at ζ₀ (an m-generic point), and L by dN(ζ₀), whose
   real row space is R(ζ₀). The root of N(V_σω + 2πiθ) = 0 is a point of C′; it is an isolated
   point of C ∩ (ζ₀ + span_ℂσ) when dN(ζ₀)V_σ is invertible, so Lemma EM applies, with root
   multiplicity m (Lemma MS(a)). The other steps use only R(ζ₀), the local equation G of C′
   (for κ) and balancing. In Lemma E₂χ the contact lies on C′ alone, which is all that its
   step 6 needs once density is deleted.
2. **Corollaries W₄′, W₅, W₆′ and Lemma W₇** combine Lemmas W₄, W₆ with the isolation
   criterion of Corollary W₄′, which is Lemma EM(d).
3. **Lemma W₆ and Proposition W₆** are statements about Re|_{C′} and the fan, and Lemmas RH,
   RL, LIN about C′ (or W) alone. Lemma H is topology of Ŝ → Ẑ and of S³ ∖ Γ.
4. **Lemmas TB, HT, Proposition HF, Corollary HF₁ and Theorem HQ** use, besides topology and
   the holomorphy of ℙ(C′), only that A is a finite graph whose cycles are fibres (steps 1–3 of
   Theorem H). For a bad component in the stated sense this is steps 1–3 of Theorem HM. ∎

> **Theorem HM (Theorem H at every multiplicity) [P].** Let n = 4, W free and schön, and C′ a
> component of C of multiplicity m ≥ 2, not real, satisfying (S) and lying in no real
> hyperplane. Then X × W has infinitely many exponential points, by Lemma EM at an isolated
> contact in the relative interior of a maximal cone, by Corollary BS₂, or by Proposition BW,
> unless some ray of Trop(W) carries a blind arc of contacts of C′.

*Proof.* Follow the proof of Theorem H, with the special rulings of §0.
1. **Step 1** holds verbatim: a contact ζ off the special rulings with −Re ζ ∈ relint σ is an
   isolated point of C ∩ (ζ + span_ℂσ) unless C′ lies in a hyperplane through span_ℂσ or ζ lies
   on a ruling in span_ℂσ (Lemma EM(d)); the hyperplane is not real, and Lemma W₇(a) (Lemma TM)
   puts ζ on such a ruling. So, as there, the contacts in relative interiors of maximal cones
   lie on finitely many rulings, or Lemma EM gives the points.
2. **Step 2.** Let A_p be infinite for p = −v₀/|v₀|. The proof of Theorem H gives an arc
   γ(s) = −v₀ + iη(s) of contacts, with D := π(C′) a real cone (π: ℂ⁴ → ℂ⁴/ℂv₀), ℙ(D) not a
   line (else C′ lies in a real hyperplane), and R(γ(s)) = ℝφ_s for all but finitely many s.
   By step 3 of Corollary W₈′, which is about D alone, some neighbour of v₀ lies off φ_s^⊥ for
   some s, hence, by analyticity, for all but finitely many s. By step 4 there, s ↦ [φ_s] is
   real-analytic and not constant, so φ_s is a multiple of a rational covector for at most
   countably many s. All but finitely many γ(s) are m-generic. At a point γ(s) outside these
   exceptional sets:
   * if (B0), (E1) and (E3) fail and dN₂(v₀) ≠ 0 or m ≥ 3, Corollary BS₂ gives the points;
   * if (E2) holds (m = 2), Proposition BW gives them, since φ_s is irrational.
   So A_p is finite unless the arc is blind.
3. **Steps 3 and 4** are topological, with Lemma H (Lemma TM) and, in step 4, Lemma EM at the
   contacts in −relint σ′ that accumulate at the fibre S_{z_k}. ∎

> **Corollary HM₁ (the other global statements) [P].** Let C′ be a component of C of
> multiplicity m ≥ 2. Then Corollaries H′, H₂, H₃, H₄, H₅, H₅⁺, H₆ of `PRODUCTS_SURFACE.md`
> §2i and Propositions HQ₂, HQ₄ of `GLOBAL_N4.md` §2 hold with these changes: "C generically
> reduced along C′" deleted; "Theorem E_m" read as Lemma EM and "Lemma W₈" as Corollary BS₂ or
> Proposition BW; density deleted; and the additional exception that some ray of Trop(W)
> carries a blind arc of contacts of C′. In Corollary H′ the hypothesis "X free or no maximal
> cone of Trop(W) lies in H" is not needed at multiplicity m ≥ 2, except at arcs where (E2)
> holds with H rational.

*Proof.*
* **Corollaries H₂–H₆, Propositions HQ₂, HQ₄** produce their points by Theorem E_m (step 1 of
  Theorem H) or by step 2 of Theorem H; with Lemma TM and Theorem HM these are Lemma EM and
  steps 1–2 of Theorem HM. HQ₄(a) uses step 2 of Theorem H for a contact set over a ray that
  is infinite; step 2 of Theorem HM replaces it. Their other steps are about C′ and the fan.
  Corollaries H₃, H₄ (real components) use steps 1–3 of Theorem H, which are steps 1–3 of
  Theorem HM, as they use neither (S) nor non-reality.
* **Corollary H′.** Crossing cones and crossing points use Theorem E_m at isolated contacts:
  Lemma EM. At a ray ℝ₊v₀ ⊆ H with a neighbour off H and v₀ not exceptional, Lemma RH gives an
  arc of contacts, with R(ζ) = ℝφ (φ the conormal of H) off finitely many points, and (i) of
  Lemma W₈ fails. Corollary BS₂ or Proposition BW applies at a point of the arc unless it is
  blind. The freeness of X and the absence of maximal cones in H were used only for (ii) of
  Lemma W₈, through Theorem LS_W⁺. Corollary BS₂ has no such exception, and Proposition BW has
  it only when φ is rational. ∎

> **Theorem HRM (Theorem HR at every multiplicity) [P].** Let n = 4, X × W free and rotund, W
> schön, and C′ a component of C of multiplicity m ≥ 2, not real and in no real hyperplane.
> Then X × W has infinitely many exponential points, by Lemma EM, Corollary BS₂, Proposition BW
> or Lemma CYL, unless some ray of Trop(W) carries a blind arc of contacts of C′.

*Proof.* If C′ has no real point, (S) holds and Theorem HM applies. Otherwise run the proof of
Theorem HR. Its step 1 uses Corollary H₂ and Lemma LIN; its steps 2–4 use Propositions HQ₂(a),
(b) and HQ₄(b); the points come from Proposition HQ₂(b) (Theorem E_m, here Lemma EM), from
HQ₄(a) (step 2 of Theorem H, here of Theorem HM) and from Lemma CYL, which does not involve
C. By Corollary HM₁ each of these holds at multiplicity m with the blind-arc exception. ∎

* **So for non-real components** of any multiplicity, in no real hyperplane, the only new
  obstruction is a blind arc. In a real hyperplane, Corollary HM₁ (with Corollary H′) gives the
  points whenever some relevant direction is not exceptional, outside blind arcs; the
  exceptional configurations are those of the reduced case (a non-real plane through a real v₀,
  where Lemma RL makes W invariant under T_{v₀}; a real dividing component; a real plane).
* **Blind arcs are closed conditions.** (B0) is an algebraic condition on C′ (C′ not
  curvilinear, or a ≡ 0); (E3) with Q(v₀, v₀) = 0 and (E2) are algebraic conditions on C′ and
  v₀; (E1) and (E3) with m = 4 say that a real-analytic function of s (the real part of B₁, or
  of B₁′, normalised by φ_s) vanishes identically along the arc; (ii′) on an arc needs C′ in a
  rational hyperplane q^⊥ ⊗ ℂ through v₀ with c′ constant and e^{−c′} omitted.
* **Examples of blind arcs** are not known. (E2) holds identically, for instance, when C is
  locally (ℓG, M²) along C′ = {ℓ = M = 0} with ℓ linear and ℓ(v₀) = 0: the reduced equation is
  a hyperplane through v₀. If ℓ is real, C′ lies in a real hyperplane, and Proposition BW
  applies at the arcs of Lemma RH unless ℓ is rational with an omitted constant value.

## 4. Rational planes with (E) at multiplicity m

**Setting.** As in `GLOBAL_N4.md` §4, but Π_ℂ is a component of C of multiplicity m ≥ 1.
Coordinates by GL₄(ℤ) with e₁, e₂ spanning Π ∩ ℤ⁴, y = (u, v), s = (s′, s″), χ := s″, (E): χ
dominant of degree d ≥ 1, and B ⊆ (ℂ^×)² the bad set of χ (over (ℂ^×)² ∖ B, χ is a d-sheeted
covering by smooth points of W). p₂: ℝ⁴ → ℝ² is the projection to the v-coordinates, so that
Trop(χ) = p₂|_{Trop W}. Norms are max norms.

At a reduced plane the end of X over Π_ℂ is one graph v = z(u) with z = Σ_{j≥0} z_j bounded. At
multiplicity m it is m graphs, and each may grow like |u|^θ with 0 < θ < 1: the offset is
large and moving. The degree argument of Theorem KD survives when the real part of the offset
stays bounded; when it escapes, the W-points run into a corner of W̄, and the degree of χ, read
tropically, chooses the corner.

> **Lemma ME (the end of X over a multiple plane) [P].** Let Σ ⊆ ℙ(Π_ℂ) be the finite set of
> directions of the special rulings of Π_ℂ (§0) and of the asymptotic directions of the branch
> curve Δ ⊆ ℂ² of the projection p: X → ℂ², (u, v) ↦ u. Let Θ ⊆ ℙ(Π_ℂ) ∖ Σ be a closed disc and
> U_Θ := {u : [u] ∈ Θ, |u| > R₀}. Then for ε₀ > 0 small and R₀ large:
> * (a) X_near := X ∩ {(u, v) : u ∈ U_Θ, |v| < ε₀|u|} → U_Θ is an unramified covering of degree
>   m. Over every simply connected U ⊆ U_Θ it is the union of the graphs of m holomorphic maps
>   z^{(1)}, …, z^{(m)}: U → ℂ² with pairwise different values at every point.
> * (b) There is q ≥ 1 such that, for a holomorphic lift û of the points of Θ and λ in a sector,
>   z^{(l)}(λû) = Σ_{j ≤ q−1} a_{l,j}(û)λ^{j/q}, a convergent series in λ^{−1/q} with
>   coefficients holomorphic in û. Write c_{l,j}(λû) := a_{l,j}(û)λ^{j/q}, homogeneous of degree
>   j/q under real dilations.
> * (c) Let θ_l := max({j/q : j ≥ 1, a_{l,j} ≢ 0} ∪ {0}). If U contains the ball of radius |u|/C₀
>   about each of its points u, then |Dz^{(l)}(u)| ≤ C₁|u|^{θ_l−1} on U, and
>   |Dc_{l,j}(u)| ≤ C₁|u|^{j/q−1}.

*Proof.*
1. **(a), the count.** For u = Kû with [û] ∈ Θ, |û| = 1 and v = Kν,
   K^{−d}(Φ(Kû, Kν) − x) = F(û, ν) + O(1/K) uniformly for |ν| ≤ ε₀. The plane {û} × ℂ² is
   transverse to Π_ℂ = T at (û, 0), so by Lemma MS(a) ν = 0 is a zero of multiplicity m of
   F(û, ·). For ε₀ small it is the only zero in |ν| ≤ ε₀, uniformly on the compact Θ, since no
   other component of C meets the rulings over Θ. So |F(û, ν)| ≥ c > 0 on |ν| = ε₀, and
   Rouché's theorem gives exactly m zeros of Φ(u, ·) − x in |v| < ε₀|u|, with multiplicity.
2. **(a), unramified.** X is reduced, so p|_X is generically étale and its branch locus lies in a
   proper algebraic curve Δ. Its points with |u| large have [u] near the finitely many asymptotic
   directions of Δ, so Δ ∩ U_Θ = ∅ for R₀ large. So the m zeros are simple, depend
   holomorphically on u, and stay in |v| < ε₀|u|: X_near → U_Θ is a covering of degree m,
   trivial over simply connected U.
3. **(b).** For û ∈ Θ the covering over {λû : |λ| > R₀} has a monodromy permutation; let q be
   the order of the monodromy of the whole covering (π₁(U_Θ) ≅ ℤ, as Θ is a disc). With λ = μ^q
   each branch is a holomorphic function of (û, μ) for |μ| > R₀^{1/q}. Since |z| < ε₀|λ| and, by
   step 1 applied with every ε₀′ < ε₀, z = o(|λ|), it has at worst a pole of order < q at μ = ∞.
   Its Laurent coefficients, Cauchy integrals in μ, are holomorphic in û.
4. **(c)** is Cauchy's estimate on the ball of radius |u|/C₀. ∎

* **Real directions.** For a real κ ∈ Π with [κ] ∈ Θ and κ̂ := κ/|κ|, homogeneity gives
  c_{l,j}(2πiκ) = (2π|κ|)^{j/q}b_{l,j}(κ̂) with b_{l,j}(κ̂) := c_{l,j}(iκ̂). A homogeneous
  holomorphic function that vanishes on 2πiη for η in an open set of real directions vanishes
  identically (iℝ² is totally real), so "b ≡ 0 on the real arc Θ_ℝ" means c ≡ 0.
* Call a branch *bounded* if θ_l = 0. Its degree-0 term z₀ := c_{l,0} is constant (*rigid*) or
  not (*moving*), and e^{z₀} is its coincidence value. Otherwise let j_R be the largest j ≥ 1 with
  Re b_{l,j} ≢ 0 on Θ_ℝ, if there is one. The branch *escapes* if j_R exists; then
  θ_R := j_R/q and ρ(κ̂) := Re b_{l,j_R}(κ̂). It *oscillates* if θ_l > 0 and no j_R exists: then
  Re z^{(l)}(2πiκ) = Re b_{l,0}(κ̂) + O(|κ|^{−1/q}) is bounded, while the phase Im z grows.
* For m = 1 the only branch is z of `GLOBAL_N4.md` §4, bounded with integer exponents.

**Bounded branches.** On a bounded branch the proofs of `GLOBAL_N4.md` §4 apply as they stand.

> **Corollary KDB (bounded branches) [P].** In the setting of Lemma ME let z := z^{(l)} be a
> bounded branch, over the simply connected U₀ of Corollary KD₃ around a real ξ ∈ Θ.
> * (a) If z is rigid, Theorem KD and, for free X, Proposition KD₂ hold for z, with offset the
>   first non-zero term c_{l,−j′} (j′ ≥ 1) after z₀ = c_{l,0}, homogeneous of degree −j′/q in
>   place of −j. Corollary KD₃ (density) holds for z.
> * (b) If z is moving and e^{z₀(ξ′)} ∉ B for some real ξ′ ∈ Θ, the non-rigid remark after
>   Theorem KD, and Corollary KD₃, hold for z.
>
> In both cases X × W has at least cR² exponential points y with |y| ≤ R, for all large R.

*Proof.* The proofs of Theorem KD, Proposition KD₂ and Corollary KD₃ use the end of X over Π_ℂ
only as a holomorphic graph v = z(u) over U_Θ or U₀, with an expansion z = z₀ + z_j + … in terms
homogeneous of decreasing degree, Cauchy estimates Dz = O(|u|^{−j−1}) (here O(|u|^{−j′/q−1}),
Lemma ME(c)), a semialgebraic graph (the branch is a connected component of the semialgebraic
set X ∩ (U₀ × {|v| < ε₀|u|})), and the fact that an open subset of the graph lies in X.
* The degrees enter only through comparisons such as |k|^{−j−1}log|k| ≪ |k|^{−j}/(log|k|)² in
  step 5 of Theorem KD and step 4 of Proposition KD₂, which hold for every real exponent j > 0.
* In Proposition KD₂ the vertical distances D_l(u) = b(z(u) − z₀) − g_l(A(u)) are now series in
  a fractional power of λ, for u = λû, with coefficients holomorphic in û, as the g_l already
  are Puiseux series. So each still has a leading term homogeneous of some degree −e_l < 0, and
  steps 2–4 apply. In step 1 of Theorem KD, z_j(iξ) = e^{−iπj′/(2q)}z_j(ξ) along the branch,
  which is again outside the union of complex lines Λ.
* In step 1 of Proposition KD₂ and step 5 of Corollary KD₃ the conclusion "X lies in a rational
  affine subspace" follows as before, since an open subset of the branch lies in X. ∎

* **A moving value inside B.** If z is moving and e^{z₀(ξ′)} ∈ B for every real ξ′ ∈ Θ, then
  e^{z₀(Θ)} ⊆ B̄, and steps 3–4 of Corollary RP₂ (Ax's theorem) leave only its case 4(ii): a
  coset E_κ of a one-dimensional subtorus along which w* is omitted and every component of
  χ′⁻¹(κ) ∩ W lies in a coset of T_Π. Corollary RP₂ treats it with the chart of Theorem LS₂(α).
  For a branch with fractional exponents that chart would need its expansions in K^{−1/q}; this
  is not checked here.

**Escaping branches.** Here e^{z(2πiκ)} runs to the boundary of (ℂ^×)² at speed e^{c|κ|^{θ_R}}.
The W-points must then approach a corner P of W̄ over a maximal cone σ with
−Re z ∈ p₂(relint σ), and they do, by a contraction in the corner coordinates.

> **Proposition KE (the corner chart of an escaping branch) [P].** In the setting of Lemma ME,
> let W be schön, and let z := z^{(l)} be an escaping branch over the U₀ of Corollary KD₃ around
> a real ξ ∈ Θ, with θ := θ_l, θ_R and ρ as above. Suppose −ρ(ξ) ∈ p₂(relint σ) for a maximal
> cone σ of the unimodular fan structure on Trop(W) of §0, on whose span p₂ is injective.
> * Then there are an open cone K ⊆ Π around ξ and k₀ such that for every κ ∈ ℤ² ∩ K with
>   |κ| ≥ k₀, X × W has an exponential point y = (u, z(u)) with |u − 2πiκ| ≤ C|κ|^{θ_R} and e^y
>   tending to a corner point P ∈ W̄ ∩ O_σ. Each exponential point arises from at most C′
>   lattice points, so there are at least cR² of them with |y| ≤ R.
> * Such σ exists unless [ρ] is constant on Θ_ℝ and −ρ ∈ ℝp₂(v_r) for a ray r of that fan
>   structure. No sign condition and no condition on B are needed.

*Proof.*
1. **The cone.** By the tropical push-forward formula of Sturmfels–Tevelev (*Elimination theory
   for tropical varieties*, Thm 1.1), (p₂)_*[Trop W] = d·[ℝ²], as χ is dominant and generically
   finite of degree d ≥ 1. The multiplicity of the push-forward at x is a sum over the maximal
   cones σ with x ∈ p₂(σ) and p₂ injective on span σ. So every x ∈ ℝ² outside the finitely many
   lines ℝp₂(v_r), r a ray of the fan, lies in p₂(relint σ) for such a σ: the images of the
   other maximal cones, and of the rays, lie on those lines. If [ρ] is not constant on Θ_ℝ, take
   for ξ a real point where −ρ(ξ) avoids them; otherwise the second bullet says that it does.
2. **The corner.** Let P be a corner point of W̄ over σ (W̄ ∩ O_σ is finite and non-empty, as σ
   is a maximal cone of Trop(W)) and s = u^V h(u) the chart (§0). Write V′, V″ for the first
   two and last two rows of V, and h = (h′, h″). V″ = p₂V is invertible, and V″⁻¹ρ(ξ) lies in
   the open negative orthant. Shrink K so that V″⁻¹ρ(κ̂) ≤ −2c₁ componentwise for κ ∈ K.
3. **The equation.** The exponential points near P are y = Vw + log h(e^w) + 2πik, k = (k′, k″).
   Such a y lies on the branch iff V″w + log h″(e^w) + 2πik″ = z(V′w + log h′(e^w) + 2πik′).
   Put k′ := κ, k″ := the componentwise nearest integer to Im z(2πiκ)/2π, and
   T(w) := V″⁻¹[z(2πiκ + V′w + log h′(e^w)) − log h″(e^w) − 2πik″],
   w* := V″⁻¹[z(2πiκ) − log h″(0) − 2πik″].
   The exponential points on the branch near P, with these k, are the fixed points of T.
4. **Size of w*.** The terms of z of degree > θ_R are purely imaginary on the real cone, so
   Re z(2πiκ) = (2π|κ|)^{θ_R}ρ(κ̂) + O(|κ|^{θ_R−1/q}) + O(1). Hence Re w*_i ≤ −c₁|κ|^{θ_R} for
   |κ| ≥ k₀, while |Im w*| ≤ C₂ by the choice of k″. So |w*| ≤ C₃|κ|^{θ_R}.
5. **Contraction.** Let Ω := {|w − w*| ≤ ϱ_κ} with ϱ_κ := C₄|κ|^{θ+θ_R−1} + 1. Since θ < 1,
   ϱ_κ = o(|κ|^{θ_R}), so on Ω, Re w_i ≤ −c₁|κ|^{θ_R}/2 and e^w lies in the polydisc of the chart.
   The point u(w) := 2πiκ + V′w + log h′(e^w) has |u(w) − 2πiκ| ≤ C₅|κ|^{θ_R} = o(|κ|), so it lies
   in U₀, where |Dz| ≤ C₁|κ|^{θ−1} (Lemma ME(c)).
   * |T(w) − w*| ≤ ‖V″⁻¹‖(C₁|κ|^{θ−1}C₅|κ|^{θ_R} + C₆e^{−c₁|κ|^{θ_R}/2}) ≤ ϱ_κ/2 for
     C₄ := 2‖V″⁻¹‖C₁C₅ and |κ| large.
   * DT(w) = V″⁻¹[Dz(u(w))·(V′ + D_w log h′(e^w)) − D_w log h″(e^w)], where
     D_w log h(e^w) = O(e^{−c₁|κ|^{θ_R}/2}) and |Dz(u(w))| ≤ C₁|κ|^{θ−1}. So |DT| ≤ 1/2 for |κ|
     large.
   So T maps Ω into itself and is a contraction, with a unique fixed point w_κ. The point
   y := Vw_κ + log h(e^{w_κ}) + 2πik is an exponential point of X × W, with e^y → P.
6. **Counting.** If y_κ = y_{κ′}, then e^{w_κ} = e^{w_{κ′}}, as the chart is injective, so
   w_{κ′} = w_κ + 2πim with m ∈ ℤ², κ′ = κ − V′m and k″(κ′) = k″(κ) − V″m. Then
   Re w_{κ′} = Re w_κ, so |κ′| ≍ |κ| by step 4, and the segment [2πiκ, 2πiκ′] lies in the cone.
   * So |Im z(2πiκ′) − Im z(2πiκ)| ≤ C₁|κ|^{θ−1}·2π|V′m|, while by the choice of k″ it is at least
     2π|V″m| − 2π ≥ 2π|m|/‖V″⁻¹‖ − 2π. For |κ| large this forces |m| ≤ C′.
   * The points have |y| ≤ C|κ|, and ℤ² ∩ K has ≍ R² points with |κ| ≤ R/C. ∎

* **What it replaces.** At a multiple real plane with (E) this is the chart of the (M) rows,
  Theorem E⁺₂ (θ* > 0, a corner with a sign condition), now with the corner chosen by the degree
  of χ instead of a sign condition. It needs (E): without it d = 0, (p₂)_*[Trop W] = 0, and the
  example of `GLOBAL_N4.md` §1.1 with C = 3Π_ℂ shows that the count can drop to R^{5/3}.

**Oscillating branches.** Here e^{z(2πiκ)} stays in a compact region of (ℂ^×)², but its phase
moves with κ, at rate |κ|^{θ−1}. On boxes of side ≍ |κ|^{1−θ} it sweeps a real torus, a dense
line in one, or a circle in a coset of a one-dimensional subtorus, and a complex curve B can
contain only the last.

> **Proposition KO (an oscillating branch) [P].** In the setting of Lemma ME let z := z^{(l)} be
> an oscillating branch over the U₀ of Corollary KD₃ around a real ξ ∈ Θ, with top index J,
> θ := J/q > 0, and β(κ̂) := Im b_{l,J}(κ̂) (so b_{l,J} = iβ on Θ_ℝ). Then X × W has infinitely
> many exponential points y = (u, z(u)) with u = 2πiκ + O(1), κ ∈ ℤ², unless
> * **(KO-exc)** [β] is constant on Θ_ℝ, equal to [b₀] with b₀ ∈ ℤ² primitive, and, for
>   b₀^⊥ := (−b₀,₂, b₀,₁), b₀^⊥·z = c* + (terms of negative degree) for a constant c*, with the
>   coset E* := {w ∈ (ℂ^×)² : w^{b₀^⊥} = e^{c*}} contained in B.
>
> For free X the negative-degree part of b₀^⊥·z is not 0 in (KO-exc).

*Proof.*
1. **Good lattice points suffice.** Let δ > 0 and let 𝒦 ⊆ (ℂ^×)² be a compact set containing
   e^{z(2πiκ)} for all κ ∈ K (Re z(2πiκ) is bounded). Suppose κ ∈ ℤ² ∩ K, |κ| large, has
   dist(e^{z(2πiκ)}, B) ≥ δ. Put k″ := the nearest integer vector to Im z(2πiκ)/2π and
   t_κ := z(2πiκ) − 2πik″, so |Im t_κ| ≤ π. Let D be the ball of radius r₀ about t_κ, r₀ < δ/C so
   small that e^D misses B and t ↦ e^t is injective on D. Over e^D, χ is a d-sheeted covering;
   let σ_l: D → W be its sheets and λ_l := Log s′∘σ_l, continued over D.
   * χ is proper over (ℂ^×)² ∖ B, so the sheets over the compact set {w : dist(w, B) ≥ δ/2} ∩ 𝒦′
     (𝒦′ a compact neighbourhood of 𝒦) lie in a compact subset of W, and |λ_l| ≤ C₁ on D,
     with C₁ independent of κ.
   * Φ(t) := z(2πiκ + λ_l(t)) − 2πik″ satisfies |Φ(t) − t_κ| ≤ C₁ sup|Dz| ≤ C₂|κ|^{θ−1} < r₀/2
     on the closed ball of radius r₀/2, for |κ| large (Lemma ME(c)). Brouwer's theorem gives a
     fixed point t*, and, as in step 5 of Theorem KD, y := (u, z(u)) with u := 2πiκ + λ_l(t*) is
     an exponential point, e^y = σ_l(t*).
   Distinct κ far apart give distinct points, since u = 2πiκ + O(1). So it is enough to find good
   κ of arbitrarily large norm.
2. **Boxes.** β ≢ 0, as b_{l,J} ≢ 0. Let K be a closed cone in Π around a real direction, with
   β ≠ 0 on its directions, and for κ̂ ∈ K let Ã(κ̂) be the real 2 × 2 derivative at κ̂ of
   κ ↦ (2π|κ|)^θβ(κ̂). In polar terms Ã(κ̂) maps the radial direction to θ(2π)^θβ(κ̂) ≠ 0 and the
   angular one to (2π)^θ∂_ϕβ(κ̂). For κ₀ ∈ K with |κ₀| = t and τ ∈ [0, M]², Taylor's formula with
   |D²z| ≤ C|κ|^{θ−2} (Cauchy, Lemma ME(c)) and the homogeneity of Dc_{l,j}, of degree j/q − 1,
   give, uniformly in κ₀,
   z(2πi(κ₀ + t^{1−θ}τ)) = z(2πiκ₀) + iÃ(κ̂₀)τ + O(Mt^{−1/q} + M²t^{−θ}):
   the top term contributes Dc_{l,J}(2πiκ̂₀)·2πiτ = iÃ(κ̂₀)τ, since Re b_{l,J} ≡ 0, and the terms
   with j < J contribute O(Mt^{(j−J)/q}). Passing to the nearest lattice point changes z by
   O(t^{θ−1}). So, for each M, the values e^{z(2πiκ)} at lattice points κ with
   κ − κ₀ ∈ t^{1−θ}[0, M]² + [−1, 1]² come within o(1) (as t → ∞, uniformly in κ₀) of every point
   of e^{z(2πiκ₀)}·exp(iÃ(κ̂₀)[0, M]²).
3. **A uniform margin on tori.** For r ∈ ℝ²_{>0} let T_r := {w : |w₁| = r₁, |w₂| = r₂}. A Laurent
   polynomial vanishing on T_r is 0, so B ⊉ T_r, and g(r) := max_{w ∈ T_r} dist(w, B) is a
   positive continuous function. On the compact set of moduli of 𝒦 it is ≥ 4δ for some δ > 0.
   As dist(·, B) is 1-Lipschitz, {w ∈ T_r : dist(w, B) ≥ 2δ} contains the ball of T_r of radius
   ρ₀ := 2δ about a maximiser.
4. **[β] not constant.** Then β ∧ ∂_ϕβ ≠ 0 at some real ξ′; take K around ξ′ so small that
   Ã(κ̂) is invertible, with ‖Ã(κ̂)⁻¹‖ bounded, on K. For M large, iÃ(κ̂₀)[0, M]² contains a
   square of side 2π in iℝ², so exp(iÃ(κ̂₀)[0, M]²) = T_{(1,1)}. Step 2 gives lattice points κ
   with e^{z(2πiκ)} within o(1) of any point of T_{r(κ₀)}, r(κ₀) := |e^{z(2πiκ₀)}|, among them
   points at distance ≥ δ from B (step 3). So good κ exist, with |κ| → ∞.
5. **[β] ≡ [β₀] constant, β₀ irrational.** Then β = fβ₀ with f real and non-zero on K, Ã(κ̂) has
   image ℝβ₀, and iÃ(κ̂₀)[0, M]² ⊇ i[0, s(M)]β₀ or i[−s(M), 0]β₀, with s(M) → ∞ uniformly. A
   half-line ℝ_{±}β₀ is dense modulo 2πℤ² (Kronecker), so for M large exp(iÃ(κ̂₀)[0, M]²) is
   ρ₀/2-dense in T_{(1,1)}, and steps 2 and 3 again give good κ.
6. **[β] ≡ [b₀], b₀ ∈ ℤ² primitive.** Now, for M large, exp(iÃ(κ̂₀)[0, M]²) is the circle
   S := {e^{isb₀} : s ∈ ℝ}, and e^{z(2πiκ₀)}S lies in the coset E(κ₀) := {w : w^{b₀^⊥} = ψ(κ₀)},
   ψ(κ) := e^{b₀^⊥·z(2πiκ)}, since b₀^⊥·b₀ = 0. Let 𝔅 be the finite set of ψ* with
   {w^{b₀^⊥} = ψ*} ⊆ B (the components of the curve B are finitely many).
   * Let κ_n ∈ K, |κ_n| → ∞, with ψ(κ_n) → ψ* ∉ 𝔅 and e^{z(2πiκ_n)} → w*. The circles
     e^{z(2πiκ_n)}S tend to w*S, a Zariski dense circle in {w^{b₀^⊥} = ψ*} ⊄ B, which meets B
     in finitely many points. So for n large they contain arcs at distance ≥ 2δ′ from B, for
     some δ′ > 0, and step 2 gives good κ (step 1 with δ′).
   * Otherwise every limit of ψ(κ) as |κ| → ∞ in K lies in 𝔅. The limit set is the intersection
     of the decreasing compact connected sets cl ψ({κ ∈ K : |κ| ≥ R}) (ψ is bounded and bounded
     away from 0), hence connected, hence one point ψ*: ψ(κ) → ψ*. As b₀^⊥·z(2πiκ) is continuous
     on the connected sets {κ ∈ K : |κ| ≥ R}, it converges to some c* with e^{c*} = ψ*. On each
     ray, b₀^⊥·z(2πiκ) = Σ_j (2π|κ|)^{j/q}b₀^⊥·b_{l,j}(κ̂) is a convergent series in |κ|^{1/q}, so
     b₀^⊥·b_{l,j} ≡ 0 for j ≥ 1 and b₀^⊥·b_{l,0} ≡ c* on the directions of K. By the remark
     after Lemma ME, b₀^⊥·c_{l,j} ≡ 0 for j ≥ 1 and b₀^⊥·c_{l,0} ≡ c*. With ψ* ∈ 𝔅 this is
     (KO-exc).
7. **Freeness.** If b₀^⊥·z ≡ c*, an open subset of the branch, hence X, lies in the rational affine
   hyperplane {b₀^⊥·v = c*}. ∎

* **(KO-exc) is a frozen case.** There the character s″^{b₀^⊥} has the constant coincidence value
  e^{c*} along the branch, approached at the rate of its negative-degree offset, while the other
  phase rotates; and the coset E* lies in the bad set B. It is the rank-one analogue of the
  frozen tangent case of Proposition KD₂. A polydisc adapted to E* (radius ≍ the offset across
  E*, bounded along it, away from the finitely many points where other components of B meet E*)
  should give the points as in Proposition KD₂; this is not written out.
* Step 1 gives d points for each good κ. The proof gives good κ of arbitrarily large norm, not a
  positive proportion of them; the latter would follow from a measure version of steps 2–5 and is
  not needed for Theorem N4.

> **Theorem KDM (rational planes with (E) at multiplicity m) [P].** Let n = 4, X ⊆ ℂ⁴ a free
> irreducible complete intersection, W ⊆ (ℂ^×)⁴ a free schön surface, Π ⊆ ℝ⁴ a rational plane
> with Π_ℂ a component of C of multiplicity m ≥ 1, and suppose (E) holds at Π. Let Θ be a closed
> disc in ℙ(Π_ℂ) ∖ Σ around a real point. Then X × W has infinitely many exponential points
> unless each of the m branches of Lemma ME over Θ is of one of the following kinds:
> * **(R1)** bounded and moving, with e^{z₀(Θ_ℝ)} ⊆ B: the coset case 4(ii) of Corollary RP₂;
> * **(R2)** escaping, with [ρ] constant on Θ_ℝ and −ρ ∈ ℝp₂(v_r) for a ray r of the fan
>   structure on Trop(W);
> * **(R3)** oscillating, in the exception (KO-exc) of Proposition KO.
>
> For m = 1 none of (R1)–(R3) is left: the branch is bounded, and Corollaries KD₄ and RP₂ apply.

*Proof.* A bounded branch that is rigid, or moving with e^{z₀(ξ′)} ∉ B for some real ξ′ ∈ Θ,
gives the points by Corollary KDB. An escaping branch outside (R2) does by Proposition KE, at a
real ξ ∈ Θ chosen as in its step 1, and an oscillating branch outside (R3) by Proposition KO.
Every branch is bounded, escaping or oscillating. For m = 1 the branch is the graph of
`GLOBAL_N4.md` §4, and Corollary KD₄ (rigid) and Corollary RP₂ (moving, including its case
4(ii)) apply. ∎

* **The Kronecker rows** at a rational plane (Corollary GG at s = 2, Theorem BC₂, Proposition
  BC₂ᵢ) are not needed at any multiplicity outside (R1): Corollary KDB(b) replaces them branch
  by branch.
* **Density.** Corollary KD₃ holds on bounded branches outside (R1) (Corollary KDB). Propositions
  KE and KO give no density statement.
* **The leading count (Corollary KD₁).** At multiplicity m a rational plane with (E) carries
  m·d points per lattice point in the count of `GLOBAL_N4.md` §1.1, one sheet structure per
  branch. Theorem KDM realises ≳ R² points on each branch outside (R1)–(R3), and Lemma EM realises
  the contacts of the second bullet of Corollary KD₁ at every multiplicity. So Corollary KD₁ holds
  without reducedness, with "carries leading count" for a plane read as "has a branch outside
  (R1)–(R3)". Question MP has the answer no without reducedness (the example C = 3Π_ℂ there).
* **Every n (Corollary KD₅).** Lemma ME, Corollary KDB and Proposition KE use n only through
  dim Π: for Π of dimension n − 2, Θ is a ball in ℙ^{n−3}, π₁(U_Θ) ≅ ℤ, V′ has n − 2 rows, and the
  lattice points are counted in ℤ^{n−2}. In Proposition KO, Ã becomes a real 2 × (n − 2) matrix,
  and step 4 needs it to have rank 2. So Theorem KDM holds for every n ≥ 4, with (R3) read with
  this rank condition.

## 5. Numerical checks [N]

### 5.1 `num/bs_check.py` (output `num/bs_check.out`): a non-real component of multiplicity 2

*The example.* C′ = {y₁ = L(y′), Q(y′) = 0}, y′ = (y₂, y₃, y₄), with Q = y₂² + y₃² − y₄² and
L(y′) = λ·y′, λ = (0.3 + 0.7i, −0.4 + 0.2i, 0.5 − 0.9i): a non-real quadric cone, in no real
hyperplane. X = {Q² + G₁ = 0, (y₁ − L)ℓ + G₂ = 0} with G₁ of degree ≤ 3, G₂ of degree ≤ 1 and ℓ
linear, all with random complex coefficients (seed 11). Then C = 2C′ + 2{Q = ℓ = 0}: C′ has
multiplicity 2, is curvilinear, and has the normal form N₂ = y₁ − L, N₁ = Q of Lemma MS(b),
with A = (0, 1; ℓ, 0) and a = Φ_{1,3}(ζ₀). W = {s₂ = 1 + s₁} × {s₄ = 1 + s₃}, schön, with the
three cones cone(e₁, e₃), cone(e₁, e₄), cone(e₁, −e₃ − e₄) at the ray e₁. All computations use
mpmath with 50 digits, and Newton's method (`mp.findroot`, tolerance 10⁻⁴⁰) in the corner
charts of W̄.

*Part 1 (Proposition BS(a), Corollary BS₂).* Two ray contacts ζ₀ = (L(iη), iη), Q(η) = 0, with
Re ζ₀ = −a₀e₁ (parameters t = 0.7 and t = 2.1 on the circle of η). Here R(ζ₀) = ℝφ with
φ = ∇Q(η) real, c = −i and B_j = −iν_j, ν_j² = −a, so β_j(σ) = B_j/φ(v₂) at σ = cone(e₁, v₂).
The three values φ(e₃), φ(e₄), φ(−e₃ − e₄) sum to 0 (balancing). Newton's method is started at
the predicted point of Proposition BS and run for K = 10², …, 10⁷.
* On each of the six pairs (contact, cone) one of the two roots has Re β_j < 0 (the corner
  side). There Newton's method converges (residual 10⁻²⁶ to 10⁻⁴⁵), Re w₂/K^{1/2} → Re β_j and
  |w₂ − w₂,pred|/K^{1/2} → 0. For instance at t = 0.7 on cone(e₁, e₃):
  Re w₂/K^{1/2} = −0.8869, −0.9511, −0.9590, −0.9635, −0.9646, −0.9650 against −0.965197, and
  the relative error falls from 0.255 to 0.00088. At K = 10⁷ the six limits agree with the
  predictions −0.9652, −0.6218, −1.7477, −1.2630, −1.0902, −7.9698 to within 0.0014 relative to
  K^{1/2} (0.025 for the last, whose constant is largest).
* The corner coordinate u₂ = e^{w₂} tends to 0 super-polynomially (|u₂| = 10⁻⁸⁵⁵ to 10⁻¹⁰⁹⁶¹ at
  K = 10⁷), and Re w₁/K → −a₀: the points tend to the corner, as Proposition BS(a) says.
* On the outer side (Re β_j > 0) Newton's method from the prediction fails, or converges to a
  point with |u₂| huge, outside the chart (at t = 0.7, cone(e₁, e₄), K = 10⁴ it finds
  Re w₂/K^{1/2} = 1.750, the corner-side point of cone(e₁, −e₃ − e₄) seen in the wrong chart).
  This is consistent with no corner point on that side.
* At multiplicity 2 the two roots have opposite β_j, so every cone at the ray has a corner-side
  root unless Re B₁ = 0, which is exception (E1) of Corollary BS₂.

*Part 2 (Lemma EM).* Two contacts ζ = (L(z′), z′), z′ = (±it₂, −1, ±it₄), Q(z′) = 0, with
Re ζ = (Re L(z′), 0, −1, 0) in the interior of −cone(e₁, e₃) (t₄ = 0.4, 1.3). Each is a double
root ω₀(θ) of the leading system in the corner chart, θ = Im z′/2π. The two perturbed roots ω_K
(lattice point k nearest to Kθ, θ_K := k/K) are found by Newton's method from the predicted
points, and K^{1/2}|ω_K − ω₀(θ_K)| is compared with the prediction K^{1/2}|M₀⁻¹(K^{−1/2}ν, 0)| of
the normal form, ν² = −a (the rounding moves the prediction slightly with K).
For both roots at both contacts the ratio converges to the prediction: at the first contact
0.78388, 0.82718, 0.83088, 0.83260, 0.83326, 0.83347 against 0.83357 at K = 10⁷, and at the
second 2.243055 and 2.243828 against 2.243442. So the roots are at distance ≍ K^{−1/2} = K^{−1/m}
from the double root, as in Lemma EM(b), and Rouché on spheres of that radius is sharp.

### 5.2 `num/ke_check.py` (output `num/ke_check.out`): an escaping branch at a double rational plane

*The example.* X = {y₃² = g(u), y₄ = hy₃ + h₀}, with g(u) = u₁ + 0.5u₂ + 0.3 − 0.2i,
h = √2 + 0.3i, h₀ = 0.7 + 0.4i. X is a free complete intersection: its only affine hyperplane
{y₄ = hy₃ + h₀} is not rational. C = Z(y₃², y₄ − hy₃) = 2Π_ℂ with Π = span(e₁, e₂), and the end
of X over Π_ℂ is the two branches z_± = (±√g, ±h√g + h₀), of degree 1/2 (Lemma ME, q = 2).
W = {s₃ = a₀ + a₁s₁ + a₂s₂, s₄ = b₀ + b₁s₁ + b₂s₂} with random complex coefficients, a linear
space: schön, χ = (s₃, s₄) of degree 1, so (E) holds. Both branches escape (θ_R = 1/2), with
ρ_± = Re(±√(2πi g(κ̂))(1, h)) = ±(1.86542, 2.07848) at κ̂ = (cos 0.6, sin 0.6).
* For z_−, −ρ lies in the open positive quadrant, the image of cone(e₃, e₄): the corner
  s₃ = s₄ = 0, with V′ = 0. For z_+, −ρ lies in p₂ of the cone spanned by (−1, −1, 0, −1) and
  (−1, −1, −1, −1) (valuation vectors), with V′ ≠ 0: s′ and s″ both tend to infinity, with
  cancellation in the first equation of W.
* The fixed point of Proposition KE, in torus coordinates: for κ the lattice point nearest to
  R(cos 0.6, sin 0.6), iterate s″ = e^v, s′ = M⁻¹(s″ − (a₀, b₀)), u = Log s′ + 2πiκ,
  v = z_±(u) − 2πik″. A fixed point gives the exponential point y = (u, v + 2πik″).

*Results.* For |κ| = 10², …, 10⁹ the iteration converges on both branches (2 to 5 iterations
on z_−, 8 to 24 on z_+), with relative residuals ≤ 10⁻³² in W and ≤ 10⁻⁴¹ in X (the precision
for z_+ is raised with |κ| to cover the cancellation).
* Re y_v/|κ|^{1/2} → ρ_±: for z_− (−1.86542, −2.07846) at |κ| = 10⁹, for z_+ (1.86544, 2.07853).
* For z_− (V′ = 0), |u − 2πiκ| = 2.445 is constant; for z_+ (V′ ≠ 0),
  |u − 2πiκ|/|κ|^{1/2} → 2.079. Both agree with |u − 2πiκ| ≤ C|κ|^{θ_R} in Proposition KE.
* The sign of ρ needs no condition: the two branches reach two different corners. In this
  example the coincidence value of the corresponding reduced plane does not exist (the real part
  escapes), so no chart of `GLOBAL_N4.md` §4 applies, and the count is ≍ R² on each branch.

## 6. What Theorem N4 without generic reducedness needs

**Setting.** n = 4, X ⊆ ℂ⁴ a free irreducible complete intersection (two equations whose top
forms cut out C of pure dimension 2), W ⊆ (ℂ^×)⁴ a schön surface, X × W free and rotund. C may
have components of any multiplicity. Suppose X × W has only finitely many exponential points,
so that every component of C is bad. The proof of Theorem N4 (`GLOBAL_N4.md` §5) treats the
components along which C is generically reduced one at a time; the classification of
`ASSEMBLY_E2.md` §3a is local on the component, so it applies to them whatever the other
components are. What changes is the components of multiplicity m ≥ 2 (item 4 of `MISSING.md`
§2.4, type (M)), and Lemma G4, which is global.

**Three hypotheses.** They are proved in other notes, outside explicit residues (Theorem N4MR
below).
* **(RM) Real components of multiplicity m ≥ 2.** A real component C′ of multiplicity m ≥ 2
  that is not a rational plane, and to which Corollaries H₂, H₃, H₄ and H′ in the form of
  Corollary HM₁ do not apply, gives exponential points outside an explicit residue. These are
  the real-type (M) rows: Theorems E⁺₂, E⁺⁺₂, Propositions UO, NP, Corollaries KS₂, KS₂⁺ at
  the real points of C′, in place of Corollaries GG, RT [Gal], the s = 1 real-type rows and
  Corollary RP (irrational real planes), which assume C generically reduced along C′.
* **(D2_m) D2 planes of multiplicity m ≥ 2.** A rational plane Π_ℂ of multiplicity m ≥ 2 at
  which (E) fails, with r = 2, gives exponential points outside an explicit residue (cases A
  and B of the two-scale core at multiplicity, including the unpinned case). With r = 1, W is
  invariant under a one-dimensional subtorus and Lemma CYL gives the points at any multiplicity,
  since Lemma CYL does not involve C.
* **(G4_m) Lemma G4 with multiplicities.** The components in the residue of (D2_m), together
  with the D2 planes of items 2 and 5 of `MISSING.md` §2.4 of multiplicity 1, do not make up C.

**A caution on (G4_m).** It cannot be proved from the configuration of the planes alone, as
Lemma G4 is: one rational plane of multiplicity m ≥ 2 can be all of C, for free complete
intersections X. For X = {y₃ = y₁², y₄ = y₂²}, C = Z(y₁², y₂²) = 4Π_ℂ with Π = span(e₃, e₄),
and X lies in no rational affine hyperplane. For W = {s₂ = s₁ + 2} × {s₄ = s₃ + 1} (schön and
free), χ = (s₁, s₂) has image a curve, so (E) fails at Π, and the fibres {p} × {s₄ = s₃ + 1}
are free curves in T_Π-cosets, so r = 2. X × W is rotund: for a rational subspace Q of
dimension k the images of X and W modulo Q have dimensions with sum ≥ 4 − k. For k = 1 both
images are surfaces, as X (a product of two parabolas) contains no line and W = C₁ × C₂ is
invariant under no one-dimensional subtorus; for k = 2, 3 each image has dimension ≥ 1, as X
and W are free. Here C is not curvilinear (rank dF = 0 along Π).
So (G4_m) needs (D2_m) at such a plane, not only a contradiction. Lemma UPB of
`MULT_UNPINNED.md` gives this X × W at least c·R^{3/2} exponential points in B_R, and Lemma G4m
of `MULT_PLANES.md` shows that a cone made of D2 planes is always a single plane of this kind.
(The twisted cubic times a line, X = {y₂ = y₁², y₃ = y₁³}, with C = 3Π_ℂ, is not a complete
intersection in this sense: the cone at infinity of the twisted cubic needs three equations,
(y₁ − y₂²/y₃, y₂³) locally, and two elements of I(X) have top forms of degrees d₁d₂ ≥ 4 > 3,
so they cut out a scheme larger than C. Example CI of `MULT_PLANES.md` is a complete
intersection with C = 3Π_ℂ.)

**The kinds of component, at multiplicity m ≥ 2.** In the table, "good" means that the
component gives infinitely many exponential points.

| Kind of C′ (multiplicity m ≥ 2) | What shows it good | Left |
|---|---|---|
| Non-real, in no real hyperplane, no real point | Theorem HM (Lemma EM; Corollary BS₂; Proposition BW) | a blind arc over a ray |
| Non-real, in no real hyperplane, with a real point | Theorem HRM (far field of Theorem HR, Lemma CYL) | a blind arc over a ray |
| Non-real, in a real hyperplane H ⊗ ℂ | Corollary HM₁ (H′), with Lemmas RL, LIN, CYL when every relevant direction is exceptional (a plane through a real v₀) | a blind arc |
| Real, not dividing, not a plane | Corollary HM₁ (H₃, H′) | a blind arc |
| Real, dividing, not a plane | Corollary HM₁ (H₂, H₄, H′); otherwise (RM) | a blind arc; the residue of (RM) |
| Irrational real plane | (RM) (Corollary RP at m = 1) | the residue of (RM) |
| Rational plane with (E) | Theorem KDM (Corollary KDB, Propositions KE, KO) | every branch of kind (R1)–(R3) |
| Rational plane without (E), r = 1 | Lemma CYL | none |
| Rational plane without (E), r = 2 | (D2_m) | the residue of (D2_m), excluded by (G4_m) only if all of C is of this kind |

At multiplicity 1 the rows are those of Theorem N4: Theorem HR with Theorem H, Corollaries H′,
H₃, H₄, RT [Gal], RP, RP₂ and KD₄, and Lemma G4 for the D2 planes.

> **Corollary N4M (Theorem N4 without generic reducedness, conditional) [P, Gal].** In the
> setting above, assume (RM), (D2_m) and (G4_m). Then X × W has infinitely many exponential
> points, unless C has a component C′ of multiplicity m ≥ 2 of one of these kinds:
> * C′ is not a rational plane, and some ray of Trop(W) carries a blind arc of contacts of C′
>   (§3);
> * C′ is real, and in the residue of (RM);
> * C′ = Π_ℂ for a rational plane Π with (E), and every branch of X over a disc Θ ⊆ ℙ(Π_ℂ)
>   around a real point is of kind (R1), (R2) or (R3) of Theorem KDM.

*Proof.* Suppose that X × W has only finitely many exponential points and that no component
is of the listed kinds. Then every component is bad.
1. A component along which C is generically reduced is a D2 plane of items 2 or 5 of
   `MISSING.md` §2.4, by the proof of Theorem N4: the classification of `ASSEMBLY_E2.md` §3a
   with Theorem M2_P, Theorem HR with Theorem H and Lemma CYL, and Corollaries KD₄ and RP₂, all
   local on the component.
2. A non-real component of multiplicity m ≥ 2 in no real hyperplane is good by Theorem HRM
   (which contains Theorem HM), since it carries no blind arc. A non-real one in a real
   hyperplane is good by Corollary HM₁ (Corollary H′), unless every relevant direction is
   exceptional. Then all relevant directions lie on one line ℝv₀ (two independent ones would
   make C′ a real plane), and C′ is a plane through v₀. Lemmas RL and LIN, which are about C′
   and Trop(W) only, make W invariant under T_{v₀}, and Lemma CYL (Lemma AH when X maps onto a
   plane modulo ℂv₀) gives the points.
3. A real component of multiplicity m ≥ 2 that is not a rational plane is good by Corollary HM₁
   (Corollaries H₂, H₃, H₄, H′) or by (RM).
4. A rational plane with (E) of multiplicity m ≥ 2 is good by Theorem KDM, since some branch is
   not of kinds (R1)–(R3).
5. So every component is a rational plane without (E). If one has r = 1, Lemma CYL gives the
   points. Otherwise each is in the residue of (D2_m) or is a D2 plane of multiplicity 1 of
   items 2 and 5, against (G4_m). ∎

* **Gallinaro** enters only through step 1 (Corollary RT, at components of multiplicity 1),
  and possibly through (RM).
* **Density** is not claimed: Lemma EM, Corollary BS₂, Proposition BW and Propositions KE, KO
  come without density statements (Corollary KDB keeps Corollary KD₃).

**The three hypotheses, supplied.**
* **(RM)** is `BRANCHES_M.md`: at a real component C′ of multiplicity m ≥ 2 with a real arc that
  is not a rational plane, the branches of X at infinity (Lemma BI) give points by Theorem BP,
  Theorem B0 [Gal] or Proposition LSB, outside (A1), (A2), (B1), (B2) of its §9.
* **(D2_m)** is `MULT_PLANES.md` and `MULT_UNPINNED.md`. At a rational plane Π_ℂ without (E),
  with r = 2, of multiplicity m ≥ 2, the ends of X over good directions are pinned sheets and
  unpinned sheets.
  * Pinned sheets: Corollary PN₁ and Proposition PN₂ there, outside their degenerate cases.
  * Unpinned sheets: Corollary UP₄ and Proposition UP_ℝ there, outside the failure of (U1)–(U3)
    or of (T5).
* **(G4_m)** is Lemma G4m of `MULT_PLANES.md`: if every component of C is a rational plane
  without (E), then C = m·Π_ℂ for one plane, m = deg X ≥ 2. For such a cone Corollary UP₅ of
  `MULT_UNPINNED.md` gives points outside (Δ0)–(Δ3), and when π(X) is a curve Theorem NR of
  `MULT_PLANES.md` gives them unless Question OV has a positive answer.

> **Theorem N4MR (Theorem N4 for every cone, up to a residue) [P, Gal].** In the setting above
> (X a free complete intersection, W schön, X × W free and rotund, C arbitrary), X × W has
> infinitely many exponential points unless one of the following holds.
> * **(I)** C = m·Π_ℂ for one rational plane Π without (E), with m = deg X ≥ 2 and W fibred by
>   curves in T_Π-cosets over a free curve W′. Moreover every sheet Y with θ_Y > 0 and every
>   puncture of W′ are in one of the cases (Δ0)–(Δ3) of Corollary UP₅ of `MULT_UNPINNED.md`.
>   Every pinned sheet is in a degenerate case of Corollary PN₁ and Proposition PN₂ of
>   `MULT_PLANES.md`. If π(X) is a curve, Question OV there has a positive answer.
> * **(II)** Some component of C is not a rational plane without (E), and every component C′ of
>   C is of one of these kinds:
>   * a rational plane without (E) along which C is generically reduced (a D2 plane of
>     `MISSING.md` §2.4, items 2 and 5);
>   * of multiplicity ≥ 2, not real or real without a real arc, and some ray of Trop(W) carries
>     a blind arc of contacts of C′ (§3);
>   * of multiplicity ≥ 2, real with a real arc, not a rational plane, and in (A1), (A2), (B1)
>     or (B2) of `BRANCHES_M.md` §9;
>   * a rational plane with (E) of multiplicity ≥ 2, every branch of X over a disc around a
>     real point of kind (R1), (R2) or (R3) of Theorem KDM;
>   * a rational plane without (E), with r = 2, of multiplicity ≥ 2, whose pinned sheets are in
>     the degenerate cases of Corollary PN₁ and Proposition PN₂ of `MULT_PLANES.md`, and whose
>     unpinned sheets fail (U1)–(U3) of Corollary UP₄, or (T5) of Proposition UP_ℝ, of
>     `MULT_UNPINNED.md` at every puncture.

*Proof.* Suppose X × W has only finitely many exponential points. If W is invariant under a
one-dimensional subtorus, Lemma CYL gives the points, so it is not. Every component is bad.
* A component along which C is generically reduced is a D2 plane (step 1 of the proof of
  Corollary N4M).
* A component of multiplicity ≥ 2 that is not real, or real without a real arc, is good by
  Theorem HRM or Corollary HM₁ unless a ray carries a blind arc of its contacts (steps 2–3 of
  the proof of Corollary N4M).
* A real one with a real arc that is not a rational plane is good by Theorem BP, Theorem B0 or
  Proposition LSB, outside (A1)–(B2) of `BRANCHES_M.md` §9.
* A rational plane with (E) of multiplicity ≥ 2 is good by Theorem KDM unless all its branches
  are of kinds (R1)–(R3).
* A rational plane without (E) of multiplicity ≥ 2 has r = 2, as W is not invariant under a
  one-dimensional subtorus (Lemma D2). It is good by Corollary PN₁ or Proposition PN₂ at a
  pinned sheet, and by Corollary UP₄ or Proposition UP_ℝ at an unpinned sheet, outside the
  cases listed.

So every component is of the kinds of (II). If every component is a rational plane without (E),
Lemma G4m gives C = m·Π_ℂ with m = deg X ≥ 2. Then Corollary UP₅ gives points unless (Δ0)–(Δ3)
hold at every sheet with θ_Y > 0 and every puncture, and when π(X) is a curve Theorem NR gives
them unless Question OV has a positive answer: so (I) holds. Otherwise some component is not a
rational plane without (E), and (II) holds. ∎

* Every case of (I) and (II) is a closed, explicit condition. None is known to occur at every
  component of a single product. This is a precise residue, not a proof of the test case for
  non-reduced cones.
* The example of §6 (X = {y₃ = y₁², y₄ = y₂²}, W = {s₂ = s₁ + 2} × {s₄ = s₃ + 1}) is not in (I):
  it has points by Lemma UPB of `MULT_UNPINNED.md`.

**What is left for n = 4 at components of multiplicity m ≥ 2, after this note.**
1. *Blind arcs* (§3): an arc of ray contacts at which C′ is not curvilinear or the next-order
   invariant a vanishes identically (B0); or the exceptions (E1) (m = 2, Re B₁ = 0), (E3)
   (dN₂(v₀) = 0 with m ≥ 3, and Q(v₀, v₀) = 0, or m = 4 with Re B′₁ = 0) of Corollary BS₂; or
   (E2) at m = 2 with (ii′) of Proposition BW (C′ in a rational hyperplane through the ray, with
   an omitted constant value). All are closed conditions along the arc. The non-curvilinear and
   a ≡ 0 cases need the weighted initial systems of the remark after Corollary BS₂, which give
   the same balancing unless all roots have real part 0; they are not written out.
2. *Rational planes with (E)* all of whose branches are degenerate: (R1) a bounded moving branch
   with coincidence value in the bad set of χ, the coset case 4(ii) of Corollary RP₂, whose
   chart LS₂(α) is not checked with fractional exponents; (R2) an escaping branch whose real
   direction −ρ is constant and lies on the line of p₂(v_r) for a ray r of Trop(W); (R3) an
   oscillating branch in the frozen rank-one case (KO-exc), where a polydisc adapted to the coset
   E* ⊆ B, as in Proposition KD₂, should apply.
3. The residues of (RM) and (D2_m), as in Theorem N4MR.
4. Density at all of these charts, and n ≥ 5 (Theorem KDM holds for every n with (R3) read with
   a rank condition; the analogue of Theorem HRM is the open item 5 of `GLOBAL_N4.md` §5).
