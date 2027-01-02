# Quasiminimality of ℂ_exp

Work towards Zilber's conjecture: every subset of ℂ definable in (ℂ; +, ·, exp) is countable or
co-countable. **The conjecture is still open. Nothing here proves or refutes it.**

## Read first

| File | What it is |
|---|---|
| [`MISSING.md`](MISSING.md) | Everything still missing for a proof, in plain terms. The single list of gaps |
| [`ROADMAP.md`](ROADMAP.md) | The strategy, the status of each class of varieties, and where each argument is |
| [`CLAUDE.md`](CLAUDE.md) | How to work in this repository: reading order, conventions, upkeep rules |
| [`INDEX.md`](INDEX.md) | Every named statement in the notes, with its label, file and line (generated) |
| [`REVIEW.md`](REVIEW.md) | The referee pass made over the first version, cited as "REVIEW.md #ID" |

## The notes

Route A (exponential-algebraic closedness, Bays–Kirby), in `combined/`:

| Note | Contents |
|---|---|
| `PROP_D.md` | Theorem E (End–Rouché) for curves |
| `END_ROUCHE_GENERAL.md` | Theorems GER and E_m for any V; Lemma NS (no schön needed); residual classes |
| `LOW_PROJECTION.md` | Lemma O, Theorems R and RB: existence ⟺ Re(C_X) meets the fibre fan; Conjecture RI |
| `RI_DIM2.md`, `RI_HIGHER.md`, `RI_NONCI.md` | Weak RI in special cases (Theorem A, Theorem MA, non-complete intersections) |
| `GOOD_FANS.md` | Weak RI for every fan (Lemma T, Theorem SW, Corollary W = Theorem W); Theorem G |
| `DENSITY_EM.md` | Theorem Z_m: density at the ends of Theorem E_m |
| `KRONECKER.md` | The imaginary regime: Kronecker charts (Theorems K, P) |
| `GENERAL_V.md` | Kronecker charts for general V (Theorem GK); Lemma E₂ for general V |
| `FACE_KRONECKER.md` | Degenerate contacts on lower faces (Theorem FK, Corollaries FK1, FK2; FK_V) |
| `BOUNDARY_EAC.md` | The boundary problems as EAC for "linear × variety" (Gallinaro): Theorem BG, Proposition BR, Corollaries FG, GG, Remark GG₁ |
| `DENSITY_IRRATIONAL.md` | Density at irrational directions (ZI), resonant ones (ZR), real type (Z_GK) |
| `CHART_COMPLETENESS.md` | Good charts (CC₀); log-scale charts LS, LS⁺; quadrics and cubics times curves |
| `PRODUCTS_CURVE.md`, `DENSITY_CURVE.md` | Hypersurface × free curve: existence (Theorem PC) and density (Theorem PCZ) |
| `FIBRE_FAN.md` | Non-products, real-part regime (Theorems KGER, G_V) |
| `CURVE_FIBRES.md` | Non-products with curve fibres: K-adic charts |
| `ASSEMBLY_E1.md` | Milestone M1 (e ≤ 1): Theorem M1 and its residue (N0)–(N6) |
| `PRODUCTS_SURFACE.md` | Products with a surface (e = 2): all the charts, and the n = 4 global argument (§2i) |
| `SURFACE_FIBRES.md` | Non-products with surface fibres |
| `ASSEMBLY_E2.md` | Milestone M2 (e = 2): Theorems M2_P, M2_V, their residues, the n = 4 residue (§3a) |
| `GLOBAL_N4.md` | The global step for n = 4: assessment of global approaches; the Hermitian form of a bad component; the far field at a real point and Theorem HR (a bad component has no real point); Kronecker sheets from the degree of χ on rigid planes (Theorem KD, Proposition KD₂ in adapted coordinates); Theorem N4, the test case n = 4 for a generically reduced cone; the positivity question MP |
| `DENSITY_N4.md` | Density for the test case n = 4: every rational plane with (E) (Proposition CS, Corollary ZP), thin slabs (Lemma TS, Proposition ZS), real-type charts (Lemma CH, Corollaries ZS₁, ZG), wall arcs (Proposition ZW), Theorem N4_Z |
| `MULT_GLOBAL.md` | Components of multiplicity ≥ 2 in the global steps for n = 4: Theorem E_m at an isolated root (Lemma EM), root splitting at ray contacts (Proposition BS), Theorems HM, HRM, KDM, and Theorem N4MR, Theorem N4 for every cone up to an explicit residue |
| `BRANCHES_M.md` | Non-reduced real components: branches of X at infinity (Lemma BI), Theorem BP at positive weight, Theorem B0 and Proposition LSB at weight ≤ 0, isolated roots of any multiplicity (Proposition IR), the second order on ray half-lines (Propositions SO, SO₂) |
| `MULT_PLANES.md` | Non-reduced D2 planes: (E) at any multiplicity (Lemma EC), a cone of D2 planes is C = m·Π_ℂ (Lemma G4m), case B (Theorem NR), pinned sheets (Proposition PN, Corollary PN₁, Proposition PN₂), Example CI |
| `MULT_UNPINNED.md` | Non-reduced D2 planes with unpinned ends: one quotient equation with a free lattice index (Proposition UP), ≫ R^{1+θ} points (Proposition UPC), the basic example (Lemma UPB), C = m·Π_ℂ (Corollary UP₅) |
| `GLOBAL_N5.md` | The analogue of Theorem N4 for n ≥ 5: minimal fibration subspaces (Lemma FPₙ), cylinder configurations (Theorem SR, Example SR₅: no analogue of Lemma G4), a chart at a puncture of the quotient curve (Proposition D2_A), Lemma E₂ᶠ, Corollaries RTₙ, RPₙ, Theorem Nₙ |
| `POSITIVE_MASS.md` | When a component of the cone carries leading count: for n ≤ 5 iff (E) holds on it, else it is cylindrical (Theorem PM); non-real components with mass give points for every n (Theorem NMP, Theorem LSₙ); Question MP answered for n = 4 (yes) and n = 5 (no); for n ≥ 6 see `PRODUCT_MASS.md` |
| `PRODUCT_MASS.md` | Products of two 1-dimensional fans: a rigidity theorem for plurisubharmonic functions (Theorem RIG), weighted cycles without mass are cylinders (Theorem WPF); so a cone has no tropical mass iff it is cylindrical along a fibration subspace, for every n (Theorem NEX: no exceptional cones); a weighted cone with mass in case A (Proposition MWC) |
| `WEIGHTED_WALLS.md` | Case A with dim R ≥ 3: lattice values close to a finite set (Lemma LVW, by van der Waerden), contacts of weighted cones on a wall give points unless X ⊆ {q·z = P(y′)} (Theorem WW), and so do real components with mass outside two rational configurations (Theorems RWD, RWH); the two cases left (Corollary WWQ) |
| `FIXED_BASE.md` | Case A when X ⊆ {q·z = P(y′)}: points with a fixed lattice part in the base (Lemma FBR), unless the second equation has the top form u(y′)g₀(z̃) with strong conditions (Theorem PHX). For every X: points if the cones at infinity of the fibres X_{y′} sweep out R_ℂ, outside a real symmetry (Theorem FBM) |
| `REAL_ZEROS.md` | Case A: translation limits of X along real directions of the fibre. Components of the limit over a fixed hypersurface cone (Theorem FBH) and of the form N × Y (Theorem TLQ), multiplicity one; Lemma TRP; what is left of Question QW |
| `INTERMEDIATE_SCALES.md` | Case A: components of the limit cycle of any multiplicity, scales K^{1−β}. Hypersurface cones up to one rational exception (Theorem FHM), N × Y with a y′-dependent term at β < 1 (Lemma CRO, Theorem ISL); what is left of Question QW |
| `STRUCTURE_QUOTIENT.md` | Real components with (E) give points without Gallinaro's theorem (Lemma AS, Theorem RC); the structure theorem for all-bad products: C = π⁻¹(D) along one fibration subspace, for every n (Theorem STR); the quotient theorems (Theorem QA for a dense quotient with dim R = 2, Theorems OVA and QB for a hypersurface), so existence for n = 5 (Corollary STQ₅); the open part, two cases with dim R ≥ 3 (Question QW) |
| `NONCI_N4.md` | The test case n = 4 for every irreducible X: the cone scheme as the hyperplane section at infinity, generic linkage Y = X ∪ X^L, charts of Y that see only X, branch-locality at non-lci points, and the transfer of the classification (Propositions TRX, TRS) |
| `NONSCHON_N4.md` | W not schön, n = 4: the skeleton of an snc compactification, wall contacts at coset divisors (Lemma WD), node charts at dependent corners (Theorem LSD), pinned contacts (Lemma PIN), Theorems H and HR on an snc model (Theorem HS), Proposition RPS, Theorem N4S |
| `SNC_REAL.md` | W not schön: the resolution fan, the E₂ family, omitted values and good corners on an snc compactification (Lemma QR, Theorem GCR), the real-type rows (Theorem PSR, Corollary N4R) and the D2 machinery (Proposition TD) |
| `BRIDGE.md` | Route B ⇒ the conjecture for existential sets (with `lean/Combined/`) |
| `num/` | Numerical checks; each `X_check.py` has its output `X_check.out` |

