# What is missing for a proof

> **Zilber's quasiminimality conjecture.** Every subset of ℂ definable with parameters in
> (ℂ; +, ·, exp) is countable or co-countable.

The conjecture is **open**. Nothing in this repository proves or refutes it, or refutes
exponential-algebraic closedness (EAC).

This file is the single list of what still stands between the work here and a proof. Other
files point here instead of keeping their own lists. Every Claude session that proves, refutes
or narrows something must update it (see `CLAUDE.md`). Precise statements of the residue items
are in the notes cited after each item.

**Labels.** [lit] published. [L] checked in Lean. [P] a written-out proof in this repository that
no outside expert has checked. [P, Gal] [P], and it uses Gallinaro's Theorem 8.8 (published; its
use here has not been checked by an expert). [C] open.

## 0. The shape of a proof

Two published theorems reduce the conjecture to statements about exponential equations.
* **Route A (Bays–Kirby 2018).** Show that every free rotund irreducible V ⊆ ℂⁿ × (ℂ^×)ⁿ of
  dimension n, in a family defined over a countable field K and at a parameter generic over K,
  has Zariski-dense exponential points (points (y, e^y) ∈ V). This splits into **existence**
  (EAC) and **density**. This project works on route A.
* **Route B (Wilkie 2024).** Show "no escape" (WACP_N) for every number N of unknowns. Done here
  for N ≤ 2 at paper level; N ≥ 3 is open.

Write e := n − dim π₁(V), where π₁ is the projection to ℂⁿ. Known before this project [lit]:
n ≤ 2, e = 0, dim π₁(V) = 1 (with conditions), and V = linear space × variety. New here, at paper
level [P]: products X × W with W a curve (existence and density, every n), every V with
dim π₂(V) = 1, the "real-part regime" for almost every linear position of X, e = 1 and e = 2
outside explicit residues, and most of the test case n = 4, e = 2.

## 1. The main gaps, in order of importance

1. **Chart completeness, the global step (ROADMAP A7).** For every free rotund V at a generic
   parameter, some direction or contact at infinity must carry a non-degenerate chart. This is
   proved class by class, never in general. It cannot be proved one component of the cone at
   infinity at a time: some degenerate components carry no exponential points at all while V
   has many elsewhere (Lemma D2₀, Example HD in `combined/PRODUCTS_SURFACE.md`). A global
   argument is needed that finds *some* good component. For n = 4 it is reduced to the
   configurations of §2.4.
   * `combined/GLOBAL_N4.md` §1 assesses the global approaches: counting (Kazarnovskii), Gallinaro's
     method, the whole-cone topology, deformation, and a counterexample search. None finishes.
     * The count of order R² is the mass on C of the tropical current of Trop(W). The bad
       components of items 2, 3 and 5 of §2.4 carry none of it, and the rational planes with (E)
       carry deg χ points per lattice point.
     * Its positivity, the analogue of Gallinaro's Lemma 7.9, is open for generically reduced C
       (Question MP, `combined/GLOBAL_N4.md` §5). It fails without reducedness, while points
       still exist. It is sufficient but not necessary: components good through ray contacts
       carry none of it.
   * The whole-cone topology gives Theorem HQ there, and with the far field of Propositions HQ₂
     and HQ₄ it excludes generic real points on bad components, and real points with a rational
     tangent plane at which (S) holds (Corollary HQ₃).
   * The degree of the coincidence character gives Theorem KD (`combined/GLOBAL_N4.md` §4). On a
     rational plane with (E) it finds the points without deciding which point of the fibre they
     tend to. With Proposition KD₂, Corollary KD₁ then reduces n = 4 (C generically reduced) to
     Question MP plus the doubly cancelling planes of item 1.
2. **Codimension e ≥ 3 (milestone M3).** Only almost every linear position of X is done
   (Theorems G, G_V; Corollary Mg_V), plus smooth real points with condition (E) [P, Gal]. Omitted
   coincidence values in codimension e ≥ 3 have no chart. A complexity measure that decreases
   along refinements of charts is also missing.
3. **The residues for e = 1 and e = 2** (§2): degenerate configurations, all given by closed
   conditions, none known to occur at every component of a single V.
4. **Density** at some charts (§3).
5. **Independent verification** of the [P] results (§5). Until then none of it is a proof.

Route B (§4) is a fallback.

## 2. Existence: what is left, class by class

### 2.1 Done (nothing missing beyond verification)
* e = 0 [lit]; n ≤ 2 [lit]; V = linear × variety [lit].
* Products X × W with W a free curve, any X of degree ≥ 2, any n: existence and density [P]
  (Theorems PC, PCZ). With Brownawell–Masser: every free rotund V with dim π₂(V) = 1 [P].
* Real-part regime (X has no real directions at infinity), products with W schön or not, for
  almost every linear position of X: existence and density [P] (Theorems W, G, Z_m; Lemma NS).

