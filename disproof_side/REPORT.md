# Is ℂ_exp = (ℂ; +, ·, exp) *not* quasiminimal? Notes from the disproof side

## Bottom line

**I did not find a proof that ℂ_exp is not quasiminimal, and I don't believe one is currently
within reach.** This is Zilber's quasiminimality conjecture, and it is still **open**. Boxall (2016)
says "Conjecture 1.1 remains open". Aslanyan–Gallinaro (2024) treat the related
Exponential(-Algebraic) Closedness conjecture as open. The expert expectation is that ℂ_exp **is**
quasiminimal.

What I *can* give from the disproof side:

1. A precise statement of what a disproof must do, with the hardest known barrier:
   **any disproof must refute (almost) exponential-algebraic closedness**, using Bays–Kirby.
2. A map of the formula shapes a witness **cannot** have. Some of these are proved in Lean.
3. Lean reductions: definability of any of ℝ, iℝ, S¹, the upper half-plane, the unit disc, or the
   graph of complex conjugation refutes quasiminimality. Also proved in Lean, unconditionally:
   ℂ_exp is **not minimal** (ℤ is ∅-definable).

**Follow-up campaign:** see [`ATTEMPTS.md`](ATTEMPTS.md). It covers nine further attack routes,
new Lean targets (definable choice, open sets), numerical experiments, and a new partial positive
result (Theorem A). None of it produced a disproof.

**Round 5** (end of `ATTEMPTS.md`) tried to build a counterexample directly, diagnosed each
failure, and iterated. The constructions were frequency collapse at real x, a hyperbolic trap, a
transient ℤ³-cover, and an adversarial optimiser. All failed for one reason: solutions escape only
toward single analytic degenerations, never along an uncountable set. A by-product is a sketched
*positive* result (Proposition D) for one open EAC class (X × W, W a curve). **Round 6** covered
the two gaps Round 5 left open, numerically (the light cone gives infinitely many solutions per x;
the surface case found solutions for every target), and dealt with borderline rotundity and
integer quantifiers by argument. It also added a Lean criterion: a definable injection ℂ² → ℂ
refutes quasiminimality.

All Lean code compiles against Mathlib (commit `ee8bf71`). It has no `sorry`, and the main
theorems use only the standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

---

## 1. What a disproof must produce

Quasiminimality: every subset of ℂ definable **with parameters** is countable or co-countable.
To refute it, you need **one formula φ(x, ā) whose solution set is uncountable and co-uncountable**.
(Lean: `CExp.not_quasiminimal_iff`.)

## 2. The main barrier: Bays–Kirby

From M. Bays, J. Kirby, *Pseudo-exponential maps, variants, and quasiminimality*, Algebra & Number
Theory 12 (2018), arXiv:1512.04262:

* **Theorem 1.5.** If ℂ_exp is exponentially-algebraically closed (EAC), then it is quasiminimal.
  Schanuel's conjecture is *not* needed.
* EAC (their Def. 10.3): for every irreducible V ⊆ ℂⁿ × (ℂ^×)ⁿ of dimension n that is **free** and
  **rotund**, V ∩ Γ_exp is Zariski-dense in V. By the Rabinovich trick, this is the same as asking
  for just one point (a, e^a) ∈ V.
* **Stronger (Cor. 11.8 / Thm. 11.9):** it is enough that ℂ_exp be *almost* EAC. That means
  V ∩ Γ_exp is Zariski-dense for all but **countably many** free rotund V. Thm. 11.6 weakens the
  hypothesis further, to "generically EAC over some countable ecl-closed K".

**Contrapositive, which is what a disproof must face:**

> If ℂ_exp is not quasiminimal, then there are **uncountably many** free rotund irreducible
> V ⊆ ℂⁿ × (ℂ^×)ⁿ of dimension n on which the exponential points are not Zariski-dense.
> The Rabinovich trick turns each one into a free rotund V₁ (one dimension up) with **no exponential
> point at all**.

So disproving quasiminimality is **at least as hard as refuting EAC**, in fact uncountably often.
It may be strictly harder: Bays–Kirby Remark 11.10 says they do not know whether almost-EAC is
*necessary* for quasiminimality.

**Where the counterexample varieties would have to live.** EAC is already proved in these cases
(Aslanyan–Gallinaro, arXiv:2409.12860, §3):

