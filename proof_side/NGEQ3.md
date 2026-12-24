# WACP for N ≥ 3: what the speed method gives, and where it breaks

**Status, stated plainly.** For N ≥ 3 I have **no proof**, not even a complete proof sketch.
This note records:

* which parts of the N = 2 argument (`N2_WACP.md`, `LOCKING.md`, `BADPOINT.md`) carry over to
  any N, some of them machine-checked;
* the two places where the N = 2 argument genuinely breaks;
* an inductive architecture that I think is the right way to attack general N, with its
  conjectural steps marked as such.

My confidence in the N ≥ 3 program is much lower than in the N = 2 sketch.

---

## 1. Setting for general N

* f ∈ E_{n+N}^N, with a D̃-generic segment λ. The path γ = (γ₁, …, γ_N) satisfies
  f(λ, γ, e^γ) = 0 with J ≠ 0, on [0, r).
* Λ = ℤγ₁ + … + ℤγ_N, H = F̃(γ, e^γ), and trdeg_F̃ H ≤ N.
* At each t* ≈ r the valuation on H has rank ρ ≥ 1 (if ‖γ‖ → ∞) and residue transcendence
  degree τ, with **ρ + τ ≤ N** (Abhyankar).
* The surface X_t ⊂ ℂ^{2N} is N-dimensional. Along the path it satisfies the N exact relations
  G_j = W_j − log E_j ∈ 2πiℤ.

## 2. What carries over unchanged

| Ingredient | Status for general N |
|---|---|
| Speed criterion (linear speed ⇒ no escape) | dimension-free; **Lean** `Speed.lean` |
| Confinement at *isolated* bad points | dimension-free when the bad set is discrete in the escaping coordinate; **Lean** `Confinement.lean` |
| No escape for N = 1 by bounded speed (`LOCKING.md` §2) | used as the base case |
| "Only rational cancellation" in a leading coefficient | generalises via **Ostrowski–Rosenlicht** (§4); the one-variable case is **Lean** `LogTranscendence.lean` |
| Lemma G (uniform toroidal asymptotics at infinity) | the statement generalises; its proof needs embedded or toroidal resolution of an N-dimensional boundary (Hironaka / KKMS). Unwritten even for N = 2 |

## 3. The two places where the N = 2 argument breaks

**(i) Counting no longer excludes oscillation (Step 1 of `N2_WACP.md`).** For N = 2, a
combination ψ with uncountably many cluster values gave a generic residue pair (c, e^c),
worth td 2, plus rank ≥ 1, total 3 > 2. For N ≥ 3 the total 3 ≤ N is allowed. So a bounded,
wildly oscillating combination of the coordinates is no longer excluded by valuation counting.

*The speed method does not mind this.* In N = 2 a bounded oscillating y on a wall gives
𝔡F ≈ l·x·h·g'(h) with g = a₀ − log b, hence **bounded** speed whenever g' ≢ 0. Bounded
coordinates enter as residue variables, not as obstacles.

What the speed method cannot handle by itself is **special convergence**. If g' ≡ 0, then by
Ostrowski–Rosenlicht a₀ and b are constant, y converges, and the leading exponential relation
becomes *exactly* degenerate at t = r. Escape at a polynomial rate is then consistent with the
equations. Excluding it needs arithmetic input: weak Schanuel for the limit (Step 3 of
`N2_WACP.md`). For N ≥ 3, the ε-trick (T7) used there fails: H is no longer algebraic over
F̃(ε, e^ε).

**(ii) Confinement fails along positive-dimensional bad strata.**
* For N = 2, the residue space on a wall is a curve and the bad set is finitely many points.
  Pinning the residue h ≈ b pins x, up to O(δ).
* For N ≥ 3 the residue space on a rank-1 wall has dimension τ ≥ 2. The locus where the leading
  Jacobian degenerates is a subvariety Z, typically of positive dimension. The path can slide
  along Z, winding and gaining |x|, with no speed bound and no confinement.
* So the Lean confinement theorem does not apply. Its hypothesis needs a *discrete* bad set
  in the x-plane.

## 4. What Ostrowski–Rosenlicht says about the bad strata

**Theorem (Ostrowski 1946, Rosenlicht 1976).** Let K be a function field over ℂ, with
f₁, …, f_m ∈ K^×, g ∈ K, and c₁, …, c_m ∈ ℂ linearly independent over ℚ. If
Σ c_j df_j/f_j = dg, then every f_j is constant (and so is g).

*Consequence (Stratum Lemma, rigorous given the setup).* Suppose the leading residue
Jacobian degenerates identically along an irreducible stratum Z of the residue space, with
residues h = (h₁, …, h_τ) ∈ Z. Then some combination Σ μ_j G_j has leading part constant on Z.
That is, Σ_k ν_k log h_k ≡ (algebraic function on Z) + const. Write ν in a ℚ-basis. The theorem
then forces **h^{q} ≡ const on Z for some q ∈ ℚ^τ ∖ 0**. So Z lies in a coset of a proper
subtorus.