### 2.2 e = 1: non-products with curve fibres (Theorem M1, `combined/ASSEMBLY_E1.md` §3)
* *Existence* fails only through (N0) ownership (condition (CI′) fails and every otherwise good
  chart is degenerate), or a rational hyperplane in case (R) where Theorem R does not apply.
* *Density* also needs to avoid: (N1) coupled fibres, (N2) the case (NF), (N3) initial
  components of multiplicity ≥ 2, (N4) and (N5) multiple roots, (N6) rational hyperplanes where
  (OP3) or (Q) fails.

### 2.3 e = 2, general n
* **Products X × W, W a free surface** (Theorem M2_P, `combined/ASSEMBLY_E2.md` §3). A product is
  missed only if *every* component of the cone C at infinity is bad, through:
  degenerate contacts; degenerate sign or invertibility data; rational coincidence values
  that are omitted (degenerate boundary data) or exceptional; iterated tangent cones with
  degenerate data; non-reduced components without a simple initial root (M); the D2 cases
  (non-rotund limits with a 2-dimensional rational kernel); contacts forced onto
  lower-dimensional cones of a log resolution of W.
* **Non-products with surface fibres** (Theorem M2_V, `combined/ASSEMBLY_E2.md` §4.2): the same
  kinds, plus (TRI) or (TR) failing, real type without a transverse crossing, and omitted
  coincidences without (ED).

### 2.4 The test case: products X × W with n = 4 (the current front)
For free X, schön W and a generically reduced cone C, a component C′ of C is known to give
exponential points unless it is one of the following (details: `combined/ASSEMBLY_E2.md` §3a,
`combined/PRODUCTS_SURFACE.md` §§2i, 4b).
1. **A rational real plane with a constant coincidence value** (q₁·y and q₂·y tend to constants
   along the end of X, so the end is asymptotic to an affine plane), with a **double
   cancellation** (Theorem KD, Proposition KD₂, `combined/GLOBAL_N4.md` §4):
   * the first non-zero term of the offset of X from that affine plane has a constant direction
     ν, tangent at w* to a branch Γ of the set over which χ is not a covering by points of W;
   * the next-order transverse offset cancels the curvature of Γ, to one order beyond the
     leading.

   Otherwise these results give ≍ R² points. In addition:
   * the value is attained only along curves of χ⁻¹(w*) on which the leading direction of
     log(χ/w*) is constant and differs from the frozen next-order direction (Proposition
     BC₂ᵢ settles the rest), or
   * it is omitted, and every isolated point of the fibre is non-étale or has the frozen
     direction tangent to the boundary, and every coincidence curve has a constant leading
     direction (Theorem BC₂ and the remarks after Proposition BC₂ᵢ).
