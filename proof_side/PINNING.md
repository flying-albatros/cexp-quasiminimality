# Pinning: the conservation-law view of no-escape, and what it says about N ≥ 3

**Status, stated plainly.** This note records a second way to look at the no-escape problem:
the exact conservation laws along the path *pin* it. Contents:
* one rigorous, machine-checked lemma (`CexpQM/Pinning.lean`);
* a complete pinning proof of the N = 1 case;
* an analysis of why pinning alone does **not** finish N = 2. A drift mechanism (winding around
  excluded points) needs the time-based potential argument of `Assembly.lean`;
* a precise identification of what "sliding along a bad stratum" means for N ≥ 3, and a
  program for it.

It contains **no proof for N ≥ 3**.

---

## 1. The conservation principle

Along a solution path the N relations

  Φ_j := W_j − log E_j = 2πi n_j    (j = 1, …, N),

hold **exactly**, with continuous branches of log along the path. Since Φ_j is continuous and
takes values in 2πiℤ, **n_j is constant on the whole path**.

The speed method differentiates these relations: x′ = −Φ_t/Φ_x. Pinning uses them undifferentiated.

In an asymptotic chart (Lemma G) every W_j and E_j has a convergent expansion. A relation of
the form

  (huge series in the chart variables) = (2πi n_j + logarithmic terms)

forces the huge leading terms to cancel at the path. That pins the path's residue coordinates
near the common zeros of the leading coefficients.

## 2. Pinning ⇒ no escape (machine-checked)

`CexpQM.stays_near_one_point` and `CexpQM.not_tendsto_of_pinned` prove the following. Suppose a
continuous path stays, at every time, within ε of some point of a 3ε-separated set S. Then it
stays within ε of **one** point of S, so it is bounded. The proof is the intermediate value
theorem: the distance to the starting point s₀ can never lie in [ε, 2ε].

The lemma needs no speed estimate.

## 3. N = 1 by pinning (complete)

Take f(λ(t), W, E) = 0 with |W| > R. By `LOCKING.md` §2 there are uniform Puiseux branches
E = e(t) W^β (1 + O(|W|^{−1/m})), and the path follows one branch. So

  W = 2πi n + log e(t) + β log W + o(1),   with n fixed and log W continuous along the path.

* **No winding.** If arg W were unbounded, then W = iβ·arg W + O(log|W| + 1). That would force
  arg W → ±π/2, contradicting unbounded winding. So arg W is bounded.
* Then |W| ≤ |2πn| + C + |β| log|W|, so W is bounded, with no reference to time.

The points 2πi n + log e(r) + β log(2πi n) are the pinned set S of §2.

## 4. N = 2: what pinning gives, and the drift it cannot see

On a wall chart (`LEMMA_G.md` §6), write the path's relation as

  C_β(h)·x^β + Σ_{α<β} C_α(h) x^α − δ log x − log b̃(h) = 2πi K,

where K is fixed during one stay in the chart, β > 0, and h = x^k e^{lx}.

**Pinning.** While log b̃(h(t)) stays bounded, the path satisfies
C_β(h) = 2πiK·x^{−β} + o(x^{−β}). This is an equation in x alone. Its left side varies like
e^{lx} and its right side slowly, so its solutions form a discrete set with spacing about
2π/|l|. By §2 the path stays near one solution during the stay.

**Consequences.**
* If C_β is a nonzero constant, the path cannot stay in the chart **unless it loops around excluded
  discs** (see the drift below).
* Otherwise the top coefficient depends on h. At path points where D C_β(h) ≠ 0, Lemma L gives
  |𝔡F| ≳ |x|^{β+1}, so the speed there is actually **bounded**: |x′| = O(1) rather than O(|x|).
  It can be larger only near critical points of C_β.

**The drift that pinning misses.** log b̃ is multivalued around the excluded points of the wall.
* If the path loops once around an excluded h-disc, log b̃ shifts by 2πi·m. The relation then
  forces C_β x^β to shift by the same amount, so x is displaced by about 2πm·x^{1−β}/(β C_β).
* Repeated loops make x drift slowly. Pinning alone cannot rule out arbitrarily many loops.
  Counting loops, the drift in log|x| over time T is ≲ T·|x|^{1−β}/δ. That is unbounded
  for β < 1.
* What does rule it out is **time**: loops happen outside the excluded balls, where the
  speed is linear, so the Assembly potential changes at bounded rate (`Assembly.lean`).

So for N = 2 the rigorous route stays **Speed Lemma + Assembly**. Pinning explains *why* the
speed is usually even better than linear, but it does not replace the Speed Lemma.

## 5. What this says about N ≥ 3

The analysis above separates the "sliding along a bad stratum" problem of `NGEQ3.md` §3(ii) into
two mechanisms.

1. **Positive-dimensional pinned strata.** On a rank-1 wall the residue torus has dimension
   N − 1. The path is pinned near the common zero set P of the leading initial forms of the N − 1
   remaining relations.
   * If P is finite, pinning makes the path discrete-pinned. The exponential residue
     x^k E^l(…) gives lattice periodicity, and algebraic residues fix ratios of coordinates.
     Then §2 applies. A short computation for N = 3 confirms that one exponential unit
     with l ≠ 0 always exists on a rank-1 wall.
   * If P has a positive-dimensional component Z, go to the next order. This gives a hierarchy of
     initial forms (resultants restricted to Z), ending either in a finite pinned set or in a
     relation R(ζ) = const − δ log x on a positive-dimensional stratum.
   * A single-valued R cannot let the path wind around Z while log x grows monotonically. So
     escape along Z needs R to have **monodromy** along loops of Z.
