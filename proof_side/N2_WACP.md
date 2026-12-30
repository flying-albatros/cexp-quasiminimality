# Attacking Wilkie's WACP for N = 2: a reduction to one "locked oscillatory" case

**Status, stated plainly.** I did **not** prove WACP for N = 2. I proved, by arguments of my own
that have not been refereed, that a counterexample would have to be of one very specific kind.
In that kind every integer combination of the two escaping coordinates is *oscillatory*, and
all oscillating phases are *algebraically locked* to a single free parameter. Every other way a
pair of solutions could escape to infinity is ruled out below. The arguments use only Wilkie's
framework (Model Theory 3(2), 2024), the valuation (Abhyankar) inequality, Wilkie's own N = 1
lemma, and the weak Schanuel property that follows from Ax's theorem (Kirby 2010). They should
be checked by an expert before anyone relies on them.

---

## 0. The statement

Fix a countable real-closed field K, put E₀ = K[i], and let E_m = E₀[z₁,…,z_m, e^{z₁},…,e^{z_m}].
Let λ(t) = a + tω be a segment in ℂⁿ that is D̃-generic on [0,1]: every point λ(t) has
LD-independent coordinates, in Wilkie's sense.

**WACP(N = 2).** Let f = (f₁, f₂) ∈ E_{n+2}², r ∈ (0,1], and let γ = (γ₁, γ₂) : [0, r) → ℂ² be
continuous with f(λ(t), γ(t)) = 0 and det ∂f/∂w ≠ 0 along the path. Then ‖γ(t)‖ ↛ ∞ as t → r.

By Wilkie's Theorems 1–3, WACP for every N implies Zilber's conjecture. Wilkie proves N = 1
and sketches "diagonal" systems.

Assume from now on that ‖γ(t)‖ → ∞. Everything below is aimed at a contradiction.

## 1. Tools

Work in an ultrapower ★ℂ. Here *Fin* is the ring of finite elements, v the associated valuation
(v(x) = −log|x| modulo finite), and st the standard part.

* **(T1) Wilkie's base field.** For t* ≈ r with t* < r, let F̃ = F̃_{t*} be the algebraic closure
  of E₀(λ(t*), e^{λ(t*)}). It is trivially valued (F̃ ⊆ Fin, with no non-zero infinitesimals), and
  st maps it isomorphically onto F̃_r. This is Wilkie's (15)–(16).
* **(T2) Abhyankar inequality.** Put H = F̃(W₁, W₂, E₁, E₂), where W = γ(t*) and E_j = e^{W_j}.
  The two equations give trdeg_F̃ H ≤ 2. Hence
  **rank_ℚ v(H^×) + trdeg(res H / F̃_r) ≤ 2.** A contradiction follows whenever the left-hand
  side is ≥ 3 at some t*.
* **(T3) Wilkie's lemma (2024, proved there).** Let φ → ∞ be continuous. Then either
  **(A_φ)** every monomial φᵏe^{lφ} with (k,l) ≠ 0 tends to 0 or ∞, or
  **(B_φ)** some monomial φᵏe^{lφ} with l ≠ 0 takes, along a sequence tⱼ → r, limit values
  avoiding any prescribed countable set. Under (A_φ), at every t* the valuations v(φ) and
  v(e^φ) are ℚ-independent.
* **(T4) N = 1 no-escape (NE1).** Wilkie's N = 1 proof never uses non-singularity. So any
  continuous u with g(λ(t), u(t)) = 0, for some g ∈ E_{n+1} ∖ E_n, satisfies |u| ↛ ∞.
* **(T5) Exp-generic cluster points.** For a countable field L, all but countably many c ∈ ℂ
  satisfy trdeg_L(c, e^c) = 2. Each nonzero P ∈ L[X,Y] makes c ↦ P(c, e^c) a nonzero entire
  function, and such a function has countably many zeros. *Machine-checked:*
  `CexpQM/ExpGeneric.lean` (`evalExp_not_identically_zero`, `countable_expSpecial`,
  `exists_expGeneric`).
* **(T6) Weak Schanuel (Ax, via Kirby 2010).** For C₀ = ecl(E₀) ⊆ LD(∅) and any tuple b,
  td(b, e^b / C₀) − ldim_ℚ(b / C₀) ≥ dim_ecl(b / C₀).
