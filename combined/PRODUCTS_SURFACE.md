# Products with a surface: what the charts give, and the log-scale chart at a boundary curve

**Status.**
* **Surfaces are not settled.** This note is the first step past curves (`PRODUCTS_CURVE.md`).
  Its scope is V = X × W with W ⊆ (ℂ^×)ⁿ a free surface and X ⊆ ℂⁿ irreducible of dimension
  n − 2.
* **What it contains.**
  * Proposition RS: when X × W is rotund. Unlike for curves, rotundity is not automatic.
  * Theorem PS₀ [P, by citation]: an inventory of what the existing charts give for surfaces.
  * Lemma B [P]: an omitted rank-one coincidence value is the value of the character on a whole
    boundary curve of W.
  * **Theorem LS₂ [P], new:** the log-scale chart at that boundary curve.
    * Case (α): the boundary datum L₂′·v_ρ vanishes.
    * Case (β): it does not, and the lattice G is cocompact. The lattice sheets must then drift
      like log K to absorb the logarithmic term. This mechanism has no analogue for curves.
* **Numerics.** `num/ls2_check.py` checks case (β) for n = 4 and K = 10³ … 10³⁰. The sheet grows
  like log K, u → 0 at the log scale, the predictions hold to 10⁻²⁵, and residuals are
  ≤ 10⁻⁴⁴.
* **The new obstruction is case (γ).**
  * G lies in a real line while L₂′·v_ρ ≠ 0. This always happens when the top forms are real, and
    for every rank-one coincidence when n = 3.
  * The logarithmic term can then be balanced only at a corner of the boundary curve, and only
    under a sign condition. This is the 2-dimensional form of the orthant condition of Theorem
    E_m.
  * It is not resolved here.
* **Literature.** For n = 3, X is a curve and dim π₁(V) = 1. That is the range of Mantova–Masser
  (without vertical projections). The new range is n ≥ 4, where 2 ≤ dim π₁(V) = n − 2 ≤ n − 1.
* Nothing here is machine-checked, and it needs an independent check.

## 1. Setting and rotundity

* X ⊆ ℂⁿ is irreducible of dimension n − 2, and W ⊆ (ℂ^×)ⁿ is a free irreducible surface.
* Where a linearisation is needed, X = {Φ₁ = x₁, Φ₂ = x₂} is a complete intersection. Its top
  forms F_i := Φ_{i,top} (degrees d_i) cut out C := C_X = Z(F₁, F₂) of pure dimension n − 2.
* Trop(W) is a 2-dimensional fan, with rays ρ (valuation vectors v_ρ) and maximal cones σ. In a
  toric compactification, the boundary of W is a union of curves D over rays, meeting at corner
  points over maximal cones.

> **Proposition RS.** X × W is rotund unless there is a non-zero rational subspace R ⊆ ℂⁿ of
> codimension r ≥ 2 with X + R = X, such that W maps onto a curve in the quotient torus
> (ℂ^×)ⁿ/exp(R).

*Proof.*
* Rotundity asks that dim M(X) + dim [M](W) ≥ r for every rational surjection M: ℂⁿ → ℂ^r.
* W is free, so [M](W) is not a point.
* If dim [M](W) = min(2, r), the bound holds. Each fibre of M|_X has dimension ≤ n − r, so
  dim M(X) ≥ r − 2.
* Otherwise r ≥ 2 and dim [M](W) = 1, and the bound needs dim M(X) ≥ r − 1. It fails exactly when
  every fibre has dimension n − r, that is, X = M⁻¹(M(X)), or X + ker M = X. ∎

So rotundity is a real hypothesis for surfaces: cylinders X = X′ + R are excluded when W is
fibred by curves in cosets of exp(R).

## 2. Theorem PS₀: what the existing charts give

> **Theorem PS₀.** Let X = {Φ₁ = x₁, Φ₂ = x₂} and W be as in §1. Then X × W has infinitely many
> exponential points in each of the following cases.
> * **(i) Real-part regime, maximal contact.** C ∩ ℝⁿ = {0}, and some contact of C with Trop(W)
>   is isolated, lies in the relative interior of a maximal cone σ, and W has a regular end
>   there. This is Theorem E_m (`END_ROUCHE_GENERAL.md`). The sign condition is free here,
>   because C = −C (`FIBRE_FAN.md` §5).
> * **(ii) Real-part regime, contact on a ray.** An isolated contact on a ray ρ satisfies
>   condition (b) of `FACE_KRONECKER.md`. Its boundary data on the curve Γ_ρ = W̄ ∩ O_ρ
>   satisfy (E), and also (F) or w* ∉ B. This is Corollary FG.
> * **(iii) Imaginary regime, smooth real point.** C has a real point ξ₀ ≠ 0 at which it is
>   smooth (rank L(ξ₀) = 2, with L(ξ₀) the matrix of rows ∇F_i(ξ₀)). L(ξ₀) satisfies (E) on W,
>   and also (F) or w* ∉ B. This is Corollary GG; for products the limit fibre is W.
>
> Contacts as in (i) or (ii) always exist in the real-part regime (Theorem W, k = n − 2). For
> almost every linear position of X, (i) holds when W is schön (Theorem G).
> Zariski density holds at (i) (Theorem Z_m) and at the charts of (ii) and (iii) under the
> conditions of Theorems ZI and ZR.

