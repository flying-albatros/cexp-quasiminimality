# The Bad-point Lemma: a proposed proof (and what it would give)

**Status, stated plainly.** I have an argument that proves the Bad-point Lemma of `LOCKING.md`.
In fact it proves something stronger, the **Residual No-Escape Theorem** below. If it is
correct, then together with Steps 1–3 of `N2_WACP.md` it gives **WACP for N = 2**.

I am *not* claiming that WACP(N = 2) is proved. The argument has three kinds of unverified
input:
1. a uniform-asymptotics lemma (Lemma G). I state it precisely but only sketch its proof, via
   toroidal resolution at infinity;
2. Steps 1–3 of `N2_WACP.md`, which are my own unrefereed valuation arguments;
3. a case analysis of leading terms that I have done once, by hand.

The one genuinely new algebraic ingredient is that the logarithm is transcendental. That part
is machine-checked: `CexpQM/LogTranscendence.lean`.

Unlike the Locking Lemma, the argument does **not** use property 2 or the locked structure. It
uses only property 1.

---

## 0. Setting

From `N2_WACP.md`, Steps 1–3 (**property 1**): every nonzero ψ ∈ Λ = ℤγ₁ + ℤγ₂ tends to ∞.

* Fix any basis (x, y) of Λ, and write E₁ = e^x, E₂ = e^y.
* Put L(t) = log|x(t)|. Then L → ∞.
* **Goal: L is bounded on [t₀, r).** That is a contradiction.

If (x, E₁) satisfies an algebraic relation over F̃_t along the path, then the N = 1 speed proof
of `LOCKING.md` §2 applies to x alone, and x stays bounded. So assume the projection of the
surface X_t = {f = 0} ⊂ ℂ⁴ to the (x, E₁)-plane is dominant on the path's component. Then
(y, E₂) is algebraic over (x, E₁).

## 1. The exact speed equation

On a branch of the fibre, y = A_t(x, E₁) and E₂ = B_t(x, E₁). The relation e^y = E₂ holds
exactly along the path, so
F(t, x) := A_t(x, e^x) − log B_t(x, e^x) is locally constant (it lies in 2πiℤ).

Let 𝔡 := x·d/dx be the derivative along E₁ = e^x. Then

    x'/x = −F_t / 𝔡F,    and for a monomial m = x^α E₁^ν:  𝔡m = (α + νx)·m.        (★)

## 2. Lemma G: uniform toroidal asymptotics (sketch only)

For |x| large, the size of x^αE₁^ν is |x|^{α + νs}, where s := Re x / log|x| is the **slope**. Here
s ranges over [−∞, ∞].

> **Lemma G.** There are finitely many rational slopes, the **walls** W. On each wall there
> is a unit h_W = x^{k_W}E₁^{l_W} with l_W ≠ 0, and finitely many **excluded points**
> b ∈ ℂ*. On each wall, these are:
> * the places at infinity of the discriminant and polar curves of the fibre lying over W;
> * zeros of leading coefficients;
> * zeros of the leading coefficient of 𝔡F.
>
> These data are such that, for t near r and δ > 0, on the region 𝓡_δ (|x| large, h_W at
> distance ≥ δ from every excluded b) every branch is described uniformly in one of three ways:
> * **(sector)**: A and log B − (δ_B log x + ν_B x) are convergent generalised Puiseux series
>   Σ c_{α,ν}(t) x^α E₁^ν. One monomial dominates all the others by a factor ≥ |x|^η.
> * **(transition)**: the same, but near a wall, with domination factor ≥ ρ^{−1/e} for a small
>   fixed ρ.
> * **(wall)**: A = Σ_α c_α(t, h_W) x^α, with c_α analytic in h_W on the compact annulus
>   ρ ≤ |h_W| ≤ 1/ρ minus the δ-discs. log B has the same form.
>
> All coefficients are analytic in t, and the nonzero ones are bounded away from 0 near r.

*Sketch.*
* Every place at infinity of an algebraic curve in the (x, E₁)-plane has E₁ ~ a·x^q with q ∈ ℚ,
  a ≠ 0. So it lies on the wall of slope q, at the point b determined by a.
* After a toric modification at infinity adapted to these slopes, the fibre is a finite cover
  that is branched only along the toric boundary, away from the excluded points. Abhyankar's
  lemma then gives the series, and compactness of the boundary minus small discs gives
  uniformity.