* **(T7) The analytic ε-lemma (new).** Suppose ε ∈ H is a non-zero infinitesimal with e^ε ∈ H.
  Then B = F̃(ε, e^ε) has transcendence degree 2. Its value group is ℤ·v(ε) and its residue
  field is F̃_r.
  *Proof.* For P ≠ 0, the series P(X, e^X) = Σ c_k X^k is non-zero. Its coefficients lie in
  F̃ ⊆ Fin and are bounded by M·Cᵏ. So P(ε, e^ε) = c_K εᴷ(1 + O(ε)), with c_K a unit. ∎
  Hence H is algebraic over B, so **v(H^×) ⊆ ℚ·v(ε) and res H ⊆ F̃_r.**

## 2. The reduction theorem

Let Λ = ℤγ₁ + ℤγ₂, the integer combinations of the escaping coordinates.

> **Theorem R.** If WACP(N = 2) fails, there is an escaping path such that
> 1. every non-zero ψ ∈ Λ tends to ∞, and
> 2. every non-zero ψ ∈ Λ satisfies (B_ψ): some monomial ψᵏe^{lψ} with l ≠ 0 is recurrent.

The proof runs through six steps. In each step, "H" is evaluated at a suitably chosen t* ≈ r.

**Step 1 (cluster lemma).** Suppose some non-zero ψ ∈ Λ has a finite cluster value c with
td(c, e^c / F̃_r) = 2. Realise t* with ψ(t*) ≈ c. Then H contains ψ and e^ψ = E₁^p E₂^q, whose
residues contribute td 2, and the infinite element γ(t*) contributes rank ≥ 1. Total ≥ 3,
contradicting (T2).
*Corollary.* The cluster set of ψ in the Riemann sphere is connected. So if ψ is recurrent and
does not converge, it has uncountably many finite cluster values, and (T5) gives the required
c. Hence **every ψ ∈ Λ either tends to ∞ or converges.** In particular, each coordinate
converges or tends to ∞, and at least one coordinate tends to ∞.

**Step 2 (non-special limit).** Suppose ψ → c with td(c, e^c / F̃_r) = 1, and let γ_j → ∞.
Apply (T3) to φ = γ_j.
* Under (A), the valuations of W_j and E_j give rank 2, and the residues c, e^c give td 1.
  Total 3.
* Under (B), choose α generic over F̃_r(c, e^c). The residues c, e^c, α give td 2, and W_j
  gives rank 1. Total 3.

Either way (T2) is contradicted.

**Step 3 (special limit).** Suppose ψ → c with c, e^c ∈ F̃_r. Since λ(r) is LD-generic, it is
ecl-generic, and (T6) applied to (λ(r), c) gives **c = q·λ(r) + d** with q ∈ ℚⁿ and d, e^d ∈ E₀.
Put ε = N(ψ − q·λ − d), with N an integer clearing denominators. Then ε → 0, and e^ε ∈ H.
* *If ε ≡ 0:* the path lies in an affine hyperplane. Eliminating one coordinate leaves an
  equation g ∈ E_{n+1} ∖ E_n in the other coordinate. Both reduced equations cannot vanish,
  since the solutions are isolated. That coordinate tends to ∞, contradicting (T4).
  *Revised in review, REVIEW.md #B1.* As written, the elimination can leave E_{n+1}: e^{q·λ}
  with q ∉ ℤⁿ is not an exponential polynomial in λ. The fix:
  * Take ψ primitive in Λ; this is allowed because ψ converges iff ψ/m does.
  * Change basis of Λ unimodularly so that ψ is the first coordinate. The other coordinate is
    then an integer combination ψ₂, and each e^{γ_j} is a Laurent monomial in e^ψ, e^{ψ₂}.
  * Replace λ by λ′ := λ/D, with D a common denominator of q. Then
    e^ψ = e^d·∏ (e^{λ′_i})^{Dq_i} and e^{λ_i} = (e^{λ′_i})^D.
  * λ′ is again D̃-generic, since LD-closure is invariant under multiplication by rationals.
    Multiplying through by a monomial clears negative powers. So the reduced equation lies in
    E_{n+1} ∖ E_n in the variables (λ′, ψ₂). The coordinate that tends to ∞ is ψ₂: otherwise
    γ would be bounded.
* *If ε ≢ 0:* choose t* with ε(t*) ≠ 0. By (T7), v(H^×) has rank 1 and res H ⊆ F̃_r. Apply (T3)
  to the coordinate tending to ∞. Case (A) forces rank 2. Case (B) produces a unit with residue
  outside F̃_r. Both contradict (T7).

Steps 1–3 prove **property 1** of Theorem R.

**Step 4 (mixed case).** Suppose (B_φ) holds for some φ and (A_ψ) for some ψ. At t* realising
a generic residue for φ, the field H is algebraic over F̃(φ, e^φ). That field carries a
monomial valuation, so v(H^×) ⊆ ℚ·v(φ). But (A_ψ) gives v(ψ), v(e^ψ) ℚ-independent at every
t*. Contradiction.

