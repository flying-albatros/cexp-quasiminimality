# Case A: translation limits of X along real directions of the fibre

**State.** X ⊆ ℂⁿ is irreducible and additively free of dimension n − 2, W ⊆ (ℂ^×)ⁿ a free
irreducible surface, R ∈ 𝓡_min(W), π(X) dense (case A), k = n − r ≥ 2, r = dim R ≥ 3. Notation of
`FIXED_BASE.md`; Z_∞ is the limit of {(y′, z/K) : (y′, z) ∈ X}. Nothing else is assumed on X, C or
W. All proofs are written out here and not checked by an outside expert.
* §1. **Theorem FBH.** A component of Z_∞ over a hypersurface cone {g = 0} of R_ℂ gives points if g
  is not real hyperbolic, or if it has multiplicity one, with one exception (O).
* §2. Lemma TRP: a real equation on a family of curves without solutions makes a tropical function
  harmonic.
* §3. **Theorem TLQ.** A component N_ℂ × Y of multiplicity one, Y real of codimension 2, gives
  points if the first-order function φ_θ grows faster than linearly in y′, with two exceptions.
* §4. Consequences for Question QW. It is not settled.
* §5. Numerics: `num/realzero_check.py`.

*First-order functions.* Let Z be a component of Z_∞ of multiplicity one, and ε = 1/K. The closure
of {(y′, ζ, ε) : (y′, ζ/ε) ∈ X} is flat over the ε-line. Off a proper closed subset of Z its fibre
at ε = 0 is smooth and reduced. There the closure has equations Φ_i = Φ_i⁰(y′, ζ) + εφ_i(y′, ζ) +
O(ε²), i = 1, 2, where Φ_i⁰ are local equations of Z.

*Lattice points.* For θ ∈ ℝ^r there are K_l → ∞ and κ_l ∈ ℤ^r with κ_l − K_lθ → 0 (Dirichlet). For a
∈ ℝ^r with a·θ = 0, and η ∈ ℤ^r, a·(κ_l + η) → a·η. So if 𝖺: ℝ^r → ℝ^j is linear and 𝖺(θ) = 0, every
τ in the closure of 𝖺(ℤ^r) is a limit of 𝖺(κ_l′), with κ_l′ ∈ ℤ^r at a bounded distance from K_lθ.

## 1. Components over a hypersurface cone

> **Theorem FBH (fixed hypersurface cone) [P].** Let Z be a component of Z_∞ that dominates N_ℂ and
> whose image in R_ℂ has the closure {g = 0}, g an irreducible form. Then X × W has infinitely many
> exponential points in each of the following cases.
> * (a) For some puncture Q of the fibre curve and some θ ∈ ℝ^r, the polynomial g(θ + xv_Q) ≢ 0 in x
>   has a non-real root.
> * (b) Z has multiplicity one in Z_∞, and g is not a multiple of a rational linear form.
> * (c) Z has multiplicity one in Z_∞, g = q·z with q ∈ ℤ^r primitive, and not (O): the first-order
>   function φ of the equation g satisfies φ = ρ·y′ + c on Z, ρ ∈ ℚ^k, c ∈ ℂ.

*Proof.* dim Z = k + r − 2, so for generic z ∈ {g = 0} the fibre H_z := {y′ : (y′, z) ∈ Z} is a
hypersurface in ℂ^k.
1. *Points of the base.* Let z = z(ϑ) ∈ {g = 0} depend real-analytically on ϑ in an open set of some
   ℝ^j, with Zariski-dense image, and let 𝒟 ⊂ Z be closed and proper and B₁ ⊂ B finite. *Claim:* for
   generic ϑ there are κ′ and p₀ over B ∖ B₁ with y₀′ := 2πiκ′ + l(p₀) ∈ H_z and (y₀′, z) ∉ 𝒟. If a
   component of some H_z, ϑ generic, is not a rational hyperplane, this is Theorem PCZ or Corollary
   PCZ₁ of `DENSITY_CURVE.md`. Otherwise there is, as in step (a2) of Theorem PHX, a component {a·y′
   = c(z)}, a ∈ ℤ^k primitive. c is not constant, as otherwise Z = {a·y′ = c, g = 0} would not
   dominate N_ℂ. So for generic ϑ, s′^a takes the value e^{c(z)} over B ∖ B₁; this fixes a·κ′, and
   the points y₀′ are Zariski dense in the hyperplane, as k ≥ 2.
   * {y′ : {y′} × {g = 0} ⊆ Z} has codimension ≥ 2 in ℂ^k, as Z is not a product with {g = 0}. We
     put its preimage into 𝒟. So p₀, continued in ϑ, is not constant.
