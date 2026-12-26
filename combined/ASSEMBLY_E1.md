# EAC with density for dim π₁(V) ≥ n − 1: the assembled theorem

This note assembles milestone M1 of ROADMAP §7.3: the free rotund V ⊆ ℂⁿ × (ℂ^×)ⁿ with
dim π₁(V) ≥ n − 1, that is, with e := n − dim π₁(V) ≤ 1. It states what is proved at paper level,
and it checks the case analysis end to end. Every branch is matched either with a theorem whose
hypotheses are verified there, or with an item of an explicit residue.

**Status.**
* **Theorem M1 [P].** EAC with Zariski density holds in three cases:
  * e = 0 [lit];
  * every product X × W with W a free curve [P];
  * every non-product with curve fibres whose cone at infinity C_X has a *density-good*
    component (Definition G).

  Existence needs only an *existence-good* component, which is a weaker condition.
* **Corollary M1g [P] (the generic case).** It suffices that Φ_d has a simple factor that is not
  a multiple of a rational linear form, and that the K-adic fibre satisfies (TR) at generic points
  of its zero set, for some admissible system. For generic Φ only (TR) is asked.
* **The residue (§3).** It consists of the non-products with curve fibres all of whose components
  of C_X are bad. A component can be bad only through seven listed failures:
  * ownership;
  * coupling;
  * (NF);
  * initial components of multiplicity ≥ 2;
  * multiple roots of the edge polynomial at multiple factors without condition (c);
  * multiple roots of g;
  * for rational hyperplanes, failures of (OP3) or (Q) or of the charts of Theorem R.

  I know no V in the residue, and I do not show that it is empty.
* **The check found four gaps and closed them** (§2.6). The fixes are in `CURVE_FIBRES.md`.
  * Theorem E_V was stated in Case II only, but its proof needs only the factor it uses
    (Corollary E_V′).
  * Corollary ZC(3) asked for (I) at the contacts. That fails at every contact when, for
    instance, Φ_d = y₁² + y₂² + y₃². Resonant contacts satisfy (ZR) instead (Lemma ZR_E).
  * Multiple end-type factors with (c) had no density statement (Corollary ZC(4)).
  * Density for moving coincidence values needs a rational direction with a coincidence. Lemma
    K_V ("outside a meagre set") does not give one. Its exceptional set is locally a finite union
    of analytic hypersurfaces, so such directions exist (`CURVE_FIBRES.md` §7i, "Moving roots").
* *Update.* The first version of this note left density at multiple factors without (c) (the E⁺
  type) open. It is now Theorem Z_E⁺ and Corollary Z_E⁺′ of `CURVE_FIBRES.md` §7i, at simple roots
  of the edge polynomial.
* **What this does not give.**
  * It does not prove Zilber's conjecture. Bays–Kirby need EAC for all free rotund V, and the
    strata e ≥ 2 are open (ROADMAP §7.3, M2 and M3).
  * The residue is not known to be empty.
  * Everything here is [P] and needs an independent check.
  * For n = 2 existence is known [lit] (ROADMAP §1). For n ≥ 3 the class seems to be new.

## 1. Statement

**Notation** (as in `CURVE_FIBRES.md` §1).
* For e = 1, X := closure of π₁(V) = {Φ = x}, with Φ − x irreducible of degree d ≥ 1, and
  C_X = Z(Φ_d).
* A *component* of C_X is Z(R) for an irreducible factor R of Φ_d. Its multiplicity in Φ_d is m_R.
  * *Real type:* dim Z_ℝ(R) = n − 1. Then R is real up to a scalar (proof of Lemma D(a)). The
    component is a *rational hyperplane* if R ∝ q·y with q ∈ ℤⁿ, and *irrational* otherwise.
  * *End type:* dim Z_ℝ(R) ≤ n − 2. Then Z(R) has contacts (Corollary E_V′).