**Step 5 (all-(A) case).** Assume (A_ψ) for every ψ ∈ Λ. Then:
1. For all ψ, v(e^ψ) ≠ 0, so the rank is ≥ 2 at every t*. Rank 3 anywhere is a contradiction,
   so the rank is exactly 2 everywhere.
2. Any unit that does not converge could be made to have a generic residue, giving 2 + 1 = 3.
   So the convergent monomials W^k e^{l·W} form a lattice G of rank exactly 2, and G equals
   the set of units at every t*.
3. (A_{W_j}) forces Re W_j → ±∞, so arg W_j stays bounded.
4. G contains no pure exponential, and contains at most one independent pure W-monomial. Two
   independent exponent vectors l would force |W| = O(log|W|), which is impossible. So
   G = ⟨W₁/W₂ → β, W^{k}e^{cψ}⟩. Here β = p₀/q₀ ∈ ℚ, ψ = q₀W₁ − p₀W₂, and
   cψ = −s·Log W₂ + O(1) with s ≠ 0. In particular log|ψ| = log log|W₂| + O(1).
5. Now v(W₂), v(E₂) and v(ψ) live on the scales log|W₂|, Re W₂ and log log|W₂|. A third
   independent valuation contradicts rank 2. Otherwise u = W₂^A E₂^B ψ^C (with B, C ≠ 0) is a
   unit, so it converges. Its phase converges, so Im W₂ is bounded. Its modulus converges, so
   Re W₂ = O(log|W₂|). Together these give |W₂| = O(log|W₂|), a contradiction.

Steps 4–5 prove **property 2**. ∎

## 3. What is left: the locked oscillatory case

In the surviving case, take t* realising a generic residue α for some (B_φ)-monomial. By Step 4:

* v(H^×) = ℚ·v(φ) has rank 1, and res H ⊆ F̃_r(α)^alg has td 1. Abhyankar holds with
  **equality**, so no counting contradiction exists at such t*.
* At such t*, every ψ ∈ Λ has Re ψ = (rational)·log|φ| + O(1) and |ψ| ~ |φ|^{rational}. Both
  coordinates are nearly imaginary there, with phases e^{i Im W₁} and e^{i Im W₂}.
* Every unit residue is algebraic over F̃_r(α). So the two oscillating phases, together with
  the slowly varying residues such as st(W₂/W₁), are **algebraically locked** to one parameter.

**Locking Lemma (would finish WACP(N=2)).** In this case there are ψ₁, ψ₂ ∈ Λ with recurrent
monomials h₁, h₂, such that the joint cluster set of (h₁, h₂) at r contains a pair that is
algebraically independent over F̃_r. At such a pair, td 2 plus rank 1 gives 3, contradicting
(T2).

**Heuristic for the Locking Lemma.** Suppose the phases (Im W₁, Im W₂) mod 2π are locked by an
algebraic curve G = 0 on the torus. The path runs to infinity on a lift of this doubly-periodic
curve to ℝ². An unbounded component of such a curve has a *rational* homology direction
(p, q). So Im(qW₁ − pW₂) stays bounded. Then ψ'' = qW₁ − pW₂ has bounded imaginary part, and
real part of size O(log). So the recurrent monomial supplied by (B_{ψ''}) forces ψ'' to be
recurrently bounded, contradicting property 1.

The gap is that the real locking relation also involves the moduli and slowly drifting
residues. Moreover, pure counting provably cannot close it. An abstract continuous path can
lock its phases in a "staircase" fashion: on most of each period it locks to ρ₂ = ρ₁², and on
the rest it locks to ρ₁ ≈ 1. Every combination pIm W₁ + qIm W₂ can still be unbounded. A proof
must therefore use the equations themselves, or the analyticity of the path, and not only
valuation counting. A slow drift of qIm W₁ − pIm W₂ to ∞ is not yet excluded. Closing this seems to
need quantitative control of how fast those residues drift, relative to how fast the phases rotate.

`LOCKING.md` attacks the Locking Lemma with a speed method. It reduces the lemma to a
local *Bad-point Lemma* about finitely many folds and corners, which is still open.
`BADPOINT.md` then proposes a proof of the residual case outright, from property 1 alone. If it
holds up, it completes WACP(N = 2). It is unverified.

## 4. Assessment

* WACP(N = 2) is reduced to a single precisely described case.
* The ingredients (T3), (T4) and (T6) are published. Steps 1–5 and the ε-lemma (T7) are new
  here and unrefereed.