* Uniformity in t comes from genericity (15): the specialisation E₀(z, Z)^alg → F̃_t is an
  isomorphism for every t ∈ [0, 1]. So Newton polygons do not degenerate, and nonzero
  coefficients stay nonzero at t = r.

Writing this out in full is the main remaining work.

**Update.** `LEMMA_G.md` now writes out the proof. It corrects two points: the wall coefficients live on a finite cover Σ_ρ of the annulus, and the switch in §3(c) leaves F unchanged up to the factor q (it only identifies the dominant monomial). §§4–5 below are machine-checked as `CexpQM/Assembly.lean`.

## 3. The Speed Lemma: |x'/x| ≤ C on 𝓡_δ

*Proof.* ~~By property 1, |y| → ∞, so the leading part of F is infinite and |F_t| ≤ C·|F_lead|.~~
*Revised in review, REVIEW.md #B2.* As stated, the struck-out sentence is false. Along the path
F is **constant** (in 2πiℤ), so its leading part cannot be infinite there. The correct statement
is in `LEMMA_G.md` §6. Split F = F₀ − δ_B log x − log b on each chart. Property 1, applied to
q(y − ν_B x), gives |F₀| → ∞ along the path, while F₀ = 2πin + δ_B log x + log b there. The
comparison below is with the dominant monomial m* of F₀, and |F_t| ≤ C|m*| holds in every
chart. On wall charts the coefficient b = b(h) depends on h, and only D log b enters 𝔡F (see
(b)).
It remains to show |𝔡F| ≥ c·|F_lead|. Write F = Σ c_{α,ν} x^αE₁^ν. By (★):

    𝔡F = Σ (α c_{α,ν} + ν c_{α−1,ν}) x^α E₁^ν.

**(a) Sector and transition regions.** Let m* = c* x^{α*}E₁^{ν*} be the dominant term of F.
* *If ν\* ≠ 0:* the point (α*+1, ν*) is not in supp F, because that monomial would dominate m*.
  So the coefficient of x^{α*+1}E₁^{ν*} in 𝔡F is ν*c* ≠ 0. This is the unique largest monomial
  of 𝔡F, so |𝔡F| ≈ |ν*c*|·|x|·|m*|.
* *If ν\* = 0:* the coefficient of m* in 𝔡F is α*c* ≠ 0 (α* > 0). Any larger monomial of 𝔡F is
  a shifted point (α+1, ν) with ν ≠ 0, which is not in supp F. Its coefficient is νc_{α,ν} ≠ 0.
  So the dominant term of 𝔡F has nonzero coefficient and size ≥ |m*|.
* Where two monomials of 𝔡F have equal size, there is a "virtual wall". On it the combined
  coefficient vanishes at finitely many values of the virtual unit h_V (with l_V ≠ 0).
  These values are added to the excluded points.

**(b) Wall regions.** This is Lemma L of `LOCKING.md`. Write β for the top exponent of A.
* If some c_α with α ∈ (β−1, β] depends on h, the leading coefficient of 𝔡F is a nonzero
  D c_α. Then |𝔡F| ≳ |x|^{α+1}, which gives bounded speed.
* Otherwise the x^β-coefficient is Q = βc_β + D c_{β−1}. Here c_{β−1} includes −log b when
  β = 1, and D := l·h·∂_h.
  * If Q ≡ 0 and β ≠ 1, then c_{β−1} = −(βc_β/l)·log h + const with c_{β−1} algebraic. That is
    impossible: this is `CexpQM.eq_zero_of_algebraic_affine_log`, applied with h = e^w.
  * If Q ≡ 0 and β = 1, the residue argument of `LOCKING.md` forces c₁ ∈ ℚ, which is case (c).
  * Otherwise the zeros of Q are excluded points.

**(c) The only cancellation.** log B contributes infinite terms only through δ_B·log x
(harmless: 𝔡 log x = 1) and ν_B·x. So the leading terms of F can cancel only if the leading part
of A is exactly ν_B·x with ν_B ∈ ℚ. In that case replace y by y' := q(y − ν_B x) ∈ Λ.
* By property 1, y' → ∞.
* log B' = q(log B − ν_B x) has no linear term, so F' cannot cancel again.

The speed x' is the same whichever exact relation is used.

In every case, |x'/x| = |F_t|/|𝔡F| ≤ C. ∎

