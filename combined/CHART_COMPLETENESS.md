# Chart completeness (step A7): what it asks, and what is now settled

**Status.**
* **What A7 asks** (§1). Route A now has a uniform mechanism: a *good chart* gives Zariski-dense
  exponential points (Theorem CC₀, assembled from earlier notes). A7 is the statement that every
  free rotund V at a K-generic parameter has a good chart.
  * In this approach that statement is the remaining core of Zilber's conjecture. **It is not
    proved here in general**, and nothing below claims it.
* **Products with a curve** (§2). Theorem P of `KRONECKER.md` left two residual cases, (A) and (B).
  Two new results remove most of both:
  * **Theorem RA [P].** Case (A) is reduced to Theorem K, with Theorem BG, at the rational real
    directions v_P.
  * **Theorem LS [P], new.** A *log-scale chart* (Lambert-W type) produces exponential points
    whenever a rational coincidence fails because the coincidence value is omitted on W. Such a
    value is a boundary value at a puncture, and the points approach that puncture with
    log|u| ≈ −log K.
  * **Theorem LS′ and Corollary LS″.** The same chart works at the first non-vanishing order of
    the expansion. If every order vanishes along a direction that is generic in q^⊥, then X is a
    rational hyperplane, which freeness excludes. So in case (B), a free V with a simple contact
    at the puncture always has exponential points.
  * Together these give **Theorem P⁺**. For {Φ = x} × W with W a free curve, exponential points
    exist except in a doubly degenerate class. Every usable real zero of Φ_d must be singular, or
    rank-1 rational with a degenerate log-scale chart: a higher-order contact with ν ≡ 0, or
    an isolated rational direction with Ψ ≡ 0.
* **Theorem E⁺ [P], new (§2.5).** A multiple real factor S^m of Φ_d at a puncture gives
  exponential points when 2·ord_S Φ_{d−1} < m, and more generally when the Newton polygon has a
  binomial steepest edge of positive slope. The points run into the puncture with
  Re y ~ −|y|^θ, θ = (m − 1 − k)/(m − k). This is the first Newton-polygon step at a singular
  real zero, and it removes much of (P⁺-a). Checked numerically for m = 2 and m = 3
  (`num/eplus_check.py`).
* **Theorem Q₂ [P], new (§2.6).** Every quadric X = {Φ = x} (Φ − x irreducible of degree 2)
  times every free curve W has infinitely many exponential points. Lemma Q shows that (LS4) is
  automatic in degree 2. With Gallinaro's theorem this settles existence for all additively free
  X of degree ≤ 2 times free curves. For n ≥ 3 this class is outside the literature as far as I
  know (to be confirmed by an expert). Density is not claimed.
* **Numerics** (`num/ls_check.py`, output `num/ls_check.out`): two case-(B) examples confirm
  Theorem LS to 30–40 digits. One has n = 3 (Construction 3 of `disproof_side`), outside
  Theorem P, Brownawell–Masser, Mantova–Masser and Gallinaro.
* **General V** (§3): a reduction (Proposition R1), the general form of the log-scale mechanism
  (not proved), and an honest list of what A7 still needs.
* Density of the log-scale points is **not** proved, and the leading-order method cannot prove
  it.
  * Along LS points, q·y = −c/μ + O(u) and s^q = e^{−c/μ}(1 + O(u)). So they accumulate on the
    weakly special section {q·y = −c/μ, s^q = e^{−c/μ}} of V.
  * This is an aligned resonance in the sense of `DENSITY_IRRATIONAL.md` §5, and density there
    needs the O(u) deviations, that is, a finer expansion.
* Nothing here is machine-checked. It needs an independent check.

## 1. What A7 asks

**Charts.** An asymptotic chart of V is one of:
* *(GK)* a real direction ξ₀ at infinity, for any V;
* *(FK / E_m)* a contact (ζ₀, τ) with Re ζ₀ ∈ −relint τ, for products;
* *(KGER)* the K-adic charts of `FIBRE_FAN.md`, for non-products;
* *(LS)* the log-scale charts of §2.2.

Each chart has a limit problem V_lim = A × B, an affine space times a variety (`BOUNDARY_EAC.md`
§8.1, `DENSITY_IRRATIONAL.md` §5).

**Good chart.** A chart is *good* if:
* its direction is a smooth point of C_X;
* (N) holds: condition (a) at a generic point of B, and V_lim rotund (equivalently (b) and (E),
  Proposition C1);
* for existence, either (F) holds, or the coincidence value avoids B (Proposition BR);
* for density, (ZR) holds (Theorem ZR; automatic at irrational directions).

> **Theorem CC₀ (assembly).** At a good GK, FK or E_m chart, the exponential points of V are
> Zariski dense in V.

*Proof.*
* *Existence.* Theorem BG, or Proposition BR, gives a non-degenerate exponential point of the
  limit problem. Theorems GK (with Proposition C2), FK and E_m lift it.
* *Density.* Theorem ZR, which is Theorem ZI at irrational directions. ∎

So, for the charts listed, route A comes down to **chart completeness**: every free rotund V at a
K-generic parameter has a good chart. Besides this, the non-product charts need density
(`DENSITY_IRRATIONAL.md` §6, item 2) and TRI (`FIBRE_FAN.md`). Bays–Kirby Theorem 11.6 would then
give quasiminimality.