* For m_R = m ≥ 2, **condition (c)** says R^{m−j} | Φ_{d−j} for 1 ≤ j ≤ m − 1.
  * Then Φ_{d−m+i} = R^iT_i for 0 ≤ i ≤ m, and g_ζ(w) := Σ_i T_i(ζ)w^i.
  * For m = 1 put g_ζ(w) := T(ζ)w + Φ_{d−1}(ζ), where Φ_d = RT.
* At generic ζ ∈ Z(R), the K-adic curve 𝒞 comes from an admissible system (`CURVE_FIBRES.md`
  §7f), or is V's own K-adic curve (§7g). U is its lattice.
* Two conditions are attached to each component.
  * **(A)** Some admissible system satisfies (TR°) at generic points of Z(R). For real type this
    means on a dense open subset of the real points used.
  * **(B)** R is not invariant under translation by U_ℂ, that is, ¬(NF).
* **Ownership.** Either (CI′) holds (V is the only component of Z that dominates X; it can be
  arranged for n = 2), or the chart used is non-degenerate in the sense of Theorem CI_K(1). "With
  ownership" below means this.

**Definition G (good components).** A component Z(R) that satisfies (A) and (B) is
*existence-good* (EG) or *density-good* (DG) as in the table. Each entry names the result used.

| Type of Z(R) | EG if | DG if |
|---|---|---|
| End type | always (Corollary E_V′) | the TRI zero is non-degenerate, and, at generic contacts: m_R = 1; or (c) holds and g has a simple root; or (c) fails and the edge polynomial E_ζ has a simple root (Corollary ZC(3), (4); Lemma ZR_E; Corollary Z_E⁺′) |
| Real type, irrational, m_R = 1 | always (Theorem KC(2)) | at generic ξ₀, some crossing component of in_a(𝒞) has m_Γ = 1 (Corollary ZC(1)) |
| Real type, irrational, m_R ≥ 2, (c) | always (Corollary K_SV) | as above, and g_{ξ₀} has a simple root at generic ξ₀ (Corollary ZC(2)) |
| Real type, m_R ≥ 2, no (c) | always (Proposition E⁺_V) | at generic ξ̂ the root σ₀ of E_ξ̂ is simple and the zero τ̂₀ of L̂ non-degenerate (Theorem Z_E⁺) |
| Rational hyperplane q·y, m_R = 1 or (c) | some ξ₀ ∈ q^⊥ has a transverse crossing or a coincidence (Corollaries EK, K_SV, VK(2)); or a root of g moves (Lemma K_V); or (R) holds and Theorem R applies at some ξ₀ | some rational ξ₀ ∈ q^⊥ carries an offset-periodic chart (EK, K_SV, VK(2), KZ′, LS_V (i)/(ii), or KC_q with A = B = 0) that satisfies (OP3) and (Q) (Corollary DR) |

In the last row, "Theorem R applies" means: simple roots of g if m_R ≥ 2, (TR)(iii) along its
paths, and some lattice point outside (E1) and (E2).

> **Theorem M1 [P].** Let V ⊆ ℂⁿ × (ℂ^×)ⁿ be free, rotund and irreducible of dimension n, with
> dim π₁(V) ≥ n − 1.
>   (1) If dim π₁(V) = n, the exponential points of V are Zariski dense [lit: Brownawell–Masser;
>       Aslanyan–Kirby–Mantova].
>   (2) If V = X × W is a product, they are Zariski dense [P: Theorems PC and PCZ, Corollary
>       PCZ₁].
>   (3) Otherwise V has curve fibres.
>       * If C_X has an existence-good component, with ownership, V has infinitely many
>         exponential points.
>       * If C_X has a density-good component, with ownership, the exponential points of V are
>         Zariski dense in V.

> **Corollary M1g (the generic case) [P].** Let V be a non-product with curve fibres. Suppose Φ_d
> has a factor R of multiplicity 1 that is not a multiple of a rational linear form, and that (TR)
> holds for some admissible system at generic points of Z(R). Then the exponential points of V
> are Zariski dense.

