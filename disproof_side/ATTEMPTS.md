# Campaign log: trying to prove ℂ_exp is *not* quasiminimal

**Status: no disproof, and no proof of quasiminimality.** (Round 2, at the end, closes the
e^{xy} loophole in one quantified variable via Ax's theorem.) Every route below ends in one of two
places:

* a solvability question for systems of exponential equations, i.e. the Exponential-Algebraic
  Closedness conjecture (EAC); or
* the existence of a "natural boundary" for an implicitly defined exponential function. That is
  the negation of Wilkie's analytic-continuation conjecture, and is again an EAC-type statement.

Bays–Kirby prove that EAC implies quasiminimality. So a disproof needs EAC to fail uncountably
often, and a proof needs (almost-)EAC. Both are open. Along the way I proved new target lemmas in
Lean, and one new partial positive result (Theorem A, on paper).

Legend: ✗ = route fails (reason given), ⟶ = reduces to an open problem, **L** = formalized in Lean.

---

## Attempt 1: define ℝ (or iℝ, S¹, a half-plane, a disc, conjugation) ✗/⟶

**Lean (`CExp/Basic.lean`):** any of these sets being definable refutes quasiminimality.

Sub-attempts:

* **(a) Use |e^z| = e^{Re z}.** This needs |·| or a test "|w| = 1". Neither is available, so it
  is circular.
* **(b) Density of nx mod 1 versus discreteness of e^{2πinx}.** The difference is topological,
  and first-order formulas over ℂ_exp have no access to limits. ✗
* **(c) The lattice ℤ + xℤ is discrete iff x ∉ ℝ.** Equivalently, ℂ*/q^ℤ (q = e^{2πix}) is a Tate
  elliptic curve iff |q| ≠ 1. To detect "is algebraic" one needs a definable uniformisation
  (theta functions), and these are not exponential terms. Quantifying over maps is not
  first-order. ✗
* **(d) Lee–Yang / real-rootedness phenomena.** Stating "all zeros are real" already uses ℝ. ✗
* **(e) Dedekind cuts with the definable ordered field ℚ.** (ℚ, <) *is* definable (ℤ is definable;
  q ≥ 0 iff q is a sum of four rational squares, by Lagrange). But comparing a rational with
  Re x requires a definable relation "q < Re x", which is the half-plane itself. ✗

**Barrier found:** Gallinaro–Kirby (Forum Math. Sigma 2024, arXiv:2304.06450) prove,
unconditionally, that ℂ with all complex powers w ↦ w^λ is quasiminimal. ℝ is not definable
there. So **any definition of ℝ in ℂ_exp must use exp beyond complex powers**: exp applied to
products of variables, iterated exp, or equations like e^y = y that identify exp's domain with
the field.

## Attempt 2: definable choice ✗ (circular), now a formal target

**Lean (`CExp/Choice.lean`):** each of the following refutes quasiminimality:

* a definable square-root function (`not_quasiminimal_of_definable_sqrt`);
* a definable branch of log (`not_quasiminimal_of_definable_log`);
* a definable fundamental domain for any translation z ↦ z + c
  (`not_quasiminimal_of_fundamental_domain`).

All three come from one counting criterion, `not_quasiminimal_of_cover`.

These are good targets because **the known obstruction (automorphisms) is unavailable in ℂ**.
In Zilber's field B there are automorphisms swapping √a and −√a, so B has no definable square
root. In ℂ_exp the only known automorphisms are id and conjugation, so nothing known forbids a
definable √.

Every construction I tried was circular, though:

* Choosing w = e^u and testing a property θ(u) needs θ to separate u from u + iπ while being
  invariant under 2πi. That is a fundamental domain again.
* Using a second exponential, e^{iu}, turns the choice into a fundamental domain for z ↦ e^{−π}z
  on ℂ*. ✗

Every choice problem I tried reduced to another fundamental-domain problem, i.e. to a set the
counting lemma already shows is uncountable and co-uncountable.

## Attempt 3: arithmetic coding over ℤ, ℚ, ℚ(i) ✗

**Lean:** `countableOrCocountable_quantify_countable`. Quantifiers over a countable set turn
countable/co-countable sets into countable unions and intersections of such sets, which are again
countable/co-countable. All the arithmetic ℂ_exp interprets, the order on ℚ included, therefore
can't produce a witness on its own. Some quantifier must range over all of ℂ in an essential way.

## Attempt 4: Fatou–Bieberbach phenomena for exp-term maps ⟶ EAC; numerics negative

**Lean:** `not_quasiminimal_of_open₂`. A definable X ⊆ ℂ² such that X and its complement both
have interior refutes quasiminimality. An example would be the image of an exp-term map ℂ² → ℂ²
that omits an open set. This is Zilber's own 1997 observation: Fatou–Bieberbach maps cannot be
definable in a quasiminimal structure (Kirby, arXiv:2306.05811, §2).

Analysis of where such a map could exist:

* **No non-iterated map ℂ² → ℂ² can work.** The fibre varieties lie in ℂ² × (ℂ^×)², where EAC is
  fully proved (Brownawell–Masser and Mantova–Masser). So generic targets are hit.
* **"Triangular" systems in more variables don't work either.** Elimination reduces them to one
  equation G(t) = 0 in one variable. By Henson–Rubel, G has zeros unless G = c·e^{s}.
* **Brownawell–Masser covers maps whose exponentials enter with full rank.**
* **The genuine candidates** are n = 3 systems where e^{u₁}, e^{u₂}, e^{u₃} enter only through two
  *non-monomial* combinations. Then dim π₁ = n − 1, which is outside every known case.

**Numerics (`num/fatou.py`, `num/fatou2.py`):** I tested two such maps.

* F(u) = (e^{u₁}+e^{u₂}+u₃, e^{u₂}+e^{u₃}+u₁, u₁u₂u₃+(e^{u₁}+e^{u₂})(e^{u₂}+e^{u₃})): **300/300**
  random targets were hit.
* A map mixing e^{u₁} with e^{iu₁} (linear structure not defined over ℝ): **625/625** targets on
  a 25 × 25 grid on a complex line were hit.

No omitted region appeared.

## Attempt 5: one-variable formulas ∃y (two conditions) ✗ for a large class (Theorem A); loophole tested numerically

This is the smallest formula shape left open by Boxall. For E = {x : ∃y ψ(x,y)}, E is a witness
iff some irreducible component C of an exp-analytic curve has π_x(C) with an uncountable boundary
(REPORT §5). Such a boundary requires a branch y(x) that escapes to ∞.

**Theorem A (new as far as I know; proof sketch below, not formalized).** Let

  f(x,y) = Σ_{j=1}^{m} Σ_{k=0}^{d_j} c_{jk}(x) yᵏ e^{λ_j y},

with the λ_j distinct *constants*, the c_{jk} entire, and leading coefficients c_{j,d_j} ≢ 0.
Put Ω = ℂ ∖ ⋃_j c_{j,d_j}⁻¹(0), which is co-countable. Then every irreducible component C of
{f = 0} ⊆ ℂ² on which x is non-constant satisfies **π_x(C) ⊇ Ω**.

**Corollary.** Let ψ(x,y) be any quantifier-free formula with parameters. If every disjunct of
ψ's disjunctive normal form that contains an equation contains one of the above form (for
example P(x, y, e^{λ₁y}, …, e^{λ_m y}) = 0, with P polynomial in the last m+1 slots and arbitrary
exponential terms in x as coefficients), then {x : ∃y ψ(x,y)} is countable or co-countable.