Route B (no escape, Wilkie) and the fragments, in `proof_side/`: `N2_WACP.md`, `LEMMA_G.md`,
`BADPOINT.md`, `LOCKING.md` (WACP for two unknowns), `WACP_FAILS.md` (WACP_N is false for N ≥ 6;
speeds are not linear for N ≥ 3; a weaker criterion), `NGEQ3.md`, `PINNING.md` (N ≥ 3),
`PROOF_ATTEMPT.md` (Theorem N), `FORMAL_STATUS.md`. Attempts at a counterexample, all of which
failed, in `disproof_side/` (`REPORT.md`, `ATTEMPTS.md` with Theorem B, `num/`). These two
directories come from two earlier sessions, one asked to prove the conjecture and one asked to
refute it.

## Lean

`lean/` holds the machine-checked parts: `CexpQM/` (route B's N = 1, 2 arguments and the
fragments), `CExp/` (the disproof side), `Combined/` (path continuation, the Bridge).
Toolchain `leanprover/lean4:v4.38.0-rc2`, Mathlib `ee8bf71`.

```
cd lean
lake exe cache get
lake build          # CexpQM, CExp and Combined
```

No `sorry`; every main theorem depends only on `propext`, `Classical.choice` and `Quot.sound`
(audit: `cd lean && lake env lean ../combined/num/review/AxiomCheck.lean`).