The degenerate cases moved to A7 so far (`BOUNDARY_EAC.md` §8.4, `DENSITY_IRRATIONAL.md` §5):
1. singular contacts or directions;
2. non-rotund limits;
3. non-reduced or non-transverse boundaries;
4. coincidences that fail;
5. mixed real/toric charts;
6. aligned resonances.

## 2. Products with a curve

**Setting.**
* n ≥ 2. X = {Φ = x} with Φ of degree d ≥ 2 and homogeneous parts Φ_j.
* W ⊆ (ℂ^×)ⁿ is a free irreducible curve. Its punctures P have valuation vectors v_P ∈ ℤⁿ ∖ {0},
  which span ℝⁿ because W is free.
* Theorem P (`KRONECKER.md` §4) gives exponential points unless:
  * **(A)** Φ_d(v_P) = 0 for every P; or
  * **(B)** Φ_d = λR with R real and hyperbolic for every v_P with R(v_P) ≠ 0, every simple
    factor of R is a rational linear form q·y, Φ_{d−1} = κ_qλR/(q·y) on q^⊥, and s^q omits
    e^{−κ_q} on W.

### 2.1 Case (A): Kronecker at the puncture directions

> **Theorem RA.** Assume (A), and let P₀ be a puncture with ξ₀ := v_{P₀} a smooth point of Z(Φ_d).
> Put ℓ := ∇Φ_d(ξ₀) and c := Φ_{d−1}(ξ₀).
> * (a) If ℓ ∉ ℂ·ℚⁿ, then X × W has infinitely many exponential points.
> * (b) If ℓ = μq with q ∈ ℤⁿ primitive, they exist as soon as s^q takes the value w* := e^{−c/μ}
>   somewhere on W.
> * (c) Otherwise w* is the boundary value of s^q at a puncture P with q·v_P = 0, and Theorem LS
>   applies at (ξ₀, P) unless its non-degeneracy (LS4) fails.

*Proof.*
* ξ₀ is a real zero of Φ_d by (A), so the Kronecker chart at ξ₀ exists (Theorem K).
* h = ℓ·log s is non-constant on W: if it were constant, ℓ would vanish on every v_P, which span
  ℝⁿ, so ℓ = 0. So (E) holds.
* **(a)** For r = 1, (F) says exactly that ℓ ∉ ℂ·ℚⁿ. Theorem BG gives a point at which Theorem K's
  condition holds.
* **(b)** This is Corollary K2, that is, Proposition BR with s = r = 1. For curves, Theorem K's
  Rouché step needs only an isolated zero of h − h(c̃₀), so critical points of s^q are allowed.
* **(c)** s^q is a non-constant regular function on the curve W, because W is free. It extends to
  a surjection W̄ → ℙ¹. So a value w* ∈ ℂ^× omitted on W is a value s^q(P) at a puncture.
  * At P, s^q tends to 0 or ∞ unless q·v_P = 0. So q·v_P = 0 and w* = w_P. ∎

The remaining part of (A) is: every v_P is a singular point of Z(Φ_d), or falls under (c) with
(LS4) failing.

### 2.2 Theorem LS: a log-scale chart at a puncture

**Hypotheses.**
* **(LS1)** ξ₀ ∈ ℝⁿ ∖ {0} is a smooth zero of Φ_d with ℓ := ∇Φ_d(ξ₀) = μq, where μ ∈ ℂ^× and
  q ∈ ℤⁿ is primitive. Then q·ξ₀ = μ^{−1}dΦ_d(ξ₀) = 0. Put c := Φ_{d−1}(ξ₀) and w* := e^{−c/μ}.
* **(LS2)** P is a puncture with q·v_P = 0, and the boundary value w_P := lim_{s→P} s^q equals
  w*.
  * Let u be a local parameter of W̄ at P. Then s_j = u^{v_{P,j}}h_j(u) with h_j(0) ≠ 0, and
    s^q = h(u)^q = w_P(1 + κu^k + O(u^{k+1})) with κ ≠ 0 and some k ≥ 1. The order k is finite
    because s^q is non-constant.
  * Fix j₀ ∈ ℤ with q·log h(0) + c/μ = 2πij₀.
* **The next-order polynomial.** Put H := ∇²Φ_d(ξ₀). For δ ∈ ℝⁿ, set Z₀(δ) := 2πiδ + log h(0) and
  ν_δ(L) := N₂L² + N₁(δ)L + N₀(δ), where:
  * N₂ := ½v_PᵀHv_P;
  * N₁(δ) := v_PᵀH·Z₀(δ) + ∇Φ_{d−1}(ξ₀)·v_P;
  * N₀(δ) := ½Z₀(δ)ᵀHZ₀(δ) + ∇Φ_{d−1}(ξ₀)·Z₀(δ) + Φ_{d−2}(ξ₀), minus x when d = 2.
* **Admissible δ.** Call δ *admissible* if it is a limit of p − Kξ₀ with p ∈ ℤⁿ, q·p = −j₀ and
  K → ∞.
* **(LS4)** ν_δ ≢ 0 (as a polynomial in L) for some admissible δ.

