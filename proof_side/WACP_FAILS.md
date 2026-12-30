# WACP_N is false for N ≥ 6, and speeds are not linear for N ≥ 3

**Status.** Route B needs WACP_N for every N. This note shows that WACP_N fails for every N ≥ 6 and
every countable real-closed K (Theorem NW [P]). The Analytic Continuation Property, which is the
hypothesis of Wilkie's Theorem 1, fails as well (Corollary NW1 [P]). Already for N = 3 the speed
estimates that carry the N = 2 proof are false (Theorem SP [P]). The proofs are written out in full,
are supported by numerics (§8), and have not been read by an outside expert.

**This says nothing against quasiminimality.** An escaping branch of one system does not make a
definable set neither countable nor co-countable. What fails is one sufficient condition. A weaker
condition that would still suffice is in §7 (Proposition RW, Question WG).

**The mechanism in one paragraph.** Two lattice-pinned unknowns x ≈ 2πi·c and w ≈ 2πi·b can nearly
satisfy a relation x = z(t)w² at one moment of the path. Then u = 1/(x − z w²) runs once around a
circle of enormous diameter D, and an unknown defined by e^y = d − u^m e^u winds once around each
of about D/2π zeros. Its lattice number jumps by about D/2π. Genericity forbids x = z(t)w²
exactly, but not near misses, and it does not bound D. If three such unknowns drive each other
cyclically, the jumps can be arranged at times t_k → r with lattice numbers tending to ∞.

## 1. N = 3: the speed is not linear

Let d = i/2 and α = log d = −log 2 + iπ/2. Put L := log 2 = −Re α.

> **Theorem SP (superlinear speed at N = 3) [P].** Let f = (w₁(w₂ − z w₃) − 1, e^{w₂} − d,
> e^{w₃} − d) ∈ E_{1+3}³ and z_ξ(s) = ξ + is. For a comeagre set of ξ ∈ ℝ the segment
> z_ξ, s ∈ [−1, 1], is generic, and there are infinitely many p and nonsingular branches w^{(p)} of
> f along it, defined on all of [−1, 1], such that log‖w^{(p)}‖ increases by at least p/2 in a
> time interval of length at most 1/p².

*Proof.* The branches have w₂ = 2πi q + α, w₃ = 2πi p + α constant and w₁ = 1/P(s) with
P(s) = w₂ − z_ξ(s)w₃. The ratio w₂/w₃ is (q/p)(1 + (α/2πi)(1/q − 1/p) + …), whose imaginary part is
(q/p)(L/2π)(1/q − 1/p) + O(p^{−2}) when q ≍ p. So if ξ = Re(w₂/w₃), then P vanishes at a time
s₀ = O(1/p).
* *Many near misses.* For q ≍ p the numbers Re(w₂/w₃) are O(1/p)-dense in each bounded interval.
  Hence {ξ : min_s |P(s)| < e^{−p} for some p ≥ p₀ and some q} is open and dense, and the
  intersection over p₀ is comeagre.
* *Genericity.* z_ξ(s) ∈ LD(∅) for some s puts ξ in a countable set. For other ξ, P(s) ≠ 0 for all
  s, because w₂/w₃ ∈ LD(∅). The Jacobian is ±P·e^{w₂}e^{w₃} ≠ 0.
* *Speed.* |P′| = |w₃| ≍ 2πp. From |P| = 1/p to the minimum of |P| takes time at most 1/p² for
  large p. There ‖w‖ goes from O(p) to at least e^p. ∎

Consequences, all for N ≥ 3 (add unknowns w_j = z for the larger N):
* **Linear speed fails** at points that no confinement argument covers. For given s the solutions
  are indexed by (p, q) and lie at mutual distance at least 2π, so nothing collides. The fast
  solution is alone in its cluster, and it is its own cluster centre.
* **CSH_N (`PINNING.md` §6) is false.** Its clusters of diameter ε < 2π are single solutions here,
  and their centres have |c′|/‖c‖ ≈ 2πp‖c‖, which is unbounded.
* **QWACP(N, 0) (`NGEQ3.md` §7.1) is false.** A function V with |V − log‖W‖| ≤ C₀ would change by at
  least p/2 − 2C₀ in time 1/p².
