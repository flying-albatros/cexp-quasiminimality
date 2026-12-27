# Quasiminimality of ℂ_exp: combined workspace

This workspace merges two research sessions on Zilber's quasiminimality conjecture: every
subset of ℂ definable in (ℂ; +, ·, exp) is countable or co-countable. One session tried to prove
it and the other tried to refute it. It also adds new results that combine the two.

**The conjecture is still open. Nothing here proves or refutes it.**

**Start with [`ROADMAP.md`](ROADMAP.md).** It is a clean, self-contained account of the project:
* the goal and the two published reductions;
* the arguments that matter, in their simplest form, each with its verification level;
* the prioritized next steps to a full proof;
* what does not work.

[`REVIEW.md`](REVIEW.md) is the report of one referee pass over the whole project: the proofs,
the Lean code, the literature claims and the numerics. It lists every issue found, with its
repair, downgrade or open status. The notes mark each change as "*Revised in review*".

[`SYNTHESIS.md`](SYNTHESIS.md) is the detailed ledger. It has:
* the status of every result, by level of verification;
* how the two sessions' findings match up;
* the history of corrections;
* the round-by-round results.

## Layout

| Path | Contents |
|---|---|
| `ROADMAP.md` | **Entry point.** The simplified arguments, their status, and the next steps to a full proof |
| `SYNTHESIS.md` | Combined findings, cross-checks, new results, open core, next steps (detailed ledger) |
| `REVIEW.md` | Referee report: every issue found in review, with its severity and resolution, and the status of each result after the review |
| `combined/num/review/` | Scripts behind the review's findings, each with its output (the Lean axiom audit, and the counterexample to the original incidence count of Lemma T) |
| `combined/PROP_D.md` | **New.** Theorem E (End–Rouché): a rigorous proof of a strengthened Proposition D, a case of exponential-algebraic closedness |
| `combined/BRIDGE.md` | **New.** No escape (WACP) ⇒ countable/co-countable existential sets, with corollaries for the one-variable fragment |
| `combined/num/end_rouche_check.py` | **New.** Numerical confirmation of Theorem E's predicted solutions |
| `combined/END_ROUCHE_GENERAL.md` | **New (round 2).** End–Rouché for arbitrary V (Theorems GER, E_m), what transfers to Bays–Kirby's generic Γ-closedness, and the two residual classes. Regular ends without schön, from a log resolution (Lemma NS, §3(c)): Theorem G, Corollary G_Z and the surface corner charts no longer need W schön |
| `combined/num/ger_check.py` | **New (round 2).** Numerical check of GER: a non-product V, and the two-dimensional ends of Construction 8 |
| `combined/KRONECKER.md` | **New (round 3).** The Kronecker mechanism: Lemma R (Theorem E's blind spot is exactly the real hyperbolic top forms), Theorem K, Theorem P (products with a curve, down to a non-generic residue), Theorems Z_K, Z_E and P′ (Zariski-dense exponential points, i.e. EAC, for products with a curve outside an explicit residue) |
| `combined/GENERAL_V.md` | **New (round 4).** General varieties: Theorem GK (reduction to the limit fibre at a real direction at infinity), curve fibres (GK1, D′_gen, Z_GK1), the dense case (GK2), Lemma H_e (amoeba–plane) and the real case for e ≥ 2 (GK3) |
| `combined/num/general_kronecker_check.py` | **New (round 4).** 30-digit check of Theorem GK on three non-product V with moving fibres (n = 3, 5, 4); output in `general_kronecker_check.out` |
| `combined/LOW_PROJECTION.md` | **New (round 5).** The range 2 ≤ dim π₁ ≤ n/2: Lemma O and Theorem R (EAC ⟺ Re(C_X) meets the fibre fan), Theorem RB, Theorem OD (odd degree), Conjecture RI |
| `combined/RI_DIM2.md` | **New (round 6).** Conjecture RI for dim π₁ = 2: weak form proved for every n ≥ 4 (Hopf torsion vs. linking); strong contact generically; n = 4 convexity of ℝ⁴ ∖ Re(C); what fails for dim π₁ ≥ 3 |
| `combined/RI_NONCI.md` | Rounds 8–9. Non-complete-intersection W: propagation through hypersurface sections of codimension-2 fans (Theorem P), degenerate Newton polytopes (Theorem AP, Lemma E), subspace/cylinder reductions; §7 matroid fans with positive polytopes; §8 Theorem P♯ (no positivity needed) and weak RI for B(M_△) and all corank-3 matroids with a principal element |
| `combined/GOOD_FANS.md` | **New (round 11).** Headline, new and needing an independent check: weak RI for every balanced fan (Corollary W, via the local Lemma T and sweeps, Theorem SW; checked once and repaired in review, now for 2 ≤ k ≤ n − 2, see `REVIEW.md` #A1–#A3). Also: Good fans have isolated contact for a.e. linear image (Lemma W⇒I); generic EAC for X × W with W schön and Trop W good (Theorem G, via E_m); good ⇒ current-good; Theorem P♭ (stable hypersurface sections of good fans are good; tropically proper complete intersections); principal-reducible matroids in every corank; survey of corank-3 matroids with no principal element; numerical exponential points for X × W(M_△) |
| `combined/DENSITY_EM.md` | **New (after the review).** Theorem Z_m: the exponential points of Theorem E_m are Zariski dense when X is free, for every dim W; Corollary G_Z: Theorem G with density; the face case with intermediate terms, at rate e^{−cK^θ} (Lemma 5′, Proposition Z_m′). Numerics in `combined/num/density_check.py` (output `.out`) |
| `combined/FIBRE_FAN.md` | **New (after the review).** Non-products in the real-part regime: Theorem KGER (End–Rouché with K-adic boundary coordinates, needed when fibre coefficients have different y-degrees) and Theorem G_V (generic existence for non-products). Numerics in `combined/num/kger_check.py` (output `.out`) |
| `combined/FACE_KRONECKER.md` | **New (after the review).** Degenerate contact: Theorem FK (a contact on a lower face of Trop W gives a Kronecker problem on the boundary variety W̄ ∩ O_τ) and Corollary FK′ (the dense case always has solutions). Non-products (§6): Theorem FK_V, and density there by Theorem ZI_FK under (I) or (ZR). Numerics in `combined/num/fk_check.py` (output `.out`) |
| `combined/CHART_COMPLETENESS.md` | **New.** Step A7. Good charts give dense exponential points (Theorem CC₀). For products with a curve, case (A) of Theorem P goes via Kronecker at puncture directions (Theorem RA), and a new log-scale chart handles omitted coincidence values (Theorem LS), leaving a doubly degenerate residue (Theorem P⁺). Theorem E⁺ (a multiple real factor at a puncture), Theorem LS⁺ (log-scale chart at every contact order), Lemma S and Theorem P⁺⁺ (the residue for curves), and Theorems Q₂, Q₃ (quadrics and cubics times free curves, settled) follow. Numerics in `combined/num/ls_check.py`, `combined/num/eplus_check.py` and `combined/num/ls_plus_check.py` (outputs `.out`) |
| `combined/PRODUCTS_CURVE.md` | **New.** Theorem PC: every irreducible hypersurface of degree ≥ 2 times every free curve has infinitely many exponential points (existence; with Gallinaro, every additively free hypersurface). Lemma D (real zeros of the top form: Theorem E, or a real factor with smooth real zeros), Theorem K_S (singular Kronecker chart), Theorem LS_S (singular log-scale chart, two-scale Newton polygon). Corollary Q₄. Numerics in `combined/num/ks_check.py`, `combined/num/lss_check.py` |
| `combined/DENSITY_CURVE.md` | **New.** Theorem PCZ: for every irreducible hypersurface of degree ≥ 2 times every free curve, the exponential points are Zariski dense. Lemma RR (one ray of lattice points with infinitely many exponential points forces vanishing on a ray curve), Lemma A (ray curves are Zariski dense, by Ax's theorem). With d = 1 and Brownawell–Masser: every free rotund V with dim π₂(V) = 1. Numerics in `combined/num/curve_density_check.py` |
| `combined/PRODUCTS_SURFACE.md` | **New.** Products with a surface, first step: rotundity (Proposition RS), what the existing charts give (Theorem PS₀), omitted coincidences live on boundary curves (Lemma B), and the log-scale chart at a boundary curve (Theorem LS₂, cases α, β; drifting sheets in β, corrected to need Θ = κe^{−kh_D/λ} non-constant: Lemma HD and Example HD, `combined/num/hd_check.py`), with the corner chart for case (γ) (Theorem LS₂c, under the sign condition; some corner works when D·D ≥ 0, Corollary BC, which for a coincidence curve means D·D = 0 by Lemma DD), and its deeper levels when the next-order term cancels (Theorem LS₂⁺). Numerics in `combined/num/ls2_check.py`, `combined/num/corner_check.py`; s = 2 boundary charts (Theorem BC₂, `combined/num/s2_check.py`); end charts from smooth real points, the imaginary regime off real type (Theorem E₂, `combined/num/e2_check.py`); good corners in case (γ) with no D·D condition (Lemma Q, Theorem GC); real points singular in C (Lemmas E₂′ and TC, `combined/num/e2c_check.py`); non-reduced real components (Theorem E⁺₂ at a corner, density Corollary Z⁺₂, blind case Corollary KS₂, `combined/num/e2plus_check.py`); (E) failing with dim R ≥ 2 (Lemma D2, Proposition D2_B, the R-orbit chart Theorem RO₂ with Lemma RO, `combined/num/ro2_check.py`); density at the boundary charts (Lemma PL, Theorem Z_BC₂, Proposition Z_RO₂, `combined/num/zbc2_check.py`); non-curvilinear multiple real components of equal order, with no sign condition (Lemma E⁺⁺₂, Theorem E⁺⁺₂, Corollary Z⁺⁺₂, `combined/num/e2pp_check.py`); density at E⁺₂ and E⁺⁺₂ points without the no-tie conditions for free X (Corollaries Z⁺₂′ and Z⁺⁺₂′, via Lemma 5′ and Proposition Z_m′ of `combined/DENSITY_EM.md`); density on rays of s = 1 log-scale points at rational directions, by a Puiseux criterion for (ND) (Lemma ND_P, Corollary RD₂, Proposition Z_LS₂, `combined/num/zls2_check.py`), and for spiralling corners and drifting sheets through uniform finiteness on windows (Lemmas UF and RK, Propositions Z_LS₂c and Z_LS₂β, `combined/num/zls2c_check.py`), and at irrational directions on segments along rational approximations (Proposition Z_LS₂ι, `combined/num/zls2i_check.py`); density for cylindrical W with r = 1 (Proposition Z_CYL; at ramified branches Proposition Z_CYL′, `combined/num/zcyl2_check.py`); an invertible cone at R = 0 (Lemma EI); a ray where r vanishes, decided at second order (Lemma E₂ρ, `combined/num/e2rho_check.py`); two crossing lines, so an invertible sign-changing cone for n = 4 (Lemma E₂X); a real tangent plane at an isolated real point, decided at second order (Lemma E₂τ, `combined/num/e2tau_check.py`), or at the first order where the curve and its conjugate differ (Lemma E₂τ⁺, `combined/num/e2tauplus_check.py`), with the next order when that direction lies on the image of a ray (Lemma E₂τ′, `combined/num/e2tauray_check.py`); the same branch by branch at singular real points, with the first order at cusps (Lemma E₂β, `combined/num/e2beta_check.py`); singular branches with a real tangent line, real cusps included (Lemma E₂κ, `combined/num/e2kappa_check.py`), and its degenerate case by the first non-silent exponent (Lemma E₂κ⁺, `combined/num/e2kappaplus_check.py`); zero rays and ray images decided at every order by projecting from the ray (Lemma E₂π, `combined/num/e2pi_check.py`); ray contacts in the real-part regime pushed into maximal cones, at folds by second order (Lemma W₄, Corollary W₄′, `combined/num/w4_check.py`); real components: their non-real contacts count (Corollary W₅), and a real tangent plane crossing the relative interior of a cone of Trop(W) gives E_m contacts without Gallinaro (Lemma E₂χ, `combined/num/e2chi_check.py`); degenerate ray contacts: folds in any position, cusps and generic real tangent planes push contacts into a neighbouring cone, and a variant of Theorem A excludes removable touchings (Lemma W₆, Corollary W₆′, Proposition W₆, `combined/num/w6_check.py`) |
| `combined/CURVE_FIBRES.md` | **New.** Non-products with curve fibres (dim π₁(V) = n − 1): the K-adic tropical curve of the fibre replaces the limit fibre (which can be empty when fibre coefficients have different y-degrees). Theorem GKK (K-adic Kronecker chart), Corollary EK (edge chart: every lattice point near Kξ₀, no Kronecker or coincidence condition), Lemma X (crossing), Theorems KC and E_V, Corollary K_SV, Proposition E⁺_V, and the assembly Theorem PC_V with one residual case (R). Theorem TR° (§7f) removes the schön condition (Rouché charts, admissible systems, Lemma X^U), and Theorem CI_K (§7g) removes (CI) at non-degenerate charts (Proposition C2_K). Theorem R (§7h) closes the residual case (R) at the first order. Theorem ND (§7i) derives (ND) for free V, giving density at the aligned resonances under two stated conditions; Theorem Z_E⁺ (§7i) gives density at E⁺_V points by truncation at the end. Density at irrational directions (Theorem ZI_KK, Corollary ZC), and at every end-type component with no irrationality condition (Corollary E_V′, Lemma ZR_E). Fibres of dimension e ≥ 2: K-adic cell charts (Theorem GKK_e, Lemma X_e, Theorem KC_e). Numerics in `combined/num/curve_fibres_check.py`, `combined/num/kadic_cell_check.py`, `combined/num/nonschon_check.py`, `combined/num/noncis_check.py`, `combined/num/kzcluster_check.py`, `combined/num/lsvcancel_check.py` and others |
| `combined/ASSEMBLY_E2.md` | **New.** The assembled theorems for e = 2 (milestone M2). For products with a free surface: Theorem M2_P: EAC when the cone C has an existence-good component and density when it has a density-good one (Definition G₂, by component type); Corollary M2g, density for almost every complex linear position of X (any n) and a free schön W; Corollary M2g_ℝ for real X [Gallinaro]; the case analysis checked, with two density gaps found (KS₂ points, closed by Corollary Z_KS₂; D2 with r = 1, in the residue). For non-products (§4): Theorem M2_V with Definition G₂V and its residue |
| `combined/SURFACE_FIBRES.md` | **New.** Non-products with surface fibres (milestone M2 step 5), part 1: density at K-adic end charts without an irrationality condition unless the component lies in a rational hyperplane (Lemma ZR_V, any fibre dimension); end charts reached from smooth real points with the fibre fan and Theorem KGER (Theorem E₂_V, Lemmas E₂′_V and TC_V, `combined/num/e2v_check.py`); density for almost every complex linear position, every fibre dimension (Lemma RP, Corollary Mg_V); part 2: crossings of the K-adic tropical surface away from the origin by a degree comparison (Lemma X₂), and the charts at smooth real points (Theorem PS_V); part 3: omitted coincidences for equal-degree fibre equations, the product log-scale charts with a coupled next-order term (Theorem CC_ED, `combined/num/cc_check.py`); part 4: non-reduced real components (Proposition E⁺₂_V, Corollaries Z⁺₂_V and KS₂_V); density at end charts on components in rational hyperplanes, for e = 2 and V free (Proposition Z_q, Lemma T, Corollary Z_KV′, `combined/num/zq_check.py`) |
| `combined/ASSEMBLY_E1.md` | **New.** The assembled theorem for dim π₁(V) ≥ n − 1 (milestone M1). Theorem M1: EAC with density for e = 0 [lit], for products with a free curve, and for every non-product with curve fibres whose cone at infinity has a density-good component (Definition G); Corollary M1g, the generic case; the case analysis checked end to end, with four gaps found and closed in `CURVE_FIBRES.md`; the residue (N0)–(N6) |
| `combined/DENSITY_IRRATIONAL.md` | **New.** Theorem ZI: Zariski density of exponential points at every non-degenerate chart whose direction has ℚ-linearly independent imaginary part (Kronecker points of any V, FK points, E_m points). Theorem Z_GK: rational real directions of real type |
| `combined/BOUNDARY_EAC.md` | **New.** The boundary Kronecker problem of Theorems FK and GK is exponential-algebraic closedness for "linear space × variety", proved by Gallinaro (Selecta Math. 2023, Thm 8.8). Theorem BG (existence under rotundity and additive freeness of the boundary data), Proposition BR (rational row spaces: one coincidence condition), Corollaries FG (degenerate contact) and GG (real directions at infinity) |
| `combined/RI_HIGHER.md` | **New (round 7).** dim π₁ ≥ 3: weak RI for complete-intersection W in every dimension (Monge–Ampère / Lelong–Jensen), automatic strong contact, linear-subspace case, why linking fails for odd k |
| `combined/num/realpart/` | **New (round 5).** Experiments on real parts of complex cones vs. balanced fans (see its README) |
| `combined/num/kronecker_check.py` | **New (round 3).** 50-digit check of Theorem K, both cases; output in `kronecker_check.out` |
| `proof_side/` | The session that tried to prove the conjecture: WACP for N = 2 (`N2_WACP`, `LOCKING`, `BADPOINT`, `LEMMA_G`), the N ≥ 3 program (`NGEQ3`, `PINNING`), Theorem N (`PROOF_ATTEMPT`) |
| `disproof_side/` | The session that tried to refute it: `REPORT.md`, `ATTEMPTS.md` (six rounds, Theorem B, Proposition D), numerical experiments in `num/` |
| `lean/CexpQM/` | Lean files of the proof side (12) |
| `lean/CExp/` | Lean files of the disproof side (5) |
| `lean/Combined/` | **New.** `Continuation.lean` (path continuation) and `Bridge.lean` (no escape ⇒ co-countable projection) |

## Building the Lean project

Toolchain `leanprover/lean4:v4.38.0-rc2`, Mathlib commit `ee8bf71`, the same as both sessions.

```
cd lean
lake exe cache get
lake build          # builds CexpQM, CExp and Combined
```

Everything builds with no `sorry`. Every main theorem depends only on `propext`,
`Classical.choice` and `Quot.sound`. The review re-checked this for all 336 declarations
(`combined/num/review/AxiomCheck.lean`; run it with `cd lean && lake env lean
../combined/num/review/AxiomCheck.lean`).

## Provenance

Both sessions' files existed only in their own (ephemeral) containers and were never pushed. They
were rebuilt here by replaying, in order, every file write, edit and patch script recorded in the
two transcripts.
* One `sed` edit that the replay missed (in `CexpQM/Assembly.lean`) was re-applied by hand.
* All 17 Lean files then compile unchanged, which checks the replay.
* Scratch files outside the two project folders (paper downloads, axiom-check stubs) were not
  carried over.
