# Quasiminimality of ℂ_exp: combined findings of the two sessions, and the next steps

> **For a clean, simplified account, read [`ROADMAP.md`](ROADMAP.md) first.** This file is the
> detailed, round-by-round ledger. Where they differ, `ROADMAP.md` is current. In particular,
> `ROADMAP.md` §4.5 records that the real-part regime (no real directions at infinity) also occurs
> for dim π₁ > n/2. The rounds below did not treat that case.
>
> **Referee pass.** One referee pass over the whole project is recorded in
> [`REVIEW.md`](REVIEW.md): every issue found, with its repair, downgrade or open status. The
> entries below that it changed are marked "*review*". Where this ledger and `REVIEW.md` differ,
> `REVIEW.md` and `ROADMAP.md` are current.

**Bottom line.** Zilber's conjecture is still **open**. Neither session proved or disproved it,
and neither does this combination. What the combination does:

* merges both sessions' work, reconstructed from their transcripts, into one project whose Lean
  files build together (`lean/`: 17 files from the sessions plus 2 new ones, no `sorry`, standard
  axioms only);
* checks the two sessions against each other. They turn out to study the same mechanism from
  opposite sides, and each corrects the other in one place (§3);
* adds new pieces (§4; the Kronecker mechanism of §4.5 is the strongest):
  1. a **rigorous** proof of a strengthened Proposition D (a case of exponential-algebraic
     closedness, EAC, not in the published lists I checked);
  2. a **machine-checked bridge** from no-escape (WACP) to countable/co-countable existential
     sets;
  3. a **conditional theorem**: if the proof side's N = 2 argument holds, the disproof side's
     "residual one-variable loophole" closes at depth 1.
* states the combined open core and the most promising next steps (§5–§6).

Provenance. `proof_side/` is the session asked to prove the conjecture. `disproof_side/` is the
session asked to refute it. Both were rebuilt by replaying every file write and edit recorded in
their transcripts. The fact that all their Lean files compile unchanged is a check on the
replay. One `sed` edit that the replay missed was re-applied by hand.

---

## 1. The two routes to the conjecture, and where each session worked

| Route | Statement | Session |
|---|---|---|
| **Wilkie** (Model Theory 3, 2024) | WACP for all N ⇒ quasiminimal. WACP: along generic segments, non-singular solution branches of exponential systems in N unknowns cannot escape to ∞ | proof side: N = 2 chain, N ≥ 3 program |
| **Bays–Kirby** (ANT 2018) | (almost) EAC ⇒ quasiminimal. EAC: free rotund V ⊆ ℂⁿ × (ℂ^×)ⁿ have exponential points | disproof side: any refutation must break EAC uncountably often; its constructions all target the open EAC region |
| Fragments | particular formula shapes are countable or co-countable | both sides |

## 2. Status ledger: everything from both sessions, by level of verification

**L** = machine-checked in Lean, no `sorry`, axioms only `propext`, `Classical.choice`,
`Quot.sound`. **P** = paper proof, unrefereed. **S** = sketch. **N** = numerical evidence only.
The originating session is marked [proof] or [disproof]; this session's additions are marked
[new].

### Fragments of the conjecture

