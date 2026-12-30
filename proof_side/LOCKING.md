# The Locking Lemma: a speed method, and what it proves

**Status, stated plainly.** I did **not** prove the Locking Lemma, so WACP(N = 2) is still open.
This note introduces a different tool: the *speed* of the escaping path. With it I get:

1. a **speed criterion**: an escaping path must move superlinearly fast. *Machine-checked*
   in `CexpQM/Speed.lean`;
2. a **new, short proof of Wilkie's N = 1 theorem** (WACP for one unknown). It never uses
   Wilkie's (A)/(B) lemma. It needs only finitely many non-vanishing conditions at λ(r);
3. for N = 2, in the locked case of `N2_WACP.md` §3:
   * the **Pinning Lemma**: the leading coefficient of the second coordinate cannot depend on
     the oscillating residue;
   * the **Linear-speed Lemma**: away from finitely many bad residue values, the path's speed
     is at most linear;
   * together with (1), the locked case reduces to a *local* statement, the **Bad-point
     Lemma**. It concerns the behaviour near finitely many explicit algebraic points (folds
     and corners), and it is what remains open.

Everything except the Lean part is my own unrefereed argument and should be checked.

Notation follows `N2_WACP.md`. Throughout, λ is D̃-generic, so by Wilkie's (15) the tuple
(λ(t), e^{λ(t)}) is algebraically independent over E₀ for every t ∈ [0,1]. Consequently, for any
nonzero algebraic expression in the coefficients of f, the specialisation at t is again
nonzero, uniformly near r.

---

## 1. The speed criterion (machine-checked)

**Theorem S.** Let γ be continuous on [a, r), right-differentiable there, with
‖γ'(t)‖ ≤ K‖γ(t)‖ + ε. Then γ is bounded on [a, r), by gronwallBound(‖γ(a)‖, K, ε, r − a).
In particular, ‖γ(t)‖ ↛ ∞ as t → r⁻.

Lean: `CexpQM.norm_le_of_linear_speed` and `CexpQM.not_tendsto_atTop_of_linear_speed`. Both
depend only on the axioms [propext, Classical.choice, Quot.sound].

*Ultrapower form.* By overspill, a linear bound holds near r iff γ'(t*)/γ(t*) ∈ Fin for every
t* ≈ r with t* < r. So **an escaping path has points t* ≈ r where γ'/γ is infinite.** Any
argument that bounds the speed at every t* therefore proves WACP.

The speed is accessible algebraically. If f(λ, w, e^w) = 0 with J = ∂f/∂w invertible, then
γ' = Σ_k ω_k ∂_kγ with ∂_kγ = −J⁻¹(∂_{z_k} + e^{z_k}∂_{Z_k})f ∈ H. So only valuations of
elements of H are involved.

## 2. A short proof of WACP for N = 1

Let f ∈ E_{n+1} with f(λ(t), γ(t), e^{γ(t)}) = 0 ≠ ∂f/∂w on [0, r). Suppose |γ| → ∞, and
write W = γ, E = e^W.

* *Reductions.* Non-singularity means the path lies on a simple factor of f, so assume f is
  squarefree. Dividing by a power of E (which is never 0), assume E ∤ f. Write
  f = Σ_{j≤d} p_j(t, W)Eʲ. If d = 0, then W is a root of a polynomial whose leading
  coefficient P(λ(t)) is bounded away from 0 near r by (15). So W is bounded, a contradiction.
  Hence d ≥ 1.
* *Uniform Puiseux branches.* Over F = E₀(z, Z)^alg, the discriminant disc_E(f) and the
  leading coefficient p_d are nonzero polynomials in W. Their specialisations at t have
  leading coefficients bounded away from 0 near r. So there is R such that for t ∈ [r−η, r]
  and |W| > R, the d roots in E of f(λ(t), W, ·) are distinct and nonzero. They are given by
  finitely many Puiseux branches E = E_{t,i}(W) = e_i(t) W^{β_i}(1 + Σ_{q>0} e_{i,q}(t) W^{−q}),
  convergent uniformly and analytic in (t, W), with e_i(t) ≠ 0.
* *Bounded speed.* Along the path, e^{W(t)} is a continuous choice of root, so locally it is
  one branch. Then W(t) − log E_{t,i}(W(t)) is locally constant, being in 2πiℤ. Differentiate:

      W'·(1 − ∂_W log E_{t,i}(W)) = ∂_t log E_{t,i}(W).

  Here ∂_W log E = β_i/W + O(|W|^{−1−1/m}) → 0, and ∂_t log E = e_i'/e_i + O(|W|^{−1/m}) is
  bounded. So |W'| ≤ C once |W| > R.