2. **(a).** Non-real roots persist, so there is an open set of θ ∈ ℝ^r with a root x₀(θ), Im x₀ ≠ 0.
   The points z = 2πi(θ + x₀v_Q) are Zariski dense in {g = 0}, since complex θ near the given ones,
   modulo v_Q, give an open subset. Apply step 1. Then (κ′, p₀, θ, ρ₀ = 2πix₀, Q) is a contact in
   the sense of `FIXED_BASE.md` §3, and Re ρ₀ ≠ 0. On Z it is isolated: ρ is determined up to
   finitely many choices by g, and then p by H_z and (Ax1). For the other components of Z_∞ use step
   3 of the proof of Theorem FBM: for almost every θ the contact is isolated in |Z_∞|, as p₀(θ) is
   not constant. Lemma FBI gives the points.
3. **(b), (c): the real part.** Suppose (a) does not apply. The v_Q span R, so there is Q with g not
   invariant under v_Q, and for θ ∈ ℝ^r all roots of g(θ + xv_Q) are real. So g is real up to a
   factor, and {g = 0} ∩ ℝ^r has dimension r − 1. In (c) this is clear. Let θ be a generic point of
   it, a := ∇g(θ) ∈ ℝ^r ∖ 0. a·θ = 0 by Euler's formula. Apply step 1 with z = 2πiθ, 𝒟 containing
   the points where the equations Φ_i are not as above. So near (y₀′, 2πiθ)
     Φ₁ = g(ζ) + εφ(y′, ζ) + O(ε²), Φ₂ = h(y′, ζ) + O(ε),
   and h(2πiκ′ + l(p), 2πiθ) has an isolated zero at p₀. Put δ := deg g, c₀ := (2πi)^{1−δ}φ(y₀′,
   2πiθ).
4. *The limit equation.* Let κ_l′ ∈ ℤ^r be at bounded distance from K_lθ with a·κ_l′ → τ. On W near
   a point (p₀, q₀), q₀ ∈ W_{p₀}, put y′ = 2πiκ′ + l(p), z = 2πiκ_l′ + log s_R(p, q). Then K_lΦ₁ and
   Φ₂ converge to
     (2πi)^{δ−1}(a·log s_R(p, q) + 2πiτ) + φ(y′, 2πiθ) and h(y′, 2πiθ).
   a·log s_R is not constant on a component of W_{p₀}, as its ends Q have a·v_Q ≠ 0 for some Q
   (Lemma FPₙ(a)). So if a·log s_R(p₀, q₀) = −c₀ − 2πiτ, then (p₀, q₀) is an isolated zero of the
   limit, and Rouché's theorem gives exponential points with |z| ≍ K_l for all large l.
5. **(b).** Σ_Qm_Qa·v_Q = 0 on a component of W_{p₀}, and not all a·v_Q vanish. So a·log|s_R| tends
   to +∞ at one end and to −∞ at another, and it takes the value −Re c₀ at some q₀. As g is not
   rational linear, and θ is generic, a ∉ ℝ·ℚ^r (otherwise ∇g would have constant direction on {g =
   0}). So a(ℤ^r) is dense in ℝ, and every τ ∈ ℝ is allowed.