* **Tropical tracking at bounded speed fails.** log‖w‖ is the valuation of the path, and its speed
  is not bounded by any constant that depends only on f and the segment.
* The leading terms here are explicit: w₂, w₃ and P are the only functions, and P is a unit times
  w₃ off the locus w₂ = z w₃. So the failure has nothing to do with Lemma G_N.

WACP itself holds for this f: the system is triangular, and Wilkie's Proposition covers it. In terms
of the N = 2 proof, what is lost is confinement. For N = 2 an excluded value pins the escaping
coordinate x up to O(δ). Here the excluded locus w₂ = z w₃ pins w₂ and w₃ and leaves w₁ free.

## 2. The counterexample for N = 6

Indices j are in ℤ/3. The unknowns are x_j, u_j and the parameters z_j (n = 3, N = 6). Put

  F(u) := d − u^{20}e^u,  d = i/2,

  **u_j·(x_{j−1} − z_j x_{j−2}²) = 1,  e^{x_j} = F(u_j)  (j = 0, 1, 2).**  (S)

All six equations are over ℚ(i), so f ∈ E_{3+6}⁶ for every K. For ξ ∈ ℝ³ let
λ_ξ(s) = iξ + s·(1, 1, 1).

> **Theorem NW (WACP fails) [P].** Let K be any countable real-closed field. There are ξ ∈ ℝ³ and
> s₀ < 0 such that λ_ξ(s) is D̃-generic over K for every s ∈ [−1, 1], and (S) has a continuous
> branch of non-singular solutions along λ_ξ on [s₀, 0) with ‖(x, u)(s)‖ → ∞ as s → 0⁻. Hence
> WACP_N is false for every N ≥ 6.

For N > 6 add equations w_j = z₁. The proof is in §§3–5: one stage of the path (Lemma ST), then the
choice of the integers and of ξ.

**Quiet solutions and events.** When all three P_j := x_{j−1} − z_j x_{j−2}² are large, F(u_j) ≈ d,
so x_j ≈ 2πi n_j + α with integers n_j. An event is a time at which one P_j is tiny. For integers b,
c and D ∈ (0, ∞] put

  ζ(b, c, D) := (2πi c + α − i/D)/(2πi b + α)².

With w⁰ = 2πi b + α and y⁰ = 2πi c + α, the number z = ζ(b, c, D) is the one with
y⁰ − z(w⁰)² = i/D. Write ρ := c/(2πb²). For c ≍ b² → ∞ and D ≥ 1, expanding gives

  Im ζ = −ρ + O(1/b),  Re ζ = −ρL/(πb) + O(1/b²).  (1)

So if ξ = Im ζ(b, c, D), then P⁰(s) := y⁰ − (iξ + s)(w⁰)² takes the value i/D at s* := Re ζ < 0, and

  P⁰(s) = i/D + τe^{iφ},  τ := (s − s*)·4π²b²|κ|,  κ := (1 − iα/(2πb))²,  φ := arg κ.  (2)

Here φ = L/(πb) + O(b^{−2}) > 0, because −(w⁰)² = 4π²b²κ. As s runs through ℝ, 1/P⁰ describes a
circle through 0 of diameter D/cos φ: first its left half, then near −iD across the imaginary axis,
then its right half.

## 3. One stage

Let J := [−1/5, −1/6]. Name the unknowns of (S) x, w, y so that, with z = iξ + s, z′ = iξ′ + s,
z″ = iξ″ + s,

  P := y − z w²,  Q := x − z′y²,  R := w − z″x²,
  e^x = F(1/P),  e^w = F(1/Q),  e^y = F(1/R).

> **Lemma ST (one stage) [P].** There is A₀ such that the following holds. Let a ≥ A₀, b, c, e be
> positive integers and ξ, ξ′, ξ″ ∈ J with ξ″ = Im ζ(a, b, D″), ξ = Im ζ(b, c, D), ξ′ = Im ζ(c, e,
> D′), where D′, D″ ≥ 1 and |D − 2πj| ≤ 1/2 for j := e − a − 5. Then on I := [−b^{−3/4}, −c^{−3/4}]
> the system has a continuous non-singular solution (x, w, y)(s) with
> * (i) |w − (2πi b + α)| ≤ b^{−30} and |y − (2πi c + α)| ≤ a^{−19} on I;
> * (ii) |x − (2πi a + α)| ≤ b^{−19} at the left end;
> * (iii) |x − (2πi e + α)| ≤ b^{−19} and |y − (2πi c + α)| ≤ c^{−30} at the right end.
>
> At the left end it is the only solution with (i) and |x − (2πi a + α)| ≤ 1.

