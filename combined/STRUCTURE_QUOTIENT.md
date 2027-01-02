# Structure and quotient: products with a surface, n ≥ 5

**State.** Setting: X ⊆ ℂⁿ irreducible of dimension n − 2 with cone C at infinity, W ⊆ (ℂ^×)ⁿ a free
irreducible surface. The aim is an induction on n in two parts: *(S)* if every component of C is
bad, then W is fibred in cosets of a subtorus T_R and every component of C is cylindrical along R_ℂ;
*(Q)* then exponential points of a quotient problem lift. All proofs are written out here and not
checked by an outside expert.
* §1. Lemma AS: for real L with (E), L·log|s| maps W onto ℝ². This is the case dim W = 2, L real of
  Gallinaro's theorem, from the tropical mass of `POSITIVE_MASS.md`. So a real component in no
  rational hyperplane gives points, with a proof that does not use Gallinaro's theorem
  (Theorem RC(a)).
* §2. Theorem RC(b): for free X, a real component in exactly one rational hyperplane at which (E)
  holds gives points. So kind 2 of Theorem Nₙ (`GLOBAL_N5.md`) is empty, for every n.
* §3. **Theorem STR, the structure theorem (S)**, for every n. X is a complete intersection here,
  with C generically reduced, and W is schön.
* §4. **Theorem QA, (Q) in case A with dim R = 2.** If π(X) is dense in ℂⁿ/R_ℂ and π(C) is not, X ×
  W has infinitely many exponential points. There is no condition at the punctures of the quotient
  curve.
* §5. **Theorem QB, (Q) in case B for every dim R.** If π(X) is a hypersurface and dim π(C) ≤ n − r
  − 2, X × W has infinitely many exponential points. The main step is Theorem OVA: the values
  omitted by a character do not catch all quotient points.
* §6. Together: for n = 5, X a complete intersection with C generically reduced and W schön, X × W
  has infinitely many exponential points (Corollary STQ₅). For n ≥ 6 what is left is case A with 3 ≤
  dim R ≤ n − 3 (Theorem STQ), narrowed further in `WEIGHTED_WALLS.md`. For n = 4 a cone made of
  planes without (E), of any multiplicity, gives points (Corollary QM₄).
* §7. The open part of (Q): the weighted contacts of Proposition QC, and the two cases left by
  `WEIGHTED_WALLS.md` (Question QW).
* §8. A sketch for dim W ≥ 3 and for non-products.
* Existence only. Density is not treated.

**Notation.** As in `POSITIVE_MASS.md`: K, v_i, w_ij, T_F, μ_F, Lin(Z), 𝓡_min(W). For a component C′
of C along which C is generically reduced, Ω(C′) is the set of real points of C′ at which C is
smooth and which lie on no other component; if C′ is real, every non-empty open subset of Ω(C′) is
Zariski dense in C′ (`GLOBAL_N5.md` §6). At ξ ∈ Ω(C′), L(ξ) has the rows ∇F_k(ξ), up to GL₂(ℂ), and
c(ξ) is the corresponding vector of the second-highest forms: with y = 2πiKξ + η and
|η| ≤ (log K)²,
  (1) K^{−(d_k−1)}(Φ_k(y) − x_k), k = 1, 2, are, up to a fixed matrix in GL₂(ℂ), the entries of
      L(ξ)η + c(ξ) + Σ_{j≥1} K^{−j}N_j(η),
a finite sum with polynomials N_j of degree ≤ j + 1. If C′ is real, L(ξ) can be taken real.

## 1. Amoebas of surfaces, and real components in no rational hyperplane

> **Lemma AS (L·log|s| is onto) [P].** Let W ⊆ (ℂ^×)ⁿ be a free irreducible surface and L a real
> 2 × n matrix of rank 2 such that L∘dlog has rank 2 at the generic point of W. Then for every
> a ∈ ℝ² there is a smooth point p of W with L·log|s(p)| = a at which L∘dlog is invertible.

*Proof.* Let u_i^a(ζ) := max(L_i·Re ζ − a_i, 0), i = 1, 2, continuous plurisubharmonic functions on
ℂⁿ.
1. **It suffices that M_a := dd^c(u₁^a∘log) ∧ dd^c(u₂^a∘log) ≠ 0 on W_reg.** (u_i^a is invariant
   under iℝⁿ, so u_i^a∘log is well defined.) M_a is supported on {L·log|s| = a}. It is the
   Monge–Ampère type measure of continuous plurisubharmonic functions, so it does not charge the
   analytic curve where L∘dlog is singular [lit: Bedford–Taylor].
2. **The amoeba current.** Let 𝒯 := ∫_{[0,1)ⁿ}[log W + 2πiθ]dθ, log W := exp^{−1}(W). It is a closed
   positive current of bidimension (2, 2) on ℂⁿ, invariant under iℝⁿ. For t > 0 let 𝒯_t be its image
   under ζ ↦ ζ/t, multiplied by t^{−(n−2)}·(a constant). *Claim: 𝒯_t → T_{−F} weakly for t → ∞.* Use
   a finite partition of unity on W̃ and local coordinates (t₁, t₂), s = t₁^{v}t₂^{v′}g(t₁, t₂), g
   without zeros and poles, v, v′ ∈ {0} ∪ {v_i}. With t_l = e^{τ_l}, Re τ_l < 0, Im τ_l ∈ [0, 2π),
   this part of log W + 2πiθ is parametrised by vτ₁ + v′τ₂ + log g + 2πiθ. Average over θ and the
   sheets, that is, over θ ∈ ℝⁿ, and substitute τ = tτ′, θ = tθ′.
   * *At a crossing of D_i, D_j* the map becomes v_iτ₁′ + v_jτ₂′ + 2πiθ′ + O(1/t), with derivatives
     converging boundedly off Re τ_l′ = 0. The imaginary parts of τ′ run over intervals of
     length 2π/t, and the integrand is almost constant along them. This gives tⁿ·(2π/t)²(1 + o(1))
     times a constant times the pairing with the current of the cone −σ_ij (T_ij reflected), and
     o(t^{n−2}) if v_i, v_j are dependent.
   * *Along one D_i* each differential of the other coordinate carries a factor 1/t, which gives
     O(tⁿ·t^{−1}·t^{−2}); in the interior, O(t^{n−4}).
   The crossings of D_i and D_j are w_ij in number, which proves the claim.
3. **Positivity.** Put T := ker L, a real (n − 2)-plane complexified. (E) holds on T, so
   μ_{−F}(T) = μ_F(T) ≠ 0, by the case T = V_ℂ of Corollary SRP of `POSITIVE_MASS.md` (T = −T).
   Averaging [T] over iℝⁿ gives, up to a constant, dd^cu₁⁰ ∧ dd^cu₂⁰, and T_{−F} is invariant under
   iℝⁿ. So T_{−F} ∧ dd^cu₁⁰ ∧ dd^cu₂⁰ ≠ 0.
4. **End.** The image of u_i^a under the dilation, u_i^{a/t}, converges uniformly to u_i⁰. By the
   continuity of these products (Bedford–Taylor, Demailly, as in Lemma KZM(a) there),
   𝒯_t ∧ dd^cu₁^{a/t} ∧ dd^cu₂^{a/t} → T_{−F} ∧ dd^cu₁⁰ ∧ dd^cu₂⁰ ≠ 0. So 𝒯 ∧ dd^cu₁^a ∧ dd^cu₂^a
   ≠ 0. It is the average over θ of the lifts of M_a to log W + 2πiθ, and a surface singularity or
   curve carries no mass. So M_a ≠ 0 on W_reg. ∎

* For real L and dim W = 2 this contains what `BOUNDARY_EAC.md` takes from Gallinaro's Theorem
  8.8 at points with s = 0.

> **Theorem RC (real components) [P].** Let n ≥ 4, X ⊆ ℂⁿ an irreducible complete intersection of
> dimension n − 2, W ⊆ (ℂ^×)ⁿ a free irreducible surface, and C′ a real component of C along which C
> is generically reduced and on which (E) holds.
> * (a) If C′ lies in no rational hyperplane, X × W has infinitely many exponential points.
> * (b) If X is free and C′ lies in exactly one rational hyperplane, X × W has infinitely many
>   exponential points.
>
> W need not be schön, X × W need not be rotund, and no theorem of Gallinaro is used.

*Proof of (a).* The points ξ ∈ Ω(C′) with (E) and in no rational hyperplane are dense in Ω(C′), by
Baire. Fix one, with L := L(ξ) real, c := c(ξ).
1. By Lemma AS there is a smooth p ∈ W with L·log|s(p)| = −Re c at which L∘dlog is invertible. As L
   has rank 2, there is δ ∈ ℝⁿ with L(log s(p) + 2πiδ) + c = 0.
2. ξ lies in no rational hyperplane, so {Kξ} is dense modulo ℤⁿ for K → ∞ (Kronecker), and there are
   κ_l ∈ ℤⁿ, K_l → ∞ with δ_l := κ_l − K_lξ → δ.
3. For p′ ∈ W near p put y := 2πiκ_l + log s(p′) = 2πiK_lξ + η, η = log s(p′) + 2πiδ_l. By (1) the
   equations of X read L(log s(p′) + 2πiδ_l) + c + O(1/K_l) = 0, and L·log s is a local coordinate
   at p. By Rouché's theorem there is a solution p_l′ → p. Then y_l is an exponential point of X ×
   W, and |y_l| ≍ K_l. ∎

## 2. Real components in one rational hyperplane

Let C′ ⊆ q^⊥ ⊗ ℂ, q ∈ ℤⁿ primitive, be as in Theorem RC(b), V := Lin(C′) ⊆ q^⊥, and χ := s^q on W.
For ξ ∈ Ω(C′), T_ξC′ ⊆ q^⊥ ⊗ ℂ, so R(ξ) = ℝq ⊕ ℝλ with λ = λ(ξ) ∈ (ℝⁿ)^* real. Take q and λ as the
rows of L(ξ), and write c_q, c_λ ∈ ℂ for the entries of c(ξ), and w* := e^{−c_q}.

