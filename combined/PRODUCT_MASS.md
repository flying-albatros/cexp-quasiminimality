# Product fans: rigidity, the mass of weighted cones, and no exceptional cones

**State.** All proofs are written out here and not checked by an outside expert.
* §1. Theorem RIG: a plurisubharmonic function of polynomial growth whose dd^c is not seen by a
  spanning 1-dimensional tropical current is the real part of a polynomial. So every algebraic
  hypersurface is charged by such a current.
* §2. Theorem WPF: a weighted homogeneous cycle of codimension 2 without mass for a product of two
  1-dimensional fans is a union of cylinders along the two factors.
* §3. **Theorem NEX: there are no exceptional cones.** For every n, a cone Z of dimension n − 2 has
  μ_F(Z) = 0 if and only if it is cylindrical along a fibration subspace of W. This is Theorem PM(b)
  of `POSITIVE_MASS.md` without the condition n ≤ 5.
* §4. Consequences for products with a surface: the structure theorem (S) holds for every n (Theorem
  STR of `STRUCTURE_QUOTIENT.md`), and some weighted cone X_e of §7 there always carries mass.
* §5. Numerics: `num/wpf_check.py`.

**Notation.** As in `POSITIVE_MASS.md` §2. For a real space E, a *fan of rays* in E is a finite set
of u_j ∈ E ∖ 0 with weights w_j > 0 and Σw_ju_j = 0; it is *spanning* if the u_j span E. T is its
1-dimensional current, F̄ := ⋃ℝ_{≥0}u_j. Vectors and weights may be irrational.

## 1. Rigidity

> **Theorem RIG (rigidity) [P].** Let T be the current of a spanning fan of rays in E, and V a
> plurisubharmonic function on E_ℂ with ∫_{|y|<R}|V| = O(R^m) for some m. If T ∧ dd^cV = 0, then V
> is the real part of a polynomial. If moreover V(y) = O(|y|^d) with d < 1, V is constant.

*Proof.* T ∧ dd^cV is the limit of (T ∗ ρ_ε) ∧ dd^cV, as in Lemma KZM.
1. **Smoothing along iE.** For χ ∈ C_c^∞(E) let V_χ(y) := ∫V(y + iθ)χ(θ)dθ. A subharmonic function v
   on a disc satisfies ∫_{−1}^{1}|v(x + is)|ds ≤ C‖v‖_{L¹}, uniformly for |x| ≤ 1, by the Riesz
   decomposition, as log|x + is − a| has bounded integrals. By Fubini, |V_χ| and all its derivatives
   along iE are bounded by C(1 + |y|)^{m′}. Let χ ≥ 0. V_χ is plurisubharmonic, so D_x²V_χ[p, p] ≥
   −D_θ²V_χ[p, p] for p ∈ E, where y = x + iθ. So V_χ is locally semiconvex in x and smooth in θ,
   hence locally Lipschitz; then all V_χ, χ ∈ C_c^∞(E), are continuous, as χ is a difference of
   non-negative functions. T is invariant under iE, so T ∧ dd^cV_χ = 0, that is dd^c(V_χT) = 0.
   Write V for V_χ in steps 2–5, w(θ) := V(iθ), and f_{j,θ}(τ) := V(iθ + τu_j) for Re τ ≥ 0. As in
   step 1 of Lemma SMP, f_{j,θ} is harmonic in Re τ > 0, and it is smooth up to Re τ = 0, with
     (K) Σ_jw_j∂_tf_{j,θ}(0) = 0, t = Re τ.
2. **The first derivative.** Let g_θ(x) be the one-sided derivative of V at iθ in the direction x ∈
   E. It is convex and positively homogeneous in x, as V is semiconvex in x. By (K) Σw_jg_θ(u_j)
   = 0. As −w_iu_i = Σ_{j≠i}w_ju_j, g_θ(−u_i) ≤ −g_θ(u_i), so g_θ(−u_i) = −g_θ(u_i). The x with
   g_θ(−x) = −g_θ(x) form a subspace on which g_θ is linear. It contains all u_i. So g_θ =: a_θ is
   linear, and it is smooth in θ, since a_θ(u_j) = ∂_tf_{j,θ}(0).