> **Theorem LS.** Under (LS1), (LS2) and (LS4), X × W has infinitely many exponential points
> y_K, with:
> * y_K = 2πiKξ₀ + v_P·log u_K + O(1);
> * e^{y_K} → P;
> * log|u_K| = −(log K)/k + O(log log K).
>
> So the real part of y_K grows only logarithmically, towards the puncture.

*Proof.*
1. **Exponential points near P.** They are y = 2πip + v_P L + log h(u), with p ∈ ℤⁿ and L = log u.
   A change of branch of L is absorbed into p, since v_P ∈ ℤⁿ. The one equation to solve is
   Φ(y) = x, in the one unknown u.
2. **Expansion.**
   * Write p = Kξ₀ + δ, with K := p·ξ₀/|ξ₀|² and δ ⊥ ξ₀ bounded. Put Z := 2πiδ + v_PL + log h(u),
     so y = 2πiKξ₀ + Z and |Z| ≤ C(1 + |L|).
   * By homogeneity and Φ_d(ξ₀) = 0,
     Φ(y) − x = (2πiK)^{d−1}[ℓ·Z + c] + (2πiK)^{d−2}N(Z) + R₃.
     Here N(Z) := ½ZᵀHZ + ∇Φ_{d−1}(ξ₀)·Z + Φ_{d−2}(ξ₀) (minus x if d = 2), and
     |R₃| ≤ CK^{d−3}(1 + |Z|)³. For d = 2, R₃ = 0.
3. **The coincidence branch.**
   * q·v_P = 0 and q·δ = q·p. Choose p with q·p = −j₀. The affine lattice {q·p = −j₀} lies
     within bounded distance of the line ℝξ₀ ⊂ q^⊥.
   * Then ℓ·Z + c = μ[2πi(q·p + j₀) + log(1 + κu^k + …)] = μκu^k(1 + O(u)).
   * Also N(Z) = ν_δ(L) + O(|u|(1 + |L|)).
4. **The equation.** Dividing by (2πiK)^{d−2}, it becomes
   G(u) := 2πiKμκu^k(1 + O(u)) + ν_δ(L) + E(u) = 0, with |E(u)| ≤ C[|u|(1 + |L|) + (1 + |L|)³/K].
5. **Choice of lattice points.** Fix an admissible δ₁ with ν_{δ₁} ≢ 0. Then ν_δ ≢ 0, with
   coefficients bounded and bounded below, for all δ near δ₁. Take the infinitely many p with
   q·p = −j₀ and p − Kξ₀ near δ₁.
6. **Rouché.**
   * Let D := deg ν_δ, and let u⁰ be a k-th root of −ν_δ(−(log K)/k)/(2πiKμκ). Then
     |u⁰|^k ≍ (log K)^D/K and log u⁰ = −(log K)/k + O(log log K).
   * On the circle |u − u⁰| = ϱ|u⁰|, with ϱ small enough to separate the k roots:
     * the leading term satisfies |2πiKμκ(u^k − u⁰^k)| ≥ c_kK|u⁰|^k ≍ (log K)^D;
     * ν_δ(L) − ν_δ(log u⁰) = O((log K)^{D−1}). This is 0 if D = 0;
     * E = o(1);
     * replacing ν_δ(−(log K)/k) by ν_δ(log u⁰) moves the comparison root by o(|u⁰|).
   * So for large K, G has a zero u_K in the disc |u − u⁰| < ϱ|u⁰|.
7. **Conclusion.** y_K := 2πip + v_P log u_K + log h(u_K) is an exponential point of X × W. As K
   grows, |y_K| → ∞, so the points are distinct. ∎

**Iterating when ν vanishes.** Put Ψ_δ(K, L) := Φ(2πiKξ₀ + 2πiδ + v_PL + log h(0)) − x, a
polynomial in (K, L). Expanding,
Ψ_δ = Σ_{j≥2} (2πiK)^{d−j}ν^{(j)}_δ(L), with ν^{(2)} = ν_δ. The terms with j = 0, 1 vanish:
Φ_d(ξ₀) = 0, and the coincidence branch has been chosen.

> **Theorem LS′ (iterated, simple contact).** Assume (LS1), (LS2) with k = 1, and Ψ_δ ≢ 0 for
> some admissible δ. Then X × W has infinitely many exponential points y_K → P, with
> log|u_K| = −(j₁ − 1)·log K + O(log log K). Here j₁ is the least j with ν^{(j)}_δ ≢ 0.

*Proof.*
* Write y = y₀ + ε(u), with y₀ := 2πiKξ₀ + 2πiδ + v_PL + log h(0) and
  ε(u) := log h(u) − log h(0) = O(u).
* Taylor expansion gives Φ(y) − x = Ψ_δ(K, L) + ∇Φ(y₀)·ε(u) + O(K^{d−2}|u|²).
* Since ∇Φ(y₀) = (2πiK)^{d−1}μq + O(K^{d−2}(1 + |L|)) and q·ε(u) = κu + O(u²), the equation
  reads
  (2πiK)^{d−1}μκu[1 + O(u) + O((1 + |L|)/K)] + (2πiK)^{d−j₁}ν^{(j₁)}_δ(L)[1 + o(1)] = 0.
