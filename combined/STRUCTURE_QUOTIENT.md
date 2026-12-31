# Structure and quotient: products with a surface, n ≥ 5

**State.** Setting: X ⊆ ℂⁿ an irreducible complete intersection of dimension n − 2 with cone C at
infinity, W ⊆ (ℂ^×)ⁿ a free irreducible surface. The aim is an induction on n in two parts: *(S)* if
every component of C is bad, then W is fibred in cosets of a subtorus T_R and every component of C
is cylindrical along R_ℂ; *(Q)* then exponential points of a quotient problem lift. All proofs are
written out here and not checked by an outside expert.
* §1. Lemma AS: for real L with (E), L·log|s| maps W onto ℝ². This is the case dim W = 2, L real of
  Gallinaro's theorem, from the tropical mass of `POSITIVE_MASS.md`. So a real component in no
  rational hyperplane gives points, with a proof that does not use Gallinaro's theorem
  (Theorem RC(a)).
* §2. Theorem RC(b): for free X, a real component in exactly one rational hyperplane at which (E)
  holds gives points. So kind 2 of Theorem Nₙ (`GLOBAL_N5.md`) is empty, for every n.
* §3. **Theorem STR, the structure theorem (S).** For n = 5, and for every n if W has no
  exceptional cones (Question EX of `POSITIVE_MASS.md`).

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
> * (a) W is not invariant under a one-dimensional subtorus. Every component of C is either
>   cylindrical along some R ∈ 𝓡_min(W) with dim R ≥ 2, or an exceptional cone (non-real, with (E),
>   of tropical mass 0), which needs n ≥ 6.
> * (b) If no component of C is exceptional, for instance if n = 5, then there is one R ∈ 𝓡_min(W),
>   2 ≤ r := dim R ≤ n − 3, with C + R_ℂ = C. So C = π^{−1}(D), π: ℂⁿ → ℂⁿ/R_ℂ, D a complete
>   intersection cone of codimension 2 in ℂⁿ/R_ℂ, and W is fibred by curves in T_R-cosets over a
>   free curve W′ in (ℂ^×)ⁿ/T_R. In particular n ≥ 5.

*Proof.*
1. The first statement of (a) is Lemma CYL of `PRODUCTS_SURFACE.md`, with Theorem PCZ or Lemma AH.
   Let C′ be a component of C. If (E) fails on C′, it is cylindrical along some R ∈ 𝓡_min(W) (Lemma
   RDE(b) of `POSITIVE_MASS.md`), and dim R ≥ 2, as a one-dimensional R would make W T_R-invariant.
2. Suppose (E) holds on C′. If C′ is real, it lies in no rational hyperplane, in exactly one, or in
   two independent ones, and then it is a rational (n − 2)-plane. Theorem RC(a), (b) and Corollary
   RPₙ (`GLOBAL_N5.md`) give infinitely many exponential points, a contradiction. If C′ is not real,
   Theorem NMP of `POSITIVE_MASS.md` gives them unless μ_F(C′) = 0, and then n ≥ 6 (Theorem PM(b)).
3. (b) is Theorem SR(c), (d) of `GLOBAL_N5.md` and Lemma FPₙ(a). ∎

> **Corollary STR₄ (n = 4 without Gallinaro's theorem) [P].** Let X ⊆ ℂ⁴ be a complete intersection
> surface with generically reduced cone, W ⊆ (ℂ^×)⁴ a schön surface, and X × W free and rotund. Then
> X × W has infinitely many exponential points.

*Proof.* Theorem STR for n = 4: there are no exceptional cones, and (b) would give n ≥ 5. ∎

* This is Theorem N4 of `GLOBAL_N4.md` for these X and W, with a shorter proof.
* **Mixed configurations.** By (a) the only mixed configurations left contain an exceptional cone.
  Two cylinders with different R, or a cylinder with a component of kind 2, do not make up C: every
  component with (E) and mass gives points, and Theorem SR excludes the rest.

## 4. Numerics [N]

**4.1 `num/realhyp_check.py` (Theorem RC(b)).** n = 5, X = {y₁ℓ(y) = 1, Q(y) + μ·y + c₂ = 0}, C′ = {y₁ = 0,
Q = 0}, coincidence value w* = 1 of χ = s₁, 120 digits.
* *Location (L1).* W = {(1 + a, α_i + β_iab, b)}: the fibre χ = 1 in W is a coset of T_{e₅}, with
  Lin(C′) = ℝe₅, and the second row has real part 11.18 on it at the chosen ξ, so there is no
  solution near the fibre itself. As the proof says, there are solutions over the exceptional
  curve ab = z of the point a = 0, b = ∞: Newton's method, started at the leading-order solution,
  converges for K from 10² to 10²⁴, with log|b|/log K → 1.
* *Location (L2).* W = {(1 + ab, a, b, 1 + a, 1 + b)}: χ omits 1, and the points run into the corner
  a = b = 0. The slope of log|a| in log K is −0.3179 from K = 10⁸ on, as predicted by
  −1/(1 + θ).