2. **Monodromy drift around excluded loci.** This is the N ≥ 3 version of §4's drift. The
   excluded loci are now positive-dimensional, so loops around them are not confined to small
   balls. This is exactly where the gluing obstruction of `NGEQ3.md` §7.2 lives.

**Correction to an earlier draft of this section.** I first claimed that fully resolving the
discriminant at infinity would remove mechanism 2. **It does not.** After blowing up an excluded
locus, the winding reappears as the logarithm of the exceptional coordinate (for example
σ = h − b), which is not a monomial in (W, E). In N = 2, a loop of x around a lattice point x_m
changes log σ by 2πi, exactly as before. The drift is dynamical, not an artefact of the charts:
near a fold, two solutions nearly collide, and the speed of each is genuinely unbounded
(like 1/√(t − t₀)).

**Assessment of §5.** Pinning splits the sliding problem into an algebraic part (mechanism 1) and a
dynamical part (mechanism 2). Mechanism 2 cannot be removed by changing charts. §6 proposes how to
control it.

## 6. Cluster centres: making the gluing tight (one step machine-checked)

**Idea.** In N = 2, Assembly works because each excluded ball has a **fixed** centre s. The
potential equals log‖s‖ inside the ball, whatever the path does there, and equals log‖x‖ outside.
For N ≥ 3 the bad set near a fold is not a union of fixed balls. But the *solutions* near a fold
still come in small **clusters** of nearly colliding solutions:
* the solutions of G(t, ·) = c inside a small polydisc D;
* there are no solutions on ∂D, by Rouché's theorem in several variables.

The cluster's **centre** c(t), the mean of its members, is a symmetric function of them. By the
multidimensional logarithmic residue formula it is **analytic in t**, even when the individual
members have unbounded speed. So centre the confinement potential on c(t) instead of a fixed point.

**Machine-checked step** (`CexpQM/MovingCenter.lean`, `mcG_hasDerivWithinAt_bound`). Put
g(z, s) = log‖z‖ − φ(z − s)(log‖z‖ − log‖s‖). Along a path that is 3ε-close to a moving centre:
* if the path has linear speed **outside the core** ‖x − c‖ ≥ ε (no condition inside), and
* the centre has linear speed ‖c′‖ ≤ C_c‖c‖,

then |d/dt g(x(t), c(t))| ≤ C + C_c + 6εM(C + 2C_c). Moreover |g − log‖x‖| ≤ 6ε/‖x‖ (`abs_mcG_sub_log_le`).

This is exactly the **tight** matching that `NGEQ3.md` §7.2 showed to be necessary. Combined with
`Potential.lean` (bounded potential derivative ⇒ no escape), it would give WACP_N from the
following hypothesis.

> **Cluster Speed Hypothesis (CSH_N), conjectural.** For a system in E_{n+N}^N, a generic segment,
> and t near r, the solutions with ‖W‖ ≥ R satisfy the following. Away from finitely many levels
> of nested clusters, each solution has linear speed. Each cluster, of diameter ≤ ε, has a centre
> moving with linear speed outside the clusters of the next level. Clusters of one level are
> 6ε-separated.

For N = 2, CSH holds with fixed centres, by the Speed Lemma and `Assembly.lean`. The clusters are
the solutions inside the excluded balls, and their centres can be replaced by the fixed lattice
points.

**What is open in CSH_N.**
1. *Speed of cluster centres.* The residue formula expresses c′(t) through ∂_tG on the distinguished
   boundary of D, where the Jacobian is non-degenerate. A bound |c′| ≤ C‖c‖ needs the leading-order
   size of ∂_tG there compared with the cluster's own scale. This is a "next-level Speed Lemma" for
   the system restricted to the degenerate stratum, and it is where the induction on strata (§5,
   mechanism 1) must enter.
2. *Changes of cluster membership.* A solution can enter or leave a cluster when it crosses ∂D. The
   centre then jumps by O(ε), and the potential jumps by O(ε/‖W‖). One needs these jumps to happen
   only while the path is outside the transition annulus, or to be summable.
3. *Nesting.* Clusters of clusters need nested potentials g(g(…)). The estimate composes, with
   constants growing with the depth, so the depth must be bounded. That follows from bounded
   multiplicity of solutions at generic parameters, but this is not checked.
4. *Arithmetic inputs for N ≥ 3:* property 1 or special convergence (`NGEQ3.md` §3(i), route (A)),
   and the J-trick's extra polynomial unknown (`N2_WACP.md` §5).

**Net effect on the N ≥ 3 problem.** The analytic obstruction found in `NGEQ3.md` §7.2 (gluing
mismatch × speed = O(‖W‖)) is **removed** by cluster centres: the mismatch drops to O(ε/‖W‖), and
this step is machine-checked. What remains is CSH_N, a speed statement about cluster centres, plus
the arithmetic inputs. That is still a serious open problem. **There is still no proof for N ≥ 3.**