3. **The second derivative.** Put e(x) := V(iθ + x) − w(θ) − a_θ(x) + ½D²w(θ)[x, x]. By step 1, D²e
   ≥ −ω(|x|)·Id with ω → 0, as D_θ²V is continuous. Along u_j, ∂_t²f = −∂_s²f gives e(tu_j) = o(t²).
   A point x is a convex combination of points C|x|u_j, 0 being an interior point of the convex hull
   of the u_j; so e(x) ≤ o(|x|²) by the near convexity. And e(x) ≥ −o(|x|²), as e(0) = 0 and De(0)
   = 0. So, locally uniformly in θ,
     V(iθ + x) = w(θ) + a_θ(x) − ½D²w(θ)[x, x] + o(|x|²).
4. **a is closed.** Let p, q ∈ E and consider V on the circle iθ + δe^{iφ}(p + iq), with real part
   δ(cos φ p − sin φ q) and imaginary part θ + δ(sin φ p + cos φ q). In the mean over φ the terms
   with D²w cancel, and the submean inequality at iθ gives
     (∂_qa)(p) − (∂_pa)(q) ≥ 0 for all p, q.
   Exchange p and q: equality. So a = dB with B smooth on E, of polynomial growth.
5. **One holomorphic function.** f_{j,θ} has boundary values w(θ + su_j) and normal derivative
   ∂_sB(θ + su_j). So its harmonic conjugate, suitably normalised, has boundary values B(θ + su_j),
   and G := w + iB satisfies: for every j and θ, s ↦ G(θ + su_j) is the boundary value of a
   holomorphic function G_{j,θ}(τ) on Re τ > 0, τ = t + is, of polynomial growth, uniformly in θ. In
   the tempered distributions on E, ∂_tG_j = −i∂_{u_j}G_j, so the Fourier transform of G_j(t, ·) is
   e^{tξ·u_j}Ĝ(ξ), with polynomial growth in t. So supp Ĝ ⊆ {ξ·u_j ≤ 0} for every j. As Σw_ju_j = 0
   and the u_j span E, supp Ĝ ⊆ {0}, and G is a polynomial: G(θ) = P(iθ). Hence G_{j,θ}(τ) = P(iθ +
   τu_j), and V = Re P on Re^{−1}(F̄).
6. **Discs.** v := V − Re P is plurisubharmonic, of polynomial growth, and 0 on Re^{−1}(F̄). Let y ∈
   E_ℂ. Write Re y = Σλ_jt_ju_j with λ_j > 0, Σλ_j = 1, t_j ≥ 0. Cut the unit circle into arcs I_j
   of length 2πλ_j, let h_j be holomorphic on the disc with Re h_j = 1 on I_j, 0 on the other arcs,
   and Im h_j(0) = 0, and put φ := i Im y + Σt_jh_ju_j. Then φ(0) = y, Re φ = t_ju_j on I_j, and |φ|
   grows logarithmically at the end points of the arcs. So v∘φ is subharmonic on the disc, 0 on the
   circle off finitely many points, and O(|log|z − z_l||^{m′}) there. So v(y) ≤ 0. As v(0) = 0, v ≡
   0 by the maximum principle.
7. So V_χ is pluriharmonic for every χ ≥ 0. Let χ tend to the Dirac measure: dd^cV = 0, and a
   pluriharmonic function of polynomial growth is the real part of a polynomial. The last statement
   is clear. ∎

* Lemma LV of `POSITIVE_MASS.md` is the case of degree 1. The proof here needs no homogeneity and no
  sign, but it uses that V is plurisubharmonic on all of E_ℂ. This cannot be dropped: if ℓ ≠ 0 kills
  u₁ and u₂ with w₁ = w₂, the function on Re^{−1}(F̄) equal to ±Re τ·cos ℓ(θ) on the leaves of u₁,
  u₂ and 0 on the others satisfies dd^c(·T) = 0.