*Proof.*
* (TR) implies (A). (TR)(ii) gives a free 𝒞, so U = ℤⁿ and (B) holds.
* (TR)(iii) makes every initial component reduced (m_Γ = 1) and every TRI zero non-degenerate. So
  every chart point satisfies (a), and ownership holds by Theorem CI_K(1).
* If dim Z_ℝ(R) = n − 1, Z(R) is of real type, irrational, with m_R = 1. Otherwise it is of end
  type with m_R = 1. In both cases it is density-good. ∎

* For d = 1 the hypothesis on R is the additive freeness of X: ℓ ∉ ℂ·ℚⁿ.
* For generic Φ of degree d ≥ 2, Φ_d is reduced and has no factor proportional to a rational
  linear form. So only (TR) is asked.

## 2. The case analysis, checked

### 2.1 e = 0
* π₁(V) is dominant. Existence is Brownawell–Masser (*Zero estimates with moving targets*,
  J. London Math. Soc. 2017, Prop. 2; also Aslanyan–Gallinaro, arXiv:2409.12860, Thm 3.8).
* Density is Theorem 5.1(5) of Aslanyan–Kirby–Mantova (*A geometric approach to some systems of
  exponential equations*, IMRN 2023, arXiv:2105.12679). For V of dimension n with dominant
  projection to ℂⁿ, the set of exponential points is Zariski dense in V. Nothing beyond
  dominance is assumed.
* The ROADMAP table had "[lit]" for this density without a citation; this is the citation.

### 2.2 Products
* For V = X × W, freeness of V makes X additively free and W a free curve.
  * Rotundity is then automatic. For a ℚ-linear map M of rank r, dim M(X) ≥ r − 1 and
    dim M(W) = 1.
* Existence is Theorem PC (d ≥ 2) and its case d = 1 (`CURVE_FIBRES.md` §6, remark "d = 1").
  There is no further hypothesis.
* Density is Theorem PCZ (d ≥ 2) and Corollary PCZ₁ (d = 1), with no further hypothesis.
* Checked: the proof of PCZ follows that of PC branch by branch (`DENSITY_CURVE.md` §3). Each
  branch has a good ray (Proposition GR) or uses Proposition LK. There is no residue.

### 2.3 Non-products: one component suffices
* If dim π₂(V) = 1, V is a product (`DENSITY_CURVE.md`, Corollary "dim π₂(V) = 1"). So a
  non-product with e = 1 has dim π₂(V) ≥ 2 and curve fibres.
* X = {Φ = x} is additively free because V is free. For d = 1 this means ℓ ∉ ℂ·ℚⁿ.
* Every chart of `CURVE_FIBRES.md` is attached to one component Z(R) of C_X. It sits at a real
  direction ξ₀ ∈ Z_ℝ(R) (real type) or at a contact ζ ∈ Z(R) (end type).
  * Its hypotheses ((TR°), ¬(NF), ownership, simple roots) are conditions at generic points of
    that component.
  * Existence and density are global conclusions. So one good component suffices, and Definition
    G is made per component.
* Every component has exactly one of the two types. Real-type components are rational
  hyperplanes or irrational, and have m_R = 1, or m_R ≥ 2 with or without (c). The rows of the
  table exhaust these cases.

### 2.4 The rows, one by one
Each item names the result, its hypotheses, and where they come from.

* **End type, existence.** Corollary E_V′ needs TRI along an unbounded edge v with ∂_vR ≢ 0.
  * Under (A), (iii°) along that edge is TRI (Theorem TR°(4)).
  * Under (B), some unbounded direction has ∂_vR ≢ 0 (the remark after Lemma X^U). Both signs of
    v are available, since C_X = −C_X.
  * Contacts exist since dim Z_ℝ(R) ≤ n − 2.
  * Ownership: Theorem CI_K(1) needs m_R = 1 (a simple X-root) and a non-degenerate TRI zero.
    Otherwise (CI′) is needed.
