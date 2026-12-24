# Toward quasiminimality of ℂ_exp: what is proved, what is formalised, where the gap is

**Latest.** The N = 2 chain downstream of the Speed Lemma is now fully machine-checked.
`CexpQM/Assembly.lean` proves: linear speed off finitely many excluded points on finitely many walls
h = x^k e^{lx} implies no escape. `CexpQM/ShiftLemma.lean` proves the algebra of the corner-chart
Speed Lemma. `LEMMA_G.md` writes out Lemma G (toroidal asymptotics) in full, and records two
corrections to `BADPOINT.md`. See `FORMAL_STATUS.md` for the step-by-step status, and `NGEQ3.md`
for N ≥ 3 (no proof there). `PINNING.md` adds a conservation-law view: a machine-checked
pinning lemma, a pinning proof of N = 1, and a reformulation of the N ≥ 3 core as an algebraic
hypothesis about initial forms. Steps 1–3 of `N2_WACP.md` were re-checked against Wilkie's paper. `PINNING.md` §6 and
`CexpQM/MovingCenter.lean` remove the N ≥ 3 gluing obstruction, using potentials centred on moving
cluster centres. The open core is now the Cluster Speed Hypothesis. Nothing here proves Zilber's conjecture.

**Claim:** every subset of ℂ definable with parameters in ℂ_exp = (ℂ; +, ·, exp) is countable
or co-countable. This is Zilber's quasiminimality conjecture (1997). It is **still open**. As of
Kirby's 2023 survey and Wilkie's 2024 paper, nobody has an unconditional proof, and this project
does not contain one.

**Update:** see `PROOF_ATTEMPT.md` for a new partial result (Theorem N: one existential
quantifier over an arbitrary quantifier-free matrix, for three classes of "anchor" equations)
and its Lean support in `CexpQM/Components.lean`. See `N2_WACP.md` for an attack on Wilkie's
WACP for N = 2. It reduces the problem to one "locked oscillatory" case, which remains open.
Its Lean support is `CexpQM/ExpGeneric.lean`. `LOCKING.md` adds a speed method: a short new proof
of Wilkie's N = 1 case, and a reduction of the open N = 2 case to a local Bad-point Lemma.
Its Lean support is `CexpQM/Speed.lean`. `BADPOINT.md` proposes a proof of that lemma, and of the
whole residual case, which would give WACP(N = 2). It is unverified, and it depends on a
sketched uniform-asymptotics lemma. Its Lean support is `CexpQM/LogTranscendence.lean`.

What this project does:

1. It machine-checks (Lean 4 + Mathlib) every special case of the claim that is known without
   extra assumptions, as far as I could find.
2. It machine-checks Boxall's reduction of one more case to a published analytic theorem.
3. It records exactly what would be needed to finish the proof.

## 1. What is formally verified (`CexpQM/Basic.lean`)

The file has no `sorry` and adds no axioms. `#print axioms` shows only `propext`,
`Classical.choice` and `Quot.sound`.

| Lean name | Statement | Status |
|---|---|---|
| `qf_definable_coCount` | Every **quantifier-free** definable subset of ℂ (any complex parameters) is countable or co-countable. | Fully proved |
| `forall_atomic_coCount` | `{x : ∀ȳ P(x,ȳ) = Q(x,ȳ)}` is countable or co-countable (P, Q terms with parameters). | Fully proved |
| `coCount_forall` | More general: if F(x,y) is entire in x and continuous in y (y in a separable space), then `{x : ∀y F(x,y)=0}` is countable or co-countable. | Fully proved |
| `boxall` | `{x : ∃ȳ P(x,ȳ) = 0}` is countable or co-countable (Boxall 2020, Thm 1.3). | Proved **from** the hypothesis `HensonRubelBoxall` |
| `CoCount.iUnion`, `.iInter`, `.compl`, … | Countable-or-co-countable sets form a σ-algebra. So any countable Boolean combination of the above is again countable or co-countable. | Fully proved |
| `not_countable_and_compl_countable` | The dichotomy is not trivial: ℂ is uncountable. | Fully proved |

`HensonRubelBoxall` is the Henson–Rubel theorem (Trans. AMS 282, 1984, Thm 5.4), in the form
Boxall states it (Q. J. Math. 71, 2020, Thm 1.2):

> if an exponential term t with constants from A defines a zero-free function on ℂᵐ, then
> t = k·exp(s) for some exponential term s with constants from A and some k ∈ ℂ.

It is a published theorem. Its proof uses Nevanlinna theory, which Mathlib does not have, so it
appears as an explicit hypothesis of `boxall`, not as an axiom.

Syntax used: `ETerm α V` (terms over {+, ·, exp} with constants from `α`, variables from `V`)
and `EFormula α n` (full first-order formulas, de Bruijn style). Parameters b₁…bₖ are handled by
taking `α = Fin k`.

### Proof ideas

