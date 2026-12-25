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
* **What is left of density (A8)** (§5): resonant directions outside Theorem Z_GK, non-products
  in the real-part regime (K-adic charts), and degenerate charts.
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

## 5. What is left of density (A8)

1. **Resonant directions outside Theorem Z_GK.**
   * These are isolated contact rays or real directions satisfying rational relations, and
     resonant families that are not of real type.
   * For maximal-cone contacts of products, Theorem Z_m handles resonance through freeness of X.
   * In general the natural tool is Ax's theorem. If Im ζ₀ satisfies the relations Q·Im ζ₀ = 0,
     the exponential points accumulate on the analytic set {Ψ₀ ∈ compact torus, (Ψ₀)^Q = 1}.
     Its Zariski closure is all of A × Γ unless a ℚ-combination of the relations is constant on
     A × Γ, which is a rational relation of the limit data. Making this precise is the next step.
2. **Non-products in the real-part regime** (Theorem KGER of `FIBRE_FAN.md`). The K-adic charts
   carry log K terms, so the expansion in Step 3 is in ε and log ε. The method should extend,
   but this is not done.
3. **Degenerate charts** (A7). Density there is part of chart completeness.

At a K-generic parameter, (N) transfers from the generic fibre, and (I) holds at a generic member
of any positive-dimensional family of contacts or directions not contained in a rational
hyperplane. So **in route A, density now fails only where existence is degenerate (A7), at
resonant isolated or rational directions (item 1), or for non-products (item 2).**

## 6. Checks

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
