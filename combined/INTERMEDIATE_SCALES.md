# Case A: multiple components of the limit cycle, and scales K^{1−β}

**State.** Setting and notation of `REAL_ZEROS.md`: X ⊆ ℂⁿ irreducible, additively free, of
dimension n − 2, π(X) dense, W a free irreducible surface, R ∈ 𝓡_min(W), k = n − r ≥ 2, r = dim R ≥
3, and Z_∞ the limit of {(y′, z/K)}. Nothing else is assumed. All proofs are written out here and
not checked by an outside expert.
* §1. **Theorem FHM.** Every component of Z_∞ over a hypersurface cone {g = 0} gives points,
  whatever its multiplicity, except for one rational linear configuration (O).
* §2. **Theorem ISL.** A component N_ℂ × Y, Y real, gives points if on some branch the first
  y′-dependent term has size K^{1−β}, β < 1, with two exceptions. No growth in y′ is needed.
* §3. What is left of Question QW. It is not settled.
* §4. Numerics: `num/interscale_check.py`.

*Branches.* Let Z be a component of Z_∞, of any multiplicity, ε = 1/K, and 𝒳 the closure of {(y′, ζ,
ε) : (y′, ζ/ε) ∈ X}. Its normalisation is smooth at the generic points over Z, and ε vanishes there
to some order M. So over an open part of Z the variety 𝒳 is a union of branches
     (1) Φ_i⁰(y′, ζ) = Σ_{β>0} ε^βc_{iβ}(y′, ζ), i = 1, 2, β ∈ M^{−1}ℤ, ε^{1/M} > 0 for ε > 0,
   Φ_i⁰ equations of Z and c_{iβ} algebraic functions on Z. In (1) only z matters, not z and K
   separately. So if Φ_i⁰ is homogeneous of degree d_i in ζ, c_{iβ}(y′, λζ) = λ^{d_i−β}c_{iβ}(y′,
   ζ), λ > 0.

*Size of the corrections.* Let θ ∈ ℝ^r, Φ⁰ an equation in ζ alone with d(Φ⁰)(2πiθ) = (2πi)^{d−1}a, a
∈ ℝ^r, and z = 2πiκ + log s_R with κ/K near θ. Dividing (1) by (2πi)^{d−1}ε we get
     (2) a·log s_R + 2πiT(κ) = Λ(κ, y′) + o(1 + |log s_R|), Λ := Σ_{β≤1}K^{1−β}ĉ_β(y′), ĉ_β :=
     (2πi)^{1−d}c_β(y′, 2πiκ/K), T(κ) ∈ ℝ,
   if |log s_R| = o(K) and κ/K → θ. *The imaginary part of Λ can be made bounded:* T, as a function
   of κ/K ∈ ℝ^r, has the non-zero differential Ka at θ, and Im Λ = o(K) has a smaller one. So there
   are κ ∈ ℤ^r, κ/K → θ, with 2πT(κ) = Im Λ + O(1), and we replace Λ by Λ − 2πiT(κ). If the equation
   is linear with a ∈ ℤ^r primitive, T(κ) = a·κ ∈ ℤ and e^Λ is unchanged. In the following Λ is
   normalised in this way. T changes by a·η + o(1) if κ is replaced by κ + η, η ∈ ℤ^r bounded, and Λ
   by o(1).

*Solving one equation on W_p.* Let 0 ≠ a ∈ ℝ^r. Σ_Qm_Qa·v_Q = 0 and not all a·v_Q vanish.
* (S1) If Re Λ → ±∞, a·log s_R(q) = Λ has a solution with q near an end Q, a·v_Q of the sign
  opposite to that of Re Λ, and |log s_R(q)| = O(|Re Λ|), as Im Λ = O(1): log s_R = σv_Q + O(1), σ =
  (Λ + O(1))/a·v_Q, Re σ → −∞. The derivative in σ is a·v_Q, so the solution is stable under
  perturbations o(1 + |σ|) = o(|Re Λ|).
* (S2) If Re Λ is bounded, there is q₀ with a·log|s_R(q₀)| = Re Λ. If a ∉ ℝ·ℚ^r, a(ℤ^r) is dense in
  ℝ, and a change of κ by a bounded vector corrects the imaginary part up to o(1).
* (S3) If Re Λ is bounded and a ∈ ℤ^r primitive, the equation is s_R^a(q) = e^Λ. It is solvable if
  e^Λ stays away from the finitely many values ω_i(p) that s_R^a omits on W_p.

## 1. Components over a hypersurface cone, any multiplicity

