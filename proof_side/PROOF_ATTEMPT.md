# A sustained attempt at Zilber's quasiminimality conjecture: what came out of it

**Bottom line.** I did **not** find a proof of the full conjecture ("every subset of ℂ
definable in ℂ_exp is countable or co-countable"). I did get a new partial result. It goes past
the best previously known unconditional case (Boxall 2020: `∃ȳ P(x,ȳ) = 0`, one equation) in
a different direction: **one** existential quantifier, but **arbitrary** quantifier-free matrices,
so several equations and inequations are allowed. Its combinatorial and topological core is
machine-checked in Lean. I also pinned down the exact point where the method stops, which is
the same open problem Wilkie (2024) isolates.

---

## 1. The new result

**Theorem N.** Let ψ(x, y) be a quantifier-free formula of ℂ_exp with complex parameters, put in
disjunctive normal form. Suppose every disjunct that contains an equation contains an *anchor*:
an equation `P(x, y) = 0` with `P ≢ 0` of one of these kinds:

* **(a)** `P` is polynomial in `x`: x occurs in no exponential. Any nesting of exp in y and in
  the parameters is allowed, e.g. `x² + e^{e^y}·x − y = 0`.
* **(b)** `P` is polynomial in `y`.
* **(c)** `P` is an exponential polynomial in x and y: a polynomial in `x, y, e^{qx}, e^{qy}`
  with q ranging over finitely many rationals, e.g. `e^{x+y} − x·e^{2y} + y = 0`.

Then `{x ∈ ℂ : ∃y ψ(x, y)}` is countable or co-countable.

**Corollary.** If every atomic formula of ψ(x, y) is an equation between exponential
polynomials in x, y (exp applied only to rational multiples of the variables, with arbitrary
complex parameters), then `∃y ψ(x, y)` defines a countable or co-countable set.

The matrix may contain *any* number of equations and inequations. The non-anchor equations and
the inequations may involve arbitrarily nested exponentials.

*Status.* I have not found Theorem N in the literature (Boxall 2020; Kirby's 2023 survey;
Wilkie 2024). Case (c) is a corollary of a theorem Wilkie proves but does not apply this way.
Experts may know it, and it should be checked by one.

## 2. Proof

Write π(x, y) = x.

### 2.1 Reduction to a *component lemma*

∃ distributes over ∨, and finite unions of countable-or-co-countable sets are again
countable-or-co-countable. So it is enough to treat one disjunct:
`∃y (P = 0 ∧ P₂ = 0 ∧ … ∧ P_r = 0 ∧ Q ≠ 0)`, with P the anchor. Inequations merge into one,
`Q = ∏ Qᵢ`. Disjuncts with no equation are `∃y Q ≠ 0 ⟺ ¬∀y Q = 0`, which is Theorem B in
`Basic.lean`.

Standard facts of complex-analytic geometry give the following.
1. Z(P) ⊂ ℂ² is a pure 1-dimensional analytic set with **countably many** irreducible
   components (they form a locally finite family).
2. W = Z(P, P₂, …, P_r) is an analytic subset of Z(P). It is a union of some of the components
   of Z(P), together with a discrete, hence countable, set of points.
3. On a component C with `Q|_C ≢ 0`, the set C ∩ Z(Q) is discrete in C, hence countable.
4. A non-vertical irreducible component C has open projection π(C) (open mapping theorem). A
   vertical one projects to a single point.

Hence `π(W ∖ Z(Q))` is a countable union of countable sets and of sets of the form
`π(C) ∖ (countable)`, with C a non-vertical component of Z(P). The theorem therefore follows
from:

> **Component lemma (CL) for P.** For every non-vertical irreducible component C of Z(P), the
> projection π(C) is co-countable.

CL is also essentially *necessary* for this fragment: a second equation P₂ can isolate a single
component, and then `∃y (P = 0 ∧ P₂ = 0)` defines π(C) up to a countable set.

### 2.2 CL when P is polynomial in y (case b)

Factor P over the field of meromorphic functions of x, with coprime entire coefficients.
Components are vertical lines or zero sets of irreducible factors of degree ≥ 1 in y. Such a
factor has a root whenever its leading coefficient is non-zero, which fails only on a discrete
set. Formalised as `zeroFree_fibres_polyY_countable`.

### 2.3 CL when P is polynomial in x (case a): Borel + Lagrange

Factor `P = c(y)·∏ Fᵢ` over the meromorphic functions of y, using Gauss's lemma in the Bézout
domain of entire functions. Components are horizontal lines (projection ℂ), vertical lines, or
`Z(F)` for an irreducible `F(x,y) = Σ_{k≤ν} c_k(y) x^k` with coprime entire coefficients that is
not of the form `p(x)g(y)`. For these:

> **Lemma.** Only finitely many fibres F(x, ·) are zero-free. So π(Z(F)) is cofinite.

*Proof.* Call x, x' equivalent if F(x,·) and F(x',·) are proportional.
1. Lagrange interpolation in x, uniform in y, expresses every fibre as a combination of the
   fibres over any ν+1 nodes. So ν+1 equivalent points would force F = p(x)g(y). Each class
   therefore has at most ν members.
2. Given ν+2 pairwise inequivalent zero-free fibres, interpolate the last one through the other
   ν+1. That is a non-trivial linear relation among pairwise non-proportional zero-free entire
   functions, contradicting **Borel's theorem** (1897). So there are at most ν+1 classes. ∎

