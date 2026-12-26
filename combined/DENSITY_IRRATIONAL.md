# Zariski density at irrational directions (Theorem ZI), and a real-type complement (Theorem Z_GK)

**Status.**
* **Theorem ZI [P], new.** Consider any of the three charts used for existence:
  * a real direction at infinity, for any irreducible V (Theorem GK, with Proposition C2 of
    `BOUNDARY_EAC.md`);
  * a face contact, for products (Theorem FK);
  * a maximal-cone contact, for products (Theorem E_m).

  Suppose the chart is non-degenerate and the imaginary part of its direction has ℚ-linearly
  independent coordinates. Then the exponential points of V are **Zariski dense in V**.
  * No real-type condition, freeness of X, frequency separation or Lindemann–Weierstrass step is
    needed.
  * Irrationality of the direction forces the boundary data to be additively free. So the
    existence input is Theorem BG with no coincidence condition, and through it Gallinaro's
    Theorem 8.8 (`BOUNDARY_EAC.md`).
* **Theorem Z_GK [P].** A complement for directions that all satisfy rational relations, the
  typical source of coincidences. If the real directions at infinity form a family of real type
  along which the coincidence data are not rigid, the points are again Zariski dense. It uses
  Lemma AX of `BOUNDARY_EAC.md` §8.3.
* **Theorem ZR [P], new.** Resonant directions. Density holds whenever the complexified
  accumulation set is Zariski dense in the limit problem. Ax's theorem gives an explicit
  criterion (Proposition ZR′), and when it fails the limit data lie in a proper weakly special
  section ("aligned resonance").
* **What is left of density (A8)** (§6): aligned resonances, non-products in the real-part regime
  (K-adic charts), and degenerate charts.
* Nothing here is machine-checked. It needs an independent check.

## 1. The mechanism in one paragraph

At a non-degenerate chart, V near infinity is an analytic family over ε = 1/K whose fibre at
ε = 0 is the limit problem A × Γ, an affine space times a variety. An exponential point of V
corresponds, up to an error that tends to 0 with ε, to an exponential point of A × Γ *twisted*
by a torus element t(ε) = e^{−i·Im(ζ₀)/ε}. If Im ζ₀ has ℚ-linearly independent coordinates,
t(ε) is dense in the compact torus as ε → 0. The exponential points therefore accumulate on the
whole set Σ ⊆ A × Γ where the δ-map takes values in the compact torus. Σ is a **maximal totally
real submanifold**, because the δ-map is a local biholomorphism at non-degenerate points. A
polynomial F vanishing at all exponential points has an expansion in ε whose coefficients
vanish on Σ, hence identically. So F vanishes on V. At face contacts the coordinates along τ are
exponentially small, and the phases of their monomials are further torus variables, handled the
same way.

## 2. Setting and hypotheses

**Charts.**
* *(GK) Real direction, any V.* A real direction ξ₀ at infinity of X := closure of π₁(V). Write
  ζ₀ := 2πiξ₀, τ := {0}, and let Γ be an e-dimensional irreducible component of V's limit fibre
  T₁^V(ξ₀) (`BOUNDARY_EAC.md` §8.2). The limit problem is A × Γ, with A := A_X(ξ₀) =
  {η : Lη + c = 0} ⊆ ℂⁿ.
* *(FK / E_m) Contact, products V = X × W.* A cone τ of a unimodular fan structure on Trop(W),
  of codimension r ≥ 0, and a contact ζ₀ = V_τω₀ + 2πiE_τθ₀ ∈ C := Z(Φ_top), with Re ω₀ < 0
  componentwise. Let Γ be an r-dimensional irreducible component of Γ_τ = W̄ ∩ O_τ. The case
  r = 0 is Theorem E_m, where Γ is a point.
  * The limit problem is the quotient A × Γ ⊆ ℂ^{k+r} × (ℂ^×)^{k+r}, with
    A := {b : Λb + c′ = 0} (`BOUNDARY_EAC.md` §8.1(iii)).
  * Coordinates: y = V_τa + E_τb, and s = (u, G(u, γ)) on W near O_τ, with u ∈ ℂ^{m−r} small
    and γ ∈ Γ.

**Non-degeneracy (N).**
* ζ₀ is a smooth point of Z(Φ_top), or of C_X in the GK case.
* (b) holds, in the FK case.
* At a generic point of Γ, condition (a) holds and so does (E). Here (a) is: W̄ smooth and
  transverse to O_τ (FK, E_m), or the transversality of GK for some complete intersection
  containing V.

