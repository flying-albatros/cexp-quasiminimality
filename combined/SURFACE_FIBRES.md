# Non-products with surface fibres (M2 step 5)

This note starts milestone M2 step 5 of ROADMAP §7.3: V satisfying (CI) with fibres of dimension
e = 2 that is not a product. The product half of M2 is `ASSEMBLY_E2.md`.
* Part 1 (§§1–4) covers the charts that use only the fibre fan Σ: the real-part regime, and the
  end charts reached from smooth real points. Sections 2 and 4 hold for every fibre dimension e.
* Part 2 (§5) adds the K-adic Kronecker charts at smooth real points, through the K-adic tropical
  surface of the fibre.
* Part 3 (§6) treats omitted coincidence values when the fibre equations have equal degrees, so
  that the K-adic structure is that of a product with a moving fibre.
* Part 4 (§7) transfers the charts at non-reduced real components, and records what transfers of
  the case where (E) fails.

**Status.**
* **Lemma ZR_V [P], new (§2).** At a non-degenerate K-adic end chart (Theorem KGER) on a maximal
  cone of Σ, condition (ZR) holds at generic points of the contact manifold, unless the component
  of C_X lies in a rational hyperplane. So density at end charts of non-products no longer needs
  the irrationality condition (I) (Corollary Z_KV).
  * This is the form of Lemma ZR_E (`CURVE_FIBRES.md` §7a, e = 1) for every e.
  * The exception is new for e ≥ 2. It is an aligned resonance, and for products Theorem Z_m
    covers it. For non-products with e = 2 it is Proposition Z_q.
* **Proposition Z_q and Corollary Z_KV′ [P], new (§2b).** For e = 2 the exception of Lemma ZR_V
  goes away. On a component in a rational hyperplane q^⊥, a non-degenerate end chart still gives
  Zariski-dense exponential points when V is free.
  * The hyperplane fixes the direction of Re ω. So the leading terms can tie only along an edge in
    the direction qV, where the oscillating factors are 1 on a sublattice.
  * The tie is then a polynomial in e^{q·y/m₀} with coefficients algebraic on X. One-variable
    Lindemann–Weierstrass and freeness exclude it.
  * So for e = 2, every non-degenerate contact on a maximal cone of Σ gives density (Corollary
    Z_KV′). For e ≥ 3 the same holds under a condition (OPEN) on the directions of Re ω.
  * `num/zq_check.py` checks the chart structure on an example, with a non-free control.
* **Theorem E₂_V [P], new (§3).** Lemma E₂ for non-products, with the fibre fan Σ and Theorem
  KGER. Pushing the direction off a smooth real point of C with dim R ≤ 1 gives exponential
  points, and Lemma ZR_V gives density.
  * It refines Lemma E₂ (general V) of `GENERAL_V.md` §5a. That lemma uses GER at the boundary of
    the limit fibre T₁(ξ₀), which needs a solution of GER's leading system. Where that system has
    none, KGER's weights still give points; the example of §8 is of that kind.
  * Lemmas E₂′ and TC carry over (Lemmas E₂′_V and TC_V).
* **Corollary Mg_V [P], new (§4).** Suppose V satisfies (CI) with fibres of any dimension e, C_X is
  generically reduced of pure dimension n − e, and the fibre satisfies TRI* along the maximal cones
  of Σ. Then for almost every g ∈ GL_n(ℂ) the exponential points of V_g := {(gy, s) : (y, s) ∈ V}
  are Zariski dense.
  * This is Corollary M2g of `ASSEMBLY_E2.md`, for non-products and every e.
  * Its Lemma RP fills a step that the proof of Corollary M2g took for granted: for almost every g,
    if gC has non-zero real points, it has real points at which it is smooth, with R = 0.
* **Lemma X₂ and Theorem PS_V [P], new (§5, part 2).** Lemma X₂ compares two degrees of the
  K-adic tropical surface T(ζ₀): that of its recession fan and that of its star at 0, the fan of
  the limit fibre. When the first is larger, ker G crosses T(ζ₀) away from 0, and at a transverse
  crossing a cell chart puts an exponential point over every lattice point near Kξ₀, with no
  Kronecker or coincidence condition. Theorem PS_V collects the charts at a smooth real point:
  * E₂_V when dim R ≤ 1, now including rational r. For a product, Lemma Q makes E₂ blind there
    when the coincidence value is omitted; for a non-product it does not;
  * cell charts and Corollary GG_K at K-adic crossings in real type;
  * Corollary GG at a = 0.

  Density holds there off rational hyperplanes (Lemma ZR_V, Theorem ZI_KK with (I)).
* **Theorem CC_ED [P], new (§6, part 3).** Under (ED), each fibre equation having coefficients of
  one y-degree, the fibre over y = Kζ₀ + Z is a member of an algebraic family through the limit
  fibre. Then Theorems LS₂(α), LS₂(β), LS₂c, GC and BC₂ hold for V. The only change is that the
  next-order term N₁′ acquires a coupling term: the first-order variation of the coincidence
  function along the family. A heuristic recasts all these charts as the e = 1 K-adic theory
  on the coincidence curve 𝒞 ∩ {s^q = w*(1 + ϖ/K)}, which suggests the route without (ED).
* **Numerics** (§8).
  * `num/e2v_check.py` checks Theorem E₂_V for n = 4, with R = ℝr and the sign condition, at an end
    where GER's leading system has no solution in the torus. There r is proportional to a rational
    vector. It also runs a control cone without the sign condition.
  * `num/cc_check.py` checks Theorem CC_ED on a corner chart where N₁′ vanishes identically, so that
    the product chart is absent at this order. The coupling alone carries the points, to K = 10³⁰,
    with the coupled prediction exact to 2·10⁻²⁸.
* **Proposition E⁺₂_V, Corollaries Z⁺₂_V and KS₂_V [P], new (§7a, part 4).** Theorem E⁺₂,
  Corollary Z⁺₂ and Corollary KS₂ transfer.
  * The end of W at a corner becomes the K-adic end of the fibre, whose logarithmic drift lies
    strictly below the steepest edge of the composite Newton polygon.
  * Density uses the log-Puiseux approximants of Theorem Z_E⁺.
  * In the blind case, transverse K-adic crossings of ker(∇S; ∇F₂) give cell charts with no
    condition at all.
  * §7b records what transfers of D2: the structure lemma at the level of the limit fibre, but
    not the charts.
* **Not here** (§9): omitted coincidence values at non-transverse crossings without (ED); the D2
  charts for non-products; density on components in rational hyperplanes at the Kronecker-type
  charts (the rational real type of §5), and at end charts for e ≥ 3 without (OPEN); density at
  the log-scale charts. The assembled statement for non-products is Theorem M2_V
  (`ASSEMBLY_E2.md` §4).
* Nothing here is machine-checked, and it needs an independent check.

---

## 1. Setting

* **(CI)** with fibres of dimension e ≥ 1 (`FIBRE_FAN.md` §1).
  * V = Z(Φ₁ − x₁, …, Φ_e − x_e, G_{e+1}, …, G_n) ⊆ ℂⁿ × (ℂ^×)ⁿ is irreducible of dimension n.
  * X := {Φ = x} is irreducible of dimension n − e.
  * F_k := Φ_{k,top} has degree d_k, and C := C_X = Z(F₁, …, F_e) is assumed of pure dimension
    n − e. A *component* is an irreducible component C′ of C.
  * C_reg denotes the points of C at which DF has rank e. There C is smooth and reduced, and the
    rows of L(ζ) := DF(ζ) span the conormal space. C_reg is dense in C when C is generically
    reduced.
  * From §3 on, e = 2.
* **The fibre fan Σ** (`FIBRE_FAN.md` §1) is Trop(V_y) for generic y ∈ X, a balanced fan of
  dimension e.
  * It governs the exponential scale, Re y = K·Re ζ + O(log K) with Re ζ ≠ 0. There the fibre
    coefficients grow only polynomially in K, so only Σ is seen.
  * Fix a unimodular fan structure on Σ. For a maximal cone σ = cone(V), (V | E) is a ℤ-basis and
    s = u^Vτ^E.
* **End charts.** Theorem KGER (`FIBRE_FAN.md` §3) at ζ₀ = Vω₀ + 2πiθ, Re ω₀ < 0, with a K-adic
  weight v and a zero t₀ of the K-adic initial system L^{(v)}(ζ₀, ·), gives exponential points
  y_K = K(Vω_K + 2πiθ) + (log K)Ev + E log t_K whenever Kθ ∈ ℤⁿ.
* **(TRI) and (TRI*) along σ on a component C′.**
  * (TRI) is the condition of `FIBRE_FAN.md` §4, on the one component C′. There is a
    ℂ^×-invariant Zariski-closed B_σ ⊊ C′, such that every ζ ∈ C′ ∖ B_σ has c⁰_{j,α}(ζ) ≠ 0 for
    all j, α, and L^{(v)}(ζ, ·) = 0 has an isolated zero for some v.
  * (TRI*) asks in addition that the zero be **non-degenerate** (invertible Jacobian), off a
    closed B*_σ ⊊ C′. This is what (N_K) of `DENSITY_IRRATIONAL.md` §5b asks of the fibre.
  * B*_σ is ℂ^×-invariant for the same reason as B_σ, because
    L^{(v)}(λζ, t) = λ^{M_j}L^{(v)}(ζ, λ^{−v}t).
  * For a product, (TRI*) says that W has a regular end along σ.
* **Contacts.** A point ζ₀ ∈ C′ is a *regular contact on σ* if:
  * Re ζ₀ ∈ −relint σ;
  * ζ₀ ∈ C_reg, so that C = C′ near ζ₀;
  * L(ζ₀)V is invertible.

  It is *non-degenerate* if moreover ζ₀ ∉ B*_σ. Then (N_K) holds at ζ₀, and Theorem KGER applies
  after θ is perturbed to a rational value.
* **Two facts about Σ.**
  * **(Σ1) Connectivity.** Σ is connected through codimension one.
    * Over an algebraic closure 𝕃 of ℂ(X), the generic fibre may be reducible. Its components are
      permuted transitively by Gal(𝕃/ℂ(X)).
    * For τ ∈ Gal(𝕃/ℂ(X)), in_w(τf) = τ(in_w f) for the trivial valuation. So conjugate components
      have the same tropicalization, and each has tropicalization Σ.
    * Cartwright–Payne (*Connectivity of tropicalizations*, 2012) applies to one of them.
  * **(Σ2) Signs.** Let U := span_ℝ Σ, a rational subspace. A component Y of the generic fibre
    lies in a coset of the subtorus T_U and is free there. So a linear form r takes both strict
    signs on Σ iff r ∉ U^⊥.
    * For m ∈ U^⊥ ∩ ℤⁿ, Trop(Y) ⊆ m^⊥. Then s^m has neither zeros nor poles on the boundary of a
      tropical compactification of Y, which is complete (Tevelev). So s^m is constant on Y.
    * Suppose r ∉ U^⊥ and r ≥ 0 on Σ. Then the cone {m ∈ U* : m ≥ 0 on Σ} is rational polyhedral
      and contains r|_U ≠ 0, so it contains a non-zero lattice point m.
    * s^m then has order m·v_ρ ≥ 0 along every boundary divisor of the tropical compactification
      of Y in its coset. So it is regular on a complete normal variety, hence constant.
    * Then Trop(Y) ⊆ m^⊥ ∩ U ⊊ U, a contradiction.
  * For a product, Σ = Trop(W), and U = ℝⁿ iff W is free.
  * For a free non-product, U ≠ ℝⁿ can happen: the fibres may lie in cosets {s^m = f(y)} with f
    non-constant on X. This is the e = 2 form of the case (NF) of `CURVE_FIBRES.md` §7f.