*Remarks.*
* The N = 1 proof (`LOCKING.md` §2) is the one-variable case of (a).
* Near the corners h_W → 0 or ∞, (a) and (b) agree. This matches the residue computation
  Res ω = βc₁e/l ≠ 0 of `LOCKING.md`: corners are cylinder ends of the flat structure
  ω = Q dh/(lh), never cheap finite-distance points.

## 4. The Confinement Lemma: bad points cannot produce growth

Fix an excluded point b ∈ ℂ* on an actual or virtual wall, with unit h = x^k E₁^l, l ≠ 0.
A **stay** is a maximal time interval on which h ∈ D(b, 2δ), and which contains a visit to
D(b, δ).

* *Net change during a stay is small.* The disc D(b, 2δ) is simply connected and avoids 0, so
  lx + k·log x varies by O(δ) during a stay. Hence |Δx| ≤ Cδ, and **|ΔL_stay| ≤ Cδ/|x|**. This
  holds whatever the path does near b: folds, branch points, staircase windings.
* *Stays cost time.* Every stay except the first starts with a crossing of the annulus
  δ ≤ |h − b| ≤ 2δ. The annulus lies in 𝓡_δ, where the Speed Lemma gives |h'| ≤ C|x|. So the
  crossing takes time ≥ δ/(C|x|), with the same |x| as the stay up to a factor 1 + O(δ/|x|).
* Therefore Σ_stays |ΔL| ≤ C₁ + C₂·(r − t₀) < ∞.

## 5. Assembly

Different walls have different slopes, and the discs on one wall are disjoint. So for |x|
large, stays at different excluded points are disjoint in time. Hence [t₀, r) is a disjoint
union of the stays and the rest.
* On the rest, the path is in 𝓡_δ and |dL/dt| ≤ |x'/x| ≤ C.
* Summing over the stays gives a finite total, by §4.

So L(t) − L(t₀) ≤ C(r − t₀) + C₁ + C₂(r − t₀) stays bounded. This contradicts L → ∞. ∎

> **Residual No-Escape Theorem (proposed).** Under property 1, the path does not escape.
> Hence (with `N2_WACP.md`, Steps 1–3) WACP(N = 2) holds. The Locking Lemma and the
> Bad-point Lemma become unnecessary; both are corollaries.

## 6. Checks against examples

* **Non-generic escape.** The system w₂ = z₁w₁, e^{w₂} = e^{w₁} + w₁ escapes when λ₁(r) = 1.
  Here F = (λ₁(t) − 1)x − x/E₁ + …, so the leading coefficient λ₁(t) − 1 vanishes at t = r. That
  is exactly the degeneration that genericity rules out in Lemma G, and the argument correctly
  fails there: x'/x ≈ −λ₁'/(λ₁ − 1) → ∞.
* **The staircase** of `N2_WACP.md`. It consists of b-windings near zeros of the leading
  coefficient b(h) of E₂. Those are excluded points, and the Confinement Lemma shows that they
  carry no net growth of |x|.
* **N = 1.** This reduces to the bounded-speed proof.

## 7. What is verified, and where the risk is

* **Machine-checked (Lean, no `sorry`, standard axioms only):**
  * the speed criterion (`Speed.lean`);
  * the transcendence of exp (`ExpGeneric.lean`);
  * the transcendence of log in the form used in (b): `countable_zeros_exp_affine`,
    `eq_zero_of_algebraic_affine_log` (`LogTranscendence.lean`).
* **Not checked:**
  * Lemma G in full. The risks are uniformity in transition regions (domination only by a
    fixed factor ρ^{1/e}, not by a power of |x|), and the claim that finitely many walls and
    excluded points suffice;
  * the completeness of the cancellation analysis in (c);
  * Steps 1–3 of `N2_WACP.md`.
* **What a referee should attack first:**
  1. Is every region of the (x, e^x)-graph near infinity really covered by the three types
     in Lemma G, uniformly in t?
  2. Can 𝔡F have a cancellation that is not of the rational type (c), for example on a wall
     where several c_α interact through the k/x correction?
  3. Do the infinite-precision ("immediate", rank-1 residue-td-0) approaches in Wilkie's
     valuation picture show up as anything other than stays near excluded points?
     Confinement suggests they cannot matter, but I have not reconciled the two pictures.

Even if every step holds, this gives WACP only for N = 2, which is not Zilber's conjecture. The
speed and confinement method has no obvious dependence on N. For general N, the analogues of
Lemma G (toroidal resolution in N dimensions) and of Steps 1–3 would be the work.