Let Γ° ⊆ Γ be the dense open set where (a) and (E) hold, and define
Ψ₀(η, γ) := e^{η}γ^{−1} on A × Γ°. In the FK case, use e^{b} in place of e^{η}. Ψ₀ is the δ-map
of the limit problem, and it is a local biholomorphism on A × Γ° by (E) (Proposition C1).

**Irrationality (I).** The coordinates of Im ζ₀ ∈ ℝⁿ are ℚ-linearly independent. This does not
depend on the ℤ-basis. In the GK case it says that the coordinates of ξ₀ are ℚ-linearly
independent.

> **Lemma 1.** (I) implies (F) for the chart, and hence Σ := Ψ₀^{−1}(compact torus) ≠ ∅.

*Proof.*
* If (F) fails, some rational Q̃ ≠ 0 lies in the row space of L.
  * In the GK case, μᵀL = q ∈ ℚⁿ ∖ {0} directly.
  * In the FK case, μᵀΛ = q ∈ ℚ^{k+r} ∖ {0}. Put ν := ℓᵀμ. Then νᵀLV_τ = 0 and νᵀLE_τ = q. Since
    (V_τ | E_τ) is a ℤ-basis, Q̃ := νᵀL is rational and non-zero.
* Euler gives Lζ₀ = 0, so Q̃·ζ₀ = 0, and in particular Q̃·Im ζ₀ = 0. This contradicts (I).
* By Theorem BG, with Z := Γ ∖ Γ°, there is a solution γ ∈ Γ° and z with e^z = γ and
  Λz + c′ = 0. In the GK case Λ = L and c′ = c.
* So η := z lies in A, and Ψ₀(η, γ) = 1 lies in the compact torus. ∎

**Σ is maximal totally real.** Ψ₀ is a local biholomorphism, and the compact torus is a maximal
totally real submanifold of the algebraic torus. So Σ is a totally real submanifold of A × Γ° of
real dimension dim_ℂ(A × Γ). A holomorphic function on a connected open set that vanishes on a
non-empty open piece of Σ vanishes identically.

## 3. Theorem ZI

> **Theorem ZI.** At a chart satisfying (N) and (I), the exponential points of V are Zariski dense
> in V.

*Proof.* We give the FK/E_m case. The GK case is the same with no u-coordinates and no phases;
there V is a component of a complete intersection Z, and Proposition C2 places the points on V.

**Step 1: V near the stratum as a family over ε = 1/K.**
* Write y = ζ₀/ε + η. Since Φ_top(ζ₀) = 0, the scaled equations ε^{d_j−1}(Φ_j(ζ₀/ε + η) − x_j)
  are polynomial in ε. At ε = 0 they become Lη + c.
* Since L has rank m (ζ₀ is smooth), X near infinity in direction ζ₀ is an analytic family over
  ε whose fibre at ε = 0 is the affine space {Lη + c = 0}, of dimension k. By (b), writing
  η = V_τa + E_τb, the map η ↦ b identifies that space with A; a is then a function a(b)
  (`BOUNDARY_EAC.md` §8.1(iii)).
* W near O_τ is a graph over (u, γ), by (a).
* So, for small ε, points of V are parametrised analytically by (ε, η, u, γ), with η in a
  trivialisation of X_ε ≅ A. There is one redundant direction, η ↦ η + ℂζ₀, which changes nothing
  below.

**Step 2: exponential points accumulate on Σ, for every phase.**
* In these coordinates e^y = s reads:
  * u = e^{ω₀/ε + a(η)}, so u is determined and exponentially small;
  * G(u, γ) = e^{2πiθ₀/ε}e^{b(η)}.
* Since G(u, γ) = γ + O(|u|), the second equation reads
  Ψ_ε(η, γ) := e^{b(η)}G(u, γ)^{−1} = t(ε) := e^{−2πiθ₀/ε}, where Ψ_ε → Ψ₀ in C¹ as ε → 0. The
  error is O(ε) from the trivialisation of X_ε, plus an exponentially small term from u.
