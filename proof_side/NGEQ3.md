# WACP for N ≥ 3: what the speed method gives, and where it breaks

**Status, stated plainly.** WACP_N is false for every N ≥ 6 (Theorem NW of `WACP_FAILS.md` [P]), and
the speed estimates on which the N = 2 proof rests are false for every N ≥ 3 (Theorem SP there [P]).
For N = 3, 4, 5 WACP_N is open. This note records:

* which parts of the N = 2 argument (`N2_WACP.md`, `LOCKING.md`, `BADPOINT.md`) carry over to
  any N, some of them machine-checked;
* the places where the N = 2 argument breaks;
* why an induction on N cannot repair it;
* two statements for general N that stand on their own: the Stratum Lemma (§4) and the
  Frozen-value Lemma (§7.3).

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
| Lemma G (uniform toroidal asymptotics at infinity) | the monomial charts exist for every N: Lemma GN of `WACP_FAILS.md` §6 [P]. They give no speed bound for N ≥ 3 |

## 3. Where the N = 2 argument breaks

**(i) Counting no longer excludes oscillation (Step 1 of `N2_WACP.md`).** For N = 2, a
combination ψ with uncountably many cluster values gave a generic residue pair (c, e^c),
worth td 2, plus rank ≥ 1, total 3 > 2. For N ≥ 3 the total 3 ≤ N is allowed. So a bounded,
wildly oscillating combination of the coordinates is no longer excluded by valuation counting.

This does happen for N ≥ 6: in the example of Theorem NW each u_j returns infinitely often to
arbitrarily small and to arbitrarily large values as t → r.

For the speed method a bounded oscillating y on a wall is a residue variable: for N = 2 it gives
𝔡F ≈ l·x·h·g'(h) with g = a₀ − log b, hence bounded speed whenever g' ≢ 0. What the method cannot
handle by itself is **special convergence**. If g' ≡ 0, then by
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

**(iii) Small divisors.** For N ≥ 3 two coordinates pinned at lattice points 2πi p + α, 2πi q + α
can nearly satisfy an algebraic relation over F̃ at some t, with no lower bound on the error. The
third coordinate then has unbounded logarithmic speed, although no other solution is near
(Theorem SP).
For N = 2 there is only one such coordinate, and no small divisor.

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

## 5. Why an induction on N cannot work

A natural plan is an induction over the class 𝒮(N, m) of systems with N unrestricted exponentials
and m restricted-analytic relations: a specially convergent or frozen combination ψ of the
coordinates is moved to the restricted part, which leads to 𝒮(N − 1, m + 1), and the remaining
strata are treated by bounded speed. This plan cannot work for every N.
* *Its conclusion* is false for N ≥ 6 (Theorem NW).
* *Its quantitative induction hypothesis* (§7.1) is false for N ≥ 3 and m = 0 (Theorem SP).
* *The step that fails* is the bounded speed on non-degenerate strata. Near a zero of a coordinate
  function such as P = w₂ − z w₃ at infinity, monomial charts exist (Lemma GN), but the speed is
  unbounded.

## 6. What is left

* N = 3, 4, 5: Question NE of `WACP_FAILS.md`.
* A weaker hypothesis that still implies quasiminimality: Proposition RW and Question WG there.

## 7. Potentials, gluing, and a frozen-value lemma

### 7.1 The potential form of no escape

The N = 2 proof gives more than no escape. The Lean proof of
`bounded_of_linear_speed_off_separated` constructs a **potential** V = confG with two properties:
* |V − log‖x‖| ≤ 1;
* along every solution path, the right derivative of V(x(t)) is bounded by a constant K.

For general N this reads as follows.

> **QWACP(N, m).** For every system in 𝒮(N, m) and every generic segment, there are R, C₀, K and
> a function V on {‖W‖ ≥ R} such that:
> * |V − log‖W‖| ≤ C₀;
> * every solution path in {‖W‖ ≥ R} satisfies |d⁺/dt V(W(t))| ≤ K.

QWACP implies WACP, because V is bounded on a bounded time interval. **QWACP(N, 0) is false for
every N ≥ 3**: in Theorem SP, log‖W‖ grows by p/2 in time 1/p², for arbitrarily large p. So for
N ≥ 3 there is no general proof of no escape by a potential close to log‖W‖.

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

**Consequence.** Gluing needs a **tight** potential: V_Z = log‖W‖ + O(1/‖W‖) on the transition
region around Z. The N = 2 potential is tight away from the ε-balls, by `confG_eq_log`. A potential
centred on a moving cluster centre is tight as well (`PINNING.md` §6), but it bounds the speed only
if the centre has linear speed, which is false for N ≥ 3.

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
* or it is exactly special (case 2). Then ψ − q′·λ − d is small and exp of it is restricted.

This removes the worry in §3(i) that special values could appear "by accident" on degenerate
strata. It does not prevent escape: the example of Theorem NW is generic at every time.