| Case | Reference |
|---|---|
| n = 1 | classical (Hadamard); stronger forms in Marker 2006 |
| dim π₁(V) = n, i.e. dominant projection to the additive coordinates | Brownawell–Masser 2017 |
| no vertical projections and dim π₁(V) = 1 | Mantova–Masser 2024 |
| V = L × W, with L ⊆ ℂⁿ linear and W ⊆ (ℂ^×)ⁿ | Gallinaro 2023 (Selecta) |
| **all** V ⊆ ℂ² × (ℂ^×)² | the BM17 and MM24 results together |

So each counterexample V₁ needs n ≥ 3, 2 ≤ dim π₁(V₁) ≤ n−1 (dim π₁ = 1 is also allowed if V₁ has
a vertical projection), and must not be a product L × W.

## 3. A second barrier: Zilber's field B is quasiminimal

Zilber's pseudo-exponential field B of size 2^ℵ₀ satisfies Schanuel's conjecture and strong EAC.
Its class is quasiminimal excellent (Zilber 2005; gaps filled by Bays–Kirby, arXiv:1305.0493, and
Bays–Hart–Hyttinen–Kesälä–Kirby), so B **is** quasiminimal.

B looks like ℂ_exp in all the "algebraic" respects. For example, the same formula
`∀y (exp y = 1 → exp(xy) = 1)` defines ℤ in B, so B also defines ℤ and ℚ and interprets
(ℤ, +, ·). A proof of non-quasiminimality therefore **cannot** rest on:

* arithmetic being interpretable, or the theory being undecidable or unstable;
* any argument that also works in B.

It must use the **analytic or topological** nature of ℂ, or a **failure of EAC** in ℂ (see §2).

## 3b. A third barrier: complex powers are quasiminimal

Gallinaro–Kirby, *Quasiminimality of complex powers* (Forum Math. Sigma 2024, arXiv:2304.06450),
prove unconditionally that ⟨ℂ; +, ·, (Γ_λ)_{λ∈ℂ}⟩ is quasiminimal, where Γ_λ is the graph of
w ↦ w^λ. In fact they prove it for Zilber's two-sorted exponential-sums language. So **a
counterexample must use exp beyond complex powers**: exp of products of variables (e^{xy}),
iterated exp (e^{e^y}), or equations identifying exp's domain with the field (e^y = y·x).

## 4. Formula shapes a witness cannot have

| Shape of φ(x) | Countable or co-countable? | Source |
|---|---|---|
| quantifier-free | yes | **Lean**: `CExp.countableOrCocountable_of_isQF` |
| ∀ȳ (t₁(x,ȳ) = t₂(x,ȳ)) | yes | **Lean**: `CExp.countableOrCocountable_forall_eq` |
| ∃ȳ (t(x,ȳ) = 0) | yes | Boxall, arXiv:1608.06400, Thm 1.3, via Henson–Rubel (Nevanlinna theory); not formalized |
| ∃y (t₁ = 0 ∧ … ∧ t_k = 0), one variable, any terms | yes | **Theorem B** in `ATTEMPTS.md` (Round 2), via Ax + Boxall; paper proof |
| ∃y ψ, one variable, polynomial exponents (e.g. e^{xy}), any QF ψ | yes, modulo uniform Ax–Schanuel | **Theorem B2** in `ATTEMPTS.md` (sketch) |
| ∃y ψ, one variable, inequations no faster than equations | yes, modulo weak CIT + Cartan/Ru–Stoll | **Theorem C** in `ATTEMPTS.md` (Round 3, sketch) |
| ∀y∃z (t = 0) | reduces to one variable, modulo a uniform identity theorem | `ATTEMPTS.md` Round 3 |

Over ℂ, a disjunction of equations is one equation (t₁t₂ = 0), and a conjunction of inequations is
one inequation (t₁t₂ ≠ 0). So every ∃ȳ ψ with ψ quantifier-free is a finite union of sets
∃ȳ (t₁ = 0 ∧ … ∧ t_k = 0 ∧ s ≠ 0). The shapes not covered by the table are:

> **∃ȳ (t₁ = 0 ∧ t₂ = 0)** and **∃ȳ (t₁ = 0 ∧ s ≠ 0)** (the latter is ∃ȳ,z (t₁ = 0 ∧ z·s = 1)),