* **Hypersurfaces.** For a non-constant polynomial f, T ∧ [f = 0] ≠ 0: otherwise log|f| would be
  constant. Lemma SG is the local statement at a point of iE.

## 2. Weighted cycles and product fans

Let N, R be real spaces of dimensions k, r ≥ 1, F′ = {(u_p, w_p)} and F_R = {(v_Q, e_Q)} spanning
fans of rays in N and R, T′ and T_R their currents, and n := k + r. Points of N_ℂ × R_ℂ are (y′, z).
A cycle is *weighted homogeneous* if it is invariant under (y′, z) ↦ (λ^ay′, λ^bz), λ > 0, for some
a, b > 0; for an algebraic cycle it then is so for λ in the Zariski closure of this group in (ℂ^×)².
It is *bihomogeneous* if it is invariant under (ℂ^×)². *Mass* means T′ ⊗ T_R ∧ [Z]. Lemmas KZM, SG
and (SG_i) of `POSITIVE_MASS.md` apply to it, with the cones spanned by u_p, v_Q. The star of u_p is
R with the fan F_R, modulo u_p; that of v_Q is N with F′.

> **Theorem WPF (weighted cycles without mass) [P].** Let Z be an irreducible weighted homogeneous
> algebraic subset of N_ℂ × R_ℂ of codimension 2. If Z has no mass, then Z = D × R_ℂ or Z = N_ℂ × Y.

We call Z *split* if it is of one of these two forms.

> **Lemma PSY (partial symmetry) [P].** Theorem WPF holds if Z is invariant under (y′, z) ↦ (−y′, z)
> or under (y′, z) ↦ (y′, −z), and also if k = 1 or r = 1.

*Proof.* By symmetry consider (−y′, z), or k = 1.
1. Put L_p := ∫_{N/ℝu_p}[iθ + ℂu_p]dm_p(θ). The image of T′ under y′ ↦ −y′ is the current of the fan
   −F′, and the two add up to Σw_pL_p. So L_p ⊗ T_R ∧ [Z] = 0 for every p. For k = 1, T′ itself is a
   multiple of [N_ℂ] = L_p, and no symmetry is needed.
2. Suppose Z is not invariant under ℂu_p. Then the closure H of its image in (N/ℝu_p)_ℂ × R_ℂ is an
   irreducible hypersurface {f(ȳ, z) = 0}, and Z → H is generically étale. L_p ⊗ T_R is the
   pull-back of T̄ := ∫[iθ̄]dθ̄ ⊗ T_R, the 1-dimensional current of the rays v_Q in N/ℝu_p ⊕ R. So
   T̄ ∧ [H] vanishes on a dense Zariski-open subset of H, and hence everywhere (Lemma KZM(c)).
   *Claim: f does not depend on z.* Let V := log|f|, and V_χ as in Theorem RIG; dd^c(V_χT̄) = 0. For
   ψ ∈ C_c^∞(N/ℝu_p), ψ ≥ 0, the function V^ψ(z) := ∫V_χ(iθ̄, z)ψ(θ̄)dθ̄ is continuous,
   plurisubharmonic and O(log|z|), and dd^c(V^ψT_R) = 0. By Theorem RIG it is constant. As χ and ψ
   are arbitrary, dd^c_z log|f(iθ̄, ·)| = 0 for almost every θ̄, so f(iθ̄, ·) has no zeros and is
   constant. So f = f(ȳ).
3. If Z is invariant under all u_p, Z = N_ℂ × Y. Otherwise by step 2 the closure D of the image of Z
   in N_ℂ is not N_ℂ. If D has codimension ≥ 2, Z = D × R_ℂ. If it were a hypersurface, it would be
   the one of step 2 for every p for which Z is not u_p-invariant, and so u_p-invariant; it is also
   invariant under the other u_p. So D = N_ℂ, a contradiction. ∎