* **The K-adic tropical surface** T(ζ) of `CURVE_FIBRES.md` §§1 and 7b governs the logarithmic
  scale at real directions. Part 1 does not use it.

## 2. Density at K-adic end charts without (I) (Lemma ZR_V)

* For products, Theorem Z_m (`DENSITY_EM.md`) gives density at every E_m chart, by a vertex and
  face argument on algebraic approximants.
* For non-products the approximants involve log K and logarithms of algebraic functions. That
  argument is then open in general (`FIBRE_FAN.md` §6). §2b does the case that Lemma ZR_V below
  leaves, for e = 2.
* Theorem ZI_K (`DENSITY_IRRATIONAL.md` §5b) gives density at a non-degenerate end chart under (I),
  and its resonant form under (ZR).
* For e = 1, Lemma ZR_E (`CURVE_FIBRES.md` §7a) shows that resonant contacts satisfy (ZR). Here is
  the statement for every e.

> **Lemma ZR_V (resonant end charts) [P].** Let ζ₀ ∈ C′ be a regular contact on σ = cone(V).
> Let M be the set of ζ ∈ C′ in a small connected neighbourhood of ζ₀ with Re ζ ∈ span_ℝ V, and
> put θ(ζ) := Im ζ/2π.
>   (1) M is a totally real submanifold of C′ of real dimension n − e = dim_ℂ C′, and its points
>       are regular contacts. A proper Zariski-closed subset of C′ meets M in a closed nowhere
>       dense set. In particular, under (TRI*) the non-degenerate contacts are dense in M.
>   (2) θ mod span_ℝ V is a local diffeomorphism from M to ℝⁿ/span_ℝ V. There is a saturated
>       lattice Q ⊆ ℤⁿ such that, outside a meagre subset of M, the q ∈ ℤⁿ with q·θ(ζ) = 0 are
>       exactly those of Q. The map q ↦ qV is injective on Q ⊗ ℝ, so ρ := rank Q ≤ e.
>   (3) Suppose ζ₀ is non-degenerate and C′ lies in no rational hyperplane. Then at every ζ ∈ M
>       outside a meagre subset, the end chart at ζ satisfies (I) if ρ = 0, and (ZR) if ρ ≥ 1.
>       So the exponential points of V are Zariski dense in V.
>   (4) Suppose C′ ⊆ {q·y = 0} for some q ∈ ℤⁿ ∖ 0. Then q ∈ Q and qV ≠ 0. Every end chart on M is
>       an aligned resonance: its limit data lie in a proper section {s̃^q = e^{q·η}} of the limit
>       problem.

*Proof.*
1. **(1)** Near ζ₀, C′ is a complex manifold, and ℂⁿ = T_ζC′ ⊕ span_ℂ V because L(ζ)V is
   invertible.
   * So ζ ↦ Re ζ mod span_ℝ V is a submersion at ζ₀. Indeed, write x ∈ ℝⁿ as w + Va with
     w ∈ T_ζC′ and a ∈ ℂ^e; then Re w ≡ x. Hence dim_ℝ M = 2(n − e) − (n − e) = n − e.
   * If w and iw lie in T_ζM, then Re w and Re(iw) = −Im w lie in span_ℝ V, so
     w ∈ span_ℂ V ∩ T_ζC′ = 0. So M is totally real, and T_ζM spans T_ζC′ over ℂ.
   * Let f be holomorphic on a connected open piece of C′ near ζ₀, and suppose it vanishes on an
     open subset of M. Then all its complex derivatives vanish there, so f ≡ 0.
   * A proper Zariski-closed subset of C′ lies, near ζ₀, in the zero set of a polynomial that does
     not vanish identically on C′ (C′ is irreducible). So it meets M in a nowhere dense set.
   * The conditions defining a regular contact are open, and hold at ζ₀.
2. **(2)** Suppose w ∈ T_ζM has Im w ∈ span_ℝ V. Then w ∈ span_ℂ V ∩ T_ζC′ = 0. So the
   differential of θ mod span V is injective, and both sides have dimension n − e.
   * For q ∈ ℤⁿ ∖ 0, q·θ is real-analytic on the connected manifold M. So it vanishes
     identically or on a closed nowhere dense set.
   * Let Q be the set of q for which it vanishes identically. Q is a saturated lattice, and
     θ(M) ⊆ Q^⊥. Outside the countably many nowhere dense sets of the other q, the relations are
     exactly Q.
   * The tangent spaces of θ(M) are complementary to span_ℝ V and lie in Q^⊥. So
     Q^⊥ + span_ℝ V = ℝⁿ.
   * A vector q ∈ Q ⊗ ℝ with qV = 0 annihilates both summands, so q = 0.
3. **(3), the limit problem.** Non-degeneracy is an open condition, so the points of M near ζ₀
   are non-degenerate. At such a ζ, the limit problem of Theorem ZI_K and of its resonant form is
   V_lim = A × B, with δ(η, s̃) := s̃e^{−η} (`DENSITY_IRRATIONAL.md` §§5 and 5b). Here:
   * A := {η : L(ζ)η + c = 0} is an affine space with direction space ker L(ζ);
   * B := {ũ^V t(ζ)^E : ũ ∈ (ℂ^×)^e} is the orbit through the KGER zero.

   Two facts about V_lim:
   * δ is a local biholomorphism on all of V_lim, because ker L(ζ) ∩ span_ℂ V = 0.
   * δ is onto (ℂ^×)ⁿ. Write y = Va + Eb. The coordinate b maps A isomorphically onto ℂ^{n−e},
     again because ker L(ζ) ∩ span_ℂ V = 0. So t e^{−b(η)} takes every value, and ũ is free. Hence
     δ^{−1}(K) ≠ ∅ for every compact subtorus K.
4. **(3), the criterion.** Take ζ off the meagre set of (2), so that its relation lattice is Q.
   If ρ = 0, (I) holds and Theorem ZI_K applies. If ρ ≥ 1, Proposition ZR′ gives (ZR) as soon as
   no non-zero r ∈ ℚ^ρ makes r·Qη constant on the germ 𝒢 of that proposition.
   * Π = (Qη, s̃^Q) maps A × B onto A_Q × W_Q, with A_Q := Q(A).
   * On B, s̃^Q = ũ^{QV}·(constant), and QV has rank ρ by (2). So W_Q = (ℂ^×)^ρ, and Π is open
     on A × B.
   * So 𝒢 is the graph of exp over an open subset of A_Q.
   * Hence r·Qη is constant on 𝒢 iff (rQ)·η is constant on an open subset of A, that is, iff rQ
     lies in the row space of L(ζ).
5. **(3), generic ζ.** For q ∈ ℤⁿ ∖ 0, let Z_q be the Zariski closure of
   {ζ ∈ C′ ∩ C_reg : q ∈ row space of L(ζ)}.
   * If Z_q = C′, then q annihilates T_ζC′ at every point of C′ ∩ C_reg. So q·y is constant on
     the connected manifold C′_reg, hence 0, because C′ is a cone. That puts C′ in a rational
     hyperplane, which is excluded.
   * So each Z_q is proper, and it meets M in a nowhere dense set, by (1).
   * Off the meagre union of these sets and of the set in (2), no non-zero rational vector lies
     in the row space of L(ζ). So the criterion holds, and (ZR) holds.
   * Density then follows from Theorem ZI_K under (I), and from its resonant form under (ZR):
     Theorem ZR's argument with this V_lim, as in `DENSITY_IRRATIONAL.md` §5b.
6. **(4)** q·ζ = 0 on M gives q·θ ≡ 0, so q ∈ Q, and qV ≠ 0 by (2).
   * Since q·y vanishes on C′, q lies in the row space of L(ζ) for every ζ ∈ M. So q·η takes a
     constant value c_q on A.
   * At exponential points the twist lies in K ⊆ {w^q = 1}. So the limit data, which lie in
     δ^{−1}(K), satisfy s̃^q = e^{q·η} = e^{c_q}.
   * On B, s̃^q = ũ^{qV}·(t^E)^q is non-constant, because qV ≠ 0. So this is a proper section of
     V_lim: an aligned resonance in the sense of `DENSITY_IRRATIONAL.md` §5. ∎

> **Corollary Z_KV (density at end charts) [P].** If some component C′ of C has a non-degenerate
> contact on a maximal cone of Σ, and C′ lies in no rational hyperplane, then the exponential
> points of V are Zariski dense in V. This applies at the contacts of Theorems G_V and E₂_V and of
> Lemmas E₂′_V and TC_V.

*Remarks.*
* **e = 1.** C′ = Z(R) is a hypersurface, and contacts lie on rays v. If C′ = q^⊥, (2) would give
  q·v ≠ 0, while q·Re ζ = 0 with Re ζ ∈ ℝv. So a rational hyperplane has no regular contact, and
  Lemma ZR_V reduces to Lemma ZR_E(3).
* **Products.** Here v = 0, and B is the orbit through a regular end of W. Lemma ZR_V gives density
  at E_m charts whose component lies in no rational hyperplane, by Ax's theorem and without the
  face argument of Theorem Z_m.
  * Theorem Z_m is stronger: it needs only X free, and it covers case (4) as well.
  * If X is not free, X ⊆ {λ·y = c} puts every component in λ^⊥. So (3) never applies then,
    consistently with the necessity of freeness in Theorem Z_m.
* **Case (4) is genuinely new for e ≥ 2.** Take n = 4, F₁ = y₁y₄ and F₂ = y₁² + y₂² + y₃². Then
  C′ := {y₄ = 0, y₁² + y₂² + y₃² = 0} is a component without real points, inside e₄^⊥.
  * A contact on σ = cone(v₁, v₂) needs Re ζ₄ = 0. So e₄ must change sign on σ, and Re ζ lies on
    the ray σ ∩ e₄^⊥.
  * Every end chart on C′ is then an aligned resonance.
  * For products Theorem Z_m covers it. For non-products it is Proposition Z_q (§2b), which needs
    only freeness.

## 2b. Components in rational hyperplanes (Proposition Z_q)

Lemma ZR_V(4) leaves the end charts on a component C′ that lies in a rational hyperplane q^⊥.
* For products, Theorem Z_m covers them. Its face case reduces a tie between leading terms to a
  rational affine relation on X, by Lindemann–Weierstrass for algebraic functions
  (`DENSITY_EM.md` §5).
* For non-products the approximants contain the logarithm of the end value of the fibre, and that
  step was open (`FIBRE_FAN.md` §6).
* For e = 2 the hyperplane removes the difficulty itself.
  * It fixes the direction of Re ω, so every tie lies on one edge, in the direction qV.
  * Along that edge the oscillating factors are 1 at the points of a sublattice.
  * The logarithm enters only through the end value γ of the fibre, which is algebraic.

  What is left is a polynomial in e^{q·y/m₀} with coefficients algebraic on X, and freeness
  excludes it.

> **Proposition Z_q (end charts in a rational hyperplane) [P].** Assume (CI) with e = 2, and let V
> be free and irreducible. Let C′ be a component of C with C′ ⊆ q^⊥ for some q ∈ ℤⁿ ∖ 0, and let
> ζ₀ ∈ C′ be a non-degenerate regular contact on a maximal cone σ = cone(V) of Σ. Then the
> exponential points of V are Zariski dense in V.