2. **A rational real plane where (E) fails** (W fibred by curves in cosets of the plane's torus):
   the two-scale core of Proposition D2₀⁺ with B = 0 at a multiple zero, or with the fibre a union
   of torus cosets in the zero direction. (With no zero at the first non-vanishing order the
   component is empty, which is allowed but not enough on its own.)
3. **A non-real component in no real hyperplane at which (S) fails**, all of whose tangent
   planes at real points are real and met by the span of every maximal cone of Trop(W)
   (Corollary H₂, Lemma LIN), and with:
   * every real point smooth on C either of type s = 2 (its tangent plane rational, W fibred by
     curves in the cosets of its torus) or on a degenerate line of Lemma NC(b) (Corollaries GG₀
     [Gal] and RP₀); without Gallinaro's theorem, also s = 0;
   * some point where (S) fails that is a cusp, or has Re g₂(p) = 0, or has first non-real order
     k = 2 with an edge of Trop(W) on the half circle Σ⁻, or k ≥ 4 with a vanishing third- or
     fourth-order coefficient (Corollaries H₅, H₅⁺);
   * the boundary loops of Lemma H at the points where (S) fails summing to δ₁ times an
     integral class of S³ ∖ Γ, δ₁ = deg ℙ(C′) (Corollary H₆).
   * Real points that are singular on C (cusps, crossings with other components) are only
     partly covered (Lemmas E₂′, TC, E₂β).
   * **Globally** (`combined/GLOBAL_N4.md` §2, Corollary HQ₃): at every real point, every branch
     (of multiplicity m) has its first non-zero normal Puiseux term a complex multiple cn of a
     real vector n of the normal plane, and its terms of orders m + 1, …, 2m + 1 on one line of
     the normal plane. At leading order, the normal coordinate transverse to n is a real
     multiple of a power of the one along n. A branch without these properties gives points,
     through the balanced slices of Trop(W) parallel to its tangent plane (Proposition HQ₂). A
     branch with generic terms would put C′ in a non-real hyperplane, whose normal terms are not
     of this form (Theorem HQ(e)). So the hyperplane configuration of Theorem HQ does not occur.
     Proposition HQ₂(b) is an all-orders criterion: the sign of one function along the arcs
     where the tilt of the ruling planes points at the slice. For a real first normal direction
     that sign is the sign of Im ψ, ψ the ratio of the two normal coordinates, and along each
     arc its leading term is linear in the edge direction (Proposition HQ₄). So where the first
     normal coordinate is real, the second is real to m further orders. If the tangent plane E
     is rational, ±ξ ∈ Trop(W): (S) fails at every real point with a rational tangent plane
     (Corollary HQ₃(e)), and sign conditions on the slices hold (HQ₄(d)). An example after
     HQ₄ satisfies all of them, so the far field at one real point stops there. What is left:
     several real points together, irrational E, arcs tangent to the rays where τ^m is real,
     and slices along the first normal direction (next steps in `combined/GLOBAL_N4.md` §5).

     In particular every point of Corollary H₅⁺(c) is generic, so a component with one has the
     second kind. By Corollary FP₁, the rational planes E (s = 2) and the rational planes of
     items 2 and 5 are at most two in all, unless W is invariant under a one-dimensional torus;
     two force W to be a product of curves up to isogeny.
4. **Non-reduced components (M):** no simple initial root at any weight; the blind case of
   Corollary KS₂ at a multiple root of g; non-real reduced normals; sign failures at every
   corner.
5. **The rest of D2:** non-affine first-order data without a root, vertical boundary curves,
   hyperplane fibres in case B.

What would finish n = 4: show that no free rotund X × W can have *all* components of C of these
kinds, or exhibit one that does (a first candidate shape for a counterexample). Lemma G4 shows
that the D2 planes alone cannot fill C. For item 3, what is left is the components without a
generic real point, whose real branches all have a real first normal direction, and at which
(S) fails at every real point with a rational tangent plane (Corollary HQ₃,
`combined/GLOBAL_N4.md` §5, with next steps). Item 1 is left only with the double cancellation
of Proposition KD₂. By Corollary KD₁, a positive answer to Question MP (`combined/GLOBAL_N4.md`
§5) would leave only cones on which every component carrying the leading count is such a
plane.

## 3. Density: what is left

Density holds at every non-degenerate chart for which existence is proved [P] (Theorems Z_m, ZI,
Z_GK, ZR, ZI_K, ZI_KK, PCZ and others), except:
* aligned resonances in rank ≥ 2 (failures of Theorem ZR);
* K-adic rays failing (ND), reduced to the genericity condition (OP3) and the non-vanishing (Q);
  the LS_V′ (iii)/(iv) charts;
* Rouché charts at initial components of multiplicity ≥ 2;
* E⁺-type charts whose edge polynomial has only multiple roots;
* s = 1 log-scale points at the real corner charts at irrational directions, and the conditions
  (D-free), (Seg), (ν₁) failing;
* non-products: the Kronecker-type and log-scale charts on components in rational hyperplanes;
  end charts for e ≥ 3 in degenerate face cases;
* the new n = 4 charts of Corollaries RP, RP₂, RP₀ and Lemma FC (only Proposition BC₂ᵢ has a
  density statement so far), and the points of Theorem KD and Proposition KD₂ when the
  direction of the offset is constant (Corollary KD₃ of `combined/GLOBAL_N4.md` gives density
  when it moves);
* everything not yet shown to exist (§2).

## 4. Route B (only if route A stalls)

* WACP₂ in Wilkie's own form, with the extra polynomial unknown (the "J-trick") [C].
* WACP_N for N ≥ 3: special convergence (QWACP for mixed systems) and the Cluster Speed
  Hypothesis, which needs Lemma G_N, toroidal asymptotics in N dimensions [C].
* The Reduction Lemma in its staged case, needed only on the direct Bridge route [C].

## 5. What must be checked by someone else

Every [P] result. In order of how much rests on it:
1. Theorem W and the sheet argument (Lemma T, `combined/GOOD_FANS.md` §§5b–5c); Theorems GER and
   E_m (`combined/END_ROUCHE_GENERAL.md`).
2. Theorem GK with Proposition C2; Theorem BG and Proposition BR, the use of Gallinaro's theorem
   (`combined/BOUNDARY_EAC.md`); Theorems FK and FG.
3. The density theorems Z_m, ZI, ZR.
4. Theorems PC and PCZ; Theorem PS and the surface charts; the K-adic charts of
   `combined/CURVE_FIBRES.md`; the n = 4 global argument (Lemma H, Theorem H and its corollaries,
   `combined/PRODUCTS_SURFACE.md` §2i).
5. On route B, `proof_side/LEMMA_G.md` §4 (a specialist's check).

Also to confirm with an expert: that the classes "hypersurface × free curve" for n ≥ 3 are new
(ROADMAP §1).

## 6. The transfer to Bays–Kirby's generic fibres

Route A needs the results above at a parameter generic over K, for every V in a K-definable
family (Bays–Kirby, Thm 11.6). The non-degeneracy conditions used are Zariski-open, so they hold
at a generic parameter as soon as they hold for one member; the real sign conditions are handled
in the real-part regime by C = −C (ROADMAP §6). What is missing is the families in which some
condition fails identically, which are exactly the residues of §2 and §3.