* So the theorem holds for bihomogeneous Z, and for weights a : b = p : q, p and q coprime integers,
  with pq even: take λ = −1 in (λ^p, λ^q). If a/b is irrational, Z is bihomogeneous.

*Proof of Theorem WPF.* Suppose the theorem fails, and take a counterexample (N, R, F′, F_R, Z) with
n minimal. By Lemma PSY, k, r ≥ 2, and the weights are p : q with p, q odd and coprime. By symmetry
q ≤ p.

1. **The two bihomogeneous limits.** Let Z_+ := lim_{M→∞}{(y′, z/M) : (y′, z) ∈ Z}, a bihomogeneous
   cycle of dimension n − 2. The map (y′, z/M) multiplies T′ ⊗ T_R by a constant, so Z_+ has no mass
   (Lemma KZM(a), (b)), and its components are split by Lemma PSY. *They are all of one kind.*
   Otherwise Z_+ = A ∪ B, A the union of the D_i × R_ℂ and B that of the N_ℂ × Y_j, with dim(A ∩ B)
   = n − 4. Let < be a monomial order that refines the weight. Then V(in_<I(Z)) is the union of the
   limits of A and B, which are V(in_<I(D)) × R_ℂ and N_ℂ × V(in_<I(Y)), D := ⋃D_i, Y := ⋃Y_j, if
   the order is suitably chosen on the two sets of variables; they meet in dimension n − 4. But the
   initial ideal of a prime ideal is equidimensional and connected in codimension 1 [lit:
   Kalkbrener–Sturmfels, *Initial complexes of prime ideals*, Adv. Math. 116 (1995)].
   * If y′ is in the image of Z, (y′, 0) ∈ Z_+. So if all components are D_i × R_ℂ, the image of Z
     has codimension ≥ 2, and Z is split. Hence Z_+ = N_ℂ × Y₊ (as sets), and by symmetry the limit
     Z_− for M → 0, rescaled, is D₋ × R_ℂ.
   * *Z ⊉ {0} × R_ℂ.* Otherwise Z_+ is the normal cone of Z along {y′ = 0}, and it has a component
     that dominates R_ℂ; this is not N_ℂ × Y_j. By symmetry Z ⊉ N_ℂ × {0}.
   * *If (y′_l, z_l) ∈ Z, y′_l bounded, |z_l| → ∞ and z_l/|z_l| → z₀, then (0, z₀) ∈ Z*, by weighted
     scaling. The same holds with N and R exchanged.