> **Corollary Z_KV′ [P].** Let e = 2 and V free. If some component of C has a non-degenerate
> contact on a maximal cone of Σ, the exponential points of V are Zariski dense in V.

*Proof of the corollary.* Lemma ZR_V(3) applies if the component lies in no rational hyperplane,
and Proposition Z_q if it does. ∎

**Notation.**
* As in Theorem KGER, s = u^Vτ^E with (V | E)⁻¹ = [V*; E*]. Ĝ_j(y, u, τ) is the j-th fibre
  equation divided by its least power of u along σ, a polynomial in u.
* As in `DENSITY_EM.md` §2, write θ₀ = Eκ̄₀ with κ̄₀ ∈ ℝ^{n−2}, which changes ω₀ by an imaginary
  vector. Let ℓ be a linear form that is positive on a closed cone Γ′ ⊂ ℝ^{n−2} around κ̄₀.
* For κ ∈ Γ′ put K := ℓ(κ) and θ := Eκ/K. The contact moves with θ: ζ(θ) := Vω₀(θ) + 2πiθ ∈ C′,
  where ω₀(θ) is the root of F(Vω + 2πiθ) = 0 near ω₀. It is regular and non-degenerate for θ
  near θ₀, since these conditions are open.
* The test function is f ∈ ℂ[y, s^{±1}].

*Proof.*
1. **The end of V.**
   * Let 𝒴 be the set of y = Kζ + Z with ζ in a small neighbourhood of ζ₀ in ℂⁿ, K in a sector
     around ℝ_{>0} with |K| ≥ K₀, and |Z| ≤ C log|K|.
   * By (TRI*), and as in the proof of Theorem KGER, the boundary system Ĝ(y, 0, τ) = 0 has, for
     y ∈ 𝒴, a unique root γ(y) with K^{−v}γ(y) near t₀(ζ). Here t₀(ζ) is the zero of
     L^{(v)}(ζ, ·) that continues t₀. That root is simple, so γ is holomorphic on 𝒴 and algebraic
     over ℂ(y).
   * For |u| < |y|^{−C₁}, the system Ĝ(y, u, τ) = 0 has a unique root τ = g(y, u) near γ(y). It
     is holomorphic, with g(y, 0) = γ(y).
   * Let X₀ be the connected component of X_reg ∩ 𝒴 that contains the approximants of step 2.
     Then V_end := {(y, u^Vg(y, u)^E) : y ∈ X₀, 0 < |u_i| < |y|^{−C₁}} is an n-dimensional
     complex manifold inside V, so it is open in V.
2. **Points and approximants.**
   * The KGER zero moves holomorphically with θ, so Theorem KGER holds uniformly for θ near θ₀.
     With the Rouché argument of Lemma 2 of `DENSITY_EM.md`, every κ ∈ ℤ^{n−2} ∩ Γ′ with
     ℓ(κ) ≥ R carries an exponential point y_κ ∈ X₀. It has |u_κ| ≤ e^{−cℓ(κ)}, where
     u_κ := e^{V*y_κ}, and E*y_κ = log g(y_κ, u_κ) + 2πiκ.
   * The truncated system Φ(y) = x, E*y = log γ(y) + 2πiκ has a solution ỹ(κ), holomorphic on a
     connected open U ⊂ ℂ^{n−2} containing {κ ∈ Γ′ : ℓ(κ) ≥ R}. Here
     log γ := v log K + log(K^{−v}γ), with principal branches. At lattice points,
     |y_κ − ỹ(κ)| ≤ e^{−cℓ(κ)}.
   * ỹ is an immersion. Differentiating, DΦ(ỹ)dỹ = 0 and (E* − ∇log γ(ỹ))dỹ = 2πi dκ, so dỹ = 0
     forces dκ = 0. So ỹ maps open subsets of U onto open subsets of X, as in Lemma 3 of
     `DENSITY_EM.md`.

   **The expansion of ỹ.** Write ỹ = K(Vω° + 2πiθ) + (log K)Ev + E log t°, as in Theorem KGER.
   * Normalised as there, the truncated system reads 𝔉(ω, t; θ, ϖ) = 0. Here
     ϖ = (ϖ₁, ϖ₂, ϖ₃, …) := (K^{−1}, (log K)K^{−1}, K^{−δ₁}, …, K^{−δ_p}), where the δ_i are the
     finitely many gaps of the K-adic weights.
   * 𝔉 is holomorphic near (ω₀, t₀; θ₀, 0), with the ϖ_i as independent variables. At ϖ = 0 it is
     the leading system of Theorem KGER. Its Jacobian there is block triangular, with the
     invertible blocks L(ζ₀)V and ∂_tL^{(v)}(ζ₀, t₀).
   * The implicit function theorem gives (ω°, t°)(θ, ϖ). The X-equations involve only ϖ₁ and ϖ₂,
     and at ϖ₁ = ϖ₂ = 0 they read F(Vω + 2πiθ) = 0. So ω° − ω₀(θ) = ϖ₁A + ϖ₂B with A and B
     holomorphic, and K(ω° − ω₀(θ)) = A + (log K)B.
   * The coefficient of ϖ₂ in the X-equations, at first order, gives L(ζ(θ))(VB₀ + Ev) = 0. Here
     B₀ is the value of B at ϖ₁ = ϖ₂ = 0.
   * **q·ỹ.** C′ ⊆ q^⊥ and ζ(θ) ∈ C_reg, so q lies in the row space of L(ζ(θ)). Hence
     q·(VB₀ + Ev) = 0 and q·ζ(θ) = 0, and

       q·ỹ = qV·A + (log K)·qV(B − B₀) + qE·log t°,

     where B − B₀ vanishes at ϖ₁ = ϖ₂ = 0. There is no term (log K)·(constant).
3. **Expansion of f.** Let f vanish at every y_κ, and suppose f ∉ I(V).
   * On V_end, f(y, u^Vg(y, u)^E) = Σ_{j∈𝒜} u^jf_j(y). Here 𝒜 lies in a finite union of
     translates of ℕ², and each f_j is holomorphic on 𝒴 and algebraic over ℂ(y). By Cauchy's
     estimate, |f_j(y)| ≤ C|y|^{C+C₁|j|}.
   * supp := {j : f_j ≢ 0 on X₀} is non-empty, since otherwise f vanishes on V_end. Let
     𝒩 := conv(supp) + ℝ²_{≥0}.
4. **The direction (this is where e = 2 is used).** For real κ, ζ(θ) ∈ C′ ⊆ q^⊥, and the real
   part of q·ζ(θ) = 0 is qV·Re ω₀(θ) = 0.
   * qV ≠ 0 by Lemma ZR_V(4), and Re ω₀ < 0. So, for every θ, −Re ω₀(θ) is a positive multiple of
     the one unit vector ā ∈ ℝ²_{>0} orthogonal to qV.
   * Write qV = m₀d₀ with d₀ ∈ ℤ² primitive and m₀ ∈ ℤ_{>0}. The face Δ of 𝒩 on which ⟨·, ā⟩ is
     least is a vertex or an edge parallel to d₀. Its lattice points are j₀ + kd₀, 0 ≤ k ≤ k₁,
     for one of its endpoints j₀, with k₁ = 0 for a vertex.
   * By compactness, ⟨j − j₀, ā⟩ ≥ δ₂ + c₃|j − j₀| for j ∈ supp ∖ Δ.
5. **The main estimate.** Put w̃ := V*ỹ. Then Re w̃ = −K|Re ω₀(θ)|ā + O(log K).
   * Divide f(y_κ, e^{y_κ}) = 0 by u_κ^{j₀}, as in `DENSITY_EM.md` §3. The terms off Δ add up to
     O(K^Ce^{−c₀δ₂K}), with c₀ := min |Re ω₀|.
   * Replacing y_κ by ỹ(κ) costs O(K^Ce^{−cK}), since |e^{⟨d₀, w̃⟩}| is bounded above and below
     by powers of K (step 6). So

       |Σ_{k=0}^{k₁} f_{j₀+kd₀}(ỹ(κ))e^{k⟨d₀, w̃(κ)⟩}| ≤ e^{−c₄ℓ(κ)}  for κ ∈ ℤ^{n−2} ∩ Γ′,
       ℓ(κ) ≥ R′.
6. **The oscillation is trivial on a sublattice.** Since ỹ = Vw̃ + E(log γ(ỹ) + 2πiκ),

     m₀⟨d₀, w̃⟩ = qV·w̃ = q·ỹ − qE·log γ(ỹ) − 2πi(qE)·κ.

   * Put h̃(κ) := (q·ỹ(κ) − qE·log γ(ỹ(κ)))/m₀, holomorphic on U, and
     Λ := {κ ∈ ℤ^{n−2} : (qE)·κ ∈ m₀ℤ}, a sublattice of finite index. On Λ,
     e^{⟨d₀, w̃(κ)⟩} = e^{h̃(κ)}.
   * By step 2, with log γ(ỹ) = v log K + log t°,

       m₀h̃ = qV·A + (log K)·(qV(B − B₀) − qE·v).

     So e^{h̃} is K^{−(qE·v)/m₀} times a convergent series in ϖ whose coefficients are
     polynomials in log K. The coefficient of a monomial has degree at most its degree in
     (ϖ₁, ϖ₂).
   * Put Π̃(κ) := Σ_k f_{j₀+kd₀}(ỹ(κ))e^{kh̃(κ)}, holomorphic on U. By step 5,
     |Π̃(κ)| ≤ e^{−c₄ℓ(κ)} on Λ ∩ Γ′ ∩ {ℓ ≥ R′}.
7. **Π̃ vanishes.** Fix a primitive e ∈ Λ ∩ int Γ′ and put κ = te.
   * f_j(ỹ) is a polynomial in ỹ, in γ(ỹ)^{±1} = (K^vt°)^{±1}, and in the u-derivatives of g at
     u = 0. Those are rational in (ỹ, γ), and their denominator is a power of
     det ∂_τĜ(ỹ, 0, γ(ỹ)), which is a power of K times a unit, by (TRI*). With step 6, every
     term of Π̃(te) is a rational power of t times a convergent series in ϖ with coefficients
     polynomial in log t.
   * So Π̃(te) = t^Dψ(x, log t) with x := t^{−1/N} and ψ(x, ℓ) = Σ_{a∈(1/N)ℕ} x^aP_a(ℓ). The P_a
     are polynomials of degree ≤ C(a + 1), and the series converges absolutely for small x and
     |ℓ| ≤ x^{−ε}.
   * Π̃(te) is exponentially small at every large t ∈ ℕ, since te ∈ Λ. So ψ ≡ 0, by step 5 of
     Theorem Z_E⁺ (`CURVE_FIBRES.md` §7i). Then Π̃ vanishes on a tail of the half-line
     {te : ℓ(te) ≥ R}, hence on all of it by analyticity.
   * These half-lines are dense in {κ ∈ Γ′ : ℓ(κ) ≥ R}. So Π̃ vanishes there, and on U by the
     identity theorem.
8. **Freeness.** Choose a connected open U₀ ⊆ U on which ỹ is injective, and put Y₀ := ỹ(U₀), an
   open subset of X₀.
   * On Y₀, log γ(y) := E*y − 2πiκ(y), with κ(y) the inverse of ỹ, is a branch of log γ. So
     h̃(κ(y)) = (q·y − qE·log γ(y))/m₀ there, and step 7 reads

       Σ_k b_k(y)e^{kq·y/m₀} = 0 on Y₀,  b_k := f_{j₀+kd₀}·e^{−k(qE)·log γ/m₀}.

   * Each b_k is holomorphic on Y₀ and algebraic over ℂ(X), because γ is.
   * V is free, so q·y is not constant on X. Lemma T below then gives b₀ = 0 on Y₀. So f_{j₀}
     vanishes on Y₀, hence on X₀, against j₀ ∈ supp. ∎