* **Zero sets.** A term defines an entire function. If its zeros accumulate anywhere, the
  identity theorem forces it to be ≡ 0. Otherwise the zero set is discrete in ℂ, hence
  countable.
* **Quantifier-free.** Induct on the formula. Atoms `s = t` define zero sets of the entire
  function `s − t`. Boolean connectives preserve "countable or co-countable".
* **∀-atomic.** By continuity, `∀ȳ ∈ ℂᵐ` can be replaced by `∀ȳ ∈ D` for a countable dense
  set D. That turns the set into a countable intersection of zero sets.
* **∃-atomic (Boxall).** Fix x. P(x,·) has no zero iff (Henson–Rubel)
  P(x,ȳ) = k·exp(s(ȳ)), where s is a term whose constants come from the parameters and x.
  Replace the constant x by the variable x to get a term Q(x,ȳ), which ranges over a
  **countable** set. Then
  `{x : ¬∃ȳ P=0} = ⋃_Q {x : P(x,0) ≠ 0 ∧ ∀ȳ P(x,ȳ)e^{Q(x,0)} − P(x,0)e^{Q(x,ȳ)} = 0}`,
  a countable union of sets already handled.

## 2. Why this does not settle the conjecture

The methods above stop at **one** existential block followed by **one** equation. The two
points below are heuristics I worked out; they are not formalised.
* A system ∃ȳ (P₁ = 0 ∧ P₂ = 0) would need a "Nullstellensatz" certificate for having no common
  zero. The natural certificates leave the class of exponential terms. Example: y and eʸ−2 have
  no common zero, and the obvious certificate ((eʸ−1)/y)·y − (eʸ−2) = 1 uses (eʸ−1)/y. That
  function is entire, but it is not an exponential term.
* A single equation apparently cannot encode a system. Suppose ∃w E(u,v,w)=0 held exactly when
  u=v=0. Hurwitz plus Henson–Rubel would push the analytic set {E(u,v,0)=0} ⊂ ℂ² down to the
  single point (0,0). A zero set in ℂ² is never an isolated point.
* This is not a general property of entire functions. Wilkie (2024, citing Alexander 1975)
  notes an entire F: ℂ² → ℂ with π₁(Z(F)) and its complement both uncountable. Any full proof
  must use the special structure of exp.

## 3. The known routes to a full proof, and the exact missing piece

1. **Bays–Kirby (Algebra & Number Theory 12, 2018, Thm 1.5):**
   *If ℂ_exp is exponentially-algebraically closed (EAC), then it is quasiminimal (indeed QME).*
   This needs no Schanuel conjecture. EAC says: for every free and rotund algebraic variety
   V ⊆ ℂⁿ × (ℂ*)ⁿ there is z̄ with (z̄, exp z̄) ∈ V. Known cases:
   * n = 1: Marker 2006.
   * n = 2: Mantova–Masser, unpublished.
   * V projecting dominantly onto ℂⁿ: Brownawell–Masser 2017; see also D'Aquino–Fornasiero–Terzo
     2018 and Aslanyan–Kirby–Mantova 2022.
   * The "complex powers" case V = L × W with L linear: Gallinaro 2022. Combined with Gallinaro–Kirby
     2024, this gives quasiminimality of ℂ with all complex powers.
   * The general case is open. **Proving EAC proves the conjecture.**
2. **Wilkie (Model Theory 3, 2024):** *if the exponential-polynomial rings have the
   Weak Analytic Continuation Property (WACP), then ℂ_exp is quasiminimal (even for L_{∞,ω}).*
   WACP says: along a generic line, a branch of non-singular zeros of an exponential-polynomial
   system cannot escape to ∞ at a finite time. Wilkie proves this for N = 1 and for "diagonal"
   systems (using the valuation inequality). **The general N-equation case is the missing
   piece.**

Both routes need the same thing: control of solutions of *systems* of exponential equations.
Either show they exist (EAC), or show they cannot escape to infinity along generic paths (WACP).
That is exactly the step that one-equation methods like Boxall's cannot reach.

## Building

```
lake build                      # Lean toolchain v4.38.0-rc2, Mathlib master (Dec 2026)
lake env lean CexpQM/Basic.lean
```

## Sources
* J. Kirby, *Around Zilber's quasiminimality conjecture*, arXiv:2306.05811.
* A. J. Wilkie, *Analytic continuation and Zilber's quasiminimality conjecture*, arXiv:2306.14562 (Model Theory 3(2), 2024).
* G. Boxall, *A special case of quasiminimality for the complex exponential field*, arXiv:1608.06400 (Q. J. Math. 2020).
* M. Bays, J. Kirby, *Pseudo-exponential maps, variants, and quasiminimality*, arXiv:1512.04262 (ANT 2018).
* C. W. Henson, L. A. Rubel, *Some applications of Nevanlinna theory to mathematical logic*, Trans. AMS 282 (1984).