2. **Real points.** *Let ξ = (θ₀, κ₀) ≠ 0 be a real point of Z. Then θ₀ ≠ 0, κ₀ ≠ 0, and no
   component of TC_ξZ is split.* For β > 0 let Z_β be the limit for ε → 0⁺ of {(y″, z″) : (iθ₀ +
   ε^βy″, iκ₀ + εz″) ∈ Z}, a weighted homogeneous cycle of dimension n − 2. It has no mass, as T′ ⊗
   T_R is invariant under translations by i(N × R) and, up to a factor, under real dilations of the
   two factors.
   * *Invariance.* Apply the weighted dilation with λ = 1 + cε^β, c ∈ ℝ, if β > 1 and θ₀ ≠ 0. In the
     coordinates (y″, z″) it tends to the translation by (ic·aθ₀, 0). So Z_β is invariant under ℂθ₀.
     Likewise, for β < 1 and κ₀ ≠ 0 it is invariant under ℂκ₀. If θ₀ = 0 (or κ₀ = 0), Z_β is
     invariant under ℂκ₀ (or ℂθ₀) for every β > 0.
   * *Splitting.* If a component Z₁ of Z_β is invariant under a real vector θ₀ ∈ N ∖ 0, it is the
     preimage of a weighted homogeneous Z̄₁ ⊆ (N/ℝθ₀)_ℂ × R_ℂ of codimension 2, without mass for the
     fans F′ mod θ₀ and F_R, by Lemma KZM(f), whose proof applies. Both are spanning, and k − 1 ≥ 1.
     By minimality of n, Z̄₁ and Z₁ are split. The same holds for vectors of R.
   * *Constancy.* Let 𝓘 be an interval of values β on which all components of Z_β are split by this
     argument. Then Z_β is bihomogeneous for β ∈ 𝓘. Initial ideals for nearby weights are initial
     ideals of the one at β, and the finitely many limits of a bihomogeneous cycle under weights are
     itself. So Z_β is constant on 𝓘.
   * *If a component of Z_β for large β is D × R_ℂ, then Z ⊇ iξ + {0} × R_ℂ.* Otherwise there is f ∈
     I(Z) with g(z″) := f(iθ₀, iκ₀ + z″) ≢ 0. Let g_m be its lowest form. For β > m, f(iθ₀ + ε^βy″,
     iκ₀ + εz″) = ε^m(g_m(z″) + o(1)), so g_m(z″) = 0 on Z_β, a contradiction. By scaling then Z ⊇
     {0} × R_ℂ, against step 1. Likewise a component N_ℂ × Y for small β gives Z ⊇ N_ℂ × {0},
     against step 1.
   * If θ₀ = 0 or κ₀ = 0, 𝓘 = (0, ∞), and any component of Z_β gives a contradiction. So both are ≠
     0, and 𝓘 ⊇ (1, ∞) and 𝓘 ⊇ (0, 1). If TC_ξZ = Z₁ had a component D × R_ℂ, it would be a
     component of Z_β for β > 1 near 1, hence for all β > 1, a contradiction; a component N_ℂ × Y
     would be one of Z_β for β < 1, a contradiction too.
3. **Cones with lineality.** Suppose Z has a real point ξ ≠ 0. A component Z′ of TC_ξZ is a cone
   (weights 1 : 1), not split, without mass by (TC) of `POSITIVE_MASS.md`, and invariant under ℂξ.
   So it is a counterexample with the same n, and steps 1 and 2 apply to it. Among the
   counterexamples with weights 1 : 1 and this n, take Z with V := Lin(Z) of largest dimension. By
   step 2 a real point ξ ∉ V of Z would give one with lineality ⊇ V + ℝξ. So the real points of Z
   lie in V, and V ∩ N = V ∩ R = 0. So we may suppose: either (A) the weights are 1 : 1, and Z ∩ (N
   × R) ⊆ V = Lin(Z), V ∩ N = V ∩ R = 0; or (B) q < p, and Z has no real point ≠ 0.
4. **Case (A).** The proof of Proposition NRP applies, with the following changes. All vertices u_p,
   v_Q of the complex are ∉ V, and every u_p is joined to every v_Q. So the graph Δ is the whole
   complete bipartite graph; it is connected, and its vertices span (N × R)/V. This replaces Lemma
   HI. In step 1 Lemma RDE(a) is replaced by:
     (4) if det(L(ζ)u_p, L(ζ)v_Q) = 0 for all p, Q and generic ζ ∈ Z, then Z is split.
   Indeed, by bilinearity det(L(ζ)a, L(ζ)b) = 0 for a ∈ N_ℂ, b ∈ R_ℂ. L(ζ) has rank 2, so L(ζ)N_ℂ =
   0 or L(ζ)R_ℂ = 0. One of the two holds on all of Z, and Z is invariant under N_ℂ or R_ℂ. The rest
   uses only the balancing at the vertices. If Z = V_ℂ, then dim(N × R)/V = 2, and the current of
   the images is a constant multiple of [((N × R)/V)_ℂ], which is not 0 by (4); so Z has mass by
   Lemma KZM(f). In all cases Z has mass, a contradiction.
5. **Case (B): the contacts.** Let 𝒜_N be the set of (y′, z) ∈ Z with Re z = 0 and Re y′ ∈
   ⋃ℝ_{>0}u_p, and 𝒜_R that of the (y′, z) ∈ Z with Re y′ = 0, Re z ∈ ⋃ℝ_{>0}v_Q. Z contains no line
   ζ + ℂu_p with ζ ∈ 𝒜_N, since this line would contain a real point ≠ 0 of Z (up to the factor i);
   the same holds for v_Q and 𝒜_R.