> **Theorem FHM (fixed hypersurface cone, any multiplicity) [P].** Let Z be a component of Z_∞ that
> dominates N_ℂ and whose image in R_ℂ has the closure {g = 0}, g an irreducible form. Then X × W
> has infinitely many exponential points, unless
> * (O) g = q·z, q ∈ ℤ^r primitive, and on every branch (1) of 𝒳 at Z, c_β = 0 for β < 1 and c₁ =
>   ρ·y′ + c on Z, ρ ∈ ℚ^k, c ∈ ℂ, where c_β are the coefficients for g.

*Proof.* If g(θ + xv_Q) has a non-real root for some θ ∈ ℝ^r and Q, this is Theorem FBH(a).
Otherwise g is real, and {g = 0} ∩ ℝ^r has dimension r − 1 (step 3 there). Let θ be a generic point
of it, a = ∇g(θ), and (κ′, p₀) as in step 1 there, for z = 2πiθ: h(y₀′, 2πiθ) = 0, y₀′ := 2πiκ′ +
l(p₀), h a second equation of Z, and (y₀′, 2πiθ) is a generic point of Z where (1) holds.
1. *The second equation.* Let κ ∈ ℤ^r, κ/K → θ with T(κ) bounded, and |log s_R| = o(K). The equation
   for h is h(y′, 2πiθ) = o(1) on y′ = 2πiκ′ + l(p). Its solution is p = p₀ + o(1), and it depends
   on log s_R only through terms O(|log s_R|/K). So in (2), Λ = Λ(κ) + o(1 + |log s_R|) with Λ(κ)
   independent of q. By (S1) and (S2) the two equations have common solutions, isolated for the
   reasons given there, and hence exponential points for K → ∞, if Re Λ(κ) is unbounded along a
   sequence, or if a ∉ ℝ·ℚ^r. The latter holds for generic θ if g is not rational linear.
2. *g = q·z.* Here a = q, T = q·κ ∈ ℤ and the equation is s_R^q = e^Λ. Suppose c_β ≢ 0 on Z for some
   β < 1, and let β be the smallest one. If Re ĉ_β ≠ 0 for some choice of (θ, κ′, p₀), Re Λ(κ) is
   unbounded, and (S1) applies. Otherwise ĉ_β(y₀′) ∈ iℝ ∖ 0 for generic θ. We can suppose Re Λ(κ)
   bounded on all sequences κ with κ/|κ| near a given direction. Let κ run through κ₁, κ₁ + η, κ₁ +
   2η, …, q·η = 0, η close to the direction of θ. By homogeneity, Im Λ(κ) ~ |κ|^{1−β}·const in this
   direction; before the normalisation it is unbounded, and its steps are O(|κ|^{−β}). So e^{iIm
   Λ(κ)} comes arbitrarily close to every point of the unit circle for arbitrarily large κ. p₀
   changes by o(1) while Im Λ changes by 2π. So we can choose κ such that e^{Λ(κ)} stays away from
   the finitely many ω_i(p₀), and (S3) applies.
3. *Only c₁.* If c_β = 0 for all β < 1, then Λ = c₁(y₀′, 2πiθ) + o(1) on this branch. Step 6 of the
   proof of Theorem FBH applies to the algebraic function c₁ in place of −φ, and gives points unless
   c₁ = ρ·y′ + c. ∎

* Theorem FBH(b), (c) is the case of multiplicity one.

## 2. Components N_ℂ × Y: the first y′-dependent term at an intermediate scale

Let Z = N_ℂ × Y be a component of Z_∞ of any multiplicity, Y an irreducible real cone of dimension r
− 2, with local equations Φ₁⁰, Φ₂⁰ in ζ that are real forms, or real analytic and homogeneous. For θ
∈ Y ∩ ℝ^r generic let a₁, a₂ be as in (2) and 𝖠 = 𝖠_θ their span. For b = Σx_ia_i ∈ 𝖠 put ĉ_{bβ} :=
Σx_iĉ_{iβ}. Fix a branch (1). Let β₀ be the smallest β such that ĉ_{·β₀}(y′) = (ĉ_{1β₀}, ĉ_{2β₀}) is
not constant in y′, for generic θ. Continuation in y′ leaves ĉ_{iβ}, β < β₀, unchanged and permutes
the sheets c^{(j)} of ĉ_{·β₀}.