their negations, and formulas with quantifier alternation. A witness must have at least this
complexity.

## 5. What an *existential* witness would look like (steps 4–5 and the escape lemma are formalized)

Let E = {x : ∃ȳ ψ(x,ȳ)} with ψ quantifier-free.

1. The solution set of ψ is a finite union of sets Z ∖ W, where Z and W are analytic subsets of
   ℂ^{1+m}.
2. Z has countably many irreducible components. On the regular part of each component, the
   projection to x is either constant or an open map. Recurse on the singular locus by dimension.
3. Hence **E = U ∪ N, with U open and N countable.**
4. Suppose U is nonempty and ∂U is countable. The complement of a countable closed set in ℂ is
   connected, so ℂ ∖ cl(U) = ∅. Then ℂ ∖ U = ∂U is countable, so E is co-countable.
5. **Hence E is a witness iff U ≠ ∅ and ∂U is uncountable.** (Then ∂U ∖ N lies in ℂ ∖ E and is
   uncountable.)

6. **Escape.** After Rabinowitsch's trick (h ≠ 0 ⟺ ∃w h·w = 1) the solution set is closed. So at
   every point of ∂U ∖ N, solutions over nearby x leave every compact set (tube lemma). A witness
   therefore has **uncountably many escape points**.

Steps 4–6 are proved in Lean (`CExp/Shape.lean`); steps 1–3 enter as the hypothesis E = U ∪ N.

So an existential witness amounts to an exponential-analytic set, cut out by a *system* (one
equation is excluded by Boxall), whose projection has an **uncountable natural boundary**. This is
a Picard-type failure. It is exactly what Wilkie's analytic-continuation conjecture (mentioned in
Boxall's introduction) predicts cannot happen.

## 6. Candidate witnesses (Lean: each one refutes quasiminimality)

`CExp.not_quasiminimal_of_definable_*` covers:

| Candidate set | How it refutes quasiminimality (Lean) |
|---|---|
| ℝ | directly |
| iℝ | gives ℝ = −i·(iℝ) |
| S¹ | gives iℝ = exp⁻¹(S¹) |
| the graph of conjugation | gives ℝ as its fixed points |
| the open upper half-plane | directly |
| the open unit disc | directly |

Each transfer is a term-substitution lemma (`definable₁_preimage_term`, `definable₂_diag`).

Some consequences if ℝ were definable over ā. These are standard, but **not** formalized, and the
open-problem status in the second point is from memory, not checked here:

* With ℤ already definable, ℂ_exp would define every projective subset of ℝⁿ, i.e. it would
  interpret second-order arithmetic.
* Every automorphism of ℂ_exp fixing ā would preserve ℝ, hence be id or conjugation. To my
  knowledge it is open whether ℂ_exp has any automorphisms other than these two. (If ℂ_exp ≅ B,
  it has 2^(2^ℵ₀) of them.) So defining ℝ would need ℂ_exp to be "rigid", which is consistent
  with current knowledge but goes against Zilber's picture.

## 7. Unconditional "negative" result (Lean)

`CExp.not_minimal`: **ℂ_exp is not minimal.** `CExp.int_definable` shows ℤ is ∅-definable by
`∀y (exp y = 1 → exp(x·y) = 1)`, using ker(exp) = 2πiℤ. ℤ is infinite and co-infinite. So
"countable / co-countable" is the strongest tameness one could hope for.

## 8. If someone wants to keep attacking

The only routes I can see are both against all current evidence:

1. Build uncountably many free rotund V (n ≥ 3, outside the known classes in §2) with no exponential
   point. This needs a new obstruction to solvability beyond freeness and rotundity, i.e. a
   counterexample to EAC.
2. Find a system t₁ = t₂ = 0 whose solution-curve component has an x-projection with an uncountable
   natural boundary (§5), i.e. a counterexample to Wilkie's analytic-continuation conjecture.

Both are major open problems that experts expect to go the other way.

---

## Lean formalization: files and theorems

Project: `lakefile.toml` requires Mathlib at commit
`ee8bf7144749265c91b95776bddb293adb97d9f8`, with toolchain `leanprover/lean4:v4.38.0-rc2`.
Build with `lake exe cache get && lake build`.

**`CExp/Basic.lean`**