**The model.** Choose a smooth projective W̃ as in `POSITIVE_MASS.md` on which χ is a morphism
W̃ → ℙ¹ and the union of the boundary ∂W̃ and any fibre χ^{−1}(w), w ∈ ℂ^×, has simple normal
crossings. (Resolve the indeterminacy of χ; then only finitely many fibres are bad, and each is
resolved by blowing up.) Fix w* ∈ ℂ^× and let Φ₁ be a connected component of the fibre χ^{−1}(w*) ⊆
W̃, which is not empty. Its irreducible components are curves E_a with multiplicity m_a ≥ 1. Let v_a
be the vector of orders of s along E_a (0 if E_a is not in the boundary). The other boundary curves
that meet Φ₁ are *horizontal*: χ is not constant on them. For a horizontal curve D_h put v_h for its
vector and m_h := 0. The *neighbours* of E_a are the other E_b ⊆ Φ₁ and the D_h that meet it. Then
q·v_a = 0 and q·v_h = 0, since χ has order 0 along these curves, and div(s^m)·E_a = 0 gives
  (Bal) Σ_{b neighbour of a}(E_b·E_a)v_b = −(E_a·E_a)v_a.

> **Lemma LOC (where the solutions sit) [P].** Suppose V contains no fibration subspace of W, and
> let λ ∈ (ℝⁿ)^* be such that λ vanishes on V and λ(v) ≠ 0 for each of the vectors v_a, v_h that is
> not in V. Then one of the following holds.
> * (L1) Some E_a ⊆ Φ₁ has v_a ∈ V and a neighbour b with v_b ∉ V.
> * (L2) Some E_a ⊆ Φ₁ has a neighbour b with λ(v_a)λ(v_b) < 0.

*Proof.* Suppose neither holds. We show that v_h ∈ V for every horizontal curve meeting Φ₁.
1. If some v_a ∈ V, all neighbours of E_a have their vectors in V, as (L1) fails. Φ₁ is connected,
   so this spreads to all E_b ⊆ Φ₁ and to all horizontal curves meeting them.
2. Otherwise λ(v_a) ≠ 0 for all a. As (L2) fails and Φ₁ is connected, all λ(v_a) have one sign, say
   > 0, and λ(v_h) ≥ 0 for all horizontal D_h meeting Φ₁. Let W̃ → B → ℙ¹ be the Stein
   factorisation of χ, b₀ ∈ B the image of Φ₁, and G_b the fibre over b near b₀. For b ≠ b₀, G_b
   meets ∂W̃ only in horizontal curves that meet Φ₁. The real divisor λ(div s) has degree 0 on G_b:
   Σ_hλ(v_h)(D_h·G_b) = 0. Every term is ≥ 0, so λ(v_h) = 0, and v_h ∈ V, for all these h.
3. So let v_h ∈ V for all horizontal D_h meeting Φ₁, and let V′ ⊆ V be the rational subspace that
   they span. For b ≠ b₀ near b₀ the orders of s at the points of G_b ∩ ∂W̃ are multiples of vectors
   v_h. So every character s^m with m ⊥ V′ is constant on G_b, and G_b ∖ ∂W̃ maps into a coset of
   T_{V′}. This holds for uncountably many b. So the closure of the image of W in (ℂ^×)ⁿ/T_{V′} has
   dimension ≤ 1. It is not a point, as W is free; and V′ ≠ 0, as W is a surface. So V′ ⊆ V is a
   fibration subspace, a contradiction. ∎

*Proof of Theorem RC(b).* (E) holds on C′, so V contains no fibration subspace R of W: otherwise
C′ + R_ℂ = C′, and (E) fails (§1 of `POSITIVE_MASS.md`).
1. **The point ξ.** Choose ξ ∈ Ω(C′) such that ξ lies in no rational hyperplane other than q^⊥, and
   λ(ξ)·v ≠ 0 for every boundary vector v ∈ q^⊥ of W̃ that is not in V. This holds off a countable
   union of nowhere dense sets: {ξ : v ∈ T_ξC′} is closed algebraic in Ω(C′), and if it had
   interior, v would lie in all tangent spaces of C′, that is, in V. Let w* := e^{−c_q(ξ)} and Φ₁ as
   above. λ vanishes on V, since V ⊆ T_ξC′. So (L1) or (L2) holds.
2. **Offsets.** Let ℓ_n := {δ ∈ ℝⁿ : q·δ = n}, n ∈ ℤ. As ξ lies in no other rational hyperplane,
   {Kξ} is dense in q^⊥/(q^⊥ ∩ ℤⁿ) for K → ∞. So for every δ ∈ ℓ_n there are κ_l ∈ ℤⁿ with q·κ_l = n
   and K_l → ∞ such that κ_l − K_lξ → δ.
3. **The chart at (L2).** Let P be a point of E_a ∩ E_b, with b a neighbour, λ_a := λ(v_a),
   λ_b := λ(v_b), λ_aλ_b < 0. As χ/w* − 1 vanishes near P exactly on Φ₁, to order m_a along E_a and
   m_b ≥ 0 along E_b, there are coordinates (t_a, t_b) at P with
     log(χ/w*) = t_a^{m_a}t_b^{m_b}, s = t_a^{v_a}t_b^{v_b}g(t_a, t_b), g ∈ (𝒪^×)ⁿ.
   Fix a branch of log g; q·log g(0, 0) = log w* for a value of the logarithm, and n is chosen with
   log w* + 2πin = −c_q. With t_a = e^{τ_a}, t_b = e^{τ_b} and κ ∈ ℤⁿ, q·κ = n, K > 0, put
     y := 2πiκ + v_aτ_a + v_bτ_b + log g(t_a, t_b) = 2πiKξ + η, δ := κ − Kξ ∈ ℓ_n.
   Then e^y ∈ W, and since q·v_a = q·v_b = 0, q·η + c_q = t_a^{m_a}t_b^{m_b}. By (1), y ∈ X iff
     (λ) λ_aτ_a + λ_bτ_b + λ·(log g(t_a, t_b) + 2πiδ) + c_λ + Σ_{j≥1}K^{−j}N_j^λ(η) = 0,
     (q) t_a^{m_a}t_b^{m_b} + Σ_{j≥1}K^{−j}N_j^q(η) = 0.
4. **Elimination.** Let θ := −λ_a/λ_b > 0, and let C(δ) be the affine function of δ for which
   τ_b = θτ_a + C(δ) solves (λ) without the terms in t_a, t_b, 1/K. Put X_b := e^{θτ_a + C(δ)}. By
   the implicit function theorem (λ) has the solution τ_b = θτ_a + C(δ) + G, with G a convergent
   power series without constant term in (t_a, X_b, 1/K), whose coefficients are polynomials in τ_a
   depending analytically on δ, and which do not contain τ_a at order K⁰. It is valid for
   |τ_a| ≤ (log K)², t_a, X_b small, and the terms of order K^{−j} are of size K^{−j}(log K)^{O(j)}.
   Insert it into (q) and collect the powers e^{(i+θl)τ_a} from t_a^iX_b^l. This gives
     (2) Σ_{μ∈ℕ+θℕ, j≥0} c_{μ,j}(τ_a; δ)K^{−j}e^{μτ_a} = 0,
   with c_{μ,j} polynomial in τ_a and analytic in δ. With M := m_a + θm_b > 0, c_{μ,0} = 0 for μ <
   M, and c_{M,0} = e^{m_bC(δ)} ≠ 0.
5. **Not every c_{0,j} vanishes identically on ℂ × ℓ_n.** Suppose they do. Then, for K large, δ near
   some δ₀ ∈ ℓ_n and in ℓ_n ⊗ ℂ, and τ_a near 0, the points
     y_del := 2πiKξ + v_aτ_a + v_bτ_b + log g(0, 0) + 2πiδ, τ_b := θτ_a + C(δ) + G(0, 0, 1/K),
   satisfy (1) = 0, that is, y_del ∈ X. On them q·y_del = log w* + 2πin = −c_q. For fixed K and τ_a
   the derivative in δ ∈ q^⊥ ⊗ ℂ is 2πi(δ̇ − λ(δ̇)λ_b^{−1}v_b) + O(1/K); at the leading order this
   is the projection of q^⊥ ⊗ ℂ onto (q^⊥ ∩ λ^⊥) ⊗ ℂ along v_b, of rank n − 2. So X, irreducible of
   dimension n − 2, contains an (n − 2)-dimensional analytic subset of {q·y = −c_q}, and X lies in
   this hyperplane, against freeness.
6. **The balance.** So a* := min{j/(M − μ) : j ≥ 1, μ < M, c_{μ,j} ≢ 0} is attained (if c_{0,j₀} ≢
   0, only j ≤ j₀ matter) and a* > 0. Let S* be the set of pairs (μ, j) on which it is attained. For
   (μ, j) ∈ S* let γ_{μ,j}(δ)τ_a^{e_{μ,j}} be the leading term in τ_a of c_{μ,j}. Choose δ₁ ∈ ℓ_n
   with γ_{μ,j}(δ₁) ≠ 0 for all of them, and κ_l, K_l as in 2 with δ_l := κ_l − K_lξ → δ₁. Put
     τ_a = −a*log K + b log log K + σ, b := max_{S*}e_{μ,j}/(M − μ) ≥ 0, σ bounded.
   Multiply (2) at K = K_l, δ = δ_l by K^{a*M}(log K)^{−bM}. The term (M, 0) becomes
   e^{m_bC(δ₁)}e^{Mσ} + o(1); a term in S* becomes γ_{μ,j}(δ₁)(−a*)^{e_{μ,j}}e^{μσ} + o(1) if b(M −
   μ) = e_{μ,j}, and o(1) otherwise; the other terms with μ < M are O(K^{−ε}) for some ε > 0, since
   they are ≢ 0 only off the line and finitely many lie near it; those with μ ≥ M, (μ, j) ≠ (M, 0),
   are O(K^{−ε}) too. So the limit equation is an exponential polynomial Σ_μA_μe^{μσ} = 0 with real
   exponents and at least two terms, A_M ≠ 0. It is not of the form e^{Aσ+B}, so it has a zero σ₀
   (Hadamard), isolated. By Rouché's theorem (2) has a solution with σ near σ₀ for l large. There
   Re τ_a, Re τ_b → −∞, |η| = O(log K_l), and the terms neglected in (2) are smaller than all those
   kept. So y_l is an exponential point of X × W with |y_l| ≍ K_l.