*Proof.* By citation, as indicated. ∎

**What PS₀ leaves for surfaces.**
* **(S1) Real-part regime, degenerate contact beyond FG.**
  * non-isolated contacts;
  * non-regular ends;
  * ray contacts where (E) fails on Γ_ρ, or where w* ∈ B.
* **(S2) Imaginary regime.** No smooth real point satisfies (E) together with (F) or w* ∉ B.
  This includes:
  * (S2a) rational coincidences with w* ∈ B, in particular omitted values (§3–§4 below);
  * (S2b) (E) failing at every smooth real point;
  * (S2c) all real points of C singular, which needs surface versions of E⁺, K_S and LS_S.

**A remark on n = 3.** Here C is a finite union of lines.
* At a real smooth point, the row space of L(ξ₀) is the complexification of ξ₀^⊥, so it is real.
* So s := dim(row space ∩ ℚ³) = 3 − dim_ℚ span(ξ₀₁, ξ₀₂, ξ₀₃): (F) holds iff the coordinates of
  ξ₀ are ℚ-independent.
* Every rank-one coincidence (s = 1) at a real point is therefore of real type, case (γ) below.

## 3. Omitted coincidence values

Let ξ₀ be a smooth real point of C with (E) for L := L(ξ₀) on W. Suppose the row space of L meets
ℚⁿ in a line ℚq, with q ∈ ℤⁿ primitive (s = 1).
* Normalise each equation as E_i := (Φ_i − x_i)/(2πiK)^{d_i−1}. With y = 2πiKξ₀ + Z:
  E_i = L_i·Z + c_i + (2πiK)^{−1}N_i(Z) + O(|Z|³/K²), where:
  * c_i := Φ_{i,d_i−1}(ξ₀);
  * N_i(Z) = ½Zᵀ∇²F_i(ξ₀)Z + ∇Φ_{i,d_i−1}(ξ₀)·Z + Φ_{i,d_i−2}(ξ₀) (minus x_i if d_i = 2).
* Row-reduce with A ∈ GL₂(ℂ): AE has rows
  q·Z + c_M + (2πiK)^{−1}N₁′(Z) + … and L₂′·Z + c″ + (2πiK)^{−1}N₂′(Z) + ….
  * L₂′ is defined modulo ℂq, and q·ξ₀ = L₂′·ξ₀ = 0 by Euler.
  * The coincidence value is w* := e^{−c_M}, and χ := s^q is the character.
* G := the closure of L₂′·(q^⊥ ∩ ℤⁿ) in ℂ. G is not discrete of rank one: that would put a second
  rational vector in the row space.

> **Lemma B.** χ|_W is dominant onto ℂ^×, so it omits at most finitely many values. Suppose w*
> is omitted. Then in every normal complete compactification W̄, there is a boundary curve D on
> which χ ≡ w*.
> * D lies over a ray ρ with q·v_ρ = 0.
> * Near a generic point of D, with u a transversal coordinate (D = {u = 0}) and γ a coordinate
>   along D, s = u^{v_ρ}h(u, γ) and χ = w*(1 + κ(γ)u^k + O(u^{k+1})), with k ≥ 1 and κ ≢ 0.

*Proof.*
* Dominance is Proposition BR(a). A dominant morphism from a surface to ℂ^× has cofinite image.
* χ − w* is a non-constant rational function on the complete normal surface W̄, so its zero
  divisor is a non-empty curve. Since w* is omitted on W, that curve lies in the boundary, so it
  is a union of boundary curves on which χ ≡ w*.
* Along such a D, χ has order q·v_ρ, and that order is 0 because χ|_D = w* ∈ ℂ^×.
* A normal surface is smooth at a generic point of a curve. A possible ramification along D
  replaces v_ρ by a multiple. ∎

So, near ξ₀, an omitted coincidence pushes the exponential points to a boundary curve. This
parallels Theorem LS, where the omitted value is a boundary value at a puncture.

## 4. Theorem LS₂: the log-scale chart at a boundary curve