* The two terms balance at |u| ≍ (log K)^D/K^{j₁−1}. The Rouché argument of step 6 goes through
  unchanged. The bracket is 1 + o(1) because k = 1: the order-K^{d−2} cross terms are O(u·L),
  which is small against K·u. ∎

> **Corollary LS″.** Assume (LS1), (LS2) with k = 1, and suppose ξ₀ lies in no proper rational
> subspace of q^⊥. If X × W is additively free, it has infinitely many exponential points.

*Proof.*
* The admissible δ are dense in an affine translate of q^⊥ modulo ℝξ₀, by Kronecker: the lattice
  q^⊥ ∩ ℤⁿ projects densely along an irrational line of q^⊥.
* If Ψ_δ ≡ 0 for all of them, then by polynomiality Φ − x vanishes on the Zariski closure of
  {2πiKξ₀ + 2πiδ + v_PL + log h(0)}. That closure is a complex affine hyperplane {q·y = const},
  since v_P and ξ₀ both lie in q^⊥.
* X is irreducible of dimension n − 1, so it would equal that rational hyperplane, contradicting
  additive freeness. Theorem LS′ applies. ∎

**Why it is a new chart.**
* At the real direction ξ₀ the Kronecker condition asks for s^q = w*. On W this value is omitted,
  so the bounded chart of Theorem K has no solution.
* The next-order term ν_δ at order K^{d−2} is balanced by s^q − w* ≈ κu^k. That forces s towards
  P at the rate |u|^k ~ (log K)^D/K. This is the "mixed real/toric chart" of `BOUNDARY_EAC.md`
  §8.4, item 5.
* It is the same mechanism as y·e^y = 1 (`END_ROUCHE_GENERAL.md` §5): there too the solutions sit
  at Re y ≈ −log|y|.

### 2.3 Theorem P⁺

> **Theorem P⁺.** Let n ≥ 2, d ≥ 2, W ⊆ (ℂ^×)ⁿ a free irreducible curve, and X = {Φ = x}
> irreducible. Then X × W has infinitely many exponential points, except possibly when both:
> * (i) Theorem E fails at every puncture with Φ_d(v_P) ≠ 0. By Lemma R, Φ_d = λR with R real and
>   hyperbolic for those v_P; and
> * (ii) every smooth real zero ξ of Φ_d (the puncture directions v_P with Φ_d(v_P) = 0 included)
>   has ∇Φ_d(ξ) = μ_ξq_ξ rank-1 rational, and s^{q_ξ} omits w*(ξ) on W. Moreover, at every
>   puncture P where w*(ξ) is the boundary value, the log-scale chart is degenerate in one of two
>   ways:
>   * s^q − w_P vanishes to order k ≥ 2 at P and ν_δ ≡ 0 for all admissible δ; or
>   * k = 1 and Ψ_δ ≡ 0 for all admissible δ, which by Corollary LS″ forces ξ into a proper
>     rational subspace of q^⊥, typically an isolated rational direction.
>
>   This includes the case where Φ_d has no smooth real zero at all.

*Proof.*
* If (i) fails, Theorem E applies.
* If some smooth real zero ξ has ∇Φ_d(ξ) ∉ ℂ·ℚⁿ, Theorem K applies there through Theorem BG, as in
  Theorem RA(a). It is used at a puncture direction in case (A), and in Theorem P, step 2,
  otherwise.
* If ∇Φ_d(ξ) = μq and s^q attains w*(ξ) on W, Corollary K2 applies.
* If the value is omitted, it is a boundary value at a puncture P with q·v_P = 0, as in Theorem
  RA(c). Then Theorem LS applies at (ξ, P) unless (LS4) fails. If k = 1, Theorem LS′ and
  Corollary LS″ apply unless Ψ_δ ≡ 0. ∎

*In case (B) of Theorem P*, ξ can be taken generic in q^⊥. So by Corollary LS″, a free X × W has
exponential points as soon as s^q − w_P has a simple zero at the relevant puncture.

**What is left for curves.** (§§2.5–2.6 shrink this list; the updated form follows the
original.)
* **(P⁺-a)** Every real zero of Φ_d is singular. Examples: R with no simple factor; case (A) with
  every v_P singular on Z(Φ_d).
* **(P⁺-b)** LS-degenerate coincidences:
  * a contact of order k ≥ 2 of s^q with w_P at P, together with ν_δ ≡ 0. The iteration of
    Theorem LS′ then has competing cross terms;
  * Ψ_δ ≡ 0 at a direction lying in a proper rational subspace of q^⊥.
* Both are further degenerations, and an iteration of the same expansion is the natural tool.
  Here, unlike in the old residue (B), the omitted coincidence value is no longer an obstruction
  by itself.

*Updated by §§2.5–2.6.*
* For d = 2 nothing is left (Theorem Q₂).
* For d ≥ 3, (P⁺-a) shrinks to (P⁺-a′): every real zero of Φ_d is singular, and Theorem E⁺ (in
  its Newton-polygon form) applies to no pair (puncture, real multiple factor S^m of Φ_d). That
  means:
  * every such factor with transversal real zeros has no binomial steepest edge of positive
    slope (for instance 2·ord_S Φ_{d−1} ≥ m, with further vanishing at the next order); or
  * Φ_d has no real factor with smooth real zeros. This is possible only in case (A), where the
    real zeros of Φ_d contain the spanning set {v_P} but have dimension < n − 1.
