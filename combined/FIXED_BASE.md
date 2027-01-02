# Case A with an exact character equation: a fixed lattice point in the base

**State.** Setting: X ⊆ ℂⁿ irreducible and additively free of dimension n − 2, W ⊆ (ℂ^×)ⁿ a free
irreducible surface, R ∈ 𝓡_min(W), π(X) dense in ℂⁿ/R_ℂ (case A), and X contained in {q·z = P(y′)},
deg P ≥ 2. In §§1–2 this is case (i) of Question QW (`STRUCTURE_QUOTIENT.md` §7), condition (PH) of
`WEIGHTED_WALLS.md`. All proofs are written out here and not checked by an outside expert.
* §1. **Theorem PHX.** X × W has infinitely many exponential points unless the second equation of X
  has the top form u(y′)g₀(z̃) in the fibre variables, with strong conditions on u and g₀.
* §2. What is left of this case.
* §3. **Theorem FBM.** For every X of dimension n − 2, with no condition (PH): if the cones at
  infinity of the fibres X_{y′} sweep out R_ℂ, there are infinitely many exponential points, outside
  a real symmetry (RS).
* §4. Numerics: `num/fixedk_check.py`.

*Idea.* The charts of `WEIGHTED_WALLS.md` let all of y go to infinity. Here the part 2πiκ′ of y′ is
*fixed*, and only the lattice part of the fibre variables tends to infinity. The equation q·z =
P(y′) is exact, so it defines an analytic curve that does not depend on the lattice part, and the
second equation is solved on this curve by Rouché's theorem.

**Notation.** R ∩ ℤⁿ has a complement in ℤⁿ; let N be its span, k = dim N, r = dim R ≥ 3. y = (y′,
z), s = (s′, s_R). q ∈ (R ∩ ℤⁿ)^* can be taken primitive, after dividing P by an integer. Choose the
basis of R ∩ ℤⁿ such that z = (z₁, z̃), z₁ = q·z, z̃ ∈ ℂ^{r−1}, and write s_R = (s₁, s̃), v_Q =
(q·v_Q, ṽ_Q). W′, B, l: B̃ → ℂ^k and the fibre curves W_p ⊆ T_R, p ∈ B, are as in
`STRUCTURE_QUOTIENT.md` §4. X is an irreducible hypersurface in the graph {z₁ = P(y′)} ≅ ℂ^k ×
ℂ^{r−1}, so
     X = {z₁ = P(y′), G(y′, z̃) = 0}, G irreducible.
Let δ be the degree of G in z̃, and G_δ(y′, z̃) its part of degree δ in z̃. δ ≥ 1, as π(X) is dense.

*Omitted values.* s₁ is not constant on W_p for generic p, since W_p lies in no coset of a proper
subtorus (Lemma FPₙ(a) of `GLOBAL_N5.md`). So there are a finite set B₀ ⊆ B and finitely many
non-zero algebraic functions ω_i on B such that, for p ∉ B₀, s₁ takes on W_p every value of ℂ^× that
is not one of the ω_i(p). For κ′ ∈ ℤ^k put
     𝔅_{κ′} := {p ∈ B̃ : p over B₀, or e^{P(2πiκ′ + l(p))} ∈ {ω_i(p)}}.
   *𝔅_{κ′} is discrete.* Otherwise f := P(2πiκ′ + l) and e^f are algebraic over ℂ(B̄)(l₁, …, l_k),
   so f = ρ·l + const with ρ ∈ ℚ^k by (Ax2) there, and P(y′) − ρ·y′ is constant by (Ax1), against
   deg P ≥ 2.

## 1. The theorem

> **Lemma FBR (Rouché over a fixed base point) [P].** Let κ′ ∈ ℤ^k, θ ∈ ℚ^{r−1}, and h_θ(y′) :=
> G_δ(y′, 2πiθ) ≢ 0. If h_θ(2πiκ′ + l(p₀)) = 0 for some p₀ ∈ B̃ ∖ 𝔅_{κ′}, then X × W has infinitely
> many exponential points.