* Put φ(ε) := e^{i·Im ω₀/ε} ∈ (S¹)^{m−r}. Then (t(ε), φ(ε)) is the image of the line
  ε^{−1}·Im ζ₀ in the torus ℝⁿ/2πℤⁿ, read in the basis (V_τ | E_τ). By (I) and Kronecker's
  theorem for flows, it is dense in (S¹)^{k+r} × (S¹)^{m−r} as ε → 0.
* Fix (η*, γ*) ∈ Σ and φ* ∈ (S¹)^{m−r}. Choose ε → 0 with t(ε) → Ψ₀(η*, γ*) and φ(ε) → φ*.
  The inverse function theorem for Ψ_ε gives exponential points with (η, γ) → (η*, γ*) and
  phase φ(ε) → φ*.

**Step 3: expansion of F.**
* Let F be a regular function on ℂⁿ × (ℂ^×)ⁿ vanishing at every exponential point of V. After
  multiplying by a monomial s^β, which changes no zero set on the torus, F is regular along O_τ
  in the chart.
* On V near the stratum, F = Σ_{j ∈ ℕ^{m−r}} F_j(y, γ)u^j, with F_j polynomial in y and analytic
  in γ.
* Let J := {j : F_j ≢ 0 on X × Γ near the chart}. If J = ∅ then F vanishes on an open subset of
  V, so F ∈ I(V). Suppose J ≠ ∅.
* Put w := −Re ω₀ ∈ ℝ^{m−r}_{>0}, μ := min_{j∈J} j·w, and J₀ := {j ∈ J : j·w = μ}. Then J₀ is
  finite and non-empty, and j·w ≥ μ + c for some c > 0 when j ∈ J ∖ J₀.
* Write ε^D F_j(ζ₀/ε + η, γ) = Σ_{i≥0} ε^i f_{j,i}(η, γ), with D := deg_y F. The f_{j,i} are
  analytic on A × Γ° near the chart.
* At an exponential point, by Cauchy estimates for the tail,
  ε^D e^{μ/ε} F = Σ_{j∈J₀} φ(ε)^j e^{j·a(η)} Σ_i ε^i f_{j,i}(η, γ) + O(e^{−c/(2ε)}).

**Step 4: induction.**
* Suppose f_{j,i′} ≡ 0 for all j ∈ J₀ and i′ < i. Divide by ε^i and let ε → 0 along the
  exponential points of Step 2.
* This gives Σ_{j∈J₀} φ*^j e^{j·a(η*)} f_{j,i}(η*, γ*) = 0 for every φ* ∈ (S¹)^{m−r} and every
  (η*, γ*) ∈ Σ.
* For fixed (η*, γ*) this is a Laurent polynomial in φ* vanishing on the compact torus, so each
  coefficient is 0, and f_{j,i} vanishes on Σ.
* By maximal total reality, f_{j,i} ≡ 0 near the chart.
* So for j ∈ J₀ every f_{j,i} vanishes. Then F_j(ζ₀/ε + η, γ) = 0 for all small ε > 0, all η and
  all γ near the chart. These points fill an open subset of X × Γ, so F_j ≡ 0 there. This
  contradicts j ∈ J. ∎

**Remarks.**
* *(I) is generic along families.* Along a positive-dimensional family of contacts or real
  directions, (I) fails only on countably many proper real-analytic subsets {Q̃·Im ζ₀ = 0}, unless
  the whole family lies in a rational hyperplane. In that case (F) can fail, and §4 applies.
* *Relation to Theorem Z_m* (`DENSITY_EM.md`). For r = 0, Theorem ZI gives Z_m's conclusion
  whenever Im ζ₀ satisfies (I), with no freeness of X and no frequency-separation or
  Lindemann–Weierstrass step. Z_m remains the result for resonant ζ₀, where freeness of X does
  the work.
* *Why it works.* Step 2 replaces "points at lattice points" by points at *every* twist. That is
  possible because the exponential condition is solved by the inverse function theorem in the
  continuous parameter ε, not lattice point by lattice point.

## 4. Theorem Z_GK: rational real directions of real type

When every real direction satisfies a rational relation, (I) fails. A typical case is a rational
linear factor q·y of Φ_top, whose real zeros lie in q^⊥. Coincidences then occur
(`BOUNDARY_EAC.md` §5). Theorem ZI does not apply, but a limit-set argument does.