Since each residue is a monomial h_k = W^{K_k}E^{L_k}, the relation h^q = c says that a
specific Λ-element ψ = (Σ q_k L_k)·W has its monomial ψ-residue W^{K}e^{ψ} pinned to c along Z.

For N = 2 this is exactly "the only cancellation is rational", and the one-variable case is
`CexpQM.eq_zero_of_algebraic_affine_log`.

## 5. A proposed inductive architecture (conjectural)

Work with the class 𝒮(N, m): systems with N unrestricted exponentials and m *restricted*
analytic relations. The latter are convergent power-series relations near points, with
coefficients in E₀. The base case is 𝒮(0, m): no exponentials, so the system is algebraic or
analytic and escape at a generic point is impossible by the N = 1-style speed argument.

Induction on N. Given an escaping path in 𝒮(N, m):

* **(A) Special convergence.** Suppose some nonzero ψ ∈ Λ converges to a special value. Weak
  Schanuel (Kirby, from Ax) gives c = q·λ(r) + d.
  * If ψ ≡ q·λ + d along the path, eliminate ψ: this is 𝒮(N−1, m).
  * Otherwise set ε = ψ − q·λ − d → 0. Near ε = 0, the relation e^ε = Σ εⁿ/n! is restricted
    analytic, so ψ moves from the exponential to the restricted part: 𝒮(N−1, m+1).
  * *This replaces the ε-trick.* It needs WACP for mixed systems. That seems natural: it is
    the analogue of Wilkie's use of the polynomially bounded o-minimal valuation inequality
    for diagonal systems.
* **(B) No special convergence.** Run the speed method:
  1. Lemma G_N: toroidal asymptotics at infinity of the N-dimensional X_t, uniform in t
     (genericity).
  2. On every stratum where the leading residue Jacobian is non-degenerate, the log-speed of
     the escaping coordinate is bounded. This is the same leading-term computation as
     `BADPOINT.md` §3, with 𝔡F replaced by a Jacobian determinant.
  3. **Degenerate strata Z** (§4): a Λ-element ψ has its residue pinned along Z. Near Z, ψ is
     *frozen* up to O(δ) plus slow logarithmic drift, so e^ψ is approximately algebraic in the
     other coordinates. The induced dynamics along Z should then be an 𝒮(N−1, m+1)-type
     system, to which the induction hypothesis applies. Transversally to Z, confinement holds
     as in the Lean theorem.

**The open core**, in decreasing order of difficulty:
1. *Stratified confinement* (B3). Make precise that the dynamics induced on a degenerate
   stratum is again of the inductive type, and robust under the O(δ) and log-drift of the
   frozen ψ.
2. *Mixed systems* (A). WACP must be formulated and proved for 𝒮(N, m), and the
   valuation-theoretic or speed arguments must tolerate restricted-analytic relations.
3. *Lemma G_N.* Write out the resolution and its uniformity in t.

Even N = 2 is not complete until Lemma G and Steps 1–3 are checked (`BADPOINT.md` §7). So the
honest summary for N ≥ 3 is: **the tools generalise, the architecture is plausible, and the
key new step (stratified confinement) is open.**

## 6. A small consistency check

Take N = 3 with the system decoupled as (N = 1) ⊕ (N = 2): f₁ involves only w₁, and f₂, f₃
involve only w₂, w₃. The architecture reduces to the known pieces:
* residues split as a product;
* degenerate strata are products of N = 1 and N = 2 bad sets;
* the frozen-ψ mechanism is just the trivial observation that the w₁-subsystem has bounded
  speed (`LOCKING.md` §2).

Coupled examples are where stratified confinement is actually needed.

## 7. Refinements (later round): the right induction hypothesis, a gluing obstruction, and a rigorous frozen-value lemma

### 7.1 The induction hypothesis must be quantitative ("potential form")

Plain "no escape" is too weak to glue. The N = 2 proof actually gives more. The Lean proof of
`bounded_of_linear_speed_off_separated` constructs a **potential** V = confG with two properties:
* |V − log‖x‖| ≤ 1;
* along every solution path, the right derivative of V(x(t)) is bounded by a constant K.

`Assembly.lean` inherits this. So the natural induction hypothesis is:

> **QWACP(N, m).** For every system in 𝒮(N, m) and every generic segment, there are R, C₀, K and
> a function V on {‖W‖ ≥ R} such that:
> * |V − log‖W‖| ≤ C₀;
> * every solution path in {‖W‖ ≥ R} satisfies |d⁺/dt V(W(t))| ≤ K.

QWACP implies WACP, because V is bounded on a bounded time interval.

### 7.2 Why naive gluing fails, quantitatively