6. **(c).** Now a = q, δ = 1, and τ = 0 is allowed. The equation is s_R^q(p₀, q₀) = e^{−φ(y₀′,
   2πiθ)}. It has a solution unless the right-hand side is one of the values ω_i(p₀) that s_R^q
   omits on W_{p₀}, ω_i algebraic on B. Suppose this happens for all generic real θ with q·θ = 0.
   For fixed κ′ we get, on an open set of real θ, φ(y₀′, 2πiθ) = −log ω_i(p₀) + const. By analytic
   continuation φ(y′, z) + log ω_i(p) is constant on an open part of Z ∩ ((2πiκ′ + l(B̃)) × R_ℂ),
   which has dimension r − 1. Let z = z(y′) be an algebraic section of Z → N_ℂ through such a point.
   φ(y′, z(y′)) is algebraic over ℂ(y′), and for y′ = 2πiκ′ + l(p) its exponential is algebraic over
   ℂ(B̄). So it is ρ·l + const by (Ax2), and φ(y′, z(y′)) = ρ·y′ + c on ℂ^k by (Ax1). Here ω_i =
   const·s′^{−ρ}, so there are finitely many possible ρ, and c is determined up to 2πiℤ + 2πiρ·ℤ^k.
   So ρ and c do not change when the section is varied, and (O) holds. ∎

## 2. One real equation on a family of curves

*Setting.* A₁, A₂ ∈ ℂ(y′), e := max deg A_i > 1, deg := deg of the numerator minus that of the
denominator. b ∈ ℤ^r is primitive, a ∈ ℝ^r, a and b linearly independent. For κ′ ∈ ℤ^k let 𝒜_{κ′} be
the analytic curve of the (p, q), p ∈ B̃, q ∈ W_p, with
     s_R^b(q) = e^{A₁(y′)}, y′ = 2πiκ′ + l(p), and f := a·log|s_R(q)| − Re A₂(y′) on it.
   Let m_Q be the multiplicity of the end Q of the generic W_p, so Σm_Qv_Q = 0. The vectors w_Q :=
   −(b·v_Q, a·v_Q) ∈ ℝ² span ℝ², as the v_Q span R. So there is a convex piecewise linear function
   h_S(x, h) = max_{λ∈S}λ·(x, h), S ⊂ ℝ² finite with int conv S ≠ ∅, whose corner locus is the fan
   of the rays ℝ_{≥0}w_Q, with weights given by Σm_Qw_Q = 0.

> **Lemma TRP (trace of the positive part) [P].** Suppose A₁ is not of the form ρ·y′ + c with ρ ∈
> ℚ^k. There is a null set 𝒩 ⊂ ℝ^k such that the following holds for κ₀ ∉ 𝒩 and every admissible
> sequence k_l, K_l, T_l of `STRUCTURE_QUOTIENT.md` §4.1, 𝔪_l := K_l^{e−1}T_l. Let 𝔡 be an open disc
> in the parameter p or τ″, V_l := Re(A₁, A₂)(2πik_l + l(p)), and for constants m_l let
> 𝔪_l^{−1}(λ·V_l − m_l) → f_λ uniformly on 𝔡, f_λ harmonic or ≡ −∞, for all λ ∈ S, not all ≡ −∞. If
> ψ := max_λf_λ is not harmonic on 𝔡, then for large l f has a zero over 𝔡 on a component of 𝒜_{k_l}
> on which f ≢ 0.

*Proof.* We can shrink 𝔡 so that p avoids the finite set B₀ over which the fibres degenerate.
Suppose f has no such zero. Write x + ih for the pair V_l = (x, h).
1. *Vertical ends.* If b·v_Q = 0, s_R^b has a finite value ω_Q(p) ≠ 0 at Q. Put
     E(p) := Σ m_Q|a·v_Q| log|e^{A₁} − ω_Q(p)|, sum over the Q with b·v_Q = 0, a·v_Q < 0.
   At such an end f → +∞ on 𝒜. By the assumption f is harmonic on 𝒜 off these poles (at ends with
   b·v_Q = a·v_Q = 0 it is bounded, and extends). On every component over 𝔡 f > 0, f < 0 or f ≡ 0.
   So f⁺ = max(f, 0) is harmonic off the poles, and
     g_l(p) := Σ_{q : (p, q) ∈ 𝒜} f⁺(p, q) + E(p)
   is harmonic on 𝔡: the sum is finite, and near a value p₁ with e^{A₁} = ω_Q the sum of the
   logarithmic poles of f⁺ is −m_Q|a·v_Q| log|e^{A₁} − ω_Q|, up to harmonic functions.