> **Lemma T (exponentials of regular functions) [P].** Let X be an irreducible variety, and let
> h₁, …, h_N ∈ ℂ[X] with h_i − h_l non-constant for i ≠ l. Let Y₀ ⊆ X_reg be a connected open set,
> and b₁, …, b_N holomorphic on Y₀ and algebraic over ℂ(X). If Σ_i b_ie^{h_i} = 0 on Y₀, then every
> b_i vanishes.

*Proof.* Drop the b_i that vanish identically, and suppose some remain.
* Pick y₁ ∈ Y₀ where the remaining b_i are non-zero and no d(h_i − h_l) vanishes on T_{y₁}X. Each
  condition fails only on a nowhere dense analytic subset of Y₀. For the second: otherwise h_i −
  h_l would be constant on an open subset of X, hence on X.
* Cut X by dim X − 1 general hyperplanes through y₁. A component Γ of the intersection is an
  algebraic curve, smooth at y₁, whose tangent line there lies in no ker d(h_i − h_l). Let z be a
  linear coordinate that is a local coordinate of Γ at y₁, and Ω ∋ y₁ a small disc in Γ.
* On Ω the b_i and h_i are algebraic over ℂ(z), and each h_i − h_l is non-constant. Lemma 6 of
  `DENSITY_EM.md` (functional Lindemann–Weierstrass) shows that the e^{h_i} are linearly
  independent over the functions on Ω algebraic over ℂ(z). So every b_i vanishes on Ω, against
  b_i(y₁) ≠ 0. ∎

*Remarks.*
* **Where e = 2 is used.** Only in step 4. For any e, the q ∈ ℤⁿ with C′ ⊆ q^⊥ form a lattice Q_C.
  By Lemma ZR_V(2), q ↦ qV is injective on Q_C ⊗ ℝ, and its image is orthogonal to Re ω₀ ≠ 0. So
  its rank ρ_C is at most e − 1.
  * Suppose the directions of Re ω₀(θ) fill an open subset of L := (Q_CV)^⊥ as θ varies. Call this
    (OPEN). It is automatic when ρ_C = e − 1.
  * Then Δ is constant on an open cone of κ, and Δ − Δ ⊆ L^⊥ = span(Q_CV). So every lattice
    difference in Δ is q_dV with q_d ∈ Q_C ⊗ ℚ, and steps 5–8 go through, with Lemma T for the
    exponents q_d·y. Distinct q_d differ by a non-zero rational vector, which freeness keeps
    non-constant on X.
  * Without (OPEN), Δ can contain directions whose oscillating factors do not cancel at lattice
    points. That is the general face case of `FIBRE_FAN.md` §6, still open for non-products.
* **Products.** For X × W, γ is constant, and log γ drops out. The proof is then the face case of
  Theorem Z_m for faces that come from a rational hyperplane, with Lemma T in place of the
  parallel-lines argument. Theorem Z_m also handles faces that come from real hyperplanes. For
  non-products with e = 2, those are the cases of Lemma ZR_V(3).
* **What the proof uses.**
  * One-variable Lindemann–Weierstrass along an algebraic curve in X, and the tameness of the
    approximants along rays (the vertex case of `FIBRE_FAN.md` §6).
  * Neither (I), nor genericity of the contact, nor Ax–Schanuel.
  * The logarithms in the approximants enter only through log γ, and e^{log γ} = γ is algebraic.
    So they end up in the coefficients b_k.
* **Freeness is needed.** If X ⊆ {q·y = c}, every exponential point satisfies s^q = e^c. The
  function f := s^q − e^c has supp ⊇ {0, qV}, its face Δ is the edge [0, qV], and its edge sum is
  e^{q·y} − e^c, which vanishes on X.
* **Numerics** (§8, `num/zq_check.py`): the example of the remark after Lemma ZR_V, with a fibre
  that depends on y, and its non-free control.

## 3. End charts reached from smooth real points (Theorem E₂_V)

* `GENERAL_V.md` §5a observes that the perturbation argument of Lemma E₂ uses only that the
  X-equations involve y alone. It proves the general-V version with GER.
  * There the fibre zero is a transversal zero, at ζ = 2πiξ₀, of GER's leading system. That is a
    point of the boundary of the limit fibre T₁(ξ₀) over σ, and the weight is v = 0.
  * When the fibre coefficients have different y-degrees, GER's leading system can have no
    solution at an end where exponential points exist (`FIBRE_FAN.md` §2). The example of §8 is
    of that kind.
* The right objects are the fan Σ and Theorem KGER, applied at the perturbed contact rather than
  at 2πiξ₀. At that contact the exponential scale sees only Σ, whatever T₁(ξ₀) is.

**Notation** (as in `PRODUCTS_SURFACE.md` §2a, with Σ in place of Trop(W)).
* ξ₀ is a real point of C ∩ C_reg, on the component C′, and L := L(ξ₀).
* R := (row space of L) ∩ ℝⁿ.
* σ = cone(v₁, v₂) is a maximal cone of the fixed unimodular structure on Σ, and V := (v₁ | v₂).

> **Theorem E₂_V [P].** Assume (CI) with e = 2.
> * **(a)** If R = 0, LV is invertible, and (TRI) holds along σ on C′, then V has infinitely many
>   exponential points.
> * **(b)** If R = ℝr and r·v_ρ ≠ 0 for every ray ρ of the fan structure, then some maximal cone σ
>   satisfies (r·v₁)(r·v₂) < 0. If LV is invertible there and (TRI) holds along σ on C′, the same
>   conclusion holds.
>
> If (TRI*) holds in place of (TRI), and V is free, the exponential points are Zariski dense in
> V.

*Proof.*
1. **Contacts.** Steps 1–3 of Lemma E₂ (`PRODUCTS_SURFACE.md` §2a) concern only F and σ.
   * In (a), and in (b) at a cone with the sign condition, they give an open cone of directions η
     with the following property: for small ε > 0, F(Vω + 2πi(ξ₀ + εη)) = 0 has an isolated root
     ω(εη), and Re ω(εη) lies in the open negative quadrant.
   * The contacts ζ(εη) := Vω(εη) + 2πi(ξ₀ + εη) are regular contacts on σ. Near any of them they
     fill an open subset of the manifold M of Lemma ZR_V.
2. **The end chart.** By Lemma ZR_V(1), B_σ meets M in a nowhere dense set. So does the union of
   the other components and the non-reduced locus.
   * Take a contact ζ₁ off these sets. KGER's system (ii) at ζ₁ is block triangular, as in step 5
     of Theorem G_V.
     * The X-part involves ω alone and has the isolated root ω₁.
     * The fibre part has an isolated zero by (TRI).
   * Perturb θ to a rational value; isolated zeros persist. Theorem KGER gives the points.
3. **(b): a cone with the sign condition.**
   * By (Σ2), r takes both signs on Σ. Indeed r ∉ U^⊥, since r·v_ρ ≠ 0 for every ray.
   * By (Σ1), a chain of maximal cones, consecutive ones sharing a ray, joins a cone with a
     positive ray to a cone with a negative ray.
   * The sign of r cannot change across a shared ray. So some cone of the chain has rays of
     opposite signs.
4. **Density.** Under (TRI*), ζ₁ can be chosen non-degenerate. Then Corollary Z_KV′ applies:
   Lemma ZR_V(3) if C′ lies in no rational hyperplane, and Proposition Z_q if it does. ∎

*Remarks.*
* **The ray condition and LV.** If r ∈ R ∖ 0 vanished on a maximal cone σ, then LV would be
  singular there. Indeed r = aᵀL for some a ∈ ℂ² ∖ 0, so rV = aᵀLV. In particular, if r ∈ U^⊥,
  then LV is singular at every maximal cone and Theorem E₂_V is empty.
* **Higher e.** Part (a) and its proof hold verbatim for every e, with Gordan's alternative in
  ℝ^e. Lemma E₂ with R = 0 needs no sign condition. §4 uses this.
* **Products.** For X × W, Theorem E₂_V is Theorem E₂ of `PRODUCTS_SURFACE.md`, with (TRI) the
  regular end.

> **Lemmas E₂′_V and TC_V [P].** Lemmas E₂′ and TC of `PRODUCTS_SURFACE.md` §2b hold for
> non-products with these replacements:
> * Σ in place of Trop(W);
> * Theorem KGER, with (TRI) along σ on C′, in place of Theorem E_m at a regular end;
> * Corollary Z_KV′ (Lemma ZR_V and Proposition Z_q), under (TRI*) and for V free, in place of
>   Theorem Z_m.
>
> In Lemma TC the fan is π_*Σ, and ξ₀ must lie in the span of no cone of Σ.

*Proof.* Both proofs build a contact of C′ on a maximal cone σ from C′ and the fan alone. Lemma
E₂′ uses local equations of C′, and Lemma TC uses its tangent cone and the flat deformation to
it.
* The contact is regular: it lies on C′ off the other components, C′ is smooth there, and it is
  isolated in C′ ∩ (ζ + span_ℂ σ), which is the invertibility of L′V.
* So the contact manifold M of Lemma ZR_V is defined around it. A generic point of M avoids B_σ
  (resp. B*_σ), the other components and the non-reduced locus, by Lemma ZR_V(1).
* The end chart there is Theorem KGER, as in step 2 of Theorem E₂_V. ∎

## 4. Almost every linear position (Corollary Mg_V)

For g ∈ GL_n(ℂ) put V_g := {(gy, s) : (y, s) ∈ V}. As in step 1 of Theorem G_V:
* V_g satisfies (CI), with Φ∘g⁻¹ and G(g⁻¹y, s);
* its fibre over gy is V_y, so its fibre fan is Σ;
* its cone is gC, and its bad sets are g·B_σ and g·B*_σ.

> **Lemma RP (real points of a generic linear image) [P].** Let C ⊆ ℂⁿ be a cone of pure dimension
> n − e, generically reduced, with C_reg as in §1. Then for almost every g ∈ GL_n(ℂ):
> * if n ≤ 2e, gC ∩ ℝⁿ = {0};
> * if gC ∩ ℝⁿ ≠ {0}, some real point of gC lies in g·C_reg and has R = 0 there, where R is the
>   real part of the row space of the Jacobian of gC.

*Proof.*
1. **n ≤ 2e.** Let I := {(g, [ξ]) ∈ GL_n(ℂ) × ℝP^{n−1} : g⁻¹ξ ∈ C}.
   * For fixed [ξ], the map g ↦ g⁻¹ξ is a submersion, and C has complex codimension e. So the
     condition has real codimension 2e in g.
   * So dim_ℝ I = 2n² − 2e + n − 1. This is < 2n² when n ≤ 2e, and then the projection of I to
     GL_n(ℂ) has measure zero.
2. **Real points that are regular.** Put G_all := {g : gC ∩ ℝⁿ ≠ {0}} and
   G_reg := {g : g·C_reg ∩ ℝⁿ ≠ ∅}. Both are semialgebraic.
   * Let g₀ ∈ G_all, with g₀c₀ real for some c₀ ∈ C ∖ 0. Take c ∈ C_reg near c₀ and put
     h := −i·Im(g₀c)·c*/(c*c), a rank-one matrix of size O(|c − c₀|).
   * Then (g₀ + h)c = Re(g₀c) is real and non-zero, so g₀ + h ∈ G_reg.
   * So G_all ∖ G_reg has empty interior. Being semialgebraic, it is a null set.