* By Theorem S, W is bounded. Contradiction. ∎

*Remarks.*
* Only finitely many conditions P(λ(r)) ≠ 0 were used: leading coefficients, discriminants
  and Puiseux edge coefficients. So for each f ∈ E_{n+1} there is a nonzero P_f ∈ E_n such
  that N = 1 no-escape holds whenever P_f(λ(r)) ≠ 0. Two sanity checks:
  * f = (z − r₀)w − 1 escapes at z = r₀, and here P_f = z − r₀;
  * f = e^w − z escapes at z = 0, and here P_f = z.
* Non-singularity is used only to make γ differentiable. This matches the remark (T4) of
  `N2_WACP.md` that NE1 does not really need it.
* Compared with Wilkie's proof, this one uses no ultrapower and no (A)/(B) dichotomy.

## 3. The locked case of N = 2, seen through speeds

**Setting** (from `N2_WACP.md`, Theorem R and Step 4). Choose a primitive x := φ ∈ Λ with (B_φ),
with recurrent monomial h = xᵏe^{lx}, where l ≠ 0. Complete it to a basis (x, y) of Λ. At
every t* whose residue h* ≈ α is generic, the field H is algebraic over F̃(x, e^x). By
uniformity, this gives the standard description below.

> For h in a disc 𝒟 avoiding a finite bad set 𝔅_t ⊂ ℂ (which moves continuously with t),
> for t near r and |x| large with xᵏe^{lx} = h, the fibre of the system over (x, e^x) consists
> of finitely many branches
>   y = A_{t,h}(x) = Σ_j c_j(t,h) x^{β_j} + o(1),    e^y = B_{t,h}(x) = b(t,h) x^δ (1 + o(1)).
> These are Puiseux in x. Their coefficients are algebraic in h over F̃_t and analytic in (t,h).
> The top exponent is β := β₁ > 0, because y → ∞ by property 1.

Along the path, on a branch, the second exponential relation is exact:
F(t, x) := A_{t,h(x)}(x) − log B_{t,h(x)}(x) ∈ 2πiℤ, with h(x) = xᵏe^{lx}. Hence
**x' = −F_t / F_x**. Write D := l·h·∂_h. Since dh/dx = h(l + k/x), we have
F_x = ∂_x(A − log B) + (1 + k/(lx))·D(A − log B), and F_t = O(|x|^β).

**Lemma P (Pinning).** Eventually the path follows only branches on which c₁ does not depend
on h.

*Proof.* Suppose ∂_h c₁ ≢ 0 on a branch. Its x^β-coefficient in F_x is D c₁ ≢ 0. On a disc
where D c₁(r, ·) ≠ 0, this gives |F_x| ≥ η|x|^β and |F_t| ≤ C|x|^β. So |x'| and |h'| are bounded.

Now pick a generic cluster value α of h, and ρ small, such that D(α, 2ρ) avoids 𝔅 and the
zeros of every D c₁. Since the cluster set of h is a continuum with more than one point, the
path crosses the annulus ρ ≤ |h − α| ≤ 2ρ infinitely often. Each crossing stays on a single
branch, because the disc is simply connected and the branches are distinct. At bounded
h-speed, each crossing on such a branch takes time ≥ ρ/C. Since r < ∞, only finitely many
crossings can occur on such branches. ∎

**Lemma L (Linear speed).** On a pinned branch, for h in any compact K ⊂ 𝒟 ∖ 𝔅, we have
|x'| ≤ C_K |x|.

*Proof.* It suffices to show that F_x has a nonzero coefficient at some order ≥ β − 1.
Pinning makes the x^β-coefficient vanish.

