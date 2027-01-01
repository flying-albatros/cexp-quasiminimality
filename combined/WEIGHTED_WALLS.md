# Weighted contacts on a wall: the quotient theorem in case A, dim R ≥ 3

**State.** Setting: `STRUCTURE_QUOTIENT.md` §§4, 7, case A. X ⊆ ℂⁿ is irreducible and additively
free of dimension n − 2, W ⊆ (ℂ^×)ⁿ a free irreducible surface, R ∈ 𝓡_min(W), r = dim R, and X_e,
e > 1, the weighted initial cycles of X. All proofs are written out here and not checked by an
outside expert.
* §1. Lemma LVW: an algebraic function whose values at the lattice points of a cone stay close,
  modulo 2πi, to a finite set is a polynomial with rational coefficients plus a constant plus a
  decaying function. The proof uses van der Waerden's theorem.
* §2. **Theorem WW.** If some X_e has mass outside Re y = 0, X × W has infinitely many exponential
  points, unless X lies in a hypersurface {q·z = P(y′)} with q a rational covector on R and P a
  polynomial of degree ≥ 2.
* §3. What is left of Question QW: (i) X ⊆ {q·z = P(y′)}; (ii) all mass of all X_e on imaginary
  points, so that X_e has a real component.
* §4. Numerics: `num/wall_check.py`.

**Notation.** N is a rational complement of R, ℂⁿ = N_ℂ × R_ℂ, y = (y′, z), k = dim N = n − r. F′ =
{u_P} and F_R = {v_Q} are the fans of `POSITIVE_MASS.md` §5. T := T_{−F′} ⊗ T_{−F_R}. X_e is the
limit of δ_K^{−1}X, δ_K(y′, z) := (Ky′, K^ez), K → ∞. A *weight* is a degree for y′ ↦ cy′, z ↦ c^ez.
W̃ is a smooth projective model of W with normal crossings boundary and a morphism f: W̃ → B̄. Each
boundary curve D_j over P has a vector v_j = (m_ju_P, z_j), m_j ≥ 1; each horizontal one, D_Q, has
v_Q ∈ R. L₀ := (N ∩ ℤⁿ) ⊕ (R ∩ ℤⁿ), a subgroup of finite index of ℤⁿ.

*Changing N.* Another rational complement is the graph of a linear map A: N → R. It replaces z by z
− Ay′. As e > 1, this does not change X_e, F′ or F_R. We use this freedom below.

## 1. Values at lattice points

Let U be a ball in ℝ^{k₁} × ℝ^{k₂}, and 𝒦 := {(Kx₁, K^ex₂) : (x₁, x₂) ∈ U, K ≥ K₀} the corresponding
weighted cone. Consider functions f on 𝒦 with a convergent expansion
  (1) f(Kx₁, K^ex₂) = Σ_{i≥0}K^{ε_i}F_i(x₁, x₂), ε₀ > ε₁ > ⋯ in (1/N₀)ℤ,
with F_i real analytic and complex valued, converging with all derivatives uniformly on U for K ≥
K₀. Then F_i extends to a weighted homogeneous function of degree ε_i on the cone.

> **Lemma LVW (values close to a finite set) [P].** Let f be as in (1), L a lattice in ℝ^{k₁} ×
> ℝ^{k₂} that is the sum of lattices of the two factors, and Ω ⊆ ℂ^× finite. Suppose that e^{f(x)}
> has all its limit points in Ω, for x ∈ L ∩ 𝒦, |x| → ∞. Suppose also that the F_i with ε_i > 0 do
> not depend on x₂ if they are polynomials. Then f = P + c₀ + f₋, where P is a polynomial in x₁ with
> P(L′) ⊆ 2πiℤ for a sublattice L′ ⊆ L of finite index, e^{c₀} ∈ Ω, and f₋ is the sum of the terms
> with ε_i < 0.

*Proof.* Let Δ_dg(x) := g(x + d) − g(x). By van der Waerden's theorem, for every M there is an N_M
such that in every sequence of N_M points coloured with |Ω| colours there are M + 1 points of one
colour in arithmetic progression. Apply it to the points x₀ + sd, 0 ≤ s < N_M, x₀, d ∈ L, |x₀|
large, coloured by the element of Ω closest to e^f. So
  (2) for some 1 ≤ a ≤ N_M and some 0 ≤ s₀ < N_M, Δ_{ad}^Mf(x₀ + s₀d) ∈ 2πiℤ + o(1) for |x₀| → ∞,