* (P⁺-b) is unchanged for d ≥ 3.

### 2.4 Numerical check (`num/ls_check.py`, output `num/ls_check.out`)

Two examples in case (B) of Theorem P, where no earlier result of the project applies.

* **Example 1 (n = 2).**
  * Φ = y₁y₂ + c₁y₁ + c₂y₂ + c₀ and W = {s₁ = w(1 + gs₂)}, with c₂ = −log w and
    c₁ = −log(−1/g). So s₁ omits w and s₂ omits −1/g, which is case (B).
  * Theorem LS at ξ₀ = (0, 1), q = (1, 0), P = {s₂ → 0}, with u = s₂ and k = 1.
  * For K = 10, …, 10⁶, the solutions satisfy |u|·|y₂|·|g/N₀| → 1.000000 and Re y₂ = −log K + const.
    The residuals are ≤ 10⁻³⁴, and s ∈ W holds to 10⁻⁴⁰.
* **Example 2 (n = 3, Construction 3).**
  * Φ = y₁y₂y₃ + β·y + β₀, and W is the line s_j(t) = 1 + m_j(t − τ_j), built so that s₁ = 1
    exactly where s₂ = 0, and cyclically. So every s_j omits 1, and κ_q = 0 for each factor y_j.
    This is case (B).
  * dim π₁(V) = 2 = n − 1, so the example lies outside Brownawell–Masser, Mantova–Masser and
    Gallinaro's L × W.
  * Theorem LS at ξ₀ = (0, 1, √2), q = e₁, P = {t → τ₁}.
  * For K = 10, …, 10⁶: K|t − τ₁| → 0.19028, Re y₂ = −log K + const, Re y₃ → log|s₃(P)|, and
    s₁ → 1, the omitted value. The residuals are ≤ 10⁻³⁹ relative to K², and s ∈ W holds to
    10⁻³⁵.

### 2.5 Theorem E⁺: a multiple real factor at a puncture

This is the first step of the Newton-polygon iteration that (P⁺-a) needs. It works at a
puncture, where Theorem E is blind because Φ_d is a real hyperbolic form with only multiple
factors.

**Setting.**
* P is a puncture with valuation vector v := v_P. The end of exp⁻¹(W) at P is parametrised as
  in `PROP_D.md` §2, Step 1: y(w, p) = vw + α + L(e^w) + 2πip, with p ∈ ℤⁿ, Re w < log ρ and L
  holomorphic, L(0) = 0. Write w = 2πit. Then y = 2πi(p + vt) + α + L(e^{2πit}), and the point
  is close to P exactly when Im t is large.
* Put F(z) := Φ(2πiz + α) − x. Grouping by powers of 2πi,
  F(z) = Σ_{j=0}^{d} (2πi)^{d−j}B_j(z), with B_j(z) := Σ_{i=0}^{j} (1/i!)D^iΦ_{d−j+i}(z)[α,…,α]
  (minus x when j = d).
  * B_j is homogeneous of degree d − j.
  * B₀ = Φ_d and B₁ = Φ_{d−1} + DΦ_d(z)α.

**Hypotheses.**
* **(E⁺1)** Φ_d = S^m·T with m ≥ 2, S ∈ ℝ[y] irreducible over ℂ, T ∈ ℂ[y] and S ∤ T.
* **(E⁺2)** Some ξ̂ ∈ ℝⁿ has S(ξ̂) = 0, ∂_vS(ξ̂) ≠ 0 and T(ξ̂) ≠ 0. Call such ξ̂ *transversal*.
  * They form an open subset 𝒰 of Z_ℝ(S). It is symmetric under ξ̂ ↦ −ξ̂, and Zariski dense in
    Z(S): it is an open piece of a real (n − 1)-manifold inside the irreducible hypersurface Z(S).
* Write Φ_{d−1} = S^kU with S ∤ U, so k := ord_S Φ_{d−1}. If Φ_{d−1} = 0, put k = ∞.
* **(E⁺3)** 2k < m.

If S has a smooth real zero off Z(T), then (E⁺2) holds at some puncture, because the v_P span
ℝⁿ. In case (i) of Theorem P⁺ every factor of R is real, with Zariski-dense real zeros
(`KRONECKER.md` §1). Φ_d(v) ≠ 0 is **not** needed.

> **Theorem E⁺.** Assume (E⁺1)–(E⁺3), and put θ := (m − 1 − k)/(m − k) ∈ (0, 1). Then
> {Φ = x} × W has infinitely many exponential points y with e^y → P. Along them:
> * y = 2πi(p + vt) + α + L(e^{2πit}), with p ∈ ℤⁿ and t = t₀(p) + s;
> * t₀(p) ∈ ℝ, and p + vt₀(p) is a transversal zero of S;
> * s = |p|^θ(σ + O(|p|^{−η})) for some η > 0, where σ is a root with Im σ > 0 of
>   σ^{m−k} = A(ξ̂) := −(∂_vS(ξ̂))^{k−m}U(ξ̂) / (2πi·T(ξ̂)),   ξ̂ := (p + vt₀(p))/|p|.
>
> In particular Re y = −2π|p|^θ(Im σ + o(1))·v + O(1).