| Result | Level | Where |
|---|---|---|
| Quantifier-free definable sets are countable or co-countable | L (both, independently) | `CexpQM.qf_definable_coCount`, `CExp.countableOrCocountable_of_isQF` |
| ∀ȳ (t₁ = t₂) is countable or co-countable | L (both) | `CexpQM.forall_atomic_coCount`, `CExp.countableOrCocountable_forall_eq` |
| Boxall: ∃ȳ t = 0 | L, from Henson–Rubel as a hypothesis | `CexpQM.boxall` |
| **Theorem B** [disproof]: ∃y (F₁ = … = F_k = 0), one variable, any terms, any number of equations. Unconditional, via Ax + Boxall | P (proof re-checked in this session; it holds, including the rescaling needed when the eliminated exponent has coefficient ≠ ±1). *Review: the rescaling is now written out in the proof (REVIEW.md #F3)* | `disproof_side/ATTEMPTS.md` Round 2 |
| **Theorem N** [proof]: ∃y ψ with arbitrary quantifier-free ψ, each disjunct having an anchor that is polynomial in x, polynomial in y, or an exponential polynomial | L for the core (Borel as a hypothesis for (a)), P otherwise. *Review: one off-by-one index fixed (REVIEW.md #F2)* | `proof_side/PROOF_ATTEMPT.md`, `CexpQM/Components.lean` |
| Theorems B2, C [disproof]: polynomial exponents plus an inequation; an inequation no faster than the equations | S (need a uniform Ax–Schanuel and Cartan / Ru–Stoll) | `ATTEMPTS.md` Rounds 2–3 |
| Quantifiers over ℤ inside formulas (exponential-linear in k) | P | `ATTEMPTS.md` Round 6 |
| ℂ_exp is not minimal (ℤ is ∅-definable) | L | `CExp.not_minimal` |
| Refutation criteria: definable ℝ, iℝ, S¹, half-plane, disc, conjugation, √, log branch, fundamental domain, open sets, a definable injection ℂ² → ℂ | L | `CExp/Basic.lean`, `Choice.lean`, `Injection.lean` |
| Shape of an existential witness: U ∪ N with ∂U uncountable, so uncountably many escape points | L (steps 4–6), P (steps 1–3) | `CExp/Shape.lean` |

### Wilkie route (WACP)

| Result | Level | Where |
|---|---|---|
| WACP N = 1 | published (Wilkie), plus a new short speed proof [proof] (P) | `LOCKING.md` §2 |
| Speed criterion, confinement, Assembly over walls, shift lemma, log-transcendence | L | `CexpQM/Speed`, `Confinement`, `Link`, `Assembly`, `ShiftLemma`, `LogTranscendence` |
| **WACP N = 2** [proof] | ~~P/S: conditional on Steps 1–3 (valuation arguments), Lemma G (toroidal asymptotics, written out), and the β = 1 residue case~~ P. *Review: each of the three steps was checked once (REVIEW.md #B1–#B5), with small repairs. A specialist's check of `LEMMA_G.md` §4 is still advisable* | `N2_WACP.md`, `BADPOINT.md`, `LEMMA_G.md` |
| N ≥ 3 program [proof]: potential form, frozen-value lemma, tight gluing on moving cluster centres | L (abstract pieces), P (frozen-value lemma), open (Cluster Speed Hypothesis) | `NGEQ3.md`, `PINNING.md`, `CexpQM/Potential`, `Pinning`, `MovingCenter` |
| **Bridge**: WACP(f) ⇒ E(f, Q) is ∅ or co-countable [new] | L (core), P (analytic inputs). *Review: WACP is needed over a countable field containing the parameters (REVIEW.md #F1)* | `combined/BRIDGE.md`, `lean/Combined/` |

### Bays–Kirby route (EAC)

| Result | Level | Where |
|---|---|---|
| Map of the open EAC region: n ≥ 3, 2 ≤ dim π₁ ≤ n − 1, not L × W | literature | `disproof_side/REPORT.md` §2 |
| Eight counterexample constructions, each failing at an *end* | N + P | `ATTEMPTS.md` Rounds 5–6 |
| **Theorem E / D′** [new]: {Φ = x} × W, with W any curve and Φ satisfying (⋆) (e.g. Φ_d(iξ) ≠ 0 on ℝⁿ ∖ 0), has infinitely many exponential points for every x | P (complete), N | `combined/PROP_D.md` |
| **Theorem FK, Corollary FK′** [new, after the review]: a contact on a lower face τ of Trop(W), non-degenerate at next order, reduces to a Kronecker problem on W̄ ∩ O_τ. In the dense case (k ≥ r + 1, irrational contact set) exponential points always exist. In fact co-compactness suffices: rational contact sets also work when Λ has full real rank (FK2), and on walls only a rank-1 rational coincidence is left (FK1). This is degenerate contact (A4) outside a real-rank-deficient residue | P (needs an independent check), N | `combined/FACE_KRONECKER.md`, `num/fk_check.py` |
| **Theorem BG, Proposition BR, Corollaries FG and GG** [new]: the boundary Kronecker problem left by Theorems FK and GK, Λ·log γ + c′ ∈ −2πi·closure(Λℤ^N) at an étale point of Γ, is exponential-algebraic closedness for ker Λ × Γ (linear space × variety). Gallinaro's Theorem 8.8 solves it when Λ∘dlog is étale somewhere on Γ (equivalent to rotundity) and the row space of Λ contains no rational vector (additive freeness). A rational row space costs one coincidence condition for a dominant character map. This settles the real-rank-deficient residue of A4 and the mixed/non-transverse/isolatedness items of A6, leaving non-rotund boundary data and rational coincidences | P (conditional on Gal23 Thm 8.8; needs an independent check) | `combined/BOUNDARY_EAC.md` |
| **Propositions C1, C2 and Lemma AX: A4 and A6 closed as mechanisms** [new]. The limit problems of FK and GK are "affine × variety" (A_X × in_τ(W), resp. A_X × T₁). Their rotundity is (b) and (E), so non-isolated contacts at smooth points are non-rotund limits. (CI) is removed from GK by a smoothness argument at the boundary point. Coincidences persisting along real-type families are rigid (Ax's theorem). Degenerate limits (singular contacts or directions, non-rotund limits, non-reduced boundaries, rigid coincidences, mixed real/toric charts) are moved to A7 | P (C1, C2, AX; needs an independent check) | `combined/BOUNDARY_EAC.md` §8 |
| **Theorem ZI** [new]: Zariski density of exponential points at every non-degenerate chart (real direction of any V, face contact or maximal-cone contact of a product) whose direction has ℚ-linearly independent imaginary part. Parametrise by ε = 1/K; dense twists make the points accumulate on a maximal totally real submanifold of the limit problem, so every ε-coefficient of a vanishing polynomial vanishes. **Theorem Z_GK**: rational real directions of real type with non-rigid coincidences (limit-set argument plus Lemma AX). Extends Z_K, Z_GK1, and Z_m in the irrational case | P (needs an independent check) | `combined/DENSITY_IRRATIONAL.md` |
| **Theorem ZR** [new]: density at resonant directions whenever δ^{−1}(K^ℂ) (the complexified closure of the twist flow, pulled back by the δ-map of the limit problem) is Zariski dense. Proposition ZR′ gives an Ax–Schanuel criterion. Failures are aligned resonances (limit data in a proper weakly special section), which are degenerate for density | P (needs an independent check) | `combined/DENSITY_IRRATIONAL.md` §5 |
| **Theorems RA, LS, P⁺** [new]: for products {Φ = x} × W with W a free curve, case (A) of Theorem P reduces to Kronecker at the puncture directions (via Theorem BG). An omitted coincidence value is a boundary value at a puncture, where a new log-scale chart (Lambert-W type, log|u| ≈ −log K) gives exponential points (Theorem LS). What is left is doubly degenerate (singular real zeros, or LS-degenerate coincidences). Chart completeness for general V remains open | P (needs an independent check), N | `combined/CHART_COMPLETENESS.md`, `num/ls_check.py` |
| **Theorem E⁺** [new]: at a puncture, a multiple real factor S^m of Φ_d with transversal real zeros gives exponential points as soon as S^{m−j} ∤ Φ_{d−j} for some j < m (Lemma E: this is θ* > 0 for the local Newton polygon). No binomial condition: root orbits under q-th roots of unity, and the symmetry ξ ↦ −ξ when θ* = 1/2, give a root pointing into the end. Re y ~ −|y|^{θ*}. Numerics for four examples (m = 2, 3, 3, 4; one non-binomial edge) to |p| = 10⁶ | P (needs an independent check) | `combined/CHART_COMPLETENESS.md` §2.5, `combined/num/eplus_check.py` |
| **Theorem Q₂** [new]: {Φ = x} × W has infinitely many exponential points for every irreducible quadric and every free curve W. In degree 2, (LS4) is automatic (Lemma Q). With Gallinaro this covers all additively free X of degree ≤ 2. Existence only, not density | P (needs an independent check; novelty to be confirmed) | `combined/CHART_COMPLETENESS.md` §2.6 |
| **Theorem LS⁺** [new]: the log-scale chart of Theorem LS works at every contact order k. The levels P_j of the K-expansion that vanish on the rational hyperplane H = {q·Z = −c/μ} are divisible by q·Z + c/μ, so their cross terms are O(u^k), not O(u). The first non-vanishing level exists unless X = H. So the LS-degenerate residue (P⁺-b) is empty, and Corollary LS″ needs no irrationality hypothesis. Numerics: a k = 3 example with P₂|_H ≡ 0, where the old cross-term bound grows like K^{1/3} | P (needs an independent check) | `combined/CHART_COMPLETENESS.md` §2.7, `combined/num/ls_plus_check.py` |
| **Lemma S, Theorem P⁺⁺** [new]: for products with a free curve, every smooth real zero of Φ_d gives exponential points (K1, the rank-2-lattice case of Theorem K via Lemma H, K2, LS⁺). The residue is: Theorem E fails, Φ_d has no smooth real zero, and every real multiple factor S^m has S^{m−j} \| Φ_{d−j} for all j < m | P | `combined/CHART_COMPLETENESS.md` §2.8 |
| **Theorem Q₃** [new]: {Φ = x} × W has infinitely many exponential points for every irreducible cubic and every free curve W. With Q₂ and Gallinaro: every additively free X of degree ≤ 3. Existence only, not density | P (needs an independent check; novelty to be confirmed) | `combined/CHART_COMPLETENESS.md` §2.9 |
| **Theorem PC** [new]: every irreducible {Φ = x} of degree ≥ 2 times every free curve W has infinitely many exponential points. With Gallinaro (d = 1), the same holds for every additively free hypersurface. Lemma D: dim Z_ℝ(Φ_d) ≤ n − 2 ⇒ Theorem E applies; otherwise a real factor S^m with smooth real zeros. Lemma S (m = 1), E⁺ (when S^{m−j} ∤ Φ_{d−j} for some j), and otherwise the singular Kronecker chart K_S (a linear Kronecker problem in ∇S(ξ₀)) or, for rational S with omitted values, the singular log-scale chart LS_S (two-scale Newton polygon, K then log K). Corollary Q₄. Existence only, not density | P (needs an independent check; novelty to be confirmed) | `combined/PRODUCTS_CURVE.md`, `combined/num/ks_check.py`, `combined/num/lss_check.py` |
| **Theorem PCZ** [new]: for the same class (X irreducible of degree ≥ 2, W a free curve) the exponential points of X × W are **Zariski dense**. Lemma RR (ray resultant): if one ray p₁ + ℤω of lattice points carries infinitely many exponential points tending to a point of W̄ (with |u|·|log u|^N → 0), every polynomial vanishing at them vanishes on an analytic ray curve; proof by a resultant in the ray parameter with log u as an independent variable. Lemma A: every ray curve is Zariski dense in X × W (Ax's theorem on n − 1 logarithms of monomials; the only use of freeness of W). Good rays come from Theorems E, E⁺, K_S2/K2 and LS⁺/LS_S (Proposition GR); Kronecker points at irrational directions use the limit-set argument of Z_K with K_S (Proposition LK). Settles density for E⁺, LS, LS_S points and case (B₀) of Theorem P′; re-proves Z_E. Corollary PCZ₁: also d = 1 (X additively free). Corollary: with Brownawell–Masser, every free rotund V with dim π₂(V) = 1 (π₁-dominant or a product with a curve) has Zariski-dense exponential points | P (needs an independent check) | `combined/DENSITY_CURVE.md`, `combined/num/curve_density_check.py` |
| **Surfaces: Proposition RS, Theorem PS₀, Lemma B, Theorem LS₂** [new]: for X × W with W a free surface and dim X = n − 2. Rotundity fails exactly for cylinders X = X + R with W fibred over a curve (RS). PS₀ is the inventory: E_m, FG and GG cases. Lemma B: an omitted rank-one coincidence value w* is the value of s^q on a whole boundary curve D. LS₂ is a log-scale chart at D: case (α) L₂′·v_ρ = 0 (Kronecker on D), and case (β) L₂′·v_ρ ≠ 0 with cocompact G, where the sheets drift like log K. Open: case (γ) (real type, corner sign condition), s = 2, (E) failures, singular real points. Surfaces are not settled | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md`, `combined/num/ls2_check.py` |
| **Corner chart: Lemma C, Theorem LS₂c, Corollary BC** [new]: at a regular corner of a boundary curve D with s^q ≡ w*, both corner rays lie in q^⊥ and χ − w* = u₁^k u₂^{k′}·unit. The second row fixes log u₂ = −ζ log u₁ + O(1) with ζ = λ/λ′. Under (CC), Re(1/Λ) > 0 and Re(ζ/Λ) < 0 with Λ = k − k′ζ, every sheet near Kξ₀ gives an exponential point at log scales, with no Kronecker condition. In case (γ), (CC) is (r·v_ρ)(r·v_{ρ′}) < 0. The balancing identity Σ m_j v_{ρ_j} = −(D·D)v_ρ gives a working corner when D·D ≥ 0. Numerics for n = 3, 4 to K = 10³⁰ | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4a, `combined/num/corner_check.py` |
| **Theorem LS₂⁺ (cancellation at the surface log-scale charts)** [new]: when the next-order term N₁′ (resp. N^♮) vanishes identically along the chart family of LS₂, LS₂c or BC₂, solve the other rows exactly on the family (u-terms deleted) and expand the coincidence row in 1/K: f(x) + Σ_j (2πiK)^{−j}ν_j(L) = 0. Under (ν⁺) (some ν_j ≢ 0; j₀ the least) and (u-dom) (the deleted u-terms are o(K^{−j₀}): j₀ < k/(k−1) at a coincidence curve of order k, j₀θ_i > j₀ − 1 at a corner, automatic at a point coincidence), the charts hold at depth j₀: |u|^k ≍ (log K)^e/K^{j₀}, corner rates times j₀, no extra sheet condition. Numerics: the corner chart of `cc_check.py` with N₁′ ≡ 0 (j₀ = 2, ν₂ = ∂_{Z₃}N₁′·N₂/λ), predicted u₁ exact to 2·10⁻²⁸ at K = 10³⁰, Re L₁/log K → −2. Without (u-dom) a Newton polygon in u is needed (as in LS⁺ for curves) | P (needs an independent check), N | `combined/PRODUCTS_SURFACE.md` §4a, `combined/num/cc_check.py` |
| **Two rational characters: Lemma P, Theorem BC₂** [new]: at a smooth real point of C whose row space is rational (s = 2), with the coincidence value w* omitted by χ = (s^{q₁}, s^{q₂}), the preimage of w* under χ̄ is a boundary point or curve; at it both characters are units (Lemma P). Under generic transversality (f = log(χ/w*) étale at a point coincidence, ν not tangent to f(D); or [κ] non-constant on a contracted curve), every bounded sheet gives exponential points converging to it at rate (log K)^e/K, with no Kronecker or sign condition. In the rigid case (C ⊇ the rational plane) e = 0 | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4b, `combined/num/s2_check.py` |
| **End charts from smooth real points: Lemma E₂, Theorem E₂** [new]: at a smooth real point ξ₀ of C, the contact 2πiξ₀ moves under θ = ξ₀ + εη to a contact with Re ω = 2πε·Im[(LV_σ)⁻¹L]η + O(ε²). By Gordan's alternative, Theorem E_m applies at σ iff no non-zero real vector of the row space of L(ξ₀) is ≥ 0 on σ. R = 0 (generic for n ≥ 5): every admissible σ. R = ℝr (forced for n = 4 by Euler): the sign condition (r·v₁)(r·v₂) < 0, supplied by freeness and codimension-one connectivity of Trop(W) when r vanishes on no ray. Real type (R = ℝ²): Re ω ≡ 0 to all orders. So Kronecker/log-scale charts are needed only in real type (where case γ lives) and in a degenerate rank-one case | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a, `combined/num/e2_check.py` |
| **Lemma E_m(c) (a Gordan cone for 1 ≤ dim R ≤ m − 1, any dim W = m)** [new]: Gordan's condition at a simplicial maximal cone σ (no non-zero r ∈ R is ≥ 0 on σ) holds iff R^⊥ meets relint σ and span σ + R^⊥ = ℝⁿ. The stable intersection Trop(W)·R^⊥ is a balanced fan of dimension m − dim R supported on Trop(W) ∩ R^⊥. So if it is non-zero (SI) and R^⊥ meets the lower-dimensional cones in dimension < m − dim R (gen), its support enters the relative interior of a maximal cone, which satisfies Gordan's condition. For dim R = 1 this is the existence part of Theorem E₂(b); for rational R, (SI) is algebraic independence of the R-characters on W. Fills the gap noted for 2 ≤ dim R ≤ m − 1 (M3, D1 in every dimension) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a |
| **Good corners: Lemma Q, Theorem GC** [new]: if s^q omits w* on a free schön surface W, then q changes sign on no 2-cone of Trop(W), s^q is a morphism W̄ → ℙ¹, and its fibre over w* is the union of the coincidence curves (Lemma Q). In case (γ) with (E), either some coincidence curve D has r·v_D = 0 (case α, whose Kronecker condition then holds by balancing unless the boundary data are constant), or some corner of some coincidence curve satisfies the sign condition (LS₂c). Proof: surjectivity of the compactified (s^q, s^r) for rational r; the bad set of r is a rational polyhedral set lying in N_q ∪ ⋃v_{D_i}^⊥, and (E) says r ∉ N_q. Removes the D·D < 0 obstruction | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4a |
| **Lemma E₂ for general V** [new]: under (CI), at a real direction ξ₀ of X with a cone σ regular for G and a transversal boundary point τ₀ of the leading G-system, GER applies at σ with θ near ξ₀ as soon as no non-zero real vector of the row space of L(ξ₀) is ≥ 0 on σ. The X-rows decouple, so the Jacobian is block triangular and the product proof applies. Relevant for omitted rational coincidences with fibres of dimension e ≥ 2, where q itself never helps (Lemma Q) | P | `combined/GENERAL_V.md` §5a |
| **Lemmas CYL and EF** [new]: if W is invariant under a rational subtorus T_R (dim R = r), the exponential points of X × W are the lifts of those of π(X) × [π](W), a free rotund product in dimension n − r (existence transfers; density is not claimed). (E) fails at a smooth real point exactly when W is fibred by curves in cosets of T_R with R ⊆ ker L rational (Ax's theorem on the integral curves of ker L ∩ T log W); for dim R = 1, W is T_R-invariant, so (E)-failure for surfaces reduces to a curve product (Theorem PC) | P | `combined/PRODUCTS_SURFACE.md` §1 |
| **Curve fibres: Theorems GKK, KC, E_V, PC_V; Corollaries EK, VK, K_SV; Lemma X; Proposition E⁺_V** [new]: non-products with dim π₁(V) = n − 1. When the fibre coefficients have different y-degrees, the limit fibre T₁(ξ₀) of Theorem GK can be empty; it is the initial degeneration at 0 of the K-adic tropical curve T(ζ₀) of the fibre over y = Kζ₀ (Puiseux series in 1/K), which need not be a fan. Theorem GKK: GK at any point a of T(ζ₀) with ℓ·a = 0, with points y = 2πip + a log K + log t. Corollary EK: at a transverse crossing of ℓ_ℝ^⊥ with an edge, every lattice point near Kξ₀ carries a point, with no Kronecker or coincidence condition (no product analogue). Lemma X: ℓ_ℝ^⊥ always meets T(ζ₀) transversally or at a sign-changing vertex (connectivity and balancing). Theorem KC: smooth real directions of real type. Theorem E_V: dim Z_ℝ(Φ_d) ≤ n − 2 via Lemma D(b) and KGER, for the given V. K_S and E⁺ transfer (the steepest edge does not see the log K drift). Theorem PC_V: existence under (CI) and a K-adic regularity condition, outside the residual case (R); Theorem TR° (§7f) removes the schön condition: Rouché with local degrees replaces the inverse function theorem, any admissible system of equations (a combination of G and Φ − x invertible at the chart) may be used, and Lemma X^U replaces freeness, leaving the coupled cases and the case (NF) (checked numerically at a double orbit, Example F); Theorem CI_K (§7g) removes (CI): with V's own K-adic curve (the fibre over a branch of X) and generic combinations of generators of I(V), Proposition C2_K puts the chart points on V at non-degenerate charts (the zero set there is one connected manifold, owned by V as soon as V has a point in it), and at every chart under (CI′), which can be arranged for n = 2 (checked numerically on a non-complete-intersection example, Example G). The residual case (R) is a rational linear factor with constant coincidence values, omitted at every crossing vertex; moving values are handled by Lemma K_V, the transfer of Lemma K(ii) by Ax's theorem. Theorem KZ, the K-adic zero chart, gives points near zeros of s^q − e^{w*}; Theorem LS_V, the skeleton chart, is LS⁺ along an edge inside q^⊥ with a coupling term from the y-dependence of the fibre, which can shift the scale by (log K)^{−1/k}. Theorem R (§7h) closes (R) at the first order: Theorem KZ′ gives points at every zero at a kink of value < 1 (Newton polygon with the target point, no simplicity condition), Theorem LS_V′ solves the cancellation cases (for A = 0, B ≠ 0 an exponential-linear balance, Lemma EL), Lemma KC_q treats kinks at value 1, and a path argument along q^⊥ shows that one of them always applies; left is the higher-order cancellation (checked numerically: Examples E, H, I). Density without (ND) (§7i): Theorem ND shows that for free V, (ND) holds on a Zariski-dense set of rays of every offset-periodic chart (Ax's theorem, a dimension count and freeness), under a genericity condition (OP3) on the lattices of relations and one non-vanishing (Q); this gives density at the aligned resonances (Corollary DR); density at E⁺_V points holds at simple roots of the edge polynomial (Theorem Z_E⁺: the end coordinate is exponentially small, so the fibre is truncated there, and the truncated solutions are convergent series in (1/K, log K) that cannot be exponentially small along a ray; this replaces the products' ray lemma, which needs the X-equation polynomial in log u), and Corollary Z_E⁺′ does the same for multiple end-type factors without (c). Density at rational directions: Lemma RR_K (K-adic ray lemma via o-minimality of ℝ_{an,exp}), Lemma A_K (Ax), Corollary RD_K: density along any ray with no constant monomial s^μ, μ ⊥ r (ND); Theorem ZI_KK holds for e ≥ 2. Non-product face charts: Theorem FK_V (`FACE_KRONECKER.md` §6), FK with the K-adic boundary variety at a weight v′ ∈ ker Λ, with a cell corollary and a Gallinaro corollary (FG_K). Side remark: Theorem PC holds for d = 1 without Gallinaro. Density: Theorem ZI_KK (Theorem ZI's argument with ZI_K's normalisation y = ζ₀/ε + log(1/ε)a + η̃, s = ε^{−a}t) gives Zariski density at these charts under (I). Corollary ZC: density for curve fibres when Φ_d has a non-rational real factor with (n − 1)-dimensional real zeros, and in Case II under (I); rational linear factors are aligned resonances (open). Fibres of dimension e ≥ 2 (§7b): Theorem GKK_e (La = 0), Corollary EK_e (cell charts: unconditional at a maximal cell with L invertible on its direction space; for complex X in the dense case after a shift b·log K), Lemma X_e (ker G meets the K-adic tropical variety, by properness and positive degree of the tropical pushforward, under Lemma H_e-type recession conditions), Theorem KC_e (real X: transverse crossing ⇒ points over every lattice point; covers A7 item (5) where such a crossing exists) | P (needs an independent check), N (existence mechanism only) | `combined/CURVE_FIBRES.md`, `combined/num/curve_fibres_check.py`, `combined/num/kadic_cell_check.py`, `combined/num/nonschon_check.py`, `combined/num/noncis_check.py`, `combined/num/kzcluster_check.py`, `combined/num/lsvcancel_check.py` |
| **Theorem M1 (EAC with density for e ≤ 1), Definition G, Corollary M1g; Corollary E_V′, Lemma ZR_E, Corollary ZC(4)** [new]: for free rotund V with dim π₁(V) ≥ n − 1, the exponential points are Zariski dense if dim π₁(V) = n (Brownawell–Masser; density: Aslanyan–Kirby–Mantova, Thm 5.1), if V is a product with a free curve (PC, PCZ), or if V has curve fibres and some component of C_X is density-good: end type (dim Z_ℝ(R) ≤ n − 2) with a simple factor, or a multiple one with (c) and a simple root of g, and a non-degenerate TRI zero; real type irrational with m_Γ = 1 at a crossing; or a rational hyperplane with an offset-periodic chart satisfying (OP3) and (Q). Generic case: Φ_d has a simple factor that is not a rational hyperplane and (TR) holds at its generic points. The end-to-end check found four gaps, closed in `CURVE_FIBRES.md`: Theorem E_V holds at every component with a contact, in Case I too (Corollary E_V′); Corollary ZC(3) asked for (I), which fails at every contact for Φ_d = y₁² + y₂² + y₃², and resonant contacts satisfy (ZR) by an Ax–Schanuel check (Lemma ZR_E: one relation q with q·v ≠ 0); multiple end-type factors with (c) (Corollary ZC(4)); rational directions with a coincidence exist for moving roots, since Lemma K_V's exceptional set is locally a finite union of analytic hypersurfaces. Residue (N0)–(N6): ownership, coupling, (NF), initial multiplicity ≥ 2, multiple roots of the edge polynomial at E⁺-type factors (density at simple roots: Theorem Z_E⁺), multiple roots of g, rational hyperplanes failing (OP3)/(Q)/Theorem R | P (needs an independent check) | `combined/ASSEMBLY_E1.md`, `combined/CURVE_FIBRES.md` §§6, 7a, 7i |
| **Corollary W′ (components without real points)** [new]: Theorem W needs only a cone of pure dimension k without real points, so it applies to each irreducible component of C_X without real points, even when other components have real points. The real-part machinery (Lemma W⇒I and Theorem G for a.e. linear position, E_m/KGER, FK/FK_V/FG, Z_m/ZI_K) then applies at that component, and the regimes of ROADMAP §3 can be taken component by component; the imaginary-regime charts are needed only when every component has real points. For e = 1 Corollary E_V′ is stronger (small real locus suffices); for e ≥ 2 that stronger form is open | P | ROADMAP §4.4, `combined/PRODUCTS_SURFACE.md` §2, `combined/FIBRE_FAN.md` §4 |
| **Lemmas E₂′ and TC (real points singular in C, surfaces)** [new]: after Corollary W′ and Theorem PS, the D1 core for surfaces is a cone C all of whose components have real points, all singular in C (e.g. real X with complex-conjugate components meeting along real points). Lemma E₂′: Lemma E₂ with the local equations of the component C′ through a real point where C′ is smooth; the contacts fill a maximal totally real piece of C′, so they avoid the other components, and Theorem E_m (and Z_m) apply. Lemma TC: at a real point singular on C′, the tangent cone is ℂξ₀ ⊕ Q; a non-degenerate contact of Q with π_*Trop(W) lifts and persists, by deformation to the tangent cone, to one of C′; Theorem W in ℂⁿ/ℂξ₀ gives such a contact for a.e. linear position when Q has no real points, and the argument iterates otherwise. Checked numerically: n = 4 with C four planes {y₁ = ±iy₂, y₃ = ±y₄} (and a control cone where Re ω₁ = −Re ω₂ exactly), and n = 5 with C′ = {y₁² + y₂² + y₃² = 0 = y₄} singular along its real line | P (needs an independent check), N | `combined/PRODUCTS_SURFACE.md` §2b, `combined/num/e2c_check.py` |
| **Theorem E⁺₂, Corollaries Z⁺₂ and KS₂ (non-reduced real components, surfaces)** [new]: C = Z(S^mT, F₂) curvilinear of multiplicity m ≥ 2 along a real component C′ ⊆ Z(S, F₂), with F₂ real. In the plane of a corner σ through ξ ∈ C′_ℝ, the second equation cuts out a curve tangent to the kernel of the reduced normal r = ∇F₂(ξ); the first equation restricted to it has a Newton polygon with the parity of Theorem E⁺ (composite coefficients c̃_{j,a}). Under the sign condition (r·v₁)(r·v₂) < 0 and θ* > 0 (e.g. Φ_{1,d₁−1}|_{Z(F₂)} vanishing to order ≤ m − 2 along C′), the points move K^{θ*} into the end along v_* ∈ relint σ with r·v_* = 0. Density (Z⁺₂) under (NT), no lattice w ∈ span σ with ∂_wF₂ ≡ 0 on C′, by the vertex case of Theorem Z_m. Blind case (KS₂): the leading system at bounded distance is GG's linear system with a root of g in the first row (Gallinaro). For m = 2 every such component falls under one of the two (each with its own conditions). Numerics: n = 4, C a real quadric cone counted twice, K to 10⁸, with a control corner where both solutions leave the end | P (needs an independent check), N | `combined/PRODUCTS_SURFACE.md` §2c, `combined/num/e2plus_check.py` |
| **Lemma 5′, Proposition Z_m′, Corollaries Z⁺₂′ and Z⁺⁺₂′ (density without the no-tie conditions)** [new]: when a face of the Newton polyhedron ties at E⁺₂ or E⁺⁺₂ points, the end is reached at the rate e^{−cK^θ}, θ < 1, and along a line of the lattice the tied phases are t·h + P(t) + (series in t^{−1/N}), with P a sum of intermediate powers such as t^{1/2} (from μ° in E⁺₂, from the K^θ term in E⁺⁺₂). Lemma 5′ separates such sums when they are e^{−ct^θ}-small: real parts of P by growth (their exponents are < θ), the rest by a mean-square argument, with partial summation for irrational linear parts and Fejér's theorem for purely intermediate ones. With it the face case of Theorem Z_m (Lemmas 6 and 7, and freeness) goes through unchanged (Proposition Z_m′). So E⁺₂ and E⁺⁺₂ points give density for free X without (NT) or (NT⁺⁺). No numerical check of its own | P (needs an independent check) | `combined/DENSITY_EM.md` §5, `combined/PRODUCTS_SURFACE.md` §§2c, 2e |
| **Corollary Z_KS₂′ (density at KS₂ points by limit sets)** [new, conditional on Gallinaro]: Corollary Z_KS₂ used Theorem ZI and so needed (I) and a simple root of g. The limit-set argument of Theorem Z_GK needs neither: for generic real ξ of C′, Theorem BG (or Proposition BR) gives boundary solutions Zariski dense in W, the proof of Corollary KS₂ makes each a limit of exponential points (with the first row of the limit system raised to the multiplicity of the root), and the limits fill P × W, of dimension (n − 3) + 2 = n − 1. Condition: s = 0, or (H4), whose failure is a rigid coincidence. No numerical check of its own | P, Gal | `combined/PRODUCTS_SURFACE.md` §2c |
| **Lemma E⁺⁺₂, Theorem E⁺⁺₂, Corollary Z⁺⁺₂ (non-curvilinear multiple real components)** [new]: both top forms lie in the m-th power of the ideal (S₁, S₂) of a real component C′, with leading forms Q_i(ξ; w) in the normal coordinates w = (∇S₁·v, ∇S₂·v) without a common zero (TQ), and c = (Φ_{1,d₁−1}, Φ_{2,d₂−1}) ≢ 0 on C′. At a real point, the X-equations balance in the square homogeneous system Q_i(ξ; ω) = −c_i/2πi at the scale w ≍ K^{1−1/m} (m² roots; for real X, ω = e^{iπ/2m}·real, so Im ω ≠ 0). A corner σ works iff Im ω₀ lies in the image of relint σ under the normal projection, and by the degree argument of Lemma X_e that projection maps Trop(W) onto ℝ² when it is proper (Lemma E⁺⁺₂): no sign condition. The end coordinates are ≤ e^{−cK^{1−1/m}}. Density under a no-tie condition (NT⁺⁺) by the vertex argument of Z⁺₂; non-products via the K-adic end (the drift is below the scale). Numerics: n = 4, m = 2, the four roots' Im ω in the four quadrants, one good quadrant corner each; charts at two corners to K = 10⁸ (rate K^{−1/2}), and a thin control corner with no root | P (needs an independent check), N | `combined/PRODUCTS_SURFACE.md` §2e, `combined/num/e2pp_check.py` |
| **Lemma D2, Proposition D2_B, Theorem RO₂, Lemma RO ((E) failing with dim R ≥ 2, surfaces)** [new]: if (E) fails on an open set of real points of a real-type component C′, Baire and Lemma EF give one rational R (r ≥ 1) with W fibred by free curves in T_R-cosets over a free curve W′, and C′ + R_ℂ = C′; rotundity makes X′ = π(X) all of ℂ^{n−r} or a hypersurface. Hypersurface case (D2_B): exponential points of X′ × W′ (PC, PCZ) are dense, and over each good one the fibre problem X_{y′} × W_{w′} is again a hypersurface times a free curve, so density follows by a constructibility argument. General case (RO₂): at a ray v of Trop(W) in R, ζ_η = 2πiξ₀ + ηv ∈ C for all η; with η as an unknown the limit system h_ρ(w) + c̃(η) + 2πig = 0 on the boundary curve D_ρ is square, and a non-degenerate root with Re η₀ < 0 gives points y = 2πip + Kηv + log g(e^{Kη}, w). Lemma RO: for affine c̃ (a ∉ ℝ²) the amoeba of h_ρ, whose tentacles are balanced and span ℝ², meets the c̃-image; for real X and lattice data a harmonic level curve and the periods around the corners give an exact lattice hit. Numerics: n = 4 rigid case (C ⊇ R_ℂ, (E) failing), 9 roots, K = 10…10⁴, rate 1/K, with a control (c̃ constant: no root). Open: c̃ constant along the orbits (two-scale core), non-affine c̃, density at RO₂ points | P (needs an independent check), N | `combined/PRODUCTS_SURFACE.md` §2d, `combined/num/ro2_check.py` |
| **Lemma PL, Theorem Z_BC₂, Proposition Z_RO₂ (density at the surface boundary charts)** [new]: a ray of sheets projects to a curve in the surface W, which may lie in a coset, so the curve-case Lemmas RR and A do not transfer. Lemma PL: if a chart gives points over a superlinear set M of lattice points of a lattice plane p₁ + ℤω₁ + ℤω₂, on a definable branch 𝔪(x) of the chart equations, then a polynomial vanishing at them vanishes on the plane surface: otherwise its zero set would map to a definable set of real dimension ≤ 1 in ℝ², which holds O(T) lattice points of [−T, T]². Ax's theorem (with the rank term, using (E)) then makes the surface Zariski dense. Theorem Z_BC₂: the s = 2 boundary charts (every bounded sheet works, so M is superlinear). Proposition Z_RO₂: at RO₂ points |u| = e^{K Re η} is exponentially small; a vertex argument in u reduces to an algebraic coefficient vanishing on the curve of truncated approximants in X × D_ρ, which Ax makes Zariski dense. Numerics: rank tests in degrees 2 and 3 on the rigid s = 2 example (plane family: full rank 33 and 96). Open: s = 1 with a rank-one rational kernel (rays only; LS₂c planes spiral) | P (needs an independent check), N | `combined/PRODUCTS_SURFACE.md` §4d, `combined/num/zbc2_check.py` |
| **Lemma ND_P, Corollary RD₂, Proposition Z_LS₂ (density on rays of s = 1 log-scale points)** [new]: at a rational ξ₀ the s = 1 log-scale and corner charts give points on rays of sheets p₁ + 𝔪ω. The ray lemma is the o-minimal Lemma RR_K, which does not see dim W. (ND) for the ray curve comes from a local criterion, Lemma ND_P. If the s-projection runs into a boundary point P of W̄ and is not a Puiseux branch there (off the corners: γ not a convergent series in u^{1/N}; at a corner: log|u₂|/log|u₁| → θ ∉ ℚ, or a non-Puiseux term for rational θ), it lies in no analytic curve germ at P. Then no character is constant on it, since a constant character cuts out such a germ and W is free. Proposition Z_LS₂: in case (α) the coordinate along D is λ(u) + c·u^k(log u)^j(1 + o(1)) with c ≠ 0, j ≠ 0, as soon as N₂′ is not proportional to N₁′ along the chart (ρ). At real corner charts log|u₂|/log|u₁| → t = −ζ, so t ∉ ℚ suffices. With Lemma A_K, one ray is Zariski dense. Left: case (β) (drifting sheets), complex ζ (spiralling, not definable), irrational ξ₀; the first two are now Propositions Z_LS₂β and Z_LS₂c (next row). Numerics: one ray of a real n = 4 corner chart with t = √2 has full rank in degree 2 (40th singular value 3.7·10⁻⁵⁸, 41st 8.0·10⁻¹⁴² once 2πi is computed at the working precision) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4d, `combined/num/zls2_check.py` |
| **Lemmas UF and RK, Propositions Z_LS₂c and Z_LS₂β (spiralling corners and drifting sheets)** [new]: Lemma UF: for a definable family of real-analytic curves (windows), a polynomial vanishing at more than B points of a window vanishes on it, with B uniform (cell decomposition in ℝ_{an,exp}). A phase rotating like log K is unfolded into a parameter on windows [K₀, 2K₀], where its increment is bounded; for rays this replaces Lemma RR_K (Corollary UF). Lemma RK: on a ray curve in X × W with X and W free, the characters constant on it form a lattice of rank 0 (then the curve is Zariski dense, by Ax) or ≥ 2, since one character would force tr.deg n − 1 into dimension n − 2. Proposition Z_LS₂c: at an LS₂c corner with ζ ∉ ℝ and rational ξ₀, one angle carries the rotation (the balance u₁^ku₂^{k′} does not rotate), G vanishes on the ray curve, and bL₂ − aL₁ = −(bζ + a)L₁ + O(1) is unbounded, so Lemma ND_P(b) applies whatever the limit ratio: density with no extra condition. Proposition Z_LS₂β: in case (β) at rational ξ₀, each drift sheet carries points on one window of bounded log-length, and G vanishes on its window curve. If a character is constant on every far-out window, Lemma RK gives one nearly orthogonal to q; in the limit (μ − (μ·v_ρ/λ)L₂′)·log h(0, γ) is constant on an arc of D, hence on D, and Ax's theorem on D under (D-free) forces either G = L₂′(q^⊥ ∩ ℤⁿ) into a real line (not case (β)) or μ ∥ q. Numerics: a spiralling n = 4 ray with Re L₂/Re L₁ → 6/5 has 5L₂ − 6L₁ = 4iL₁ + const to 3·10⁻²⁷, and full rank in degree 2; a case (β) sheet continued from its window to K = 10³⁰ winds round a corner of D, and has full rank in degree 2 inside and far beyond its window | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4d, `combined/num/zls2c_check.py` |
| **Correction to Theorem LS₂(β); Lemmas HD and DD; Example HD (constant boundary data)** [new]: Theorem LS₂(β) asked that h_D be non-constant in an arbitrary transversal coordinate u, but its Rouché step needs the coordinate-free Θ := κe^{−kh_D/λ} to be non-constant (equivalently h_D non-constant after normalising κ ≡ 1): otherwise the rows combine into one condition on the sheet. Example HD (n = 4, X two quadrics, W = graph of 1 + s₁s₂ and 1 + s₁(1 + s₂)) satisfies the old hypotheses with Θ ≡ 1; its chart at D has points only when ‖2Re(τ)p₄‖ = O(e^{−2π Im(τ)p₄}), so finitely many for Re τ = √2 and a geometric sequence of scales for Re τ = 0, while the neighbouring coincidence curve has Θ non-constant and carries the corrected chart. Lemma HD: h_D (case α), resp. Θ (case β), is constant iff the corner residues λ_P, resp. k_P − kλ_P/λ, all vanish, iff L₂′ ∈ ℂR_D, resp. (−kL₂′/λ, 1) ∈ ℂR̂_D (Ax); this forces rank R_D ≥ 3, resp. ≥ 2, so it is excluded by (D-free), never happens in case (α) for n = 4 with D in its orbit, and in case (β) for n = 4 needs a flat star of v_ρ in Trop(W); on an open set of directions it forces C′ + V = C′ with V rational. Lemma DD: a coincidence curve has k_D(D·D) = −Σ_P k_P ≤ 0, so the D·D ≥ 0 case of Corollary BC means D·D = 0, its plane example has no coincidence curves, and the "good corner when D·D > 0" remark of Proposition Z_LS₂β never applies (a D·D = 0 version replaces it). Numerics: at D no chart point for p₄ ≤ 14 when Re τ = √2 (|ω − 1| ≥ 0.09 ≫ 1/K) and row 1 is constant in γ on {Φ₂ = 0} to 6·10⁻²³; one point per p₄ when Re τ = 0; at the neighbour, points for K = 10² … 10³⁰ with residuals ≤ 7·10⁻⁷¹ | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §§4, 4a, `combined/num/hd_check.py` |
| **Proposition D2₀⁺ (the two-scale core when e^{−b₀} ∈ W′)** [new]: in the D2 setting with C′ = R_ℂ (all n = 4) and constant first-order data b ≡ b₀, Lemma D2₀ gave no points when e^{−b₀} ∉ W′; its remark that the case e^{−b₀} ∈ W′ "generically has no solutions" looked only at real directions and is corrected. The tangency of the 1/K term of y′ to log W′ defines a complex curve Σ ⊂ X asymptotic to a complex line ℂζ₁, and on Σ the fibre condition is an exponential polynomial in one complex variable with at least two frequencies λ·ζ₁, whose zeros (two-term balance on an edge of the frequency polygon, then Rouché) give infinitely many exponential points. So for n = 4 the two-scale core is closed for existence, up to degenerate cases (no simple zero direction, W′ singular at e^{−b₀}). Numerics: n = 4, X = {y₁(y₃ + αy₄) = a₁, y₂(y₄ + γy₃) = a₂}, W = {s₁ + s₂ = 2, s₁ + s₃ + s₄ = 0}: points for j = −5 … −640 with residuals ≤ 7·10⁻³⁹ and |y′| ∝ 1/|j|; control with s₁ + s₂ = 2.1 finds none | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2d, `combined/num/d2core_check.py` |
| **Lemma E₂τ′ (a leading direction on the image of a ray)** [new]: for n = 4, in Lemma E₂τ⁺ suppose ν_k = c·π_T(v_ρ) for a ray ρ. At the cones σ ∋ ρ the order-(k+1) part of the contact condition does not depend on σ (the lift of ν_k to span σ is cv_ρ), and gives μ := Im g_{k+1}(p) + 2 Re g₂(p, Λν_k). With μ = a_σπ_T(v_ρ) + b_σπ_T(v), Re ω ≈ −2π(α^kc, α^{k+1}b_σ), and the sign of α with sign(α^kc) = sign(α^{k+1}b_σ) puts the contacts (or their negatives) in −relint σ. So every cone at ρ with span σ ∩ T_ℝ = 0 gets E_m contacts unless μ lies on the line ℝπ_T(v_ρ). Checked for k = 3 with ν₃ on π_T(e₁) (`combined/num/e2tauray_check.py`): the law Re ω₂/(−2πα⁴b_σ) → 1, two cones at e₁ with contacts near 2πiξ₀ and one near −2πiξ₀ as the signs of b_σ predict, and exponential points | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a |
| **Lemma RH and Corollary H′ (rays in a real hyperplane; type (N) closed for free X)** [new]: for n = 4, let C′ ⊆ H ⊗ ℂ with H a real hyperplane, C′ not a real plane, and v ∈ H ∖ 0. Projecting ℙ(C′) from [v] gives a real map f: Ẑ → ℙ¹, onto unless C′ is a plane through v; f⁻¹(ℝℙ¹) has an arc at each of its points, and its points off the real locus are contacts over ±v. So the contacts over v form an arc unless v is *exceptional*: C′ a plane through v, or C′ real with every real line through [v] meeting ℙ(C′) only in real points (then C′ is dividing; for [v] off the curve, hyperbolicity as in Lemma R of `KRONECKER.md`). On such an arc over a ray with a neighbour off H, Lemma W₈ applies, or Theorem LS_W⁺ for free X; at a point where a maximal cone crosses H, Theorem E_m. So C′ is good, for free X, unless every relevant direction of Trop(W) ∩ H is exceptional; neither (S) nor the real points enter. A component without real points has no exceptional direction, and neither has a real non-dividing one: with Theorem H and Corollary H₃ both are good for n = 4, free W and free X, at generically reduced components. Left in a real hyperplane: non-real planes through a real direction carrying every relevant direction, dividing real components hyperbolic with respect to all of them (the curve blind spot (B) of Theorem P, one dimension up), real planes | P (needs an independent check); `combined/num/rh_check.py` checks the lemma on 22 pairs (C′, v): contacts exactly at the non-exceptional ones | `combined/PRODUCTS_SURFACE.md` §2i |
| **Theorem LS_W⁺ (the wall corner chart at every order, X free)** [new]: in Theorem LS_W drop (ν_W). Solving the L′-row for ŵ₀ with all u- and 1/K-terms and substituting gives the q-row as Σ c_{m,j}(ŵ₁; δ)u₁^mK^{−j} with c_{k,0} = β; the K-adic Newton polygon of Proposition UD gives points with |u₁| = K^{−a*}(log K)^{O(1)} unless every c_{0,j} vanishes for every admissible δ. At a contact off the rulings of C′ in span_ℂ σ (θ_E ≠ 0) every δ on the line qE·δ = n* is admissible, and then the u-deleted family lies in X ∩ {q·y = −c′} with dimension 2, as in Lemma NC, so X is not free. So for free X the omitted rational wall value is never an obstruction at such a contact | P (needs an independent check; no numerical check) | `combined/PRODUCTS_SURFACE.md` §2h |
| **Lemma H, Theorem H, Corollaries H₀, H′, H₂, H₃, H₄ (the contact set carries a cycle)** [new]: for n = 4, let C′ be a component of C, Ŝ its circle bundle and A ⊆ Ŝ its contacts with −Trop(W) at non-real points. In H₁(Ŝ° ∖ A), δ₁f is the sum of boundary loops at the real points and meridians of the fibres contained in A, by the Gysin relation on the punctured base and Alexander duality. So if C′ is not real and every real branch has a real lift off Trop(W) (condition (S)), A carries a 1-cycle, and some fibre in A has non-zero local degree (Lemma H). Corollary H₀: under (S) Re(C′) meets −Trop(W) at a non-real point (weak RI with real points; (S) cannot be dropped). Theorem H: under (S) a generically reduced non-real C′ gives exponential points by Theorem E_m or Lemma W₈, unless it lies in a real hyperplane. An infinite contact set over one ray makes the projection from that ray real, a wall; otherwise A is a finite graph whose cycles are fibres over planar rulings, which the local degree excludes. Corollary H′: in a real hyperplane containing no maximal cone of Trop(W) the component is good, since s^q then omits no value on the boundary curves of the rays; with a maximal cone inside, it is good for free X as soon as a ray with a neighbour off the hyperplane carries infinitely many contacts. Corollary H₂: one real point ξ with ±ξ ∈ Trop(W) is allowed, since its boundary term vanishes on the limit planes at ξ, unless every maximal cone meets all of them. Corollary H₃: a real component whose real locus does not divide its normalisation is good unless it lies in a real hyperplane, with no condition on its real points, because conjugation maps a fibre onto the same great circle reversed and a path off the contacts joins them. Corollary H₄: a dividing one is good if its real branches are even with lifts off Trop(W) null-homologous in S³ ∖ Γ. *Correction:* Lemma H needs the punctured base connected; a first version also claimed real components under (S) and a Corollary H₁ for one odd real branch, which fail for a dividing real locus (a twisted cubic) and are withdrawn. Checked: a component without real points whose contacts over e₁ form a closed loop, with moving real covector and FK1 points (`combined/num/hrel_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2i |
| **Lemma E₂π′ (a flat star)** [new]: for n = 4, in the setting of Lemma E₂π, when every neighbour v = v_ξξ₀ + v_pp + v_vv_ρ of the ray lies in H_ρ (so b_σ = 0 and Lemma E₂π(a) is empty), the points of a half-branch with Re ζ ∈ span σ must have vanishing normal coordinate, which fixes the coordinate along v: β = −(mϵ^m e_ϵ/(j_b v_p R_ϵ))u^{j₀−j_b+m}(1 + o(1)), with j_b < j₀ the first non-zero b_j and R_ϵ = ϵ^{j_b}b_{j_b} real. They are isolated contacts (T_ζS meets no span_ℂ σ for v_p ≠ 0) in ±relint σ iff a_ϵe_ϵϵ^m v_pR_ϵ < 0, and balancing on the p-coordinates gives such a cone unless the star lies in span(ξ₀, v_ρ). Checked on case B of the Lemma E₂π check in a basis with the whole star of e₁ in H_ρ = e₂^⊥: the law for β and A′ at all three cones, the predicted contacts, a simple root and exponential points (`combined/num/e2piflat_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2b |
| **Theorem LS_W (the log-scale chart at a wall corner)** [new]: for n = 4 and schön W, at a ray contact ζ₀ with condition (b) and rational boundary row q (ℓL = q), Corollary FK1 needs χ = s^q to take w* = e^{−ℓc} on the boundary curve Γ of the ray. When χ omits w* there, w* is its value at a puncture of Γ, a corner of W̄ over a cone σ = cone(v₀, v₁) ⊆ q^⊥, where χ = w*(1 + βu₁^k + …). In the corner chart the q-row becomes βu₁^k + K^{−1}ν_δ(log u₁) + … = 0 and the other row fixes the v₀-coordinate (L′v₀ ≠ 0), so Rouché as in Theorem LS for curves gives exponential points y_K = Kζ₀ + O(log K) with |u₁|^k ≍ (log K)^D/K and e^{y_K} → the corner, under (ν_W): ν_δ(z) := ℓN(ze + η₀(δ)) ≢ 0, e := v₁ − (L′v₁/L′v₀)v₀ ∈ T_{ζ₀}C′. This removes, under (ν_W), the rank-one rational wall residue of Corollary FK1 for n = 4, the exception (ii) of Lemma W₈, the omitted-value exception of Corollary W₈′, and the rational hyperplane case of type (N). Checked on X = {(y₃ − y₄ + c₀)ℓ₁(y) = 1, Q + λ·y + c₂ = 0}, e^{c₀} = B₂, W = C₁ × C₂ (every cone on one side of q^⊥, w* = 1/B₂ omitted on Γ_{e₁}): u₁KA₂ℓ₁(ζ₀) → −1 as predicted, exponential points for K = 10³ … 10⁹ (`combined/num/lsw_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2h |
| **Corollary W₈′ (a real projection is a wall)** [new]: for n = 4, where Lemma E₂π leaves a real projected half-branch (j₀ = ∞), its points ζ(s) = 2πi(ξ₀ + t^m(p + κv_ρ) + φ(t)v_ρ + ψ(t)n) have real part on the ray ρ. π_ρ(C′) =: D is then a real cone, T_{ζ(s)}C′ lies in the real hyperplane H_s = π_ρ^{−1}(T_{y(s)}D_ℝ), so R(ζ(s)) = ℝφ_s (dim R = 2 would make the projection ramified, against v_ρ ∉ T_B), and φ_s moves with s unless ℙ(D) is a line. So Lemma W₈ gives exponential points at generic ζ(s), unless C′ lies in the real hyperplane H_ρ ⊗ ℂ (with a flat star, or rational with c′ constant and an omitted value). This removes the global condition C̄′ ⊆ C′ + ℂv_ρ from the residue of non-real components, shrinks (P) to (P′) (two-sided zero rays only on ℝξ₀, or a rational hyperplane q^⊥ ⊗ ℂ ⊇ C′ with an omitted value), and applies to real branches of real components too. Checked on case D of the Lemma E₂π check, the control where the contacts at the cones at e₁ stay on the ray: the wall chart gives exponential points for K = 10⁴ … 10⁹ (`combined/num/e2piwall_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2h |
| **Lemma W₈ (degenerate ray contacts are wall contacts)** [new]: for n = 4 and schön W, a ray contact ζ₀ of a component C′ (smooth, C reduced there, not a multiple of a real vector) with R(ζ₀) = ℝn₀ satisfies condition (b) of `FACE_KRONECKER.md` automatically (Lv₀ = 0 would make T real), the row ℓ with ℓLv₀ = 0 has ℓL = n₀, so Λ = n₀E is real and a_P = n₀(neighbours). So Corollary FK1 (walls, no Gallinaro) gives exponential points y = Kζ₀ + O(1), even at the degenerate contacts of Corollary W₆′ (κ = 0, any order), unless every neighbour of the ray lies in n₀^⊥ or n₀ is rational and e^{−c′} is omitted by s^q on the boundary curve Γ_ρ. FK1's non-criticality is dropped: Rouché replaces the inverse function theorem in the scalar boundary equation. Consequences: a cone blocked by rulings reduces, by connectivity of Trop(W), to the ruling's contacts on rays with a neighbour off the ruling's plane; the real hyperplane case of Lemma W₇(b) is bad only for a rational hyperplane q^⊥ with omitted values at every two-sided ray (and then c′ is constant on C′ when the ray contacts form an arc). Checked on a free product X × W, X = {y₃ + √2y₄ + c₁ = 0, Q + λ·y + c₂ = 0}, W = C₁ × C₂, which has no E_m contact at all: the wall chart at e₁ gives exponential points for K = 10⁴ … 10¹⁰ (`combined/num/w8_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2h, `combined/FACE_KRONECKER.md` §2b |
| **Lemma E₂π (projecting from a ray)** [new]: for n = 4, at a real point ξ₀ and a branch B (any multiplicity m) of ℙ(C′), let ρ be a ray with T_B + ℂv_ρ real: a zero ray of Lemma E₂ρ, or any ray when T_B is real. In a real basis (ξ₀, p, v_ρ, n) the branch is [ξ₀ + t^m(p + κv_ρ) + φ(t)v_ρ + ψ(t)n], and π_ρ(B) = [η₀ + t^mp̄ + ψ(t)n̄]. At every cone σ = cone(v_ρ, v) the coordinate transverse to the ray is driven by ψ alone: on the half-branch t ∈ ϵℝ₊, −Re ζ/2π = u^{j₁}a_ϵ(1 + O(u))v_ρ + u^{j₀}(e_ϵ/n*(v))(1 + O(u))v, with j₀ the first order where ϵ^jb_j is not real and j₁ < j₀ the leading order along v_ρ (m if κ ∉ ℝ). So the cones with a_ϵe_ϵn*(v) > 0 get E_m contacts (near ±2πiξ₀), and by balancing at ρ some cone does unless the star of ρ lies in the real 3-space T_B + ℂv_ρ. This contains Lemma E₂ρ (j₀ = 2 iff q(v₀) ≠ 0), decides q(v₀) = 0, contains Lemma E₂τ′ (j₀ = k + 1) and continues it to all orders, decides d_ϵ on images of rays in Lemma E₂κ⁺, and settles the zero-ray case at singular branches. It also shows that Lemma E₂ρ(b) misses contacts near −2πiξ₀: when q(v₀) ≠ 0 every cone at v₀ off r^⊥ is good. Left: j₀ = ∞, a real half-branch of π_ρ(B), which for C′ not real says C̄′ ⊆ C′ + ℂv_ρ (ℙ(C′) and its conjugate on one cone with vertex [v_ρ]); and flat stars. (q-deg) shrinks to this condition (P). Checked in four cases where the earlier lemmas are blind (zero ray with q(v₀) = 0 and j₀ = 3, 4; ν₃ and μ on the image of a ray, j₀ = 5; a zero ray at an m = 2 branch) and a control with a real projection, with exponential points in two cases (`combined/num/e2pi_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2b |
| **Lemma E₂κ⁺ (the first non-silent exponent)** [new]: for n = 4, at a branch B of multiplicity m with a real tangent line, written in the affine chart as ξ₀ + t^mτ + Σ_{j>m} c̃_jt^j with normal coefficients c̃_j, call j silent if Im(ρ^jc̃_j) = 0 for all 2m-th roots of unity ρ (c̃_j = 0, or c̃_j real with m \| j). Silent terms enter the contact condition only through corrections of relative size O(\|s\|), so the first non-silent exponent j* decides, with Re ω ≍ \|s\|^{j*/m}·d_ρ, d_ρ = Im(ρ^{j*}c̃_{j*}), as in Lemma E₂κ. For m ≥ 2, j* always exists (otherwise the Puiseux parametrisation would not be injective); for m = 1 it is Lemma E₂τ⁺. So case (c) of Lemma E₂κ disappears, and every real branch of multiplicity ≥ 2 at a real point of a real component gives E_m charts and density without Gallinaro, unless all d_ρ lie on images of rays or every cone meets T_ℝ. Checked on a real rhamphoid cusp [1 : t² : t⁴ + t⁵ : 2t⁴ − t⁵] (j₁ = 4 real, j* = 5), on a cone cut out by two real cubics (`combined/num/e2kappaplus_check.py`): the law at all nine cones to O(\|s\|), the four predicted good cones, a simple root and exponential points | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2b |
| **Lemma E₂τ⁺ (the first jet that differs from the conjugate)** [new]: for n = 4, at a smooth real point ξ₀ with a real tangent plane T_ℝ = span(ξ₀, p) on a non-real component C′, write C′ as a graph ξ₀ + t + g(t) over T_ℝ ⊗ ℂ and let k be the least degree with g_k not real. It is finite, since otherwise C′ and its conjugate would share a germ, and k = 2 iff ν_I ≠ 0 (Lemma E₂τ). With ν_k := Im g_k(p) mod T_ℝ, the roots near 2πiξ₀ satisfy Re ω = −2πα^k·coords(ν_k) + O(|η|^{k+1}): one-sided for even k, both signs for odd k. By the degree argument some cone gets E_m contacts unless ν_k lies on the image of a ray or every cone meets T_ℝ. So the exception ν_I = 0 of Lemma E₂τ is removed; Lemma E₂κ for m = 1 covers only the case where the first non-zero coefficient is non-real. Checked for k = 3 and k = 4 (`combined/num/e2tauplus_check.py`): the jets, the law at all nine cones of a product of lines to O(α), the predicted good cones (four for k = 3, three for k = 4), and exponential points | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a |
| **Lemma W₆, Corollary W₆′ and Proposition W₆ (degenerate ray contacts)** [new]: for n = 4 and a component C′ without real points. Locally (Lemma W₆), Re(C′) contains a neighbourhood of Re ζ at regular points, at cusps, and at points with a real tangent plane whose second fundamental form ℓ²c (rank one, since C′ is a cone) has c not real, by a weighted degree-2 argument; at a fold it contains the closed half-space of the tangent hyperplane, since the fold image {t ≤ ψ} of Lemma F of `RI_DIM2.md` has ψ convex with ψ(0) = 0. With balancing at the ray, every non-degenerate ray contact therefore pushes contacts into a neighbouring maximal cone, whatever the star, and resolution rays of a non-schön W behave the same way. Proposition W₆, a variant of Theorem A, shows that Trop(W) cannot meet Re(C′) only at finitely many rays where the touching is removable (the cycle of Trop(W) is pushed off Re(C′) there and the torsion argument applies to a plane P_ζ missing those rays). So such a component is bad only at blocked cones (hyperplane or ruling cases), or when all its contacts lie on finitely many rays and are singular, of corank one with κ = 0 and no cubic term, or have a real tangent plane with real c, with one touching not removable. This removes folds in any position, cusps, generic real tangent planes and non-schön W from the residue of Corollary W₄′. Lemma W₇: in the hyperplane case, a non-real H reduces to rulings, and for a real H, Re(C′) = H_ℝ (torsion argument in S(H_ℝ)), so every cone crossing H_ℝ gives isolated contacts; left: every cone of Trop(W) on one side of H_ℝ, the real-part analogue of (T2). A first version derived the conclusion from Proposition W₆ alone, for one ray only; corrected. Checked (`combined/num/w6_check.py`): at a real tangent plane with c not real, every target near Re ζ₀ has exactly two preimages at distance O(ε^{1/2}); with c real still two, at distance ≍ ε^{1/3}; at a fold only one side is reached, but every direction of the tangent hyperplane is; contacts at the three cones of a ray, and exponential points | P (needs an independent check; the topological step has no numerical check) | `combined/PRODUCTS_SURFACE.md` §2h |
| **Corollary W₅ and Lemma E₂χ (real components in the real-part regime)** [new]: for n = 4, the charts of Lemma W₄ and Corollary W₄′ are local at the contact, so any non-degenerate contact of any component, not a multiple of a real vector, gives E_m charts with density by Theorem Z_m; Theorem W was needed only to produce one. At a real component of real type, Lemma E₂ shows that the imaginary regime gives Re ω ≡ 0 at the cones with L(ξ₀)V_σ invertible. At a cone whose span meets the real tangent plane T(ξ₀) = T_{ξ₀}C′_ℝ in a line through its relative interior, transversally as ξ moves on the real curve, the contacts leave the Kronecker cone: ζ(s) = iw(s) with Im w(s) = sx₀ + O(s³), from one side of the crossing (base point moved by τ = αs² + O(s⁴)), and they are isolated roots. So such a real component gets E_m charts and density, for any s and w*, without a Kronecker chart and without Gallinaro's theorem. Crossings are not forced (a small oval has none), but are when the rays of a cone wind differently round an oval. Checked on a real quartic cone with one oval: eight of nine cones of a product of two lines have crossings, the local law τ/s² → α to O(s²), simple roots, the control Re ω = 0 to 10⁻⁵² away from crossings, exponential points, and a random search that finds contacts exactly at the eight cones (`combined/num/e2chi_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2g |
| **Lemma W₄ and Corollary W₄′ (ray contacts in the real-part regime)** [new]: for n = 4, a contact ζ₀ of C′ with Re ζ₀ on a ray of Trop(W) is pushed into a neighbouring maximal cone, where Theorem E_m needs neither (E) on the boundary curve nor a condition on w*. If the conormal at ζ₀ has no real vector, Re is a local diffeomorphism and every invertible neighbouring cone receives contacts at first order. Otherwise the real conormal n₀ vanishes on the ray by Euler, Re folds at ζ₀ along a real tangent vector u, and the sign of κ = Re II_{n₀}(u, u) picks the neighbouring cone, as q does in Lemma E₂ρ. With Theorem W: a component without real points is bad only if Trop(W) meets Re(C′) only on rays, at degenerate fold points (κ = 0, a star tangent to the fold, or a real tangent plane), up to C′ in a hyperplane containing span_ℂ σ or a ruling inside span_ℂ σ; contacts in a maximal cone are isolated roots, which is all E_m needs. Checked at a fold: the sign law at three cones, (n₀·v)Re w = κs²/2 to 10⁻⁸, a no-fold control, and exponential points (`combined/num/w4_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2f |
| **Lemma E₂κ (a singular branch with a real tangent line)** [new]: for n = 4, take a Puiseux parametrisation ξ₀ + t^mτ + Σ c_jt^j of a branch with real τ, and let j₁ be the first exponent with c_j off the tangent plane. With t = ρ|s|^{1/m}, s real and ρ a 2m-th root of unity, the contacts have Re ω ≍ |s|^{j₁/m}·Im(ρ^{j₁}c̄_{j₁}). By the degree argument of Lemma E₂τ some cone contains one of these directions, unless all vanish (m | j₁ with c̄_{j₁} real) or lie on images of rays. For m = 1 this is Lemma E₂τ, extended to flexes. For m ≥ 2 it applies to real branches: at an ordinary real cusp the non-real points on the side where the curve has no real points give E_m contacts, so a real component with such a cusp gets E_m charts and density without Gallinaro. Checked on a real cusp of a real cone: Re ω = 0 on the real side, ±2π√(−c)(LV)^{−1}(0,1)h^{3/2} on the other, and exponential points at five cones (`combined/num/e2kappa_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2b |
| **Lemma E₂β (branches at a real point)** [new]: for n = 4 the curve ℙ(C′) has finitely many analytic branches at a real point. Lemmas E₂(b), E₂X, E₂ρ and E₂τ are local computations on a smooth cone germ (local equations, scaling invariance, the ruling in the kernel of the second fundamental form), so they hold on the cone over each smooth non-real branch; the contacts lie off the ruling, at smooth points of C′, and are isolated. At a singular branch (a cusp of multiplicity m) the first order still holds: the dilations near a point of the tangent plane are m sheets C¹-close to it, so the transversal contact persists on each. So Lemma TC needs no reducedness for n = 4, and a type (T) component is bad only if every branch at every real point has degenerate first-order data and, if smooth, degenerate second-order data. Checked at an A₂ cusp with a double tangent plane: one contact on each of the two sheets, splitting like ε^{3/2}, and exponential points (`combined/num/e2beta_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2b |
| **Lemma E₂τ (a real tangent plane at an isolated real point); correction to Lemma E₂** [new]: Lemma E₂ said that Re ω ≡ 0 to all orders whenever dim R(ξ₀) = 2; its proof needs C real near ξ₀. For n = 4 a non-real component has dim R = 2 exactly where it is tangent to its conjugate, at isolated real points. There the first order is blind but the second order gives Re ω = πα²(LV)^{−1}Im H(p, p), with p the real tangent direction: Re ω points along the imaginary part ν_I of the second fundamental form, read in the coordinates of π_T(σ). The pushforward of Trop(W) to ℝ⁴/T_ℝ is balanced of positive degree, so ν_I or −ν_I lies in some projected cone, and that cone carries E_m contacts near ∓ξ₀, with density by Z_m and without Gallinaro, for any s and w*. Exceptions: ν_I = 0 (a 2-jet shared with the conjugate), ν_I on the image of a ray, every cone meeting T_ℝ. With Lemmas E₂ρ and E₂X: for n = 4 every smooth real point of a component that is not real near it gives E_m charts up to second-order degeneracies. Checked on a product of lines (`combined/num/e2tau_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a |
| **Lemma E₂X (two crossing lines)** [new]: for free W and a real covector r vanishing on no ray of Trop(W), the cones with the sign condition do not all cross r^⊥ in the same line. Otherwise at most two cones σ± carry ±x in their relative interiors, and for rational r′ near r the generic fibres of s^{r′} on W have tropicalization the line span σ± ∩ r′^⊥; such curves are cosets of a 1-dimensional torus, so W is invariant under a torus for two independent directions, hence a coset of a 2-dimensional torus, against freeness. For n = 4 the singular sign-changing cones are those with ξ₀ in their span, so Theorem E₂(b) always has an invertible cone when r vanishes on no ray; with Lemma E₂ρ, a real point off real type gives no E_m chart only if r vanishes on a ray and (q-deg) holds | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a |
| **Lemma E₂ρ (a ray where the real conormal vanishes)** [new]: at a smooth real point ξ₀ of C with R(ξ₀) = ℝr and r·v₀ = 0 on a ray of Trop(W) (n = 4), Gordan's condition fails at the two cones next to the ray, and the contact coordinate along the second ray v is decided at second order: (r·v)Re w = −q(v₀)(Re w₀)²/4π, where q(x) = Im II_r(j(x), j(x)) is the second fundamental form of C at ξ₀ paired with r, on the tangent vector with real part x. q depends on v₀ alone and is an indefinite form on r^⊥/ℝξ₀ unless r kills the second fundamental form (a flex, or r^⊥ the osculating plane); balancing at the ray gives neighbours of both signs, so one cone gets E_m contacts when q(v₀) ≠ 0. Nothing uses irrationality, so this also covers omitted rank-one rational coincidences off real type, where Lemma Q makes Theorem E₂ blind at first order: they get E_m charts, with density by Theorem Z_m, and the log-scale charts are needed there only under the degeneracy (q-deg). Checked on two products of lines, one with irrational r and one omitted rational coincidence (`combined/num/e2rho_check.py`) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a |
| **Proposition LSᵢ (attained coincidence values with non-reduced fibres)** [new]: when w* is attained but every component F of χ^{−1}(w*) is non-reduced (χ − w* vanishing to order k ≥ 2), Corollary GG's limit system is degenerate. Theorem LS₂(α) applies with the interior curve F in place of the boundary curve D (u := t, v_ρ := 0, so case (α)): the coincidence row balances κt^k against N₁′/K, and the second row is a Kronecker problem on F, solved by Remark GG₁'s trichotomy when h_F is non-constant. So for s = 1 the exceptional set B only contributes fibres with h_F constant (F a coset, for n = 4) or (ν⁺) failing; for s = 2, positive-dimensional fibres of χ | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4 |
| **Remark GG₁ (Corollary GG without Gallinaro when r − s = 1)** [new]: Corollary GG uses Gallinaro's theorem through Theorem BG in Proposition BR(c). When r − s = 1 (for surfaces: s = 1), the fibre over the coincidence value is a curve F and one linear row is left. Lemma H of `KRONECKER.md` then gives the needed point in each case of the closed subgroup H‴ (dense, rank-2 lattice, inside a line), as soon as the row is non-constant on F; freeness of F is only used in Lemma H to find a puncture with a_P ≠ 0, which non-constancy supplies by the residue argument of Lemma HD. With s = r needing nothing, for surfaces Gallinaro's theorem is needed only at the s = 0 Kronecker charts | P | `combined/BOUNDARY_EAC.md` §6 |
| **Corollary KS₂⁺ (weight 0 at a non-curvilinear component)** [new, conditional on Gallinaro]: when the balance of Proposition NP has weight 0, the normal displacement stays bounded, and the parts of Φ_i that maximise j − o_{i,j} give a polynomial system G(LZ/2πi) = 0 in the normal coordinates, L = ∇S(ξ₀). Near a simple root w₀ the limit is the linear Kronecker system LZ − 2πiw₀ = 0, so Corollary GG gives points under (E) for L and (F) or a non-exceptional coincidence value, as Corollary KS₂ does for curvilinear components. The roots of G at infinity are the positive-weight balances, so a non-curvilinear component fails to give a chart only if no weight in [0, 1) has a simple initial root | P (Gal) | `combined/PRODUCTS_SURFACE.md` §2e |
| **Proposition NP (weighted initial systems at a multiple real component)** [new]: give the normal displacement w = S(y) the weight α, so that the homogeneous part Φ_{i,j} of order o_{i,j} along C′ has size K^{j−(1−α)o_{i,j}}, and keep in each equation the parts that attain the maximum. If for some α ∈ (0, 1) these initial systems have a simple root W₀ ≠ 0 with N^{−1}Im W₀ in the positive quadrant of a corner, Theorem E⁺⁺₂'s proof gives points with |w| ≍ K^α. Theorem E⁺⁺₂ (α = 1 − 1/m) and Proposition UO (α = 1 − 1/m₂) are cases. So are c ≡ 0 for m ≥ 3 (α = 1 − 1/(m − 1), I_i = Q_i + B_i/2πi with m² − 1 non-zero roots) and (TQ) failing, which E⁺⁺₂ only used to describe C. Left: weight 0 (bounded normal displacement, e.g. m = 2 with c ≡ 0). Numerics: m = 3, c ≡ 0, α = 1/2: 8 non-zero initial roots, convergence for K = 10⁴ … 10¹⁴ with |W − W₀| ∝ K^{−1/2} | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2e, `combined/num/np_check.py` |
| **Proposition UO (non-curvilinear multiple components of unequal orders)** [new]: if F₁, F₂ vanish to orders 2 ≤ m₁ < m₂ along C′ = Z(S₁, S₂), with leading forms Q₁, Q₂ without common zeros and c₂ ≢ 0, the displacement w = S(y) has size K^{1−1/m₂}, set by the second equation. The first equation, normalised by its own size K^{d₁−m₁/m₂}, forces w onto a root line of Q₁. So the limit system Q₁(W) = 0, Q₂(W) = −c₂/2πi is square, and W₀ = r₀λ₁ is a simple root of it when λ₁ is a simple root line (Euler's identity and (TQ) give the Jacobian). A corner with N^{−1}Im W₀ in the positive quadrant then gives points as in Theorem E⁺⁺₂, with density as in Corollary Z⁺⁺₂′. Numerics: m₁ = 2, m₂ = 3 at the corner of a generic plane in (ℂ^×)⁴, Newton's method converges for K = 10³ … 10¹², with |W − W₀| ∝ K^{−1/3} and |s₁| down to 10^{−7.8·10⁷} | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2e, `combined/num/uo_check.py` |
| **The n = 4 residue and Lemma G4** [new]: the first test of ROADMAP §7.3 step 1 lists, item by item, what is left of the e = 2 product residue for n = 4 after Lemmas NC, HD and Propositions UD, D2₀⁺. Lemma G4: for n = 4, X and W free and C generically reduced, the components of C cannot all be D2 planes with r = 2. One plane gives an affine plane X; two planes meeting in a line put W in a coset or make its fibres T_v-cosets; two transverse planes make W a product of curves, for which (E) fails only at those two planes, forcing d₁d₂ = 2 and a linear equation whose hyperplane would contain ℂ⁴. So when (E) fails at every real-type component, one has r = 1 and Lemma CYL gives points | P (needs an independent check) | `combined/ASSEMBLY_E2.md` §3a |
| **Proposition UD (the surface log-scale balance without (u-dom))** [new]: Theorem LS₂⁺ assumed (u-dom), that the deleted u-terms are negligible at the depth j₀ of the first non-zero ν_j. Keeping them, and solving the other row by the implicit function theorem, the coincidence row is a double series Σ c_{m,j}(L)u^mK^{−j} (at a corner with ζ = −t real, in u₁^{m₁+tm₂}). Its K⁰-part starts at the coincidence term, and (ν⁺) puts a term on the axis E = 0, so the first edge of the Newton polygon from the coincidence vertex exists; its edge function has at least two terms and hence roots, and Rouché gives points with |u| = K^{−a*}(log K)^{O(1)}. Under (u-dom) this is LS₂⁺'s balance; without it, e.g. |u| ≍ K^{−1/(k−1)} from a u/K term. With Lemma NC, (ν), (ν⁺) and (u-dom) leave the existence residue except at isolated or special points and at corners with ζ ∉ ℝ. No numerical check | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4a |
| **Lemma NC (a coincidence does not hold to all orders)** [new]: Theorem LS₂⁺ needs (ν⁺), that some next-order coefficient ν_j along the chart family is non-zero. If all vanish, the u-deleted chart family lies in X, and on the coincidence branch q·y is constant there (q·ξ₀ = q·v_ρ = 0 and q·log h = log w* on the boundary). So a complex family of dimension 2 lies in X ∩ {q·y = c₀}: for n = 4 (at a point where the family has rank 2) and, for any n, when (ν⁺) fails on an open set of real points of a real-type component (complexify along C′), X lies in a rational hyperplane and is not free. Removes the residue item "(ν⁺) failing" except at isolated or special points; (u-dom) remains | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4a |
| **Proposition Z_LS₂ι (s = 1 density at irrational ξ₀)** [new]: there are no rays, but Dirichlet approximations ω of the direction of ξ₀ give segments p₀ + jω in the chart, and Lemma UF makes G vanish on their curves. Case (β): segments along which K grows by a fixed factor while the offset moves by o(1) (K₀ = |ω|^{1+1/(2n−4)}) are windows of Proposition Z_LS₂β, so (D-free) suffices. Case (α): row 2 has no λL term, so transverse segments (offset moving along ē with L₂′·ē ≠ 0, condition (Seg)) move γ; with (ν₁) the identity of a constant character becomes μ̂·log h(0, γ) − (μ̂·v_ρ/k)·log κ(γ) = const on D, a form on the torus of the functions s^μ(χ/w* − 1)^m, and Ax's theorem under (D-free⁺) leaves only q. For n = 4 outside real type the irrational case is (β). Left: real corner charts at irrational ξ₀. Numerics: n = 4, ξ₀ = (0, 1, √2, √3), one segment of 60 sheets (K growing by a factor 17, offset moving by 0.013) has full rank in degree 2 (cut 1.8·10⁻⁸⁴ \| 1.1·10⁻¹³⁶) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §4d, `combined/num/zls2i_check.py` |
| **Lemma NS (regular ends without schön, any dim W)** [new]: let W̃ be an snc compactification of an irreducible W ⊆ (ℂ^×)ⁿ, e.g. a log resolution of a tropical compactification, with boundary divisors E_i and valuation vectors v_i = ord_{E_i}(s). (a) Near a point of a stratum E_I, s = ∏_{i∈I}u_i^{v_i}·h(u) with h a unit, since div(s_j) is supported on the boundary. (b) Trop(W) = ⋃ cone(v_i : i ∈ I) over non-empty strata (valuative criterion, and monomial valuations). (c) A generic point of an m-cone of Trop(W) lies in relint σ_I with |I| = m. (d) Theorems E_m and Z_m apply there with V = (v_i)_{i∈I}, which need not be unimodular. So Theorem G and Corollary G_Z hold for every W with Trop W good, for a.e. A (composing A with a map preserving span σ moves the contact direction). Every crossing point is a regular corner, so Lemma Q, Theorem GC and the corner charts hold on W̃. Left of "W not schön": E_m-type contacts whose direction is forced onto a lower-dimensional cone σ_I | P (needs an independent check) | `combined/END_ROUCHE_GENERAL.md` §3(c) |
| **Lemma EI (an invertible cone at R = 0)** [new]: for free W and L of rank 2, if L·V_σ is singular at every maximal cone of Trop(W), then some ray lies in ker L. The ray graph is connected through codimension one, singularity propagates the complex line ℂLv along paths avoiding ker L, and the rays span ℝⁿ while L(ℝⁿ) spans ℂ². So Theorem E₂(a) has an invertible cone unless a ray lies in ker L(ξ₀). On an open set of real points of a real-type component that forces C′ + ℂv_ρ = C′, the setting of Theorem RO₂. R = 0 needs n ≥ 5 (Euler: ξ₀ ∈ ker L). For Theorem E₂(b): at a sign-changing cone σ, L·V_σ is singular iff the crossing line span σ ∩ r^⊥ lies in ker L(ξ₀) (for n = 4: ξ₀ ∈ span σ); the exception is a line of contacts inside a 2-cone, an R-orbit chart not written out | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2a |
| **Proposition Z_CYL (density for D2 with r = 1), Lemma AP** [new]: when W = W′ × ℂ^× in coordinates with R = ℚe_n, lift a good ray of X′ × W′ to X along a branch y_n = g(y′) that is unramified at infinity (U). Then y_n = γ₀𝔪 + τ with τ tame, and τ = c·log u + (series). Along the ray, G = Σ_k G_k(y, s′)s_n^k becomes Σ_k A_k(𝔪)e^{kγ₀𝔪}. Lemma AP: a finite sum of complex powers 𝔪^a(log 𝔪)^b times convergent series that is small at all integers of a progression vanishes, because its leading part is almost periodic in log 𝔪. With it: Re γ₀ ≠ 0 separates by growth; γ₀/2πi irrational by frequency (Lemma 5 of DENSITY_EM); a rational slope a/b gives, on a residue class mod b, a modified ray curve of rational direction (ω′, c₀) on which G vanishes. (ND) holds there by Ax on the lifted curve 𝒟_X (dimension n against n − 1) and freeness of X and W′. End-type rays with Re γ₀ ≠ 0 are E_m contacts at cone(v_P, ∓e_n), covered by Theorem Z_m; with Re γ₀ = 0 a vertex argument in the exponentially small u reduces to the same cases, and the projection of the dense modified curve to X × ℂ^× is dense. Left: ramified (U), now Proposition Z_CYL′ (next row) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §1 |
| **Proposition Z_CYL′ (ramified branches)** [new]: without (U) the lifted branch is y_n = γ₀𝔪 + P(𝔪) + τ with P a finite sum of γ_j𝔪^{a_j}(log 𝔪)^{b_j} of intermediate size (Newton–Puiseux at rays of type (c1)). Re γ₀ ≠ 0 separates as before; Re P ≢ 0 separates by growth faster than any power, so Lemma AP applies to the dominant term; Re P ≡ 0 gives slow phases e^{ikθ} (θ′ → 0), which the frequency argument absorbs for irrational c₀; for rational c₀ they separate the k themselves, on windows of the local wavelength 1/θ′, where e^{ikθ} is e^{ikt} up to o(1) and the integers become dense in t. This uses only smallness, so the vertex case (iii) follows too. Left: ramified end-type rays with Re γ₀ ≠ 0, where L(ζ)e_n = 0 makes the E_m contact degenerate. Numerics: n = 3, lift y₃² = i(y₂ + c₃) on the type (c1) ray, y₃ = i√(2π𝔪) + O(𝔪^{−1/2}); 60 ray points have the full degree-2 rank 19 (cut 1.4·10⁻²⁹ \| 3.1·10⁻¹²¹) | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §1, `combined/num/zcyl2_check.py` |
| **Lemma D2₀ (the two-scale core when C′ = R_ℂ)** [new]: in the D2 setting with C′ = R_ℂ (forced for n = 4), Taylor expansion in the quotient coordinates y′ = π(y), whose top forms vanish on R_ℂ, gives y′ = −b(y/|y|) + O(1/|y|) at every point of X in the directions where C = C′ is smooth, with b := M^{−1}c of degree 0. So exponential points there need e^{−b(ζ)} ∈ W′. Constant first-order data along an R-orbit means b ≡ b₀ on R_ℂ (b is rational on ℙ¹), and then the component carries no exponential points unless e^{−b₀} ∈ W′. For free X and n = 4, a generically reduced C has another component. So the core is a missing component, not a missing chart. Left: n ≥ 5 with π(C′) ≠ 0 | P (needs an independent check) | `combined/PRODUCTS_SURFACE.md` §2d |
| **Theorem M2_P, Corollaries M2g and M2g_ℝ (products with a free surface, assembled)** [new]: a table of existence-good and density-good components of the cone C by type: no real points; smooth real points of C (the Theorem PS rows with density added); real points singular in C or on the component; curvilinear non-reduced; (E) failing (D2 cases r = 1, A, B). EAC holds when some component is EG, and density when some component is DG. Corollary M2g: for W free and schön and X₀ with a generically reduced cone, density holds for almost every g ∈ GL_n(ℂ). For n ≤ 4, gC has no real points for almost every g (an incidence count), so Corollary G_Z applies. For n ≥ 5 the real locus is not negligible, but R(ξ₀) = 0 at generic real points, so Theorem E₂(a) and Z_m apply. M2g_ℝ: real X with a real-type component, via GG and ZI [Gal]. The check found two density gaps: D2 with r = 1 (in the residue) and KS₂ points (closed by Corollary Z_KS₂, Theorem ZI with the KS₂ limit system at simple roots with (I)) | P (needs an independent check) | `combined/ASSEMBLY_E2.md` |
| **Lemma ZR_V, Theorem E₂_V, Lemmas E₂′_V and TC_V, Lemma RP, Corollary Mg_V (non-products with surface fibres, part 1)** [new]: Lemma ZR_V: at a non-degenerate K-adic end chart (KGER) on a maximal cone σ = cone(V) of the fibre fan Σ, the contacts with Re ζ ∈ span V form a maximal totally real manifold M of the component C′; θ = Im ζ/2π is a local diffeomorphism mod span V, the generic relation lattice Q has qV ≠ 0 on Q ⊗ ℝ, and off a meagre set no rational vector lies in the row space of L(ζ) unless C′ lies in a rational hyperplane; then Proposition ZR′ gives (ZR), so density at end charts needs no irrationality condition (any e). If C′ ⊆ q^⊥ the charts are aligned resonances (covered by Theorem Z_m for products, open for non-products). Theorem E₂_V: Lemma E₂ with Σ and KGER at the perturbed contact, TRI there by total reality; the sign condition from Σ's codimension-one connectivity and the fibre lattice U = span Σ. Lemma RP: for almost every g, gC has no real points (n ≤ 2e) or has regular real points with R = 0. Corollary Mg_V: density for almost every g ∈ GL_n(ℂ), every e, under (CI), a generically reduced cone and TRI*. Numerics: n = 4, R = ℝr, an end where GER's leading system has no torus solution, K to 6400, with a control cone | P (needs an independent check), N | `combined/SURFACE_FIBRES.md`, `combined/num/e2v_check.py` |
| **Proposition Z_q, Corollary Z_KV′, Lemma T (end charts on rational hyperplanes, non-products)** [new]: let e = 2, V free and irreducible with (CI), and C′ ⊆ q^⊥ a component with a non-degenerate regular contact on a maximal cone of Σ. The exponential points are Zariski dense. The hyperplane forces qV·Re ω₀ = 0, so −Re ω₀ has a fixed direction ā ⊥ qV, and the leading face of the u-expansion of a test function is a vertex or an edge parallel to qV = m₀d₀. Along that edge e^{⟨d₀, w̃⟩} = e^{h̃(κ)} on the sublattice (qE)·κ ∈ m₀ℤ, with h̃ = (q·ỹ − qE·log γ(ỹ))/m₀ tame (q·ỹ has no log K drift, since q lies in the conormal of C′). The vertex-case ray argument then gives Σ_k f_{j₀+kd₀}(y)γ^{−kqE/m₀}e^{kq·y/m₀} = 0 on an open subset of X, and Lemma T (Lindemann–Weierstrass along an algebraic curve) excludes it unless q·y is constant on X. With Lemma ZR_V(3): for e = 2 every non-degenerate contact on a maximal cone of Σ gives density (Corollary Z_KV′). For e ≥ 3 under (OPEN) (directions of Re ω₀ open in (Q_CV)^⊥). Numerics: chart structure and a non-free control on C′ ⊆ e₄^⊥ with a y-dependent fibre | P (needs an independent check) | `combined/SURFACE_FIBRES.md` §2b, `combined/num/zq_check.py` |
| **Lemma X₂, Theorem PS_V (non-products with surface fibres, part 2: smooth real points)** [new]: at a real point ξ₀ the K-adic Kronecker charts see the K-adic tropical surface T = T(ζ₀), a balanced 2-complex. For G real and proper on T, the pushforward G_*[T] has constant density on ℝ², equal to that of the recession fan (m); near 0 it is that of star₀(T) = Trop(T₁(ξ₀)) (m₀). If m > m₀, ker G meets T away from 0, transversally at generic ξ₀, and the cell chart (Corollary EK_e) puts an exponential point over every lattice point near Kξ₀: no Kronecker, coincidence or (E) condition. For rational G, m > m₀ means solutions of s^G = c on the fibre escape like K^a, a ≠ 0. Theorem PS_V tabulates E₂_V (now also for rational r: Lemma Q concerns the limit fibre, not Σ), cell charts, GG_K and GG at a = 0 [Gal], with density by Lemma ZR_V or ZI_KK under (I), off rational hyperplanes. Left: omitted coincidences at non-transverse crossings (coupled log-scale charts) and components in rational hyperplanes | P (needs an independent check) | `combined/SURFACE_FIBRES.md` §5 |
| **Theorem CC_ED (non-products with surface fibres, part 3: omitted coincidences, equal degrees)** [new]: if each fibre equation has coefficients of a single y-degree, the fibre over y = Kζ₀ + Z is the member W(ζ₀ + Z/K, 1/K) of the algebraic family W(ζ, τ) = {τ^{D_j}G_j(ζ/τ, s) = 0}, whose centre is the limit fibre T₁(ξ₀). Near a boundary point of a schön W the family is s = u^V h(u; ζ, τ), so the coincidence row acquires, at the same order 1/K as the X-term N₁′, the coupling 2πi(∂_ζ f·Z + ∂_τ f) with f = log(s^q/w*). Theorems LS₂(α), LS₂(β), LS₂c, GC and BC₂ then hold for V with N₁′ replaced by N_V := N₁′ + coupling; (ν) becomes (ν_V), and the two are independent. Numerics: a corner chart with N₁′ ≡ 0 on the chart family (the product chart absent) where a degree-0 y-dependence of the omitted value carries points with |u₁| ≍ log K/K to K = 10³⁰, the coupled prediction exact to 2·10⁻²⁸. Heuristic (not used): the omitted-coincidence charts are the e = 1 K-adic charts on the coincidence curve 𝒞 ∩ {s^q = w*(1 + ϖ/K)}; the corner chart is its edge chart and the sign condition the transversality of the crossing | P (needs an independent check), N | `combined/SURFACE_FIBRES.md` §6, `combined/num/cc_check.py` |
| **Proposition E⁺₂_V, Corollaries Z⁺₂_V and KS₂_V (non-products with surface fibres, part 4: non-reduced real components)** [new]: Theorem E⁺₂ with the regular end of W at a corner replaced by the K-adic end of the fibre along σ (TRI* at real points, symmetric under ξ̂ ↦ −ξ̂). The fibre drift α = E(v log K + log τ̂) enters the composite Newton polygon only strictly below the steepest edge, or at slope ≤ 0: through f₁ by the order-of-vanishing comparison of Proposition E⁺_V, through the curve f₂ = 0 because each correction carries a power of ε and ∇^iF₁ = O(λ^{m−i}) on the leading curve. Density (Z⁺₂_V) under (NT) at a simple edge root, with the log-Puiseux approximants of Theorem Z_E⁺ along lattice rays. Blind case (KS₂_V): at a transverse crossing of ker(∇S; ∇F₂) with the K-adic surface the KS₂ limit system is solvable on the whole orbit, so every lattice point near Kξ₀ gives a point, with no Gallinaro, (E) or (F); at other crossings, as Corollary GG_K [Gal]. For D2 only the structure lemma transfers | P (needs an independent check) | `combined/SURFACE_FIBRES.md` §7 |
| **Theorem M2_V (non-products with surface fibres, assembled)** [new]: Definition G₂V lists, by component type of C, the existence-good and density-good data for a non-product with (CI) and surface fibres: KGER contacts on Σ (density by Lemma ZR_V off rational hyperplanes) and face contacts (FK_V, FG_K); E₂_V and E₂′_V at smooth real points with dim R ≤ 1, now including rational r; cell charts at transverse K-adic crossings (no Kronecker, coincidence or (E) condition; density by ZI_KK at points with (I)); GG_K at other crossings [Gal]; omitted coincidences under (ED) (Theorem CC_ED); TC_V; E⁺₂_V and KS₂_V at curvilinear non-reduced components. Theorem M2_V: one EG component gives EAC, one DG component density. The residue §4.2: degenerate contacts and TRI failures, no transverse crossing together with (E) failing or omitted coincidences without (ED), non-curvilinear components, D2 charts, and density on components in rational hyperplanes (aligned resonances; a non-product Theorem Z_m is missing) and at the log-scale charts | P (needs an independent check) | `combined/ASSEMBLY_E2.md` §4 |
| **Theorem ZI_FK (density at non-product face charts)** [new]: at the points of Theorem FK_V (a face contact of a non-product with K-adic boundary variety Γ^{(v′)}, Λv′ = 0), the exponential points are Zariski dense under (I), or under (ZR) for the limit problem, when Γ is cut out transversally and dh is invertible on it. The proof is Theorem ZI's face case with Theorem ZI_K's normalisation (w₀ with Lw₀ = 0, available because Λv′ = 0) and its slow phases | P (transcription) | `combined/FACE_KRONECKER.md` §6 |
| **Theorem ZI_K** [new]: density for non-products at every non-degenerate maximal-cone K-adic chart (Theorem KGER), irrational or under (ZR). It uses the normalisation y = ζ₀/ε + log(1/ε)w₀ + η̃ and t = ε^vτ, and an expansion in ε, ε^{1/N} and log ε, with slow phases treated as extra almost-periodic variables | P (needs an independent check) | `combined/DENSITY_IRRATIONAL.md` §5b |
| **Theorem KGER, Theorem G_V** [new, after the review]: End–Rouché with K-adic boundary coordinates. It is needed for non-products whose fibre coefficients have different y-degrees: some coordinates then sit on the logarithmic scale. Generic existence for non-products in the real-part regime, for a.e. linear position, under (CI) and TRI | P (needs an independent check), N | `combined/FIBRE_FAN.md`, `num/kger_check.py` |
| **Theorem Z_m, Corollary G_Z** [new, after the review]: the exponential points of Theorem E_m are Zariski dense when X is free and the top forms are generically reduced, for every dim W. So Theorem G gives Zariski-dense exponential points | P (needs an independent check), N | `combined/DENSITY_EM.md`, `num/density_check.py` |

## 3. Cross-checks: the two sessions see the same mechanism

The disproof side's diagnosis of why every counterexample failed (`ATTEMPTS.md`, "The common
mechanism") lines up point by point with the proof side's Lemma G / Speed Lemma picture.

| Disproof side (EAC, existence) | Proof side (WACP, no escape) |
|---|---|
| Solutions leave compacta only through an **end** of the solution space, governed by an initial (tropical) system | Asymptotic charts at infinity: **walls and corners** of a toric compactification, with initial forms on each (`LEMMA_G.md` §§2–5) |
| Escape needs the initial system to degenerate. Complex-analytic degenerations (rational frequencies, vanishing coefficients) occur for countably many x | Degeneration of leading coefficients is the zero set of a nonzero Θ ∈ E₀[P]. Genericity, Θ(P(r)) ≠ 0, excludes it (`LEMMA_G.md` §1) |
| Measured escape rates toward a degenerate parameter: \|y\| ~ 1/dist (rational frequency), \|y\| ~ log 1/ε (vanishing coefficient) | The non-generic escape example x′/x ≈ −λ₁′/(λ₁ − 1) (`BADPOINT.md` §6): blow-up at a special parameter, with the same type of rate |
| Real-analytic degenerations (ℝ-relations among frequencies) can occur on uncountable sets, but Kronecker density *creates* solutions there | **Consistent, no gap.** In Wilkie's normal form the frequencies are integers. An x-dependent frequency like e^{xy} becomes an extra unknown w = xy, and ℝ-relations turn into slopes and arguments on the *solution* side, which the walls handle. Genericity is only ever needed for complex-algebraic non-vanishing |
| Light cone and Proposition D: infinitely many solutions on far lattice sheets | Pinning: discrete pinned sets spaced about 2π/\|l\| on walls (`PINNING.md` §4) |
| `Shape.lean`: a witness has uncountably many escape points | WACP: no escape along generic segments. **The bridge (§4.2) makes these one statement** |

**Corrections found by crossing the two sessions.**

1. *Proof side, `N2_WACP.md` §5*: "even a complete WACP(N = 2) gives no class of formulas for
   which quasiminimality follows". This is too pessimistic. WACP(N) gives every existential set
   defined by a non-singular N-system (Bridge Theorem), and every one-variable formula of
   exponential complexity N − 1 (Corollary 2). The remark is right only about the full conjecture
   through Wilkie's Theorem 1.
2. *Disproof side, Proposition D*: the sketch's step "solution count locally constant in x,
   positive for large \|x\|" is not meaningful. Under its own hypotheses the count is infinite for
   every x, and Φ need not be proper on exp⁻¹(W). Example: Φ = y₁² + y₂², W = {s₁ + s₂ = 1}
   (`PROP_D.md` §4). The conclusion is true, and is now proved by a different argument (§4.1).
3. *Theorem B* (disproof side), re-checked: correct. The elimination step needs the rescaling
   z ↦ z/N when the eliminated exponent has coefficient ≠ ±1. The setup mentions this but the
   proof does not, so it should be made explicit. *Done in review (REVIEW.md #F3).*

## 4. New in this session

### 4.1 Theorem E (End–Rouché): a rigorous existence theorem in the open EAC region

`combined/PROP_D.md`. Exponential points of {Φ = x} × W are parametrised along an end of W by
y = v·w + α + L(e^w) + 2πik. Rescaling w = Kω, k = Kθ turns Φ(y) = x into
p_θ(ω) + O(1/K) = 0, where p_θ(ω) = Φ_d(vω + 2πiθ). Rouché then gives a solution for every large
K, provided p_θ has a zero in the left half-plane, and that holds under (⋆).
* Under the disproof side's hypothesis Φ_d(iξ) ≠ 0, the symmetry p_{−θ}(ω) = ±p_θ(−ω) gives (⋆)
  for any curve W, free or not.
* Numerically confirmed: solutions sit exactly where predicted, w/K → ω₀ with error ≈ 1.36/K,
  residuals 10⁻³⁵ (`combined/num/end_rouche_check.py`).
* For n ≥ 3 this is in the region the survey lists as open. It is not among the proved cases I
  checked (Aslanyan–Gallinaro §3; Mantova–Masser Thms 1.1–1.2), but the method is elementary
  and an expert should confirm novelty.

### 4.2 The bridge: WACP ⇒ countable/co-countable (Lean core)

`combined/BRIDGE.md` and `lean/Combined/`.
* `Combined.lift_exists`: path continuation. A lift through non-singular solutions that never
  escapes, with no bad points over the path, exists on all of [0, 1].
* `Combined.proj_compl_subset_of_noEscape`: combined with the proof side's
  `CexpQM.compl_subset_of_segment`, this gives π(G)ᶜ ⊆ N, with N countable.

So WACP(f) implies that {x : ∃w (f = 0 ∧ J ≠ 0 ∧ Q ≠ 0)} is ∅ or co-countable.

### 4.3 The combined conditional theorem

> If the proof side's N = 2 argument is correct, then {x : ∃y ψ(x, y)} is countable or
> co-countable for **every** quantifier-free ψ of exponential complexity ≤ 1. That covers one
> genuinely new exponential besides eˣ and eʸ, such as e^{xy}, e^{y²} or e^{e^y}, with any
> equations and inequations.

This is BRIDGE.md Corollary 2 with N = 2. It closes the disproof side's residual one-variable
loophole (iterated exponents plus an inequation) at depth 1. It also extends the proof side's
Theorem N to nested anchors. More generally, the whole one-variable fragment follows from WACP
for all N, with no further idea needed.

### 4.4 Second round: the End–Rouché method for arbitrary V, and what Bays–Kirby needs

`combined/END_ROUCHE_GENERAL.md`, numerics in `combined/num/ger_check.py`.

* **Theorem GER (paper proof).** For any V and any unimodular cone σ that is regular for V's
  equations, an isolated solution of the leading system on σ with the sign condition gives
  infinitely many exponential points. The leading system consists of the y-top forms at
  Vω + 2πiθ, coupled with the initial forms in the orbit coordinates τ. The points sit at the
  predicted positions.
  * It contains Theorem E (σ a ray, products with a curve).
  * It contains Theorem E_m: products with dim W = m, at regular ends; for schön W these exist on
    every maximal cone.
* **The criterion is real, and not automatic.** In the disproof side's Construction 8 (outside
  every proved EAC case), it holds on 4 of the 12 flag cones of Trop(W). On each of those 4,
  Newton started at the predicted point finds exponential points for every x tested, with
  |y/K − ζ₀| ≈ 1.5/K (*review:* 1.5/K to 2.8/K, depending on the cone; REVIEW.md §7). On the
  other 8 there is no admissible root for |θᵢ| ≤ 3.
* **Honest limitation.** The σ = 0 case (imaginary directions only) needs π₁ to be dominant, so
  on its own it stays inside the known Brownawell–Masser class.
* **Bays–Kirby transfer.** Theorem 11.6 (generic Γ-closedness over a countable K) needs EAC only
  at K-generic points of K-definable families. All the Zariski-open parts of the criterion hold
  there automatically. Only the real sign condition does not transfer. So, on this route, the
  conjecture comes down to two residual classes:
  1. families that are degenerate on every regular end. Here the multi-scale charts are needed,
     and they are exactly the walls and corners of the proof side's Lemma G, used for existence
     instead of no escape;
  2. real loci, needing a Kronecker-type argument, the mechanism the disproof side saw in every
     real-degenerate construction.

  (An earlier "second-order" sketch for class 2 turned out to add nothing beyond Theorem E;
  see §4.5.)

### 4.5 Third round: the Kronecker mechanism (`combined/KRONECKER.md`, `num/kronecker_check.py`)

* **Lemma R.** At a puncture direction v with Φ_d(v) ≠ 0, Theorem E fails exactly when
  Φ_d = λR with R a *real form hyperbolic in direction v* (Gårding). So the blind spot of the
  End–Rouché method is a classical class of polynomials, and such R have (n − 1)-dimensional real
  zero sets.
* **Theorem K (paper proof).** Take a real zero ξ₀ of Φ_d with ℓ = ∇Φ_d(ξ₀) ≠ 0. On the sheets
  p ≈ Kξ₀ the equation linearises to ℓ·log s + Φ_{d−1}(ξ₀) = −2πi·ℓ·p. If the closure of ℓ·ℤⁿ
  meets the image of ℓ·log s (on the universal cover of W) suitably, exponential points exist on
  every far sheet, with e^y in a *compact* part of W.
  * **K1 (dense case).** If ℓ·ℤⁿ is not discrete, this always holds for free W, by Kronecker plus
    a connectivity lemma: ℓ·log s meets every line.
  * **K2 (rational case).** If ℓ ∈ ℂ·ℚⁿ, it holds iff a character s^q of W takes one specific
    value.
* **Theorem P.** For X × W with X = {Φ = x} a hypersurface (d ≥ 2) and W a free curve,
  exponential points exist for every x, except in two explicit non-generic residues:
  * all puncture directions are zeros of Φ_d; or
  * Φ_d is real hyperbolic, its simple factors are rational hyperplanes, and a coincidence
    condition holds on Φ_{d−1} and on W.
* **Theorem Z_K.** For real top forms with a simple factor that is not a rational hyperplane
  (e.g. any irreducible indefinite real quadratic form, such as the light cone), the exponential
  points of X × W are **Zariski dense** for every free curve W and every x with X irreducible.
  As far as I could check this is a new case of EAC (dim π₁(V) = n − 1, n ≥ 3); it needs expert
  confirmation.
* **Theorem Z_E.** In Theorem E's case, the solutions are exponentially close to an algebraic
  family, because the end coordinate is about e^{−c|y|}. A defining equation of a proper
  subvariety would then be exponentially small at the lattice points of an open cone, which an
  algebraic function cannot be. So Theorem E's points are Zariski dense too.
* **Theorem P′.** Combining these: for X × W (X an irreducible hypersurface of degree ≥ 2, W a
  free curve), the exponential points are **Zariski dense**, i.e. EAC holds, outside an explicit
  non-generic residue.
* **It explains the disproof side.** Its Construction 7 (light cone: 6–7 solutions on every
  sheet t·(3,4,5), at the points where s₁³s₂⁴ = s₃⁵) is exactly K2 at a rational isotropic point.
  Its Construction 3 (y₁y₂y₃) is K2 on coordinate hyperplanes.
* **Numerics.** Both cases were checked at 50 digits: irrational isotropic directions of the
  light cone (K1), and y₁y₂y₃ + lower terms (K2). From K = 1000 on, every case converged near the
  predicted point, with |Φ(y) − x| ≤ 10⁻⁴¹ and an independent membership check of e^y in W.

### 4.6 Fourth round: general varieties (`combined/GENERAL_V.md`, `num/general_kronecker_check.py`)

* **Theorem GK (paper proof).** Let V = Z(Φ₁..Φ_e, G_{e+1}..G_n) with Φ_k ∈ ℂ[y], and let ξ₀ be
  a real direction at infinity of X = π₁(V). Then near the sheets 2πiKξ₀, V behaves like a
  product of X's tangent data at infinity with the **limit fibre** T₁(ξ₀) = {G^top(ξ₀, τ) = 0}.
  * The secondary equations L(log τ + 2πiδ) + c = 0 have constant coefficients, by Euler.
  * Exponential points exist whenever h = L log τ + c on T₁(ξ₀) meets −2πi·closure(Lℤⁿ) at an
    étale point.
* **Curve fibres (dim π₁(V) = n − 1).**
  * GK1: if X has a real direction at infinity, Lemma H applies to the limit fibre.
  * D′_gen: if X has no real direction at infinity, the sign condition of the exponential-scale
    theorem is automatic.
  * Theorem Z_GK1 gives Zariski density for real top forms.
* **Dense case (GK2).** If Lℤⁿ is dense in ℂ^e, which needs n ≥ 2e + 1 and is generic for
  complex X with real directions at infinity, every point of the limit fibre works. So existence
  holds for such V with dim π₁(V) ≥ (n + 1)/2.
* **Real X with e ≥ 2: Lemma H_e (amoeba–plane).** If Trop(T₁) meets E = ker G only at 0, and
  some maximal cone is transverse to E, then every translate of E meets the amoeba of T₁. The
  proof uses rational approximation, Sturmfels–Tevelev pushforwards, Zariski density of real
  tori, and Bergman's logarithmic limit sets to exclude escape. Corollary GK3 then gives
  exponential points, under an isolatedness condition (b′) that is generic but not proved in
  general.
* **What remains for general V.** Mixed real/complex subgroups H, non-transversal tropical
  intersections, (b′), and Zariski density in the dense case. In the rational case the condition
  becomes torus-coset intersection, where the multiplicative half of rotundity enters.
* **Numerics.** Three non-product varieties whose fibres move with y:
  * curve fibres in ℂ³ with a light-cone X, outside every proved EAC class;
  * surface fibres in ℂ⁵, in the dense case;
  * surface fibres in ℂ⁴ over a real X, in the amoeba–plane case.

  All 60 runs converged at 30 digits, with residuals ≤ 10⁻²², and the secondary prediction was
  accurate to O(|δ_⊥|/K).

### 4.7 Fifth round: the range 2 ≤ dim π₁(V) ≤ n/2 (`combined/LOW_PROJECTION.md`, `num/realpart/`)

* **Why it is different.** Here X = π₁(V) generically has no real directions at infinity
  (C_X ∩ iℝⁿ = {0} on an open dense set of coefficients). So the Kronecker mechanism is
  unavailable, and |Re y| ≥ (c − o(1))|y| on X.
* **Lemma O and Theorem R (products).** Exponential points can escape only on the exponential
  scale. As a result, X × W has infinitely many exponential points iff the real-part cone
  Re(C_X) meets the relative interior of a maximal cone of Trop(W), up to non-degeneracy:
  * if Re(C_X) ∩ Trop(W) = {0}, there are only finitely many;
  * otherwise Theorem E_m gives infinitely many.

  In this range, **EAC becomes a statement of real algebraic geometry.**
* **Theorem RB.** Real parts of complex k-cones without real points meet every real subspace of
  dimension ≥ n − k. The proof is a finite complex projection onto ℂ^k, hitting the imaginary
  axis.
* **Theorem OD.** If n = 2k, deg C_X is odd and C_X ∩ C̄_X = {0}, then Re(C_X) = ℝⁿ. The proof is
  a parity count over the fixed points of ζ ↦ 2v − ζ̄. So EAC holds for X × W with W schön.
* **Conjecture RI (open).** Re(C) meets every tropical fan of complementary dimension.
  * RI implies EAC for complex products in this range.
  * A counterexample to RI would give a free rotund product with finitely many exponential
    points, refuting EAC and Zilber's conjecture, though not quasiminimality by itself.
* **Evidence.** Even-degree cones genuinely leave gaps: Re(C) misses up to 94% of directions.
  Still, no balanced fan avoided Re(C) in any test:
  * 240 random fans on quadric cones;
  * adversarially optimised fans (hits persist near "fold planes");
  * 30 fans on pairs of complex quadrics, 20 on odd cubics, and 18 three-dimensional fans in ℂ⁵
    with k = 2 < n/2.

  An early apparent counterexample turned out to be a coarse-sampling artefact; that episode is
  documented in the note's §6.

### 4.8 Sixth round: Conjecture RI when dim π₁(V) = 2 (`combined/RI_DIM2.md`)

* **Theorem A (weak RI, proved).** Let n ≥ 4, let C ⊆ ℂⁿ be a complex algebraic cone of
  dimension 2 without real points, and let Σ be a balanced (n−2)-fan. Then Re(C) ∩ Σ ≠ {0}, with
  no degree hypothesis. The proof has two ingredients:
  * the circles Re(ℂζ) are images of Hopf fibres, a class of order deg C in H_1(S(C));
  * Σ, oriented against a plane P and weighted by W_σ|det(σ,P)|, is a cycle (balancing), whose
    linking number with S(P) is the positive stable degree.

  So **Lemma O never applies when dim π₁ = 2**: there is no EAC counterexample of that type.
* **Strong contact.**
  * Theorem B: for almost every real linear image of C, Re(C) meets the relative interior of a
    maximal cone. Lemma S makes the transversality of Theorem R(ii) automatic. Hence infinitely
    many exponential points.
  * Theorem C (n = 4): under a generic local condition on C alone, the components of
    ℝ⁴ ∖ Re(C) are convex cones in half-spaces (fold signature, then Tietze for cones). The
    contact is then at an interior point.
  * Numerically, 7 of 7 cones have convex complement components.
* **Open.**
  * Degenerate contact.
  * dim π₁ ≥ 3: circles no longer link, and folds can be concave (§7 of the note).
  * Non-products.
* **Correction.** A "9% missing" figure in `LOW_PROJECTION.md` §7 was a least-squares artefact;
  the true figure is 0.5%. It was found with an exact slicing method. That method's first version
  had a root-ordering bug, caught because membership depended on the slicing plane.

### 4.9 Seventh round: dim π₁(V) ≥ 3 (`combined/RI_HIGHER.md`)

* **Theorem MA (proved).** For every k, let C be a k-dimensional cone without real points and Σ
  the stable intersection of k tropical hypersurfaces with full-dimensional Newton polytopes,
  i.e. Trop of a generic complete intersection. Then Re(C) ∩ Σ ≠ {0}.
  * Proof: the functions h_{Δ_j}∘Re are continuous psh exhaustions on C.
  * A Lelong–Jensen argument (Lemma J) shows that their mixed Monge–Ampère measure on C is
    non-zero.
  * A mixed-volume criterion shows that it is supported over Σ.
* **Strong contact is automatic** near maximal cones, because the measure is a pull-back by
  π_σ. It fails only when some π_τ(C) is a complexified real subspace.
* **Consequence.** For products X × W with W a generic complete intersection, Lemma O never
  applies in any dimension k ≤ n/2. Generically, Theorem R(ii) gives infinitely many exponential
  points.
* **Proposition L.** Weak RI holds for every fan if C contains a complex linear subspace of
  dimension ≥ k/2 (hard Lefschetz in the equality case).
* **Why topology fails for odd k.** For smooth complete-intersection ℙ(C) and odd k, there are no
  transfer classes in degree k − 2, so every linking functional is unconstrained.
* **Open.**
  * dim π₁ ≥ 3 with W not a complete intersection: a general tropical cycle is not a positive
    product of divisors.
  * Degenerate contact.

### 4.10 Eighth round: W not a complete intersection (`combined/RI_NONCI.md`)

* **Theorem P (proved).** Call Σ′ *contact-good* if, for a.e. real linear image, a cone has a
  submersive contact point with it. Then all stable sections Σ′ · Y(Δ_{j+1}) ⋯ Y(Δ_k) by
  full-dimensional tropical hypersurfaces are good.
  * Base cases: ℝⁿ, linear spaces, and every balanced codimension-2 fan (via `RI_DIM2.md`
    Theorem B).
  * Proof: mollified tropical current, Lemma J, a no-mass-at-0 estimate, translation of the
    hypersurfaces, and the fan displacement rule.
* **Corollary P.** Weak RI holds for W = W₂ ∩ t₃V(g₃) ∩ ⋯, with W₂ any codimension-2
  subvariety and generic t_i. This includes linear spaces whose matroid is an iterated
  truncation of a corank-2 matroid.
* **Theorem AP.** Set-theoretic sections by degenerate tropical hypersurfaces are also good.
  This covers products and gives a new proof of RB.
* **Lemma Sub, Lemma Cyl.** Subspace and cylinder reductions.
* **Correction to the first draft.** Hypersurfaces inside subtorus cosets do not have the
  set-theoretic intersection as tropicalisation.
* **Open.** Irreducible fans of codimension ≥ 3 outside this class, for example Bergman fans
  of non-erectible matroids.

### 4.11 Ninth round: matroid fans (`combined/RI_NONCI.md` §7)

* **Lemma E.** A degenerate polytope Δ can be used in Theorem P if it is positive on the
  partial product. The test is that cone(Σ ∩ U_Δ) contains no line. The result is then the
  stable intersection.
* **Lemma M.** The simplex Δ_A is positive on B(N) iff A spans N. The proof is by exact covers
  by flats.
* **Proposition Q.**
  * Modifications along principal modular cuts are hypersurface sections by simplices.
    Positivity holds iff the extension is free, which is the truncation case.
  * Non-principal cuts (union-flat case) admit no convex modification function.
* **Proposition T.** In corank 3, M is a truncation iff the ≥ 3-point lines of M* are disjoint
  or concurrent.
* **Smallest open case.** M_△, the dual of a triangle with three side points (7 points, top
  case), with explicit exponential equations. It is not reachable through matroid fans; other
  routes are open.

### 4.12 Tenth round: weak RI for B(M_△) (`combined/RI_NONCI.md` §8)

* **Theorem P♯ (proved).** Positivity can be dropped. It suffices that the zero set Z of
  h_Δ − ℓ on Σ′ lies in the target fan. Then either Re(AC) meets Z, or u is an exhaustion on
  supp S and Theorem P goes through.
* **Corollary M.** For corank 3, B(M) is good whenever some element v is a principal extension
  of M∖v. The reason is that Z lies on the graph of the modification function, which is inside
  B(M).
* **Weak RI for B(M_△).** Take v = a vertex of the triangle. So for W the linear space with
  matroid M_△ and any 3-dimensional X without real asymptotic points, Lemma O never applies to
  X × W.
* **Checks.**
  * The modular cut is principal.
  * The displacement-selected cones and the zero set lie in B(M_△).
  * The set-theoretic intersection does not.
  * Among all 81 candidate matroids N, none gives a positive polytope.
* **Still open.**
  * Strong contact for B(M_△).
  * Corank-3 matroids with no principal element.
  * Corank ≥ 4.

### 4.13 Eleventh round: good fans give exponential points; hypersurface sections (`combined/GOOD_FANS.md`)

* **Headline (new; needs an independent check): Corollary W.** For 2 ≤ k ≤ n/2, every balanced
  fan of codimension k with positive weights is good. This is the weak form of Conjecture RI,
  in full.
  * *Review (REVIEW.md #A1–#A3):* checked once. Two gaps were repaired: Lemma T's incidence
    count, and the exceptional sets of the non-closed sheet currents. The repaired proof does not
    use k ≤ n/2, so Corollary W holds for 2 ≤ k ≤ n − 2, and k = n − 1 is Theorem RB. Now [P];
    an independent specialist check is still advisable.
  * **The proof is an induction on k through sweeps** (Theorem SW). Σ′ = F + ℝw is good by
    induction and Lemma Cyl, so it carries the current S of Proposition C. The sheetwise
    coordinate s along w is harmonic on S, because F is balanced, and |s| is an exhaustion.
    Lemma J then forces contact with F, the zero set of s.
  * **The key new input is Lemma T.** It is a local computation showing that
    S ∧ dd^c(φ∘Re) = κ Σ_τ c_τ(φ|_{Σ′})·(positive measures), for any PL φ. From it, Theorem Q
    follows: effective divisors of PL functions with a linear minorant are good.
  * The base case is Theorem A.
  * **If correct, the goodness problem is settled**, and Theorem G gives exponential points for
    every schön W. The items below are the convex-only results, which do not depend on Lemma T.
* **Lemma W⇒I (proved).** If Trop W is good, then for a.e. A ∈ GL_n(ℝ) the cone AC has an
  *isolated* contact with relint of a maximal cone, of any refinement. The proof uses stratified
  parametric transversality, together with finiteness of every π_σ|_{AC} for a.e. A.
* **Theorem G (proved modulo Theorem E_m).** Let W be schön with Trop W good, and X = {Φ = x}
  with C_X ∩ iℝⁿ = {0}. Then X × W has infinitely many exponential points for a.e. real linear
  image of X and every x. The exceptional top forms are a relatively closed semialgebraic set
  with empty interior; that set is exactly where Bays–Kirby genericity can still fail (real
  loci).
* **Proposition C (proved).** Good ⇒ current-good, so all section theorems need only a good base.
* **Theorem P♭ (proved).** Let Σ′ be good and Δ any polytope such that no maximal cone of Σ′ lies
  in L_Δ = (Δ − Δ)^⊥. Then Σ′ ·_st Y(Δ) is good.
  * The zero-set condition of Theorem P♯ becomes automatic, through Lemma D: div(h_Δ|_F) = 0
    iff F ⊆ L_Δ.
  * Corollary PP: tropically *proper* complete intersections W₂ ∩ V(g₃) ∩ ⋯ have good
    tropicalisation, with no genericity and any Newton polytopes (Osserman–Payne).
  * Theorem M: modifications along convex functions preserve goodness.
* **Corollary MR.** B(M) is good for all principal-reducible matroids, in every corank.
* **Survey.** The duals of the non-Fano plane, of M(K₄) plus a point, and of the Pappus
  configuration have no principal element. None of their 23, 55 and 157 elementary lifts has a
  convex modification function, and sweeps cannot work (Remark S). They are the first test cases
  beyond the methods.
* **Numerics.** For X × W(M_△) with X = 4 random quadrics in ℂ⁷, the E_m construction produces
  exponential points on fixed sheets:
  * 27 of 27 runs with K ≥ 32 converge;
  * the full-system residual is ≤ 10⁻⁵⁶;
  * y − Kζ₀ = O(1), as predicted.

## 5. The combined open core

In order of what would unlock the most:

1. **Verify the N = 2 chain** (`proof_side/`). The least-checked parts are:
   * Steps 1–3 of `N2_WACP.md` (property 1, which uses Wilkie's (A)/(B) lemma and weak
     Schanuel);
   * the β = 1 residue case of the wall Speed Lemma;
   * the referee questions in `BADPOINT.md` §7.

   With the bridge, verifying the chain would give §4.3 at once.

   *Review (REVIEW.md §4):* done once. Each step was re-derived, with small repairs (#B1–#B3),
   and `BADPOINT.md` §7's question 2 is answered: no other cancellation occurs. WACP_2 is now P.
   Left: a specialist's check of `LEMMA_G.md` §4 (#B5), and question 3 (#B4), which the speed
   proof does not need.
2. **WACP for N ≥ 3**: the Cluster Speed Hypothesis (`PINNING.md` §6) and the arithmetic inputs
   (special convergence for N ≥ 3, where the ε-trick fails). This, for all N, is equivalent in
   strength to the conjecture by Wilkie's theorems.
3. **The Reduction Lemma** (`BRIDGE.md` §4): reduce several quantified variables to non-singular
   square systems *without* adding unknowns. It is partly argued; the staged case is open.
4. **EAC side** (after §4.4). The two residual classes of `END_ROUCHE_GENERAL.md` §5:
   * **chart completeness**: for free rotund V, some asymptotic chart (exponential, logarithmic
     or bounded scale) has a non-degenerate leading system;
   * **a uniform Kronecker lemma** for the real loci where every leading root is purely
     imaginary. Done for products with a curve (§4.5). For general V it needs an
     intersection-theoretic version of the line lemma (`KRONECKER.md` §7);
   * the residue of Theorem P′ for products with a curve (all puncture directions are zeros of
     Φ_d; or a real hyperbolic Φ_d whose simple factors are rational hyperplanes with a
     coincidence condition on Φ_{d−1});
   * Theorem Z_E for higher-dimensional W (Theorem E_m), which should go through the same way.
     *Review (REVIEW.md #A7):* the general density statement, Proposition Z of
     `END_ROUCHE_GENERAL.md` §4, is proved only for m = 0, so this is genuinely open for
     dim W ≥ 2. *Since then:* done for products, for free X (`DENSITY_EM.md` Theorem Z_m);
   * **Conjecture RI** (`LOW_PROJECTION.md` §5), which is the whole difficulty of the range
     2 ≤ dim π₁(V) ≤ n/2 for complex X.
     * Weak form proved for dim π₁ = 2, in every n (`RI_DIM2.md`).
     * Weak form proved for every dim π₁ when W is a complete intersection (`RI_HIGHER.md`).
     * Extended to W₂ ∩ generic hypersurfaces, with W₂ of codimension 2, and to corank-3 matroids
       with a principal element, including M_△ (`RI_NONCI.md` §8).
     * Now closed under every stable hypersurface section satisfying a mild lineality condition,
       including tropically proper complete intersections, and extended to principal-reducible
       matroids in every corank (`GOOD_FANS.md` §5–6).
     * **New, needs an independent check:** weak RI for *every* balanced fan, for 2 ≤ k ≤ n/2
       (`GOOD_FANS.md` Corollary W, via Lemma T and Theorem SW). Checking Lemma T is now the
       highest-value verification task on the EAC side.
       *Review:* checked once and repaired (REVIEW.md #A1–#A2), and extended to 2 ≤ k ≤ n − 2
       (#A3). Now P. A specialist's check is still the highest-value verification task here.
     * Goodness of a schön Trop W now gives exponential points on X × W for a.e. linear image of
       X (`GOOD_FANS.md` Theorem G, via E_m).
     * Still open: degenerate contact, which would remove the exceptional set of Theorem G. Also
       open are fans outside the closure class, the first test cases being the duals of the
       non-Fano plane, of M(K₄) plus a point, and of Pappus. A certified counterexample there
       would refute EAC;
   * for general V (`GENERAL_V.md` §8): mixed subgroups and non-transversal cases beyond
     Lemma H_e, the isolatedness (b′), Zariski density in the dense case, a Lemma R for general V,
     and removing the complete-intersection hypothesis.

   Both would imply generic EAC for the families Bays–Kirby 11.6 needs, hence the conjecture.
   The leading-term machinery of `proof_side/LEMMA_G.md` is the natural tool for the first.

## 6. Suggested next sessions

* *Referee pass on the N = 2 chain.* Re-derive `N2_WACP.md` Steps 1–3 against the text of Wilkie
  arXiv:2306.14562, and attack `BADPOINT.md` §7's questions numerically. *Review: the
  re-derivation is done (REVIEW.md §4). The numerical attack was not made.* The disproof side's
  numerical infrastructure in `disproof_side/num/` adapts directly: track N = 2 branches along
  generic segments and measure |x′/x| outside the excluded discs.
* *Theorem E in higher dimension.* Write the regular-end parametrisation for dim W = 2. Test it
  on `ATTEMPTS.md` Construction 8, where the numerics found solutions for all 57 targets.
* *Lean.* Formalise the one-variable reduction (Corollary 2's triangular Jacobian) on top of
  `Combined.Bridge`, so that "WACP(N) ⇒ one-variable fragment of complexity N − 1" is
  machine-checked modulo WACP and the implicit function theorem.