*Proof.* As p₀ ∉ 𝔅_{κ′}, there is s_R⁰ ∈ W_{p₀} with s₁⁰ = e^{P(2πiκ′ + l(p₀))}. Near (p₀, s_R⁰) the
equation s₁ = e^{P(2πiκ′ + l(p))} defines an analytic curve in W. It has a branch on which p is not
constant, as s₁ is not constant on W_{p₀}. Let τ be a parameter of this branch: p = p(τ), s_R =
s_R(τ), and log s̃(τ) a holomorphic branch. For K ∈ ℕ with Kθ ∈ ℤ^{r−1} put y′ := 2πiκ′ + l(p(τ)),
z₁ := P(y′), z̃ := 2πiKθ + log s̃(τ). Then e^y = s ∈ W, and (y, s) is an exponential point of X × W
if G(y′, z̃) = 0. K^{−δ}G(y′, z̃) → h_θ(2πiκ′ + l(p(τ))) uniformly near τ = 0. The limit vanishes at
τ = 0, and it is not identically 0 by (Ax1). By Rouché's theorem there are zeros τ_K → 0 for K
large. The points are distinct for different K, as z̃ → ∞. ∎

> **Theorem PHX (exact character equation) [P].** Let X, W, R be as above, with r ≥ 3. If X × W has
> only finitely many exponential points, then
> * (a) G_δ = u(y′)g₀(z̃) with polynomials u and g₀, g₀ homogeneous of degree δ ≥ 1;
> * (b) if u(2πiκ′ + l(p₀)) = 0 with κ′ ∈ ℤ^k, p₀ ∈ B̃, then p₀ ∈ 𝔅_{κ′};
> * (c) for every Q with q·v_Q = 0 and every θ ∈ ℝ^{r−1}, the polynomial g₀(θ + xṽ_Q) in x has only
>   real roots, or it is ≡ 0.

*Proof.* **(a).** Write G_δ = u(y′)G^*, u the greatest common divisor of the coefficients of G_δ as
a polynomial in z̃. Suppose G^* depends on y′. By Lemma FBR it suffices to find κ′, a rational θ
with h_θ ≢ 0, and a zero p₀ ∉ 𝔅_{κ′} of h_θ(2πiκ′ + l).
   * *(a1) For some real θ₀, outside a given proper algebraic subset and not necessarily rational,
     {G^*(·, 2πiθ₀) = 0} has a component H that is not a rational hyperplane.* A component of {u =
     0} that lies in {G^*(·, 2πiθ₀) = 0} for a Zariski-dense set of θ₀ would divide G^*. So we can
     suppose that H ⊄ {u = 0}. Also H ⊄ 𝒞 := {y′ : G^*(y′, ·) ≡ 0}, which has codimension ≥ 2. By
     Theorem PCZ and Corollary PCZ₁ of `DENSITY_CURVE.md` the exponential points of H × W′ are
     Zariski dense. So there are κ′ and p₀ over B ∖ B₀ with y₀′ := 2πiκ′ + l(p₀) ∈ H ∖ (𝒞 ∪ {u =
     0}), and G_δ(y₀′, ·) ≢ 0. For θ near θ₀ the function h_θ(2πiκ′ + l(p)) has a zero p₀(θ) near
     p₀, with p₀(θ) → p₀ for θ → θ₀. If G_δ(y₀′, 2πiθ) ≠ 0, then p₀(θ) ≠ p₀. 𝔅_{κ′} is discrete, so
     p₀(θ) ∉ 𝔅_{κ′} for suitable rational θ close to θ₀.
   * *(a2) Otherwise,* for all real θ₀ outside a proper algebraic subset all components are rational
     hyperplanes. Take an irreducible factor of G^*(y′, 2πiθ) over the algebraic closure of ℂ(θ)
     that depends on y′. For θ₀ real in some open set it specialises to a·y′ − c(θ₀), up to a
     factor, with a ∈ ℤ^k primitive, and a does not depend on θ₀ by Baire's theorem. (Here it
     matters that θ₀ runs over real points: a(θ) = θ is rational at all rational points.) The
     algebraic function c is not constant, as otherwise a·y′ − c would divide G^*. The character
     s′^a takes on B ∖ B₀ all but finitely many values of ℂ^×. So for real θ in an open set there
     are p₀ = p₀(θ), which we can take continuous, and κ′, which we can take constant, with
     a·(2πiκ′ + l(p₀)) = c(θ). p₀(θ) is not constant. So p₀(θ) ∉ 𝔅_{κ′} for suitable rational θ with
     h_θ ≢ 0.

**(b)** is Lemma FBR for any rational θ with g₀(θ) ≠ 0.