*Proof.*
1. **The local polynomial.**
   * Let 𝒰₀ := {ξ̂ ∈ 𝒰 : U(ξ̂) ≠ 0}. It is open and symmetric. It is dense in 𝒰, because U ≢ 0
     on Z(S) and 𝒰 is Zariski dense in Z(S).
   * Fix ξ̂₀ ∈ 𝒰₀, to be chosen in step 3. Since ∂_vS(ξ̂₀) ≠ 0, the implicit function theorem
     gives an open cone Γ ∋ ξ̂₀ and a real-analytic t₀: Γ → ℝ, homogeneous of degree 1, with
     S(p + vt₀(p)) = 0.
   * Put ξ = ξ(p) := p + vt₀(p). The map p ↦ ξ(p) is a submersion onto Z_ℝ(S) near ξ̂₀.
   * Expanding in s ∈ ℂ, F(ξ + vs) = Σ_{j,a} (2πi)^{d−j}c_{j,a}(ξ)s^a, where
     c_{j,a} := (1/a!)∂_v^aB_j is homogeneous of degree d − j − a. On Z(S):
     * *j = 0:* c_{0,a} = 0 for a < m, and c_{0,m} = (∂_vS)^mT ≠ 0 on 𝒰.
     * *j = 1:* DΦ_d(z)α = mS^{m−1}(DS·α)T + S^m(DT·α) vanishes to order m − 1 along Z(S), and
       Φ_{d−1} to order k. By (E⁺3), k ≤ m − 2, so c_{1,a} = 0 for a < k and
       c_{1,k} = (∂_vS)^kU ≠ 0 on 𝒰₀.
2. **The Newton polygon.**
   * Put s = |p|^θσ. The term (j, a) has size |p|^{d−j−a(1−θ)}|σ|^a, and 1 − θ = 1/(m − k).
   * The terms (0, m) and (1, k) have the same exponent E* := d − m/(m − k). Every other
     nonzero term has a smaller exponent:
     * (0, a) with a > m, because θ < 1;
     * (1, a) with a > k, because then d − 1 − a/(m − k) < E*;
     * every (j, a) with j ≥ 2, because d − j − a(1 − θ) ≤ d − 2 < E*. This last inequality is
       m/(m − k) < 2, which is exactly (E⁺3).
   * Let 𝒦 ⊂ 𝒰₀ be compact and M > 0. By homogeneity, uniformly for ξ̂ ∈ 𝒦 and |σ| ≤ M,
     |p|^{−E*}(2πi)^{−d}F(ξ + v|p|^θσ) = (∂_vS)^mT(ξ̂)·σ^k(σ^{m−k} − A(ξ̂)) + O(|p|^{−η}),
     with η > 0 the least gap between exponents.
   * The bracket has m − k simple roots, those of σ^{m−k} = A(ξ̂), with A ≠ 0 on 𝒰₀.
3. **A root pointing into the end.**
   * If m − k ≥ 3, the m − k roots are spaced at angles 2π/(m − k) < π, so one lies in the open
     upper half-plane.
   * If m − k = 2, then A is homogeneous of degree m − k − 1 = 1, so A(−ξ̂) = −A(ξ̂). If
     A(ξ̂) ∈ (0, ∞), then A(−ξ̂) < 0 and ±i|A|^{1/2} are its square roots.
   * In both cases we can choose ξ̂₀ ∈ 𝒰₀ (ξ̂₀ or −ξ̂₀ of any first choice) with a root
     Im σ > 0. The roots are simple, so there is a compact neighbourhood 𝒦 ⊂ 𝒰₀ of ξ̂₀ and a
     continuous root σ(ξ̂) on 𝒦 with Im σ ≥ 2c₀ > 0.
4. **Rouché.**
   * Let Γ′ := {p ∈ Γ : ξ(p)/|p| ∈ int 𝒦}. This is an open cone. Its lattice points fall into
     infinitely many classes modulo ℤv.
   * For p ∈ Γ′ ∩ ℤⁿ, put G_p(σ) := |p|^{−E*}(2πi)^{−d}[Φ(y(2πi(t₀(p) + |p|^θσ), p)) − x].
   * Since t₀(p) is real, Im t = |p|^θ Im σ. On the disc D := {|σ − σ(ξ̂)| ≤ r}, with r ≤ c₀
     small enough to isolate the root, Im t ≥ c₀|p|^θ. So the end parametrisation applies for
     large |p|, and |Φ(y) − F(p + vt)| ≤ C|p|^{d−1}e^{−2πc₀|p|^θ}.
   * So G_p equals the bracket of step 2 up to O(|p|^{−η}), uniformly on D. The bracket has one
     simple zero in D and is bounded below on ∂D, uniformly for ξ̂ ∈ 𝒦.
   * By Rouché, G_p has a zero σ_p in D for all large |p|.