as long as the points stay in 𝒦.
1. **The terms of positive degree are polynomials.** Otherwise let F_i, ε_i > 0, be the first one
   that is not. For each M some partial derivative of order M of F_i in the variables of x₁, or of
   x₂, does not vanish identically: a function that is a polynomial of bounded degree in x₁ and in
   x₂ separately is a polynomial. By polarisation there is d ∈ L in one of the two factors with
   ∂_d^MF_i ≢ 0. Take M > e·(1 + ε₀) larger than the degrees of F₀, …, F_{i−1}. Let ω ∈ {1, e} be
   the weight of the factor of d. Then Mω > ε_i. Put b := ⌊ϑK^{ω−ε_i/M}⌋, ϑ > 0 small. So b → ∞ and
   b/K^ω → 0. Apply (2) with bd for d, at points x₀ ∈ L with x₀ = (Kx₁, K^ex₂) + O(1) and
   ∂_d^MF_i(x₁, x₂) ≠ 0. F₀, …, F_{i−1} do not contribute. A term of degree ε contributes
   (ab)^MK^{ε−Mω}(∂_d^MF + o(1)). So the difference in (2) is a^Mϑ^M(∂_d^MF_i(x₁, x₂) + o(1)). For ϑ
   small it has absolute value < 1 for all a ≤ N_M, and its limit is not 0, a contradiction.
2. **Rational coefficients.** Let P be the sum of the terms of positive degree, a polynomial in x₁,
   and let M ≥ 1 be its degree, P_M its top form. Use (2) with d ∈ L in the first factor: Δ_{ad}^MP
   = a^MM!·P_M(d), and the terms of degree ≤ 0 contribute o(1). So D·P_M(d) ∈ 2πiℤ for all these d,
   D := (N_M!)^MM!. So P_M has coefficients in 2πiℚ in a basis of L, and P_M(D′L) ⊆ 2πiℤ for some D′
   ≥ 1. Replace L by D′L and f by f − P_M, which satisfies the same hypotheses. By induction on the
   degree we get L′ with P(L′) ⊆ 2πiℤ; constants are counted in F_i, ε_i = 0.
3. **The constant.** On L′ ∩ 𝒦, f = P + F_{i₀} + o(1), with F_{i₀} of degree 0. So e^{F_{i₀}} has
   values in the finite set Ω, as the points (x₁, x₂) of L′ ∩ 𝒦 are dense in U for K → ∞, and F_{i₀}
   is constant. ∎

## 2. Contacts on a wall

> **Theorem WW (weighted walls) [P].** Let n ≥ 4, X ⊆ ℂⁿ irreducible, additively free and of
> dimension n − 2, W ⊆ (ℂ^×)ⁿ a free irreducible surface, and R ∈ 𝓡_min(W). Suppose that for some
> rational e > 1 the measure T ∧ [X_e] charges {Re y ≠ 0}. Then X × W has infinitely many
> exponential points, or
>   (PH) X ⊆ {q·z = P(y′)} for some 0 ≠ q ∈ (R ∩ ℤⁿ)^* and a polynomial P of degree ≥ 2.

*Proof.* If the measure charges the product of two open rays, Lemma KZM(d) of `POSITIVE_MASS.md`
gives an isolated contact, and Proposition QC of `STRUCTURE_QUOTIENT.md` the points. Otherwise it
charges, for a component Z of X_e, one of the walls
  (I) Re y′ = 0, Re z ∈ −ℝ_{>0}v_Q, or (II) Re y′ ∈ −ℝ_{>0}u_P, Re z = 0.
Let v be v_Q or u_P, and π_v the projection modulo ℂv. Near the wall T is the pull-back under π_v of
a 1-dimensional current, with the rays −u_P of N in case (I) and the rays −v_Q of R in case (II).

**Step 0. The data.** As in Lemma MC(ii) of `POSITIVE_MASS.md`, the closure Y of π_v(Z) is a real
hypersurface, not invariant under all these rays, and there is an open set 𝒪 of real points of Y
such that over every ix, x ∈ 𝒪, there is a contact ζ ∈ Z on the wall at which Z is smooth and π_v|_Z
is étale onto the smooth part of Y. At x ∈ 𝒪 let ϱ(x) = (ϱ′, ϱ_R) be a real conormal of Y. We can
shrink 𝒪 so that
  (3) in case (I) ϱ′·u_P ≠ 0 for some P; in case (II) ϱ_R·v_Q ≠ 0 for some Q.