3. **R = 0.** Let G₀ be the set of g for which some real point of g·C_reg has R = 0. It is
   semialgebraic. Let g₀ ∈ G_reg, with real point ξ = g₀c and c ∈ C_reg.
   * For g with gc = ξ, the conormal space of gC at ξ is g^{−T}N*_cC. This is an e-plane in the
     forms vanishing at ξ, because N*_cC vanishes at c by Euler.
   * The maps g ↦ g^{−T}, restricted to {g : gc = ξ}, induce all isomorphisms between the spaces
     of forms vanishing at c and at ξ. Near g₀ this is an open map.
   * If n ≥ 2e + 1, the e-planes of (ξ^⊥)_ℂ that meet ℝⁿ have positive real codimension n − 2e.
     So arbitrarily small changes of g₀, fixing gc = ξ, give R = 0 at ξ.
   * So G_reg ∖ G₀ has empty interior when n ≥ 2e + 1, and it is a null set.
   * For n ≤ 2e, step 1 makes G_all itself null. ∎

> **Corollary Mg_V (density for almost every linear position) [P].** Let V satisfy (CI) with
> fibres of dimension e, 1 ≤ e ≤ n − 1, and C generically reduced of pure dimension n − e. Fix a
> unimodular fan structure on Σ, and assume (TRI*) along each of its maximal cones on each
> component of C. Then for almost every g ∈ GL_n(ℂ), the exponential points of V_g are Zariski
> dense in V_g.

*Proof.*
1. **Cosets.** Write GL_n(ℂ) as the union of the cosets GL_n(ℝ)·g.
   * The two properties of Lemma RP are constant on each coset. For real A, A maps the real points
     of gC onto those of AgC, and the real parts of the row spaces onto each other by A^{−T}.
   * By Fubini over this fibration, it suffices to show that for almost every coset, almost every
     element is good.
   * By Lemma RP, almost every coset either has no real points, or has a real point of g·C_reg
     with R = 0.
2. **Cosets without real points.**
   * Corollary W′ and Lemma W⇒I (`GOOD_FANS.md`) give, for almost every A ∈ GL_n(ℝ), an isolated
     contact of AgC on a maximal cone of the fixed structure, on some component AgC′.
   * Step 3 of Theorem G_V, with B*_σ in place of B_σ, moves it to a non-degenerate contact. The
     critical points of AgC → ℂⁿ/span_ℂ σ that step 3 removes are exactly where L·V is singular.
3. **Cosets with real points** (so n ≥ 2e + 1). Let ξ be a real point of g·C_reg with R = 0.
   * L_{Ag}(Aξ)V_σ = L_g(ξ)A⁻¹V_σ. Since L_g(ξ) has complex rank e, it is invertible on some real
     e-frame. So for almost every A, every maximal σ has L_{Ag}(Aξ)V_σ invertible.
   * Theorem E₂_V(a), in fibre dimension e (remark "Higher e"), gives regular contacts on σ near
     the direction Aξ. By Lemma ZR_V(1), a generic one is non-degenerate.
4. **No rational hyperplane.** Let C′ be a component and q ∈ ℤⁿ ∖ 0.
   * The set of A ∈ GL_n(ℝ) with AgC′ ⊆ q^⊥ is {A : Aᵀq ∈ P}, where P is the space of linear forms
     vanishing on gC′.
   * P ≠ ℂⁿ, so P ∩ ℝⁿ is a proper subspace of ℝⁿ, and the condition defines a null set of A.
   * There are countably many q.
5. **Density.** In steps 2 and 3, Lemma ZR_V(3) applies at the non-degenerate contact, for almost
   every A. ∎

For e = 2 and V_g free, step 4 is not needed: Proposition Z_q covers the components in rational
hyperplanes.

*Remarks.*
* **Products.** For X × W, (TRI*) along every maximal cone says that W has regular ends there, as
  for W schön. Corollary Mg_V then gives density for almost every linear position of X, for every
  e. For e = 2 this is Corollary M2g of `ASSEMBLY_E2.md`. Lemma RP supplies the step "the generic
  real points of gC are smooth points of gC with R = 0" that its proof took for granted.
* **e = 1.** R(ξ) = 0 says that ∇F(ξ) is not a complex multiple of a real vector. Corollary Mg_V
  is then a generic-position form of the e = 1 results of `CURVE_FIBRES.md`. Corollary M1g of
  `ASSEMBLY_E1.md` is stronger there: it asks only for a suitable factor of Φ_d and (TR).
* **What it does not give.** A Bays–Kirby family at a K-generic parameter need not be in generic
  linear position. X may be defined over ℝ, or a component of C may lie in a rational hyperplane.
  The non-generic positions are what the case analysis of M2 is about (`ASSEMBLY_E2.md` for
  products).

## 5. Smooth real points: K-adic crossings (Lemma X₂, Theorem PS_V)

At a smooth real point ξ₀ of C, the exponential points near the direction ξ₀ come in two kinds.
* *End charts reached from ξ₀* (§3) live at the exponential scale and see only Σ. They need
  dim R(ξ₀) ≤ 1 and a cone of Σ with the sign condition.
* *K-adic Kronecker charts* at ξ₀ itself live at the logarithmic scale: y = 2πip + a·log K + log t,
  with La = 0 (`CURVE_FIBRES.md` §7b). They see the K-adic tropical surface T := T(ζ₀) of the
  fibre over y = Kζ₀, ζ₀ = 2πiξ₀, and its initial degenerations in_a(𝒞).

For a product, T = Trop(W) is a fan and the only crossing is a = 0. For a non-product, T is a
balanced 2-dimensional polyhedral complex, and crossings away from 0 are typical.

**Notation.**
* 𝒞 is a component of the K-adic fibre 𝒱_{ζ₀} with T = Trop(𝒞), and (TR) is the condition of
  `CURVE_FIBRES.md` §1 at ζ₀. Its part (ii) asks for 𝒞 free; with the lattice U of §7f (Lemma
  X^U) in place of freeness, everything below holds as stated.
* In real type, L = ΛG with Λ ∈ GL₂(ℂ) and G real of rank 2, and La = 0 iff Ga = 0 for real a.
* A *crossing* is a point a ∈ T ∩ ker G. It is *transverse* if a lies in the relative interior of
  a 2-cell whose direction space U has U ∩ ker G = 0.
* At a transverse crossing, in_a(𝒞) is a finite union of T_U-orbits, and Corollary EK_e gives a
  *cell chart*: an exponential point over every lattice point near Kξ₀.
* If 0 ∈ T, its star star₀(T) is Trop(T₁(ξ₀)), the fan of the limit fibre of `GENERAL_V.md`.

**Degrees.** For a balanced 2-dimensional complex F on which G is proper, the pushforward G_*[F]
has constant density on ℝ²: the image of each 2-cell σ carries the weight w_σ·|det G|_σ|, and
balancing at each 1-cell becomes equality of the densities on the two sides of its image. Call
this density deg_G F. For rational G it is the degree of the character map s ↦ s^G, up to the
index of G(ℤⁿ) in ℤ².

> **Lemma X₂ (crossings away from the origin) [P].** Let 𝒞 ⊆ (𝕂^×)ⁿ be an irreducible surface,
> T := Trop(𝒞), and G: ℝⁿ → ℝ² linear and onto. Assume:
>   (i) rec(T) ∩ ker G = {0};
>   (ii) some maximal cone of rec(T) has span ∩ ker G = {0};
>   (i₀) if 0 ∈ T, then star₀(T) ∩ ker G = {0}.
>
> Put m := deg_G rec(T), and m₀ := deg_G star₀(T) if 0 ∈ T, m₀ := 0 otherwise. If m > m₀, then
> ker G ∩ T contains a point a ≠ 0. If moreover ker G meets no cell of T of dimension ≤ 1 except
> at 0, every such a is a transverse crossing.

*Proof.*
1. **Properness and constancy.** By (i), G is proper on T (`CURVE_FIBRES.md`, proof of Lemma
   X_e), so deg_G T is defined. It equals deg_G rec(T): the rescalings λ^{−1}T converge to rec(T)
   as weighted complexes as λ → ∞, G is proper on all of them uniformly, and the density is
   computed at a fixed generic point. So deg_G T = m, and m > 0 by (ii), as in Lemma X_e.
2. **Near 0.** Suppose G^{−1}(0) ∩ T ⊆ {0}.
   * By properness, for x ∈ ℝ² near 0, all of G^{−1}(x) ∩ T lies in a small ball B around 0. If
     0 ∉ T, it is empty; if 0 ∈ T, then T ∩ B = star₀(T) ∩ B.
   * By (i₀), G is proper on star₀(T), and star₀(T) is a cone. So the density of G_*[T] near 0 is
     deg_G star₀(T) = m₀ (or 0).
   * Since the density is constant, m = m₀, which is excluded. So G^{−1}(0) ∩ T contains a ≠ 0.
3. **Transversality.** Let a ≠ 0 lie in a cell σ′ of T, and suppose a is not a transverse
   crossing.
   * If dim σ′ ≤ 1, this is excluded by hypothesis. So σ′ is a 2-cell with direction space U, a
     lies in its relative interior, and U ∩ ker G ≠ 0.
   * Then K′ := ker G ∩ σ′ is convex, of positive dimension at a, and bounded by (i). So it meets
     the relative boundary of σ′, a union of cells of dimension ≤ 1, at some point b.
   * b ≠ 0: if 0 ∈ K′, the segment [0, a] ⊆ K′ would put non-zero points of star₀(T) in ker G,
     against (i₀). So b is excluded by hypothesis. ∎

*Remarks.*
* **m₀ = 0** (the limit fibre T₁(ξ₀) is empty) is Lemma X_e. Lemma X₂ adds the case where
  T₁(ξ₀) ≠ ∅, which is where Theorem GK and Corollary GG work. There, transverse crossings exist
  besides a = 0 as soon as m > m₀.
* **Meaning of m > m₀.** For rational G, a generic point c ∈ (ℂ^×)² has m preimages under
  s ↦ s^G on 𝒞, counted over 𝕂, and m₀ of them have valuation 0, on T₁(ξ₀) = in₀(𝒞). So m > m₀
  says that some solutions of s^G = c on the fibre over y ≈ Kζ₀ run off like K^a with a ≠ 0.
* **Products** have m = m₀, since T = rec(T) = star₀(T) = Trop(W).
* **Real ξ₀ in general position.** As ξ₀ moves on C′_ℝ, T(ζ₀) is locally constant and ker G(ξ₀)
  turns with the Gauss map. A cell τ ∌ 0 of dimension ≤ 1 meets ker G(ξ₀) only on a nowhere
  dense set of ξ₀, unless the Gauss map is degenerate relative to span(τ)
  (`CURVE_FIBRES.md` §7b, remark after Corollary GG_K). Conditions (i), (ii) and (i₀) are open in
  ξ₀.