2. *The limit function.* Put χ(x, h) := Σ_{Q: x·b·v_Q<0} m_Q|b·v_Q|(xσ_Q − h)⁺ + c₊x⁺, σ_Q :=
   a·v_Q/b·v_Q, c₊ := Σm_Q|a·v_Q| over the Q in E. *Claim: χ − h_S is linear.* Both are piecewise
   linear. On a ray with b·v_Q ≠ 0 the bend of χ has the weight of Q. On the ray {x = 0, h > 0}, χ
   bends by c₊, which is the weight of the vertical w_Q that point up. On {x = 0, h < 0} the slopes
   in h agree, as Σm_Qb·v_Q = 0, and the slopes in x jump by
     Σ_{b·v_Q<0}m_Q|b·v_Q|σ_Q + c₊ − Σ_{b·v_Q>0}m_Q(b·v_Q)σ_Q = c₊ − Σ_{b·v_Q≠0}m_Qa·v_Q = c₊ +
     Σ_{b·v_Q=0}m_Qa·v_Q,
   which is the weight of the vertical w_Q that point down.
3. *Comparison.* Near an end with b·v_Q ≠ 0, a·log|s_R| = σ_Qx + O(T_l + 1), since the coefficients
   of the equations of W_p are e^{O(T_l)}. For bounded q the same holds with x = O(T_l). At vertical
   ends there is the additional term −(a·v_Q/|a·v_Q|)·(−log|e^{A₁} − ω_Q|)·const, and log|e^{A₁} −
   ω_Q| = x⁺ + O(T_l + 1) if |x| ≥ C(T_l + 1). So
     |g_l − χ(V_l)| ≤ C(T_l + 1 + Σ_{b·v_Q=0}|log|e^{A₁} − ω_Q| − x⁺|).
   * *The last sum is o(𝔪_l) in L¹.* The functions 𝔪_l^{−1}log|e^{A₁} − ω_Q|, after subtracting Re
     A₁ in case x/𝔪_l → +∞, are subharmonic and bounded above, and converge to the limit of
     𝔪_l^{−1}x⁺ off the set where x/𝔪_l → 0. If this set is a real-analytic curve or empty,
     compactness of subharmonic functions gives convergence in L¹. If x/𝔪_l → 0 on all of 𝔡, a limit
     in L¹ is ≤ 0, and we need that it is 0 and not < 0 on an open set or −∞. Otherwise |e^{A₁}/ω_Q
     − 1| ≤ e^{−c𝔪_l} on some disc, and by Cauchy's estimate |D(A₁ − log ω_Q)| ≤ e^{−c′𝔪_l} on a
     smaller one, D a derivation of ℂ(B̄). This is an algebraic function of (y′, p). It is ≢ 0 by
     (Ax2) and the hypothesis on A₁. By step 1 of the proof of Lemma LBT it is ≥ e^{−C(T_l + log
     K_l)} on some disc for κ₀ ∉ 𝒩. This is a contradiction, as e > 1.
4. *End.* Let λ₀ ∈ S have f_{λ₀} ≢ −∞, and subtract λ₀·V_l, which is harmonic, and the linear
   function χ − h_S of V_l. So G_l := g_l − (χ − h_S)(V_l) − λ₀·V_l is harmonic, and by step 3
   𝔪_l^{−1}G_l = 𝔪_l^{−1}(h_S(V_l) − λ₀·V_l) + o(1) in L¹. The limit of the right-hand side is ψ −
   f_{λ₀}, which is finite. A limit in L¹ of harmonic functions is harmonic. So ψ is harmonic, a
   contradiction. ∎

> **Lemma TRI (the same without rational covectors) [P].** Let a₁, a₂ ∈ ℝ^r be linearly independent,
> and suppose that their span 𝖠 contains no rational vector ≠ 0. Put f_i := a_i·log|s_R(q)| − Re
> A_i(y′), and let h_S be defined by w_Q := −(a₁·v_Q, a₂·v_Q). In the situation of Lemma TRP,
> without the hypothesis on A₁, if ψ is not harmonic on 𝔡, then for large l there are (p, q), p over
> 𝔡, and τ ∈ ℝ² such that (p, q) is an isolated solution of a_i·log s_R(q) − A_i(y′) = −2πiτ_i, i =
> 1, 2, for suitable branches.