7. **The chart at (L1).** Now v_a ∈ V, λ(v_a) = 0. On E_a° := E_a ∖ (neighbours) the function λ·log
   g(0, ·) does not depend on the choice of the transversal coordinate, and u := Re of it is
   harmonic and single valued. At a point of a neighbour E_b it behaves like λ(v_b)log|t_b|. By (L1)
   and the choice of λ some λ(v_b) ≠ 0, and Σ_b(E_b·E_a)λ(v_b) = 0 by (Bal), so both signs occur and
   u is onto ℝ. So there is a point p₀ ∈ E_a° with u(p₀) = −Re c_λ and d(λ·log g(0, ·)) ≠ 0 at p₀ (a
   level set of u is infinite, and the zeros of the differential are finitely many).
   * Near p₀ take coordinates (t_a, x) with log(χ/w*) = t_a^{m_a}, s = t_a^{v_a}g(t_a, x). Now (λ)
     reads λ·(log g(t_a, x) + 2πiδ) + c_λ + Σ_{j≥1}K^{−j}N_j^λ(η) = 0, η = v_aτ_a + log g + 2πiδ.
     For some δ₀ ∈ ℓ_n its leading part vanishes at t_a = 0, x = p₀ (q and λ are independent, so
     λ·δ₀ is arbitrary), and it is solved for x = x(t_a, 1/K; τ_a, δ), δ near δ₀.
   * (q) becomes t_a^{m_a} + Σ_{j≥1,i≥0}c_{i,j}(τ_a; δ)K^{−j}e^{iτ_a} = 0, which is (2) with M = m_a
     and integral exponents.
   * Step 5: the derivative in δ of y_del = 2πiKξ + v_aτ_a + log g(0, x) + 2πiδ is, at the leading
     order, the projection of q^⊥ ⊗ ℂ onto (q^⊥ ∩ λ^⊥) ⊗ ℂ along ∂_xlog g(0, p₀), which lies in q^⊥
     ⊗ ℂ as χ = w* on E_a, and not in ker λ. So the family has dimension n − 2 again, in {q·y =
     −c_q}.
   * Step 6 applies without change, with δ₁ near δ₀ in ℓ_n. ∎

* **What is new compared with Lemma HD and Theorem LS₂** (`PRODUCTS_SURFACE.md` §4). Those work at
  one coincidence curve, where the boundary data can be constant. Here the whole connected fibre
  over w*, with its corners, is used, together with the freedom of the offset δ in ℓ_n, which is
  (n − 1)-dimensional because ξ is generic in q^⊥. Constant data at every place would make a
  neighbouring fibre of χ lie in a coset of T_V, and W would be fibred along V ⊆ Lin(C′).
* **Kind 2 carries mass.** By Corollary SRP of `POSITIVE_MASS.md` μ_F(C′) ≠ 0 there. But the mass
  can sit entirely on Re ζ = 0, and then Lemma MC there gives no contact, so the charts of this
  section are needed. For instance let C′ be a hyperbolic cone in q^⊥ ⊗ ℂ such that F ∩ q^⊥ lies in
  its open hyperbolicity cones and 0: no ζ ∈ C′ has 0 ≠ Re ζ ∈ F.
* The case of two independent rational hyperplanes, C′ = Π_ℂ a rational (n − 2)-plane, is Corollary
  RPₙ of `GLOBAL_N5.md` [P].

## 3. The structure theorem

> **Theorem STR (structure) [P].** Let n ≥ 4, X ⊆ ℂⁿ a complete intersection of dimension n − 2
> whose cone C is generically reduced, W ⊆ (ℂ^×)ⁿ a schön surface, X × W free and rotund. Suppose X
> × W has only finitely many exponential points.
> * (a) W is not invariant under a one-dimensional subtorus. Every component of C is cylindrical
>   along some R ∈ 𝓡_min(W) with dim R ≥ 2.
> * (b) There is one R ∈ 𝓡_min(W), 2 ≤ r := dim R ≤ n − 3, with C + R_ℂ = C. So C = π^{−1}(D), π:
>   ℂⁿ → ℂⁿ/R_ℂ, D a complete intersection cone of codimension 2 in ℂⁿ/R_ℂ, and W is fibred by
>   curves in T_R-cosets over a free curve W′ in (ℂ^×)ⁿ/T_R. In particular n ≥ 5.

*Proof.*
1. The first statement of (a) is Lemma CYL of `PRODUCTS_SURFACE.md`, with Theorem PCZ or Lemma AH.
   Let C′ be a component of C. If (E) fails on C′, it is cylindrical along some R ∈ 𝓡_min(W) (Lemma
   RDE(b) of `POSITIVE_MASS.md`), and dim R ≥ 2, as a one-dimensional R would make W T_R-invariant.
2. Suppose (E) holds on C′. If C′ is real, it lies in no rational hyperplane, in exactly one, or in
   two independent ones, and then it is a rational (n − 2)-plane. Theorem RC(a), (b) and Corollary
   RPₙ (`GLOBAL_N5.md`) give infinitely many exponential points, a contradiction. If C′ is not real,
   Corollary NMPₙ of `PRODUCT_MASS.md` gives them (for n ≤ 5 Theorem NMP of `POSITIVE_MASS.md`).
3. (b) is Theorem SR(c), (d) of `GLOBAL_N5.md` and Lemma FPₙ(a). ∎

