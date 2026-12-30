# What is machine-checked, step by step (N = 2 argument)

Everything in `CexpQM/` builds with `lake build`. It contains no `sorry` and uses only the axioms
`propext`, `Classical.choice` and `Quot.sound`.

| Step of the N = 2 argument | Where | Lean status |
|---|---|---|
| Quantifier-free and Boxall-type definable sets are countable or co-countable | `Basic.lean` | **done** (Boxall's step is conditional on the Henson–Rubel factorisation, stated as a hypothesis) |
| Component-Lemma tools (segment continuation, Borel ⇒ finiteness) | `Components.lean` | **done** (Borel's theorem stated as a hypothesis) |
| z, e^z algebraically independent; exp-generic points exist in uncountable sets (T5) | `ExpGeneric.lean` | **done** |
| log is transcendental (the no-cancellation step, one-variable Ostrowski–Rosenlicht) | `LogTranscendence.lean` | **done** |
| Speed criterion: linear speed ⇒ no escape | `Speed.lean` | **done** |
| Confinement (`BADPOINT.md` §4): linear speed off a separated set ⇒ no escape | `Confinement.lean` | **done** |
| Slope-0 wall: bad discs of e^{lx} ↔ a separated lattice in the x-plane | `Link.lean` | **done** |
| **Assembly** (`BADPOINT.md` §5): linear speed off finitely many excluded points on finitely many walls h = x^k e^{lx} ⇒ no escape | `Assembly.lean` (`not_tendsto_of_linear_speed_off_walls`) | **done**. No inverse-function theorem is needed: a dichotomy lemma shows that bad points cluster into η-clumps that are 13η apart |
| Speed Lemma, corner charts (`BADPOINT.md` §3(a)): shift lemma, speed from domination | `ShiftLemma.lean` | **done** (the algebra). The analytic input (monomialisation) is Lemma G |
| Speed Lemma, wall charts (`BADPOINT.md` §3(b)) | `LogTranscendence.lean` for β ≠ 1 | partly: the β = 1 residue argument on a Riemann surface is not formalised |
| N ≥ 3 interface: potential form (QWACP ⇒ WACP) and the gluing estimate (`NGEQ3.md` §7) | `Potential.lean` | **done** (abstract; for N ≥ 3 the potentials it calls for do not exist in general, by Theorem SP of `WACP_FAILS.md`) |
| Pinning ⇒ no escape: a continuous path that is always ε-close to a 3ε-separated set stays near one point (`PINNING.md` §2) | `Pinning.lean` | **done** |
| Tight gluing around a moving cluster centre (`PINNING.md` §6) | `MovingCenter.lean` (`mcG_hasDerivWithinAt_bound`, `abs_mcG_sub_log_le`) | **done** (the local estimate; the Cluster Speed Hypothesis it needs is false for N ≥ 3, by Theorem SP of `WACP_FAILS.md`) |
| Lemma G: uniform toroidal / Puiseux asymptotics at infinity | written out in `LEMMA_G.md` | **out of reach** for Lean: Mathlib has no Newton–Puiseux theory over function fields, no Abhyankar lemma, no toroidal geometry |
| Steps 1–3 of `N2_WACP.md` (valuation arguments in an ultrapower) | — | **out of reach**: needs the Abhyankar valuation inequality, ultrapowers of valued fields, Wilkie's lemma |
| Weak Schanuel (Kirby, from Ax's theorem); LD/D̃-genericity | — | **out of reach**: Ax's theorem is not in Mathlib |
| Wilkie's Theorems 1–3 (WACP ⇒ quasiminimality) | — | out of reach (o-minimality of R^RE_K, analytic continuation machinery) |

**Summary.** Everything in the N = 2 chain *downstream* of "linear speed on 𝓡_δ" is formalised: the
speed criterion, confinement, the passage from h-discs to x-balls over all walls, the algebra
of the shift lemma, and the transcendence facts used. So the formal statement
`not_tendsto_of_linear_speed_off_walls` is exactly the interface that Lemma G and the Speed Lemma
must feed. The deep inputs are not: resolution and
asymptotics at infinity, valuation theory, and Ax's theorem. Formalising those would be a
large multi-person project, each of them a substantial Mathlib development on its own.