*Proof.* Let Â(p) be the limit of 𝔪_l^{−1}(A(y′) − c_l) for suitable constants c_l ∈ ℂ². ψ is
continuous, so it is not harmonic near a point p₁ that is not isolated in the set of such points,
and we can move p₁ along a real-analytic arc.
* *V_l(p₁) tends to a ray.* Suppose that at p₁ exactly two of the f_λ are maximal. Then V_l is near
  a ray ℝ_{>0}w_Q, |V_l|/𝔪_l is bounded below, and the real function that vanishes on the ray
  changes sign at p₁ in the limit. Choose a basis b₁, b₂ of 𝖠 with b₁·v_Q = 0, b₂·v_Q ≠ 0, and
  A_{b_i} accordingly. Near Q, log s_R = σv_Q + log g(p, e^σ). The first equation is A_{b₁}(y′) −
  b₁·log g(p, 0) + O(e^{−c𝔪_l}) = 2πiτ. The left-hand side divided by 𝔪_l converges, after
  subtraction of an imaginary constant, to a non-constant holomorphic function whose real part
  vanishes at p₁. So there is a solution p near p₁ for a suitable real τ. The second equation gives
  σ = (A_{b₂}(y′) + O(T_l + 1))/b₂·v_Q, and Re σ ≤ −c𝔪_l as V_l lies near the ray. The solution is
  isolated by construction.
* *Otherwise V_l/𝔪_l → 0 along an arc Λ through p₁.* The limits Â_i, normalised with c_l imaginary,
  have real part 0 on Λ. Not both are constant, as ψ would be harmonic. We choose p₁ ∈ Λ with
  Â₁′(p₁) ≠ 0, after a change of basis. Then c := Â₂′(p₁)/Â₁′(p₁) is real, as both derivatives along
  Λ are imaginary. b := a₂ − ca₁ ≠ 0. Let M_l = o(𝔪_l) with M_l/(|V_l(p₁)| + T_l + 1) → ∞. Put 2πτ₁
  := −Im A₁(y′(p₁)). The equation a₁·log s_R(q) = A₁(y′(p)) + 2πi(const) determines p = p(q), |p −
  p₁| = O(M_l/𝔪_l), as long as |a₁·log s_R(q)| ≤ CM_l. This gives a curve which is a covering of the
  part {|log|s_R|| ≤ CM_l} of a fibre, hence has a connected component that reaches all ends Q. On
  it
     f₂ = b·log|s_R(q)| − Re(A₂ − cA₁)(y′(p₁)) + o(M_l) = b·log|s_R(q)| + o(M_l).
   Σm_Qb·v_Q = 0 and not all b·v_Q vanish. So f₂ takes both signs, and has a zero near which it is
   not constant. The corresponding solution is isolated, with τ₂ given by the imaginary part. ∎

## 3. Components N_ℂ × Y

Let Z = N_ℂ × Y be a component of Z_∞ of multiplicity one, Y ⊂ R_ℂ an irreducible cone of dimension
r − 2 that is real: Y ∩ ℝ^r is Zariski dense in Y. Let θ ∈ Y ∩ ℝ^r be generic, and 𝖠 = 𝖠_θ ⊂ ℝ^r the
plane of the covectors that vanish on T_θY. Let a₁, a₂ be a basis of 𝖠. Near N_ℂ × {2πiθ} we can
take local equations Φ_i⁰ of Y with differential a_i at 2πiθ. Then the first-order functions φ_i(y′,
2πiθ) are rational functions of y′, as Z has multiplicity one and the normal directions of Z are
spanned by the dz̄_i. Put A_i := −φ_i(·, 2πiθ), A_a accordingly for a ∈ 𝖠, and
     X_θ := closure of {(y′, z) : a_i·z = A_i(y′)}, e_θ := max deg A_i.
   X_θ is the translation limit lim(X − 2πiκ_l), κ_l ∈ ℤ^r, κ_l − K_lθ → 0.

