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

---

## 2. Route A, real-part regime

**What was checked, step by step:**
* `GOOD_FANS.md` §§1–5c: Lemma W⇒I (all four steps, openness, and the refinement/Fubini step),
  Theorem G, Proposition C, Lemma D, Theorem P♭, Lemma T, Theorem Q, Corollary QM, Theorem SW
  and Corollary W;
* `RI_DIM2.md`: Lemmas T (Hopf torsion), B, L and S, Theorems A and B, and Lemma F;
* `RI_HIGHER.md`: Lemma J, Corollary J and Theorem MA, with its support lemma;
* `RI_NONCI.md`: Lemma N, Lemma Cyl, Theorem P and Theorem P♯;
* `LOW_PROJECTION.md`: Lemma O and Theorems RB and OD.

Each was tested against counterexamples, by hand or numerically.

**Survived as written.** The following are correct, and every hypothesis is used:
* Theorem A (Hopf torsion against positive linking; it needs n ≥ 4 so that the
  (n − 3)-cycle c_P is null-homologous in S^{n−1});
* Lemmas B, L and S, and Theorem B;
* Lemma J, Corollary J and Theorem MA;
* Lemma N and Lemma Cyl;
* Proposition C;
* Lemma W⇒I, including the openness claim and the Fubini over H_σ-orbits: B_σ meets every orbit
  in a locally null, hence null, set, and B_σ is semialgebraic;
* Theorem G (modulo Theorem E_m, §3);
* Lemma D and Theorem P♭;
* Theorem Q (it uses Lemma T for a single closed S, where Chern–Levine–Nirenberg does apply);
* Lemma O and Theorems RB and OD.

The k = 1 base case of the sweep is also correct.