This goes beyond Boxall (which needs exactly one equation and no inequations) and beyond
Gallinaro–Kirby (it allows y·e^y-type mixing), but only for one quantified variable.

*Proof sketch.*

1. π(C) is open, since a non-constant holomorphic function on the normalisation of C is an open
   map.
2. **Local contour lemma.** For x₀ ∈ Ω there is a closed disc K ∋ x₀ and, for every large N, a
   Jordan curve Γ_N ⊂ {|y| > N} surrounding the disc {|y| ≤ N}, such that f(x,·) has no zeros on
   Γ_N for every x ∈ K.
   *Why:* away from the critical directions (the outward normals to the edges of conv{λ_j}), one
   vertex term dominates uniformly. In a critical sector the edge sum is a generalised polynomial
   with real frequencies. Cross it at heights chosen by a phase condition (two-term sub-chains) or
   by Bohr almost-periodicity (three or more comparable terms). Then shrink K so the coefficients
   move by less than the margin. This uses fixed frequencies and leading coefficients bounded away
   from 0 on K.
3. With A_N = C ∩ (K × inside(Γ_N)), π(A_N) is compact, and open in K by step 1. So
   π(A_N) ∈ {∅, K}. Hence π(C) ∩ Ω is closed in Ω.
4. Ω is connected (ℂ minus a discrete set) and π(C) ∩ Ω ≠ ∅, so Ω ⊆ π(C). ∎

For the corollary: points of {f = 0} ∩ {gᵢ = 0} are either isolated (countably many) or lie on
common one-dimensional components, which project onto ⊇ Ω. An inequation h ≠ 0 removes only a
discrete set from each such component.

**The loophole: x-dependent frequencies such as e^{xy}.** Here the convex hull of the
frequencies changes shape along *real-analytic curves* in the x-plane, and the local contour
lemma breaks exactly there. That would be the natural place for a component confined to a
half-plane.

Test (`num/escape.py`, `num/escape2.py`): I tracked every zero branch of 1 + e^y + e^{xy} in a
box as x crossed the real axis, where the hull {0, 1, x} degenerates. I used vertical lines
Re x ∈ {0.45, 0.55, 1.7, −0.6, 2, −1, −0.3}. **No branch escaped:** |y| grew by at most 1.9×, with
no failures and no merges.

The line Re x = 0.5 showed branch merging. That has a cause: the zero set is invariant under
(x,y) ↦ (1 − x̄, −ȳ), so branch points sit on that line. It is not an escape. The heuristic reason
there is no escape: zero density is perimeter/2π, which varies continuously, and at each bounded
height the zeros move continuously; only the chain structure *at infinity* reorganises.

Iterated exponentials in y (e^{e^y}) are not covered by Theorem A. I expect the same argument to
work when x appears only in coefficients, but have not proved it.

## Attempt 6: failure of Schanuel's conjecture ✗

Bays–Kirby's theorem does not use Schanuel's conjecture (SC), and the countable closure property
holds unconditionally in ℂ. So refuting SC would not refute quasiminimality. EAC is the only lever.

## Attempt 7: rigidity of ℂ_exp ✗

Showing Aut(ℂ_exp) = {id, conj} would remove the obstruction to definable choice (Attempt 2).
It would not by itself produce a definable uncountable, co-uncountable set. Quasiminimality
concerns definable sets, not automorphisms. Kirby's survey (arXiv:2306.05811, §1) notes that
there are quasiminimal structures that are *not* quasiminimal in the sense of automorphisms
(QM_Aut). So having few automorphisms is compatible with quasiminimality, and rigidity alone is
not a route to a disproof.

## Attempt 8: definable uncountable orders ✗