6. ***𝒜_N = ∅.*** Let ζ ∈ 𝒜_N, Re ζ ∈ ℝ_{>0}u_p. By (SG_i), as in step 3 of Proposition NRP, Z ∩
   (ζ + (ℝu_p ⊕ R)_ℂ) has an irreducible component Q₁ of dimension r which contains a point of 𝒜_N
   with real part in ℝ_{>0}u_p; call it ζ again. Fix Q. Q₁ ∩ (ζ + ℂu_p + ℂv_Q) has an irreducible
   component G ∋ ζ of positive dimension. Write its points as (iθ + τu_p, iκ + σv_Q).
   * *G contains a point of 𝒜_R.* G is a curve, as it contains no line in the direction u_p, and σ
     is not constant on it. Let Ĝ be its normalisation, and 𝒢 a component of {Re τ > 0, Re σ > 0} ⊆
     Ĝ whose closure contains ζ. Suppose no point of the closure has Re τ = 0 < Re σ. Then Re σ = 0
     on ∂𝒢, and σ has a pole at a point P at infinity in the closure of 𝒢, since otherwise Re σ
     would be bounded and harmonic on 𝒢 with boundary values 0. In a coordinate t at P, σ = t^{−b′},
     and 𝒢 contains a sector 𝒮 = {Re σ > 0} of opening π/b′ near P. On 𝒮, Re τ > 0. Let τ have a
     pole of order a′ at P (a′ ≤ 0 if it has none). If a′/b′ < p/q, weighted scaling gives (0, cv_Q)
     ∈ Z with c any phase, and if a′/b′ > p/q, (cu_p, 0) ∈ Z: a real point ≠ 0. If a′/b′ = p/q > 1,
     Re τ changes sign on 𝒮. Each is a contradiction.
   * So there is ζ′ ∈ Q₁ ∩ 𝒜_R. By step 4 of Proposition NRP, applied to Q₁ and the vertex v_Q, Z
     contains an open part of a translate of a hypersurface of (ℝu_p ⊕ R + N ⊕ ℝv_Q)_ℂ = N_ℂ × R_ℂ,
     that is, a set of dimension n − 1, a contradiction.
7. ***𝒜_R = ∅.*** Let ζ = (iθ₁, z₁) ∈ 𝒜_R, Re z₁ = xv_Q, x > 0. By (SG_i), as in step 6, Z ∩ (N_ℂ ×
   (z₁ + ℂv_Q)) has an irreducible component Σ of dimension k, dominating N_ℂ, which contains a
   point of 𝒜_R. Write its points as (y′, z₁ − xv_Q + σv_Q).
   * *Σ is finite over N_ℂ, and |σ| ≤ C(1 + |y′|^{q/p}).* Otherwise, by step 1 and weighted scaling,
     (0, v_Q) ∈ Z. So σ has finitely many branches σ_l over N_ℂ, with polynomial symmetric
     functions.
   * Ψ := Σ_lmax(Re σ_l, 0) is continuous and plurisubharmonic on N_ℂ, and Ψ = O(1 + |y′|^{q/p}).
     *T′ ∧ dd^cΨ = 0.* Let Re y′ ∈ F̄′. If no Re σ_l(y′) is 0, then near y′ Ψ is the real part of
     the sum of the branches with positive real part, which is holomorphic. If Re σ_l(y′) = 0, there
     is a point of Z over y′ with Re z = 0. By step 6, Re y′ = 0, the point is real (up to i), so it
     is 0, and y′ = 0. The measure charges no point.
   * As q/p < 1, Ψ is constant by Theorem RIG, and the constant c is > 0. So Re σ_l ≤ c for all l.
     The symmetric functions of the 1/(σ_l − c − 1) are bounded and holomorphic on N_ℂ, hence
     constant. So σ is constant and Σ = N_ℂ × {z₂}. By scaling N_ℂ × {0} ⊆ Z, against step 1.