By balancing both signs occur among these numbers.
   * *A sheet of X.* δ_K^{−1}X is algebraic in (K^{−1/N₁}, y), for a suitable N₁, with limit X_e at
     K = ∞. Near ζ it is a finite cover of a ball in Z, by a linear projection to n − 2 coordinates.
     Off a proper analytic subset of Z its sheets are holomorphic in (K^{−1/N₁}, ·), after
     increasing N₁, and 𝒪 can be shrunk to avoid this subset. Let X̃_K be one of these sheets. It
     converges to Z near ζ with derivatives. So for K large (4) X̃_K = {H_K(ȳ) = 0, σ = S_K(ȳ)}, ȳ =
     π_v(y), σ the coordinate along v,
   with H_K, S_K holomorphic in (K^{−1/N₁}, ȳ), and H_∞ = 0 an equation of Y with differential ϱ(x)
   at ix. H_∞ can be taken with values in iℝ at the points ix′, x′ real, as Y is a real hypersurface
   at these points.
   * *Lattice points.* If y = 2πiκ + log s with κ ∈ L₀, s ∈ W and y ∈ X, then (y, s) is an
     exponential point. Below |y| → ∞, so there are infinitely many. For K → ∞ let κ = (κ′, κ_R) ∈
     L₀ run with δ_K^{−1}(2πκ̄) → x ∈ 𝒪; bars denote images modulo v.

**Step 1. Case (I): the equation.** Near a point b of D_Q off the other boundary curves, s =
t^{v_Q}g(t, b), and with t = e^{K^eσ}, Re σ → Re σ(ζ) < 0, the points of W have
     y′ = 2πiκ′ + l(b), z̄ = 2πiκ̄_R + log ḡ(b), up to O(e^{−cK^e}),
   where l is the logarithm of s′ on D_Q. The functions l, log ḡ live on the universal cover of D_Q°
   := D_Q ∖ (the other boundary curves). D_Q → B̄ is onto, so over each P there are punctures of
   D_Q°, with coordinate u, where l(b) = m·u_P log u + O(1), m ≥ 1. The equation σ = S_K(ȳ)
   determines σ; it remains to solve H_K = 0. Let c_K := K·H_K(δ_K^{−1}(2πiκ̄)). For b with |l(b)|,
   |log ḡ(b)| = O(T), 1 ≤ T = o(K),
     (5) K·H_K(ȳ) = c_K + ϱ′(x)·l(b) + o(T), as K·T/K^e = o(T).
   * *(Ia) c_K unbounded.* A change of κ′ by a bounded vector w changes c_K by 2πi ϱ′·w + o(1). So
     we can choose κ with Im c_K = O(1). Suppose |Re c_K| → ∞ on a sequence of such κ. Put T := |Re
     c_K| = o(K) and log u = Tω. By (5) T^{−1}KH_K → ±1 + mϱ′·u_Pω, locally uniformly in Re ω < 0.
     By (3) we can choose P so that the zero lies in Re ω < 0. By Rouché's theorem, in the variables
     (σ, ω), there are exponential points.
   * *(Ib) Re c_K bounded, and ϱ_R(x) ≠ 0 or ϱ′(x) ∉ ℝ·ℚ^k.* Then Im c_K can be given any value up
     to o(1), by changes of κ for which Re c_K changes by o(1): if ϱ_R ≠ 0, change κ̄_R by vectors
     of size O(K^{e−1}), which changes c_K in steps of size O(K^{1−e}); otherwise use the density of
     ϱ′·(N ∩ ℤⁿ) in ℝ. Along a subsequence Re c_K → c. The function Re ϱ′·l = ϱ′·log|s′| is harmonic
     on D_Q° and tends to +∞ and to −∞ at some punctures, by (3). So it takes the value −c at some
     b₀. Choose the imaginary part such that c_K + ϱ′·l(b₀) → 0. The function ϱ′·l is not constant,
     so b₀ is an isolated zero of the limit equation, and Rouché's theorem gives exponential points.
   * *(Ic)* Otherwise ϱ_R = 0 and ϱ′(x) ∈ ℝ·ℚ^k for all x ∈ 𝒪. By Baire's theorem and analyticity
     the direction of ϱ is constant, and Y = {q·y′ = 0} for a primitive q ∈ (N ∩ ℤⁿ)^*.