**Hypotheses.** Let 𝔅 := V̄ ∩ (H_∞ × (ℂ^×)ⁿ) be the boundary of V at y-infinity. Let 𝔅′ be an
irreducible component of 𝔅 of dimension n − 1, and P ⊆ ℙ(C_X) its image. Suppose:
* **(H1)** P is a component of ℙ(C_X), so the fibres of 𝔅′ → P have dimension e. For products
  this is automatic, with 𝔅′ = P × W.
* **(H2)** The real points of P are Zariski dense in P (P is of real type).
* **(H3)** At a generic point of 𝔅′, (N) holds.
* **(H4)** Let M_P be the ℚ-space of rational vectors in the row space of L(ξ) for every ξ ∈ P,
  and s := dim M_P. Either s = 0, or the coincidence data c′_M of `BOUNDARY_EAC.md` §5 have
  components ℚ-linearly independent modulo constants on P.

> **Theorem Z_GK.** Under (H1)–(H4), the exponential points of V are Zariski dense in V.

*Proof.*
1. **Good real directions.**
   * P is defined over ℝ, since its conjugate contains the Zariski-dense set P(ℝ). P has a smooth
     real point, since otherwise P(ℝ) ⊆ Sing P. Near one, P(ℝ) is a totally real submanifold of
     dimension dim_ℂ P.
   * Let S ⊆ P(ℝ) be the set of good points: (N) holds at a generic point of every e-dimensional
     component of 𝔅′_ξ, the rational row space equals M_P, and c′_M is regular. S is the
     complement of countably many proper closed sets in an open piece O of P(ℝ), so it is dense
     in O and Zariski dense in P.
2. **Limit points.** For ξ ∈ S and each e-dimensional component T of 𝔅′_ξ:
   * if s = 0, Theorem BG gives boundary solutions Zariski dense in T;
   * if s ≥ 1 and w*(ξ) ∉ B(ξ), Proposition BR gives boundary solutions Zariski dense in every
     component of T ∩ χ^{−1}(w*(ξ)).

   By Theorem GK and Proposition C2, each such τ₀ is the limit, in ℙⁿ × (ℂ^×)ⁿ, of exponential
   points of V converging to ([ξ], τ₀). Let 𝓛 be the set of these limits.
3. **The closure of 𝓛 contains 𝔅′.** Let Y ⊇ 𝓛 be closed.
   * *If s = 0:* for ξ ∈ S, Y contains every e-dimensional component of 𝔅′_ξ. By Chevalley,
     {ξ : dim(Y ∩ 𝔅′)_ξ ≥ e} is constructible and contains the Zariski-dense set S, so
     dim(Y ∩ 𝔅′) ≥ (n − e − 1) + e = n − 1.
   * *If s ≥ 1:* let Ψ: 𝔅′ → P × (ℂ^×)^s be (ξ, τ) ↦ (ξ, χ(τ)). It is dominant, by Proposition
     BR(a), with fibres of dimension e − s.
     * By Lemma AX, applied on O and then on S by continuity, {(ξ, w*(ξ)) : ξ ∈ S} is Zariski
       dense in P × (ℂ^×)^s.
     * So it stays Zariski dense after removing the proper closed set where w ∈ B(ξ).
     * Over that dense set, Y contains the (e − s)-dimensional fibre components of Ψ. Hence
       dim Y ≥ (n − e − 1) + s + (e − s) = n − 1.
4. **Conclusion.** If all exponential points of V lay in a proper closed 𝒵 ⊊ V, then 𝓛 would
   lie in 𝒵̄ ∩ (H_∞ × (ℂ^×)ⁿ), which has dimension ≤ n − 2. ∎

* This extends Theorem Z_K (`KRONECKER.md` §5, products with a curve: case (ii) is s = 1) and
  Theorem Z_GK1 (`GENERAL_V.md` §3.1) to fibres of every dimension and to V without (CI).
* (H4) fails exactly for **rigid** coincidences (`BOUNDARY_EAC.md` §8.3).

## 5. Resonant directions: Theorem ZR

Now let Im ζ₀ satisfy rational relations. The same proof works, with the compact torus replaced
by the closure of the twist flow, as long as Ax's theorem makes that closure's complexification
"big enough".

**Set-up.**
* Write v := Im ζ₀ in the basis (V_τ | E_τ). In the GK case v = 2πξ₀.
* Let R := {q ∈ ℚⁿ : q·v = 0}, of dimension ρ, and choose Q ∈ ℤ^{ρ×n} whose rows are a basis of
  the saturated lattice R ∩ ℤⁿ.