8. **End.** *Z ∩ Re^{−1}(F̄′ × F̄_R) = {0}.* By steps 6, 7 and (B) a further point ζ would have Re ζ
   in the relative interior of a cone spanned by u_p, v_Q. As Z has no mass, ζ is not isolated in Z
   ∩ (ζ + ℂu_p + ℂv_Q) (Lemma KZM(d)). Let G be a component of positive dimension through ζ. It is a
   curve, since the whole plane contains real points ≠ 0, or else points of 𝒜_N. Let 𝒢 be a
   component of {Re τ > 0, Re σ > 0} in its normalisation Ĝ. A boundary point of 𝒢 lies in 𝒜_N or
   𝒜_R or over 0. So ∂𝒢 is finite, and Re τ ≥ 0, Re σ ≥ 0 on Ĝ. But a non-constant regular function
   on an affine curve takes all but finitely many values. So τ and σ are constant, a contradiction.
   So for small (a, b) ∈ N × R the sets Z ∩ Re^{−1}((F̄′ + ta) × (F̄_R + tb)), t ∈ [0, 1], have no
   point of weighted norm between 1 and 2, and by Lemma KZM(e) the translated current has no mass on
   Z in the unit ball. By weighted scaling this holds for all (a, b) and all balls. So by Lemma
   KZM(d) no projection N_ℂ × R_ℂ → (N_ℂ × R_ℂ)/⟨u_p, v_Q⟩ is étale at a point of Z. By (4) Z is
   split, a contradiction. ∎

## 3. No exceptional cones

> **Theorem NEX (no exceptional cones) [P].** Let n ≥ 3, W ⊆ (ℂ^×)ⁿ a free irreducible surface and Z
> ⊆ ℂⁿ an irreducible cone of dimension n − 2. Then μ_F(Z) = 0 if and only if (E) fails on Z, if and
> only if Z + R_ℂ = Z for some R ∈ 𝓡_min(W).

*Proof.* By Theorem PM(a) of `POSITIVE_MASS.md` only one direction is left. Suppose μ_F(Z) = 0 and
(E) holds on Z. We may take dim Lin(Z) maximal among such cones, for the given W. By Theorem PM(c) Z
has a real point ξ ∉ Lin(Z), and a component Z′ of TC_ξZ is cylindrical along some R ∈ 𝓡_min(W),
with 3 ≤ r := dim R ≤ n − 3 and π(Z) dense in ℂⁿ/R_ℂ. Write ℝⁿ = N ⊕ R, ξ = (θ₀, κ₀), Z′ = D′ × R_ℂ,
and let F′, F_R, T_{F′}, T_{F_R} be as in §5 there.
1. **At ξ.** For β > 1 let Z_β be the limit of {(y″, z″) : (iθ₀ + ε^βy″, iκ₀ + εz″) ∈ Z}, ε → 0⁺.
   The substitution is a translation by iξ, a dilation, and the map A_M of Lemma PZ, M = ε^{−(β−1)}
   → ∞. So T_{F′} ⊗ T_{F_R} ∧ [Z_β] = 0, and by Theorem WPF all components of Z_β are split. So Z_β
   is bihomogeneous, and it does not depend on β > 1, as in step 2 of the proof of Theorem WPF. For
   β near 1 it is the limit of TC_ξZ under A_M, M → ∞, and contains D′ × R_ℂ. So D′ × R_ℂ ⊆ Z_β for
   all large β, and as in that step Z ⊇ iξ + R_ℂ. Z is a cone, so Z ⊇ R_ℂ.