5. **Conclusion.**
   * y_p := y(2πi(t₀(p) + |p|^θσ_p), p) is an exponential point of X × W, with
     |u| = e^{−2π Im t} ≤ e^{−2πc₀|p|^θ} → 0.
   * Lattice points in different classes modulo ℤv give different points: y fixes e^w, hence w
     modulo 2πi, hence p modulo v. ∎

**Newton-polygon form.** The same proof gives more.
* Let θ* := max{1 − j/(m − a) : a < m, c_{j,a} ≢ 0 on Z(S)}, and suppose that θ* > 0 and that
  the maximum is attained at a single pair (j*, a*).
* Then exponential points exist, with s ~ |p|^{θ*}σ and σ^{m−a*} = −(2πi)^{−j*}c_{j*,a*}/c_{0,m}.
* The root with Im σ > 0 exists for the same reason as in step 3. If m − a* = 2, then θ* > 0
  forces j* = 1, and the ratio has odd degree m − a* − j* = 1.
* (E⁺3) is the case (j*, a*) = (1, k).
* *Example.* Φ_d = λS³ with S² | Φ_{d−1} and S ∤ Φ_{d−2}. Then (j*, a*) = (2, 0) and θ* = 1/3,
  because on Z(S) we have c_{2,0} = B₂ = Φ_{d−2}.

### 2.6 Theorem Q₂: quadrics times curves

> **Theorem Q₂.** Let n ≥ 2, let Φ ∈ ℂ[y] have degree 2 with Φ − x irreducible, and let
> W ⊆ (ℂ^×)ⁿ be a free irreducible curve. Then {Φ = x} × W has infinitely many exponential
> points.
>
> With Gallinaro's Theorem 8.8 for hyperplanes, this covers every additively free X of degree
> at most 2. For n ≥ 3 such X × W have dim π₁ = n − 1 ≥ 2, so they lie outside the cases listed
> in ROADMAP §1 (an expert should confirm this).

*Proof.* Write Φ₂(y) = ½yᵀHy. We follow Theorem P⁺ and check that for d = 2 none of its
exceptional cases survives.
* **Theorem E.** If some puncture has Φ₂(v_P) ≠ 0 and Φ₂ is not λ times a real form hyperbolic
  in direction v_P, then (⋆) holds there by Lemma R, and Theorem E applies.
* **Case (A): Φ₂(v_P) = 0 for every P.**
  * The singular zeros of Φ₂ form ker H. If every v_P lay in ker H, then H = 0, because the v_P
    span ℝⁿ.
  * So some v_{P₀} is a smooth zero, and Theorem RA applies at ξ₀ = v_{P₀}. In parts (a) and (b)
    we are done. In part (c), Lemma Q below supplies (LS4).
* **Case (i): Φ₂ = λR, R real and hyperbolic.** A real quadratic form that is hyperbolic in some
  direction has at most one eigenvalue of one sign. So R is one of three kinds.
  * *Rank ≥ 3.* R is irreducible and not linear. Theorem P, step 2, gives Corollary K1.
  * *Rank 2.* R = (a·y)(b·y), with simple real linear factors.
    * If a or b is not a real multiple of a rational vector, Corollary K1 applies.
    * Otherwise Theorem P, step 3, applies. It gives Corollary K2, or else the coincidence value
      is omitted. In that case Theorem LS applies at the corresponding puncture, again with
      (LS4) from Lemma Q.
  * *Rank 1.* R = (a·y)².
    * Some puncture has a·v_P ≠ 0, because the v_P span ℝⁿ.
    * There Theorem E⁺ applies with S = a·y, m = 2 and T = λ. Every real ξ̂ ∈ a^⊥ is transversal.
    * (E⁺3) says that a·y ∤ Φ₁. If a·y | Φ₁ instead, then Φ − x is a quadratic polynomial in
      a·y alone, hence reducible, which is excluded. ∎

> **Lemma Q.** Let d = 2 and Φ − x be irreducible. Then (LS4) holds at every configuration
> (ξ₀, P) satisfying (LS1) and (LS2).

*Proof.*
* For d = 2,
  Φ(2πiKξ₀ + Z) − x = (2πiK)²Φ₂(ξ₀) + 2πiK[ℓ·Z + c] + Φ₂(Z) + Φ₁(Z) + Φ₀ − x.
* Take Z = 2πiδ + log h(0) + v_PL with q·δ = −j₀. Then ℓ·Z + c = μ(−2πij₀ + q·log h(0)) + c = 0.
  Also Φ₂(ξ₀) = 0.
* So ν_δ(L) = Φ(2πiKξ₀ + Z) − x for **every** K ∈ ℂ, and ν_δ depends on δ only modulo ℝξ₀.
* The admissible δ include, modulo ℝξ₀, the projection of every p ∈ Λ := {p ∈ ℤⁿ : q·p = −j₀}.
  Indeed, p can be moved by lattice vectors of q^⊥ that are almost parallel to ξ₀, with
  p·ξ₀ → ∞. If ξ₀ is rational, multiples of ξ₀ itself will do. If not, use Dirichlet.
* So if ν_δ ≡ 0 for every admissible δ, then Φ − x vanishes on log h(0) + 2πiΛ. That set is
  Zariski dense in the rational affine hyperplane {q·y = −c/μ}.