* Let K be the closure of {e^{iTv} : T > 0} in (S¹)ⁿ. It is the connected compact subtorus with
  Lie algebra R^⊥, of dimension n − ρ. Its complexification is K^ℂ = {w ∈ (ℂ^×)ⁿ : w^Q = 1}.
* **The limit problem at level ℂⁿ** is V_lim := A × B, of dimension n, with:
  * A := A_X(ζ₀) = {η : Lη + c = 0};
  * B := Γ in the GK case, and B := in_τ(Γ) = {ũ^{V_τ}γ^{E_τ}} in the FK and E_m cases.
* δ(η, s̃) := s̃e^{−η}. Let V_lim° be the set where δ is a local biholomorphism, which by (N) is
  dense and Zariski open (Proposition C1).
* **FK bookkeeping.** In the FK case put ũ := u·e^{−Re ω₀/ε}, the normalised coordinate along τ.
  * At an exponential point, ũ = φ(ε)e^{a(η)} and γ = e^{2πiθ₀/ε}e^{b(η)}(1 + o(1)). Hence
    δ(η, s̃) → e^{iv/ε}, so the limit data lie on δ^{−1}(K).
  * The coefficients of Step 3 combine into g_i(η, s̃) := Σ_{j∈J₀} ũ^j f_{j,i}(η, γ).
  * In the GK case put g_i := f_i.

> **Theorem ZR.** At a chart with (N), suppose δ^{−1}(K) ∩ V_lim° ≠ ∅ and:
> **(ZR)** at some point of δ^{−1}(K) ∩ V_lim°, the germ of δ^{−1}(K^ℂ) is Zariski dense in
> V_lim.
> Then the exponential points of V are Zariski dense in V. For ρ = 0, (ZR) is automatic, and
> this is Theorem ZI.

*Proof.*
1. **Accumulation.** As in Step 2 of Theorem ZI. The flow e^{iv/ε} is dense in K, and the
   inverse function theorem applies to the perturbed δ. So every point of δ^{−1}(K) ∩ V_lim° is a
   limit of the data of exponential points of V.
2. **Algebraicity.**
   * The coefficients f_i and f_{j,i} are algebraic functions on V_lim near the chart. They are
     Taylor coefficients in ε of implicit functions of polynomial systems, and G is algebraic.
   * Hence each g_i is algebraic.
3. **Induction.**
   * As in Step 4 of Theorem ZI, g_i vanishes on δ^{−1}(K) near the base point.
   * δ is a local biholomorphism, and K is maximal totally real in K^ℂ. So δ^{−1}(K) is a
     maximal totally real submanifold of the complex manifold δ^{−1}(K^ℂ), both of dimension
     n − ρ, and g_i vanishes on the germ of δ^{−1}(K^ℂ).
   * Let P(x, T) be the minimal polynomial of g_i. Then P(x, 0) vanishes on that germ, which is
     Zariski dense by (ZR). So P(x, 0) ≡ 0, and g_i ≡ 0.
   * In the FK case, g_i is a Laurent polynomial in ũ, which is free on in_τ(Γ). So every
     f_{j,i} with j ∈ J₀ vanishes.
   * The rest is the induction of Theorem ZI. ∎

**When does (ZR) hold?**
* Near a point of δ^{−1}(K), the set δ^{−1}(K^ℂ) is {(η, s̃) ∈ V_lim : Qη = Log(s̃^Q)} for a branch
  Log.
* Let Π := (Qη, s̃^Q): V_lim → ℂ^ρ × (ℂ^×)^ρ. Let A_Q := Q(A), an affine space of dimension ρ_A,
  and let W_Q be the closure of the image of B under s̃ ↦ s̃^Q, of dimension d.
* Let 𝒢 be the image under Π of the germ. It is a germ of {(z, w) ∈ A_Q × W_Q : w = e^z}.

> **Proposition ZR′ (Ax–Schanuel criterion).** (ZR) holds if the coordinates of z = Qη are
> ℚ-linearly independent modulo constants on 𝒢. This is so in particular when:
> * (i) span_ℂ(R) ∩ (row space of L) = 0, so that A_Q = ℂ^ρ; and
> * (ii) for no q ∈ R ∩ ℤⁿ ∖ {0} is the character s̃^q constant on B.