**The known corrected error ("no real points ⇒ dim ≤ n/2").** I searched every note for places
where this assumption entered silently. It did not enter any proof. It survives only as a
*restriction of scope*: Theorem SW and Corollary W are stated for k ≤ n/2, and the restriction is
not used (#A3). Theorem MA, Lemma O and Theorem RB do not use it, as `RI_HIGHER.md` §2 already
notes. "C ∩ C̄ = {0}", which is generic only for k ≤ n/2, is used only in Theorems OD and C, both
of which assume k = n/2.

| ID | Location | Severity | What is wrong | Resolution |
|---|---|---|---|---|
| A1 | `GOOD_FANS.md` §5b, Lemma T, exceptional set | **gap** | The count "a non-biholomorphic point imposes 2 real conditions on π_τ∘A" is false. Over a conic cell τ, at points η with Re η ∈ T_ηC (equivalently η̄ ∈ T_ηC), the condition det(B_ℂ\|_{T_ηC}) = 0 holds **identically** on {B : B Re η = 0}: it imposes 0 conditions, not 2. This locus N contains every point whose tangent space is a complexified real subspace, which was the suspected case, and more. At points where T_ηC contains a real vector the condition can impose just 1. Explicit example: C = {(z₁²+z₂²)² + z₃⁴ + z₄⁴ + ε(z₃z₁³+z₄z₂³) = 0, z₂z₃ = z₁z₄} has no real points and is smooth at η = (1, i, 0, 0), with T_ηC = span_ℂ(e₁, e₂). The determinant vanishes for all 1000 random B with B e₁ = 0, and is non-zero at a generic point (`num/review/lemmaT_vacuous_point.py`) | **Fixed.** New lemma: N has empty interior in C_reg, so dim N ≤ 2k − 1. Proof: otherwise i·Im ζ is tangent to C₁,reg; its flow x + iy ↦ x + isy, as s → 0, produces a real point of C. A stratified incidence count then gives dim I ≤ nk + k − 1, hence dim E ≤ k − 1 for a.e. A, which is the claimed bound. Do such points carry mass? No: with dim E ≤ k − 1 the Chern–Levine–Nirenberg and covering estimate applies unchanged. The fourth piece of E (non-submersion over maximal cells) is not needed at all. The count does not use 2k ≤ n. Lemma T: [P*] → [P] |
| A2 | `GOOD_FANS.md` §5c, Theorem SW, item 4 and Conclusion | **gap** | "Exceptional sets carry no mass, as in Lemma T" does not apply literally. Chern–Levine–Nirenberg needs a closed current and a psh potential, but the sheet currents S_σ are not closed. Near cells of codimension ≥ 2 the functions u_σ need not glue, because sheets of one star can cross arbitrarily close when span σ₁ + span σ₂ = ℝⁿ. So a priori μ = Σ dd^c(u_σS_σ) is only a distribution near E, and a part supported on E is not excluded. For the same reason, the use of Lemma N at the origin is not justified | **Fixed.** At each point the sheets are grouped by the preimages a_j ∈ F of π(x₀); π\|_F is finite-to-one because w ∉ span σ. Each group is closed (balancing of star_F(τ_j)) and has a common value \|s_j\| of the u_σ at the centre. Subtracting it gives \|⟨μ, χ⟩\| ≤ C r^k on adapted balls. A covering by O(r^{1−k} log 1/r) adapted balls shows that μ minus the explicit crease measure vanishes. The same holds for μ_r and at the origin |
| A2′ | `GOOD_FANS.md` §5c, "Lemma J goes through verbatim" | — (check) | This was the specific question: does the integration by parts survive, including the boundary terms at faces? | **Confirmed**, given #A2. Steps 1 and 2 of Lemma J use only ⟨μ_r, χ⟩ = ⟨μ, χ⟩ (dd^c χ lives where u_σ > r), μ_r ≥ 0, compact support of Σ(max(u_σ,r) − u_σ)S_σ, and termwise positivity. The face boundary terms of the individual S_σ never appear on their own: they are inside the local computation of μ, μ_r (the grouping at faces, where the divisor weight of the glued sheet coordinate is −μ_{σ₀}(Σ m_σv_σ) = 0, and at crossings each sheet is closed by itself). Written out in the note |
| A3 | `GOOD_FANS.md` Theorem SW, Corollary W; `ROADMAP.md` §4.4, §4.5, §7.1 A3 | minor (scope) | Theorem SW and Corollary W are restricted to k ≤ n/2, and ROADMAP A3 asks for the count to be redone for 2k > n. With #A1 and #A2, no step uses 2k ≤ n: the count is uniform in k; for a.e. A the fibres of π_{σ+ℝw}\|_{AC} are curves for every k; crossings are handled sheet by sheet. The induction ends at (n − k + 2, 2), where Theorem A needs n − k + 2 ≥ 4 | **Extended**: Corollary W for 2 ≤ k ≤ n − 2, with k = n − 1 by Theorem RB. So weak RI holds for every codimension. New in review, [P]; it needs an independent check like the rest of §5c. ROADMAP A3 updated |
| A5 | `LOW_PROJECTION.md` Corollary OD | minor | "The hypothesis of Theorem R(ii) holds on every maximal cone" needs C_X ∩ span_ℂ σ = {0}; otherwise C → ℂⁿ/span_ℂσ need not be finite or dominant. Counterexample: C = span_ℂ((1+i,1,1,1), ξ) with generic ξ (odd degree 1, C ∩ C̄ = 0), and σ with span σ = span(𝟙, e₁) | **Fixed**: hypothesis added to the statement. It holds after a generic real linear change of coordinates |
| A8 | `ROADMAP.md` §7.4 | minor | "Such a V would need either a non-good fan … or a degenerate contact" forgets Zariski density. Theorem G gives infinitely many exponential points, not Zariski-dense ones, and density is not proved for dim W ≥ 2 (#A7, A8 of §7) | **Fixed** in ROADMAP §7.4 |
| A9 | `RI_DIM2.md` §5, (G) generic | — | "(G) is generic" is labelled a sketch in the note | Agreed; no change |

**Status after review.**
* Lemma T [P].
* Theorem SW and Corollary W [P], now for 2 ≤ k ≤ n − 2.
* Theorem W, the ROADMAP's name for Corollary W: [P] for every 1 ≤ k ≤ n − 1.
* All other results listed above unchanged.