**(c).** Let q·v_Q = 0, and let x₀ be a root with Im x₀ ≠ 0 of g₀(θ + xṽ_Q) ≢ 0. Replacing (θ, x₀)
by (−θ, −x₀), we can suppose that ρ₀ := 2πix₀ has Re ρ₀ < 0. So
     (1) ρ ↦ g₀(2πiθ + ρṽ_Q) has an isolated zero at ρ₀, Re ρ₀ < 0.
   On a model W̃ as in `WEIGHTED_WALLS.md` s = t^{v_Q}g(t, b) near D_Q, b ∈ D_Q° and p = f(t, b). As
   q·v_Q = 0, s₁ is holomorphic there, without zeros. Let ω := s₁|_{D_Q°}.
   1. *There are κ′ and b₁ ∈ D_Q°, over p₁ ∈ B̃, with e^{P(y₁′)} = ω(b₁) and u(y₁′) ≠ 0, y₁′ :=
      2πiκ′ + l(p₁).*
      * If ω is multiplicatively independent of the s_i′ modulo constants, (s′, ω) maps D_Q° onto a
        dense subset of a free curve W″ ⊆ (ℂ^×)^{k+1}. {z₁ = P(y′)} is an irreducible hypersurface
        of degree ≥ 2, so by Theorem PCZ its exponential points with W″ are Zariski dense in the
        product, and we can choose one with u(y₁′) ≠ 0, over D_Q°.
      * Otherwise ω = c₁s′^{ρ/M}, M ≥ 1, ρ ∈ ℤ^k, on a finite cover. Look for κ′ = Mκ″ and put y′ =
        My″, so y″ = 2πiκ″ + l/M runs over the logarithms of the curve W′^{(M)} of the points
        s′^{1/M}, more precisely of an irreducible component of it, which is free. The condition
        becomes Q₁(y″) := P(My″) − ρ·y″ = c₂ + 2πij for some j ∈ ℤ. For all but finitely many j no
        component of {Q₁ = c₂ + 2πij} lies in {u(My″) = 0}. If for one of these j some component is
        not a rational hyperplane, Theorem PCZ and Corollary PCZ₁ give the point. Otherwise all
        components for all these j are rational hyperplanes. Their directions divide the top form of
        Q₁, so one direction a occurs for infinitely many j. Q₁ is constant on infinitely many
        hyperplanes {a·y″ = const}, so Q₁ = φ(a·y″), deg φ ≥ 2. So the hyperplanes {a·y″ = c_j} with
        φ(c_j) = c₂ + 2πij have |c_j| → ∞ and, along a suitable branch, c_{j+1} − c_j → 0. So
        e^{c_j} does not stay in the finite set of values omitted by the character s″^a, and for
        infinitely many j there is a point (κ″, p₁) on the hyperplane. It can be taken outside {u =
        0}, which contains only finitely many of these hyperplanes: on the others, a·κ″ is fixed,
        and the points for the κ″ allowed are Zariski dense in the hyperplane.
   2. *The curve.* By 1. and the discreteness of 𝔅_{κ′}, with ω for ω_i, the equation s₁(t, b) =
      e^{P(2πiκ′ + l(f(t, b)))} is not an identity in b for t = 0. It holds at (0, b₁). So for small
      t it has solutions b = b(t) → b₁, given by a Puiseux series in t.
   3. *Rouché.* Let θ_K → θ with Kθ_K ∈ ℤ^{r−1}, t = e^{Kρ}, ρ near ρ₀, b = b(t), a branch being
      chosen through ρ. Put y′ = 2πiκ′ + l(f(t, b)), z₁ = P(y′), z̃ = 2πiKθ_K + Kρṽ_Q + log g̃(t,
      b). Then e^y ∈ W, y′ → y₁′, and K^{−δ}G(y′, z̃) → u(y₁′)g₀(2πiθ + ρṽ_Q), uniformly near ρ₀. By
      (1) there are zeros for all large K, and infinitely many exponential points. ∎

* **What is used.** Case A enters only through δ ≥ 1. Rotundity, the cone of X and schönness of W
  play no role.
* **(c) as hyperbolicity.** If g₀(ṽ_Q) ≠ 0, (c) says that g₀ is, up to a constant factor, a real
  polynomial that is hyperbolic in the direction ṽ_Q.

## 2. What is left of this case

Let (a), (b), (c) hold. Then with κ′ fixed the second equation has no solution near a generic
direction θ.
* **On (b).** Let u₁ be an irreducible factor of u. If {u₁ = 0} is not a rational hyperplane,
  Theorem OVA of `STRUCTURE_QUOTIENT.md` contradicts (b) whenever its hypotheses hold for X′ = {u₁ =
  0} and c = P|_{X′}: |P(y′)|/|y′| → ∞ over the generic point of every component of the cone of {u₁
  = 0}, and no relation a·y′ + mP = const, (a, m) ∈ ℤ^{k+1} ∖ 0, on {u₁ = 0}. So each factor of u is
  a·y′ − c with a rational, or one of these two hypotheses fails for it.