**Step 2. Case (II): the equation.** Near the fibre over P, with u = e^τ a coordinate at P, y′ =
τu_P + l₀ + 2πiκ′ up to O(e^{−cK}), l₀ constant, τ = Kσ, Re σ → Re σ(ζ) < 0. Here L₀ and the
coordinate τ are chosen with a complement of ℝu_P in N; l₀ is taken in it. Near a point b of D_j,
D_j over P, off the other boundary curves,
     z = (τ/m_j)z_j + log g_j(b) + 2πiκ_R up to O(e^{−cK}),
   and near a crossing of D_j with D_i log g_j(b) = ρ(z_i − (m_i/m_j)z_j) + O(1), ρ the logarithm of
   a coordinate, with m_i = 0, z_i = v_Q for D_i = D_Q. Let c_K := K^eH_K(δ_K^{−1}(2πiκ̄ + l₀)). If
   1 ≤ T = o(K^e) and z = 2πiκ_R + O(T), then
     (6) K^eH_K(ȳ) = c_K + ϱ_R(x)·(z − 2πiκ_R) + o(T), and τ = τ_K + o(T), τ_K the value of KS_K at
     the base point 2πiκ̄ + l₀: the differences are O(T²/K^e) + o(1)·T and O(KT/K^e). Also τ_K/K →
     σ(ζ). As τ = O(K), the condition on z holds near D_j for T ≥ K, and for smaller T if z_j = 0.
   * *(IIa) |Re c_K|/K unbounded.* As ϱ_R ≠ 0 we can choose κ_R with Im c_K = O(1). If T := |Re c_K|
     satisfies T/K → ∞ on a sequence, take a crossing of some D_j over P with D_Q, and ρ = Tω. Then
     T^{−1}K^eH_K → ±1 + ϱ_R·v_Qω, and with (3) and a suitable Q there is a zero with Re ω < 0, as
     in (Ia).
   * *(IIb) The scale K.* So suppose that Re c_K = O(K) for all κ with Im c_K = O(K). (A change of
     κ_R by O(K) changes Re c_K by o(K).) Along a subsequence Re c_K/K → γ. Let Γ be the graph with
     vertices the D_j over P at the points (Re σ(ζ)/m_j)z_j ∈ R, edges the crossings D_i ∩ D_j,
     drawn as segments, and rays in the direction −v_Q at the crossings with D_Q. Γ is connected,
     since the fibres of f are. The function φ(w) := ϱ_R·w is affine on each edge and ray, and takes
     all real values on Γ by (3). So there is a point w₀ with φ(w₀) = −γ near which φ is not
     constant.
     * If w₀ can be chosen in the interior of an edge or ray on which φ is not constant, put ρ = Kω
       at the crossing, and choose κ_R with Im c_K/K convergent. The limit of (6) for T = K is a
       linear equation for ω, with one solution, and its real part is the position of w₀ on the
       edge. So the logarithms of both coordinates at the crossing have negative real part of size ≍
       K, and Rouché's theorem gives exponential points.
     * Otherwise w₀ is a vertex D_j. *Change N* so that it contains v_j: then z_j = 0. The
       functional ϱ_R and Z do not change, and now γ = 0, that is, Re c_K = o(K). For the neighbours
       D_i of D_j, ϱ_R·z_i is not always 0, as φ is not constant near w₀. By the balancing
       Σ_iw_ijv_i ∈ ℝv_j both signs occur.
   * *(IIc) Below the scale K.* So z_j = 0, and near D_j z = 2πiκ_R + log g_j(b). (6) can be used
     with 1 ≤ T = O(K). Choose κ_R with Im c_K = O(1). If |Re c_K| → ∞ on a sequence, put T := |Re
     c_K| = o(K) and ρ = Tω at a crossing D_i ∩ D_j for which ϱ_R·z_i has the right sign: again
     there are exponential points. If Re c_K is bounded and ϱ_R(x) ∉ ℝ·ℚ^r, then bounded changes of
     κ_R give Im c_K any value up to o(1), and as in (Ib) we find points near some b₀ ∈ D_j°, D_j°
     := D_j ∖ (the other boundary curves); Re ϱ_R·log g_j is harmonic on D_j° and tends to ±∞ at
     punctures.
   * *(IId)* Otherwise ϱ_R(x) ∈ ℝ·ℚ^r for all x ∈ 𝒪, so as in (Ic) it is a multiple of a constant
     primitive q ∈ (R ∩ ℤⁿ)^*. Y is locally {q·z = A(ȳ′)}, as the derivative of A in the other
     coordinates of z is 0, with A homogeneous of degree e. There are finitely many D_j, so after
     shrinking 𝒪 we can use one D_j, hence one N, for a dense set of x ∈ 𝒪. *For this D_j, Re c_K =
     o(K) for all κ with Im c_K = O(1).* By (IIa) and (IIb) Re c_K = O(K) for all of them. c_K has
     an expansion in powers of K, so Re c_K/K → γ(x) for every sequence, with γ continuous; and γ =
     0 on a dense set. The condition on the neighbours D_i, that q·z_i is not always 0, does not
     depend on x.

