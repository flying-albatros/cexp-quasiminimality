# The bridge: no escape (WACP) ⇒ countable/co-countable existential sets

**Status, stated plainly.**
* **Machine-checked core.** The topological core is machine-checked:
  * `lean/Combined/Continuation.lean` (`lift_exists`);
  * `lean/Combined/Bridge.lean` (`proj_compl_subset_of_noEscape`, `coCount_proj_of_noEscape`).
  * No `sorry`; only `propext`, `Classical.choice`, `Quot.sound`.
* **Analytic inputs, by hand.** The analytic inputs (implicit function theorem, irreducible
  components of analytic sets) are standard and used by hand in §2.
* **WACP is a hypothesis.** The bridge proves no case of WACP. It shows exactly what each case of
  WACP would buy. WACP(f) holds for N ≤ 2 [P] and is false for some f with N = 6 (Corollary NW2 of
  `proof_side/WACP_FAILS.md`). The Bridge Theorem applies to each f for which it holds.

**Why this note exists.**
* `proof_side/` works on **no escape** (Wilkie's WACP).
* `disproof_side/CExp/Shape.lean` shows that an existential witness needs **uncountably many
  escape points**.
* The bridge says these are the same object: an escape point of a witness, approached along a
  generic segment, *is* a failure of WACP.

Through Wilkie's Theorem 1, WACP(N = 2) alone gives no class of formulas for which quasiminimality
follows (`proof_side/N2_WACP.md` §5). For existential formulas the Bridge gives one (Corollaries
1–2 below). The proof side's own `PROOF_ATTEMPT.md` §4.1 already uses WACP this way for N = 1.

---

## 1. Setting

As in `proof_side/N2_WACP.md` §0:
* K is a countable real-closed field containing the parameters (and their exponentials), and
  E₀ = K[i];
* E_{1+N} = E₀[x, w₁, …, w_N, eˣ, e^{w₁}, …, e^{w_N}];
* LD(∅) ⊂ ℂ is Wilkie's countable set of non-generic points.

A segment all of whose points avoid LD(∅) is D̃-generic in Wilkie's sense (one parameter
coordinate).