* Language `L = {0, 1, −, exp, +, ·}`, with `ℂ` as an `L`-structure.
* Definitions `Quasiminimal` and `Minimal`, both with parameters from all of ℂ.
* `not_quasiminimal_iff`
* `int_definable`, `not_minimal`
* `definable₁_preimage_term`, `definable₂_diag`
* `not_quasiminimal_of_definable_reals`, `…_imagAxis`, `…_unitCircle`, `…_conj`,
  `…_upperHalfPlane`, `…_unitDisc`
* `definable_reals_of_imagAxis`, `definable_imagAxis_of_unitCircle`

**`CExp/QF.lean`**

* `differentiable_realize`: terms with parameters are entire functions.
* `continuous_realize`: terms are jointly continuous.
* `countableOrCocountable_zeros`: the zero set of an entire function is countable or all of ℂ.
* `countableOrCocountable_of_isQF`, `countable_or_cocountable_of_qf_definable`
* `countableOrCocountable_forall_eq`

**`CExp/Choice.lean`** (added in the follow-up campaign)

* `not_quasiminimal_of_cover`: the counting criterion.
* `not_quasiminimal_of_definable_sqrt`: a definable square-root function refutes quasiminimality.
* `not_quasiminimal_of_definable_log`: a definable branch of log refutes it.
* `not_quasiminimal_of_fundamental_domain`: so does a definable fundamental domain for a
  translation.
* `not_quasiminimal_of_open`, `not_quasiminimal_of_open₂`: so does a definable subset of ℂ or ℂ²
  such that it and its complement both have interior (the Fatou–Bieberbach form).
* `countableOrCocountable_quantify_countable`: quantifiers over countable sets (ℤ, ℚ, ℚ(i))
  preserve countable/co-countable.
* `definable₂_subst`, `definable_ne_zero`, `not_countable_of_interior_nonempty`

**`CExp/Shape.lean`** (Round 4)

* `compl_countable_of_frontier_countable`: an open nonempty U ⊆ ℂ with countable frontier has
  countable complement (the complement of a countable set in ℂ is path-connected).
* `witness_iff_frontier`: U ∪ N (U open, N countable) is neither countable nor co-countable iff
  U ≠ ∅ and ∂U is uncountable.
* `countableOrCocountable_of_frontier_countable`
* `escape`: if x₀ is not in the projection of a closed X ⊆ ℂ × E, fibres near x₀ avoid each compact K.
* `uncountable_escape_points`: a witness of shape π(X) = U ∪ N (X closed) has uncountably many
  points of cl π(X) ∖ π(X), i.e. uncountably many escape points.

**`CExp/Injection.lean`** (Round 6)

* `not_quasiminimal_of_disjoint`: a definable uncountable set disjoint from an uncountable set
  refutes quasiminimality.
* `not_quasiminimal_of_injective₂`: a definable injection ℂ² → ℂ (graph definable in ℂ³) refutes
  quasiminimality.

## Sources

* M. Bays, J. Kirby, *Pseudo-exponential maps, variants, and quasiminimality*, ANT 12 (2018),
  arXiv:1512.04262. Thm 1.5, Def 10.3, Thm 11.6, Cor 11.8, Thm 11.9, Remark 11.10.
* G. Boxall, *A special case of quasiminimality*, arXiv:1608.06400 (2016). Thm 1.2–1.4.
* V. Aslanyan, F. Gallinaro, *Exponential sums equations and the Exponential Closedness conjecture*,
  arXiv:2409.12860. Conj 3.4, Thms 3.6–3.9.
* F. Gallinaro, J. Kirby, *Quasiminimality of complex powers*, Forum Math. Sigma (2024),
  arXiv:2304.06450.
* J. Kirby, *Around Zilber's quasiminimality conjecture*, arXiv:2306.05811 (survey).
* M. Bays, J. Kirby, *Excellence and uncountable categoricity of Zilber's exponential fields*,
  arXiv:1305.0493.
* C. W. Henson, L. A. Rubel, Trans. AMS 282 (1984). Brownawell–Masser, J. LMS 95 (2017).
  Mantova–Masser, Proc. LMS (to appear). Gallinaro, Selecta Math. 29 (2023). Marker, JSL 71 (2006).
  Zilber, APAL 132 (2005).