* **Case β ≠ 1.** The x^{β−1}-coefficient of F_x is βc₁ + D(c_{β−1} − b'), where b' is the
  coefficient at order β − 1 in the expansion of log B. If it vanished, then
  c_{β−1} − b' = −(βc₁/l)·log h + const. That is impossible: the left side is algebraic in h,
  while βc₁ ≠ 0.
* **Case β = 1.** The constant coefficient is c₁ + D(c₀ − log b). If it vanishes identically,
  then on the Riemann surface Σ of the branch,
  dc₀ − db/b = −(c₁/l)·dh/h.
  Take residues at a point P of Σ over h = 0:
  −ord_P(b) = −(c₁/l)·e_P,
  so **c₁ ∈ ℚ**. In addition, all the c_β with 0 < β < 1 are constants. Then for a suitable
  q ∈ ℤ, the element y' := q(y − c₁x) ∈ Λ has top exponent β' < 1. Property 1 forces y' → ∞,
  so β' > 0. Redo the computation with (x, y') in place of (x, y): the case β' ≠ 1 applies.

  *Checked in review, REVIEW.md #B3. Two points make this step complete.*
  * **F_t.** Being rational, c₁ does not depend on t. So ∂_t(c₁x) = 0 and F_t = O(|x|^{β′})
    with β′ < 1. Without this, F_t = O(|x|) would give only |x′| = O(|x|^{2−β′}).
  * **What "redo" means.** For y′ the relation is F′ = q(A − c₁x) − q(log B − c₁x) = qF. So the
    redo is a re-bookkeeping of the same F_x, not a new equation (cf. `LEMMA_G.md` §6). The
    x^{β′−1}-coefficient of F_x is β′c_{β′} + D(c_{β′−1} − b″), where:
    * c_{β′} is constant in h; otherwise D c_{β′} x^{β′} is a non-zero term of higher order;
    * the k/x correction (k/l)D c_{β′} therefore vanishes;
    * c_{β′−1} and b″ are algebraic, since log b only occurs at order 0 and β′ − 1 ≠ 0.

    By log-transcendence this coefficient is ≢ 0. Away from its zeros (excluded points), with
    F_t = O(|x|^{β′}), this gives |x′| ≤ C|x|.

In both cases |F_t/F_x| ≤ C|x|^{β − (β−1)} = C|x|. ∎

**Corollary.** If h(t) eventually stays in a compact K ⊂ ℂ ∖ 𝔅_r, then by Lemmas P and L
|x'| ≤ C|x| eventually. By Theorem S, x stays bounded, contradicting x → ∞. So **the locked
case forces h to keep returning to the finite bad set 𝔅_r**. More quantitatively, ∫|d log x| = ∞,
but only a finite part of it can be accumulated while h is in a compact good set.

## 4. What remains: the Bad-point Lemma

`BADPOINT.md` proposes a proof of this lemma, and in fact of the whole residual case.
It uses a confinement argument together with a speed bound valid in every region at infinity.
It is unverified; see its §7.

> **Bad-point Lemma (open).** In the locked case, the log-length ∫|d log x| that the path
> accumulates while h(t) is near 𝔅_r ∪ {0, ∞} is finite.

Together with §3, this would prove the Locking Lemma, and with `N2_WACP.md` it would prove
WACP(N = 2). The bad points are of three kinds:

* **Folds**: points b ∈ F̃_r^alg where two branches meet, or where the leading coefficient of
  F_x found in Lemma L vanishes. There the speed formula degenerates like 1/(h − b) to some
  power. Heuristically each passage near a fold costs only bounded log-length, as for a
  transversal passage near a fold of an analytic curve. Making this uniform over infinitely
  many passages is the issue.
* **Corners** h → 0 or h → ∞: another monomial xᵏ'e^{l'x} takes over as the unit.
  * If its valuation is ℚ-dependent on v(x), the path enters another divisorial regime, and
    §3 applies there with its own finite bad set.
  * If not, the valuation has rank 2. Computing with charts at a normal-crossing corner shows
    that the log-speed is bounded unless the W-orders at the corner are proportional, which
    is the analogue of W₂/W₁^μ being a unit. In that sub-case the leading Jacobian degenerates.
* **Poles** of the Puiseux coefficients.

A compactification of the surface has only finitely many boundary divisors and corners. So
the problem has become a finite but delicate case analysis of an exp-algebraic ODE flow near
finitely many explicit points. The earlier formulation was a global, Baire-type statement
about joint cluster sets.

## 5. Assessment

* *New and rigorous* (modulo standard uniform-Puiseux facts, unrefereed):
  * the speed criterion, which is machine-checked;
  * the N = 1 proof of §2;
  * Lemmas P and L and the Corollary of §3.
* *Open:* the Bad-point Lemma. I see no counting obstruction to it: the "staircase" example of
  `N2_WACP.md` corresponds exactly to repeated passages near zeros and poles of b. But I have
  not been able to control the folds.
* Even if the Bad-point Lemma is proved, it gives WACP only for N = 2, not the full conjecture.
  The speed criterion itself is dimension-free, but linear speed fails for N ≥ 3 (Theorem SP of
  `WACP_FAILS.md`).