* Even a complete WACP(N = 2) would only give Zilber's conjecture for formulas whose systems
  have at most two unknowns. The full conjecture needs every N, presumably by an induction that
  combines this reduction with the o-minimal valuation inequality, which is Wilkie's route for
  diagonal systems.

## 5. What WACP(N = 2) would buy, re-checked against Wilkie's proofs of Theorems 1–2

This is a later addition, from re-reading `2306.14562`.

* **Steps 1–3 re-checked.**
  * In case (B) of Wilkie's lemma, the recurrent monomial φᵏe^{lφ} has l ≠ 0: for l = 0 one
    has |φᵏ| → ∞.
  * (15)–(16) give exactly the trivially valued base field (T1).
  * Wilkie proves LD = D̃, and D̃-genericity is non-vanishing on implicit-function zeros of
    systems over E. So "λ(r) LD-generic" means ecl-generic over E₀, which is what the
    weak-Schanuel step (T6) uses.
  * Weak Schanuel also gives td(λ(r), e^{λ(r)} / C₀) = 2n. That justifies d ∈ E₀ in Step 3.
* **The J-trick.** In the proof of Theorem 2, a definable function given by N implicit variables
  is continued by applying WACP to f* = (f, w_{N+1}·J − 1), which has N exponential unknowns and
  one polynomial unknown. This costs nothing: by Proposition JT below, no escape for f implies no
  escape for f*, for every N. So WACP(N = 2) holds in the form that Wilkie's proof uses.
* **No direct quasiminimality corollary.** Theorem 1's back-and-forth uses ACP for **every**
  definable function. Near a generic point, every such function is a coordinate of an implicit
  solution of some system over E, but **N is unbounded**. Wilkie's [W3] characterisation iterates
  one-variable implicit functions with composition, and that does not stay triangular. So even a
  complete WACP(N = 2) gives, by this route, no class of formulas for which quasiminimality
  follows. (Through `combined/BRIDGE.md` it does.) Wilkie's criterion needs all N.

> **Lemma DG (definable analytic sets bound the LD-dimension) [P].** Let U ⊆ ℂ^k be an open box with
> vertices in K, and A ⊆ U a closed analytic subset of U that is ∅-definable in R^RE_K, of dimension
> d. Then every p ∈ A has LD-dimension at most d.

*Proof.* Induction on d. Let A° be the set of points near which A is the graph, over an open set in
some d′ ≤ d of the coordinates, of a continuous function of these coordinates. It is ∅-definable.
Such a function is holomorphic: the projection of A to the d′ coordinates is there a homeomorphism,
so the function is holomorphic off a proper analytic subset, and Riemann's extension theorem
applies. Conversely, at a regular point of A the tangent space projects isomorphically to some
coordinate plane. So A° is the set of regular points, and A ∖ A° is a closed analytic subset,
∅-definable and of smaller dimension.
* If p ∉ A°, apply the induction hypothesis to A ∖ A°.
* If p ∈ A°, the other coordinates of p are the values at (p_i)_{i ∈ I}, |I| = d′, of holomorphic
  functions on a box with vertices in K whose graph is ∅-definable. So they lie in
  LD((p_i)_{i ∈ I}). ∎

> **Proposition JT (the J-trick costs nothing) [P].** Let f ∈ E_{n+N}^N, J = det ∂f/∂w and
> f* = (f, w_{N+1}·J − 1), and let λ be D̃-generic on [0, 1]. If no branch of non-singular zeros of
> f escapes along λ, then none of f* does.

*Proof.* A branch for f* is (γ, 1/J), with γ a branch of non-singular zeros of f. Suppose
‖(γ, 1/J)(t)‖ → ∞ as t → r. By hypothesis ‖γ(t)‖ ↛ ∞, so there are t_k → r with γ(t_k) → w* ∈ ℂ^N.
Then 1/J → ∞ along t_k, so J(p) = 0 at p := (λ(r), w*).

Let U ∋ p be a box with vertices in K, and A the closure in U of {f = 0, J ≠ 0} ∩ U. It is
∅-definable, since exp on a bounded box is. It is the union of the irreducible components of
{f = 0} ∩ U on which J ≢ 0, and near points with J ≠ 0 it is a manifold of dimension n. So A is
analytic of pure dimension n, and A ∩ {J = 0} is analytic of dimension at most n − 1. It contains
p, as p is the limit of the points (λ(t_k), γ(t_k)). By Lemma DG the LD-dimension of p is at most
n − 1. But the n coordinates of λ(r) are LD-independent, a contradiction. ∎