* **On g₀.** At real zeros of g₀ the lower order terms of G and log s̃ enter at the same order.
  Corollary RZP of `REAL_ZEROS.md` settles the case that g₀ has a simple irreducible real factor
  with a real zero set of full dimension, with exceptions for rational linear factors. Corollary MZP
  of `INTERMEDIATE_SCALES.md` does this for multiple real factors, if G_{δ−1}/u depends on y′ there.
  Left are mainly the g₀ without real zeros of dimension r − 2.

## 3. Every X in case A: contacts over a fixed base point

Now X ⊆ ℂⁿ is any irreducible variety of dimension n − 2, not necessarily with (PH), and k, r ≥ 2.
Let Z_∞ be the limit for K → ∞ of the cycles {(y′, z/K) : (y′, z) ∈ X}. It is a cycle of dimension n
− 2 in ℂⁿ, invariant under z ↦ cz, c ∈ ℂ^×. Only z is rescaled. If π(X) is dense, the fibre of Z_∞
over a generic y′ is the cone at infinity of X_{y′}.

A *contact* is (κ′, p₀, θ, ρ₀, Q) with κ′ ∈ ℤ^k, p₀ ∈ B̃, θ ∈ ℝ^r, ρ₀ ∈ ℂ and Q an end of the fibre
curve, such that
     (3) (y₀′, 2πiθ + ρ₀v_Q) ∈ |Z_∞|, y₀′ := 2πiκ′ + l(p₀),
and p₀ lies over the image of D_Q° → B. It is *isolated* if (p₀, ρ₀) is isolated among the (p, ρ)
with (3), for the given κ′, θ, Q.

> **Lemma FBI (isolated contacts) [P].** If there is an isolated contact with Re ρ₀ ≠ 0, then X × W
> has infinitely many exponential points.

*Proof.* Z_∞ is invariant under z ↦ −z, so (−θ, −ρ₀) gives a contact too, and we can suppose Re ρ₀
< 0. Let b₀ ∈ D_Q° lie over p₀, b a coordinate of D_Q° near b₀, and s = t^{v_Q}g(t, b) near b₀, as
in §1. Take θ_K → θ with Kθ_K ∈ ℤ^r, and t = e^{Kρ}, ρ near ρ₀. The points s ∈ W have the logarithms
     y′ = 2πiκ′ + l(p(b)) + O(e^{−cK}), z = 2πiKθ_K + Kρv_Q + log g_R(t, b).
   So (b, ρ) ↦ (y′, z/K) is holomorphic and converges uniformly to (2πiκ′ + l(p(b)), 2πiθ + ρv_Q),
   which meets |Z_∞| at (b₀, ρ₀) in an isolated point. The dimensions 2 and n − 2 are complementary,
   so the intersection number there is positive. It is conserved for large K, as the rescaled X
   converge to Z_∞ as cycles. So there are exponential points with |z| ≍ K for all large K. ∎

> **Theorem FBM (moving cones) [P].** Let X ⊆ ℂⁿ be irreducible of dimension n − 2, W ⊆ (ℂ^×)ⁿ a
> free irreducible surface, R ∈ 𝓡_min(W), k, r ≥ 2. Let Z_∞ have a component Z whose projections to
> N_ℂ = ℂ^k and to R_ℂ are both dominant. Then X × W has infinitely many exponential points, unless
> * (RS) there are m ≥ 2, linearly independent a₁, …, a_m ∈ ℚ^k, linearly independent b₁, …, b_m ∈
>   ℚ^k, constants c_i ∈ ℂ and a real-analytic arc Λ ⊂ B̃ with conj(b_i·l(p)) = a_i·l(p) + c_i on Λ
>   for all i, and Z is invariant under the translations by {v ∈ N_ℂ : b_i·v = 0 for all i}.

*Proof.*
1. *The projection along v_Q.* The v_Q span R, as the fibre curve lies in no coset of a proper
   subtorus (Lemma FPₙ(a)). Z is not of the form D × R_ℂ, as it dominates N_ℂ, so there is Q with Z
   ≠ Z + ℂv_Q. Let {h(y′, z̄) = 0} be the closure of the image of Z in N_ℂ × (R_ℂ/ℂv_Q), a
   hypersurface, h irreducible. As Z dominates both factors, h depends on y′ and on z̄. Outside a
   proper closed 𝓜 ⊂ {h = 0} the points have a finite non-empty fibre in Z.