*Proof.* C, c₁, c₂ … are positive absolute constants, and a is large. By (1), b ≍ a², c ≍ b² and
e ≍ c², and D ≍ e ≍ a⁸. Put w⁰, y⁰ as above, x⁰ := 2πi a + α, x¹ := 2πi e + α. Let Δ be the polydisc
|w − w⁰| ≤ b^{−30}, |y − y⁰| ≤ a^{−19}.

**Step 1: 1/P for (w, y) ∈ Δ.** |P − P⁰(s)| ≤ a^{−19} + Cb·b^{−30} ≤ 2a^{−19}. By (2), |P⁰| ≥ cos
φ/D, so u⁰ := 1/P⁰ satisfies |u⁰| ≤ 2D. Hence u := 1/P satisfies |u − u⁰| ≤ 2|u⁰|²·2a^{−19} ≤
Ca^{16−19} = Ca^{−3}, and v := u^{20}e^u satisfies v = v⁰(1 + O(a^{−3})) with v⁰ := (u⁰)^{20}e^{u⁰}.
(This is where the exponent 20 > 16 is used.)

**Step 2: where v lies.** Put V₁ := {|arg v| ≤ 0.6} ∪ {|v| ≤ 10^{−2}}. Let s₂ > s* be the time with
D²τ = 400 log D, and s₃ > s₂ the time with |u⁰| = b^{1/2}. *Claim:* v ∈ V₁ for s ≤ s₂ and for
s ≥ s₃, and |v| ≥ 10³ for s₂ ≤ s ≤ s₃. By Step 1 it is enough to see this for v⁰ with some room.
* |u⁰| ≤ 1/5: |v⁰| < 10^{−3}.
* 1/5 ≤ |u⁰| ≤ b^{1/2}: here |τ| ≥ b^{−1/2}/2, so by (2) u⁰ = ±|u⁰|e^{iθ} with |θ| ≤ C/b and the
  sign of τ. As 20 is even, arg v⁰ = 20θ + Im u⁰ = O(b^{−1/2}).
* |u⁰| ≥ b^{1/2} and |Re u⁰| ≥ |u⁰|/2: for τ < 0, |v⁰| ≤ |u⁰|^{20}e^{−|u⁰|/2} is tiny; for τ > 0 it
  is huge.
* |u⁰| ≥ b^{1/2} and |Re u⁰| ≤ |u⁰|/2: put T := Dτ, so that T = 400 log D/D at s₂. Then u⁰ = −iD/(1
  − iTe^{iφ}), and arg P⁰ within 30° of 90° gives |T| ≤ 1, D/3 ≤ |u⁰| ≤ 2D, and |Re u⁰| ≥ D|T|/5
  with the sign of T.
  * If |T| ≥ 400 log D/D, then |Re u⁰| ≥ 80 log D, so |v⁰| ≤ (2D)^{20}D^{−80} for T < 0 and
    |v⁰| ≥ (D/3)^{20}D^{80} for T > 0.
  * If |T| ≤ 400 log D/D, then Im u⁰ = −D + O(D|T|φ + DT²) = −D + O(log D/b) and
    arg u⁰ = −π/2 + O(log D/D). So, with ϑ := D − 2πj ∈ [−1/2, 1/2],
    arg v⁰ ≡ −10π − D + o(1) ≡ −ϑ + o(1) mod 2π.

For τ ≥ 0, |P⁰| increases with τ, so s₃ is well defined and the cases occur in the stated order.

**Step 3: the branch of x.** V₁ is star-shaped about 0, and |v − i/2| ≥ 0.4 and |v + i/2| ≥ 0.4 on
it. Let Λ be the continuous branch of log(i/2 − v) on V₁ with Λ(0) = α. For v ∈ V₁ with |v| ≥ 10³,
Λ(v) = iπ + Log v + Log(1 − d/v), as one sees for v → +∞. On the simply connected set {(s, w, y) : s
∈ I, (w, y) ∈ Δ} define X := log F(1/P), the branch near x⁰ at the left end. It is continuous, and
holomorphic in (w, y). Then:

  X = 2πi a + Λ(v) for s ≤ s₂,  X = 2πi e + iπ + u + 20 Log u + Log(1 − d/v) for s₂ ≤ s ≤ s₃,
  X = 2πi e + Λ(v) for s ≥ s₃.  (3)