*Proof.*
* **dim 𝒢 = ρ_A + d − ρ.**
  * Locally, the fibres of Π on the germ are full local fibres
    {η ∈ A : Qη = z} × {s̃ ∈ B : s̃^Q = w}: every such point satisfies Qη = Log(s̃^Q).
  * These fibres have dimension (dim A − ρ_A) + (dim B − d) generically.
  * The germ has dimension n − ρ, and dim A + dim B = n. Subtracting gives the claim.
* **Ax's theorem** (Ann. Math. 93 (1971), Thm 3). Apply it on 𝒢, where z is an immersion
  because 𝒢 lies in the graph of exp. It gives tr.deg_ℂ ℂ(z, e^z)|_𝒢 ≥ ρ + dim 𝒢 = ρ_A + d. Since
  Zcl(𝒢) ⊆ A_Q × W_Q, which has dimension ρ_A + d, we get Zcl(𝒢) = A_Q × W_Q.
* **Fibre argument.**
  * The Zariski closure Y of the germ contains, over each point of 𝒢, an open piece of a fibre
    of Π, of the generic dimension.
  * By Chevalley, the base points over which Y has fibres of that dimension form a constructible
    set. It contains the Zariski-dense set 𝒢, so it contains a dense open subset.
  * So dim Y ≥ n, and Y = V_lim.
* **Under (i) and (ii).** By (i), 𝒢 is the graph of Log over a germ of W_Q. A relation
  Σr_iz_i = const on 𝒢 would make w^r constant on W_Q, so s̃^{rQ} would be constant on B. (ii)
  excludes this. ∎

**Remarks.**
* *Relations that hold on all of V_lim impose nothing.* Suppose q ∈ R has q·η constant on A and
  s̃^q constant on B. Then (s̃e^{−η})^q is constant on V_lim, and it equals 1 at the base point.
  So q can be dropped from R. Assume this has been done.
* *When (ZR) fails.* Then some q = rQ ∈ R has Σr_iz_i = q·η constant on 𝒢, but not on all of
  A_Q × W_Q. The germ, and with it the leading-order limit data of the exponential points, lies
  in the **proper** weakly special section {q·η = c, s̃^q = e^c} of V_lim. Call this an
  **aligned resonance**.
  * The leading-order method cannot decide density there. Such a chart is degenerate for density
    and belongs with the degenerate charts of A7 (`CHART_COMPLETENESS.md`).
* *Rational real directions.* If ξ₀ ∈ ℚⁿ, then the row space of L lies in ξ₀^⊥ = span_ℂ(R), so
  (i) always fails. There A_Q = {Mz + c = 0}, where L = MQ. Then 𝒢 is the germ of exponential
  points of the *quotient* boundary problem {Mz + c = 0} × W_Q, and (ZR) is Ax-independence for
  that problem.
* *Products with a curve (Theorem Z_K, case (ii)): (ZR) fails at a single direction.*
  * There ℓ = μq and ξ₀ ∈ q^⊥ is generic, so ρ = 1 and R = ℚq. Then A_Q = {q·η = −c/μ} is a
    point, 𝒢 is a point, and the limit data lie in A × {s ∈ W : s^q = e^{−c/μ}}. That is an
    aligned resonance.
  * This is why Theorem Z_K (and Theorem Z_GK, §4) must move ξ₀ along q^⊥ and use the variation
    of c/μ (Lemma AX).
* *Isolated highly resonant directions.* If ξ₀ is rational and Γ maps generically finitely to
  (ℂ^×)ⁿ/exp(ℂξ₀), then 𝒢 is a point and (ZR) fails. The twists are then periodic, so a single
  such direction cannot give density. It must come from a family of directions (Theorem Z_GK) or
  from another chart.

## 5b. Non-products: the K-adic charts (Theorem ZI_K)

**Setting.** This is the setting of `FIBRE_FAN.md` §1–3.
* V = Z(Φ, G) satisfies (CI), with fibres of dimension m.
* σ = cone(V) is a maximal cone of the fibre fan, (V | E) is a ℤ-basis, and v ∈ ℚ^{n−m} is a
  K-adic weight.
* ζ₀ = Vω₀ + 2πiθ, with Re ω₀ < 0. In the coordinates y = Va + Eb, write a(ζ₀) =: α₀ and
  b(ζ₀) = 2πiθ_E.

**Non-degeneracy (N_K).**
* (i) c⁰_{j,α}(ζ₀) ≠ 0 for all j and α.
* ζ₀ is a smooth point of C_X, and LV is invertible, where L := DΦ_top(ζ₀). This is the
  non-degeneracy of the root ω₀.