> **Theorem PS_V (smooth real points, non-products) [P].** Assume (CI) with e = 2, and let ξ₀ be
> a real point of C ∩ C_reg on the component C′. Then V has infinitely many exponential points in
> each of the following cases. The GG rows are conditional on Gallinaro's Theorem 8.8.
>
> | Case at ξ₀ | Chart | Conditions |
> |---|---|---|
> | R = 0 | Theorem E₂_V(a) | some maximal σ of Σ with LV_σ invertible; (TRI) along σ on C′ |
> | R = ℝr, r real (rational or not) | Theorem E₂_V(b) | a maximal σ with (r·v₁)(r·v₂) < 0 and LV_σ invertible (it exists when r vanishes on no ray of Σ); (TRI) along σ on C′ |
> | real type, a transverse crossing | cell chart (Corollary EK_e) | (TR) at ζ₀. By Lemma X₂, a transverse crossing exists when (i), (ii), (i₀) hold, m > m₀, and ker G meets no cell of dimension ≤ 1 except at 0 |
> | real type, a non-transverse crossing a | Corollary GG_K | (E) on a 2-dimensional component of in_a(𝒞) with (a) at its generic points, and (F) or w* ∉ B |
> | dim R ≤ 1, T₁(ξ₀) ≠ ∅ | Corollary GG at a = 0 | (E) on a component of T₁(ξ₀), and (F) or w* ∉ B |
>
> Density holds at the E₂_V charts under (TRI*) if V is free (Corollary Z_KV′).
> At the cell and GG_K charts it holds by Theorem ZI_KK (for e ≥ 2, `CURVE_FIBRES.md` §7e) at
> points satisfying (I), provided the chart and (TR) persist on an open subset of C′_ℝ. Such points
> exist when C′ is of real type and lies in no rational hyperplane.

*Proof.*
* Each row is the cited result. For the GG rows, Theorem BG of `BOUNDARY_EAC.md` supplies the
  Kronecker data, as in Corollary GG_K.
* **The cell chart.** At a transverse crossing a, (TR)(iii) gives (a) of Theorem GKK_e along the
  T_U-orbits of in_a(𝒞), and L|_{U⊗ℂ} = Λ·G|_U is invertible because U ∩ ker G = 0. Corollary
  EK_e(1) applies.
* **(I) in real type.** Let C′ be of real type, so that C′_ℝ has dimension n − 2 and is Zariski
  dense in C′. The ξ ∈ C′_ℝ failing (I) lie on the hyperplanes q^⊥, q ∈ ℤⁿ ∖ 0. If one of them met
  an open subset of C′_ℝ, it would contain C′. So the ξ with (I) are comeagre in C′_ℝ.
* **Density.** A transverse crossing persists under small changes of ξ, and so do (E) and the
  conditions of Lemma X₂. If (TR) holds on an open subset of C′_ℝ, the chart at ξ₀ persists to
  nearby ξ, among which some satisfy (I); (I) implies (F). Theorem ZI_KK applies there. Σ ≠ ∅ at a
  transverse cell by the remark in `CURVE_FIBRES.md` §7a, and at a GG_K chart by Theorem BG. ∎

*Remarks.*
* **What is new for non-products.**
  * *Cell charts* need no Kronecker condition, no coincidence condition and not even (E). By Lemma
    X₂ they exist away from 0 whenever the fibre over y ≈ Kζ₀ has solutions of s^G = c escaping
    like K^a, a ≠ 0. For products there are none.
  * *Rational rank one with Σ.* For a product, an omitted rank-one coincidence value forbids sign
    changes of q on the 2-cones of Trop(W) (Lemma Q of `PRODUCTS_SURFACE.md`), so Theorem E₂(b) is
    blind exactly there. For a non-product, Lemma Q concerns the limit fibre, while Theorem
    E₂_V(b) uses Σ. So Theorem E₂_V(b) can apply with r = q rational whatever the coincidence
    value does. The example of §8 is of that kind: r ∝ (0, 3, 10, −20).
* **When all crossings are at 0.** If T is the fan Trop(T₁(ξ₀)), for instance when all
  coefficients of each G_j have the same y-degree, then m = m₀ and the only crossing is a = 0. The
  problem at ξ₀ is then the product problem with W := T₁(ξ₀), a surface that moves with ξ₀.
  * If the coincidence value is attained (and non-exceptional), the last row applies.
  * If it is omitted, one needs the log-scale charts of `PRODUCTS_SURFACE.md` §§4–4b with the
    next-order fibre terms added: the e = 2 form of Theorem LS_V. Under (ED) this is Theorem
    CC_ED (§6). Without (ED) it is open (§9).
  * For a non-product, both w*(ξ) and T₁(ξ) move with ξ. So an omission along an open set of
    real points is a closed condition on the data. For a product it means that w* is rigid.
* **Rational real type.** If C′ lies in a rational hyperplane q^⊥, then q lies in the row space of
  L at every point, every ξ ∈ C′_ℝ is resonant, and the leading-order data of the cell and GG_K
  charts are aligned resonances. This is the case where Lemma PL, Theorem Z_BC₂ and the other
  rational-direction arguments of `PRODUCTS_SURFACE.md` §4d were needed for products. For
  non-products it is open.

## 6. Omitted coincidences for equal-degree fibres (Theorem CC_ED)

When every crossing of a real point is at a = 0 and the coincidence value is omitted on the limit
fibre, the product charts of `PRODUCTS_SURFACE.md` §§4–4b are needed, with the fibre now moving.
Here is the case where the K-adic structure stays that of the product.

**(ED) Equal degrees.** For each j > 2, all coefficients c_{j,α}, α ∈ A_j, have the same degree
D_j.
* Homogenise: G̃_j(ζ, τ; s) := τ^{D_j}G_j(ζ/τ, s). It equals
  Σ_α (c⁰_{j,α}(ζ) + τc^{(1)}_{j,α}(ζ) + …)s^α, a polynomial in (ζ, τ, s^{±1}).
* The fibre over y = Kζ₀ + Z is then the member W(ζ₀ + Z/K, 1/K) of the algebraic family
  W(ζ, τ) := {G̃(ζ, τ; ·) = 0}.
* Its member W := W(ζ₀, 0) at the centre is the limit fibre T₁(ξ₀), cut out by the top-degree
  parts; by (ED) no monomial is lost. So T(ζ₀) = Trop(W) is a fan, m = m₀, and 0 is the only
  crossing.
* (ED) holds for instance when every fibre equation is homogeneous in y, so that the fibres
  depend only on the direction of y.

**Regularity of the family at the chart.** Let P be the boundary point of a tropical
compactification of W used by the chart: a generic point of a boundary curve D, or a regular
corner D ∩ D′. Assume W is schön there, and (TR)(i) at ζ₀.
* The initial forms of the G̃_j along the cones at P deform analytically in (ζ, τ), because their
  coefficients c⁰_{j,α}(ζ₀) are units. So transversality persists.
* Hence near P the family is s = u^V h(u; ζ, τ), with h holomorphic and non-vanishing near
  (0, ζ₀, 0). Here V = v_ρ at a boundary curve, V = (v_ρ | v_{ρ′}) at a corner, and u are the
  coordinates of `PRODUCTS_SURFACE.md` §§4–4a.

**The coupled next-order term.** Let q be the rational row of the coincidence, w* its value, and
f(u; ζ, τ) := log(s^q/w*) on the family near P. Since qV = 0 there (Lemmas B and C),
f = q·log h(u; ζ, τ) − log w*. Put

  N_V(Z) := N₁′(Z) + 2πi(∂_ζ f(P; ζ₀, 0)·Z + ∂_τ f(P; ζ₀, 0)),

with N₁′ the next-order term of the row-reduced coincidence row (`PRODUCTS_SURFACE.md` §3). For
s = 2, put N_V := (N_V,1, N_V,2) in the same way, with f = log(χ/w*) componentwise
(`PRODUCTS_SURFACE.md` §4b).

> **Theorem CC_ED (omitted coincidences, equal degrees) [P].** Assume (CI) with e = 2, (ED) and
> (TR)(i) at ζ₀ = 2πiξ₀, where ξ₀ is a real point of C ∩ C_reg. Let W := T₁(ξ₀) be the top-degree
> fibre, free and schön at the boundary points used. Suppose a rational row of L(ξ₀) has its
> coincidence value w* omitted by its character on W. Then Theorems LS₂(α), LS₂(β), LS₂c and BC₂
> of `PRODUCTS_SURFACE.md` hold for V at ξ₀, with W in place of the product's W and with N_V in
> place of N₁′ (resp. of N^♮). In particular:
> * condition (ν) becomes **(ν_V)**: N_V ≢ 0 along the chart family;
> * LS₂(β) is meant in its corrected form, with κ normalised to 1, so that its non-degeneracy is
>   that Θ := κe^{−kh_D/λ} is non-constant (`PRODUCTS_SURFACE.md` §4, Lemma HD);
> * Theorem GC holds verbatim, since it concerns only W and r.

*Proof.* Each of the four proofs uses three things: the local form of W near the boundary point,
the expansion of the two X-rows in Z = y − 2πiKξ₀, and Rouché's theorem with slowly varying
parameters. Replace W by the fibre W(ζ₀ + Z/K, 1/K) through the point.
1. **The point.** It is y = 2πip + V·L + log h(u; ζ₀ + Z/K, 1/K), with Z = y − 2πiKξ₀. The
   dependence of h on Z is O(|Z|/K) = O(log K/K) in C¹, so y is a fixed point of a contraction
   in the region of the chart, and depends holomorphically on (u, p).
2. **The coincidence row.** As in `PRODUCTS_SURFACE.md` §3, on the coincidence branch it reads
   f(u; ζ₀ + Z/K, 1/K) + (2πiK)^{−1}N₁′(Z) + O(|Z|³/K²) = 0. Expanding f in (ζ, τ) at (ζ₀, 0),
   and ∂f(u; ζ₀, 0) at u = 0, gives

     f(u; ζ₀, 0) + (2πiK)^{−1}N_V(Z) + O(|u|·|Z|/K) + O(|Z|²/K²) + O(|Z|³/K²) = 0.

   Here f(u; ζ₀, 0) is the product's κ(γ)u^k(1 + O(u)) at a boundary curve, κ̂u₁^ku₂^{k′}(1 + O(u))
   at a corner, and f itself at a point coincidence (Lemma P). The error terms are o(|N_V|/K)
   whenever N_V is non-zero of size ≍ (log K)^e on the chart family, as (ν_V) provides.
3. **The second row.** Its leading terms are of order 1. The fibre correction changes them by
   O(log K/K), which is absorbed into the O(|Z|²/K) error already present.
4. **Rouché.** With these replacements the equations are those of the product proofs. So the
   leading-order solutions, the sizes |u|^k ≍ |N_V|/K and the Rouché steps are unchanged, and so
   are the Kronecker step in case (α), the drifting sheets in case (β), and the corner algebra
   of LS₂c. For BC₂ both rows are coincidence rows and both acquire their coupling.
5. **Lemmas B, C, P, Q and Theorem GC** concern W and the characters alone. ∎

*Remarks.*
* **The coupling matters.** (ν_V) and (ν) are independent. `num/cc_check.py` (§8) has a
  corner chart where N₁′ vanishes identically along the chart family, so (ν) fails and the
  product's corner chart is absent at this order. The y-dependence of the omitted value alone
  carries the chart, with |u₁| ≍ log K/K. Without the coupling (β = 0) the product's chart sits one
  level deeper, at |u₁| ≍ (log K)³/K² (Theorem LS₂⁺ of `PRODUCTS_SURFACE.md` §4a).
* **Where (ED) fails.** The K-adic surface T(ζ₀) may then have vertices away from 0, and the
  structure near the coincidence curve can change at the scale of the chart. Then either m > m₀
  and cell charts exist (Lemma X₂), or the charts must be computed on T(ζ₀) itself.