> **Corollary STR₄ (n = 4 without Gallinaro's theorem) [P].** Let X ⊆ ℂ⁴ be a complete intersection
> surface with generically reduced cone, W ⊆ (ℂ^×)⁴ a schön surface, and X × W free and rotund. Then
> X × W has infinitely many exponential points.

*Proof.* Theorem STR: (b) would give n ≥ 5. ∎

* This is Theorem N4 of `GLOBAL_N4.md` for these X and W, with a shorter proof.
* **No mixed configurations.** Two cylinders with different R, or a cylinder with a component on
  which (E) holds, do not make up C: every component with (E) gives points, and Theorem SR excludes
  the rest.

## 4. The quotient theorem, case A with r = 2

**Setting of §§4–5.** R ∈ 𝓡_min(W), r := dim R ≥ 2, k := n − r ≥ 2, coordinates y = (y′, z) ∈ ℂ^k ×
ℂ^r and s = (s′, s_R) with π(y) = y′. W′ is the closure of [π](W), a free curve in (ℂ^×)^k; B̄ is
the smooth completion of its normalisation B, and s′ = s′(p), p ∈ B. A *puncture* is a point P ∈ B̄
∖ B; there s′ = u^{u_P}h′(u), u a coordinate, u_P ∈ ℤ^k ∖ 0 and h′ holomorphic without zeros. (u_P ≠
0, as B → (ℂ^×)^k is finite.) So Σ_Pu_P = 0, and the u_P span ℝ^k, as W′ is free. B̃ is the
universal cover of B and l(p) := log s′(p), a holomorphic map B̃ → ℂ^k; over a disc around P a lift
is l = τu_P + log h′(e^τ), Re τ < log u₀. X ⊆ ℂⁿ is irreducible of dimension n − 2, with cone C.

*Case A* means that π(X) is dense in ℂ^k, *case B* that its closure is a hypersurface.

**Two facts from Ax's theorem** [lit: Ax, Ann. Math. 93 (1971), Thm. 3]: if holomorphic germs f₁, …,
f_N in one variable are ℚ-linearly independent modulo ℂ, then tr.deg ℂ(f_i, e^{f_i}) ≥ N + 1.
* (Ax1) l₁, …, l_k are algebraically independent over ℂ(B̄). (W′ is free, so tr.deg ℂ(l_i, s_i′) ≥
  k + 1.) In particular the curve p ↦ v + l(p) is Zariski dense in ℂ^k for every v.
* (Ax2) If f is algebraic over ℂ(B̄)(l₁, …, l_k) and e^f is too, then f = ρ·l + const with ρ ∈ ℚ^k.
  (Otherwise l₁, …, l_k, f are independent modulo ℂ, and the transcendence degree would be ≥ k + 2.)

### 4.1 The function on log W′

Let r = 2 and let X → ℂ^k be dominant (case A), so generically finite, with sheets z = z^{(j)}(y′),
j = 1, …, δ. For λ ∈ (ℂ²)^* let σ_l^λ ∈ ℂ(y′) be the elementary symmetric functions of the
λ·z^{(j)}. Put e := max_{l,λ} deg(σ_l^λ)/l, the degree of a rational function being that of the
numerator minus that of the denominator. Let σ̄_l^λ be the top part of σ_l^λ if its degree is el,
and 0 otherwise.
* So K^{−el}σ_l^λ(Kζ + d) → σ̄_l^λ(ζ) for K → ∞, locally uniformly off the zero set Σ₀ of the top
  forms of the denominators, for d bounded. The σ̄_l^λ(ζ), l ≤ δ, are the symmetric functions of δ
  points λ·A_j(ζ), and the multisets K^{−e}{z^{(j)}(Kζ + d)} converge to {A_j(ζ)}. Not all A_j are ≡
  0, and {A_j(cζ)} = {c^eA_j(ζ)}.
* Let Σ ⊇ Σ₀ be the proper closed cone that also contains the zero set of the top form of the
  discriminant of X → ℂ^k, the branch locus of the A_j and the set where two different A_j coincide.
  Near ζ₀ ∉ Σ there is a ball N such that the z^{(j)} are holomorphic on ⋃_{K≥K₀}K·N and the A_j on
  N, with K^{−e}z^{(j)}(K·) → A_j uniformly on N, suitably numbered (Lemma REG of `GLOBAL_N5.md`,
  step 4). Derivatives converge too.
* The generic fibre of W → W′ is the curve g(p, s_R) = Σ_{λ∈S}a_λ(p)s_R^λ = 0, a_λ ∈ ℂ(B̄)^×, S ⊆ ℤ²
  finite. S lies on no line, since no component of the generic fibre lies in a coset (Lemma FPₙ(a)).
  There is a finite B₀ ⊆ B such that (s′(p), s_R) ∈ W for p ∉ B₀ whenever g(p, s_R) = 0. So
    (Z) if e^{y′} = s′(p), p ∉ B₀, and G_j(y′, p) := g(p, e^{z^{(j)}(y′)}) = 0, then (y′,
    z^{(j)}(y′)) is an exponential point of X × W.

Write G_j = Σ_{λ∈S}t_λ, t_λ := a_λ(p)e^{λ·z^{(j)}(y′)}.

**Admissible sequences.** Let κ₀ ∈ ℝ^k, 2πiκ₀ ∉ Σ, K_l → ∞, k_l ∈ ℤ^k with k_l/K_l → κ₀, and
consider the points y′ = 2πik_l + l(p), so that e^{y′} = s′(p), in one of two ways:
* (i) T_l := 1, p in a compact part of B̃;
* (ii) p in the disc of a puncture P, l(p) = τu_P + log h′(e^τ), τ = T_lτ″ with T_l → ∞,
  T_l/K_l → ϑ ∈ [0, ∞), and τ″ in a compact part of {Re τ″ < 0, 2πiκ₀ + ϑτ″u_P ∉ Σ}.

> **Lemma LBT (no cancellation) [P].** Let e > 1 and let X be additively free. There is a null set
> 𝒩 ⊆ ℝ^k such that the following holds for κ₀ ∉ 𝒩 and every admissible sequence. Let 𝔡 be an open
> disc in the parameter p or τ″, and m_l ∈ ℝ such that K_l^{1−e}T_l^{−1}(log|t_λ| − m_l) → f_λ
> uniformly on 𝔡 for every λ ∈ S, f_λ harmonic or ≡ −∞, not all ≡ −∞. Put ψ := max_λf_λ. If no G_j
> has zeros on 𝔡 for l large, then ψ is harmonic on 𝔡, and it is the limit of
> K_l^{1−e}T_l^{−1}(log|G_j| − m_l).

*Proof.*
1. **Sizes of algebraic functions.** Let 0 ≠ f ∈ ℂ(X × B̄). *Claim:* for κ₀ off a null set depending
   on f, along a subsequence |log|f(y′, z^{(j)}(y′), p)|| ≤ C(T_l + log K_l) on some disc 𝔡′ ⊆ 𝔡. f
   satisfies an equation Σb_if^i = 0 with b_i ∈ ℂ(B̄)[y′], where the first and the last coefficient
   are not 0. So it suffices to treat 0 ≠ b ∈ ℂ(B̄)[y′]; upper bounds are clear.
   * In case (i), b(y′, p) = K_l^I(b^{top}(2πiκ₀, p) + o(1)), I the degree in y′, and for κ₀ off a
     proper algebraic subset of ℝ^k, b^{top}(2πiκ₀, ·) ≢ 0.
   * In case (ii), b = Σ_{i≥i₀}u^iβ_i(y′), u = e^τ, with polynomials β_i of degree d_i ≤ I and
     coefficients ≤ C^i. For κ₀ off a countable union of proper algebraic subsets, β_i^{top}(2πiκ₀)
     ≠ 0 for all i with β_i ≢ 0, so β_i(y′) = K_l^{d_i}(β_i^{top}(2πiκ₀ + ϑτ″u_P) + o(1)), not 0 for
     generic τ″. Let i run over the finitely many indices with d_i > d_{i′} for all i′ < i. The sum
     of the other terms is O(e^{−cT_l}) times one of these. The logarithms of their sizes differ by
     (d_i − d_{i′})log K_l + (i − i′)T_lRe τ″ + O(1). Along a subsequence T_l/log K_l converges in
     [0, ∞], and off finitely many lines Re τ″ = const these differences tend to ±∞. So one term
     dominates on some 𝔡′.
2. **The Wronskian.** Let D be a non-zero derivation of ℂ(B̄). Along y′ = v + l(p), v constant, D
   acts on functions of (y′, p) by D + Σ_i(Ds_i′/s_i′)∂_{y_i′}, and D^it_λ = ρ_{λ,i}t_λ with ρ_{λ,i}
   ∈ ℂ(X × B̄). Put 𝒲 := det(ρ_{λ,i})_{λ∈S, 0≤i<|S|}. *Claim:* 𝒲 ≠ 0. Otherwise, for generic v, the
   functions t_λ(p) on the curve y′ = v + l(p) are linearly dependent over ℂ. Let 𝔽 be the algebraic
   closure of ℂ(B̄)(l₁, …, l_k) in the field of germs; it is stable under D and contains a_λ and
   z^{(j)}(v + l). So the e^{λ·z}, z := z^{(j)}(v + l), are linearly dependent over 𝔽. Take a
   shortest relation Σb_λe^{λ·z} = 0, divide by one term and differentiate: the result is shorter,
   so each quotient b_λe^{λ·z}/(b_{λ′}e^{λ′·z}) is constant. So e^{w·z} ∈ 𝔽 for some 0 ≠ w ∈ ℤ², and
   w·z(v + l) = ρ·l + const, ρ ∈ ℚ^k, by (Ax2). By (Ax1) w·z^{(j)}(y′) = ρ·y′ + const on ℂ^k, and X
   lies in a rational hyperplane, against freeness.
3. **The lower bound.** Let 𝒩 contain the null sets of step 1 for 𝒲, its minors and the coefficients
   of D. Put 𝔪_l := K_l^{e−1}T_l. The functions H_l := 𝔪_l^{−1}(log|G_j| − m_l) are harmonic on 𝔡,
   and ≤ ψ + o(1) locally uniformly. Suppose a subsequence does not converge to ψ. By Harnack a
   subsequence converges locally uniformly to H, harmonic or ≡ −∞, with H ≤ ψ and H ≢ ψ. So on some
   disc 𝔡₁ ⊆ 𝔡 H ≤ ψ − 4ε, and we may suppose that ψ oscillates by less than ε on 𝔡₁, and that 𝔡₁
   satisfies step 1 for 𝒲, its minors and the coefficients of D. By Cauchy's estimates, on a smaller
   disc |D^iG_j| ≤ exp(m_l + 𝔪_l(max_{𝔡₁}ψ − 3ε) + C(T_l + log K_l)) for i < |S|. By Cramer's rule
   𝒲t_λ is a combination of the D^iG_j with minors of (ρ_{λ,i}) as coefficients. For the λ with
   |t_λ| maximal this gives |𝒲| ≤ exp(−ε𝔪_l + C(T_l + log K_l)). As e > 1, 𝔪_l/(T_l + log K_l) → ∞.
   This contradicts step 1 for 𝒲. ∎

### 4.2 The theorem

> **Theorem QA (quotient theorem, case A, r = 2) [P].** Let n ≥ 4, X ⊆ ℂⁿ irreducible, additively
> free and of dimension n − 2, W ⊆ (ℂ^×)ⁿ a free irreducible surface, and R ∈ 𝓡_min(W) with dim R =
> 2. Suppose that X → ℂⁿ/R_ℂ is dominant and that some sheet z = z(y′) of X over ℂⁿ/R_ℂ grows faster
> than linearly (e > 1). This holds if π(C) is not dense in ℂⁿ/R_ℂ. Then X × W has infinitely many
> exponential points.

*Proof.* If e ≤ 1, then for generic ζ the points (Kζ, z^{(j)}(Kζ)) ∈ X are O(K), and a limit of
their quotients by K is a point of C over ζ. So e > 1 if π(C) is not dense.

Suppose X × W has only finitely many exponential points. By (Z), no G_j has zeros at points with p ∉
B₀ and |y′| large. Let P(S) := conv S ⊆ ℝ², h_S(x) := max_{λ∈S}λ·x, ψ_j := h_S(Re A_j), ψ := Σ_jψ_j,
a continuous plurisubharmonic function on ℂ^k ∖ Σ₀. Let F₋ be the fan of the rays −ℝ_{≥0}u_P, with
the weights given by Σ_Pu_P = 0, and T₋ its 1-dimensional current on ℂ^k (§2 of `POSITIVE_MASS.md`).
It is spanning.
1. **Open leaves.** *ψ(2πiκ + τ′u_P) is harmonic in τ′ for Re τ′ < 0, off Σ, for every κ and P.* By
   continuity we may take κ = κ₀ ∉ 𝒩. Take K_l → ∞, k_l/K_l → κ₀ and T_l = K_l in (ii). As log|a_λ|
   = O(K_l) and e > 1, K_l^{−e}log|t_λ| → Re λ·A_j(2πiκ₀ + τ″u_P). By Lemma LBT ψ_j is harmonic on
   every small disc.
2. **Near iℝ^k.** *For almost every κ₀ ∈ ℝ^k, ψ is pluriharmonic in a neighbourhood of 2πiκ₀.* Let
   κ₀ ∉ 𝒩 be such that 2πiκ₀ ∉ Σ, and (λ − λ′)·A_j(2πiκ₀) ≠ 0 whenever (λ − λ′)·A_j ≢ 0. Fix j, K_l
   → ∞ and k_l/K_l → κ₀. Put c_λ := λ·z^{(j)}(2πik_l), E := DA_j(2πiκ₀), and along a subsequence let
   λ₀ maximise Re c_λ. Let S₀ be the set of λ with (λ − λ₀)·A_j ≢ 0. If λ ∈ S₀, (λ − λ₀)·E ≠ 0 by
   Euler's formula; otherwise (λ − λ₀)·E = 0. If S₀ = ∅ then A_j ≡ 0, and there is nothing to prove.
   Let
     T_l := max(1, K_l^{1−e}min_{λ∈S₀}Re(c_{λ₀} − c_λ)).
   *Claim: T_l ≥ cK_l for some c > 0.* Suppose T_l/K_l → 0 along a subsequence. For |l(p)| = O(T_l),
     (3) Re λ·z^{(j)}(2πik_l + l(p)) = Re c_λ + K_l^{e−1}(Re λ·E l(p) + o(T_l)).
   * *T_l bounded.* Use (i) with m_l := Re c_{λ₀}. Along a subsequence K_l^{1−e}Re(c_λ − c_{λ₀}) →
     γ_λ ∈ [−∞, 0], with γ_{λ₁} > −∞ for some λ₁ ∈ S₀. By (3) and Lemma LBT, ψ̂ := max_λ(γ_λ + Re
     λ·E l(p)) is harmonic on B̃, off a discrete set and hence everywhere, as it is continuous. So
     it is equal to one of the functions f_λ := γ_λ + Re λ·E l, say f_{λ₂}, and f_λ ≤ f_{λ₂} on B̃
     for all λ. So Re((λ − λ₂)·E l) is bounded above on B̃ for λ = λ₀, λ₁. Near P, l = τu_P + O(1)
     with any Im τ, so (λ − λ₂)·E u_P is real and ≥ 0. The sum over P is 0, so they all vanish, and
     as the u_P span, (λ − λ₂)·E = 0 for λ = λ₀, λ₁. So (λ₁ − λ₀)·E = 0, a contradiction.
   * *T_l → ∞.* Use (ii) with ϑ = 0 and the same m_l. Now K_l^{1−e}T_l^{−1}Re(c_λ − c_{λ₀}) → γ_λ,
     where γ_λ ≤ −1 for λ ∈ S₀, with equality for some λ₁, along a subsequence. log|a_λ| = O(T_l) is
     negligible. So max_λ(γ_λ + Re(λ·E u_Pτ″)) is harmonic on Re τ″ < 0, for every P, hence one of
     its terms. Near τ″ = 0 it is a term with λ ∉ S₀, with the slope of λ₀ and constant ≤ 0. So −1 +
     Re((λ₁ − λ₀)·E u_Pτ″) ≤ 0 for Re τ″ < 0, and (λ₁ − λ₀)·E u_P is real and ≥ 0 for every P. As
     before (λ₁ − λ₀)·E = 0, a contradiction.

   So Re(λ₀ − λ)·A_j(2πiκ₀) ≥ c for λ ∈ S₀. Near 2πiκ₀, ψ_j = Re λ₀·A_j, which is pluriharmonic.
3. **No mass.** *dd^c(ψT₋) = 0 on ℂ^k ∖ Σ₀.* μ := T₋ ∧ dd^cψ ≥ 0 is supported on Re^{−1}(F₋). By
   step 1 it vanishes over the open rays, off Σ, and by step 2 it vanishes near 2πiκ for κ in an
   open set of full measure. So off Σ it lives on a set of zero k-dimensional measure in iℝ^k. There
   ψ is Lipschitz, and the Chern–Levine–Nirenberg inequality gives μ(B(ζ, ϱ)) ≤ Cϱ^{−2}·ϱ·ϱ^{k+1} =
   Cϱ^k. So μ = 0 off Σ. And μ charges no nowhere dense analytic subset (step 4 of the proof of
   Lemma KZM of `POSITIVE_MASS.md`, which uses only that ψ is continuous).
4. **No poles.** *The σ̄_l^λ are polynomials.* P(S) has interior points. Replacing S by S − x₀, x₀ ∈
   int P(S), changes ψ by the real part of a rational function without poles off Σ₀, and we may
   suppose h_S ≥ ε₀|·|, ε₀ > 0, ψ ≥ 0. Let {q = 0} be the polar set of the σ̄_l^λ. Off it the A_j
   are roots of polynomials with holomorphic coefficients, so ψ is continuous and plurisubharmonic,
   and dd^c(ψT₋) = 0 there, by step 3 with its last argument. If q is not constant, step 2 of the
   proof of Proposition PF of `POSITIVE_MASS.md` gives a contradiction. It applies to the sheets A_j
   and the function ψ in place of Z_j and U, with φ := h_S: it uses only the growth of the sheets
   near one point of {q = 0}, that φ(0, ·) = h_S, and dd^c(ψT₋) = 0 off {q = 0}.
5. **End.** So the A_j are integral over ℂ[y′], ψ ≥ 0 is continuous on Re^{−1}(F₋) and dd^c(ψT₋)
   = 0. As e > 0, ψ(0) = 0. By Lemma SMP of `POSITIVE_MASS.md`, ψ = 0 at −τu_P for |τ| < ϱ, Re τ ≥
   0, in particular at the points −isu_P. Apply it again at these points; after finitely many steps
   ψ = 0 on iℝ^k near 0 and on the half-discs through its points in the directions −u_P. There Re
   A_j = 0 for all j. For real λ the symmetric functions of the −iλ·A_j are holomorphic and real on
   these half-discs, so constant, and equal to their value 0 at 0. So they vanish on iℝ^k near 0,
   and hence on ℂ^k: A_j ≡ 0 for all j, against the choice of e. ∎

* **What is new compared with Proposition D2_A** (`GLOBAL_N5.md`) and the charts of
  `MULT_UNPINNED.md`: no condition at any puncture. Irregular punctures (v_P ∈ Σ_X), degenerate ties
  and fibres that degenerate at the end of W′ are all allowed, and points over the compact part of
  W′ are included. The proof is by contradiction and does not say where the points are.
* Neither rotundity, nor schönness of W, nor a complete intersection, nor reducedness is used.

> **Example QK (points only over the compact part of W′ at leading order) [P].** Let n = 5, c :=
> −i/2π, X := {y₄ = c·y₂(y₁ + y₃), y₅ = c·y₃(y₁ + 2y₂)}, and W := {(φ₁, φ₂, φ₃)(t), s₅ = φ₁(t) + s₄}
> with φ_i = (t − p_i)/(t − q_i), p_i, q_i six distinct points. Here k = 3, u_P ∈ {±e₁, ±e₂, ±e₃}, C
> = D × ℂ² with D four distinct rational lines. For ζ = 2πiκ + τ′u_P, Re A(ζ) = 2Re(τ′)·(B₁, B₂)(κ,
> u_P), B_i the two bilinear forms. So on each open leaf Re A has a constant direction, hypothesis
> (Tie) of Proposition D2_A fails at every puncture, and ψ is harmonic on all open leaves. All of
> the mass is on iℝ³.

*Proof.* B_i(u_P, u_P) = 0 as the forms have no squares, and A(2πiκ) ∈ iℝ². So A(ζ) = A(2πiκ) +
2c·2πiτ′B(κ, u_P), with 2c·2πi = 2. If Re w·A = 0 at a point with Re τ′ < 0, then w·B(κ, u_P) = 0,
and the derivative required to be ≠ 0 in (Tie) is 2w·B(κ, u_P). The four lines are {y₂ = y₃ = 0},
{y₁ = y₂ = 0}, {y₁ = y₃ = 0} and {y₃ = −y₁, y₂ = −y₁/2}. ∎

## 5. The quotient theorem, case B

Now let X′, the closure of π(X), be a hypersurface of ℂ^k (case B), with r ≥ 2 arbitrary. The fibres
X_{y′} of X → X′ are hypersurfaces in ℂ^r. The problem is the case in which they are rational
hyperplanes {μ·z = c(y′)} and the character s^μ omits values on the fibres of W.

### 5.1 Omitted values do not catch the quotient points

> **Theorem OVA (omitted values) [P].** Let k ≥ 2, X′ ⊆ ℂ^k an irreducible hypersurface with cone Y
> at infinity, W′ ⊆ (ℂ^×)^k a free irreducible curve, B its normalisation, c an algebraic, possibly
> multivalued, function on X′ whose graph X̄ ⊆ X′ × ℂ is irreducible, and ω₁, …, ω_m non-zero
> algebraic functions on B. Suppose that X̄ is additively free, and that |c(y′)|/|y′| → ∞ over the
> generic point of every component of Y. Let Σ′ ⊊ X′ be closed and B₀ ⊆ B finite. Then there are
> infinitely many (y′, p) ∈ (X′ ∖ Σ′) × (B ∖ B₀) with e^{y′} = s′(p) and a value c(y′) with
> e^{c(y′)} ∉ {ω_i(p)}.

*Proof.* Suppose that for all but finitely many such (y′, p) every value of e^{c(y′)} is one of the
values of the ω_i(p). We call this (O). Let {G = 0} be the reduced equation of X′, Y₁ = {S = 0} a
component of Y, S irreducible of degree s₀ and multiplicity m₀ in the top form of G. *Homogeneous
expansions:* an algebraic function on a truncated cone K·N, K ≥ K₀, holomorphic there, is a
convergent series Σ_if_i of homogeneous functions of degrees α₁ > α₂ > ⋯ in ℤ/N₀, if N avoids a
proper closed cone. We call directions off finitely many such cones generic. For x ∈ ℝ^k we look for
solutions (y′, p)(x) of
  (4) y′ = 2πix + l(p), G(y′) = 0, and put 𝓑_i(x) := c(y′(x)) − log ω_i(p(x)).
For x ∈ ℤ^k this gives points with e^{y′} = s′(p), and (O) says that 𝓑_i(x) ∈ 2πiℤ for some i =
i(x). Two tools:
* (W) *Van der Waerden's theorem* [lit]: for every M there is N_M such that among N_M consecutive
  terms of a sequence coloured with m′ colours, m′ the number of branches of the ω_i, there is an
  arithmetic progression of M + 1 terms of one colour. So if (O) holds at the points x₀ + sd, s in
  an interval of N_M integers, then Δ_b^M𝓑_i(x₀ + ad) ∈ 2πiℤ for some i, a and b ≤ N_M, with Δ_bf(s)
  := f(s + b) − f(s) along d.
* (T) *Transcendence.* Let x₀, d ∈ ℤ^k, d a generic direction or a generic direction of q^⊥ in case
  III below, and suppose (4) has a solution (y′, p)(s) at x = x₀ + sd, analytic in s ≥ s₀, with p(s)
  not constant. *Then 𝓑_i(x₀ + sd) is not a polynomial in s.* Suppose it is Q(s). As G is not
  d-invariant, G(2πi(x₀ + sd) + l) = 0 makes s an algebraic function of l = l(p). So log ω_i(p) =
  c(y′) − Q(s) is algebraic over ℂ(l), and equal to ρ·l + const, ρ ∈ ℚ^k, by (Ax2). So
  c(2πi(x₀ + sd) + l) − Q(s) − ρ·l = const holds for l on a Zariski dense curve (Ax1), s = s(l),
  hence for l in an open subset of ℂ^k. The map l ↦ (y′, s), y′ = 2πi(x₀ + sd) + l, is an open
  embedding into X′ × ℂ. So c(y′) − ρ·y′ = Q(s) − 2πiρ·(x₀ + sd) + const on an open subset of X′ ×
  ℂ, and both sides are constant. Then c(y′) = ρ·y′ + const on X′, against the freeness of X̄.

**The cases.** (I) There are P, a non-empty open cone 𝒞 ⊆ ℝ^k, ϵ > 0 and a holomorphic algebraic
function τ₀(x) near {x ∈ 𝒞, |x| ≥ R} with G(2πix + τ₀(x)u_P + log h′(0)) = 0 and Re τ₀(x) ≤ −|x|^ϵ.
(II), (III) otherwise, see 2.
1. **When (I) fails, Y₁ is real.** There is a P with S not u_P-invariant, as the u_P span; fix one.
   Suppose that for all κ in some non-empty open set the polynomial S(2πiκ + τu_P) in τ has a root
   with Re τ < 0. Near Kτ there are m₀ roots of G(2πiKκ + log h′(0) + ·u_P), so (I) holds with ϵ
   < 1. So suppose there is no such open set. By κ ↦ −κ, the roots are imaginary for a dense set of
   κ, hence for all κ: for real κ the polynomial S(κ + tu_P) in t has only real roots. Dividing by
   the leading coefficient S_J(κ), S/S_J has real coefficients, so S̄S_J = SS̄_J. S is irreducible
   and deg S_J < deg S, so S | S̄, and S is real up to a factor. For generic κ the roots are real
   and simple, so the real points are Zariski dense in Y₁.
2. **Branches near Y₁(ℝ).** Let θ₀ ∈ Y₁(ℝ) be generic, L_θ ∈ (ℝ^k)^* the multiple of dS(θ) with
   L_θ·v = 1, for a fixed v ∈ ℚ^k with dS(θ₀)v ≠ 0. Near the ray of 2πiθ₀, X′ is a union of branches
   y′ = ϑ + ν(ϑ)v, ϑ ∈ Y₁, ν algebraic with homogeneous expansion Σν_i of degrees α_i < 1. *If Re
   ν_i(2πiθ) ≢ 0 on Y₁(ℝ) for some α_i > 0, (I) holds.* Let α be the largest such α_i. For x real
   write y₀′ := 2πix + log h′(0) + τu_P = 2πiKθ′ + δ, θ′ ∈ Y₁(ℝ) near θ₀, δ = log h′(0) + τ^♭u_P,
   |δ| = O(K^{α₁}) + O(1). As S is real, the real part of S(2πiKθ′ + δ − νv)/(2πiK)^{s₀−1} = 0 has
   the form L_{θ′}·Re(δ − νv) = o(|Re(δ − νv)|), and Re ν = K^α(Re ν_α(2πiθ′) + o(1)) + o(|Re δ|).
   So L_{θ′}·u_PRe τ^♭ = K^α(Re ν_α(2πiθ′) + o(1)). As Σ_PL_{θ₀}·u_P = 0 and not all terms are 0,
   there is a P for which Re τ^♭ ≤ −cK^α, for x in an open cone. This is (I).

   So if (I) fails, all ν_i with α_i > 0 are imaginary at the points 2πiθ, θ ∈ Y₁(ℝ). We distinguish
   * (II) Y₁ is not a rational hyperplane, or some ν_i ≢ 0 with α_i > 0;
   * (III) Y₁ = {q·ζ = 0}, q ∈ ℤ^k primitive, and ν_i ≡ 0 for α_i > 0.
3. **Case (I).** Take d ∈ ℤ^k ∩ 𝒞 generic and x = sd. By the implicit function theorem (∂_{u_P}G ≠ 0
   at a generic point), (4) has the solution y′ = 2πisd + τu_P + log h′(e^τ), τ = τ₀(sd) +
   Σ_{j≥1}ε_j(s)u₀^j, u₀ := e^{τ₀(sd)}, with ε_j algebraic and |ε_j| ≤ s^{Cj}. As ω_i =
   ω_{i0}u^{r_i}(1 + O(u^{1/N₀})) at P, r_i ∈ ℚ,
     𝓑_i(sd) = 𝓐_i(s) + 𝓔_i(s), 𝓔_i(s) = Σ_{j≥1}𝓔_{ij}(s)u₀(s)^{j/N₀},
   with 𝓐_i, 𝓔_{ij} algebraic, |𝓔_{ij}| ≤ s^{Cj}. As |u₀| ≤ e^{−s^{ϵ′}}, either 𝓔_i ≡ 0, or 𝓔_i(s) ≠
   0 for all large s; and 𝓔_i(s) = O(e^{−s^{ϵ″}}).
   * By (W) with M large there are i, b and infinitely many a ∈ ℕ with 𝓑_i((a + jb)d) ∈ 2πiℤ, 0 ≤ j
     ≤ M. As Δ_b^M𝓐_i → 0, Δ_b^M𝓑_i(a) = 0 for large a, so the algebraic function Δ_b^M𝓐_i is
     O(e^{−a^{ϵ″}}) at infinitely many a. So it is 0, and 𝓐_i is a polynomial of degree < M.
   * 𝓐_i/2πi has rational coefficients: if this is known for degrees > j₀, subtract those terms; the
     rest 𝓐′ has degree j₀ and values within O(e^{−a^{ϵ″}}) of a fixed lattice ℤ/N₁ at the points
     a + jb, so the constant Δ_b^{j₀}𝓐′ lies in ℤ/N₁. So 𝓐_i/2πi takes values in some ℤ/N₂ at the
     integers, and at a + jb it is within o(1) of ℤ. So 𝓐_i(a) ∈ 2πiℤ and 𝓔_i(a) ∈ 2πiℤ for large a,
     and 𝓔_i(a) = 0. So 𝓔_i ≡ 0.
   * So 𝓑_i(sd) is a polynomial, against (T). (p(s) is not constant, as it tends to P.)
4. **Case (II).** For x near the ray of θ₀ write x = θ(x) + 𝔫(x)v, θ(x) ∈ Y₁(ℝ), 𝔫 homogeneous of
   degree 1, d𝔫 = L_θ on Y₁. Put ν^+ := Σ_{α_i>0}ν_i, ν₀ := the term of degree 0, and
     t(x) := 2π𝔫(x) + iν^+(2πiθ(x)) ∈ ℝ.
   For y′ = 2πix + l(p) with l(p) bounded, y′ lies on the branch iff
     (5) L_{θ(x)}·l(p) + it(x) = ν₀(2πiθ(x)) + O(|x|^{−ϵ}), with ϑ = 2πiθ(x) + l(p) −
     (L_{θ(x)}·l(p) + O(|x|^{−ϵ}))v.
   Re L_{θ₀}·l maps B̃ onto ℝ, as both signs occur among the L_{θ₀}·u_P. So there is a non-critical
   p₀ of L_{θ₀}·l, off the exceptional points, with Re L_{θ₀}·l(p₀) = Re ν₀(2πiθ₀). Put t₀ :=
   Im(ν₀(2πiθ₀) − L_{θ₀}·l(p₀)). For t(x) near t₀ and x/|x| near θ₀/|θ₀|, (5) has a solution p(x)
   near p₀, analytic in t(x), x/|x| and |x|^{−1/N₀}. Let c = Σc_i, of degree e₁ > e₂ > ⋯, e :=
   e₁ > 1. Then
     (6) 𝓑_i(x) = c(2πiθ(x)) + |x|^{e−1}Φ(t(x), x/|x|, |x|^{−1/N₀}) + O(1) terms, analytic in the
     same variables, Φ(t, θ₀/|θ₀|, 0) = ϕ(t) := β·l(p_*(t)),
   where L_{θ₀}·l(p_*(t)) = ν₀(2πiθ₀) − it, and β ∈ (ℂ^k)^* is, up to a positive factor, Dc₁(2πiθ₀)
   on T_{θ₀}Y₁ and 0 on v.
   * *ϕ is not a polynomial.* Otherwise β·l = Q(L_{θ₀}·l) on B̃ for a polynomial Q. At P with
     L_{θ₀}·u_P ≠ 0, l = τu_P + O(1) with Re τ → −∞, so deg Q ≤ 1. So (β − q₀L_{θ₀})·l is constant
     for some q₀, and β = q₀L_{θ₀} by (Ax1). At v this gives q₀ = 0, so β = 0. But θ₀ ∈ T_{θ₀}Y₁ and
     Dc₁(2πiθ₀)·2πiθ₀ = ec₁(2πiθ₀) ≠ 0.
   * So for every M there are t₀ as above with ∂_t^Mϕ(t₀) ≠ 0. We find d_l ∈ ℤ^k and x_l ∈ ℤ^k,
     |x_l| → ∞, x_l/|x_l| → θ₀/|θ₀|, t(x_l) → t₀, such that for f_i(s) := 𝓑_i(x_l + sd_l), 0 ≤ s ≤
     N_M,
       (7) f_i^{(M)}(s) = E_l(∂_t^Mϕ(t₀) + o(1)), E_l ≠ 0, |E_l| ≤ Λ,
     with a given small Λ > 0, for all i. Then 0 < |Δ_b^Mf_i(a)| < 2π for all i, a and b ≤ N_M,
     against (W).
   * *Y₁ not a rational hyperplane.* By Baire we may choose θ₀ with L_{θ₀} ∉ ℝ·ℚ^k, |θ₀| = 1. By
     Dirichlet there are d_l ∈ ℤ^k, |d_l| → ∞, with 0 < η_l := 2πL_{θ₀}·d_l ≤ C/|d_l|. Let K_l be
     defined by K_l^{e−1}η_l^M = Λ′. So |d_l| ≤ CK_l^{(e−1)/M}. As L_{θ₀}(ℤ^k) is dense in ℝ there
     are x_l ∈ ℤ^k with t(x_l) → t₀, at a distance ϱ_l from K_lθ₀ + (t₀ − iν^+(2πiK_lθ₀))v/2π that
     grows as slowly as we like (d𝔫(x) = L_{θ(x)}, as 𝔫(x + av) = 𝔫(x) + a). Along x_l + sd_l:
     t′ = 2πL_{θ(x)}·d_l + O(K_l^{α₁−1}|d_l|) = η_l + O((ϱ_l + |d_l|)|d_l|/K_l) + O(K_l^{α₁−1}|d_l|)
     = η_l(1 + o(1)), t^{(j)} = O(K_l^{1−j}|d_l|^j) = o(η_l^j) for j ≥ 2, and
     (x/|x|)^{(j)} = O((|d_l|/K_l)^j) = o(η_l^j), if M is large, as η_l ≍ K_l^{−(e−1)/M} and α₁ < 1.
     So the M-th derivative of the middle term of (6) is K_l^{e−1}η_l^M(∂_t^Mϕ(t₀) + o(1)), that of
     the first is O(K_l^{e−M}|d_l|^M) = o(1), and that of the last o(1). This is (7), E_l = Λ′.
   * *Y₁ = {q·ζ = 0}.* Then v ∈ ℤ^k can be chosen with q·v = 1, 𝔫(x) = q·x, L = q. Let ν_α, α > 0,
     be the first term of ν^+, and d ∈ q^⊥ ∩ ℤ^k with ∂_dν_α(2πiθ₀) ≠ 0; it exists, as ν_α is
     homogeneous of degree α ≠ 0. Take d_l = d. On q^⊥, iν^+(2πi·) is unbounded with steps tending
     to 0, so there are x_l = θ_l + m_lv, θ_l ∈ q^⊥ ∩ ℤ^k, m_l ∈ ℤ, with θ_l/|θ_l| → θ₀/|θ₀| and
     t(x_l) → t₀. Now t′ = |x_l|^{α−1}(c₀ + o(1)), c₀ ≠ 0, t^{(j)} = O(|x_l|^{α−j}) = o(|t′|^j) for
     j ≥ 2, (x/|x|)^{(j)} = O(|x_l|^{−j}) = o(|t′|^j). So (7) holds with E_l = |x_l|^{e−1}(t′)^M ≍
     |x_l|^{e−1−M(1−α)} → 0 for M large. If M is
     so large that also Mα > 1, the first term contributes only O(|x_l|^{e−M}) = o(E_l).
5. **Case (III).** X′ is near the ray of 2πiθ₀, θ₀ ∈ q^⊥, given by q·y′ = ν(ϑ), ϑ = y′ − (q·y′)v ∈
   q^⊥ ⊗ ℂ, where v ∈ ℤ^k, q·v = 1, and ν = ν₀ + (terms of degree < 0) is not constant, as X′ is
   free. Let d ∈ q^⊥ ∩ ℤ^k be generic and w₀ := ν₀(2πid). The function s′^q is not constant on B̄,
   so it takes the value e^{w₀} at some p₀ ∈ B̄.
   * *p₀ ∈ B.* Lift p₀ to B̃ and choose m ∈ ℤ with 2πim + q·l(p₀) = w₀. At x = mv + x₁ + sd, x₁ ∈
     q^⊥ ∩ ℤ^k, (4) reads q·l(p) − q·l(p₀) = ν(ϑ) − w₀, ϑ = 2πi(x₁ + sd) + l(p) − (q·l(p))v. With a
     coordinate at p₀ in which the left side is t^μ, this is t^μ = Ψ(s^{−1/N₀}, t), Ψ holomorphic
     with Ψ(0, t) = 0. By the Weierstrass preparation theorem it has a solution t(s), a convergent
     series in s^{−1/N₁}, t → 0. If p(s) ≡ p₀, then ν(2πi(x₁ + sd) + const) = w₀ for all s. This
     does not hold for all x₁ ∈ q^⊥ ∩ ℤ^k, as ν is not constant. Fix x₁ for which it fails.
   * *p₀ = P is a puncture, and e^{w₀} is not taken on B.* Then q·u_P = 0, and s′^q omits e^{w₀} on
     B. Only finitely many values are omitted, and d is generic, so ν₀ is constant. Let ν_* ≢ 0 be
     the next term of ν, of degree −α′ < 0. At x = mv + sd, for a suitable m, and l = τu_P + log
     h′(u), u = e^τ, (4) reads c₁u^μ(1 + O(u)) = s^{−α′}ν_*(2πid)(1 + O(s^{−1/N₀}) + O(s^{−1}|τ|)),
     c₁ ≠ 0. By the implicit function theorem there is a solution u = c₂s^{−α′/μ}(1 + o(1)), given
     by a convergent series in s^{−1/N₁} and s^{−1}log s.
   * In both cases the real and imaginary parts of f_i(s) := 𝓑_i(x₀ + sd), x₀ := mv + x₁, belong to
     the Hardy field of ℝ_{an,exp} [lit: van den Dries–Macintyre–Marker] and are O(s^C). p(s) is not
     constant, so p(s) ∉ B₀ for s large. In a Hardy field f = O(s^C) implies f^{(M)} → 0 for M > C.
     By (W) there are i, b and infinitely many a with Δ_b^Mf_i(a) ∈ 2πiℤ, hence = 0. So Δ_b^Mf_i = 0
     for all large real s. A periodic germ in a Hardy field is constant, so f_i is a polynomial, by
     induction on M. This contradicts (T).

In all cases |y′| → ∞ in generic directions of Y, so y′ ∉ Σ′. (In case (I) the map x ↦ 2πix +
τ₀(x)u_P + log h′(0), extended to complex x, covers an open subset of X′, and d is generic.) ∎

* Only case (II) uses the growth of c. In cases (I) and (III) freeness suffices.
* **Near misses.** The omitted value can be approached exponentially. For k = 2, X′ = {y₁ = iy₂},
  c = 2πi((y₂/2πi)² + 1/2), W′ = {s₂ = 1 + s₁}, the quotient points near s₁ = 0 have y₂ = 2πik₂ +
  s₁ + O(s₁²), and e^c + 1 ≈ −2k₂s₁, |s₁| ≈ e^{−2πk₂}. This is why step 3 has to look at the terms
  𝓔_i (§9.2).

### 5.2 The theorem

> **Lemma FCH (characters that omit a value) [P].** Let Γ ⊆ (ℂ^×)^r be a free irreducible curve, g
> the genus of its completion Γ̄, h the number of its punctures and v_Q their vectors of orders. If
> s^μ, 0 ≠ μ ∈ ℤ^r, omits a value in ℂ^× on Γ, then Σ_Q|μ·v_Q| ≤ 4(g + h). So only finitely many μ
> occur, for all curves with given v_Q and bounded g.

*Proof.* s^μ has degree N := ½Σ_Q|μ·v_Q| > 0 on Γ̄. If it omits ω, its N points over ω, with
multiplicity, are punctures Q with μ·v_Q = 0. The multiplicity at Q is at most 1 + ord_Q of the form
dlog s^μ, whose zeros have total order ≤ 2g − 2 + h. So N ≤ h + 2g − 2 + h. The v_Q span ℝ^r as Γ is
free. ∎

> **Theorem QB (quotient theorem, case B) [P].** Let X ⊆ ℂⁿ be irreducible, additively free and of
> dimension n − 2, W ⊆ (ℂ^×)ⁿ a free irreducible surface, and R ∈ 𝓡_min(W) with 2 ≤ r := dim R ≤ n
> − 2. Suppose that X′, the closure of π(X), is a hypersurface of ℂⁿ/R_ℂ, and that dim π(C) ≤ n − r
> − 2. Then X × W has infinitely many exponential points.

*Proof.* Suppose there are only finitely many.
1. **The fibres are rational hyperplanes.** X′ is additively free, so the exponential points of X′ ×
   W′ are Zariski dense (Theorem PCZ and Corollary PCZ₁ of `DENSITY_CURVE.md`). For (y′, p) in a
   dense open 𝒢 ⊆ X′ × B, the components of X_{y′} are irreducible hypersurfaces of ℂ^r and those of
   W_p := {s_R : (s′(p), s_R) ∈ W} are free curves (Lemma FPₙ(a) of `GLOBAL_N5.md`). (Off a finite
   set of p the components of W_p form finitely many families with constant genus and constant
   vectors v_Q at the punctures, and a component is free iff its v_Q span R.) If (y′, p) ∈ 𝒢 is an
   exponential point and some component of X_{y′} has degree ≥ 2, or is {μ·z = c} with μ ∉ ℂ·ℚ^r,
   then Theorem PC of `PRODUCTS_CURVE.md` or Corollary PCZ₁ gives infinitely many exponential points
   over it. So the components of the generic fibre are hyperplanes {μ_j(y′)·z = c_j(y′)}, and at all
   but finitely many exponential points in 𝒢, [μ_j(y′)] is rational and the character s^{μ_j(y′)},
   μ_j(y′) ∈ ℤ^r primitive, omits the value e^{c_j(y′)} on W_p: otherwise there is z with e^z ∈ W_p
   and μ_j·z = c_j. Take these finitely many points out of 𝒢.
2. **One direction.** Shrinking 𝒢, the genera and the numbers of punctures of the components of W_p
   are bounded, and their vectors v_Q run through a finite set. By Lemma FCH, [μ_j(y′)] lies in a
   finite set at the exponential points in 𝒢. These are Zariski dense, so some [μ_j] is constant,
   and, X being irreducible, all [μ_j] are equal to one [μ], μ ∈ ℤ^r primitive.
3. **The omitted values.** So X = {(y′, z) : (y′, μ·z) ∈ X̄}, with X̄ ⊆ X′ × ℂ the irreducible graph
   of an algebraic function c, additively free as X is. For p off a finite set the values omitted by
   s^μ on W_p are among its values at the punctures Q with μ·v_Q = 0, finitely many algebraic
   functions ω_i(p). If (y′, p), off a proper closed subset of X′ and a finite subset of B, is an
   exponential point of X′ × W′ and some value e^{c(y′)} is not among the ω_i(p), then there is s_R
   ∈ W_p with s_R^μ = e^{c(y′)}, and as μ is primitive there is z with e^z = s_R and μ·z = c(y′):
   (y′, z) is an exponential point of X × W.
4. **Growth.** Y has pure dimension k − 1 > dim π(C). If |c(y′)|/|y′| stayed bounded on a sequence
   y′ → ∞ in X′ with directions tending to a point ζ′ ∉ π(C), then points (y′, z) ∈ X with |z| =
   O(|y′|) would give a point of C over ζ′. So the hypothesis of Theorem OVA holds, and it gives
   infinitely many (y′, p) as in step 3. ∎

* For n = 4 and C = m·Π_ℂ (k = r = 2, π(C) = 0) this completes case B of Theorem NR of
  `MULT_PLANES.md`.
* Condition (B2) of Proposition D2_B is not needed. That proposition gives density, which
  Theorem QB does not.

## 6. Structure and quotient together

> **Theorem STQ (what (S) and (Q) give) [P].** Let n ≥ 4, X ⊆ ℂⁿ a complete intersection of
> dimension n − 2 whose cone C is generically reduced, W ⊆ (ℂ^×)ⁿ a schön surface, X × W free and
> rotund. If X × W has only finitely many exponential points, then n ≥ 6, and C = π^{−1}(D) for one
> R ∈ 𝓡_min(W) with 3 ≤ dim R ≤ n − 3, and π(X) is dense in ℂⁿ/R_ℂ.

*Proof.* Theorem STR(b) gives R with C = π^{−1}(D), 2 ≤ r ≤ n − 3, D of codimension 2. By rotundity
π(X) is dense or a hypersurface (Lemma D2(c) of `PRODUCTS_SURFACE.md`). As dim π(C) = n − r − 2,
Theorem QB excludes the second case, and Theorem QA excludes r = 2 in the first. So 3 ≤ r ≤ n − 3,
and n ≥ 6. ∎

> **Corollary STQ₅ (n = 5) [P].** Let X ⊆ ℂ⁵ be a complete intersection of dimension 3 whose cone is
> generically reduced, W ⊆ (ℂ^×)⁵ a schön surface, and X × W free and rotund. Then X × W has
> infinitely many exponential points.

*Proof.* Theorem STQ. ∎

> **Corollary QM₄ (cones of planes without (E), n = 4) [P].** Let X ⊆ ℂ⁴ be an irreducible free
> surface and W ⊆ (ℂ^×)⁴ a free irreducible surface, X × W rotund. If every component of C is a
> rational plane at which (E) fails, X × W has infinitely many exponential points.

*Proof.* If W is invariant under a one-dimensional subtorus, this is Lemma CYL. Otherwise C = m·Π_ℂ
(Lemma G4m of `MULT_PLANES.md`), and Π ∈ 𝓡_min(W) (Lemma EC there; no fibration subspace has
dimension 1). π(C) = 0, so Theorem QA or Theorem QB applies. ∎

* Theorem N4MR of `MULT_GLOBAL.md` uses this for the cones C = m·Π_ℂ.

> **Corollary QU (unpinned sheets of varying direction, n = 4) [P].** Let X ⊆ ℂ⁴ be an irreducible
> free surface, W ⊆ (ℂ^×)⁴ a free irreducible surface, and Π ∈ 𝓡_min(W) a rational plane with Π_ℂ ⊆
> C. Suppose that some sheet Y′(z) of X over Π_ℂ is unpinned, with θ_Y ∈ (0, 1), and that its
> leading coefficient a (Lemma UP₁ of `MULT_UNPINNED.md`) does not have a constant direction. Then X
> × W has infinitely many exponential points. The other components of C are arbitrary.

*Proof.* a is homogeneous of degree θ = θ_Y ≠ 0 and has no constant direction, so det Da ≢ 0. Let a
be a local isomorphism at ζ₁, off the bad directions. K^{−θ}Y′(K·) → a near ζ₁, with derivatives. So
for K large every y′ in K^θN′, N′ a neighbourhood of a(ζ₁), is Y′(z) for some z with |z| ≥ cK ≥
c′|y′|^{1/θ}. So X → ℂ⁴/Π_ℂ is dominant, and e ≥ 1/θ > 1: otherwise all sheets would be O(|y′|) off
a neighbourhood of a proper cone. Theorem QA applies. ∎

* **Hypotheses.** (S) needs X to be a complete intersection with generically reduced cone, and W
  schön. (Q) needs none of this.

## 7. What is left of (Q): case A with r ≥ 3

Let C = π^{−1}(D) or, more generally, let π(X) be dense, and r ≥ 3. Now X_{y′} has dimension r − 2 ≥
1, and the fibre condition is not one equation on log W′. What survives is the count at weighted
scales. For rational e > 1 let X_e be the weighted initial cycle of X, the limit of {(y′/K, z/K^e) :
y ∈ X} for K → ∞, a cycle of dimension n − 2. Let Q run over the punctures of the generic fibre
curve of W → W′, with vectors v_Q ∈ R.

> **Proposition QC (weighted contacts) [P].** Let P be a puncture of W′ and Q one of the generic
> fibre. Suppose that, for some κ ∈ ℝ^k, κ_R ∈ ℝ^r, the map ℓ(λ, σ) := (λu_P + 2πiκ, σv_Q + 2πiκ_R)
> has an isolated intersection with X_e at a point with Re λ < 0, Re σ < 0. Then X × W has
> infinitely many exponential points.

*Proof.* On a model of W the point (P, Q) is a crossing of a curve D_j over P with v_j = (mu_P,
z_j), m ≥ 1, and a horizontal curve D_i with v_i = (0, v_Q), up to a positive factor. Near it s =
t_i^{v_i}t_j^{v_j}g, g ∈ (𝒪^×)ⁿ. Put t_j = e^{Kλ/m}, t_i = e^{K^eσ}, and choose κ_K ∈ ℤ^k, κ_{R,K} ∈
ℤ^r at a bounded distance from Kκ and K^eκ_R. The corresponding logarithms are y′ = Kλu_P + 2πiκ_K +
O(1), z = K^eσv_Q + 2πiκ_{R,K} + O(K). So (y′/K, z/K^e) = ℓ(λ, σ) + o(1), uniformly near the
contact, and holomorphic in (λ, σ). The rescaled X converges to X_e as a cycle. The intersection
number of the graph of ℓ with X_e in a small ball around the contact is positive, and it is
conserved for K large. So there is an exponential point with |y′| ≍ K. ∎

* **There is mass at some scale.** For some rational e₁ > 1 the mass of X_{e₁} for the fan −F′ ×
  −F_R of the logarithms is not 0 (Proposition MWC of `PRODUCT_MASS.md`). If it charges the open
  cones, Lemma KZM(d) of `POSITIVE_MASS.md` gives a contact as in Proposition QC, and X × W has
  infinitely many exponential points.

* **Mass off the imaginary points is enough**, except in one case. By Theorem WW of
  `WEIGHTED_WALLS.md`, if the mass of some X_e charges {Re y ≠ 0}, X × W has infinitely many
  exponential points, or X ⊆ {q·z = P(y′)} with q a rational covector on R and deg P ≥ 2.

> **Question QW (case A, r ≥ 3) [C].** Let C = π^{−1}(D) with 3 ≤ r ≤ n − 3 and π(X) dense. Does X ×
> W have infinitely many exponential points in the two cases left by Corollary WWQ of
> `WEIGHTED_WALLS.md`?
> * (i) X = {q·z = P(y′), G(y′, z̃) = 0}, 0 ≠ q ∈ (R ∩ ℤⁿ)^*, P a polynomial of degree ≥ 2, z̃ the
>   other coordinates of z, and the top form of G in z̃ is u(y′)g₀(z̃), with (b), (c) of Theorem PHX
>   of `FIXED_BASE.md`.
> * (ii) For every e > 1 the mass of X_e for −F′ × −F_R lies on iℝⁿ, and every component that
>   carries it is real and lies in {q·y′ = 0} or in {q·z = A(y′)}, with q a rational covector.

* **Both cases.** By Theorem FBM of `FIXED_BASE.md` §3 a component of the cones at infinity of the
  fibres X_{y′} can also be supposed to lie in a fixed hypersurface cone of R_ℂ, or the real
  symmetry (RS) holds. Theorems TLQ of `REAL_ZEROS.md` and FHM, ISL of `INTERMEDIATE_SCALES.md`
  settle most of the other components. §3 of the latter lists the three kinds that are left.
* **On (i).** All other G are settled by Theorem PHX, with points for which 2πiκ′ is fixed and only
  the lattice part of z tends to infinity. Left are the directions near real zeros of g₀; simple
  real factors of g₀ are settled, up to rational exceptions, by Corollary RZP of `REAL_ZEROS.md`.
* **On (ii).** For r = 2, §4 replaces the charts by an argument with one function on log W′. For r ≥
  3 there are two equations at the two scales K and K^{e₁}. All other real components of X_{e₁} with
  mass give points, outside (i) (Theorems RWD, RWH of `WEIGHTED_WALLS.md`). In (ii) the value of a
  character is prescribed by one equation, and the other one has to be solved at the same time.
* The first case is n = 6, k = r = 3.

## 8. Beyond products with a surface (sketch)

Nothing in this section is proved. Let X × W ⊆ ℂⁿ × (ℂ^×)ⁿ, dim W = e ≥ 3, dim X = n − e, L(ζ) the e
× n conormal matrix of a component C′, and (E): L∘dlog has rank e on W.
* **Real components.** The residue argument of Lemma RDE(a) should work for e-forms: if all residues
  at the e-fold crossings vanish, all residues vanish by induction on the strata, the form L₁(dlog
  s) ∧ ⋯ ∧ L_e(dlog s), L real, extends to W̃ and is (2πi)^e times a real class on W̃°. In the pure
  Hodge structure of weight e, F^e ∩ F̄^e = 0, so it vanishes. The proof of Lemma AS then gives
  points at real components in no rational hyperplane, without Gallinaro's theorem.
* **(S).** If (E) fails on C′, there should be a rational R with C′ + R_ℂ = C′ and dim[π_R](W) < e.
  But now dim W′ can be 1, …, e − 1. Lemma FPₙ(b), two minimal fibration subspaces span ℝⁿ, is
  special to surfaces, and with it Theorem SR. For W = W₁ × W₂ × W₃ there are fibrations over W_i
  and over W_i × W_j, and components of C may be cylindrical along different R. So (S) should give a
  flag or a family of subspaces, not one R.
* **(Q).** The argument of §4 needs a single equation on log W′, that is dim W′ = 1, dim X = dim
  ℂⁿ/R_ℂ and a hypersurface in T_R as fibre. For dim W′ ≥ 2, dim X = n − e ≤ n − r and rotundity
  leave room for systems of equations only. The quotient X′ × W′ is again a product, of smaller n
  and e, so in case B an induction is possible. It needs density for the quotient, and an analogue
  of Theorem OVA.
* **Non-products.** For V with surface fibres W_y the points of the quotient and the fibre equation
  depend on y also through the coefficients a_λ(y′, z). They are algebraic, so log|a_λ| = O(log K),
  and Lemma LBT should carry over if V has a limit product C × W₀ at the direction considered
  (`ASSEMBLY_E2.md` §4). (S) does not carry over as it stands, as W₀ varies with the point of ℙ(C).

## 9. Numerics [N]

**9.1 `num/realhyp_check.py` (Theorem RC(b)).** n = 5, X = {y₁ℓ(y) = 1, Q(y) + μ·y + c₂ = 0}, C′ =
{y₁ = 0, Q = 0}, coincidence value w* = 1 of χ = s₁, 120 digits.
* *Location (L1).* W = {(1 + a, α_i + β_iab, b)}: the fibre χ = 1 in W is a coset of T_{e₅}, with
  Lin(C′) = ℝe₅, and the second row has real part 11.18 on it at the chosen ξ, so there is no
  solution near the fibre itself. As the proof says, there are solutions over the exceptional
  curve ab = z of the point a = 0, b = ∞: Newton's method, started at the leading-order solution,
  converges for K from 10² to 10²⁴, with log|b|/log K → 1.
* *Location (L2).* W = {(1 + ab, a, b, 1 + a, 1 + b)}: χ omits 1, and the points run into the corner
  a = b = 0. The slope of log|a| in log K is −0.3179 from K = 10⁸ on, as predicted by
  −1/(1 + θ).

**9.2 `num/quotient_check.py` (Theorems QA and OVA).** 110 digits.
* *Part 1.* Example QK with explicit p_i, q_i and κ = (1, √2/2, −√3). On each open leaf Re A/Re τ′
  is constant, so (Tie) fails at every puncture. For K = 10, 10², 10⁴, 10⁸, 10¹⁶, Newton's method
  finds exponential points with k_l = Kκ rounded and t in the compact part of W′: |t| < 6, at
  distances 0.70 to 3.9 from the punctures, with residuals below 10^{−77}. This is the case T_l
  bounded in step 2 of the proof of Theorem QA.
* *Part 2.* The example of the remark on near misses after Theorem OVA, with fibre s₄ = 1 + s₃. At
  the quotient points with k₂ = 1, …, 8, |e^{y₃} + 1| falls from 3.7·10⁻³ to 2.4·10⁻²¹, and its
  ratio to 2k₂|s₁| tends to 1. It is never 0, so each of them carries exponential points, with Re y₄
  → −∞.

The checks illustrate the statements and prove none of them. Theorem QA was not tested for an X with
poles or branching of the A_j, and case (II) of Theorem OVA was not tested.
