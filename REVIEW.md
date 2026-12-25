# Referee report

This is a referee pass over the whole repository. It was made as a skeptical expert check of
the proofs, the Lean code, the literature claims and the numerics. Each issue has:
* an ID;
* a location;
* a severity: **fatal** (the claim is false), **gap** (the proof is incomplete), **minor** (a
  fixable imprecision) or **cosmetic**;
* a description and a resolution: fixed (and how), downgraded, or open.

Every repair is also marked in the note itself, as *"Revised in review, REVIEW.md #…"*.
Superseded text is struck through, not deleted. Scripts that support a finding are in
`combined/num/review/`, each with its output.

**The conjecture remains open.** Nothing in this review proves or refutes it, or refutes EAC.

## Summary

*(Filled in at the end of the review; see the last section.)*

---

## 1. Lean (`lean/`)

**What was done.**
* Built the project with the pinned toolchain `leanprover/lean4:v4.38.0-rc2` and Mathlib
  `ee8bf71`: `lake exe cache get && lake build`. The build succeeds (18503 jobs). The only
  warnings are deprecations and "module system" notices.
* Searched for `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`
  and `opaque`. None occur.
* Collected the axioms of every theorem and definition in `CexpQM.*`, `CExp.*` and
  `Combined.*`, 336 declarations, with a meta-program
  (`combined/num/review/AxiomCheck.lean`, output in `AxiomCheck.out`). All use only `propext`,
  `Classical.choice` and `Quot.sound`. A deliberate `sorry` in the same file is reported as
  `sorryAx`, so the check is live. The file also runs `#print axioms` on the 26 main theorems
  named in the notes.
* Read every statement and compared it with what the notes claim.

**Findings.** The statements say what the notes claim. Analytic inputs are explicit hypotheses
(`Prop`s), never axioms:
* `HensonRubelBoxall`, in `boxall`;
* `BorelTheorem`, in `zeroFree_fibres_finite`;
* the Speed Lemma, as the linear-speed hypothesis of the confinement and assembly theorems;
* WACP, as `NoEscapeOff` in the Bridge.

The one way a hypothesis can make a theorem vacuous is by being false. So the two published
theorems used as hypotheses were checked against their sources:

| ID | Location | Severity | Finding | Resolution |
|---|---|---|---|---|
| L1 | `CexpQM/Basic.lean`, `HensonRubelBoxall` | — (check) | The hypothesis quantifies over all constant types β and requires the exponent s to use **the same constants** as t. This is exactly Boxall's Thm 1.2 (arXiv:1608.06400v1): for t ∈ Σ_A without zeros, t = c·exp(s) with s ∈ Σ_A and c ∈ ℂ. Boxall proves it by re-reading Henson–Rubel's proof of their Thm 5.4. The "same constants" clause is essential: it makes the union over Q in `boxall` countable. The language matches ({+, ·, exp} and constants, with no 0, 1 or subtraction unless they are constants) | Faithful. `boxall` is not vacuous, given Boxall's published theorem |
| L2 | `CexpQM/Components.lean`, `BorelTheorem` | — (check) | It states that pairwise non-proportional zero-free entire functions are linearly independent over ℂ. This follows from Borel's theorem on sums of units (the partition into classes of proportional units, each class summing to 0) | Faithful |
| L3 | `Combined/Bridge.lean`, `NoEscapeOff` | — (check) | No escape is required along **every** segment that misses the countable set N. This matches Wilkie's WACP for n = 1. There a segment λ_{a,ω} is generic on [0, 1] iff every point of it is LD-generic, i.e. avoids the countable set LD(∅) (Wilkie, arXiv:2306.14562, p. 6 and Def. 4). The parameters of f must be put into Wilkie's countable field E₀ = K[i]; see #F1 | Faithful, given #F1 |
| L4 | `CexpQM/Confinement.lean`, `Assembly.lean` | — (check) | The statements were checked by hand, since they carry the N = 2 analytic argument. The Lyapunov-function proof is correct: the bump makes V constant on the ε-discs, and the 6ε-separation keeps the annuli disjoint. The Assembly hypothesis `hwall` excludes walls with proportional but unequal exponents (k, l) and (2k, 2l). That costs nothing, since such walls can be merged into one primitive wall with more excluded values | Faithful |
| L5 | `README.md`, `proof_side/README.md` | cosmetic | `README.md` gives Mathlib `ee8bf71` (correct, as in `lake-manifest.json`). `proof_side/README.md` says "Mathlib master (Dec 2026)" | Left as is; the manifest is authoritative |

**Conclusion.** The [L] labels are justified. Every [L] statement is non-vacuous and says what
the notes claim, provided the stated hypotheses (published theorems, or the project's own
open steps) hold.