* **A heuristic for the general case** (not used above). On the coincidence branch the first row
  cuts the K-adic surface down to the K-adic curve 𝒟 := 𝒞 ∩ {s^q = w*(1 + ϖ/K)}, where ϖ = −N_V/2πi
  varies slowly. The second row is then the e = 1 Kronecker problem of `CURVE_FIBRES.md` §§2–4 on
  𝒟, with ℓ := L₂′ mod q. For products this reproduces the known charts:
  * Near a coincidence curve D over ρ with χ − w* = κu^k, Trop(𝒟) has the vertex v_ρ/k. Near a
    corner with D′ it has an edge from v_ρ/k: in direction v_{ρ′} if k′ = 0, and to v_{ρ′}/k′ if
    k′ > 0.
  * In case (γ), ℓ ∝ r. The edge crosses r^⊥ in its relative interior iff
    (r·v_ρ)(r·v_{ρ′}) < 0, and then transversally. So the corner chart LS₂c, with no Kronecker
    condition and every sheet, is Corollary EK on 𝒟, and the sign condition is the transversality
    of the crossing.
  * Case (α), r·v_ρ = 0, puts the vertex v_ρ/k on r^⊥: a vertex chart, with its Kronecker
    condition (Corollary VK).
  * Theorem GC plays the role of Lemma X for Trop(𝒟).

  For non-products, 𝒞 is the K-adic surface, and Trop(𝒟) is the slice at height 1 of the tropical
  modification of T(ζ₀) along s^q − w*. Making this precise, with ϖ varying like a power of log K,
  is the natural route to omitted coincidences without (ED).

## 7. Non-reduced real components and (E) failing

### 7a. Multiple real factors at a corner (Proposition E⁺₂_V, Corollaries Z⁺₂_V, KS₂_V)

The setting is that of `PRODUCTS_SURFACE.md` §2c: (E⁺₂1) holds for X, so F₁ = S^mT with m ≥ 2,
F₂ real, and C′ a real component of Z(S, F₂) along which C is curvilinear of multiplicity m. The
sets 𝒰_σ, the vectors β(ξ̂) and v_*(ξ̂), the composite coefficients c̃_{j,a}, the steepest edge θ*
and the edge polynomial E_ξ̂ are defined there, from X and σ alone.

> **Proposition E⁺₂_V [P].** Let σ = cone(v₁, v₂) be unimodular. Assume (E⁺₂1), θ* > 0, and, for
> ξ̂ in a non-empty open subset 𝒪 ⊆ 𝒰_σ symmetric under ξ̂ ↦ −ξ̂, (TRI*) along σ at ζ̂ := 2πiξ̂:
> the K-adic end system L̂(ζ̂, ·) of Theorem KGER along σ has a non-degenerate zero τ̂₀(ξ̂),
> continuous in ξ̂. Then the conclusion of Theorem E⁺₂ holds for V: infinitely many exponential
> points, with e^y tending to the end along σ and Im t ≍ K^{θ*}β(ξ̂), one over every lattice point
> of an open cone, up to Vℤ².

*Proof.* This is the proof of Theorem E⁺₂, with the regular end of W replaced by the end of the
fibre along σ, as Proposition E⁺_V (`CURVE_FIBRES.md` §7) did for Theorem E⁺. Three points need
checking.
1. **The end of the fibre.** Write s = u^Vτ^E and τ = K^{v}τ̂. On the E⁺ scale, y = Kζ̂ + O(K^{θ*})
   and |u| ≤ e^{−cK^{θ*}}. So the normalised fibre equations are
   L̂(ζ̂, τ̂) + O(K^{−η} + K^{θ*−1} + e^{−cK^{θ*}}K^C), with τ̂ near τ̂₀(ξ̂).
   * The points are y = 2πi(p + Vt) + α with α := E(v·log K + log τ̂) = O(log K), in place of
     log h(u).
   * So α grows like log K instead of being bounded.
2. **The steepest edge does not see α.** In f_i(z) = (2πi)^{−d_i}(Φ_i(2πiz + α) − x_i), the
   α-dependent part of B_{i,j} is Σ_{l≥1}(1/l!)D^lΦ_{i,d_i−j+l}[α^l].
   * *In f₁.* Let o(j′) be the order of vanishing at λ = 0 of Φ_{1,d₁−j′} along the leading curve.
     That curve crosses C′ transversally, so o(j′) is the order along C′ of Φ_{1,d₁−j′}|_{Z(F₂)}.
     The l-th α-term of B_{1,j} contributes only at points (j, a) with a ≥ o(j − l) − l. As in
     Proposition E⁺_V, such a point has slope 1 − j/(m − a) strictly below that of
     (j − l, o(j − l)) when o(j − l) < m − (j − l), and slope ≤ 0 otherwise.
   * *Through the curve.* The α-terms of f₂, and all other corrections to the curve
     μ = μ_ξ(λ), carry at least one power of ε each. They enter φ_ξ through D^iF₁[…] = O(λ^{m−i})
     at points (j, a) with j ≥ i and a ≥ m − i, of slope ≤ 1 − j/i ≤ 0. They also enter through
     D^iB_{1,j′}[…] at points that move from (j′, o(j′)) by at least i in j and at most i in a,
     which the first item compares.
   * So every α-term and every curve correction lies strictly below the steepest edge, or at slope
     ≤ 0. The edge polynomial E_ξ̂ is that of Theorem E⁺₂, and these terms contribute
     O(K^{−η}(log K)^C) on its scale.
3. **Symmetry and Rouché.**
   * c⁰_{j,α}(−ζ) = (−1)^{D_{j,α}}c⁰_{j,α}(ζ) gives L̂(−ζ̂, τ̂) = ±L̂(ζ̂, e^{−iπv}τ̂) equation by
     equation. So (TRI*) at −ζ̂ follows from (TRI*) at ζ̂. Step 2 of Theorem E⁺₂ may therefore use
     ξ̂ or −ξ̂ to get a root with Im ω > 0.
   * Rouché in (ω, τ̂) applies to the joint system. Its limit (E_ξ̂(ω), L̂(ζ̂, τ̂)) is block
     diagonal with the isolated zero (ω₀, τ̂₀). Steps 1, 3–5 of Theorem E⁺₂ are unchanged. ∎

> **Corollary Z⁺₂_V (density) [P].** Assume Proposition E⁺₂_V with X irreducible, ω₀ a simple root
> of E_ξ̂₀, and (NT): no non-zero w ∈ ℤv₁ + ℤv₂ has ∂_wF₂ ≡ 0 on C′. Then the exponential points
> of V are Zariski dense in V.

*Proof.* This is the proof of Corollary Z⁺₂ with the approximants of Theorem Z_E⁺
(`CURVE_FIBRES.md` §7i).
* **Approximants.** Delete the u-terms of the fibre equations. Treat ℓ := log K as an independent
  variable, so that the normalised system in (ω, τ̂) is holomorphic in (ζ̂, w), where w is a
  finite list of monomials K^{−r}ℓ^b (r > 0). Its zero at w = 0 is non-degenerate, being simple
  in ω and non-degenerate in τ̂.
  * The implicit function theorem gives approximants y°(p), holomorphic on a complex neighbourhood
    of the lattice points of the cone, with y°(p + Vm) = y°(p).
  * The exponential points are within e^{−cK^{θ*}} of them, as in step 3 of Theorem Z_E⁺.
* **The end of V.** As in step 1 of Theorem Z_E⁺, V near the end is a graph over (y, u) with
  u ∈ ℂ², and a polynomial G vanishing at the exponential points expands as Σ_j u^jĜ_j(y) with
  j ∈ ℤ².
* **The vertex.** The selection of a single vertex j₀ of the Newton polyhedron in the direction
  β(ξ̂), using (NT), is that of Corollary Z⁺₂. It depends only on F₂ and σ.
* **Along rays.** Steps 5–6 of Theorem Z_E⁺ apply to Ĝ_{j₀}∘y°: on each lattice ray it is 𝔪^D times
  a convergent series in 𝔪^{−1/N} with coefficients polynomial in log 𝔪. So it is not
  exponentially small unless it vanishes, and the half-lines are dense in an open cone. The
  immersion step of Corollary Z⁺₂ then forces Ĝ_{j₀} ≡ 0 on X, a contradiction. ∎