**Step 3. The rational case.** Let q be as in (Ic) or (IId), and χ := s^q on D_Q° or D_j°. It is a
non-constant rational function without zeros or poles there: s^q has order 0 along D_Q in case (I),
and order q·z_j = 0 along D_j in case (II). It has zeros and poles at punctures, by (3). Let Ω ⊆ ℂ^×
be the finite set of values in ℂ^× that it omits. On the sheet δ_KX̃_K use the coordinates
     (I) (ỹ′, z̄), ỹ′ := y′ modulo a vector of N ∩ ℤⁿ on which q is not 0;
     (II) (ȳ′, z̃), z̃ := z modulo a vector of R ∩ ℤⁿ on which q is not 0.
   On it q·y is a function h of these coordinates, with an expansion (1) in weighted homogeneous
   functions, where y₁ stands for the coordinates of weight 1 and y₂ for those of weight e. In case
   (I) all degrees are < 1, as Y = {q·y′ = 0}. In case (II) the degree e part is A(ȳ′), and all
   others have degrees < e. So the terms of positive degree that are polynomials do not depend on
   the coordinates of weight e. An exponential point near D_Q or D_j is given by κ, b and σ with σ =
   S_K and
     (7) χ(b)(1 + O(e^{−cK})) = exp h(coordinates of y),
   where y₁ = 2πiκ₁ + ℓ₁(b), y₂ = 2πiκ₂ + ℓ₂(b), up to O(e^{−cK}). In case (II) ℓ₁ = l₀ is constant.
   Write h̄(κ) := h(2πiκ₁ + ℓ₁°, 2πiκ₂), with ℓ₁° := 0 in case (I) and l₀ in case (II); by Taylor's
   formula h̄ has an expansion (1) too. Every derivative of h in y₁ in case (I), and in y₂ in both
   cases, is O(K^{−η}), η > 0.
   * *The values of e^{h̄}.* If Re h̄ is unbounded on a sequence, we are in case (Ia), or in (IIc)
     with |Re c_K| → ∞ by the last remark of (IId), since c_K is h̄ up to a constant factor, a
     multiple of 2πi and an error that is o(1) relative to 1 + |Re c_K|. So e^{h̄(κ)} stays in a
     compact part of ℂ^×. If on a sequence it has a limit w* ∉ Ω, there is b₀ ∈ D_Q° or D_j° with
     χ(b₀) = w*. Near b₀ (7) is a small perturbation of χ(b) = w*, and we get exponential points. So
     we may suppose that all limit points of e^{h̄} lie in Ω, over an open set of x.
   * *Lemma LVW applies.* So h̄ = P + c₀ + h̄₋, P a polynomial in κ₁ with P(L′) ⊆ 2πiℤ, and w :=
     e^{c₀} ∈ Ω. In case (I) P = 0, as all degrees are < 1 and a polynomial has integral degrees in
     weight 1.
   * *h̄₋ ≠ 0.* Let K^{−ε}F, ε > 0, be its leading term. Since w ∈ ℂ^× is omitted on the open curve,
     it is the value of χ at a puncture b*, and χ = w(1 + βu^m(1 + O(u))), β ≠ 0, m ≥ 1, in a
     coordinate u; on W̃ near the crossing there is a further error O(e^{−cK}). Take κ ∈ L′ with
     F(x) ≠ 0. Put u = K^{−ε/m}ω. Then ℓ₁(b), ℓ₂(b) = O(log K), and h changes by O(K^{−ε−η}log K):
     in case (I) h = c₀ + h₋ has only the terms of h₋ to change, and in case (II) P does not depend
     on y₂, and y₁ does not change. So (7) becomes βω^m = F(x) + o(1), which has simple solutions ω
     ≠ 0. By Rouché's theorem there are exponential points.
   * *h̄₋ = 0.* Then q·y = h is a polynomial in y₁ on an open subset of X, hence on X. In case (I)
     q·y′ = c₀ on X, against freeness. In case (II) q·z = P̃(ȳ′), P̃ a polynomial. If its degree is
     ≤ 1, its linear part takes 2πiL′ to 2πiℤ, so it has rational coefficients, and X lies in a
     rational hyperplane, against freeness. So its degree is ≥ 2. In the original coordinates z
     changes by a linear function of y′, and (PH) holds. ∎