A definable linear order on an uncountable definable X ⊆ ℂ refutes quasiminimality if it has
order type (ℝ, <) (take an initial segment) or ω₁. For ω₁, the definable set of limit points
and its complement in X, the successor points, are both uncountable. Orders such as
ω₁ ×_lex ℚ would not refute it: that order is QM_Aut, hence quasiminimal (Kirby's survey). The
only definable orders I can build live on countable sets (ℤ, ℚ).

## Attempt 9: higher quantifier alternation ⟶ projections again

For a conjunction of equations, ∀z (…) defines a countable intersection over a dense countable
set, which is again an analytic set (locally Noetherian). So ∀∃ formulas with positive matrix are
projections of exp-analytic sets, which brings us back to Attempts 4–5. Negated matrices give
complements of Boxall-type projections.

---

## Where this leaves things

To refute quasiminimality one needs a family of exponential systems, depending on a parameter x,
whose solvability changes across an **uncountable boundary** in the x-plane.

* In one quantified variable with fixed frequencies, Theorem A rules this out.
* With x-dependent frequencies, numerics show no escape.
* For maps ℂⁿ → ℂⁿ with n ≤ 2, known EAC rules it out; in my n = 3 tests no omitted region
  appeared.
* Bays–Kirby show it is *necessary* that EAC fail for uncountably many free rotund varieties.
* Gallinaro–Kirby show it cannot happen in the complex-powers fragment.

I could not get further in either direction without settling EAC (or Wilkie's continuation
conjecture), which are open research problems.

---

# Round 2: pushing the e^{xy} loophole, in combination with other constructions

**Outcome:** in one quantified variable, the loophole closes.

* For *systems of equations* it closes completely and unconditionally, for **all** exponential
  terms (e^{xy}, e^{y²}, iterated e^{e^{xy}}, …). This is Theorem B below, via Ax's functional
  Schanuel theorem plus Boxall.
* With inequations it closes for polynomial exponents (Theorem B2, a sketch that uses a uniform
  Ax–Schanuel / weak-CIT statement).
* The only one-variable case left is *iterated exponents plus an inequation*, and I pin down
  exactly what a witness there would have to look like.
* With two quantified variables, e^{xy} lands in genuine EAC territory. I scanned three families
  outside every proved case and found no gaps.

## Theorem B (unconditional): one quantified variable, any system of equations

> **Theorem B.** Let F₁, …, F_k (k ≥ 1) be arbitrary terms in x, y built from +, ·, exp and
> complex parameters. Then {x : ∃y (F₁ = 0 ∧ … ∧ F_k = 0)} is countable or co-countable.

Boxall's theorem is the case k = 1 (for any number of variables). Theorem B allows any number of
equations, for one variable, and covers exactly the "two conditions" shape left open in Round 1.
I have not seen it stated in the literature I read; it may be folklore.

**Setup.** List the arguments of exp occurring in the system as z₁, …, z_n, ordered so that each
z_i is a polynomial in x, y, e^{z₁}, …, e^{z_{i−1}}. Put Φ = (x, y, e^{z₁}, …, e^{z_n}). Then
each F_l = F̃_l ∘ Φ for a polynomial F̃_l, and n is the *complexity*. If the z_i are ℚ-linearly
dependent modulo ℂ as functions on ℂ², use the relation to eliminate one exponential
(rescaling z_i ↦ z_i/N where needed). That lowers n, so assume the z_i are ℚ-independent mod ℂ.

**Claim P(n).** For every such system of complexity ≤ n with zero set S ≠ ℂ², and every
one-dimensional irreducible component C of S: either π_x(C) is countable, or π_x(S) is
co-countable.

*Proof, by induction on n.*

* **n = 0.** C is a component of an algebraic curve, so π(C) is finite or co-finite (Chevalley).
* **Inductive step.** Let Z be the Zariski closure of Φ(C) in ℂ² × (ℂ^×)ⁿ.
  * **(a) The z_i restricted to C are ℚ-independent mod ℂ.** By Ax's theorem (Ann. Math. 1971),
    applied to a local parametrisation at a smooth point of C, tr.deg C(z|_C, e^{z|_C}) ≥ n + 1.
    Each z_i is a polynomial in Φ, so this field lies in C(Φ|_C), whose transcendence degree is
    dim Z. Hence dim Z ≥ n + 1. Also F̃₁ ≢ 0 vanishes on Z, so Z is a hypersurface V(H̃) with H̃
    irreducible and H̃ | F̃_l for all l. The term H := H̃ ∘ Φ satisfies C ⊆ V(H) ⊆ S. By Boxall,
    π(V(H)) is countable or co-countable. In the first case π(C) is countable; in the second,
    π(S) is co-countable.
  * **(b) A relation Σ q_i z_i = c holds on C, with q ≠ 0.** Let T := Σ q_i z_i − c. This is a
    term, T ≢ 0 by normalisation, and C ⊆ V(T). On V(T) the top exponential e^{z_{i*}} is a
    monomial in the lower ones (i* is the largest index with q_{i*} ≠ 0).
    *Revised in review, REVIEW.md #F3, making the rescaling explicit (as SYNTHESIS §3 asked).*
    * Take q ∈ ℤⁿ. If q_{i*} ≠ ±1, replace the lower exponents by z′_i := z_i/q_{i*}, i < i*.
    * Each z′_i is a polynomial in x, y and e^{z′_{<i}}, because e^{z_j} = (e^{z′_j})^{q_{i*}}.
    * Every F_l is a polynomial in (x, y, e^{z′}). The complexity is unchanged.
    * On V(T), e^{z_{i*}} = e^{c/q_{i*}}·∏_{i<i*} (e^{z′_i})^{−q_i} is a Laurent monomial. Substituting it into
    every F_l (and into the higher exponents) gives terms F'_l with F'_l = F_l on V(T). The
    system {T} ∪ {F'_l} has complexity ≤ n − 1, and its zero set S' = V(T) ∩ S lies inside S,
    with C a component of S'. By P(n − 1), either π(C) is countable or π(S') ⊆ π(S) is
    co-countable. ∎

**Deducing Theorem B.** S is a countable union of points and one-dimensional components. If
some component makes π(S) co-countable we are done; otherwise every piece projects to a
countable set. ∎ (By complements, the same holds for {x : ∀y (F₁ ≠ 0 ∨ … ∨ F_k ≠ 0)}.)

**What this kills.** Every "e^{xy} + second equation" construction. That includes selecting a
component of {1 + e^y + e^{xy} = 0} with a second equation, iterated variants, and any coupling
of e^{xy} with e^{y}, y·e^{y}, e^{y²}, and so on.

## Indivisibility lemma (from the same argument), *corrected in Round 3*

Fix a term g, and work with the **joint** exponent list of H and g. Call a component of V(H)
**special** if a ℚ-linear relation among the joint exponents holds on it (case (b)), and
**non-special** otherwise. Let H̃ be irreducible. Then g cannot separate the non-special
components of V(H) from one another: if g vanishes on one, case (a) applied to {H, g} forces
H̃ | g̃, so g vanishes on all of V(H).

*Correction:* the Round 2 version measured "special" against H's own exponents only. That is
not enough. A term g with new exponents w can satisfy a relation such as w = (combination of H's
exponents) + c on some components of V(H) and not on others. In that case g *can* tell those
components apart. Theorem B does not use the lemma. B2 below uses only the joint-list version,
which is valid. In B2's setting every exponent is a polynomial, so joint-special components are
still algebraic curves.

## Theorem B2 (sketch): polynomial exponents, arbitrary quantifier-free matrix

> If every exponent z_i is a polynomial in x and y (this covers e^{xy}, e^{x²y + y³}, e^{x}, …),
> then {x : ∃y ψ(x,y)} is countable or co-countable for every quantifier-free ψ.

*Sketch.* By the lemma (joint list of all terms in ψ), an inequation h ≠ 0 can only remove
special components and a discrete set. For polynomial exponents, special components are algebraic curves Σ q_i z_i(x,y) = c, so
their projections are finite or co-finite. It remains to show π(N) is co-countable when N ≠ ∅.

1. A uniform (weak-CIT-type) consequence of Ax–Schanuel [Zilber 2002; Kirby, Selecta 2009]
   gives only finitely many directions q for special components. *I have not checked that the
   mixed additive–multiplicative form needed here is stated in exactly this way.*
2. If one direction carries infinitely many constants c, then V(H̃) lies in the pullback of the
   minimal algebraic curve through the points {(c, e^c)}, so every component is special and
   N = ∅.
3. Otherwise there are finitely many special curves. Write H(x,·) = Σ_α c_α e^{q_α(x,·)}. By
   Borel's theorem on exponential polynomials plus Hadamard factorisation, H(x,·) has infinitely
   many zeros for all but countably many x, unless H = (polynomial in y) · e^{g}, which is the
   algebroid case and easy. (The exceptions are where groups of exponents merge or grouped
   coefficients vanish identically in y. Those are exp-polynomial conditions on x, so they cut
   out a countable set or everything.)
4. Only finitely many of those zeros lie on the special curves, so N has a point over
   co-countably many x. ∎

## The residual one-variable loophole (precisely)

With iterated exponents and an inequation, special components lie on V(T) for lower-complexity
*transcendental* terms T, so step 3 fails: H(x,·) can have infinitely many zeros, all on V(T).
A one-variable witness exists iff

> some term H (with H̃ irreducible) has non-special block N such that π(N) is **not** countable
> or co-countable, while finitely many special families V(T₁), …, V(T_r) cover the rest.

The witness would then be E = {x : ∃y (H = 0 ∧ T₁⋯T_r ≠ 0)}.

Test case: H = e^{e^y} + e^y − e^{x+c} − x − c. It contains the special family e^y = x + c. With
w = e^y, the remaining zeros are the other solutions of w + e^w = x + c + e^{x+c}, and Picard
gives infinitely many of them for every x. So π(N) is co-countable; no witness.

## Two quantified variables plus e^{xy} (genuine EAC territory): numerics

Here Ax gives no reduction: a common curve of two equations in (x, y₁, y₂) is a *typical*
intersection. I scanned three families whose fibre varieties lie outside every proved EAC case
(not Brownawell–Masser, not Mantova–Masser, not Gallinaro's L × W). Script: `num/twovar.py`.

| Family | Unsolvable x on a 21×21 grid in [−3,3]² |
|---|---|
| e^{y₁}+e^{y₂}+y₂ = 0, e^{xy₁}+y₁e^{y₂} = 2 | **0 / 441** |
| e^{y₁}+y₁y₂ = 1, e^{xy₁}+e^{iy₂} = y₁ | **0 / 441** |
| e^{xe^{y₁}} = y₂, e^{y₂}+y₁² = x (iterated) | **0 / 441** |

Each point got 150 random starts, and up to 4000 more on failure; none were needed.

## Other combinations

* **e^{xy} with integer quantifiers** (∃n ∈ ℤ, ∀n ∈ ℤ): these are countable unions and
  intersections of one-variable sets, each countable or co-countable by Theorem B. So no
  (Lean: `countableOrCocountable_quantify_countable`).
* **e^{xy} under ∀y∃z** (two variables, alternating): Boxall's Theorem 1.4 makes the inner ∃z a
  countable Boolean combination of quantifier-free conditions in (x, y). The outer ∀y then asks
  that a union of projections of analytic sets miss a whole fibre. That needs a two-parameter
  version of Theorem B. **Not settled**; it is the next frontier after the residual case above.

## Updated status

The **smallest formula shapes** where a witness is still possible:

1. one quantified variable, *iterated* exponents, and at least one inequation (the residual
   loophole above);
2. two or more quantified variables (EAC);
3. alternating quantifiers ∀y∃z.

Everything at lower complexity is now countable or co-countable:

* unconditionally: quantifier-free; ∀ȳ(t = 0); ∃ȳ(t = 0) (Boxall); ∃y(system of equations)
  (Theorem B);
* modulo the stated uniform Ax–Schanuel input: ∃y(any quantifier-free matrix) with polynomial
  exponents (Theorem B2).

---

# Round 3: the residual one-variable case, ∀y∃z, and the EAC frontier

**Outcome:**

* The residual one-variable case closes when the inequation grows no faster than the equations
  (Theorem C, a sketch built on standard but heavy tools).
* One narrow sub-case remains: an inequation with *faster-growing* exponentials.
* ∀y∃z with an atomic matrix reduces to the one-variable case, modulo a uniform identity
  theorem.
* A random search for EAC counterexamples in the unproved region found none.

## Theorem C (sketch): one variable, inequation no faster than the equations

> Let ψ(x,y) be quantifier-free. Suppose that in each disjunct, every exponential occurring in
> the inequation has Nevanlinna growth at most that of the top exponentials of that disjunct's
> equations. (This covers inequations built from the same exponentials, and all of B2.) Then
> {x : ∃y ψ(x,y)} is countable or co-countable.

**Dependencies:**

* **(D1)** a weak-CIT / uniform Ax–Schanuel statement for exp in the mixed additive–multiplicative
  setting [Zilber 2002; Kirby, Selecta 2009]. I have not checked that its exact form matches.
* **(D2)** Cartan's second main theorem, truncated, with slowly moving coefficients
  [Cartan 1933; Ru–Stoll 1991], plus Borel's theorem.
* Ax (1971) and Boxall (2016/2020).

*Proof sketch.* Induct on the complexity of the **joint** exponent list of all terms in ψ. Fix a
disjunct "F₁ = … = F_k = 0 ∧ h ≠ 0" and let S = ⋂ V(F_l).

* **Special components** (a ℚ-relation Σ q_i z_i = c holds on them) lie in lower-complexity
  systems V(T_{q,c}) ∩ S. By induction their contribution π(V(T_{q,c}) ∩ S ∖ V(h)) is countable
  or co-countable. There are only countably many pairs (q, c).
* **Non-special components** lie in the block N_H of an irreducible H with V(H) ⊆ S (Theorem B,
  case (a)). If H̃ | h̃ the whole block lies in V(h) and contributes nothing. Otherwise
  N_H ∩ V(h) is discrete, and the claim is that **π(N_H) is co-countable**:
  1. **Finitely many special families on V(H).** (D1) gives finitely many directions q. If some
     direction carried infinitely many constants c, then V(H̃) would be the Zariski closure of
     infinitely many n-dimensional pieces lying over points (c, e^c). Upper semicontinuity of
     fibre dimension for Ψ = (Σ q_i z̃_i, s^q) on V(H̃) puts those points in a proper closed
     Y ⊂ ℂ × ℂ^×. Then V(H̃) ⊆ Ψ⁻¹(Y), so every component of V(H) is special (rigorous). That
     contradicts N_H ≠ ∅.
  2. **Counting.** Outside a countable set of x (exponent classes merging, coefficients vanishing
     identically in y), H(x,·) is a non-degenerate linear combination, with small coefficients,
     of its top exponentials. These never vanish, so truncated Cartan with the coordinate
     hyperplanes plus {H = 0} gives N̄(r, 0, H_x) ≥ T(r)/κ − S(r).
  3. Each special relation T_m contains the top exponents only *linearly*, never their
     exponentials. So N̄(r, 0, T_{m,x}) ≤ T(r, T_{m,x}) + O(1) = o(T(r)) (Clunie:
     T(r, g) = o(T(r, e^g))). The growth hypothesis is used exactly here.
  4. Hence H_x has zeros off the finitely many special curves, i.e. on N_H.

  So π(S ∖ V(h)) is a countable union of co-countable, empty, and (by induction) countable or
  co-countable sets, hence countable or co-countable. ∎

**Numerical illustration** (`num/residual.py`). H = e^{e^y} − e^x + (e^y − x)(e^y − x − 1)
contains the special family e^y = x. For six random x, the box |Re y| ≤ 3, |Im y| ≤ 12 held
30–32 zeros, of which only 3–4 were special. The special zeros grow like e^y; all zeros grow
like e^{e^y}.

## What remains in one variable

An inequation h whose exponentials grow *faster* than the equations', where a fast exponent w
coincides with a slower expression (w = L + c) along some components of V(H) but not others.
Then h can cut the block, and the counting in step 3 fails.

Ax already rules out the simplest attempt. For H = 1 + e^y + e^{xy} there is no component on
which e^y = (q₁ + q₂x)y + c′: on such a curve, tr.deg C(y, xy, e^y, e^{xy}) ≤ 2, while Ax
demands ≥ 3. I did not settle the general sub-case.

## ∀y∃z with atomic matrix: reduction to one variable (sketch)

By Henson–Rubel / Boxall, ¬∃z F(x,y,z) = 0 iff F(x,y,·) = c·e^{Q(x,y,·)} for one of countably
many terms Q. That holds iff G_Q(x,y,·) ≡ 0 (where G_Q := F_z − Q_z·F) and F(x,y,·) ≢ 0. Hence

  ℂ ∖ {x : ∀y ∃z F = 0} = ⋃_Q {x : ∃y [G_Q(x,y,·) ≡ 0 ∧ F(x,y,·) ≢ 0]}.

Suppose a **uniform identity theorem** holds: "G(x,y,·) ≡ 0" is a finite Boolean combination of
term equations in (x,y). This holds for exponents polynomial in z by Borel's theorem, and is
expected in general from Ax–Schanuel. Then each piece is a one-variable ∃y-formula, and the
countable union is countable or co-countable whenever the one-variable case is. So ∀y∃z with an
atomic matrix adds nothing beyond one variable, modulo that theorem. With *systems* inside
(∃z (F₁ = F₂ = 0)) one needs a multi-parameter Theorem B, which I have not done: Ax's bound
involves the rank of the exponents along higher-dimensional components.

## The EAC frontier: random search (`num/random_eac.py`)

I drew 150 random instances in ℂ³ × (ℂ^×)³ with a nonlinear additive constraint
u₁u₂ + u₃² + e₁u₁ + e₀ = 0 (so dim π₁ = 2) and mixing terms u₁e^{u₂} and u₂e^{u₃}. That rules out
Brownawell–Masser, Mantova–Masser and L × W. **Every instance has an exponential point**: all
were found within 300 Newton starts.

## Status after Round 3

A witness to non-quasiminimality must use one of:

1. **two or more quantified variables that interact genuinely** (EAC itself; Bays–Kirby say EAC
   must fail uncountably often);
2. one variable with an inequation that grows faster than the equations (sub-case above);
3. alternation with *systems* inside (∀y∃z (F₁ = F₂ = 0) and beyond), pending a multi-parameter
   Theorem B.

Every simpler shape is countable or co-countable:

* unconditionally (Theorem B, Boxall, QF, ∀-atomic);
* modulo the stated standard tools (B2, C, and the ∀y∃z reduction).

Every numerical probe of the frontier has found solutions everywhere.

---

# Round 4: escape points, formalized, and searched for

**Outcome:** no counterexample. The shape argument is now partly formal, and the numerical
search targets the exact shape a witness needs.

## The shape of an existential witness (Lean, `CExp/Shape.lean`)

Suppose an existentially definable set has the form E = U ∪ N, with U open and N countable (the
analytic decomposition, REPORT §5 steps 1–3, assumed, not formalized). Then:

* `witness_iff_frontier`: E is neither countable nor co-countable **iff** U ≠ ∅ and ∂U is
  uncountable. The proof uses Mathlib's theorem that the complement of a countable set in a real
  vector space of dimension > 1 is path-connected.
* `escape`, `uncountable_escape_points`: after Rabinowitsch's trick the solution set X is closed.
  Then every point of cl π(X) ∖ π(X) is an **escape point**: as x approaches it, solutions leave
  every compact set. A witness needs uncountably many of them, so an *uncountable curve* along
  which all solutions run off to infinity.

All five theorems depend only on [propext, Classical.choice, Quot.sound].

## Searching for escape curves

Escape points are what make a witness detectable numerically: near one, the smallest solution
modulus m(x) = min |y| blows up.

* `num/escape_map.py`: the system 1 + e^{y₁} + e^{x y₂} = 0, 1 + e^{y₂} + e^{x y₁} + y₁y₂ = 0.
  Its frequencies degenerate on the real axis, and the mixing term takes it outside L × W.
  * On a 61 × 61 grid of x in [−3,3] × [−2,2]: every fibre has solutions, and m(x) ≤ 3.37.
  * Crossing the real axis (Im x from 0.5 to 0 to −0.5) along four vertical lines, m(x) stays
    flat; for example 3.27 at Re x = 0.7. This is the curve where an escape was most plausible.
  * Plot: `num/escape_map.png`.
* `num/escape_batch.py`: 12 random two-variable systems with exponents linear in (y₁, y₂) and
  coefficients drawn from {0, ±1, 2, x, −x, x+1, 2x, 1−x}, plus mixing terms dᵢ y₁y₂.
  * 625 x-values each, 400 Newton starts per x; any empty fibre retried with 4000 starts.
  * **0 empty fibres in 7500.** The largest m(x) in any family was 2.84; median m between 0.37
    and 1.08.

## ∀y∃z with a system inside (sketch)

Let W = {(x,y) : ∃z (F₁ = F₂ = 0)}, and ask when W_x = ℂ.

* Over (x,y), the solution set {F₁ = F₂ = 0} ⊆ ℂ³ has components of dimension 1 or 2.
* **1-dimensional components project to countably many curves in ℂ².** A countable union of
  these can cover a vertical line {x} × ℂ only if, by Baire, one of them *is* that line. Each
  component's image is a single curve, so this happens for countably many x. Rigorous, given
  the standard fact that the image of a 1-dimensional analytic set is a countable union of
  locally closed curves and points.
* **2-dimensional components** have excess dimension. By Ax (Theorem B, case (b)) a ℚ-relation
  among the exponents holds on each, so they lie in lower-complexity hypersurfaces V(T). On
  such a component the system collapses to fewer independent equations, and induction reduces it
  to the atomic case of Round 3. This step is a sketch.
* So ∀y∃z (system) reduces to Round 3's atomic case, which itself depends on the uniform
  identity theorem.

## Status after Round 4

The frontier is unchanged in substance, but sharper:

* A witness needs uncountably many escape points (formal).
* Over all the numerical work, the escape-map probes found no empty fibre and no growth of the
  smallest solution.
* Every remaining shape is EAC proper (two or more interacting quantified variables) or the
  narrow one-variable sub-case of Round 3.

---

# Round 5: build a counterexample, see why it fails, repeat

**Outcome:** four constructions, each built so that solutions *should* vanish on an uncountable
set of parameters. Each fails, and the failures share one mechanism (below). No counterexample.

**Target region.** The proved EAC cases (Aslanyan–Gallinaro 2024, §3) are:

* n = 1;
* dim π₁(V) = n (Brownawell–Masser);
* dim π₁(V) = 1 with no vertical projections (Mantova–Masser);
* L × W (Gallinaro).

Together these cover all of ℂ² × (ℂ^×)². **Open:** n ≥ 3 with 2 ≤ dim π₁ ≤ n − 1, not L × W.
Two-unknown systems with an e^{x·y} frequency are n = 3, dim π₁ = 2. With mixing terms they lie in
the open region, so every construction below targets it.

## Construction 1: frequency collapse at real x

**Design.** In 1 + e^{y₁} + e^{x y₂} = 0, 1 + e^{y₂} + e^{x y₁} + y₁y₂ = 0, the frequencies
{1, x} become ℝ-dependent exactly when x ∈ ℝ. The hope: solutions escape along ℝ.

**Why it fails.** For real irrational x, t ↦ (e^{it}, e^{ixt}) is dense in the torus (Kronecker).
So the two exponentials act as independent variables with only their moduli tied: the mechanism
of Gallinaro's real-L case. The real-x systems therefore have bounded solutions, and by Hurwitz
these persist to nearby x. Evidence: `num/escape_map.py`. The smallest solution is flat across
the axis (3.27 on both sides at Re x = 0.7).

## Construction 2: hyperbolic trap

**Design.** C_x = {e^{y₂} = (e^{y₁} − 2)(e^{x y₁} + 3)} is a log-covering of ℂ minus infinitely
many points, hence hyperbolic. On sheet k, e^{x y₂} = g^x·e^{2πixk}, which is tiny for k ≫ 0 when
Im x > 0. So G₂ = 1 + h·e^{x y₂ + y₁} looks zero-free on much of C_x.

**Why it fails.**
* The sheets k ≪ 0 are exponentially large.
* Monodromy around each puncture links all the sheets.
* Eliminating the sheet index leaves g(y₁)^x·(−h e^{y₁}) = e^{2πi(m − xk)}, a raising-to-powers
  equation. EAC holds for those (Gallinaro).

**Evidence** (`num/hyperbolic_trap.py`): solutions for every x tested, on sheets k from −5 to +5.
They escape only as h → 0, and logarithmically: min|y| ≈ 3.7, 6.0, 11.3 at h = 10⁻¹, 10⁻³, 10⁻⁶.
That is escape toward the single degenerate parameter h = 0, where G₂ ≡ 1.

## Construction 3: transient ℤ³-cover

**Design.** For a line L ⊂ (ℂ^×)³, C = {y ∈ ℂ³ : e^y ∈ L} is the ℤ³-cover of ℂ minus three points.
* *Why this could help.* A random walk on ℤ³ is transient, so C should be hyperbolic (it has a
  Green's function). On parabolic curves (for example the ℤ²-cover {e^{y₁} + e^{y₂} = 1}), a
  holomorphic function omits only a polar set, which contains no arcs. That constraint vanishes
  here.
* *The variety.* V = {Φ(z) = x} × L with Φ a nonlinear polynomial: n = 3, dim π₁ = 2, X × W with X
  nonlinear. None of the proved cases covers it.

**Why it fails.** The punctures of W become **ends** of C:
* Near a puncture with valuation v ∈ ℤⁿ, y ≈ v·w + c + 2πik on a half-plane Re w < −R. So Φ on an
  end is a polynomial in w on a half-plane, which omits at most a compact set or a half-plane.
* The lattice shifts k move those omitted sets around until they cover everything.
* Escaping along the sheets instead makes |Φ(2πik + y₀)| → ∞, unless the top form Φ_d vanishes on
  some real direction iu.

Transience of C is irrelevant: every end is a parabolic half-plane on which Φ is a polynomial.

**Evidence** (`num/transient_cover.py`, `num/transient_check.py`):
* Φ ∈ {y₁² + y₂² + y₃², y₁y₂y₃, y₁y₂ + y₃³}; 102 targets each (a 9 × 9 grid on [−60, 60]² plus 21
  points of ℝ up to ±200).
* **All 306 targets have solutions.** Random starts missed 12. All 12 were reached by path
  continuation from a neighbouring target (residual ≈ 10⁻¹⁴, |y| between 4.6 and 7.2).

**Proposition D** (sketch, a *positive* by-product). Let V = X × W with:
* X = {Φ = x}, Φ a nonconstant polynomial whose top form Φ_d has no zeros on iℝⁿ ∖ {0};
* W a curve not in a coset of a proper subtorus.

Then V has an exponential point for every x. Solutions of Φ = x on C cannot escape through an end
(Φ is a polynomial of positive degree in the end coordinate; freeness makes the tropical
directions span ℝⁿ) nor along the lattice (Φ_d ≠ 0 on iℝⁿ). So the solution count is locally
constant in x. It is positive for large |x| by the end argument, hence positive everywhere.
I have not checked whether this case is already in the literature.

## Construction 4: adversarial search (`num/adversarial.py`, `num/adversarial2.py`)

**Why maximising works.** Hurwitz: if every member of a compact family of systems has an isolated
solution, then m(θ) = min |solution| is bounded on the family. An EAC failure inside the family
therefore shows up as m(θ) → ∞. So differential evolution maximises m over 24 real parameters
(the complex x and 11 complex coefficients), two seeds per run.

| Run | Family / constraints | Best m (verified) | Where the optimiser went |
|---|---|---|---|
| 1A | two e^{xy} terms + mixing, coefficient moduli in [0.3, 3] | 4.66, 5.21 | x → 0 and x → 1/3: rational frequencies (non-free) |
| 1B | same, moduli down to 10⁻⁴ | > 11 | one equation → nonzero constant (non-rotund) |
| 2 | 1A + x kept ≥ 0.15 from p/q (q ≤ 3), x near ℝ | 6.03, 6.28 | edge of the excluded disc around x = 0 |
| 2 | same, x anywhere in [−3,3] × [−2,2] | 6.10, 6.20 | edge of the excluded disc around x = 0 |
| 2 | iterated family with e^{e^{y₁}}, x near ℝ | 2.45, 2.86 | (the optimiser's 5.3–5.5 was a search artefact) |
| 2 | iterated family, x anywhere | 2.19, 2.87 | (the optimiser's 5.1–5.4 was a search artefact) |

**Why it fails.** Solutions escape only toward **analytic** degenerations, and at the predicted
rates:
* toward a rational frequency, |y| ~ 1/|x − p/q| (e^{xy} ≈ 1 + xy): m ≈ 6.2 at distance 0.16;
* toward a vanishing coefficient ε, |y| ~ log(1/ε).

Once both are fenced off, m stays bounded (≤ 6.3).

## The common mechanism

Solutions can leave every compact set only through an **end** of the solution space. Along an
end, the system is governed by an initial (tropical) system made of its dominant terms. An escape
point x₀ needs that initial system to degenerate at x₀. Degenerations come in two kinds:

1. **Complex-analytic**: ℚ-relations among frequencies, vanishing coefficients. In a holomorphic
   family these happen on a countable set of x.
2. **Real-analytic**: ℝ-relations among frequencies, ties in Re⟨λ, v⟩. These can happen on
   uncountable sets (real curves). But there the exponentials become real powers, whose orbits are
   dense in tori (Kronecker), so they *create* solutions rather than destroy them.

So every escape set this round produced is a single analytic degeneration.

**What a counterexample would need:** an end whose initial system degenerates on a real-analytic
set *and loses its solutions there*. Unpacked, that is a free rotund V outside the proved classes
whose real-power specialisations have no exponential points, which is a statement of the EAC
problem itself. I see no candidate.

**Not covered by the arguments above:**
* X × W with dim W ≥ 2, where ends are higher-dimensional;
* Φ_d vanishing on iℝⁿ together with tropical directions along which Φ is constant. For y₁y₂y₃,
  the explicit asymptotics near W ∩ {s₁ = 1} still produce solutions on far sheets.

---

# Round 6: the gaps Round 5 left, integer quantifiers, and a new Lean criterion

**Outcome:** still no counterexample. The two numerical constructions fill the gaps Round 5
listed as uncovered. One new Lean criterion.

## New Lean criterion (`CExp/Injection.lean`)

* `not_quasiminimal_of_disjoint`: a definable uncountable set disjoint from an uncountable set
  refutes quasiminimality.
* `not_quasiminimal_of_injective₂`: **a definable injection ℂ² → ℂ refutes quasiminimality.** If
  f is jointly injective and its graph in ℂ³ is definable with parameters, then f(ℂ × {0}) is
  definable and uncountable, and it is disjoint from the uncountable set f(ℂ × {1}). The proof uses
  Mathlib's `Definable.preimage_comp` and `Definable.image_comp`.
* Both depend only on [propext, Classical.choice, Quot.sound].

**Construction attempt.** No existentially definable injection can exist. Its graph would be a
countable union of analytic pieces, and by Baire one piece is 2-dimensional. On that piece f is
holomorphic in two variables, so its fibres contain curves, contradicting injectivity. A pairing
function would therefore need genuine ∀∃ alternation, which brings back the open frontier.

## Construction 5: borderline rotundity (n = 3), by argument

**Design.** Take V free and rotund, but with a rank-1 quotient whose image D = π_Q(V) is a curve:
dim D = 1 = rank, the borderline case. Exponential points of V lie over exponential points α_j of
the free curve D, and there are infinitely many of those (n = 1). The hope was that the fibres
V_j ⊆ ℂ² × (ℂ^×)² over these *special* points all degenerate.

**Why it fails.**
* Rotundity and freeness of V pass to the fibre V_p for all p ∈ D outside a set B. B is a countable
  union of proper Zariski-closed subsets, so it is countable, and its points are algebraic over the
  field K of definition of V.
* A good α_j gives a free rotund fibre in ℂ² × (ℂ^×)², which has an exponential point (n = 2 is
  proved).
* All infinitely many α_j would have to lie in B, i.e. (α_j, e^{α_j}) algebraic over K. Over ℚ̄
  this is impossible except for α = 0 (Hermite–Lindemann).
* In a 1-parameter family V_x, each coincidence "the bad point b(x) is an exponential point" is an
  exponential-analytic equation in x. So it holds for countably many x, unless b is a constant
  exponential point such as (2πik, 1), and there are only finitely many of those on D.

## Construction 6: integer quantifiers inside a formula, by argument

ℤ is ∅-definable (`int_definable`), so formulas may hide quantifiers over ℤ inside quantifiers over
ℂ, e.g. {x : ∃y ∀k ∈ ℤ G(x,y,k) = 0}. Outermost ℤ-quantifiers are harmless
(`countableOrCocountable_quantify_countable`). Inner ones:

* **∃k ∈ ℤ** is a countable union.
* **∀k ∈ ℤ, with G exponential-linear in k**, i.e. G = Σ p_j(x,y,k) e^{λ_j(x,y)k}. On ℤ this is the
  linear recurrence Σ p_j(k) μ_j^k with μ_j = e^{λ_j}. It vanishes identically iff, after grouping
  the j with equal μ_j (that is, λ_i − λ_j ∈ 2πiℤ), each grouped polynomial vanishes. That is a
  countable union of exponential-analytic conditions on (x,y).
* So ∃y ∀k (G = 0) is a countable union of ∃y-sets, and a countable union of countable or
  co-countable sets is countable or co-countable. The same holds for ∃y ∀k (G ≠ 0) and
  ∀y ∃k (G = 0): a countable union of discrete fibres cannot be ℂ unless some G_k(x,·) ≡ 0.
* Not checked: exponents nonlinear in k, such as e^{k² y}.

## Construction 7: the light cone (`num/cone_and_surface.py`)

**Design.** Proposition D needed the top form Φ_d to have no zeros on iℝⁿ. Here
Φ = y₁² + y₂² − y₃² vanishes on the real light cone, which contains lattice points such as
(3,4,5). On the sheets 2πi·t·(3,4,5), |Φ| then grows only *linearly* in t, opening the lattice
escape route. W = L is a line, as before.

**Why it fails.** Along an isotropic lattice vector k,
Φ(y₀ + 2πitk) = Q(y₀) + 4πit·B(k, y₀). So for each x there is a solution near every point of L
where B(k, y₀) ∈ 2πiℤ, i.e. where s₁³s₂⁴ = s₃⁵: 7 points. Rouché places a solution there on
*every* far sheet.

**Evidence.**
* Grid: 57 distinct targets x (a 7 × 7 grid on [−60, 60]² plus ℝ up to ±150). All have
  solutions.
* Far sheets: for x ∈ {0, 25 + 40i, −100i}, there are **6–7 solutions on the sheet t·(3,4,5) for
  every t ∈ {5, 10, 20, 40, 100, 1000}**.
* So the cone produces infinitely many solutions per x, not escape. (An early run reported none at
  t ≥ 20. That was the solver discarding |y| > 500, while these sheets have |y| up to about 3·10⁴.)

## Construction 8: W a surface (n = 4) (`num/cone_and_surface.py`)

**Design.** V = X × W ⊂ ℂ⁴ × (ℂ^×)⁴ with W = {a·s = 1, b·s = 1}, X = {y₁y₂ + y₃y₄ = x,
y₁² − y₂y₃ + y₄ = 0}: n = 4, dim π₁ = 2, outside every proved class. The ends of exp⁻¹(W) are
2-dimensional, so Round 5's half-plane argument does not apply directly.

**Result.** All 57 distinct targets (a 7 × 7 grid on [−40, 40]² plus ℝ up to ±100) have
solutions, with min|y| between 3.9 and 14.2.

**Diagnosis (heuristic).** The ends are cones of W's 2-dimensional tropical fan. On each, Φ is a
polynomial map in two end coordinates, and degree counting over the lattice of sheets plays the
role of the half-plane argument.

## Status after Round 6

Every construction so far fails in one of two ways:

* it escapes only toward a single analytic degeneration;
* it reduces to a proved EAC case (n ≤ 2, raising to powers) or to an end or sheet argument that
  produces solutions.

Both gaps Round 5 flagged produced solutions numerically. The light cone gives infinitely many
per x, and the surface case found solutions for every target. The frontier is still EAC proper.
