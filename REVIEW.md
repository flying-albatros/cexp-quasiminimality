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

**Checked.** Every proof the ROADMAP relies on was re-derived and tested against attempted
counterexamples:
* route A's real-part regime (§2) and its existence engine and Kronecker regime (§3);
* route B's N = 2 chain (§4);
* the Bridge and the two fragments (§5).

In addition:
* the Lean project was built and its axioms audited (§1);
* the cited theorems were compared with the papers (§6);
* the numerics behind the ROADMAP were re-run (§7).

**Survived as written.** These are correct, and every hypothesis is used:
* *Route A:* Theorem E and Corollary D′; Theorems GER and E_m; Lemma O; Theorems R, RB and OD
  (OD after #A5); Lemma W⇒I; Theorem G (modulo E_m); Proposition C; Theorem A and its lemmas;
  Lemmas N, Cyl and J; Theorem MA; Theorems P♭ and Q.
* *Kronecker regime:* Lemma R; Theorems K, P, P′, Z_K and Z_E; Theorems GK, GK2 and GK3; Lemma
  H_e; Theorem Z_GK1.
* *Route B:* the Speed Lemma as assembled in `LEMMA_G.md` §6; Confinement and Assembly; the
  N = 1 speed proof; `PINNING.md`; the frozen-value lemma.
* *Bridge:* the Bridge Theorem and Corollary 1.
* *Lean:* every [L] statement. It is non-vacuous, and its hypotheses are published theorems
  (Henson–Rubel in Boxall's form, Borel) or the project's own open steps, stated as hypotheses.
  336 declarations use only `propext`, `Classical.choice` and `Quot.sound`.
* *Numerics:* every committed output was reproduced byte for byte.

**Repaired.** Each repair is marked in the note:
* **Two gaps in the newest step of route A.**
  * Lemma T's incidence count was false (#A1). At points with Re η ∈ T_ηC the
    non-biholomorphy condition is vacuous. These include all points with a complexified-real
    tangent space, and an explicit example is in `combined/num/review/`. A new lemma bounds that
    locus by 2k − 1, and the conclusion dim E ≤ k − 1 holds.
  * The sweep's "exceptional sets carry no mass, as in Lemma T" did not apply to the non-closed
    sheet currents (#A2). It is replaced by a grouping argument. Lemma J's use for the sheets was
    then confirmed (#A2′).
* **A small gap in route B:** the β = 1 wall case is now written out (#B3).
* **Minor:** #A4, #A5, #A8, #B1, #B2, #E4, #F2 and #F3. **Cosmetic:** #E5, #N1.

**Downgraded or refuted.**
* **#A6 (false):** the "geometric criterion" of `END_ROUCHE_GENERAL.md` §3(c) is false for
  m ≥ 2, with an explicit linear counterexample. It is struck. No result depended on it.
* **#A7 (gap, downgraded):** Proposition Z (Zariski density at an end) is proved only for m = 0.
  For m ≥ 1 its limit set is too small, and it is now [C]. So Zariski density is proved only for
  products with a curve (Theorem Z_E), and density for dim W ≥ 2 is open. Proposition T is
  restated.

**Status changes.**
* *Upgraded, after the check and repair:*
  * Lemma T: [P*] → [P].
  * Theorem SW and Corollary W, the ROADMAP's Theorem W: [P].
  * WACP for N = 2: "[P], conditional on three unrefereed steps" → [P].
* *Extended (#A3):* the repaired sweep never uses k ≤ n/2. So Corollary W holds for
  2 ≤ k ≤ n − 2, and with Theorem RB weak RI holds in every codimension. This is new in review
  and needs an independent check.
* *Downgraded:* Proposition Z for m ≥ 1: [P] → [C].

**Still open, or needing a specialist.**
* An independent check of `GOOD_FANS.md` §5b–5c, which carries #A1–#A3.
* A check of `LEMMA_G.md` §4 (#B5). Its standard inputs were not re-derived line by line.
* #B4: reconciliation with Wilkie's "immediate" approaches. It is a consistency question; the
  speed proof does not need it.
* Density for dim W ≥ 2 (ROADMAP A8, raised in priority).
* The other ROADMAP §7 items, unchanged in substance: A4–A7, B5–B8 and the Reduction Lemma
  (#F4).
* The theorem numbers cited from Maclagan–Sturmfels (§6; the source was unreachable).
* #F1: WACP is needed over a countable field containing the parameters. This is a matter of
  formulation and is noted in the Bridge.
* Left as is: #A9, #E6, #L5 and #R1.

The conjecture remains open. No step of the review produced a counterexample to EAC or to any
claimed theorem other than those listed under "Downgraded or refuted".

**Index of issues.**

| ID | Where | Severity | Outcome |
|---|---|---|---|
| A1 | `GOOD_FANS.md` Lemma T, incidence count | gap | Fixed |
| A2 | `GOOD_FANS.md` Theorem SW, exceptional sets | gap | Fixed |
| A2′ | `GOOD_FANS.md` Lemma J for sheet currents | check | Confirmed |
| A3 | `GOOD_FANS.md` Theorem SW, Corollary W, range | minor (scope) | Extended to k ≤ n − 2 |
| A4 | ROADMAP §4.1, Theorem E | minor | Fixed |
| A5 | `LOW_PROJECTION.md` Corollary OD | minor | Fixed |
| A6 | `END_ROUCHE_GENERAL.md` §3(c), geometric criterion | fatal (remark only) | Refuted, struck |
| A7 | `END_ROUCHE_GENERAL.md` Propositions Z, T | gap | Z downgraded to [C] for m ≥ 1; T restated |
| A8 | ROADMAP §7.4 | minor | Fixed |
| A9 | `RI_DIM2.md` §5, (G) | — | No change |
| E4 | `GENERAL_V.md` Corollary GK1 | minor | Fixed |
| E5 | `KRONECKER.md` Theorem Z_E | cosmetic | Fixed |
| E6 | `GENERAL_V.md` Theorem GK | cosmetic | No change |
| B1 | `N2_WACP.md` Step 3 | minor | Fixed |
| B2 | `BADPOINT.md` §3 | minor | Fixed |
| B3 | `LOCKING.md` Lemma L, β = 1 | gap (small) | Fixed |
| B4 | `BADPOINT.md` §7, question 3 | — | Open (not needed) |
| B5 | `LEMMA_G.md` §§2–4 | check | Accepted; specialist check advisable |
| B6 | `PINNING.md`, `NGEQ3.md` §7.3 | check | Correct |
| B7 | N ≥ 3 | — | [C], no change |
| F1 | `BRIDGE.md` §1 | minor | Noted |
| F2 | `PROOF_ATTEMPT.md` §2.4, `BRIDGE.md` Corollary 2 | minor | Fixed |
| F3 | `ATTEMPTS.md` Theorem B | minor | Fixed |
| F4 | `BRIDGE.md` §4, Reduction Lemma | — | [C], no change |
| L1–L4 | Lean statements | check | Faithful |
| L5 | READMEs, Mathlib version | cosmetic | No change |
| R1 | `proof_side/README.md`, Mantova–Masser | cosmetic | No change |
| N1 | `END_ROUCHE_GENERAL.md` §3(c), rate | cosmetic | Noted |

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

---

## 3. Route A, existence engine and Kronecker regime

**What was checked:**
* `PROP_D.md`: Theorem E and Corollary D′;
* `END_ROUCHE_GENERAL.md`: GER, E_m, Propositions Z and T, and the transfer of §5;
* `KRONECKER.md`: Lemma R, Theorem K, Lemma H, Corollaries K1 and K2, Theorems P, Z_K, Z_E and P′,
  and the Corollary to Z_K;
* `GENERAL_V.md`: Theorem GK, Corollaries GK1, GK2, D′_gen and GK3, Theorem Z_GK1 and Lemma H_e;
* `LOW_PROJECTION.md`: Lemma O and Theorems R, RB and OD.

**The five specific points.**
* *Tropical sign conventions.* They are consistent. In GER and E_m, σ is a cone of the fan of
  the toric compactification (min convention). The end is u → 0, so Log|s| → −relint σ, the
  amoeba side. The sign condition Re ω₀ < 0 puts Re y = KV·Re ω₀ + O(1) there. Lemma O uses the
  amoeba (max) convention. For products the two are interchangeable, because Re(C) = −Re(C) and
  goodness depends only on Σ ∪ −Σ. Theorem G uses the positive orthant through the symmetry
  (ω, θ) ↦ (−ω, −θ), which is valid because Φ_top is homogeneous.
* *Parametrisation of exp⁻¹(W) at a regular end.* It is correct. Transversality to O_σ makes
  T_pW̄ complementary to {du = 0}, so W̄ is a graph τ = g(u) near p, and
  y = Vw + E log g(e^w) + 2πik. For curves this is the Puiseux form of `PROP_D.md` §2. For schön
  W, every maximal cone of a unimodular fan structure on Trop W gives such ends (Tevelev
  Thm 1.4: every tropical compactification of a schön variety has a smooth multiplication map;
  Hacking §2).
* *"For every x".* In Theorems E, GER, E_m and K, and in GK, x enters only through the
  lower-order error O((1 + |x|)/K). So for each fixed x, all large K work. The claims are correct
  as stated, and the numerics show the predicted delay for large |x|.
* *Isolatedness and multiplicity behind Rouché.*
  * Theorem E: zeros of a non-zero polynomial in one variable.
  * GER and E_m: isolated zeros of holomorphic maps ℂ^n → ℂ^n. The local degree is positive,
    so no simplicity is needed. The perturbation of θ to a rational value also preserves
    isolated zeros.
  * Theorem K: h − h(c̃₀) is non-constant because the v_P span ℝⁿ.
  * GK: étale in (b), or isolated in (b′).
  * The one imprecision is #E4.
* *Zariski density.* Theorems Z_E, Z_K and Z_GK1 are correct. Proposition Z is not (#A7).

| ID | Location | Severity | What is wrong | Resolution |
|---|---|---|---|---|
| A4 | `ROADMAP.md` §4.1, Theorem E as summarised | minor | "Re ω₀ in an open orthant" is taken literally to include mixed-sign orthants. Then Re ζ₀ ∉ ±σ, and the end chart (all u_i → 0) does not apply. `END_ROUCHE_GENERAL.md` states it correctly ("all coordinates negative, or all positive") | **Fixed** in ROADMAP §4.1 |
| A6 | `END_ROUCHE_GENERAL.md` §3(c), "The geometric criterion" | **fatal** (for the remark; nothing depends on it) | "The hypothesis holds if Re: Z(Φ_top) → ℝⁿ hits ±relint σ at a point where it is a submersion", and its corollary "if 2(n − m) ≥ n and Re is onto, every maximal cone qualifies", are false for m ≥ 2. Counterexample: C = span_ℂ(e₁+ie₂, e₃+ie₄) ⊂ ℂ⁴. Re: C → ℝ⁴ is a linear isomorphism, but for span σ = span(e₁, e₂) every fibre C ∩ (ζ + span_ℂσ) is a line. For m = 1 the criterion is correct | **Fixed**: struck out and replaced by the correct isolatedness criterion. No result used it; Corollary OD has its own argument (#A5) |
| A7 | `END_ROUCHE_GENERAL.md` §4, Proposition Z; §5, Proposition T | **gap** (Z, for m ≥ 1); minor (T) | Proposition Z's proof claims the limit points ([Vω₀(θ)+2πiθ], τ₀(θ)) fill an (n − 1)-dimensional set. They do not when m ≥ 1. The map is constant along θ + span σ, because (ω₀ − 2πit, τ₀) solves the system at θ + Vt. So the limit set has dimension ≤ n − m − 1 ≤ n − 2, and the comparison with the points at infinity of a proper subvariety (dimension ≤ n − 2) gives nothing. Proposition T says "for every α outside a real-analytic R", but this must also exclude the K-Zariski-closed set where the end or the root degenerates. Its density clause relied on Proposition Z | **Downgraded**: Proposition Z is [P] for m = 0 and [C] for m ≥ 1. For products with a curve, Theorem Z_E (a different argument) still gives density. Proposition T is restated. ROADMAP §6 already cites only Z_E; SYNTHESIS updated |
| E4 | `GENERAL_V.md` Corollary GK1, rational bullet | minor | "One may take τ₀ smooth and non-critical" can fail in case K2, where the admissible points are finitely many | **Fixed**: replaced by isolatedness (b′). It holds when h is non-constant on the components of T₁ through the point |
| E5 | `KRONECKER.md` Theorem Z_E, step 1 | cosmetic | "w(k) = \|k\|ω₀ + O(1)" holds only for a simple root. The Rouché radius in step 2 needs the usual adaptive choice for a multiple root | **Fixed** (remark added; the proof only uses \|u(k)\| ≤ e^{−c\|k\|}) |
| E6 | `GENERAL_V.md` Theorem GK, step 1 | cosmetic | For linear Φ_k (d_k = 1), x is not divided by K. The equation is then exact, as in `KRONECKER.md`'s remark for d = 1 | No change needed |

**Survived as written.**
* Theorem E and Corollary D′, checked in every step, including the symmetry p_{−θ}(ω) = (−1)^d p_θ(−ω).
* GER, E_m and Lemma R.
* Theorem K, Lemma H and Corollaries K1 and K2.
* Theorem P, including the degree argument R₁ \| m·∇R₁ ⟹ m·∇R₁ ≡ 0 and the countability argument for c/μ.
* Theorems Z_K, Z_E and P′.
* GK and GK2, D′_gen, Lemma H_e (Sturmfels–Tevelev Thm 1.1 is applied correctly) and GK3, with (b′) open as stated.
* Z_GK1. The sentence "the preimage of a Zariski-dense subset of the base is Zariski dense" is true here because the limit points are dense in every (irreducible) fibre.
* The description of Bays–Kirby Def. 11.1 in §5, checked against the paper: see §6 of this report.

---

## 4. Route B (`proof_side/`)

**What was checked:**
* `N2_WACP.md` §§1–2 in full: (T1)–(T7) and Steps 1–5. Steps 1–3 were re-derived line by line,
  against the text of Wilkie (arXiv:2306.14562v1): Def. 4, eq. (15)–(16), the (A)/(B) lemma and
  the N = 1 proof on pp. 18–20.
* `LEMMA_G.md` §§0–6.
* `BADPOINT.md` §§0–5.
* `LOCKING.md` §§1–3, with Lemma L's β = 1 case in detail.
* `PINNING.md`, and `NGEQ3.md` §§4 and 7.3.

**Property 1, Steps 1–3: correct, with one repair (#B1).** In detail:
* **Abhyankar (T2).** trdeg_F̃ H ≤ 2 needs that (W, E) is not on a 3-dimensional component of
  {P₁ = P₂ = 0}. If it were, P₁ and P₂ would share an irreducible factor g vanishing there, and
  then the exponential Jacobian (P_j/g)·(∂_W g + E ∂_E g) would have rank ≤ 1. That
  contradicts det ∂f/∂w ≠ 0. The valuation is trivial on F̃ by (15), and res F̃ = F̃_r.
* **(T3).** Wilkie's (B) has (k, l) ≠ 0 with k ≥ 0. The restriction l ≠ 0 is justified, because
  |φᵏ| → ∞ when l = 0. "Under (A), the valuations are ℚ-independent at every t*" is the
  contrapositive of Wilkie's saturation remark.
* **(T4).** Wilkie's N = 1 proof uses non-singularity only to rule out f ∈ E_n, which genericity
  rules out anyway.
* **t* with prescribed residues.** For a standard sequence t_j → r with g(t_j) → α,
  t* = [t_j] satisfies g(t*) ≈ α. In Step 2(B) the residues c and e^c hold at every t* ≈ r, and
  α comes from the (B) sequence. The (B) sequence can be perturbed off the isolated zeros of the
  real-analytic ε.
* **Weak Schanuel (T6).** Since LD(∅) = D̃(∅) ⊇ ecl(E₀), λ(r) is ecl-generic. The inequality
  then gives ldim(λ(r), c / C₀) = n, so c = q·λ(r) + d with d ∈ C₀. Also
  td(λ(r), e^{λ(r)} / C₀) = 2n, so F̃_r ∩ C₀ = E₀. This gives d ∈ E₀, and e^d ∈ C₀ ∩ F̃_r = E₀.
* **ε-lemma (T7).** It is correct: P(X, e^X) is a non-zero series with Fin-bounded
  coefficients, its first non-zero coefficient is a unit, and transfer gives the expansion in
  ★ℂ.

**Speed Lemma (`BADPOINT.md` §3, `LEMMA_G.md` §§5–6, `LOCKING.md` Lemma L): correct as
assembled in `LEMMA_G.md` §6, with the clarifications #B2 and #B3.**
* *Corner charts.* F₀ = c·m*·U with m* non-constant and |m*| → ∞, because property 1 is
  applied to q(y − ν_B x). The shift lemma (`CexpQM.shift_lemma`) and the monomialisation of
  𝔡F₀ give |𝔡F₀| ≥ (|c′|/2)|M| ≥ c|m*|, and |F_t| ≤ C|m*|. The δ_B log x term only changes 𝔡F
  by the constant δ_B, which is negligible since |m*| → ∞.
* *Wall charts.* 𝔡(c_α(h)x^α) = x^{α+1}D c_α + x^α(α c_α + (k/l)D c_α). The k/x correction
  appears only at the same order as αc_α. At the order where an identity could cancel the
  leading coefficient, the relevant c is constant in h; otherwise a strictly higher order of
  𝔡F is non-zero. So the k/x term vanishes there. The only identities to exclude are:
  * D(c_{β−1} − b″) = −βc_β for β ≠ 1, impossible by log-transcendence (`CexpQM.eq_zero_of_algebraic_affine_log`);
  * c₁ + D(c₀ − log b) = 0 for β = 1. Residues on Σ_ρ at a point over h = 0 give
    c₁ = l·ord_P(b)/e_P ∈ ℚ. Then the next coefficient, at order β′ − 1 with 0 < β′ < 1
    (β′ > 0 by property 1 for q(y − c₁x)), is ≢ 0, again by log-transcendence.

  **This answers `BADPOINT.md` §7, question 2: no other cancellation is possible.** The β = 1
  case is now written out (#B3).

| ID | Location | Severity | What is wrong | Resolution |
|---|---|---|---|---|
| B1 | `N2_WACP.md` Step 3, case ε ≡ 0 | minor | "Eliminating one coordinate leaves g ∈ E_{n+1} ∖ E_n" is false as written when q ∉ ℤⁿ or ψ is not primitive: e^{q·λ} is not an exponential polynomial | **Fixed**: take ψ primitive, change basis unimodularly, rescale λ ↦ λ/D (still D̃-generic) |
| B2 | `BADPOINT.md` §3, first line; §2 "log B has the same form" | minor | "The leading part of F is infinite": F is *constant* on the path. On wall charts log B also contains log b(h), ν_Bx and δ_B log x, which is not "the same form". Both are already corrected in substance in `LEMMA_G.md` §6 (F = F₀ − δ_B log x − log b, with F₀ → ∞ along the path) | **Fixed**: struck through, with a pointer to the correct version. Notation clash: b means both "excluded point" and "leading coefficient of B"; noted |
| B3 | `LOCKING.md` Lemma L, β = 1 | gap (small) | "Redo the computation with (x, y′)" leaves two things implicit: c₁ ∈ ℚ makes c₁ independent of t, so F_t = O(\|x\|^{β′}), which is essential; and F′ = qF, so the redo is a re-bookkeeping of F_x | **Fixed**: written out |
| B4 | `BADPOINT.md` §7, question 3; ROADMAP B4 | — (open) | Reconciliation with Wilkie's "immediate" (rank 1, residue td 0) approaches | Not needed by the speed proof, which is pointwise. Remains a consistency question, [C] |
| B5 | `LEMMA_G.md` §§2–4; §8 risks 1–2 | — (check) | Toric partial compactification, Kummer covers with parameters, meromorphy at the boundary | The structure of the argument was checked: compactness of the closure of {\|u\| ≤ 1/R}, finiteness of the walls (tropical directions of the bad curve and the new rays from monomialisation), uniformity in P through one Θ ≠ 0 with Θ(P(r)) ≠ 0, and the covering by corner charts, wall charts and excluded discs. The standard inputs (π₁ of a punctured bidisc × a ball is ℤ², hence Kummer covers; Riemann extension after monomialising the leading coefficient) are correct in kind but were not re-derived line by line | Accepted as [P]. A specialist's check of §4 is still advisable |
| B6 | `PINNING.md` §3, `NGEQ3.md` §7.3 | — (check) | N = 1 by pinning; Frozen-value Lemma | Correct |
| B7 | `NGEQ3.md`, `PINNING.md` §6 (N ≥ 3) | — | Programmatic, correctly labelled [C] (CSH_N, tight QWACP, mixed systems) | No change |

**Status after review.**
* The three steps on which WACP(N = 2) was said to rest have each been checked once: Property 1
  (#B1), Lemma G (#B5) and the β = 1 wall case (#B3).
* WACP(N = 2) for f ∈ E_{n+2}² is therefore [P]. It is still unrefereed by a specialist, and
  Lemma G §4 most needs one.
* Wilkie's form with the J-trick (ROADMAP B5) and N ≥ 3 remain [C].

---

## 5. The Bridge and the fragments

**What was checked:**
* `combined/BRIDGE.md`: the Bridge Theorem, Corollaries 1–2 and §4;
* `proof_side/PROOF_ATTEMPT.md`: Theorem N, cases (a)–(c);
* `disproof_side/ATTEMPTS.md`: Theorem B (Round 2), the indivisibility lemma, and the labels
  of Theorems B2 and C.

**Bridge Theorem: correct.**
* The cl(C) ∖ C ⊆ A_C ∩ {J = 0} step, the countability of the bad set and the application of
  `Combined.proj_compl_subset_of_noEscape` are all right.
* `NoEscapeOff` asks for no escape along every segment missing N. N contains LD(∅), and for
  n = 1 a segment is D̃-generic exactly when it misses LD(∅) (Wilkie p. 6). So the hypothesis
  is exactly WACP(f) as Wilkie states it.
* Corollary 2's triangular Jacobian is correct. After the off-by-one fix (#F2), the component
  of the non-singular part over C is C minus a discrete set.

**Theorem N: correct, modulo #F2.**
* Case (c) is Wilkie's N = 1 with the Lean continuation step.
* Case (a) is Borel plus Lagrange (Lean core).
* Case (b) is elementary.

**Theorem B: correct, modulo #F3.**
* The induction on the complexity uses Ax's theorem for the curve C: td ≥ n + 1, so dim Z ≥ n + 1
  and Z is a hypersurface V(H̃). Then H̃ | F̃_l.
* Boxall is applied to H = H̃∘Φ.
* The case of a ℚ-linear relation is handled by elimination.

| ID | Location | Severity | What is wrong | Resolution |
|---|---|---|---|---|
| F1 | `BRIDGE.md` §1; ROADMAP §1, Route B | minor | Wilkie fixes one countable real-closed K. For ℂ_exp with arbitrary parameters, WACP is needed over every countable K, or over one K containing the parameters. The Bridge assumes this, and the ROADMAP's statement of WACP leaves it implicit | **Noted** in `BRIDGE.md` |
| F2 | `PROOF_ATTEMPT.md` §2.4; `BRIDGE.md` Corollary 2 | minor | "Replace P by ∂_y^k P with k the multiplicity of C": with k = m, ∂_y^m P does not vanish on C. It should be k = m − 1 | **Fixed** in both notes |
| F3 | `ATTEMPTS.md` Theorem B, step (b) | minor | When the eliminated exponent has coefficient q_{i*} ≠ ±1, e^{z_{i*}} is not a monomial in the lower exponentials on V(T). SYNTHESIS §3 had flagged this | **Fixed**: rescale the lower exponents, z′_i = z_i/q_{i*}. The complexity is unchanged, and e^{z_{i*}} becomes a Laurent monomial |
| F4 | `BRIDGE.md` §4, Reduction Lemma | — | Open in the staged case, as stated | No change ([C]) |

---

## 6. Literature

Each cited theorem was checked against the arXiv text (`arXiv:<id>v<k>` as downloaded):

| Claim (where) | Source | Verdict |
|---|---|---|
| EAC ⇒ quasiminimal (ROADMAP §1, "Thm 1.5") | Bays–Kirby 1512.04262v3, Thm 1.5; the proof via Cor. 11.7, with CCP from Prop. 10.7 | ✓. Γ-closedness (Def. 10.3) = Zariski-dense exponential points on free rotund V of dim n |
| Generic Γ-closedness suffices ("Thm 11.6", Def. 11.1; `END_ROUCHE_GENERAL.md` §5) | Thm 11.6, Def. 11.1 | ✓. Def. 11.1 restricts further: V is defined over K(α) with α ∈ Γ(F)^r, k_O-linearly independent over Γ(K), and Loc(α, β/K) strongly rotund. The project's version, "all K-generic fibres", demands at least as much, so it is still sufficient. The description in §5 is accurate |
| "All but countably many V" ("Thm 11.9"; ROADMAP §7.4) | Cor. 11.8 (almost Γ-closed) and Thm 11.9 | ✓. Remark 11.10 confirms that the converse is unknown |
| WACP and Wilkie's theorems (ROADMAP §1, §8; `N2_WACP.md` §0) | Wilkie 2306.14562v1, Def. 4, Thms 2–3, pp. 18–20 (N = 1), Proposition (diagonal) | ✓. The N = 1 proof and the diagonal Proposition ("sketched": proof indicated in one paragraph) are as described. E_n = E₀[z, e^z] with E₀ = K[i] |
| Boxall's theorem and Henson–Rubel in Boxall's form (Lean `boxall`) | Boxall 1608.06400v1, Thms 1.2–1.4 | ✓; see #L1 |
| Known EAC cases (ROADMAP §1; `PROP_D.md`) | Aslanyan–Gallinaro 2409.12860, §3: Thms 3.6 (Gal23 Thm 8.8, L × W), 3.7 (n = 1), 3.8 (BM17 Prop. 2, dim π₁ = n), 3.9 (MM24 Thm 1.1, dim π₁ = 1, no vertical projections), and "together all of ℂ² × (ℂ^×)²" | ✓ |
| Mantova–Masser (`PROP_D.md`) | 2303.05592, Thms 1.1–1.2 | ✓ (dim π₁ = 1; n = 2 surfaces) |
| Kirby's survey (`proof_side/README.md`) | 2306.05811 | ✓. It confirms the list of known cases and that n = 2 was then unpublished. **#R1** (cosmetic): `proof_side/README.md` calls Mantova–Masser "unpublished"; it is now arXiv:2303.05592, to appear in Proc. LMS according to Aslanyan–Gallinaro. Left as is (historical note of that session) |
| Schön ⇒ regular ends (GOOD_FANS Thm G; `END_ROUCHE_GENERAL.md` §3(c)) | Tevelev math/0412329, Thm 1.4; Hacking 0711.1847, §2 | ✓. Every tropical compactification of a schön variety has a smooth multiplication map, so with a unimodular fan the closure is smooth and meets each orbit transversally |
| Tropical currents closed ⟺ balanced (RI_NONCI §3) | Babaee–Huh 1502.00299, Thm 1.3 | ✓ |
| Proper intersections lift (GOOD_FANS Cor. PP) | Osserman–Payne 1007.1314, Thm 1.1 (and §5 for multiplicities) | ✓ as used, with "proper" meaning the expected dimension everywhere |
| Tropical pushforward (GENERAL_V Lemma H_e) | Sturmfels–Tevelev 0704.3471, Thm 1.1 | ✓. The argument uses the degree formula, and the fact that a non-generically-finite map has zero push-forward because Trop α(X) = A(Trop X) has lower dimension |
| Maclagan–Sturmfels Thm 3.6.10, §1.4 (RI_HIGHER, RI_NONCI, LOW_PROJECTION) | book | **Not checked**: the author's PDF host returned HTTP 502. The statements (stable intersection = Trop of a generic complete intersection; logarithmic limit set = Trop) are standard; the theorem numbers are unverified |

---

## 7. Numerics

The scripts behind the claims in ROADMAP.md were re-run with Python 3.13, numpy 2.5, scipy 1.18
and mpmath 1.3, on copies in a scratch directory. Every re-run reproduced the committed output
**byte for byte**:
* `kronecker_check`, `general_kronecker_check`;
* `good_fans/eac_mtri`, `good_fans/eac_mtri_sheets`, `principal_survey`, `lift_lp`,
  `minorant_lp`, `lift_minorant`;
* `matroid/quotient_lp`, `verify_dichotomy`, `triangle_config`;
* `realpart/linkcheck`, `slice_vs_bruteforce` (seed 0), `witness` (seed 2).

The scripts without a committed output support the claims as stated:

| Script | Claim | Re-run |
|---|---|---|
| `end_rouche_check.py` | `PROP_D.md` §5: solutions for all x and K; residuals ≤ 10⁻³³; \|w/K − ω₀\| ≈ 1.36/K | ✓: max residual 7.7·10⁻³⁴; 1.36·10⁻² at K = 100 and 1.36·10⁻³ at K = 1000 |
| `ger_check.py` | `END_ROUCHE_GENERAL.md` §3: 4 of 12 cones; residuals 10⁻¹⁸–10⁻³⁰; \|y/K − ζ₀\| ≈ 1.5/K | ✓ for 4/12 and the residuals. **#N1** (cosmetic): the rate is 1.5/K–2.8/K depending on the cone. Noted in `END_ROUCHE_GENERAL.md` §3(c) and SYNTHESIS §4.4 |
| `general_kronecker_check.py C` | `GENERAL_V.md` §7: ratio 3.5–11, and 41 once | ✓: 3.45–11.5, and 41 at K = 739 |
| `realpart/fans.py`, `n5.py 0`, `ci.py 0 qq` | 0/240, 0/18 (3 seeds) and 0/30 fans miss | ✓: 0/240; 0/6 for seed 0; 0/10 for seed 0 (coverage 0.97) |

ROADMAP §4.1: all 27 runs with K ≥ 32 converge (max residual 1·10⁻⁵⁶). K·\|y/K − ζ₀\| is 5.33–5.83
at K = 128. All 11 failures are at K ≤ 16 (ZeroDivisionError in Newton's method). ✓

Not re-run: `disproof_side/num/` (the qualitative claims of §9 only), `realpart/margin.py`, and
`convex_*` (Theorem C of `RI_DIM2.md`, which nothing else depends on).