**Notation.** Let D be as in Lemma B, and h_D(γ) := L₂′·log h(0, γ) on the universal cover D̃ of
D.
* Fix j₀ ∈ ℤ such that 2πi q·p + log w* = −c_M whenever q·p = −j₀. This is the *coincidence
  branch*.
* On it, with Z = 2πiδ + v_ρL + log h(u, γ) and δ := p − Kξ₀:
  * q·Z + c_M = log(1 + κ(γ)u^k + …), because q·v_ρ = 0;
  * L₂′·Z = 2πiL₂′·δ + (L₂′·v_ρ)L + h_D(γ) + O(u).

> **Theorem LS₂.** Assume the setting of §3 with w* omitted, h_D non-constant, and the
> non-degeneracy (ν) below.
> * **(α)** Suppose L₂′·v_ρ = 0, and the Kronecker condition holds on D: there are γ₀ ∈ D̃ and
>   g in the closure of L₂′·{p ∈ ℤⁿ : q·p = −j₀}, a coset of G, with h_D(γ₀) + c″ + 2πig = 0. Then X × W has infinitely many exponential points with
>   e^y → D. They have bounded sheet offset δ and log|u| = −(1/k)log K + O(log log K).
> * **(β)** Suppose L₂′·v_ρ ≠ 0 and G is cocompact (G spans ℂ over ℝ). Suppose also that, if G is
>   discrete, h_D is injective on an open subset of D̃ whose image contains a disc of radius
>   larger than the covering radius of G. Then the same conclusion holds, with sheet offsets
>   |δ| ≍ log K.
>
> **(ν)** On the chart family, the next-order term N₁′(Z) is not identically zero.
> * In (α), as a function of (γ, L) along Z = 2πiδ + v_ρL + log h(0, γ).
> * In (β), along the drifting family Z = 2πiδ_K + v_ρL + log h(0, γ) (step 3 below).
> * It is a generic condition. If it fails, the cancellation argument of Theorem LS⁺ should move
>   the balance to the next level; that is not carried out here.

*Proof.*
1. **The equations on the coincidence branch.** With q·p = −j₀, row 1 of AE reads
   κ(γ)u^k(1 + O(u)) + (2πiK)^{−1}N₁′(Z) + O(|Z|³/K²) = 0.
   This is the log-scale balance of Theorem LS: |u|^k ≍ |N₁′(Z)|/K, so L = log u =
   −(1/k)log K + O(log log K) as long as |Z| = O(log K) and (ν) holds. Row 2 reads
   2πiL₂′·δ + (L₂′·v_ρ)L + h_D(γ) + c″ + O(u) + O(|Z|²/K) = 0.
2. **Case (α).** Row 2 does not involve L at leading order.
   * It is the Kronecker problem of Theorem K on the curve D, with h_D in place of h and G in
     place of H. Its hypothesis is the Kronecker condition.
   * Step 2 of Theorem K chooses p with q·p = −j₀, |p − Kξ₀| bounded, and 2πiL₂′·p + h_D(γ₀) + c″
     arbitrarily small. Here L₂′·p = L₂′·δ.
   * Rouché in γ (h_D non-constant) solves row 2 near γ₀. Rouché in u (step 6 of Theorem LS)
     solves row 1. Since row 2 does not depend on u at leading order, the two Rouché steps
     combine into a two-variable Rouché argument for the map (u, γ) ↦ (row 1, row 2).
3. **Case (β): drifting sheets.** Let L*_K be the predicted value of L from row 1.
   * By cocompactness there are lattice vectors δ_K, with q·(Kξ₀ + δ_K) = −j₀ and
     |δ_K| = O(log K), such that 2πiL₂′·δ_K = −(L₂′·v_ρ)L*_K − h_D(γ₀) − c″ + r_K.
     * Here |r_K| is at most the covering radius of G. If G is dense, |r_K| is arbitrarily small.
     * |δ_K| = O(log K) because two ℝ-independent elements of G give a lattice in ℂ, and a
       bounded set of further elements is ε-dense in a fundamental domain.
   * Row 2 then reads h_D(γ) − h_D(γ₀) + (L₂′·v_ρ)(L − L*_K) − r_K + o(1) = 0.
   * By the disc hypothesis, or by the smallness of r_K when G is dense, this has a solution
     γ = γ(L) near some γ₁ with h_D(γ₁) = h_D(γ₀) + r_K. It depends holomorphically on L, for
     |L − L*_K| small.
   * Substituting into row 1 leaves one equation in u. Z = O(log K), so N₁′(Z) is a quadratic
     polynomial in quantities of size O(log K), non-zero by (ν).
   * Step 6 of Theorem LS applies. On its circles L varies by O(ϱ), so γ(L) and N₁′ vary
     slowly.
   * L*_K depends on δ_K only through log N₁′, which changes by O(1/log K) when δ_K moves by
     O(1). So the choice of δ_K is consistent up to an error absorbed by γ.