At s₂, Log v = u + 20 Log u + 2πi k with Im(u + 20 Log u) = −D − 10π + o(1) and Im Log v = −ϑ +
o(1), so k = j + 5, and a + j + 5 = e. At s₃, Im(u + 20 Log u) = O(b^{−1/2}), so Log v = u + 20 Log
u.

**Step 4: |Q| ≥ c₁b² for s ∈ I, (w, y) ∈ Δ, x = X.** Let s_Q := Re ζ(c, e, D′) = O(1/c). By the
definition of ζ, (iξ′ + s_Q)(y⁰)² = x¹ − i/D′, so with κ_c := (1 − iα/(2πc))²

  X − z′(y⁰)² = (X − x¹) − Y + i/D′,  Y := (s_Q − s)·4π²c²κ_c.

Replacing y⁰ by y changes this by O(c·a^{−19}) = o(1). On I, s_Q − s ≥ c^{−3/4}/2, so |Y| ≥ c^{5/4},
and arg Y = O(1/c).
* s ≤ s₂: X − x¹ = −2πi(e − a) + O(log D) and Im Y = O(c), while e ≍ c². So |Q| ≥ πe.
* s₂ ≤ s ≤ s₃: here 0 < τ ≤ 1, so s = s* + O(b^{−2}) with s* ≍ −1/b, |Y| ≍ c²/b ≍ b³ and Im Y =
  O(b). By (3), Q = u − Y + O(log D). If |u| ∉ [|Y|/2, 2|Y|], then |Q| ≥ |Y|/3. Otherwise (2) gives
  Im u⁰ = −|u⁰|²(1/D + τ sin φ) ≤ −|u⁰|²/D ≤ −c₁′b², and |Im Q| ≥ c₁′b² − O(b).
* s ≥ s₃: X − x¹ = O(1 + |u|) = O(b^{1/2}), so |Q| ≥ |Y|/2 ≥ c^{5/4}/2.

**Step 5: |R| ≥ c₂a for s ∈ I, (w, y) ∈ Δ, x = X.** Let s_R := Re ζ(a, b, D″) = −ρ″L/(πa) +
O(a^{−2}), where ρ″ = −ξ″ + O(1/a). As (iξ″ + s_R)(x⁰)² = w⁰ − i/D″ and |s| ≤ b^{−3/4} = O(a^{−3/2})
on I,

  w/z″ = (x⁰)²(1 + (s_R − s)/(iξ″ + s)) + O(1) = (x⁰)²(1 − iL/(πa) + O(a^{−3/2})) = A²,

  A := 2πi a + α + L + O(a^{−1/2}) = 2πi a + iπ/2 + O(a^{−1/2}),  R = z″(A − X)(A + X).
* s ≤ s₂: X = 2πi a + Λ(v). If X were within a small constant of A, then i/2 − v = e^{Λ(v)} would be
  close to i, that is, v close to −i/2. This is excluded on V₁. And Im Λ is bounded on V₁, so
  |A + X| ≥ 2πa.
* s₂ ≤ s ≤ s₃: Re X ≥ log|v| − 1 ≥ 5, so |A − X| ≥ 4. For τ ≥ 0, (2) gives Im u⁰ ≥ −D, and
  arg u ≥ −π/2 − o(1). So Im X ≥ 2πe + π − D − 10π − o(1) ≥ 2πa by (3), and |A + X| ≥ 2πa.
* s ≥ s₃: Im X ≥ 2πe − C, so |A − X| and |A + X| are at least e.

**Step 6: the fixed point.** For large U, F(1/U) = d(1 − g(U)) with g(U) = U^{−20}e^{1/U}/d. The
equations for w and y are equivalent, near w⁰ and y⁰, to

  (w, y) = Φ_s(w, y) := (w⁰ + Log(1 − g(Q)), y⁰ + Log(1 − g(R))).