> **Corollary KS₂_V (the blind case) [P].** Assume (E⁺₂1) and condition (c) for Φ₁, and let ξ₀,
> L := (∇S(ξ₀); ∇F₂(ξ₀)) (a real 2 × n matrix), g and a root w₀ of g be as in Corollary KS₂.
> Assume (TR) at ζ₀ = 2πiξ₀, and let T(ζ₀) be the K-adic tropical surface.
> * (1) If ker L crosses T(ζ₀) transversally, every lattice point near Kξ₀ carries an exponential
>   point. No Gallinaro theorem, (E) or (F) is needed.
> * (2) At any crossing a (a ∈ T(ζ₀), La = 0), for instance a = 0 when T₁(ξ₀) ≠ ∅, suppose (E)
>   holds for L on a 2-dimensional component of in_a(𝒞), and (F) holds or the coincidence value
>   attached to c = (−w₀, Φ_{2,d₂−1}(ξ₀)) is outside B. Then V has infinitely many exponential
>   points [conditional on Gallinaro's Theorem 8.8].
>
> Density holds at simple roots w₀ under (I) at ξ₀, by Corollary Z_KS₂ with the normalisation of
> Theorem ZI_KK.

*Proof.* Put Z := 2πiδ + a·log K + log t. Since La = 0, L·Z = 2πiLδ + L·log t, and the expansion
of Corollary KS₂ holds with an error O((log K)^C/K). So the limit system is
g(ℓ₁·log t + 2πiℓ₁·δ) = 0, ℓ₂·log t + 2πiℓ₂·δ + c₂ = 0, on in_a(𝒞).
* (1) On a T_U-orbit O at a transverse crossing, L·log t takes every value in ℂ², because L|_{U⊗ℂ}
  is invertible. So for every δ the limit system has the non-degenerate zero
  L·log t = (w₀, −c₂) − 2πiLδ on O, uniformly for bounded δ. Then argue as in Corollary EK_e(1).
* (2) is Corollary KS₂ with W replaced by in_a(𝒞), through Theorem GKK_e and Theorem BG, as in
  Corollary GG_K.
* *Density.* Steps 1–4 of Corollary Z_KS₂ apply with y = ζ₀/ε + log(1/ε)·a + η̃, as in Theorem
  ZI_KK. ∎

* **Lemma Q is no obstruction here.** For a non-product the cone of Proposition E⁺₂_V need not be
  a cone of the limit fibre's fan. And the blind case gets cell charts at every transverse
  crossing.
* **m = 2.** By Lemma E⁺₂(d), which concerns X alone, every curvilinear real component of
  multiplicity 2 falls under Proposition E⁺₂_V (θ* > 0) or Corollary KS₂_V (θ* ≤ 0).
* **No numerical check** is attached to §7a. Its ingredients are checked separately:
  `num/e2plus_check.py` for the product case, and `num/kger_check.py` for the K-adic end.

### 7b. (E) failing (D2)

For a product, (E) fails at a real point when W is fibred by curves in cosets of a rational
subtorus T_R with R ⊆ ker L (Lemma EF). For a non-product, (E) is a condition on in_a(𝒞) at each
crossing a, and it matters only at non-transverse crossings: the cell charts do not use it.
* **What transfers.** Suppose all crossings are at a = 0, for instance under (ED), and (E) fails
  on T₁(ξ) for ξ in an open subset of the real points of a real-type component C′.
  * Lemma D2 (`PRODUCTS_SURFACE.md` §2d) applies to the surfaces W_ξ := T₁(ξ) for each ξ. Its
    proof uses Lemma EF on each W_ξ, Baire over the countably many rational R, and the cone C′.
  * It gives one rational R with W_ξ fibred by free curves in T_R-cosets, and C′ + R_ℂ = C′.
* **What does not.** The charts of the product case need the whole fibre to have the same
  structure, not only its leading part:
  * Proposition D2_B needs case B for X and the T_R-fibration of every fibre;
  * Theorem RO₂ works at the boundary curve of W along a ray v ∈ R, at contacts 2πiξ₀ + ηv.
  * For a non-product the boundary curve moves with the contact. The natural statement is RO₂
    through Theorem FK_V, with the K-adic boundary variety at 2πiξ₀ + ηv in place of D_ρ and η as
    an unknown. It is not written out.

## 8. Numerical checks (`num/e2v_check.py`, `num/cc_check.py`, `num/zq_check.py`)

**The example** (n = 4, e = 2).
* X = {Φ₁ = x₁, Φ₂ = x₂}, with Φ_i = F_i + l_i·y, where:
  * F₁ = y₁(r·y) + Q₁(y₂, y₃, y₄) with r = (0, 0.3, 1, −2);
  * F₂ = y₁(a·y) + Q₂(y₂, y₃, y₄) with a = (0, 1, i, 0);
  * Q₁ and Q₂ are random complex quadratic forms.
* ξ₀ = e₁ is a smooth real point of C, with R(ξ₀) = ℝr. Here r ∝ (0, 3, 10, −20) is rational, so
  this is the rational rank-one case s = 1 (see the remarks after Theorem PS_V).
* The fibres are those of `FIBRE_FAN.md` §2:
  * G₃ = y₃s₁ + s₂ + a₃s₃ + a₄s₄ − 1;
  * G₄ = b₁s₁ + y₄s₂ + b₃s₃ + s₄ − 1.

  The fibre over y is an affine plane, and Σ is the Bergman fan with flag cones
  cone(e_i, e_i + e_j).
* **The end** σ = cone(e₃, e₃ + e₄) has (r·v₁)(r·v₂) = −1 < 0.
  * GER's leading system there is ζ₃τ₁ = ζ₄τ₂ = 0, with no solution in the torus. So Lemma E₂ of
    `GENERAL_V.md` §5a does not apply.
  * The K-adic system with v = (−1, −1) is ζ₃t₁ = 1, ζ₄t₂ = 1, which is non-degenerate.

**Results.**
* dim_ℝ R(ξ₀) = 1. The image of Im M, with M = (LV)^{−1}L, is orthogonal to (r·v₁, r·v₂) to
  machine precision.
* For η with Im(M)η = (−1, −1), put θ = ξ₀ + 0.01η = (1, 1/50, 0, 0).
  * The root ω₀ = (−0.0616 − 0.0169i, −0.0764 + 0.0188i) continues the root ω = 0 at ξ₀ along the
    segment.
  * Re ω stays in the open negative quadrant along the whole path. The first-order prediction is
    (−0.0628 ∓ 0.0188i).
* For K = 100, 200, …, 6400 (K ∈ 50ℤ), Newton's method from the KGER prediction
  y = Kζ₀ + (log K)Ev + E log t₀ converges to an exponential point of V.
  * Residuals are ≤ 10⁻⁴⁴.
  * K·|y/K − ζ₀|/log K = 1.110, 1.105, 1.091, 1.080, 1.074, 1.071, 1.070, so |y/K − ζ₀| decays like
    log K/K.
  * τ/(K^v t₀) → 1: its distance from 1 falls from 0.70 to 0.011.
  * Re(y₁, y₂) ≈ −log K + log|t₀|, so s₁ and s₂ are of size 1/K. Re(y₃, y₄) ≈ K·Re(ζ₃, ζ₄), down
    to (−879, −487).
* **Control.** At σ′ = cone(e₂, e₂ + e₃), r·v₁′ = 0.3 and r·v₂′ = 1.3 have the same sign.
  * (r·V′)·Im M′ = 0 to 2·10⁻¹⁷. So the first-order Re ω never lies in the open negative quadrant:
    over 2000 random η, the largest value of min(−Re ω₁, −Re ω₂) is −6·10⁻⁴.
  * The exact roots at |η| = 0.01 in 40 random directions behave the same way, with largest value
    −1.2·10⁻³. Lemma E₂ makes no claim beyond first order; this only shows that the first-order
    mechanism is absent.

**Theorem CC_ED** (`num/cc_check.py`, output `num/cc_check.out`).
* The data are those of `num/corner_check.py` (n = 4, real type, case (γ), q = e₁,
  r = (0, √2, −1, √3)), but with ξ₀ = (0, 1, √2 + √3, 1). Then the corner direction
  v_* = e₂ + √2e₃ with r·v_* = 0 is not parallel to ξ₀.
* The fibre over y is s₁ = w(y)(1 + κu₁), s₂ = u₁(1 + au₂), s₃ = u₂(1 + bu₁ + cu₂),
  s₄ = d₀ + u₁ + eu₂, with w(y) := w*(1 + β(y₂ − y₄)/y₄). It depends on y only through a ratio of
  degree 0, so (ED) holds, and s₁ omits w(y) on the fibre over y.
* The parameters are tuned so that N₁′ vanishes identically along the leading-order chart family:
  the coefficients of L₁², L₁ and 1 are zero to 160 digits. So (ν) fails.
* The coupling is β(Z₂ − Z₄) ≍ log K, so (ν_V) holds for β ≠ 0.
* **β = 0.3.** For K = 10³ … 10³⁰, on the sheet p = (0, K, round((√2 + √3)K), K), Newton's
  method from the coupled prediction converges, with residuals ≤ 10⁻¹⁵⁸.
  * Re L₂/Re L₁ = 1.388 → 1.411, tending to √2.
  * Re L₁/log K = −1.13 → −0.983, which is −1 + (log log K + log|β/2πκ|)/log K, since
    |u₁| ≍ β log K/(2π|κ|K).
  * |u₁/u₁^pred − 1| for the coupled prediction falls from 2·10⁻² to 2·10⁻²⁸. The product
    formula (e^{−N₁′/(2πiKμ)} − 1)/κ is zero to 158 digits.
* **β = 0 (the product).** There is no point at this level. The chart sits at depth j₀ = 2, as
  Theorem LS₂⁺ (`PRODUCTS_SURFACE.md` §4a) predicts.
  * The second row shifts Z₃ by N₂/(2πiKλ). So the next-order term is ν₂ = ∂_{Z₃}N₁′·N₂/λ, and
    |u₁| ≍ (log K)³/K².
  * The prediction matches the exponential points to 3·10⁻⁵ at K = 10⁶ and to 2·10⁻²⁸ at
    K = 10³⁰.
  * Re L₁/log K = −1.68, −1.76, −1.81, −1.85, −1.89 at K = 10⁶, 10¹⁰, 10¹⁵, 10²⁰, 10³⁰, tending to
    −2.

**Proposition Z_q** (`num/zq_check.py`, output `num/zq_check.out`).
* **The example** (n = 4, e = 2) is that of the remark after Lemma ZR_V.
  * Φ₁ = y₁y₄ + y₂ − x₁ and Φ₂ = y₁² + y₂² + y₃² + y₃ − x₂, so C′ = {y₄ = 0,
    y₁² + y₂² + y₃² = 0} ⊆ e₄^⊥, and X is free.
  * The fibre is s₃ = y₁ + 1 + s₁ + s₂, s₂s₄ = s₁(y₂ + 2 + s₁ − s₂).
  * With V = [(1, 0, 0, 1), (0, 1, 0, −1)] and E = [e₃, e₄], it is the graph
    τ = (y₁ + 1 + u₁ + u₂, y₂ + 2 + u₁ − u₂). So γ(y) = (y₁ + 1, y₂ + 2) moves with y, v = (1, 1),
    and q = e₄ has qV = (1, −1), qE·v = 1 and m₀ = 1.
  * The contacts are ω₀(κ) = (−a − iπκ₂, −a + iπκ₂) with a = π(κ₂² + 2κ₁²)^{1/2}. So
    Re ω₀ ∝ (−1, −1) for every κ, as step 4 says.
* **Results.** On three rays of lattice points κ, for K = 10, …, 10⁴, Newton's method from the
  truncated approximant converges to exponential points.
  * Residuals of the X- and fibre equations are ≤ 6·10⁻⁵², and −log|u|/K tends to a/|κ|.
  * Re(w₁ − w₂)/log K = −1.25 at K = 10⁴, tending to −1. The quantity
    ||u₁/u₂|·|τ₂| − |e^{q*}|||, with q* := −ω₂/ω₁, falls like 1/K (to 1.1·10⁻⁵). So q·y = y₄ has
    no log K drift, and |u^{qV}| ≍ K^{−qE·v} as in step 6.
  * The edge identity e^{w₁−w₂} = e^{h(y)}, h = y₄ − log(y₂ + 2), holds to 10⁻⁵⁷ once K ≥ 100.
  * On each ray take f := s₂s₄ − e^{q*}s₂, with q* the value for that ray. Its edge sum is
    e^{y₄} − e^{q*}. |f/u₂| decays only like log K/K (5·10⁻⁵ at K = 10⁴), not exponentially, so
    f does not vanish at these points. This is the tameness that step 7 uses.
* **Control.** With Φ₁ := y₄ − c₀, X lies in {y₄ = c₀}. The contacts and the chart are the same,
  and f := s₂s₄ − e^{c₀}s₂ vanishes at every exponential point to 2·10⁻⁵⁷: freeness is needed.

## 9. What is left for step 5

* **Smooth real points** (after §5). Missing:
  * crossings when (i), (ii) or (i₀) of Lemma X₂ fail, or when m = m₀ and 0 is the only crossing;
  * omitted coincidence values at non-transverse crossings without (ED). Under (ED) they are
    Theorem CC_ED. Without it, the K-adic structure near the coincidence curve can change at the
    scale of the chart; the heuristic after Theorem CC_ED suggests the e = 1 theory on the
    coincidence curve. This is the e = 2 form of Theorems LS_V, KZ and R of `CURVE_FIBRES.md`;
  * density at the log-scale charts (as for products, where it is open for s = 1 with a rank-one
    rational kernel), and at the cell and GG_K charts on components in rational hyperplanes (the
    rational real type). Proposition Z_q does not reach these charts: their fibre coordinates are
    not exponentially small, so the fibre cannot be truncated at the end.
* **Non-reduced real components** (after §7a): non-curvilinear components of unequal orders (equal
  orders are Proposition E⁺⁺₂_V, `PRODUCTS_SURFACE.md` §2e), and the cases the product theory
  leaves open (`ASSEMBLY_E2.md` §3, item 6).
* **D2 for non-products** (§7b): Proposition D2_B and Theorem RO₂ with a moving fibre, the latter
  through Theorem FK_V.
* **The aligned resonance of Lemma ZR_V(4).** *Done for e = 2* (Proposition Z_q, §2b), and for
  e ≥ 3 under (OPEN). Without (OPEN) it needs the general face case of `FIBRE_FAN.md` §6.
* **Assembly.** *Done:* Theorem M2_V (`ASSEMBLY_E2.md` §4).