2. *Contacts exist.* For θ̄ ∈ ℝ^{r−1} in general position put H_θ̄ := {h(·, 2πiθ̄) = 0}. No
   component of it lies in 𝓜 or in {y′ : h(y′, ·) ≡ 0}, which has codimension ≥ 2. Let B₁ ⊂ B be
   finite. We find κ′ and p₀ over B ∖ B₁ with y₀′ ∈ H_θ̄ outside these sets, as in the proof of
   Theorem PHX(a). If some H_θ̄ has a component that is not a rational hyperplane, Theorem PCZ and
   Corollary PCZ₁ give Zariski-dense exponential points on it. Otherwise there is a component {a·y′
   = c(θ̄)} with a ∈ ℤ^k primitive and c not constant; for generic θ̄ the character s′^a takes the
   value e^{c(θ̄)} over B ∖ B₁, a·κ′ is then determined, and the y₀′ for the κ′ allowed are Zariski
   dense in the hyperplane, as k ≥ 2.
   * The function h(2πiκ′ + l(p), 2πiθ̄) of p is not ≡ 0 by (Ax1). So p₀ continues to θ̄ near the
     given one, and on a smaller open set 𝒪 ⊆ ℝ^{r−1} we get contacts with p₀ = p(θ̄) and ρ₀ = ρ(θ̄)
     real-analytic, and holomorphic on a complex neighbourhood of 𝒪. p is not constant, as h(y₀′, ·)
     ≢ 0.
3. *They are isolated for almost all θ̄.* Let Z′ be a component of Z_∞ and Γ = 2πiκ′ + l(B̃). Γ
   meets a proper closed subset of N_ℂ only for discrete p, by (Ax1). So 𝒜′ := Z′ ∩ (Γ × R_ℂ) has
   dimension ≤ r − 1, apart from fibres {p} × R_ℂ over discrete p in the case Z′ = D × R_ℂ, which we
   avoid since p(θ̄) is not constant. (Over a closed set of codimension j + 1 the fibres of Z′ have
   dimension at most r − 2 + j.) The points of 𝒜′ at which 𝒜′ → R_ℂ/ℂv_Q has positive-dimensional
   fibre are mapped onto a countable union of analytic sets of dimension ≤ r − 2, and these meet
   ℝ^{r−1} in measure zero.
   * So by Lemma FBI we can suppose Re ρ ≡ 0 on 𝒪.
4. *Reality.* Then 2πiθ + ρ(θ̄)v_Q = 2πix(θ̄) with x real-analytic and real on 𝒪. Extend p, x
   holomorphically, and let p^*(θ̄) := conj p(conj θ̄) with values in the conjugate curve. Put
     y′ := 2πiκ′ + l(p), y″ := −2πiκ′ + l̄(p^*), so y″ = conj(y′) on 𝒪.
   (y′, 2πix) ∈ Z. Conjugation gives (y″, −2πix) ∈ Z̄, and by homogeneity (y″, 2πix) ∈ Z̄. Let 𝒱 be
   the Zariski closure of the germ of all (y′, y″, 2πix). The germ has dimension r − 1, as x
   determines θ̄. We have 𝒱 ⊆ Z ×_{R_ℂ} Z̄.
   * *Upper bound.* dim 𝒱 ≤ 2k + r − 4. Let Y be the closure of the image of 𝒱 in R_ℂ. It has
     codimension j ≤ 1, since it contains a germ of dimension r − 1. As Z dominates R_ℂ, the fibres
     of Z over a generic point of Y have dimension ≤ n − 2 − r = k − 2, if j = 0, and ≤ (n − 3) − (r
     − 1) = k − 2, if j = 1. So dim 𝒱 ≤ 2(k − 2) + r.
   * *Lower bound.* Let d ∈ {1, 2} be the rank of (p, p^*), and e the transcendence degree over ℂ of
     the 2k functions l(p), l̄(p^*). The fibres of the germ over (y′, y″) have dimension r − 1 − d.
     Fibre dimension is upper semicontinuous on 𝒱, so dim 𝒱 ≥ e + r − 1 − d.
   * *d = 2.* p and p^* are independent and W′ is free, so the 2k functions are linearly independent
     over ℚ modulo ℂ. By Ax's theorem, together with their exponentials they have transcendence
     degree ≥ 2k + 2; the exponentials have at most 2. So e = 2k and dim 𝒱 ≥ 2k + r − 3, a
     contradiction.
   * *d = 1.* Let m be the dimension of the space of (a, b) ∈ ℚ^{2k} with b·l̄(p^*) − a·l(p)
     constant. Since W′ is free, a ≠ 0 and b ≠ 0 for (a, b) ≠ 0 in this space. If m = 0, e ≥ 2k + 1
     − 2. If m ≥ 1, p^* is algebraic over p and e ≥ 2k − m + 1 − 1. So m = 0 or 1 give dim 𝒱 ≥ 2k +
     r − 3, a contradiction. So m ≥ 2, and a basis (a_i, b_i) has the a_i linearly independent, and
     the b_i. On 𝒪 we have p^* = conj p, and p(θ̄) runs through an arc Λ as d = 1. This is the first
     part of (RS).