> **Theorem TLQ (translation limits) [P].** Suppose e_θ > 1 for generic θ ∈ Y ∩ ℝ^r. Then X × W has
> infinitely many exponential points, unless one of the following holds for generic θ.
> * (E1) There is 0 ≠ b ∈ 𝖠_θ ∩ ℚ^r with A_b = ρ·y′ + c, ρ ∈ ℚ^k, c ∈ ℂ.
> * (E2) Y is a rational linear subspace and contains some v_Q.

*Proof.*
1. *From X_θ to X.* Let (p₀, q₀) ∈ W be an isolated solution of a_i·(log s_R(q) + 2πiη) = A_i(y′), i
   = 1, 2, or of these equations with a limit τ of values (a₁, a₂)(η), η ∈ ℤ^r, and let the A_i and
   the φ_i be holomorphic at y₀′. As in step 4 of §1, with Φ₁ and Φ₂ both multiplied by K_l,
   Rouché's theorem gives exponential points of X × W with |z| ≍ K_l.
2. *𝖠 contains exactly one rational line ℝb.* Choose a₁ = b ∈ ℤ^r primitive and a₂ = a. By the
   exclusion of (E1), A_b is not of the form ρ·y′ + c. We can use Lemma TRP with s_R^b = e^{A_b}. If
   f has a zero on a component of 𝒜_{κ′} on which f ≢ 0, then F := a·log s_R(q) − A_a(y′) is not
   constant there and takes an imaginary value −2πiτ. The values (b·η, a·η) with η ∈ ℤ^r are dense
   in ℤ × ℝ, as no combination of a and b with non-zero coefficient at a is rational. So step 1
   applies: the solution is isolated, as it is an isolated point of F = −2πiτ on the curve 𝒜_{κ′},
   and the full set of solutions near it lies on this curve.
   * So suppose that f never has such zeros. Then in Lemma TRP ψ is always harmonic. This is all
     that is used of Lemma LBT in the proof of Theorem QA, steps 1, 2. Steps 3–5 there use only the
     results of steps 1 and 2 and that S ⊂ ℝ² is finite with int conv S ≠ ∅. We have one sheet, and
     its top part of degree e_θ is rational. The conclusion is that the top part of degree e_θ of
     (A₁, A₂) vanishes, a contradiction.
3. *𝖠 contains no rational vector.* Then (a₁, a₂)(ℤ^r) is dense in ℝ², and every τ is allowed in
   step 1. Use Lemma TRI in the same way.
4. *𝖠 is rational.* This holds for generic θ in an open part of Y ∩ ℝ^r, so 𝖠_θ is constant there
   and Y = 𝖠^⊥ is a rational subspace. Let W^♯ be the image of W under (s′, s_R^{a₁}, s_R^{a₂}), a_i
   a basis of 𝖠 ∩ ℤ^r. It is a free surface in (ℂ^×)^{k+2}; its fibres over W′ are images of the W_p
   and lie in no coset. X_θ is the pull-back of a graph X^♯ ⊂ ℂ^{k+2} of dimension k, which is
   additively free as (E1) does not hold. The fibration W^♯ → W′ has relative dimension 2 and is
   minimal: otherwise the fibre curves would be cosets. Theorem QA gives infinitely many exponential
   points of X^♯ × W^♯, and its proof gives points of the graph itself. Without (E2) no v_Q is
   orthogonal to 𝖠, so the map from W_p to its image is finite and proper for p ∉ B₀, and the points
   lift to W.
   * *They are isolated.* Otherwise there is a curve germ in X^♯ with exponentials in W^♯. If p is
     constant on it, so are y′ and z. If not, l₁, …, l_k, A₁, A₂ are k + 2 functions, and with their
     exponentials they have transcendence degree ≤ k + 2. By Ax's theorem they are linearly
     dependent over ℚ modulo ℂ, and by (Ax1) this relation holds on X^♯, against freeness. So step 1
     applies. ∎