* t₀ is a *non-degenerate* zero of t ↦ L^{(v)}(ζ₀, t): the Jacobian is invertible.

**Irrationality (I).** Im ζ₀ = (Im α₀, 2πθ_E) has ℚ-linearly independent coordinates.

> **Theorem ZI_K.** Under (N_K) and (I), the exponential points of V are Zariski dense in V.

*Proof.* We run the proof of Theorem ZI with four changes.

1. **Normalised coordinates.**
   * Put w₀ := Ev − V(LV)^{−1}LEv. Then Lw₀ = 0, and the E-part of w₀ is v.
   * Write y = ζ₀/ε + log(1/ε)·w₀ + η̃. Since Φ_top(ζ₀) = 0 and Lw₀ = 0, the scaled X-equations
     read Lη̃ + c + O(ε log²(1/ε)) = 0. So η̃ ranges over a deformation of A := A_X(ζ₀).
   * KGER's point y_K = K(Vω_K + 2πiθ) + (log K)Ev + E log t_K has this form with η̃ bounded:
     KV(ω_K − ω₀) = −(log K)V(LV)^{−1}LEv + O(1).
   * On the fibres, s = u^Vτ^E. Put t := ε^{v}τ and ũ := u·e^{−α₀/ε}ε^{a_w}, where a_w is the
     V-part of w₀.
   * With these choices, the exponential condition e^y = s becomes exactly ũ = e^{a(η̃)} and
     t = e^{2πiθ_E/ε}e^{b(η̃)}.
2. **The limit problem and the accumulation.**
   * At ε = 0, the K-adic fibre equations K^{−M_j}Ĝ_j become L^{(v)}(ζ₀, t) = 0 (`FIBRE_FAN.md`,
     proof of KGER). The errors are O(ε^{δ₁}), O(ε log(1/ε)) and O(e^{−c/ε}).
   * By (N_K), the fibre near the σ-stratum is a graph t = T(ε, η̃, u), with T → t₀.
   * At exponential points ũ = e^{a(η̃)} is determined, and the remaining condition is
     t₀e^{−b(η̃)}(1 + o(1)) = e^{2πiθ_E/ε}.
   * Since LV is invertible, ker L ∩ span V = 0. So η ↦ b(η) is an isomorphism from the direction
     space of A onto ℂ^{n−m}, and η̃ ↦ t₀e^{−b(η̃)} is a local biholomorphism A → (ℂ^×)^{n−m}.
   * As in Step 2 of Theorem ZI, the exponential points accumulate on every point of
     Σ_K := {η̃ ∈ A : |t₀e^{−b(η̃)}| = 1}, which is maximal totally real in A.
     * They do so jointly with every value of the V-phases φ := e^{i·Im α₀/ε} ∈ (S¹)^m.
     * The joint phase (φ, e^{2πiθ_E/ε}) is dense by (I).
     * The deformed maps converge in C¹. The error terms are analytic and tend to 0 with all
       their derivatives.
3. **Expansion.**
   * On V near the stratum, F|_V = Σ_j F̂_j(y)u^j, where F̂_j(y) is the u^j-coefficient of
     F(y, u, τ(y, u)).
   * At exponential points, u^j = e^{jα₀/ε}ε^{−ja_w}ũ^j.
   * Along y = ζ₀/ε + log(1/ε)w₀ + η̃, each F̂_j has an expansion Σ ε^a(log ε)^b f_{j,a,b}(η̃),
     with a ∈ (1/N)ℤ bounded below and b bounded. The fibre coordinate τ = ε^{−v}t is a Puiseux
     series in ε^{1/N} with coefficients polynomial in log(1/ε).
   * The terms are ordered first by e^{j·Re α₀/ε}, which gives a leading Newton face J₀, then by
     ε^{a − j·Re a_w}, then by (log ε)^b.
4. **Phases.**
   * The fast phases e^{ij·Im α₀/ε} = φ^j enter as Laurent monomials in φ.
   * Besides them, the factors ε^{−ja_w} carry slow phases e^{−i(j·Im a_w)·log ε}.
   * Because log ε varies slowly, the fast phases equidistribute independently over any range of
     log ε. So the closure of the joint phase is (torus) × (closure of the slow curve).
   * A coefficient Σ_j φ^j e^{−i(j·Im a_w)λ}c_j that vanishes for all φ in the torus and all
     λ ∈ ℝ has every c_j = 0. It is a trigonometric polynomial in λ for each frequency class of
     φ^j, and the classes are separated by φ.