5. *Invariance.* The germ of (y′, y″) lies in an affine space L given by the m relations b_i·y″ =
   a_i·y′ + const, of dimension 2k − m, and is Zariski dense in it, as e ≥ 2k − m. So for generic
   (y′, y″) ∈ L the fibre of 𝒱, of dimension ≥ r − 2, lies in Z_{y′} ∩ Z̄_{y″}. Both have pure
   dimension r − 2, so they have a common component. Fix a generic y′. Then y″ runs through a coset
   of V_b := {v : b_i·v = 0 ∀i}, and Z_{y′} has finitely many components, so one of them, E, lies in
   Z̄_{y″} for all y″ in this coset. So {(y″, z) : (y″ + v, z) ∈ Z̄ for all v ∈ V_b} contains a
   component of Z̄_{y″} for generic y″. It is closed and has dimension k + r − 2 = dim Z̄, so it is
   Z̄. V_b is defined over ℚ, so Z is invariant under V_b too. ∎

* **What is used.** Neither rotundity nor a condition on the singularities of X, C or W, nor that X
  is a complete intersection.
* **When (RS) fails.** (RS) does not hold for any Z if B has no arc along which two independent
  characters s′^{b_i} are, up to constants, conjugate to characters. For W′ defined over ℝ with real
  points it can hold, with a_i = b_i.
* **(RS) is necessary for the contacts, not for the theorem.** The proof shows more: if the number
  of exponential points is finite, every contact in general position satisfies conj(b_i·y₀′) =
  a_i·y₀′ + const for some such data. In part C of §4, W′ is real, but the contacts with κ′ ≠ 0 have
  Re ρ₀ ≠ 0.
* **What is left.** If π(X) is dense, some component Z of Z_∞ dominates N_ℂ. If it does not dominate
  R_ℂ, its image is a hypersurface cone {g = 0} ⊂ R_ℂ or has codimension 2. So the cones at infinity
  of the fibres X_{y′} have a component in a fixed hypersurface cone of R_ℂ. Under (PH) the image
  has codimension 2. Theorems FHM and ISL of `INTERMEDIATE_SCALES.md` and TLQ of `REAL_ZEROS.md`
  treat these cases.

## 4. Numerics [N]

`num/fixedk_check.py`, 50 digits, W = {(t, 1 + t, v, 1 + v, v − 2 + t)}, z₁ = y₁y₂/(2πi), z̃ = (z₂,
z₃), κ̃ = Kθ, K = 10, …, 10⁶.
* *Part A.* G = y₁z₂ − z₃ + y₂³ + 1, so G_δ depends on y′, as in (a). For κ′ = (0, 0) and (0, 2)
  Newton's method finds points with t → e^{θ₃/θ₂}, at distance ≍ 1/K.
* *Part B.* G = (y₁ + y₂ − 1)(z₂ + √2z₃) + y₁², so u = y₁ + y₂ − 1, as in (b). For κ′ = (0, 0) and
  (3, −3) the points tend to the solution of t(1 + t) = e, again at distance ≍ 1/K.

* *Part C.* X = {z₁ = y₁z₂ + y₂² + 1, z₃ = y₂z₂ + y₁³}, so Z_∞ = {z₁ = y₁z₂, z₃ = y₂z₂} dominates
  both factors, and the end v → 0, v_Q = (1, 0, 0). For three choices of (κ′, θ), K = 10, …, 10⁴,
  log v/K tends to the predicted ρ₀, Re ρ₀ < 0, and t to t₀, with errors roughly ≍ 1/K.

Part (c) of Theorem PHX was not tested, nor the dimension count of Theorem FBM.