* **End type, density.** Corollary ZC(3) for m_R = 1, ZC(4) for (c) with a simple root of g, and
  Corollary Z_E⁺′ for m_R ≥ 2 without (c), with a simple root of the edge polynomial.
  * (N_K) holds at generic contacts: T(ζ) ≠ 0, ∂_vR(ζ) ≠ 0, and the TRI zero is non-degenerate.
  * (I) is not needed. By Lemma ZR_E, resonant contacts satisfy (ZR). Corollary Z_E⁺′ needs no
    irrationality either: it uses the lattice points of a whole cone.
  * Ownership: as for existence. For ZC(4) and Z_E⁺′ the X-part is non-degenerate at the simple
    root.
* **Real type, irrational, m_R = 1.**
  * Existence: Theorem KC(2), at ξ₀ ∈ 𝒰 with ∇S(ξ₀) ∉ ℝ·ℚⁿ (a comeagre set, by Lemma K(i)) and
    with (A) at ξ₀.
  * Lemma X^U gives the crossing. It uses (B): ℓ_ℝ ∝ ∇S(ξ₀) is non-zero on U unless S is
    U_ℂ-invariant.
  * Density: Corollary ZC(1). It needs (I) at ξ₀, which holds on a comeagre set: the ξ₀ on
    rational hyperplanes q^⊥ are nowhere dense in 𝒰, since S is not ∝ q·y. It also needs
    m_Γ = 1 for the component used (Theorem TR°(6)).
  * Ownership: (a) holds on a dense open subset of a component with m_Γ = 1.
* **Real type, irrational, m_R ≥ 2 with (c).**
  * Existence: Corollary K_SV, since ℓ′ ∉ ℝ·ℚⁿ at generic ξ₀. A multiple root of g gives an
    isolated zero of positive multiplicity.
  * Density: Corollary ZC(2), with a simple root of g at generic ξ₀ and m_Γ = 1.
* **Real type, m_R ≥ 2 without (c)** (irrational or a rational hyperplane).
  * Existence: Proposition E⁺_V, with (A) at 2πiξ̂ on a symmetric open set, and (B) for the
    choice of the edge −v.
  * Density: Theorem Z_E⁺, at a simple root σ₀ of E_ξ̂ and a non-degenerate τ̂₀. The rays
    carry a rotating phase, so Lemma RR_K does not apply. Instead the end coordinate is
    exponentially small, the fibre is truncated there, and the truncated solutions are convergent
    series in (1/K, log K), which cannot be exponentially small along a ray (`CURVE_FIBRES.md`
    §7i).
* **Rational hyperplane S = q·y, m_R = 1 or (c).** Existence:
  * at a transverse crossing, Corollary EK or K_SV, over every lattice point near Kξ₀;
  * at a crossing vertex with a coincidence, Corollary VK(2) or K_SV;
  * if a root of g moves, Lemma K_V gives a coincidence on an open dense set of directions (§7i,
    "Moving roots");
  * otherwise (R) holds at ξ₀ with constant roots, and Theorem R applies under its hypotheses,
    except at the lattice points in (E1) or (E2).
* **Rational hyperplane, density.** Corollary DR at a rational ξ₀ ∈ q^⊥.
  * The charts above work at every ξ₀ in an open subset of q^⊥ ∩ 𝒰: for EK, K_SV and Theorem R
    because ℓ_ℝ ∝ q is fixed and the combinatorics of Trop(𝒞) is generically constant, and for
    moving roots by §7i. So rational ξ₀ are available.
  * Theorem ND needs (OP3) and (Q).
  * The charts of types (iii) and (iv) of Theorem LS_V′ are not offset-periodic and give no
    density.

### 2.5 Ownership and K-generic parameters
* **Ownership.** Under (CI′) all chart points lie on V (Theorem CI_K(2)). Otherwise they do at
  non-degenerate charts (CI_K(1)), and density holds at the same points (CI_K(3)).