Run the induction of Step 4 of Theorem ZI.
* At each stage, the leading coefficient Σ_{j∈J₀} φ^j(slow phase)_j e^{j·a(η̃)}f_{j,a,b}(η̃)
  vanishes for all phases and all η̃ ∈ Σ_K.
* So each f_{j,a,b} vanishes on Σ_K, hence on A.
* For each j only finitely many (a, b) occur. So F̂_j ≡ 0 on an open subset of X, hence on X,
contradicting j ∈ J. ∎

* **Resonant ζ₀.** Theorem ZR's argument applies verbatim with this V_lim. Density holds under
  (ZR), and failures are aligned resonances.
  * *Since then (`SURFACE_FIBRES.md` §2, Lemma ZR_V).* At generic points of the contact manifold,
    (ZR) holds unless the component of C_X lies in a rational hyperplane. That holds for every
    fibre dimension. For e = 1 it is Lemma ZR_E of `CURVE_FIBRES.md` §7a. For e = 2 the
    rational-hyperplane case is Proposition Z_q (`SURFACE_FIBRES.md` §2b), by a face argument
    rather than (ZR).
* **What it gives.** Density for non-products at every non-degenerate K-adic chart at a maximal
  cone, with an irrational direction or with (ZR).

## 6. What is left of density (A8)

1. **Aligned resonances**, where (ZR) fails (§5). The leading-order limit data then lie in a
   proper weakly special section of the limit problem, which is a degenerate chart for density.
   ~~Resonant directions outside Theorem Z_GK~~ are otherwise settled by Theorem ZR.
2. ~~**Non-products in the real-part regime** (Theorem KGER of `FIBRE_FAN.md`). The K-adic charts
   carry log K terms, so the expansion in Step 3 is in ε and log ε. The method should extend,
   but this is not done.~~ *Done at non-degenerate maximal-cone K-adic charts (Theorem ZI_K,
   §5b).* K-adic charts at lower faces have no existence theorem yet (non-product FK). They
   belong with A5/A7. *Since then:* Theorem FK_V (`FACE_KRONECKER.md` §6) [P] gives existence
   at non-product face contacts, at a K-adic weight v′ with Λv′ = 0, and Theorem ZI_FK there [P]
   gives density under (I) or (ZR).
3. **Degenerate charts** (A7). Density there is part of chart completeness. This includes the new
   log-scale charts of `CHART_COMPLETENESS.md`, whose density is not proved. *Done since, for
   products with a curve:* `DENSITY_CURVE.md`, Theorem PCZ. This covers the LS, LS_S and E⁺
   points and the aligned resonances they produce.

At a K-generic parameter, (N) transfers from the generic fibre. So **in route A, density at a non-degenerate chart now fails only for aligned resonances
(item 1)**, and for non-product face charts, where existence itself is not yet written.

*Update (`CURVE_FIBRES.md` §7a) [P].* The K-adic Kronecker charts of non-products at real
directions (Theorem GKK: points y = 2πip + a·log K + log t with ℓ·a = 0) are non-degenerate
charts too. Theorem ZI_KK gives density there under (I), by this note's Theorem ZI with the
normalisation of Theorem ZI_K (w₀ = a). As before, rational directions give aligned resonances.

## 7. Checks

* **Step 2, the accumulation on Σ.** `num/general_kronecker_check.py` exercises this.
  * In Example B (complex quadrics, n = 5, e = 2, real rank of L equal to 4), Σ projects onto the
    whole limit fibre. The runs start from arbitrarily chosen points τ₀ of the limit fibre, and
    Newton converges to exponential points with |τ* − τ(σ₁)| = O(1/K).
  * In Example C (real X), Σ projects onto the amoeba–plane set, and the runs start there.
  * Both match Step 2. In Example B, ξ₀ is a random real unit vector, so (I) holds with
    probability one.
* **No new numerics.** Zariski density itself is not a numerical statement. The new content is
  the uniqueness argument of Steps 3–4, which is algebra and complex analysis.
* *An independent check is advisable* of Step 3: the expansion along the stratum, and the tail
  estimate for J ∖ J₀.