By Steps 4 and 5, Φ_s maps Δ into |w − w⁰| ≤ Cb^{−40}, |y − y⁰| ≤ Ca^{−20}, that is, into θΔ with
θ → 0 as a → ∞. It is holomorphic in (w, y) and continuous in s. So it has exactly one fixed point
in Δ (Earle–Hamilton), and the fixed point is continuous in s. In the norm of Δ, the Schwarz lemma
gives ‖DΦ_s‖ ≤ 2θ < 1 there. Eliminating u_j and x from the six equations uses the pivots P_j ≠ 0
and e^{x_j} ≠ 0, and leaves the matrix 1 − DΦ_s. So the solution is non-singular.

**Step 7: the ends.** At the left end τ ≍ −b^{5/4}, so |v| ≤ b^{−24} and X − x⁰ = O(b^{−24}). At the
right end τ ≍ b, so X − x¹ = O(|v|) = O(b^{−20}). Also |R| ≥ c₂′e² there, so y − y⁰ = O(e^{−40}).
For uniqueness: a solution with (i) and |x − x⁰| ≤ 1 at the left end has e^x = F(1/P) with F(1/P) ≈
d, so x = X, and (w, y) is the fixed point of Φ_s. ∎

**Gluing.** Stage (b, c, e, g), with unknowns (w, y, x) in place of (x, w, y), starts at the time
−c^{−3/4} at which stage (a, b, c, e) ends. Its uniqueness region at that time is |w − (2πi b + α)|
≤ 1, |y − (2πi c + α)| ≤ c^{−30}, |x − (2πi e + α)| ≤ b^{−19}. By (i) and (iii) the end point of
stage (a, b, c, e) lies in it, so the two solutions agree there.

## 4. Genericity

Call ξ ∈ ℝ³ *real-generic* if it lies in no subset of ℝ³ of dimension ≤ 2 that is ∅-definable in
Wilkie's structure R^RE_K. There are countably many such sets.

> **Lemma GP (real-generic ⇒ generic segment) [P].** Let ξ be real-generic. Then:
> * (a) λ_ξ(s) = iξ + s(1, 1, 1) is D̃-generic over K for every s ∈ [−1, 1];
> * (b) if K′ ⊇ K is the definable closure of ξ₁ − ξ₀, ξ₂ − ξ₀, then iξ₀ + s is D̃-generic over K′
>   for every s ∈ [−1, 1].

*Proof.* By Wilkie, D̃ = LD, so (a) means F(λ_ξ(s)) ≠ 0 for every non-zero ∅-definable holomorphic F
with λ_ξ(s) ∈ dom F. The set A_F of ξ for which this fails for some s ∈ [−1, 1] is ∅-definable. I
show dim A_F ≤ 2. Otherwise definable choice gives a non-empty open U and a definable C¹ function s:
U → [−1, 1] with F(g(ξ)) = 0 for g(ξ) := iξ + s(ξ)𝟏, 𝟏 = (1, 1, 1). Let ν ≥ 1 be the least order of
vanishing of F at points of g(U). It is finite, as dom F is connected. The order is upper
semicontinuous, so it equals ν on g(U′) for some open U′. Hence some partial derivative H of F of
order ν − 1 vanishes on g(U′) and has ℓ := dH ≠ 0 at some g(ξ), ξ ∈ U′. Differentiating H∘g = 0
along v ∈ ℝ³ gives iℓ(v) + ds(v)ℓ(𝟏) = 0. If ℓ(𝟏) = 0, then ℓ vanishes on ℝ³, so ℓ = 0, a
contradiction. If not, v = 𝟏 gives ds(𝟏) = −i, which is not real, a contradiction.

(b) K′ is a countable real-closed field, and the reals ∅-definable in R^RE_{K′} are those definable
in R^RE_K from K′, so they are K′ itself. If iξ₀ + s ∈ LD_{K′}(∅), then ξ₀ ∈ K′, that is,
ξ₀ = h(ξ₁ − ξ₀, ξ₂ − ξ₀) with h ∅-definable. This puts ξ in an ∅-definable set of dimension ≤ 2. ∎