> **Lemma CRO (crossings) [P].** Let c: ℂ^k → ℂ² be a non-constant algebraic function with sheets
> c^{(j)}, and w_Q := −(a₁·v_Q, a₂·v_Q). Let B₁ ⊂ B be finite. Then one of the following holds.
> * (a) For some κ′, j and p₁ ∈ B̃ over B ∖ B₁, Re c^{(j)}(2πiκ′ + l(p)) lies at p₁ on an open ray
>   ℝ_{>0}w_Q and crosses it transversally.
> * (b) For some κ′, j there is an arc Λ ⊂ B̃ over B ∖ B₁ with Re c^{(j)}(2πiκ′ + l(p)) = 0 on Λ,
>   and c^{(j)}(2πiκ′ + l(p)) is not constant.
> * (c) The symmetric functions σ_l^λ of the λ·c^{(j)} have degree ≤ 0, and every component of their
>   polar divisor is {a·y′ = c₀} with a ∈ ℤ^k primitive such that s′^a omits the value e^{c₀} on B.

*Proof.* Let h_S be as in §2 of `REAL_ZEROS.md`: max_{λ∈S}λ·x on ℝ² with corner locus the rays w_Q
and int conv S ≠ ∅. Suppose that (a) and (b) do not hold. Then ψ_j := h_S(Re c^{(j)}) is harmonic on
B̃, as a function of p and for every κ′, near every p off the branch points and poles and B₁: where
two of the functions λ·Re c^{(j)} are equal and maximal, either Re c^{(j)} ≠ 0 lies on a ray and
crosses it, or it is 0. The first is excluded, up to isolated points, and by (b) the second occurs
only at isolated points, which are removable as ψ_j is continuous.
1. *Positive degree.* Let e := max deg(σ_l^λ)/l > 0, and let A_j be the sheets of the top parts, as
   in §4.1 of `STRUCTURE_QUOTIENT.md`. For every admissible sequence k_l, K_l, T_l the functions
   𝔪_l^{−1}(ψ_j(2πik_l + l(p)) − m_l), 𝔪_l = K_l^{e−1}T_l, are harmonic, and so are their locally
   uniform limits. This is the conclusion of Lemma LBT for the functions f_λ of its statement, here
   for all e > 0: there are no functions a_λ that would have to be small against 𝔪_l. Steps 1–5 of
   the proof of Theorem QA use only this conclusion and e > 0. They give A_j ≡ 0 for all j, a
   contradiction.
2. *Degree ≤ 0.* If all σ_l^λ are polynomials of degree ≤ 0, c is constant. So there is a polar
   divisor. Let D be a component of it that is not as in (c). There are κ′ and p₀ ∈ B̃ such that y₀′
   := 2πiκ′ + l(p₀) is a generic point of D, that is outside a given proper closed subset: by
   Theorem PCZ and Corollary PCZ₁ of `DENSITY_CURVE.md` if D is not a rational hyperplane, and
   otherwise because e^{c₀} is a value of s′^a on B, which fixes p₀ and a·κ′ and leaves a
   Zariski-dense set of points of D, as k ≥ 2. p₀ may lie over B₁, as we only use a punctured
   neighbourhood of it. Let D = {q = 0} near y₀′, and α > 0 the maximal pole order, c^{(j)} =
   c_jq^{−α}(1 + o(1)) for the sheets of this order, c_j ∈ ℂ² ∖ 0, including all branches of q^{−α}.
   q(2πiκ′ + l(p)) has an isolated zero at p₀, of order m ≥ 1. After subtraction of a linear
   function we can suppose h_S ≥ ε₀|·|, ε₀ > 0. Σ_jψ_j is harmonic near p₀ off p₀. Put q = ϵω, ϵ
   → 0. Then ϵ^αΣψ_j → G(ω) := Σ_jh_S(Re(c_jω^{−α})) on ℂ^×, if m = 1, and on its m-fold cover else.
   G is harmonic, ≥ 0, homogeneous of degree −α and not 0. G(e^x) is a positive harmonic function on
   ℂ, hence constant, a contradiction to the homogeneity. ∎

> **Theorem ISL (intermediate scales) [P].** In this situation suppose that β₀ < 1 and
> * (R) for β < β₀ and θ ∈ Y ∩ ℝ^r near a given point, ĉ_{iβ} ∈ iℝ.
>
> Then X × W has infinitely many exponential points, unless one of the following holds for generic
> θ.
> * (E1′) There is 0 ≠ b ∈ 𝖠_θ ∩ ℚ^r with ĉ_{bβ} constant in y′ for all β < 1, and ĉ_{b1} = ρ·y′ +
>   c, ρ ∈ ℚ^k.
> * (E3) ĉ_{·β₀} satisfies (c) of Lemma CRO.