* **K-generic parameters.** Bays–Kirby's Theorem 11.6 asks for density at parameters α generic
  over a countable ecl-closed field K, for every K-definable family V_α.
  * Theorem M1 applies to each V_α.
  * Its conditions are Zariski-open or constructible (simple roots, m_Γ = 1, non-degeneracy,
    ¬(NF), (TR°) for an admissible system depending polynomially on α, (Q)), or Zariski-closed
    ((c), A = B = 0), or semialgebraic (the type of a component). At a K-generic α, a condition
    of the first two kinds, defined over K, holds iff it holds at the generic point of the K-locus
    of α.
  * (OP3) is a countable conjunction. It fails only if, for a Zariski-dense set of offsets, some
    relation μ annihilates the offset-dependent coefficients at that offset. Each such coincidence
    is a condition defined over K, so at a K-generic α it holds only if it holds on the whole
    K-locus.
  * So a family meets the residue at its K-generic members only through failures that hold
    identically on the family.
  * Bays–Kirby need every e. Theorem M1 gives generic Γ-closedness only for the families with
    e ≤ 1 outside the residue, and not quasiminimality.

### 2.6 What the check found
* **Gaps closed.** Each is fixed in `CURVE_FIBRES.md`, at the place given.
  1. Theorem E_V was stated in Case II, dim Z_ℝ(Φ_d) ≤ n − 2. Its proof uses this only to find
     contacts on the factor R it uses. **Corollary E_V′** (§6) states it for every component with
     a contact. So end-type components give points in Case I too, and (R) matters only when
     every component of C_X is of real type or the end-type ones are bad.
  2. Corollary ZC(3) asked that generic contacts satisfy (I). For Φ_d = y₁² + y₂² + y₃², every
     contact ζ = ω₀v + 2πiθ has θ·v = 0, so (I) fails at every contact, and ZC(3) said nothing.
     **Lemma ZR_E** (§7a) shows that resonant contacts have one relation q with q·v ≠ 0, and that
     (i) and (ii) of Proposition ZR′ then hold. So (ZR) replaces (I).
  3. Multiple end-type factors with (c) had no density statement. **Corollary ZC(4)** (§7a) is
     Theorem ZI_K with A := {∇R(ζ)·η = w*}, as ZC(2) is Theorem ZI_KK with A := {ℓ′·η = w*}.
  4. For moving roots, Corollary DR needs a rational ξ₀ with a coincidence, but Lemma K_V only
     gives the coincidence outside a meagre set. The rational points form a meagre set too.
     **§7i, "Moving roots"**: the exceptional set is locally a finite union of proper analytic
     subsets, so its complement is open and dense. The coincidence charts of Corollary VK(2) at
     rational directions are offset-periodic, and are now in the list of Theorem ND.
* **Confirmed without change.**
  * Theorem TR° covers every row: (TR°) and ¬(NF) replace (TR) and freeness (TR°(4)). The
    exceptions are Theorems KZ and LS_V, which keep (TR)(iii) at their chart (TR°(7)), and
    Theorem R, which keeps it along its paths.
  * Theorem CI_K covers every row at non-degenerate charts.
  * Corollary RD_K holds at Rouché edge charts (m_Γ ≥ 2), applied to a component of the ray
    curve (TR°(6)). I have not checked whether such charts are offset-periodic, which Theorem ND
    needs. The rational-hyperplane row asks for an offset-periodic chart, so it does not depend on
    this. The rows of Corollary ZC need m_Γ = 1.
  * Products and e = 0 have no residue.

## 3. The residue

A non-product with curve fibres lies outside the density statement of Theorem M1 only if no
component of C_X is density-good. A component fails to be density-good only through one of the
following, read off the table. Each is tied to a gap of `CURVE_FIBRES.md`.
* **(N0) Ownership.** (CI′) fails, and the charts at every otherwise good component are
  degenerate (§7g).
* **(N1) Coupling.** (A) fails: no admissible system satisfies (TR°) at generic points. This
  includes the coupled cases of §7f, where the initial degenerations of the fibre over X move
  along the X-limit hyperplane.
