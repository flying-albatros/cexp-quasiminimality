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

**What is left for curves.**
* **(P⁺-a)** Every real zero of Φ_d is singular. Examples: R with no simple factor; case (A) with
  every v_P singular on Z(Φ_d).
* **(P⁺-b)** LS-degenerate coincidences:
  * a contact of order k ≥ 2 of s^q with w_P at P, together with ν_δ ≡ 0. The iteration of
    Theorem LS′ then has competing cross terms;
  * Ψ_δ ≡ 0 at a direction lying in a proper rational subspace of q^⊥.
* Both are further degenerations, and an iteration of the same expansion is the natural tool.
  Here, unlike in the old residue (B), the omitted coincidence value is no longer an obstruction
  by itself.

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
2. **Non-rotund limits** not covered by Proposition R1.
3. **Non-reduced or non-transverse boundaries** (W not schön along Γ).
4. **The general log-scale chart** for r ≥ 2 (above), and the LS-degenerate case (P⁺-b).
5. **Aligned resonances** for density (`DENSITY_IRRATIONAL.md` §5).
6. **A termination statement.** For free rotund V at a K-generic parameter, the iteration of
   charts must reach a good one. Rotundity of V should be what forces this. Neither the iteration
   nor its termination is proved.

**What this note changes.** Products with a curve, which earlier left two open residual cases,
now leave only doubly degenerate ones (P⁺-a, P⁺-b). The log-scale chart, which `END_ROUCHE_GENERAL.md`
§6 named as missing, is now constructed in the first case where it is needed. A7 in general
remains the main open problem of route A.