*Proof.* Apply Lemma CRO to c := ĉ_{·β₀}, B₁ containing the points over which something degenerates,
and put 𝔪 := K^{1−β₀}. By (R) the equations Φ_i⁰ = Σ_{β<β₀}ε^βc_{iβ} have real solutions ζ = 2πiΘ, Θ
∈ ℝ^r near θ, of dimension r − 2, and we can also prescribe a real perturbation of size ε^{β₀}. So
for every x ∈ ℝ² there are κ ∈ ℤ^r, κ/K → θ, such that (2) for a₁, a₂ becomes
     (3) a_i·log s_R = 𝔪(c_i(y′) − 2πix_i) + Λ_i′ + O(1) + o(1 + |log s_R|), Λ′ := the terms with β₀
     < β ≤ 1, Λ′ = o(𝔪),
   for |log s_R| = O(𝔪). O(1) is an imaginary constant that depends on κ. κ can be changed by
   bounded vectors without changing x in the limit.
1. *Case (a) of Lemma CRO.* Choose a basis b₁, b₂ of 𝖠 with b₁·v_Q = 0, b₂·v_Q ≠ 0. At p₁ we have Re
   c_{b₁} = 0, c_{b₁} is not constant, and Re c_{b₂}/b₂·v_Q < 0. Let x be such that 2πix_{b₁} =
   c_{b₁} at p₁. Divide the equation for b₁ by 𝔪. Near Q, b₁·log s_R = O(1), so it converges to
   c_{b₁}(y′(p)) = 2πix_{b₁}, with an isolated zero at p₁. The equation for b₂ gives σ ~ 𝔪(c_{b₂} −
   2πix_{b₂})/b₂·v_Q, Re σ → −∞. Rouché's theorem in (p, σ/𝔪) gives exponential points for all large
   K.
2. *Case (b).* At a generic p₁ ∈ Λ choose a₁ with c₁′(p₁) ≠ 0, derivatives in p. Then c₂′/c₁′ is
   real at p₁, and b(p₁) := a₂ − (c₂′/c₁′)a₁ ∈ 𝖠 ∖ 0. Take x with 2πix = c(y′(p₁)). For |log s_R| =
   o(𝔪), the equation for a₁ gives p − p₁ = O((1 + |log s_R| + |Λ′|)/𝔪) = o(1). The equation for
   b(p₁) becomes
     (4) b·log s_R = Λ_b′(y′(p₁)) + imaginary constant + o(1 + |log s_R| + |Λ′|),
   as the linear terms in p − p₁ cancel.
   * *b(p₁) does not have constant rational direction on Λ.* Then we choose p₁ with b(p₁) ∉ ℝ·ℚ^r.
     More precisely, the error in (4) is made o(1 + |log s_R|) by taking for p₁ the exact solution
     of the equation for a₁ without log s_R, and for b the corresponding exact slope. Then p₁ still
     can be chosen so that b is irrational in the limit. Now (S1) or (S2) gives solutions, with (S2)
     for the imaginary part by the choice of κ.
   * *b(p₁) ∈ ℝb^*, b^* ∈ ℤ^r primitive, on Λ.* Then c_{b^*}(y′) has derivative 0 along the curve,
     so it is constant on ℂ^k by (Ax1). For b^* the linear equation b^*·ζ is exact if Φ_i⁰ is
     replaced by its combination that vanishes to first order with b^*; as b^* has countably many
     possibilities, it does not depend on θ, and b^*·ζ = 0 on Y. So T = b^*·κ ∈ ℤ, and the equation
     is s_R^{b^*} = e^{Λ^*}, Λ^* := Λ_{b^*}(κ, y′(p)). As we exclude (E1′), there is a smallest β^*
     ∈ (β₀, 1] with ĉ_{b^*β^*} not constant in y′, and if β^* = 1 it is not of the form ρ·y′ + c.
     The equation for a₁ determines p from κ and q, p = p₁(κ) + O(|log s_R|/𝔪) + o(1).
     * If Re Λ^*(κ, p₁(κ)) is unbounded for a sequence of κ, use (S1). Here |Λ^*| = o(𝔪) after
       removal of its imaginary constant part.
     * Otherwise let β^* < 1. When κ changes by bounded vectors with b^*·η = 0, p₁(κ) moves along Λ
       in steps O(𝔪^{−1}), and Λ^* changes in steps O(K^{1−β^*}𝔪^{−1}) + o(1) = o(1), by K^{1−β^*}
       times a non-constant function of p₁ in all. Its real part is bounded, so its imaginary part
       runs through intervals of unbounded length. So e^{Λ^*} can be kept away from the values
       ω_i(p₁), and (S3) applies.
     * Let β^* = 1. Along a subsequence Λ^* = ĉ_{b^*1}(y′(p₁)) + C + o(1), C independent of p₁.
       ĉ_{b^*1}(2πiκ′ + l(p)) + C ≡ log ω_i(p) + 2πij on an arc would give ĉ_{b^*1} = ρ·y′ + const
       by (Ax2) and (Ax1). So for generic p₁ ∈ Λ (S3) applies.

   In all cases the solution is isolated and stable, and Rouché's theorem gives exponential points
   with |z| ≍ K for a sequence K → ∞. ∎