* Then X would contain that hyperplane, hence equal it, which contradicts irreducibility in
  degree 2. ∎

For d ≥ 3 the same argument gives only Ψ_δ ≢ 0 (Corollary LS″). The cross terms of order
K^{d−2}, K^{d−3}, … are what make (P⁺-b) possible there.

**Density is not claimed.** Theorem Q₂ is an existence statement.
* Zariski density holds where Theorems Z_K and Z_E apply (`KRONECKER.md` §5).
* For the E⁺ and LS points it is open. Both run into a puncture of W, and the limit-set argument
  of `KRONECKER.md` §5 does not apply to them.
* Products are only a test class for Bays–Kirby: the Rabinowitsch trick that turns existence into
  density leaves the class of products.

### 2.7 Numerical check of Theorem E⁺ (`num/eplus_check.py`, output `num/eplus_check.out`)

* **Setting.** n = 3, W is a generic line in (ℂ^×)³, P = {s₁ → 0}, v = e₁, and a = (1, √2, 0).
  * Φ_d = λ(a·y)^d has no smooth real zero, so Theorem K has nothing to work with.
  * Theorem E fails at every puncture.
  * So both examples lie in (P⁺-a). For each lattice point p, the exact equation in L = log u
    is solved by Newton's method from the predicted start.
* **Example 1.** Φ = λ(a·y)² + b·y + c₀, with m = 2, k = 0 and θ = 1/2.
  * In five directions and for |p| = 10, …, 10⁶, Im s/|p|^{1/2} → Im σ.
  * The relative error decays like |p|^{−1/2}, and Re L reaches −2903 at |p| = 10⁶, where
    |u| ≈ 10^{−1261}.
  * The pair of directions ±e₃ shows the sign flip A(−ξ̂) = −A(ξ̂) of step 3. In direction −e₃,
    Im σ = 0.016 is small but positive, and the points still run into P, slowly.
* **Example 2.** Φ = λ(a·y)³ + γy₂y₃ + b·y + c₀, with m = 3, k = 0 and θ = 2/3.
  * In five generic directions, the error decays like |p|^{−2/3}, and Re L reaches about
    −2.4·10⁴.
  * Directions with ξ₂ξ₃ = 0 are excluded, because B₁ = γξ₂ξ₃ vanishes there.
* Residuals are ≤ 10⁻⁵⁶ relative to |p|^{m−1} throughout.

## 3. General V: what is reduced, and what remains

> **Proposition R1 (real points of the cone on the fan).** Let V = X × W, and let v ∈ C_X ∩ ℝⁿ be
> a smooth point lying in the relative interior of a cone τ of Trop(W). Then:
> * every FK chart at τ along ζ = ωv is non-rotund;
> * the GK chart at the real direction ξ₀ = v is available, with limit fibre W.
>
> It is good if L(v)∘dlog is generically injective on TW, and (F) holds or the coincidence value
> avoids B.

*Proof.*
* L(ζ) = ω^{d−1}·L(v) up to the row scalings, and L(v)v = 0 by Euler. So v ∈ span τ ∩ ker L, and
  (b) fails (Proposition C1).
* The second statement is Corollary GG, for products. ∎

**The log-scale mechanism in general (not proved).** Proposition BR reduces a rational
coincidence to the condition χ(γ) = w*, for a character map χ on the boundary variety Γ.
* If w* is omitted by χ on Γ, it is a value of χ on a boundary stratum of a compactification of
  Γ, at a cone ρ of Trop(Γ) with Qv_ρ = 0.
* The analogue of §2.2 is the chart y = Kζ₀ + (log K)·v_ρ + O(1). There the next-order terms are
  balanced against χ − w* ≈ u^{k} along ρ.
* For r = 1 this is Theorem LS. For r ≥ 2, the Rouché step needs a several-variable version with
  logarithmic terms. This is not carried out.

**What A7 still needs in general.**
1. **Singular contacts and directions** (ζ₀ or ξ₀ singular on C_X). The next order is quadratic.
   A Newton-polygon-type iteration of charts is needed. This includes (P⁺-a).
   * *Started:* Theorem E⁺ is the first step for products with a curve, at a puncture with a
     binomial steepest edge.
   * Not done: non-binomial edges, real zeros with bounded local roots (a "singular Kronecker"
     chart), and every non-product case.
2. **Non-rotund limits** not covered by Proposition R1.
3. **Non-reduced or non-transverse boundaries** (W not schön along Γ).
4. **The general log-scale chart** for r ≥ 2 (above), and the LS-degenerate case (P⁺-b).
5. **Aligned resonances** for density (`DENSITY_IRRATIONAL.md` §5).
6. **A termination statement.** For free rotund V at a K-generic parameter, the iteration of
   charts must reach a good one. Rotundity of V should be what forces this. Neither the iteration
   nor its termination is proved.

**What this note changes.** Products with a curve, which earlier left two open residual cases,
now leave only doubly degenerate ones (P⁺-a′, P⁺-b), and none at all in degree 2 (Theorem Q₂). The log-scale chart, which `END_ROUCHE_GENERAL.md`
§6 named as missing, is now constructed in the first case where it is needed. A7 in general
remains the main open problem of route A.