* **Where the contradiction comes from.** As for Theorem QA, the proof does not say where the points
  are.
* **The role of e_θ > 1.** If e_θ ≤ 1, X_θ has linear growth and the lower-order terms log s′ and
  A_i have the same size.

## 4. Consequences for Question QW

> **Corollary RZP (case (PH)) [P].** Let X = {q·z = P(y′), G(y′, z̃) = 0}, deg P ≥ 2, be as in
> `FIXED_BASE.md`, G_δ = u(y′)g₀(z̃). Suppose g₀ has an irreducible real factor S with S² ∤ g₀ whose
> real zero set has dimension r − 2. Then X × W has infinitely many exponential points, unless S is
> rational linear and, for generic real θ with S(θ) = 0, G_{δ−1}(y′, θ)/u(y′) = −(∂g₀/∂S)(θ)·(ρ·y′ +
> μP(y′) + c) with ρ ∈ ℚ^k, μ ∈ ℚ, c ∈ ℂ, or {q·z = S(z̃) = 0} contains some v_Q.

*Proof.* Z_∞ has the component Z = N_ℂ × Y, Y = {q·z = 0, S(z̃) = 0}, with multiplicity one, as u ≠
0 at its generic point. Y is real. Here a₁ = q, A_q = P, so e_θ ≥ 2, and a₂ = (0, ∇S(θ)), A_{a₂} =
−G_{δ−1}(y′, θ)/(u(y′)·(∂g₀/∂S)(θ)), where ∂g₀/∂S := g₀/S. Apply Theorem TLQ. In (E1), b = m₁q +
m₂a₂ with m₂ ≠ 0, as P is not linear; so a₂ is proportional to a rational vector, for generic θ, and
S is linear and rational. In (E2) S is rational and linear as well. ∎

* **What is left of Question QW.** π(X) is dense, so some component Z of Z_∞ dominates N_ℂ. By
  Theorems FBM, FBH and TLQ we can suppose that each such Z is of one of the following kinds:
  1. Z dominates R_ℂ, and the real symmetry (RS) holds;
  2. Z lies over a real hyperbolic {g = 0}, and has multiplicity ≥ 2 in Z_∞ or satisfies (O);
  3. Z = N_ℂ × Y, codim Y = 2, and Y is not real, or Z has multiplicity ≥ 2, or e_θ ≤ 1, or (E1) or
     (E2) holds.
* **Examples not covered.** Kind 3 with Y not real: X = {z₁ = P(y′), z₂ + iz₃ = H(y′)}. Here no
  lattice direction of R_ℂ is an asymptotic direction of the fibres of X, and all points have y′ →
  ∞. Only Theorem WW applies. Kind 3 with multiplicity 2: {z₁ = P(y′), z₂² = y₁z₃ + H(y′)}, where
  the next term has the size K^{1/2}.
* **The obstruction.** Multiplicities need the same theorems at intermediate scales K^β, 0 < β < 1.
  For Y not real one needs a version of Lemma TRP for two equations at the scales of
  `WEIGHTED_WALLS.md`, in which z is not large against all powers of y′.

## 5. Numerics [N]

`num/realzero_check.py`, 60 digits, W = {(t, 1 + t, v, 1 + v, v − 2 + t)}, z₁ = y₁y₂/(2πi).
* *Part A.* G = z₂² − 2z₃² + y₁y₂z₃ + y₁³, S = z₂ − √2z₃, so 𝖠 has one rational line. f has zeros on
  the chosen line for κ′ = (0, 0) and (1, 0), and none there for (1, −2) and (3, 2). For K = 10², …,
  10⁹ there are points at a distance from the zero of f proportional, for small distances, to the
  error |k₂ − √2k₃ − τ| of the lattice approximation.
* *Part B.* G = z₂z₃ − y₁²z₃ + y₂, so S = z₂ is rational and A₂ = y₁². For four of five κ′ the limit
  equations have solutions in the region searched, and for two of them each K·|t − t*| converges to
  the value predicted by the first-order correction.

Lemma TRI, Theorem FBH and the contradiction argument of Theorem TLQ were not tested.