> **Corollary MZP (case (PH), multiple real factors) [P].** Let X = {q·z = P(y′), G(y′, z̃) = 0},
> deg P ≥ 2, G_δ = u(y′)g₀(z̃), as in `FIXED_BASE.md`. Let S be an irreducible real factor of g₀ of
> multiplicity m ≥ 2 whose real zero set has dimension r − 2. If G_{δ−1}(y′, θ)/u(y′) is not
> constant in y′ for generic real θ with S(θ) = 0, X × W has infinitely many exponential points, or
> this function has degree ≤ 0 in y′ and all its poles are on hyperplanes as in Lemma CRO(c).

*Proof.* Y = {q·z = S(z̃) = 0}. The equations are ζ₁ = εP(y′) and S^m = −εG_{δ−1}/(u·g₀S^{−m}) +
O(ε²) + O(εS). So S = ε^{1/m}c(y′, ζ)(1 + …), where c^m is not constant in y′. So β₀ = 1/m < 1, and
(R) is empty. In (E1′), ĉ_{bβ₀} constant implies b ∈ ℚq, and ĉ_{q1} = P is not linear. So only (E3)
is left. ∎

## 3. What is left of Question QW

By Theorems FBM, FHM, TLQ and ISL we can suppose that each component Z of Z_∞ that dominates N_ℂ is
of one of the following kinds:
1. Z dominates R_ℂ, and the real symmetry (RS) of Theorem FBM holds;
2. Z lies over a rational hyperplane {q·z = 0}, with (O): to first order X satisfies q·z = ρ·y′ + c
   there;
3. Z = N_ℂ × Y with codim Y = 2, and on every branch
   * Y is not real, or (R) fails: no lattice direction of R_ℂ is an asymptotic direction of the
     branch; or
   * the first y′-dependent term has β₀ > 1, or β₀ = 1 with at most linear growth in y′, or β₀ = 1
     with non-zero constant terms for some β < 1 or several branches, where Theorem TLQ was not
     proved; or
   * one of the rational exceptions (E1), (E2), (E1′), (E3) holds.

* **No lattice direction.** X = {z₁ = P(y′), z₂ + iz₃ = H(y′)}: every exponential point has y′ → ∞.
  This is the main gap. Only Theorem WW applies, when there is mass off iℝⁿ.
* **Slow terms.** If β₀ > 1, or the growth is at most linear, one can let y′ tend to infinity
  together with K so that the y′-dependent terms become large. This leads to Lemma CRO with the top
  parts of the c_{iβ}, for the Newton polygon of (1) in (ε, |y′|). It is not carried out.
* **Rational exceptions.** They prescribe to first order the value of a character of W, and the next
  term of the expansion decides.

## 4. Numerics [N]

`num/interscale_check.py`, 60 digits, W = {(t, 1 + t, v, 1 + v, v − 2 + t)}.
* *Part A (Theorem ISL, case (b)).* X = {z₁ = y₁y₂/(2πi), z₂² = y₁z₃ + y₂}, β₀ = 1/2, κ₃ = K, κ₂ =
  x√K rounded. The prediction is t → e^{2πix²}, |t| = 1, for every real x, and v → e^{P(y′)} there.
  For four values of x and K = 10⁴, …, 10¹⁶, Newton's method converges and √K·|t − e^{2πix²}| tends
  to a constant.
* *Part B (Theorem FHM).* X = {z₁ = y₁z₃, z₂² = y₂z₃}, double over {z₂ = 0}. For x = 1, −2 and both
  signs of the root, K = 10³, …, 10⁹, there are points with t → e^x and log s₂/√K → ±(2πiy₂)^{1/2},
  so s₂ → ∞ or 0 as in (S1).

Case (a) of Lemma CRO, the cases with rational b^*, and steps 2, 3 of Theorem FHM were not tested.