**Covering by Lipschitz pieces.** Every definable set of dimension ≤ 2 is a finite union of C¹ cells
of dimension ≤ 2. At each point of such a cell some coordinate vector e_i is not tangent to it. So
all the ∅-definable sets of dimension ≤ 2 are covered by countably many sets Γ₁, Γ₂, …, with indices
i_l ∈ {0, 1, 2} and constants L_l such that

  |ξ_i − η_i| ≤ L_l·max_{i′≠i}|ξ_{i′} − η_{i′}| for ξ, η ∈ Γ_l, i = i_l.  (4)

## 5. The integers and the end of the proof

Write [k] for k mod 3. I choose integers n₀ < n₁ < … and put n_{−1} := 0. For k ≥ 0 let

  Z_k := Im ζ(n_k, n_{k+1}, ∞),
  W_k := {Im ζ(n_k, n_{k+1}, D) : |D − 2π(n_{k+2} − n_{k−1} − 5)| ≤ 1/2},

and W_{−3} = W_{−2} = W_{−1} := J. Since Im ζ(b, c, D) − Im ζ(b, c, ∞) = Re(1/κ)/(4π²b²D), W_k is a
compact interval, of length ≍ n_k^{−2}n_{k+2}^{−2}, at distance O(n_k^{−2}n_{k+2}^{−1}) from Z_k.
The aim is

  **ξ_{[k+2]} ∈ W_k for all k ≥ 0.**  (5)

*The choice.* Start with n₀ large. Given n₀, …, n_k, the interval W_{k−3} is known. Choose n_{k+1}
with
* (α) Z_k in the middle third of W_{k−3};
* (β) no point ξ satisfying (5) for the indices k − 2, k − 1 and k lies in a Γ_l with l ≤ k, L_l ≤ k
  and i_l = [k + 2].

This is possible for the following reasons.
* *Sizes.* (α) keeps Z_k in J, so n_{k+1} ≍ n_k² by (1).
* *Room for (α).* As a function of M = n_{k+1}, Z_k is affine with slope of size ≍ n_k^{−2} ≍
  n_{k−1}^{−4}, and |W_{k−3}| ≥ c·n_{k−3}^{−2}n_{k−1}^{−2} with n_{k−3}² ≍ n_{k−1}^{1/2}. So at
  least c·n_{k−1}^{3/2} integers M satisfy (α). For k ≤ 2 the interval is J, and there are ≍ n_k²
  choices.
* *Room for (β).* Before M is chosen, ξ_{[k]} ∈ W_{k−2} is known up to O(n_{k−2}^{−2}n_k^{−2}), and
  ξ_{[k+1]} ∈ W_{k−1} is known up to O(n_{k−1}^{−2}n_{k+1}^{−1}) = O(n_{k−1}^{−2}n_k^{−2}). By (4),
  the points of Γ_l with such coordinates have ξ_{[k+2]} in an interval of length
  O(k·n_{k−2}^{−2}n_k^{−2}). And (5) for k puts ξ_{[k+2]} within O(n_k^{−2}n_{k+2}^{−1}) of Z_k(M).
  The values Z_k(M) have spacing ≍ n_k^{−2}, which is much larger. So each l excludes at most 2
  values of M, and at most 2k are excluded in all. (For k ≤ 2 condition (β) can be dropped.)
* *Nesting.* W_k lies within O(n_k^{−2}n_{k+2}^{−1}) of Z_k, which is much smaller than |W_{k−3}|.
  So W_k ⊂ int W_{k−3}.

*Proof of Theorem NW.* By nesting, each of the three families (W_k)_{k ≡ i} shrinks to a point, and
these points form the unique ξ satisfying (5). Each Γ_l is treated in (β) for infinitely many k. So
ξ is real-generic, and by Lemma GP(a) the segment is generic on [−1, 1].

For k ≥ 1 apply Lemma ST with (a, b, c, e) = (n_{k−1}, n_k, n_{k+1}, n_{k+2}), where x, w, y are the
unknowns x_{[k+2]}, x_{[k]}, x_{[k+1]}. Their parameters are ξ = ξ_{[k+2]} ∈ W_k, ξ′ = ξ_{[k]} ∈
W_{k+1} and ξ″ = ξ_{[k+1]} ∈ W_{k−1}, so the hypotheses hold, by (5). The stage intervals
[−n_k^{−3/4}, −n_{k+1}^{−3/4}] fill [s₀, 0) with s₀ := −n₁^{−3/4}, and by the gluing remark the
solutions fit together to one continuous non-singular branch. On the k-th interval |y| ≥ 2πn_{k+1}
− 1. So ‖(x, u)(s)‖ → ∞ as s → 0⁻.