Near a degenerate stratum Z one would like to use a potential V_Z for the reduced system, and
log‖W‖ elsewhere. Glue them with a cut-off φ: V = φ·V_Z + (1 − φ)·log‖W‖. The extra term in the
derivative is

  (V_Z − log‖W‖)·φ′·(transversal speed).

* In N = 2 this is harmless. The cut-off is taken in the **x-plane**, around discs of radius ε.
  There the mismatch is O(ε/|x|), φ′ = O(1/ε) and the speed is O(|x|), so the product is O(1).
  This is exactly the estimate in `confG_hasFDerivAt`.
* For N ≥ 3, Z is positive-dimensional and goes off to infinity. If V_Z is only known to
  satisfy |V_Z − log‖W‖| ≤ C₀, the mismatch is O(1). A cut-off in residue coordinates has
  transversal speed |h′/h| ~ |ℓ·W′| ~ ‖W‖, because residues are units W^k e^{ℓ·W}. A cut-off in
  W-coordinates has width O(1) and speed O(‖W‖). Either way the product is **O(‖W‖)**, which is
  unbounded.

**Consequence.** The induction hypothesis needs a **tight** potential: V_Z = log‖W‖ + O(1/‖W‖) on
the transition region around Z. The N = 2 potential is tight away from the ε-balls, by
`confG_eq_log`. So tightness is plausible, but it must be carried through the induction as part
of the hypothesis. This is the precise form of the open core (B3).

### 7.3 Frozen-value Lemma (rigorous, given weak Schanuel)

On a degenerate stratum Z = {h^q = c} (§4), the pinned Λ-element ψ satisfies

  ψ = c(t) − k·log W + (small),

where c(t) is a continuous branch of log a(P(t)) for an algebraic function a ∈ E₀(P)^alg that does
not vanish near P(r). Whether the reduced system is again generic depends only on c.

> **Lemma.** Exactly one of the following holds:
> 1. td(c(r) / F̃_r) = 1. Then (P(r), c(r)) is generic over E₀ of transcendence degree 2n + 1, and
>    the base field F̃_{t*}(c(t*))^alg is trivially valued for t* ≈ r.
> 2. There are q′ ∈ ℚⁿ and d with d, e^d ∈ E₀ such that **c(t) = q′·λ(t) + d for all t near r**.

*Proof.*
* Suppose c(r) is algebraic over F̃_r. Since e^{c(r)} = a(P(r)) ∈ F̃_r, the weak-Schanuel argument
  of Step 3 of `N2_WACP.md` gives c(r) = q′·λ(r) + d.
* Put b(P) := a(P)·e^{−d}·∏ Z_i^{−q′_i}. This is algebraic over E₀(P), and b(P(r)) = 1. The
  condition "b = 1 on this branch" is Zariski-closed and defined over E₀, and P(r) is generic. So
  b ≡ 1 on the branch.
* Hence c(t) − q′·λ(t) − d ∈ 2πiℤ for all t. By continuity it is constant, and the constant can be
  absorbed into d.
* In case 1, an element g(P(t*), c(t*)) of the base field is infinitesimal iff g(P(r), c(r)) = 0.
  That happens iff g ≡ 0, by genericity of (P(r), c(r)). So the base field is trivially valued.
  ∎

So genericity is **never lost** when a value freezes:
* either the frozen value is a new generic parameter (case 1), and the reduced system is generic
  over the enlarged base;
* or it is exactly special (case 2). Then ψ − q′·λ − d is small and exp of it is restricted, which
  is precisely route (A) of §5, landing in 𝒮(N − 1, m + 1).

This removes the worry in §3(i) that special values could appear "by accident" on degenerate
strata.

### 7.4 Updated open core

1. **Tight QWACP for 𝒮(N, m)** (§7.1–7.2). The N = 2 potential is tight, but nobody has shown
   that tightness survives the reduction.
2. **Transversal dynamics near Z.** Near Z, the Jacobian is degenerate in the direction normal
   to Z at leading order. One needs that the next-order terms give linear speed in the normal
   direction, outside a set that is discrete in the normal slice. This is the N = 2 Bad-point
   analysis transplanted to the normal slice, plausible but unchecked.
3. **Mixed systems** with restricted-analytic relations. In particular, the Lemma-G and
   Speed-Lemma analysis must allow restricted unknowns ε → 0 with e^ε analytic.

My assessment is unchanged: **no proof for N ≥ 3**. The architecture is now sharper. Genericity
is preserved under freezing (7.3, rigorous). The gluing problem has been reduced to one
explicit quantitative requirement (7.2).

### 7.5 Update: the gluing obstruction is removable

`PINNING.md` §6 removes the obstruction of §7.2: centre the local potential on the moving
**cluster centre** of nearly colliding solutions. The tight-gluing estimate is machine-checked in
`CexpQM/MovingCenter.lean`. The open core is now the **Cluster Speed Hypothesis**: linear speed of
cluster centres. Together with the arithmetic inputs, that is what stands between the current
material and WACP for N ≥ 3.