2. **Globally.** Let Z_∞ := lim_{M→∞}A_M(Z). By Lemma PZ and Theorem WPF its components are split.
   As Z ⊇ R_ℂ, Z_∞ is the normal cone of Z along {y′ = 0}, and has a component that dominates R_ℂ;
   it is D × R_ℂ. As π(Z) is dense and (y′, 0) ∈ Z_∞ for y′ ∈ π(Z), Z_∞ has a component that
   dominates N_ℂ; it is N_ℂ × Y. By the argument with Kalkbrener–Sturmfels' theorem in step 1 of the
   proof of Theorem WPF the two kinds do not occur together, a contradiction. ∎

* For n ≤ 5 this is Theorem PM(b), with no use of §§1, 2.

## 4. Consequences for products with a surface

> **Corollary NMPₙ (non-real components, every n) [P].** Let n ≥ 4, X a free complete intersection
> of dimension n − 2, W a free schön surface, and C′ a non-real component of C along which C is
> generically reduced. If (E) holds on C′, X × W has infinitely many exponential points.

*Proof.* Theorem NEX and Theorem NMP of `POSITIVE_MASS.md`. ∎

So Theorem STR of `STRUCTURE_QUOTIENT.md`, the structure theorem (S), holds for every n and an
all-bad product has C = π^{−1}(D) for one R ∈ 𝓡_min(W).

> **Proposition MWC (some weighted cone carries mass) [P].** Let X ⊆ ℂⁿ be irreducible of dimension
> n − 2, W a free surface, R ∈ 𝓡_min(W), π(X) dense in ℂⁿ/R_ℂ, and suppose that C is cylindrical
> along R. Let X_e, e > 1, be the weighted initial cycles of `STRUCTURE_QUOTIENT.md` §7. Then there
> is a rational e₁ > 1 such that (T_{−F′} ⊗ T_{−F_R}) ∧ [X_{e₁}] ≠ 0.

*Proof.* X_e is weighted homogeneous with weights 1 : e. If no X_e has mass, all components of all
X_e, e > 1, are split (Theorem WPF), and as in step 2 of its proof X_e does not depend on e > 1. For
e near 1 it is the limit of C = D × R_ℂ, that is C. But for large e it has a component that
dominates N_ℂ: a generic y′ has a point (y′, z) ∈ X over it, and sheets or families of points z(Kζ)
of algebraic growth ≤ K^{e₀}, so for e > e₀ every generic (ζ, 0) is in X_e. So D would be dense, a
contradiction. The e at which X_e changes are rational. ∎

* If the mass at e₁ charges the product of two open rays, Proposition QC of `STRUCTURE_QUOTIENT.md`
  gives exponential points. What is left
  (Question QW there) is mass that sits only on Re y′ = 0 or Re z = 0, where a contact corresponds
  to points over the compact part of W′ or of the fibre curve.

## 5. Numerics [N]

`num/wpf_check.py` counts contacts in double precision, for Gaussian imaginary parts θ.
* *Part 1.* The quadric {y₁² + y₂² = 1} has no point in iℝ², so Lemma SG says nothing about it. It
  has 3 contacts with the fan e₁, e₂, −(1, 1) for every sampled θ, as Theorem RIG predicts (mass ≠
  0).
* *Part 2.* Z = {f(x) = g(z)} ⊆ ℂ³ × ℂ³ with random forms f, g: ℂ³ → ℂ² of degrees (1, 3), (3, 1),
  (3, 3), (3, 5), that is, weights p : q with p, q odd, which Lemma PSY does not cover. F′ and F_R
  are the fan e₁, e₂, e₃, −(1, 1, 1). For 3 samples each and 40 values of θ there is always a
  contact; the mean number is about a quarter of 16·deg f·deg g. In degrees (3, 5), 6 of 640 systems
  per sample had a root that was not separated.
* *Part 3.* {εf(x) = g(z)} has contacts for ε = 1, 10⁻², 10⁻⁴; they move to infinity as ε → 0. The
  split limit {g(z) = 0} has none.

The samples are generic, so they say little about special Z: the theorem rests on its proof. Step 1
of Theorem RIG for discontinuous V, and steps 6–8 of Theorem WPF, which argue by contradiction, were
not tested.