Reparametrise [s₀, |s₀|] by [0, 1]. This is a segment λ_{a,ω} that is generic on [0, 1], with a
branch that escapes at r = 1/2, so WACP₆ fails. For N > 6 add the equations w_j − z₁ = 0. ∎

## 6. Consequences

> **Corollary NW1 (ACP fails) [P].** For every countable real-closed K the structure R^RE_K does not
> have Wilkie's Analytic Continuation Property (his Definition 1).

*Proof.* Near λ(0) the branch is given by six ∅-definable holomorphic functions of z. If each had a
definable holomorphic continuation G_i to a neighbourhood of λ([0, 1]), then G_i∘λ would agree with
the i-th coordinate of the branch on [0, r), by the identity theorem. So the branch would be
bounded. ∎

> **Corollary NW2 (one parameter) [P].** There are a countable real-closed K′, an f ∈ E_{1+6}⁶ over
> K′ and a segment in ℂ, D̃-generic over K′, along which a non-singular branch of f escapes.

*Proof.* Take ξ from Theorem NW and K′ from Lemma GP(b). Put z_j = z + i(ξ_j − ξ₀) in (S), with the
constants i(ξ_j − ξ₀) ∈ K′[i], and use the segment iξ₀ + s. ∎

So WACP(f), the hypothesis of the Bridge Theorem (`combined/BRIDGE.md`), is false for this f. The
Bridge Theorem is not affected, but it cannot be applied to all f with N ≥ 6 unknowns.

**What fails in the N = 2 proof.**
* *Property 1.* Each u_j has cluster set containing 0 and ∞ as s → 0⁻, so it neither converges nor
  tends to ∞. The counting in Step 1 of `N2_WACP.md` gives rank + td ≥ 3, which contradicts
  Abhyankar's inequality only for N = 2.
* *Speed Lemma and confinement.* By Theorem SP they fail from N = 3 on.
* *An induction on N,* by freezing residues, tropical tracking or cluster centres, cannot work for
  every N, whatever its details.

**Why genericity does not help.** Genericity over a countable field excludes countably many exact
relations. It allows λ(r) to be approximated by lattice-point data arbitrarily well, as for
Liouville numbers. The escaping branch uses infinitely many such approximations, at times t_k → r.
For N = 2 there is only one lattice number besides the escaping one, and no small divisor.

**Lemma G_N.** Asymptotic charts in N dimensions are not the obstacle.

> **Lemma GN (monomial charts in every dimension) [P].** Let 𝒴 be the variety of an N-unknown system
> over the generic parameter η, and g₁, …, g_q non-zero rational functions on 𝒴_η, for example all
> W_j, E_j and the coefficients of ω₁ ∧ … ∧ ω_N with ω_j = dW_j − dE_j/E_j. For P near P(r) there
> are smooth compactifications of a resolution of 𝒴_P, analytic in P, with a normal crossings
> divisor ∂, and finitely many charts (v, ζ, P) covering them, in which ∂ = {∏v_i = 0} and every g_i
> is a Laurent monomial in v times a nowhere zero analytic function.

*Proof.* Over the algebraic closure of E₀(P), Hironaka's theorem gives a projective log resolution
of 𝒴_η in which the boundary and the zeros and poles of all g_i lie in one simple normal crossings
divisor. So each g_i is locally a monomial times a unit. The resolution spreads out over a finite
cover of an open set {Θ ≠ 0} ∋ P(r), as smooth and relatively normal crossings (§1 of `LEMMA_G.md`).
The fibre over P(r) is compact, so finitely many charts suffice. ∎

Local monomialisation of morphisms along a valuation (Cutkosky; arXiv:1612.00678, Theorem 1.1, for
extensions of function fields in characteristic 0; arXiv:1504.01299, Theorem 1.3, for analytic
morphisms) is stronger than needed: it makes a *map* monomial, while here only finitely many
*functions* have to be. The charts give no speed bound. In the example of §1 the divisor {P = 0}
meets the part of ∂ at infinity, and there the speed is unbounded.

## 7. What is left of route B