Machine-checked as `zeroFree_fibres_finite` and `proj_cofinite`, with Borel's theorem as the
explicit hypothesis `BorelTheorem`.

### 2.4 CL when P is an exponential polynomial (case c): Wilkie's N = 1 WACP

Rescale x and y by integers, which does not affect countability, so that
P ∈ E₂ = E₀[x, y, eˣ, eʸ]. Here E₀ = K[i] for a countable real-closed field K containing the
parameters.

**Wilkie's theorem** (Model Theory 3(2), 2024; the WACP for N = 1, proved at the end of the
paper). Let λ be a segment in ℂ all of whose points avoid the countable set LD(∅). Then a
continuous branch of non-singular zeros of f ∈ E₂ over λ cannot tend to ∞ at any time r ≤ 1.

Let C be a non-vertical component. Replace P by ∂_y^k P ∈ E₂, with k the
multiplicity of C minus one (revised in review, REVIEW.md #F2), so that P = 0 on C and ∂_y P ≢ 0 on
C. Let Σ_C be the countable set of critical values of π on C, and put N = LD(∅) ∪ Σ_C, which is
countable.

Take x₀ ∈ π(C) and a segment [x₀, x₁] avoiding N. Start at a point of C over x₀, which is regular
because x₀ ∉ Σ_C, and continue the branch along the segment by the implicit function theorem.
* The branch cannot blow up, by Wilkie's theorem.
* At a bounded limit point it continues, since no critical values lie on the segment.
* At the endpoint, a bounded subsequence gives a point of C over x₁, because C is closed.

So x₁ ∈ π(C). The purely geometric conclusion is machine-checked as `compl_subset_of_segment`:
if an open U is closed under continuation along segments avoiding a countable N, then Uᶜ ⊆ N.
Hence π(C) is co-countable. ∎

## 3. What is machine-checked (Lean 4 + Mathlib, no `sorry`, standard axioms only)

| File / theorem | Content |
|---|---|
| `Basic.lean`: `qf_definable_coCount`, `forall_atomic_coCount`, `boxall` | Quantifier-free sets, ∀-atomic sets, Boxall's theorem (the last from Henson–Rubel) |
| `Components.lean`: `zeroFree_fibres_finite`, `proj_cofinite` | CL core for polynomial-in-x anchors, from `BorelTheorem` |
| `zeroFree_fibres_polyY_countable` | CL core for polynomial-in-y anchors (unconditional) |
| `compl_subset_of_segment`, `coCount_of_segment` | Segment-continuation criterion: the geometric step of case (c) (unconditional) |
| `open_eq_empty_or_compl_countable`, `coCount_of_almostOpen` | An open set with countable frontier is empty or co-countable; the "countably many escape points suffice" criterion (unconditional) |

Not machine-checked: the analytic-geometry facts in 2.1, the factorisations in 2.2–2.3, Borel's
theorem, and Wilkie's N = 1 theorem. All are published or classical, but Mathlib has none of
them.

## 4. Where the full conjecture stops yielding

1. **Several existential variables, or nested exp in the anchor.** CL for an anchor *system* in
   m unknowns, or for a single nested term (which unfolds into a system), needs Wilkie's WACP
   for N ≥ 2 equations. Wilkie proves N = 1 and sketches "diagonal" (triangular) systems, and
   N = 2 is done here (`N2_WACP.md`, `BADPOINT.md`). By Wilkie's Theorems 1–3 the general WACP
   for exponential polynomials would prove the whole conjecture, but **it is false for N ≥ 6**
   (`WACP_FAILS.md`), so a weaker hypothesis is needed.
2. **Why the N = 1 argument does not simply extend.** Wilkie's proof counts value-group rank
   plus residue transcendence degree, in an ultrapower, against the transcendence degree (≤ N)
   imposed by the equations. For N ≥ 2, escaping solutions can generate *immediate*
   transcendental extensions that this count misses. Toy example: the system
   `(w₁ − z)·w₂ = 1, G(z, w₁, w₂) = 0` gives `e^{w₁} = e^z·e^{1/w₂}`. The element `e^{1/w₂}` is
   transcendental over F(w₂), yet adds no new valuation or residue. Handling this seems to need
   (i) the o-minimal valuation inequality, where restricted exp makes `e^{1/w₂}` definable from
   w₂ (Wilkie's route for diagonal systems), *and* (ii) a multi-function version of Wilkie's
   "choose a good subsequence" lemma. In (ii), several oscillating quantities must be driven
   simultaneously to algebraically independent limits. Their cluster set can be locked onto a
   lower-dimensional variety, and controlling that locking is where I could not close the
   argument. It looks like an "asymptotic Ax–Schanuel along paths" combined with the
   unconditional weak Schanuel property relative to ecl-closed fields.
3. **The other route.** Bays–Kirby: exponential-algebraic closedness (EAC) ⇒ quasiminimality.
   Known cases of EAC (Marker, Brownawell–Masser, Gallinaro) do not cover general varieties.
   Both routes need control of *systems* of exponential equations: either that solutions exist
   (EAC), or that they do not escape to ∞ along almost all paths.

## 5. Assessment

Theorem N extends the unconditional knowledge in a real way: arbitrary quantifier-free matrices
under one quantifier, for three natural anchor classes. Its core is verified by machine. But
the gap to the full conjecture is the control of *systems* of exponential equations: strong forms
of EAC, or no escape along almost all paths. No escape along every generic path (WACP) is false for
N ≥ 6 (`WACP_FAILS.md`). I don't see how to close the gap with current tools, and I won't claim
otherwise.