*Review note (REVIEW.md #F1).* Wilkie fixes K once (arXiv:2306.14562, p. 17). A formula has
finitely many parameters, so the corollaries below need WACP for E over **every** countable
real-closed K, or at least for one K containing the given parameters. That is the form used
here, and it is what Wilkie's Theorem 3 needs for ℂ_exp with arbitrary parameters.

**WACP(f)** for f = (f₁, …, f_N) ∈ E_{1+N}^N: along every D̃-generic segment λ: [0,1] → ℂ, and
for every r ∈ (0, 1], a continuous γ: [0, r) → ℂ^N with f(λ(t), γ(t)) = 0 and
J(λ(t), γ(t)) ≠ 0, where J = det ∂f/∂w, does not satisfy ‖γ(t)‖ → ∞ as t → r.

## 2. The Bridge Theorem

> **Bridge Theorem.** Let f ∈ E_{1+N}^N and Q ∈ E_{1+N}, and assume WACP(f). Then
>
>   E(f, Q) := {x ∈ ℂ : ∃w ∈ ℂ^N (f(x, w) = 0 ∧ J(x, w) ≠ 0 ∧ Q(x, w) ≠ 0)}
>
> is empty or co-countable. More precisely, every connected component C of
> S* := {f = 0, J ≠ 0} has co-countable projection.

*Proof.*

**(a) Components.** By the implicit function theorem, S* is a 1-dimensional complex submanifold
of ℂ^{1+N}, and π(x, w) = x restricts to a local biholomorphism on it. Being second countable, it
has countably many connected components C.

Let S = {f = 0}. This is an analytic set, with countably many irreducible components forming a
locally finite family. Near a point of S*, S is a 1-dimensional manifold. So each point of S*
lies on exactly one irreducible component, which has dimension 1, and the component is locally
constant along S*. Hence each C lies in a unique 1-dimensional irreducible component A_C. Then:
* J ≢ 0 on A_C, because J ≠ 0 on the open piece C. So A_C ∩ {J = 0} is discrete in A_C, hence
  countable.
* cl(C) ⊆ A_C, since A_C is closed.
* **cl(C) ∖ C ⊆ A_C ∩ {J = 0}.** Let q ∈ cl(C) ∩ S*. Near q, S* is a connected graph piece that
  meets C, so q ∈ C.

**(b) The bad set.** Put N := LD(∅) ∪ ⋃_C π(A_C ∩ {J = 0}). It is a countable union of countable
sets, so it is countable.

**(c) Continuation (Lean).** Fix C and apply `Combined.proj_compl_subset_of_noEscape` with
Y = ℂ^N, S := cl(C) and G := C.
* *S closed, G ⊆ S:* clear.
* *`LocalGraph S G`:* at p ∈ C, the implicit function theorem gives a holomorphic φ on a disc
  with S ∩ (disc × ball) ⊆ {f = 0} ∩ (disc × ball) = graph φ. The graph is connected, lies in S*,
  and contains p, so it lies in C.
* *No bad points off N:* if p ∈ cl(C) and π(p) ∉ N, then p ∉ A_C ∩ {J = 0}, so p ∈ C by (a).
* *`NoEscapeOff G N`:* a segment missing N misses LD(∅), so it is D̃-generic. A lift through
  C ⊆ S* is a branch of non-singular zeros, so WACP(f) applies.

So π(C)ᶜ ⊆ N, and π(C) is co-countable.

**(d) The inequation.** If Q ≢ 0 on some C, then C ∩ Z(Q) is discrete in C, hence countable, and
E(f, Q) ⊇ π(C) ∖ π(C ∩ Z(Q)) is co-countable. Otherwise E(f, Q) = ∅. ∎

*Remarks.*
* Neither Wilkie's J-trick (`N2_WACP.md` §5) nor Rabinowitsch's trick is needed here. The
  condition J ≠ 0 is part of the formula, and genericity of the segment keeps singular boundary
  points off it.
* For N = 1 this is exactly the argument of `proof_side/PROOF_ATTEMPT.md` §2.4. The Lean
  statement `CexpQM.compl_subset_of_segment` is reused verbatim.

## 3. Corollaries

**Corollary 1 (non-singular systems).** If WACP(f) holds for every f ∈ E_{1+N}^N, then every set
E(f, Q) is empty or co-countable. Finite Boolean combinations of such sets are therefore
countable or co-countable.

**Corollary 2 (one quantified variable, any quantifier-free matrix).** Let ψ(x, y) be
quantifier-free. Its **exponential complexity** c(ψ) is the number of exponent arguments
occurring in ψ that are not in ℚx + ℚy + ℂ, after the normalisation of `disproof_side/
ATTEMPTS.md` Round 2 (Theorem B setup). If WACP holds for all f ∈ E_{1+c+1}^{c+1}, then
{x : ∃y ψ(x, y)} is countable or co-countable.

*Proof.*
* **Reduction to one disjunct.** Pass to disjunctive normal form, take one disjunct
  ∃y (F₁ = … = F_k = 0 ∧ Q ≠ 0), and let S = Z(F) ⊂ ℂ². Points and vertical components of S
  project to countable sets.
* **Choosing H.** Let C be a non-vertical curve component of S with Q ≢ 0 on C. Then C is a
  component of Z(F_{i₀}) for some F_{i₀} ≢ 0. Replace F_{i₀} by H := ∂_y^k F_{i₀}, with k
  the multiplicity of C minus one (as in `PROOF_ATTEMPT.md` §2.4;
  *revised in review, REVIEW.md #F2*). Then H = 0 on C and ∂_y H ≢ 0 on C.
* **The square system.** Introduce unknowns w₁, …, w_c for the new exponent arguments, with
  equations wᵢ − zᵢ(x, y, e^{w_{<i}}) = 0. Together with H = 0 this is a square system in
  (y, w) ∈ ℂ^{c+1}. Its Jacobian is triangular, with determinant ±(total y-derivative of H), which
  is nonzero on C off a discrete set.
* **The bridge.** Applied to a component of the non-singular part over C, it gives a co-countable
  projection, and the disjunct contains it minus a countable set. ∎

So in one quantified variable the reduction to non-singular square systems is elementary. For
several quantified variables it is the **Reduction Lemma** of §4.

**What this says about the two sessions' open cases.**
* *Complexity 0* (exponential polynomials in x, y): WACP(1) is Wilkie's theorem. This recovers
  `PROOF_ATTEMPT.md` Theorem N(c), corollary form.
* *Complexity 1:* this covers e^{xy}, e^{y²}, e^{e^y}, and an iterated anchor. It is exactly the
  **residual one-variable loophole** of `disproof_side/ATTEMPTS.md` (Rounds 2–3: iterated
  exponents plus an inequation), at depth 1. It is also the "nested exp in the anchor" left open
  in `PROOF_ATTEMPT.md` §4.1. Both follow from **WACP(N = 2)**. So if the N = 2 chain of
  `proof_side/` (`N2_WACP.md` Steps 1–3, `LEMMA_G.md`, `BADPOINT.md`) is correct, the residual
  one-variable loophole closes at depth 1.
  * Example: the test case H = e^{e^y} + e^y − e^{x+c} − x − c of `ATTEMPTS.md`.
  * Example: every e^{xy} system with an inequation.
* *Complexity c:* WACP(f) suffices for the systems f with c + 1 unknowns that arise in Corollary 2.
  For c ≥ 5 the hypothesis of Corollary 2, WACP for **all** f ∈ E_{1+c+1}^{c+1}, is false for some
  K (Corollary NW2 of `proof_side/WACP_FAILS.md`). Whether WACP(f) holds for the special systems
  that come from one quantified variable is not known. No escape in almost every direction is
  enough (Proposition WB there).

## 4. Several quantified variables: the Reduction Lemma (not checked)

For ∃w ψ(x, w) with M unknowns after unfolding the exponentials, one needs:

> **Reduction Lemma.** Let A be an irreducible component, with non-constant projection, of
> Z(g₁, …, g_k) ⊂ ℂ^{1+M}, g ∈ E_{1+M}, of dimension d. Then there are d − 1 affine equations
> over K, and M functions f₁, …, f_M among the iterated w-derivatives of the gⱼ and these affine
> equations, such that a curve C ⊆ A with non-constant projection is a component of
> {f = 0, J_f ≠ 0}.

*Partial argument.* Slice by d − 1 generic K-rational hyperplanes to get a curve. At a generic
point of the curve, take local coordinates (s, u) with the curve = {u = 0}. Let ℓ be the least
order of vanishing in u among elements of the ideal (g), and φ the leading form of an element of
order ℓ.
* Every (ℓ−1)-st ambient derivative of every gⱼ vanishes on the curve.
* The linear parts of these derivatives span the polarisations of all such φ.
* If they missed a direction ξ ≠ 0, every φ would be invariant under translation by ξ, so it
  would vanish at ξ. That contradicts Z(initial ideal) = {0}.

This handles the case where one order ℓ suffices. When the span is reached only in stages, the
transversal derivatives in later stages need care. I have not closed that case. If the lemma
holds with the same M, then WACP(M) implies countable/co-countable for every existential
formula with M unknowns. If extra unknowns are needed, N grows, which is Wilkie's remark that "N
is unbounded".

## 5. Map to the Lean files

| Step | Lean |
|---|---|
| Unique continuation of lifts through good points | `Combined.lift_unique` |
| Extension past an endpoint, using the local graph | `Combined.HasLift.extend` |
| Gluing lifts on [0, T′], T′ < T, into one lift on [0, T) | `Combined.glue` |
| Limit step: a bounded cluster value, no bad point, so it extends to [0, T] | `Combined.limit_step` |
| **Path continuation**: no escape + no bad points ⇒ the lift exists on [0, 1] | `Combined.lift_exists` |
| Closure of π(G) under continuation along segments missing N | `Combined.mem_proj_of_segment` |
| **Bridge**: π(G)ᶜ ⊆ N (via `CexpQM.compl_subset_of_segment`) | `Combined.proj_compl_subset_of_noEscape` |
| Packaged as countable or co-countable | `Combined.coCount_proj_of_noEscape` |

The witness side connects through `CExp.uncountable_escape_points`. A witness of the form E(f, Q)
has uncountably many escape points, and by the Bridge Theorem each generic one produces a
generic segment along which a non-singular branch escapes, which is a counterexample to WACP(f).