* **No hypothesis** on the multiplicity of X_e, on the cone C, or on rotundity is needed, and W need
  not be schön.
* **Case (I) has no exception.** So mass on Re y′ = 0, Re z ≠ 0 always gives points.
* **Why (PH) is an exception of the method.** If (PH) holds and s^q omits the value e^{P} at the
  fibre over P, there is no solution near this fibre. Then points have to come from other fibres,
  where l(p) is not constant modulo u_P, as in Theorem OVA of `STRUCTURE_QUOTIENT.md`.

## 3. What is left of case A

> **Corollary WWQ (case A) [P].** Let n ≥ 6, X ⊆ ℂⁿ a complete intersection of dimension n − 2 whose
> cone C is generically reduced, W ⊆ (ℂ^×)ⁿ a schön surface, X × W free and rotund. If X × W has
> only finitely many exponential points, then C = π^{−1}(D) for one R ∈ 𝓡_min(W), 3 ≤ dim R ≤ n − 3,
> π(X) is dense, and
> * (i) X ⊆ {q·z = P(y′)} as in (PH), or
> * (ii) for every e > 1 the mass T ∧ [X_e] lies on iℝⁿ, and for some e₁ it is not 0. Then X_{e₁}
>   has a component whose real points are Zariski dense.

*Proof.* Theorem STQ of `STRUCTURE_QUOTIENT.md`, Theorem WW, and Proposition MWC of
`PRODUCT_MASS.md`. The mass charges no set of zero (n − 2)-dimensional measure (Lemma KZM(c)), so in
(ii) some component Z has Z ∩ iℝⁿ of dimension n − 2, and its real points, up to the factor i, are
Zariski dense. Here the map ζ ↦ iζ is replaced by (y′, z) ↦ (iy′, iz); *real* means that Z ∩ iℝⁿ is
Zariski dense in Z. ∎

* **On (i).** In (PH) the equation q·z = P(y′) has one unknown less. On the fibre of W over p it
  reads s_R^q = e^{P(2πiκ′ + l(p))}. It determines finitely many points of the fibre curve for each
  p, and the second equation of X has to be solved by the choice of p. A combination of Theorems OVA
  and QA is needed.
* **On (ii).** Here two equations have to be solved near a real point of X_{e₁}, for the two scales
  K and K^{e₁}. For a real component of C this is Theorem RC of `STRUCTURE_QUOTIENT.md`, whose
  global input is that L·log|s| is onto ℝ² (Lemma AS). For dim R = 2 it is step 2 of Theorem QA.

## 4. Numerics [N]

`num/wall_check.py` tests case (II) with n = 5, k = 2, r = 3, W = {(t, 1 + t, v, 1 + v, v − 2 + t)},
P: t = 0, and X = {y₁ = iy₂ + z₃/y₂, q·z = cy₂²/(2πi) + a·iy₂ + b/y₂ + d}, e = 2. Newton's method,
started at the solution of the limit equation, converges for K = 3, 10, 30, 100, with residuals
below 10^{−60}, and log|t| ≈ −5.95K, in each of these cases:
* q = (1, √2, 0), a = 0, as in (IIc): v tends to a finite limit;
* the same with a = ±0.3, as in (IIb): log|v| grows linearly in K, with the sign of −a;
* q = (1, 0, 0), e^d = −2, attained by χ = v: v → −2;
* q = (0, 1, 0), e^d = 1, omitted by χ = 1 + v, with the decaying term b/y₂: |v| ≈ 1/(2πK), as in
  step 3.

Not tested: case (I), the intermediate scales with non-integral exponents, and Lemma LVW.