4. **Conclusion.** The zero (u_K, γ_K) gives the exponential point
   y_K = 2πi(Kξ₀ + δ_K) + v_ρ log u_K + log h(u_K, γ_K), with e^{y_K} → D. ∎

**Case (γ): the corner obstruction.** Suppose G ⊆ ℝa is contained in a real line and
L₂′·v_ρ ≠ 0. This happens for example when C is defined over ℝ and L is real, and for every
s = 1 coincidence when n = 3.
* Then L₂′|_{q^⊥} = a·r with r real, and L₂′·v_ρ = a(r·v_ρ).
* Dividing row 2 by a and taking real parts gives
  (r·v_ρ)·log|u| + Re((h_D(γ) + c″)/a) = o(1),
  because 2πi r·δ is purely imaginary.
* So over compact parts of D the chart has no solutions. The logarithmic term can be balanced
  only by letting γ run into a corner of D, where h_D ≈ (L₂′·v_{ρ′})log(γ − γ_c).
* At the corner σ = cone(v_ρ, v_{ρ′}) this needs the **sign condition** (r·v_ρ)(r·v_{ρ′}) < 0,
  so that log|u| and log|γ − γ_c| can both tend to −∞ in a fixed ratio.
* If it holds at some corner of some such D, a corner chart in (u, γ − γ_c) is the natural
  candidate. It is not carried out here.
* If it fails at every corner, the chart gives nothing, and other charts must take over: other
  ξ₀, or other components of C.
* This is the 2-dimensional form of the orthant condition in Theorem E_m (REVIEW.md #A4), now in
  the imaginary regime. It is the main new obstruction for surfaces.

## 5. Numerical check (`num/ls2_check.py`, output `num/ls2_check.out`)

* **Setting.** n = 4, and X = {Φ₁ = x₁, Φ₂ = x₂} with top forms F₁ = μy₁y₂ + Q₁(y₁, y₃, y₄) and
  F₂ = y₂(l₁y₁ + l₃y₃ + l₄y₄) + Q₂(y₁, y₃, y₄).
  * So ξ₀ = e₂ is a smooth real point of C, with rows μe₁ and (l₁, 0, l₃, l₄).
  * The row space contains q = e₁ and no other rational direction, since l₃/l₄ ∉ ℚ.
  * After reduction, L₂′ = (0, 0, l₃, l₄), and G = ℤl₃ + ℤl₄ is a lattice, since l₃/l₄ ∉ ℝ.
* **The surface.** W = {(w*(1 + κu^k), g, u(1 + ag + bu), (c + g)³(1 + eu))}.
  * s₁ = χ omits w* on W and equals it on D = {u = 0}, which lies over v_ρ = e₃.
  * So L₂′·v_ρ = l₃ ≠ 0, which is case (β).
  * Theorem GK and Proposition BR give nothing at ξ₀.
* **The computation.** For K = 10³, …, 10³⁰ and k = 1, 2:
  * the sheet p = (0, K, p₃, p₄) is chosen by the nearest lattice point to the drift target;
  * the exact 2 × 2 system is solved in (log u, log(c + g)) by Newton's method.
* **Results.**
  * The sheet grows like log K: |(p₃, p₄)|/log K stays near 0.16 for k = 1 and near 0.08 for
    k = 2, as the drift (1/k)·log K predicts.
  * The boundary point g stays in a bounded region.
  * log|u|/log K → −1/k, slowly: −0.91 and −0.46 at K = 10³⁰.
  * |u/u_pred − 1| decays like a power of K: down to 3·10⁻²⁵ for k = 1 and 7·10⁻¹⁶ for k = 2 at
    K = 10³⁰.
  * Residuals are ≤ 10⁻⁴⁴ relative to K.

## 6. What is left for surfaces

* **(S1)** The degenerate real-part contacts listed in §2.
* **(S2a)** Rational coincidences that remain open:
  * case (γ) of LS₂, the corner sign condition;
  * s = 2, where χ maps to (ℂ^×)² and the omitted set can be a curve;
  * w* ∈ B ∖ (omitted values), where the fibre problem degenerates;
  * failure of (ν), where the cancellation argument of Theorem LS⁺ should apply.
* **(S2b), (S2c)** (E) failing at every smooth real point, and real points that are all
  singular: surface versions of the singular charts of `PRODUCTS_CURVE.md`.
* **A global argument.** For curves, Lemma D showed that some chart always works. For surfaces
  the sign conditions, (γ) and the orthant condition of E_m, need a topological input of the
  kind Theorem W gives in the real-part regime. That input is open in the imaginary regime.
* **Density.** Open for LS₂ points, as for LS points (aligned resonance).