* **(N2) (NF).** R is invariant under translation by U_ℂ (§7f).
* **(N3) Multiplicity of initial components.** For real type: at generic ξ₀, every crossing
  component of in_a(𝒞) has m_Γ ≥ 2. For end type: the TRI zeros are degenerate at every
  admissible end. Density there needs the annulus coordinate of the skeleton (§7f).
* **(N4) E⁺ type with multiple edge roots.** m_R ≥ 2 without (c), for either type, and the edge
  polynomial has no simple root at generic points. Theorem Z_E⁺ needs a simple root for its
  implicit function theorem (§7i).
* **(N5) Multiple roots.** (c) holds, but g has no simple root at generic points.
* **(N6) Rational hyperplanes.** At every rational ξ₀ ∈ q^⊥, every offset-periodic chart fails
  (OP3) or (Q), or only charts of types (iii)/(iv) of Theorem LS_V′ occur, or there is no chart.
  There is no chart when (E1), (E2) or multiple roots block Theorem R, or when (TR)(iii) fails
  along its paths.
  * (Q) fails only if V ∩ {q·y = w*, s^q = e^{w*}} has a component of dimension n − 1, one more
    than expected (§7i, "When (Q) or (OP3) fails").

**For existence the residue is smaller.** A component satisfying (A) and (B) gives no
exponential points only through (N0), or if it is a rational hyperplane in case (R) at which
Theorem R does not apply ((E1), (E2), multiple roots, or (TR)(iii) failing along its paths).

*Remarks.*
* **Closedness.** (N1)–(N5) and the failure of (Q) are closed or constructible conditions on the
  data of the component, which fail for generic data. *Revised:* in the first version (N4) was
  the whole E⁺ type, which is generic within m_R ≥ 2; Theorem Z_E⁺ removed that.
* **Examples.**
  * E⁺ type: X = {(y₁ − √2y₂)² + y₃ = x} with n = 3. Here Φ₂ = S² with S irrational, and
    S ∤ Φ₁, so C_X has one component, of real type and E⁺ type. The edge is binomial, with
    σ² = −y₃/(2πi(∂_vS)²) at ξ̂ (the explicit case of Theorem E⁺), so its roots are simple where
    ξ̂₃ ≠ 0. For a non-product V over X with (A), (B) and a non-degenerate τ̂₀, Proposition E⁺_V
    and Theorem Z_E⁺ give Zariski-dense exponential points.
  * (N2): the fibre equation s₁ = y₂ over S = y₁ (`CURVE_FIBRES.md` §7f). There V has no
    exponential points tending to infinity in a generic real direction of Z(S). So a component
    can be bad for structural reasons, and the points must come from other components.
* **What a counterexample needs.** By Bays–Kirby, a failure of quasiminimality forces uncountably
  many free rotund V without Zariski-dense exponential points. Those with e ≤ 1 must be
  non-products in the residue at K-generic parameters: every component of C_X fails Definition
  G, identically in its family.
* **Order of the residue by weight** (my assessment). (N6) comes first: these are the aligned
  resonances, which also occur for products, where the ray lemma settles them. (N3) needs the
  skeleton's annulus coordinate. (N4) and (N5) are multiple roots, which need the next term of a
  Newton polygon. (N1), (N2) and (N0) are structural degeneracies of the fibre.

## 4. Status
[P]. Theorem M1 is an assembly. Its new ingredients are Corollary E_V′, Lemma ZR_E, Corollary ZC(4),
the moving-roots remark of `CURVE_FIBRES.md` §7i, and Theorem Z_E⁺ with Corollary Z_E⁺′. Everything rests on the [P]
results it cites, which need an independent check (ROADMAP §7.3, "In parallel: verification").
No numerical check is attached. The ingredients have their own checks (`CURVE_FIBRES.md` §8,
`DENSITY_CURVE.md` §4).