**Small N.** WACP₁ is Wilkie's theorem and WACP₂ is [P].

> **Question NE [C].** Is WACP_N true for N = 3, 4, 5?

A positive answer would not give the conjecture through Wilkie's theorems, which need every N.

**A weaker hypothesis that still suffices.** Wilkie's back-and-forth does not use every generic
segment, because each new coordinate's direction may be chosen. Call a generic segment λ in ℂ^m
*good* if every definable holomorphic germ at λ(0) continues to a definable holomorphic function on
a neighbourhood of λ([0, 1]), and the same holds for the reversed segment.

> **Proposition RW (repaired criterion) [P].** Suppose that for every countable real-closed K:
> * (E₁) for u, v ∈ ℂ ∖ LD(∅) there is w such that the segments [u, w] and [w, v] are good;
> * (E₂) if λ is good in ℂ^m and a ∉ LD(λ(0)), there is ω ∈ ℂ such that (λ, a + tω) is good.
>
> Then ℂ_exp is quasiminimal.

*Proof.* Repeat the proof of Wilkie's Theorem 1 with "good" in place of "generic" in the definition
of a ∼_n b. ACP is used only in Case 2, along the segment λ of the pair (a, b), and there goodness
is what is needed. Case 1 chooses a new coordinate, by (E₂). The "back" step uses the reversed
segment, which is good as well. The preservation of atomic formulas uses only that λ is generic. So
u and v satisfy the same L_{∞,ω}-formulas if [u, v] is good, and in general by (E₁) and
transitivity. Parameters are absorbed into K. ∎

> **Question WG (no escape in almost every direction) [C].** Let λ be a good segment in ℂ^m (m ≥ 0),
> a ∉ LD(λ(0)) and f ∈ E_{m+1+N}^N. Is the set of ω ∈ ℂ for which some non-singular branch of f
> escapes along (λ, a + tω), or along the reversed segment, meagre?

A positive answer for all f, N and K gives (E₁) and (E₂). Indeed the generic ω are comeagre
(Wilkie's Lemma on generic lines), there are countably many f, and the proof of his Theorem 2 uses
WACP only along the given segment. For (E₁) take m = 0 with a = u and a = v and choose w in the
intersection of two comeagre sets. "Lebesgue null" in place of "meagre" would do as well, if it is
also shown that almost every ω is generic.

> **Proposition WB (the Bridge in almost every direction) [P].** Let f ∈ E_{1+N}^N, and suppose that
> Question WG has a positive answer for m = 0, this f and every a ∉ LD(∅). Then the conclusion of
> the Bridge Theorem (`combined/BRIDGE.md` §2) holds for f: every set E(f, Q) is empty or
> co-countable.

*Proof.* Let C be a component of S* = {f = 0, J ≠ 0} and N the countable bad set of part (b) of that
proof. Take u ∈ π(C) ∖ N and v ∉ N. For comeagre many w the segments [u, w] and [w, v] miss N, and
no non-singular branch of f escapes along [u, w] or along [w, v], which is the reversal of [v, w].
Part (c) of that proof then lifts [u, w] and after it [w, v] into C. So v ∈ π(C), hence
π(C)ᶜ ⊆ N. Part (d) is unchanged. ∎

Theorem NW does not answer Question WG. Its ξ is constructed with all λ_j(r) in iℝ at one time r,
and with infinitely many prescribed approximations. I have no proof for any N ≥ 3 that is not
triangular, and I do not know whether the question is easier than exponential-algebraic closedness.

## 8. Numerics

`combined/num/wacpfail_check.py` (output `.out`) checks both mechanisms.
* *Theorem SP:* for p = 10, 20, 40 and a tuned ξ, log‖w‖ grows by 5.8, 15.2, 34.5 in time < 1/p².
* *Lemma ST:* the integers and ξ are computed by the recipe of §5. Then the full system (S) is
  continued in s, with no equation dropped, with 330 digits. From n₀ = 1000 two consecutive stages
  are followed, and from n₀ = 3000 one. Each time the active lattice number lands exactly on the
  planned integer (from 1000 to about 2.3·10²⁴ in the first stage), the other two do not move, the
  Jacobian in Step 6 stays within 10^{−12} of 1, and |Q|/b² and |R|/a stay bounded below, as in
  Steps 4 and 5.
