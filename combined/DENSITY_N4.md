# Zariski density at the n = 4 charts of Theorem N4

**Status.** All statements are [P] except where a label says otherwise.
* §1 Proposition CS and Corollary ZP: every rational plane with (E) is density-good for free X
  (closes the RP₂ coset gap; no (CI), no schön W).
* §2 Lemma TS (a 2-dimensional definable set meets a thin slab around a cone in no rational plane
  in o(T²) lattice points; the slab itself has ≍ T²) and Proposition ZS (density from ≍ T²
  chart points on sheets in such a slab).
* §3 Lemma CH, Corollary ZS₁ (rigid coincidence value) and Corollary ZG (moving value): the
  s = 1 charts on components of real type, including those of Corollaries RP, RP₀ (at points of
  real-type components) and Lemma FC, and the real corner charts at irrational directions.
* §4 Proposition ZW: density along an arc of wall contacts (Lemma W₈, Theorem LS_W⁺) unless the
  imaginary parts of the arc lie in a rational plane.
* §5 Theorem N4_Z [P, Gal]: density for X a complete intersection, W schön and C generically
  reduced, except (Z1) cylindrical W with Propositions Z_CYL, Z_CYL′ failing, and (Z2) every
  component a plane without (E) or planar-walled.
* §6 the charts N4_Z does not need (isolated real points), and the gaps found; §7 numerics.

**Why thin slabs.** A count of sheets in a lattice of rank 3 against a zero set of dimension 2
does not give density: the chart sheets near a 2-dimensional cone of directions are counted many
times over, since a shift of the sheet by a corner ray (or a deck transformation of D̃) gives the
same exponential point, and the number of exponential points of X × W with |y| ≤ T is O(T²).
What works is the thin-slab form of §2: the canonical sheets lie within O(1) of an irrational
cone, and a definable set of dimension 2 meets such a slab in o(T²) lattice points.

**Notation and labels** are those of the notes: `GLOBAL_N4.md` §4 for rational planes,
`PRODUCTS_SURFACE.md` §§2h–4d for the charts, `DENSITY_IRRATIONAL.md` for Theorems ZI and Z_GK.
"Definable" means definable in
ℝ_{an,exp}, with ℂ identified with ℝ².

## 1. Rational planes with (E): a moving value on a bad coset

Corollary KD₃ of `GLOBAL_N4.md` gives density on a rational plane with (E) in the rigid case and
in the non-rigid case when e^{z₀(ξ)} ∉ B for some real ξ ∈ Θ. Its remark leaves the coset case
of Corollary RP₂ with E_κ ⊆ B, which contains case (ii) of step 4 of RP₂ (the chart of Theorem
LS₂(α) with a rational second row). The bad set B is then, near the moving coincidence value, the
coset E_κ itself, a smooth curve that is a line in logarithmic coordinates. This is the frozen
tangent case of Proposition KD₂ with a linear branch, except that the base point moves along the
branch. The fixed-point argument goes through on polydiscs adapted to E_κ, and then so does the
density argument of Corollary KD₃.

**Setting** (that of Theorem KD). n = 4, W ⊆ (ℂ^×)⁴ is a free surface, Π a rational plane with
Π_ℂ a component of C along which C is generically reduced, in coordinates y = (u, v), s = (s′, s″)
with Π_ℂ = {v = 0} and χ = s″. (E) holds, d := deg χ ≥ 1, and B ⊆ (ℂ^×)² is the bad set of χ.
Θ ⊆ ℙ(Π_ℂ) is a compact connected neighbourhood of a real arc, avoiding the finitely many points
where ℙ(C) is singular or not reduced, and X ⊇ {(u, z(u)) : u ∈ U_Θ} with z = Σ_{j≥0} z_j, z_j
homogeneous of degree −j. Norms are max norms; C₁, C₂, … do not depend on k.

> **Proposition CS (a coincidence value moving in a bad coset) [P].** In this setting let X be
> free, and suppose that z₀ is not constant and that e^{z₀(ξ)} ∈ B for every real ξ with
> [ξ] ∈ Θ.
> * (a) There are a primitive m ∈ ℤ² and κ ∈ ℂ^× with e^{m·z₀} ≡ κ, and the coset
>   E_κ := {w ∈ (ℂ^×)² : w^m = κ} is an irreducible component of B.
> * (b) Put A(u) := m·z(u) − m·z₀, and let j′ ≥ 1 be least with m·z_{j′} ≢ 0. There are an open
>   cone K ⊆ Π around a real ξ with [ξ] ∈ Θ, and k₀, with the following property. For every
>   k ∈ ℤ² ∩ K with |k| ≥ k₀, X × W has d exponential points y = (u, z(u)), one in each sheet of
>   χ over w*e^{Q_k} for a polydisc Q_k defined in the proof, with u = 2πik + O(log|k|). Here
>   w* := e^{z₀(ξ)}. Each exponential point arises from at most 9 pairs (k, sheet), so X × W has
>   at least cR² exponential points with |y| ≤ R, for some c > 0 and all large R.
> * W need not be schön, and no condition is put on the points of χ̄⁻¹(E_κ).

*Proof.*
1. **(a).** The real arc of Θ is a totally real submanifold of maximal dimension of ℙ(Π_ℂ) ≅ ℙ¹,
   and z₀ is a rational function on ℙ(Π_ℂ), regular on Θ. Suppose z₀₁, z₀₂ were ℚ-linearly
   independent modulo constants. Then Lemma AX of `BOUNDARY_EAC.md` §8.3 (P = ℙ(Π_ℂ), y = z₀)
   makes {([ξ], e^{z₀(ξ)})} Zariski dense in ℙ¹ × (ℂ^×)², so it does not lie in the proper closed
   set ℙ¹ × B, against the hypothesis. So m·z₀ is constant for a primitive m ∈ ℤ², and
   e^{m·z₀} ≡ κ.
   * The map [ξ] ↦ e^{z₀(ξ)} is holomorphic on the interior of Θ, with values in E_κ, and not
     constant, since z₀ is not constant and e^{m·z₀} is. So its image contains a non-empty open
     subset of E_κ ≅ ℂ^×. That image lies in B, by the hypothesis and analytic continuation from
     the real arc (B is closed and analytic). An irreducible curve that shares an open subset with
     B is a component of B. E_κ is irreducible, as m is primitive.
2. **A(u) ≢ 0, and the choice of ξ.** If A ≡ 0, then m·v = m·z₀ is constant on an open subset of
   X, hence on X, against freeness. So j′ exists, and A = m·z_{j′} + O(|u|^{−j′−1}) on U_Θ.
   * m·z_{j′} is holomorphic and homogeneous on the cone over the interior of Θ and not ≡ 0. A
     homogeneous holomorphic function that vanishes at 2πiη for η in an open set of real
     directions vanishes identically, since iℝ² is totally real in ℂ². So it vanishes at 2πiξ for
     only finitely many real directions [ξ] of the arc.
   * Let B′ be the union of the components of B other than E_κ. Then E_κ ∩ B′ is finite, and
     [ξ] ↦ e^{z₀(ξ)} is not constant on the arc, so it meets that finite set at finitely many
     [ξ] only.
   * Fix a real ξ, [ξ] interior to Θ, with m·z_{j′}(2πiξ) ≠ 0 and w* := e^{z₀(ξ)} ∉ B′. Choose
     m′ ∈ ℤ² with det(m, m′) = 1, and use on ℂ² the linear coordinates a := m·t, b := m′·t.
   * Choose ρ₀ ∈ (0, 1) so small that the set of w*e^t with |a|, |b| < ρ₀ misses B′, and so that
     |m·t| < ρ₀ < 2π there. Let G be the set of such t with w*e^t ∈ B. Then G = {a = 0}: indeed
     (w*e^t)^m = κe^{a}, which equals κ iff a ∈ 2πiℤ, that is a = 0.
3. **Targets.** Choose a closed cone K₁ ⊆ Π around ξ with [η] ∈ Θ for η ∈ K₁ ∖ 0, so narrow that
   |m·z_{j′}(2πiη)| ≥ c₁|η|^{−j′} and |m′·(z₀(η) − z₀(ξ))| < ρ₀/8 for η ∈ K₁ ∖ 0. For
   k ∈ K₁ ∩ ℤ² put t_k := z(2πik) − z₀(ξ), a_k := a(t_k) = A(2πik) and b_k := b(t_k). Then, for
   |k| large, |a_k| ≍ |k|^{−j′} and |b_k| < ρ₀/4, since z − z₀ = O(|u|^{−1}).
   * By Cauchy's estimates on balls of radius ≍ |u| (on which [u] stays in Θ for K₁ narrow and
     |u| large), |∇A(u)| ≤ C₁|u|^{−j′−1} and |Dz(u)| ≤ C₁|u|^{−1} near the ray of every
     η ∈ K₁.
4. **The adapted polydisc.** For 0 < c < 1/2 let Q_k := {|a − a_k| < c|a_k|, |b − b_k| < ρ₀/4}.
   * Q_k misses G, since |a| ≥ (1 − c)|a_k| > 0 on it, and it lies in the region |a|, |b| < ρ₀ of
     step 2. So w*e^{Q_k} misses B, and its distance to B is at least C₂|a_k| ≥ C₃|k|^{−j′}.
   * Q_k is simply connected, and t ↦ w*e^t is injective on it, as |m·t| < 2π there and b is
     bounded. So steps 3 and 4 of Theorem KD apply to Q_k in place of the ball D_k, with
     r_k := C₃|k|^{−j′}: χ⁻¹(w*e^{Q_k}) is the disjoint union of d open sets Ω_{k,l}, with
     biholomorphisms σ_{k,l}: Q_k → Ω_{k,l} such that χ∘σ_{k,l} = w*e^t, and
     |log|s_i|| ≤ C₄ log|k| on Ω_{k,l} (Łojasiewicz).
   * Let λ_{k,l} := Log s′∘σ_{k,l}, continued from its principal value at t_k. Borel–Carathéodory
     and Cauchy, in each of the variables a and b as in step 3 of Proposition KD₂, give, on the
     polydisc of an eighth of the radii,
     |λ_{k,l} − λ_{k,l}(t_k)| ≤ C₅ log|k|, |∂_aλ_{k,l}| ≤ C₅ log|k|/(c|a_k|) and
     |∂_bλ_{k,l}| ≤ C₅ log|k|/ρ₀.
5. **The fixed point.** Let P_k be the closed polydisc of radii c|a_k|/(log|k|)² and
   ρ₀/(8(log|k|)²) about t_k.
   * On P_k, λ_{k,l} varies by at most 2C₅/log|k|, so |Im λ_{k,l}| < 3π/2 and
     |λ_{k,l}| ≤ C₆ log|k|. Hence 2πik + λ_{k,l}(t) lies in U_Θ, within the balls of step 3.
   * Put Φ(t) := z(2πik + λ_{k,l}(t)) − z₀(ξ). By step 3,
     |a(Φ(t)) − a_k| = |A(2πik + λ_{k,l}(t)) − A(2πik)| ≤ C₁C₆|k|^{−j′−1} log|k|, which is less
     than c|a_k|/(log|k|)² for |k| large, and |b(Φ(t)) − b_k| ≤ C₁C₆|k|^{−1} log|k|, which is
     less than ρ₀/(8(log|k|)²).
   * So Φ maps P_k into itself, and Brouwer's theorem gives a fixed point t*. With
     s := σ_{k,l}(t*) and u := 2πik + λ_{k,l}(t*), e^u = s′ and
     e^{z(u)} = w*e^{Φ(t*)} = w*e^{t*} = χ(s) = s″. So y := (u, z(u)) ∈ X is an exponential point
     with e^y = s.
6. **Counting.** As in step 6 of Theorem KD: the d points of one k are distinct, an exponential
   point determines k up to {−1, 0, 1}², and the sheet given k. Take K an open cone around ξ
   inside K₁. ∎

* **The criterion is exhaustive.** By step 1, on a rational plane with (E) and a non-constant
  coincidence value, either e^{z₀(ξ)} ∉ B for some real ξ (the remark on the non-rigid case
  after Theorem KD, and Corollary KD₃), or the value moves along a coset E_κ that is a component
  of B (Proposition CS). With Theorem KD and Proposition KD₂ in the rigid case, every rational
  plane with (E) along which C is generically reduced is covered, for free X, and W need not be
  schön.
* **What it replaces.** In the coset case (i) of step 4 of Corollary RP₂ with E_κ ⊆ B, and in
  case (ii) there, Proposition CS gives the points without Corollary GG, without the boundary
  curve D and without Theorem LS₂(α). In case (ii) the points it finds are the same: the sheets
  of χ over w*e^{Q_k} run, as |k| → ∞, into χ̄⁻¹(E_κ), which lies in the boundary for generic
  points of E_κ; there |a| ≍ |k|^{−j′} is the log-scale balance |u|^k ≍ 1/K of Theorem LS₂.

> **Corollary ZP (density at every rational plane with (E)) [P].** Let n = 4, X ⊆ ℂ⁴ a free
> irreducible surface and W ⊆ (ℂ^×)⁴ a free surface. Let Π be a rational plane such that Π_ℂ is a
> component of C along which C is generically reduced, and suppose (E) holds at Π. Then the
> exponential points of X × W are Zariski dense in X × W, and at least cR² of them have
> |y| ≤ R, for some c > 0 and all large R. X need not be a complete intersection, nor W schön.

*Proof.* Take Θ as in Corollary KD₄. If z₀ is constant, or if e^{z₀(ξ)} ∉ B for some real ξ ∈ Θ,
this is Corollary KD₃ (with Theorem KD, Proposition KD₂ or the non-rigid remark after Theorem KD
for the count). Otherwise Proposition CS applies. Its points give density by the proof of
Corollary KD₃, with these changes, in the notation of Proposition CS.
1. **Step 1 of KD₃ (a simply connected end).** U₀ := {2πiλ(ξ + wη₀) : |arg λ| < ε, |λ| > R,
   |w| < ε}, with t(u) := z(u) − z₀(ξ). For ε small and R large, on U₀:
   |A(u)| ≥ (c₁/2)|u|^{−j′} > 0, by step 3 of Proposition CS and homogeneity, and
   |b(t(u))| < ρ₀/2. So t(U₀) misses G, and u ↦ w*e^{t(u)} = e^{z(u)} maps U₀ into
   (ℂ^×)² ∖ B, over which χ is a d-sheeted covering. As U₀ is simply connected there are
   holomorphic σ₁, …, σ_d: U₀ → W with χ∘σ_l = e^{z}, and branches L_l of Log s′∘σ_l.
2. **Step 2 of KD₃** is unchanged. The bound |Re L_l| = O(log|u|) is the Łojasiewicz bound of
   step 4 of Proposition CS, since e^{z(u)} is at distance ≳ |A(u)| ≳ |u|^{−j′} from B.
3. **Step 3 of KD₃.** The points of Proposition CS have u = 2πik + O(log|k|) ∈ U₀ for k in a
   smaller open cone K′ around ξ, and each lies on some σ_l. Near such a point σ_l = σ_{k,l′}∘t
   for some l′, as two lifts through χ of the same map that agree at a point agree nearby. So
   DL_l = Dλ_{k,l′}·Dt, and by step 4 of Proposition CS and step 3 there,
   |DL_l| ≤ (C₅ log|k|/(c|a_k|))·C₁|k|^{−j′−1} + (C₅ log|k|/ρ₀)·C₁|k|^{−1} = O(log|k|/|k|),
   as |a_k| ≍ |k|^{−j′}. So D𝔪_l = (I − DL_l)/2πi is invertible at the points, and the rest of
   step 3 holds.
4. **Steps 4 and 5 of KD₃** use only the map 𝔪_l, the count of step 3, freeness of X and the
   rank r ≥ 1 of t. They are unchanged. ∎

* So every rational plane with (E) is density-good for free X. In `MISSING.md` §3 the bullet
  "Corollary RP₂ whose moving coincidence value stays in the bad set of χ (the coset case with
  E_κ ⊆ B, and the chart of Theorem LS₂(α) there)" is closed.
* `num/cs_check.py` (§7) checks Proposition CS on the example of `num/rp2_check.py`, which is case
  (ii) of Corollary RP₂: one point on every sheet of a box of sheets (d = 1).

## 2. Thin slabs of sheets (Lemma TS, Proposition ZS)

At a real-type component with s = 1 the charts of `PRODUCTS_SURFACE.md` §§2i, 4 give points for
sheets p near the 2-dimensional cone of real directions, all on the coincidence branch
q·p = −j₀. The sheets form a rank-3 affine lattice, and a zero set of dimension 2 can contain
O(T²) of its points, which is the order of the number of exponential points. What decides is
that the canonical sheets lie within O(1) of a cone that is not a rational plane: there, a
definable set of dimension 2 contains only o(T²) of them, by equidistribution along lines.

**Notation.** For x ∈ ℝ, ‖x‖ is its distance to ℤ and e(x) := e^{2πix}. An *arc* is
ω: [0, 1] → S² ⊆ ℝ³, injective and real-analytic on a neighbourhood of [0, 1], with ω(θ), ω′(θ)
independent for every θ. Its *cone* is Σ_ω := {Kω(θ) : K > 0, θ ∈ [0, 1]}, and n(θ) is a
continuous unit normal of T_θ := span(ω(θ), ω′(θ)). A plane of ℝ³ is *rational* if it is spanned
by vectors of ℤ³.

> **Lemma TS (thin slabs carry few points of a 2-dimensional definable set) [P].** Let ω be an
> arc whose cone Σ := Σ_ω lies in no rational plane, and let C > 0.
> * (a) If Y ⊆ ℝ³ is definable of dimension ≤ 2, then
>   #{p ∈ Y ∩ ℤ³ : |p| ≤ T, dist(p, Σ) ≤ C} = o(T²) as T → ∞.
> * (b) For p₀ ∈ ℝ³, 0 ≤ θ₁ < θ₂ ≤ 1 and t₁ < t₂, the number of p ∈ ℤ³ of the form
>   p = p₀ + Kω(θ) + t n(θ) with θ ∈ [θ₁, θ₂], t ∈ [t₁, t₂] and 0 < K ≤ T is at least cT², for
>   some c > 0 and all large T. Here n may be any continuous map with n(θ) ∉ T_θ (the proof
>   uses nothing else), so (b) is invariant under linear changes of coordinates.

*Proof.*
1. **Short arcs and adapted coordinates.** Both statements are local in θ: [0, 1] is a finite
   union of short closed intervals, (a) for Σ follows from (a) for the cones over the pieces,
   and for (b) one may shrink [θ₁, θ₂]. A cone over a sub-arc still lies in no rational plane:
   by analyticity, the Zariski closure of a cone over a sub-arc contains Σ. So let the arc be
   short around θ*.
   * Rational directions are dense in S². Take a primitive e₃ ∈ ℤ³ with |⟨e₃, n(θ)⟩| ≥ c₀|e₃|,
     c₀ > 0, for θ in a neighbourhood of the arc (shrink it). Complete e₃ to a ℤ-basis
     (e₁, e₂, e₃) of ℤ³, and write x = x₁e₁ + x₂e₂ + x₃e₃ and π(x) := (x₁, x₂). The lattice is
     ℤ³ in these coordinates, and distances change by a bounded factor.
   * π is injective on every T_θ. So the angle of π(ω(θ)) is strictly monotone in θ, and for a
     short arc Σ is the graph {x₃ = σ(x₁, x₂)} over the closed sector Ω := π(Σ). σ is
     homogeneous of degree 1, real-analytic near Ω ∖ 0 (extend the arc a little), and definable
     (Σ is, as ω is restricted analytic). Its gradient α = (α₁, α₂) is homogeneous of degree 0,
     a real-analytic function α̂(θ) of the direction, and |D²σ(x)| ≤ C₁/|x|.
   * Let Ω′ be a slightly larger closed sector on which σ is still defined. There is C₂ such
     that every p with dist(p, Σ) ≤ C and |p| large has π(p) ∈ Ω′ and |p₃ − σ(π(p))| ≤ C₂.
   * *The slicing direction.* If α̂ is constant, σ is linear and Σ lies in the plane
     {x₃ = α·x}, which is not rational, so α ∉ ℚ². If α̂ is not constant, one of α̂₁, α̂₂ is
     not constant. After exchanging e₁ and e₂ if necessary: **for every m ≥ 1 the set
     Z_m := {θ : mα̂₂(θ) ∈ ℤ} is finite.** (If α̂₂ is not constant, mα̂₂ takes each of the
     finitely many integer values in its range finitely often; if it is a constant, it is
     irrational.)
2. **Equidistribution in windows.** For M ∈ ℕ and η > 0 let
   Bad(M, η) := {θ : ‖mα̂₂(θ)‖ < η for some 1 ≤ m ≤ M}, a finite union of intervals. As η ↓ 0
   these sets decrease, and the intersection of their closures is ⋃_{m≤M} Z_m, a finite set.
   So μ(M, η) := (length of Bad(M, η)) → 0 as η → 0, for fixed M.
   * The Erdős–Turán inequality: for real numbers x₀, …, x_{ρ−1}, an interval I ⊆ ℝ/ℤ and
     M ≥ 1, |#{j : x_j ∈ I}/ρ − |I|| ≤ C_ET(1/M + Σ_{m=1}^M m^{−1}|ρ^{−1}Σ_j e(mx_j)|), with an
     absolute constant C_ET.
   * For x_j = βj + γ the inner sum is at most min(1, 1/(2ρ‖mβ‖)). So if ‖mβ‖ ≥ η for all
     m ≤ M, then (★) |#{j < ρ : βj + γ ∈ I mod 1}/ρ − |I|| ≤ ε_ET := C_ET(1/M + (1 + log M)/(ρη)).
3. **(a): cells.** Take a cell decomposition of Y in the coordinates (x₁, x₂, x₃).
   * A cell of dimension ≤ 1 has a coordinate that is injective on it, so it contains O(T)
     points of ℤ³ ∩ [−T, T]³.
   * A 2-cell over a 1-cell E ⊆ ℝ² (a band f < x₃ < g over E) contains, in the slab and in
     [−T, T]³, at most (2C₂ + 1) points over each of the O(T) points of ℤ² ∩ E ∩ [−T, T]²: O(T).
   * Remains a 2-cell that is the graph of a continuous definable f over an open 2-cell D ⊆ ℝ².
     Put D′ := {x ∈ D ∩ Ω′ : |f(x) − σ(x)| ≤ C₂} and g := f − σ on D′, so |g| ≤ C₂. We must show
     that N(T) := #{x ∈ ℤ² ∩ D′ : |x| ≤ T, f(x) ∈ ℤ} is o(T²).
4. **(a): windows.** Fix ε ∈ (0, 1/8), M, η and ρ ∈ ℕ. By uniform finiteness in the definable
   family of fibres D′_l := {x₂ : (l, x₂) ∈ D′}, l ∈ ℤ, there is B such that every D′_l is a
   union of at most B points and intervals, and g(l, ·) is monotone on each of at most B
   subintervals. Cut each line {x₁ = l} into the windows {(l, x₂⁰ + j) : 0 ≤ j < ρ}, x₂⁰ ∈ ρℤ.
   Call a window *bad* if (i) it meets an isolated point or an end point of one of these
   pieces, or g(l, ·) has oscillation ≥ ε on it; or (ii) one of its points has norm
   < T₂ := C₁ρ²/ε; or (iii) the direction of one of its points lies in Bad(M, η).
   * A monotone function with |g| ≤ C₂ has oscillation ≥ ε on at most 2C₂/ε + 1 disjoint
     windows. So each line has at most B(2C₂/ε + 3) windows of type (i): O(T) points in all.
   * Type (ii) windows contain O(T₂²) points.
   * Points of type (iii) windows of norm ≥ T₂ have directions within angle ρ/T₂ ≤ ε of
     Bad(M, η), which is a union of boundedly many intervals. So there are at most
     C₃(μ(M, η) + ε)T² + O(T) of them.
   * On a good window, for 0 ≤ j < ρ,
     f(l, x₂⁰ + j) = σ(l, x₂⁰) + βj + R_j + g(l, x₂⁰ + j), with β := α₂(l, x₂⁰) and
     |R_j| ≤ C₁ρ²/T₂ ≤ ε. So f(l, x₂⁰ + j) ∈ ℤ forces βj + γ ∈ [−2ε, 2ε] mod 1, with
     γ := σ(l, x₂⁰) + g(l, x₂⁰). As the direction of (l, x₂⁰) is not in Bad(M, η),
     ‖mβ‖ ≥ η for m ≤ M, and (★) bounds the number of such j by ρ(4ε + ε_ET).
   * The good windows contain at most (2T + 1)² points. So
     limsup N(T)/T² ≤ 4(4ε + ε_ET) + C₃(μ(M, η) + ε).
   * Given ε₀ > 0, choose ε < ε₀, then M with C_ET/M < ε₀, then η with μ(M, η) < ε₀, then ρ with
     C_ET(1 + log M)/(ρη) < ε₀. So limsup N(T)/T² ≤ C₄ε₀ for every ε₀ > 0, and N(T) = o(T²).
5. **(b).** Write Σ_{p₀} := p₀ + Σ, the graph of σ_{p₀}(x) := σ(x − π(p₀)) + (p₀)₃. On a compact
   set of directions, the map (K, θ, t) ↦ p₀ + Kω(θ) + t n(θ) and the map
   (x, s) ↦ (x, σ_{p₀}(x) + s) are diffeomorphisms of the regions K ≥ K₁ and |x| ≥ K₁ onto
   their images, and the normal offset t and the vertical offset s are related by
   s = t·φ(θ) + O(1/K), where φ := n₃ − α̂·(n₁, n₂) (coordinates in the basis e₁, e₂, e₃) does
   not vanish, as n ∉ T_θ = {v : v₃ = α̂(θ)·(v₁, v₂)}.
   So the set of the statement contains {(x, σ_{p₀}(x) + s) : x ∈ Ω₂, K₂ ≤ |x| ≤ T/C₅,
   s ∈ [s₁, s₂]} for a sector Ω₂ with non-empty interior and s₁ < s₂ with s₂ − s₁ < 1.
   * A point x ∈ ℤ² ∩ Ω₂ contributes a lattice point as soon as σ_{p₀}(x) ∈ [−s₂, −s₁] mod 1.
     Cut the lines into windows as in step 4, with g ≡ 0 and σ_{p₀} in place of σ (its
     x₂-derivative is α̂₂ at the direction of x − π(p₀), within O(1/|x|) of that of x). On a
     good window σ_{p₀}(l, x₂⁰ + j) = γ + βj + R_j with γ := σ_{p₀}(l, x₂⁰) and |R_j| ≤ ε, so it
     suffices that βj + γ ∈ I := [−s₂ + ε, −s₁ − ε] mod 1. By (★) this holds for at least
     ρ(s₂ − s₁ − 2ε − ε_ET) of the j < ρ.
   * The bad windows contain at most C₃(μ(M, η) + ε)T² + O(T) points, as in step 4. Choosing
     ε, M, η, ρ as there with ε₀ small against s₂ − s₁ gives at least cT² lattice points. ∎

* The hypothesis on Σ is needed. A rational plane P carries lattice planes, and the 2-dimensional
  definable set Y = P contains ≍ T² lattice points of the slab. The proof uses it only through
  the finiteness of the Z_m.
* (a) is a weak form, for slabs, of counting lattice points on definable sets: no Pila–Wilkie
  theorem is used, only that a bounded definable function of one variable has bounded
  variation, uniformly in a definable family.

**The slab setting.** Let X ⊆ ℂ⁴ and W ⊆ (ℂ^×)⁴ be free irreducible surfaces, q ∈ ℤ⁴ primitive,
j₀ ∈ ℤ, A := {p ∈ ℝ⁴ : q·p = −j₀}, Λ := A ∩ ℤ⁴ and A_ℂ := A ⊗ ℂ. A *chart region* is a
connected definable open set S ⊆ ℂ² with definable holomorphic maps s: S → W and ℓ: S → ℂ⁴, such
that s is a local biholomorphism onto open subsets of W, e^{ℓ} = s, and Im ℓ is bounded on S. Put
  𝒮_S := {(y, x) ∈ X × S : q·(y − ℓ(x)) = −2πij₀},  𝔪(y, x) := (y − ℓ(x))/2πi ∈ A_ℂ.
(y, x) ∈ 𝒮_S gives an exponential point (y, s(x)) of X × W exactly when 𝔪(y, x) ∈ ℤ⁴; then
𝔪(y, x) ∈ Λ is its *canonical sheet*.

> **Proposition ZS (density from a slab of sheets) [P].** In the slab setting, let Σ ⊆ q^⊥ be
> the cone over an arc (for a linear identification q^⊥ ≅ ℝ³), lying in no rational plane.
> Suppose there are C, c > 0 and a set 𝒫 of points (y, x) ∈ 𝒮_S with 𝔪(y, x) ∈ ℤ⁴, each isolated
> in its fibre of 𝔪, such that dist(Im y/2π, Σ) ≤ C on 𝒫 and #{(y, x) ∈ 𝒫 : |y| ≤ T} ≥ cT² for
> all large T. Then the exponential points of X × W are Zariski dense in X × W.

*Proof.* Let G ∈ ℂ[y, s^{±1}] vanish at every exponential point, and put Ψ(y, x) := G(y, s(x))
on 𝒮_S.
1. **Dimensions.** φ := q·(y − ℓ(x)) + 2πij₀ is holomorphic on the connected 4-dimensional
   manifold X_reg × S, and not constant (q·y is not constant on X, as X is free). So 𝒮_S is a
   definable analytic set of pure dimension 3. Let 𝒮° be the set of its points in X_reg × S at
   which it is a 3-dimensional manifold. 𝒮° is definable, with finitely many connected
   components U₁, …, U_N, and 𝒮_S ∖ 𝒮° is analytic of dimension ≤ 2.
2. **If Ψ ≡ 0 on some U_i, then G ∈ I(X × W).** Take N ⊆ U_i open on which ι(y, x) := (y, s(x))
   is an embedding, and let H be the Zariski closure of ι(N) in X × W. It is irreducible, as
   ι(N) is a connected manifold. Suppose dim H ≤ 3; then dim H = 3, and ι(N) contains a non-empty
   open subset of H_reg.
   * On ι(N), q·y − q·ℓ = −2πij₀, so e^{q·y} = s^q. So ψ(y, s) := (q·y, s^q) maps ι(N) into the
     graph Γ_exp := {(z, e^z)} ⊆ ℂ × ℂ^×. Hence ψ has rank ≤ 1 on ι(N), so generic rank ≤ 1
     on the irreducible H, and the Zariski closure of ψ(H) has dimension ≤ 1.
   * If ψ is not constant on ι(N), then ψ(ι(N)) contains a non-empty open subset of the curve
     Γ_exp, which would lie in an algebraic curve. It does not, as e^z is transcendental.
   * So q·y ≡ a and s^q ≡ e^a on ι(N). As X and W are free, X ∩ {q·y = a} and W ∩ {s^q = e^a}
     have dimension ≤ 1, so ι(N) has dimension ≤ 2, against dim ι(N) = 3.
   * So H = X × W. G vanishes on ι(N), hence on X × W.
3. **Otherwise the canonical sheets lie on a set of dimension ≤ 2.** Suppose Ψ ≢ 0 on every
   U_i. Then Z := (Ψ⁻¹(0) ∩ 𝒮°) ∪ (𝒮_S ∖ 𝒮°) is a definable analytic set of dimension ≤ 2, and
   it contains every (y, x) ∈ 𝒮_S with 𝔪(y, x) ∈ ℤ⁴. Put Y := 𝔪(Z) ∩ A. *Claim: dim Y ≤ 2.*
   * Stratify Z into finitely many connected definable complex manifolds Z_β on which 𝔪 has
     constant complex rank r_β ≤ dim Z_β ≤ 2. By the constant rank theorem every point of Z_β
     has a compact neighbourhood N in Z_β whose image 𝔪(N) is a compact subset of a complex
     submanifold of dimension r_β of an open subset of A_ℂ.
   * The real points of a complex submanifold of dimension r form a set of dimension ≤ r: at a
     smooth point the real tangent space V satisfies V ∩ iV ⊆ ℝ⁴ ∩ iℝ⁴ = 0, so it is totally
     real in the complex tangent space. So 𝔪(N) ∩ A is closed and nowhere dense in the
     3-dimensional A.
   * Countably many such N cover Z. If dim Y = 3, the definable set Y has interior in A, which a
     countable union of closed nowhere dense sets does not (Baire). So dim Y ≤ 2.
4. **Counting.** Every point of 𝒫 is isolated in its fibre of 𝔪, and the isolated points of the
   fibres of 𝔪 form a definable family of finite sets, of cardinality at most some N₀. Since
   |𝔪(y, x) − Im y/2π| ≤ sup|Im ℓ|/2π =: C₆ at points of 𝒫, the set M of canonical sheets of
   points of 𝒫 satisfies #{p ∈ M : |p| ≤ T} ≥ (c/N₀)(T/C₇)² and M ⊆ {p : dist(p, Σ) ≤ C + C₆}.
   * M ⊆ Y ∩ Λ. Choose p₁ ∈ Λ and a ℤ-basis of q^⊥ ∩ ℤ⁴, which identify Λ − p₁ with ℤ³ and q^⊥
     with ℝ³ by a linear map that changes distances by a bounded factor. Then Y − p₁ is
     definable of dimension ≤ 2, Σ is a cone over an arc lying in no rational plane, and
     M − p₁ lies within bounded distance of Σ. Lemma TS(a) gives #{p ∈ M : |p| ≤ T} = o(T²),
     a contradiction.

   So step 2 applies. ∎

* **Why the slab matters.** The ≍ T² canonical sheets of 𝒫 are as many as the zero set of Ψ can
  carry in a rank-3 lattice. Lemma TS(a) removes that possibility when the sheets crowd near an
  irrational cone. For a ray of sheets Lemma RR_K plays this role, and for a lattice plane
  Lemma PL.
* No (PL3) is needed: on a 3-dimensional family the only relation is e^{q·y} = s^q, and freeness
  of X and W alone makes the family Zariski dense (step 2).

## 3. Real-type components with s = 1

**Setting R.** n = 4. X ⊆ ℂ⁴ is a free irreducible complete intersection, W ⊆ (ℂ^×)⁴ a free schön
surface, X × W rotund. C′ is a component of C along which C is generically reduced, with
C′ ⊆ q^⊥ ⊗ ℂ for a primitive q ∈ ℤ⁴, and C′ is not a rational plane. O ⊆ C′_ℝ is a non-empty open
cone of smooth points of C, all of real type (T_ξC real) with s = 1 (the rational part of the
row space is ℚq) and with (E). As in the proof of Corollary RP₀ the rows can be taken as q and a
real r(ξ), with r(ξ) ⊥ Re T_ξ, r(ξ) ∉ ℝq, real-analytic in ξ. So G(ξ) := r(ξ)·(q^⊥ ∩ ℤ⁴) is dense
in ℝ (case (γ) for an omitted value), and the coincidence value is w*(ξ) = e^{−c_M(ξ)}, with
c_M a rational function of degree 0 on C′. The coincidence branch is q·p = −j₀.

The charts at ξ ∈ O that Corollaries RT, RP, RP₀ and Theorem PS use are:
* **(K1)** w* attained, at a component F of χ⁻¹(w*) ∩ W on which χ is a submersion somewhere and
  h_F is not constant: Corollary GG through Remark GG₁ (Theorem GK);
* **(K2)** w* attained, at a component F along which χ − w* vanishes to order k ≥ 2, with h_F not
  constant: Proposition LSᵢ;
* **(K3)** w* omitted: Theorem GC, then Theorem LS₂(α) at a coincidence curve D with
  r(ξ)·v_D = 0, or Theorem LS₂c at a regular corner with the sign condition;
* **(K4)** w* attained, every component of χ⁻¹(w*) ∩ W a T_{v₀}-coset with v₀ ∈ Re T_ξ, W not
  T_{v₀}-invariant: the chart of Theorem LS₂(α) at the curve D of Lemma FC (step 5 of
  Corollary RP);

each with (ν) replaced by (ν⁺) through Theorem LS₂⁺ and Proposition UD (ζ is real in case (γ)).

> **Lemma CH (the charts persist on an open set of directions and offsets) [P].** In Setting R
> suppose c_M is constant on C′, and that one of (K1)–(K4) applies at some ξ* ∈ O with its
> non-degeneracy conditions. Then there are a compact arc O′ ⊆ O of directions, a chart region
> (S, s, ℓ) and C, c > 0 such that the hypothesis of Proposition ZS holds for Σ := ℝ₊O′ with the
> points 𝒫 of these charts.

*Proof.*
1. **Normal offsets.** Re T_ξ ⊆ q^⊥, as C′ ⊆ q^⊥ ⊗ ℂ. Let n(ξ) ∈ q^⊥ be a unit vector orthogonal
   to Re T_ξ, real-analytic in ξ; then r(ξ)·n(ξ) ≠ 0, since r(ξ) vanishes on Re T_ξ but not on
   q^⊥. Fix δ₀ ∈ ℝ⁴ with q·δ₀ = −j₀. For ξ ∈ O of norm 1, K > 0 and t ∈ ℝ consider the sheet
   offset δ(ξ, t) := δ₀ + t n(ξ), so that p = Kξ + δ(ξ, t) has q·p = −j₀ and
   r(ξ)·δ = r(ξ)·δ₀ + t r(ξ)·n(ξ), an affine function of t with non-zero slope.
2. **The chart data are analytic in (ξ, t).** In each of (K1)–(K4) the normalised, row-reduced
   X-equations along Z = 2πiδ + V·L + log h(x) (V = 0 for (K1), (K2); V = v_D for (K3α), (K4);
   V = (v_ρ, v_ρ′) at a corner) have coefficients real-analytic in ξ ∈ O and polynomial in δ, so
   in t. The non-degeneracy conditions at (ξ, t) are of two kinds.
   * *Open conditions:* a Kronecker point γ₀ on F̃ or D̃ with h(γ₀) + c″(ξ) + 2πir(ξ)·δ = 0 and
     h′(γ₀) ≠ 0, at which χ is a submersion ((K1)) or κ(γ₀) ≠ 0 ((K2)–(K4)); for LS₂c the sign
     condition (r·v_ρ)(r·v_ρ′) < 0 at the corner. If γ₀ works at (ξ*, t*), the implicit function
     theorem gives γ₀(ξ, t) for (ξ, t) near (ξ*, t*), since h′(γ₀) ≠ 0.
   * *A Kronecker point exists for some t*.* The Kronecker condition at ξ* asks for γ₀ with
     h(γ₀) + c″ ∈ −2πi·closure(r(ξ*)·{p : q·p = −j₀}) = −2πi(ℝ), by density of G(ξ*). So
     h(γ₀) + c″ + 2πiτ = 0 for a real τ, and τ = r(ξ*)·δ(ξ*, t*) for one t*, by step 1.
   * *Next-order conditions:* the coefficients, as polynomials in L, of the ν_j of Theorem LS₂⁺
     and of the c_{m,j} of Proposition UD are real-analytic in (ξ, t). By Lemma NC(c), as X is
     free, every open subset of O contains a ξ at which, for every offset, some ν_j ≢ 0. So there
     is a non-empty open set N of (ξ, t), inside the set where the open conditions hold, on which
     the least j₀ with ν_{j₀} ≢ 0 is constant and the vanishing pattern of the finitely many
     c_{m,j} with j ≤ j₀ is constant: a real-analytic function that does not vanish identically on
     a connected open set vanishes only on a nowhere dense subset. In (K1) there is no
     next-order condition.
3. **Uniformity.** Fix a compact arc O′ and a compact interval [t₁, t₂], t₁ < t₂, with
   O′ × [t₁, t₂] ⊆ N. The proofs of Theorems GK, LS₂ (step 2), LS₂c (steps 1–4), LS₂⁺,
   Proposition UD and Proposition LSᵢ are Rouché arguments (with the implicit function theorem for
   the rows that are not the coincidence row). Their comparison maps, predicted points and error
   terms depend continuously on (ξ, t). Their margins are the following, each continuous in (ξ, t):
   * |h′(γ₀(ξ, t))| (the implicit function theorem for γ);
   * min|κ| on the γ-disc (κ has no zeros on D°, Lemma HD);
   * the modulus of the top non-vanishing coefficient, as a polynomial in L, of N₁′ or of the
     edge polynomial of Proposition UD, which is non-zero on N because the vanishing pattern is
     constant there;
   * the distance from a fixed Rouché circle to the roots of that edge polynomial.

   For the last one, fix at (ξ*, t*) circles that avoid all roots, and shrink N so that no root
   crosses them; the roots move continuously. Then all the margins are bounded below on the
   compact set O′ × [t₁, t₂] ⊆ N. So there is K₀ such that for every (ξ, t) ∈ O′ × [t₁, t₂] and
   every K ≥ K₀ for which p := Kξ + δ(ξ, t) ∈ ℤ⁴, the chart has a zero on the sheet p that is
   isolated in its Rouché domain. It has multiplicity one when the limit root is simple; at an
   edge of Proposition UD the edge polynomial may have multiple roots, and isolatedness is all
   that is used below. (For LS₂(α), LSᵢ and (K4) the sheet need not satisfy any further
   condition, the Kronecker point being exact; for LS₂c every sheet works; for GK the Kronecker
   condition is the exact equation of step 2.)
4. **The chart region.** At a coincidence curve or an interior curve, take S := {(u, γ) : u in a
   sector, γ in a disc of D° or F°}, ℓ := V Log u + log h(u, γ); at a corner, S := a product of
   sectors in (u₁, u₂), ℓ := v_ρ Log u₁ + v_ρ′ Log u₂ + log h; for (K1), S a ball in W about τ₀,
   ℓ := log s. Finitely many such S cover the region where the chart points lie: arg u (resp.
   arg u₁, arg u₂) stays in a bounded range, since Λ and ζ are real in case (γ) and δ is
   bounded. Keep one S that carries a fixed fraction of the points. Im ℓ is bounded on S.
   * At a chart point y = 2πip + V·L + log h(x), with the same branch of log h as in ℓ. Since
     q·V = 0, q·(y − ℓ(x)) = 2πiq·p = −2πij₀, so (y, x) ∈ 𝒮_S, and 𝔪(y, x) − p = (V·(L − Log x))/2πi
     ∈ ℤ⁴ is bounded.
   * The fibre of 𝔪 through (y, x) is {(2πip̃ + ℓ(x′), x′) : Φ(2πip̃ + ℓ(x′)) = x} with
     p̃ := 𝔪(y, x), the zero set of the chart equations on that sheet. The zero x is isolated in
     its Rouché domain (step 3), so (y, x) is isolated in its fibre. When the zero is simple, the
     derivative in x is invertible, and 𝔪 is moreover a local biholomorphism at (y, x).
   * Im y = 2πKξ + Im Z with |Im Z| ≤ C, as δ and Im L are bounded. So dist(Im y/2π, Σ) ≤ C.
5. **Counting.** By Lemma TS(b), applied in q^⊥ ≅ ℝ³ to the cone over O′, the offset p₀ := δ₀ − p₁
   (for some p₁ ∈ Λ) and [t₁, t₂], at least c₁T² sheets p ∈ Λ with |p| ≤ T have the form
   Kξ + δ(ξ, t) with ξ ∈ O′, t ∈ [t₁, t₂], K ≥ K₀. Each carries a chart point by step 3. Two sheets
   p, p′ with the same point have |p − p′| ≤ 2 sup|𝔪 − p| = O(1), so a point comes from at most
   N₁ sheets, and the |y| of these points are at most 2π|p| + O(1). So
   #{(y, x) ∈ 𝒫 : |y| ≤ T} ≥ c T² for large T.
6. **Σ.** Σ = ℝ₊O′ ⊆ C′_ℝ ⊆ q^⊥ is the cone over a real-analytic arc of the smooth real curve
   ℙ(C′_ℝ). It lies in no rational plane P: otherwise its Zariski closure C′ would lie in P_ℂ,
   and the 2-dimensional C′ would be the rational plane P_ℂ. ∎

> **Corollary ZS₁ (density at the rigid s = 1 real-type charts) [P].** In Setting R, suppose
> c_M is constant on C′ and one of (K1)–(K4) applies at some point of O. Then the exponential
> points of X × W are Zariski dense in X × W.

*Proof.* Lemma CH and Proposition ZS. ∎

> **Corollary ZG (a moving coincidence value at s = 1) [P].** In Setting R suppose c_M is not
> constant on C′, and W is not invariant under a one-dimensional subtorus. Then the exponential
> points of X × W are Zariski dense in X × W. No Gallinaro theorem is used.

*Proof.* This is Theorem Z_GK of `DENSITY_IRRATIONAL.md` §4, with step 2 made Gallinaro-free.
* *(H1)* holds for products, with 𝔅′ = P × W, P := ℙ(C′). *(H2)*: O is open in C′_ℝ and of real
  dimension 2, so its image is Zariski dense in the curve P. *(H3)*: at the points of O, ζ₀ is a
  smooth point of C, W is smooth at generic points (the transversality (a) of Theorem GK for
  products), and (E) holds. *(H4)*: s = 1, and the single function c_M is not constant, so it is
  ℚ-linearly independent modulo constants.
* *Step 2 at s = 1.* Let ξ ∈ O be such that w*(ξ) ∉ B(ξ), the exceptional set of Proposition
  BR; by Lemma AX this holds on a Zariski-dense set of ξ. Let F be a component of χ⁻¹(w*(ξ)) ∩ W.
  Off B, χ is a submersion at the generic points of F. If h_F = r(ξ)·log s|_F is not constant,
  Remark GG₁ (Lemma H of `KRONECKER.md` for H‴ in a real line) gives boundary solutions on F
  outside every finite set, hence a Zariski-dense set of them in the irreducible curve F, without
  Theorem BG. If h_F is constant, F is a coset of a one-dimensional T_v (the remark after
  Proposition LSᵢ, n = 4).
* *No coset fibres.* Suppose that for ξ in a non-empty open subset of O some component of
  χ⁻¹(w*(ξ)) is a coset of a one-dimensional subtorus. By countability one T_v serves the points
  of a subarc, and w*(ξ) takes infinitely many values there, as c_M is not constant. So W contains
  infinitely many T_v-cosets. W is not T_v-invariant, so these cosets lie in the closed proper
  subset ⋂_{t∈T_v} t·W of dimension ≤ 1, which contains only finitely many of them (step 3 of
  Corollary RP). This is a contradiction. So for ξ in a dense open subset of O every h_F is
  non-constant.
* The rest of the proof of Theorem Z_GK (steps 1, 3, 4) is unchanged: Theorem GK gives exponential
  points converging to every such boundary solution, Lemma AX makes {(ξ, w*(ξ))} Zariski dense in
  P × ℂ^×, and the limit set has dimension (n − e − 1) + s + (e − s) = 3 = n − 1. ∎

* **The real-type components are density-good.** In Setting R, a component that Corollaries RT,
  RP and Lemma FC show to be good is density-good, except when W is invariant under a
  one-dimensional subtorus (then Lemma CYL, §4): c_M moving is Corollary ZG; c_M constant is
  Corollary ZS₁, with whichever of (K1)–(K4) the existence proof used; (E) failing on an arc is
  Lemma D2 with r = 1, so W is invariant under a one-dimensional subtorus.
* **The s = 0 rows.** For a real component with a real arc that lies in no rational hyperplane
  (including an irrational plane in no rational hyperplane), the coordinates of a generic real
  point ξ₀ are ℚ-linearly independent: C′_ℝ ∩ μ^⊥ is a proper analytic subset of an arc for each
  of the countably many μ ∈ ℤ⁴ ∖ 0 (C′_ℝ is Zariski dense in C′), and Baire applies. Corollary GG
  [Gal] gives the points at such a point with (E) (Corollary RT, step 3), and Theorem ZI gives
  density: its (N) is the smoothness of C at ξ₀, W smooth at generic points, and (E), and its
  (I) is the irrationality of ξ₀.
* **What this closes in `MISSING.md` §3.** The charts of Corollary RP and Lemma FC are
  density-good (Corollaries ZG and ZS₁). So are the s = 1 log-scale points at the real corner
  charts at irrational directions, and the case (α) charts at irrational directions, *on real-type
  components with a real arc*: no condition (Seg), (ν₁), (D-free⁺) or (ρ_c) is needed there,
  since Lemma CH uses an open set of directions instead of one ray or one segment. They remain
  open at isolated real points (§6) and, for (D-free) in case (β), off real type, neither of which
  Theorem N4_Z needs.

## 4. Wall contacts and the other end points

Theorem N4 reaches non-real components through Theorems H, HR and Corollaries H₂, H₃, H′. Their
proofs end at Theorem E_m, at Lemma W₈ on an arc of ray contacts, at Theorem LS_W⁺ on such an arc,
or at Lemma CYL. Theorem Z_m covers E_m. This section treats the arcs.

**Setting W (an arc of wall contacts).** n = 4, X ⊆ ℂ⁴ a free irreducible complete intersection,
W ⊆ (ℂ^×)⁴ a free schön surface, C′ a component of C along which C is generically reduced and
which is not a real plane, and ρ₀ = ℝ₊v₀ a ray of Trop(W). An *arc of wall contacts* is a
real-analytic injective map γ: [0, 1] → C′, γ(s) = −v₀ + iη(s) with η(s) ∈ ℝ⁴, such that
* (W1) R(γ(s)) = ℝφ_s for a unit real covector φ_s, real-analytic in s, and
* (W2) either Lemma W₈ applies at γ(s) for all but countably many s, or φ_s ≡ q is rational,
  condition (ii) of Lemma W₈ holds at every γ(s), and Theorem LS_W⁺ applies at γ(s) for all but
  finitely many s.

The arcs of step 2 of Theorem H (used by Theorem HR, Proposition HQ₄(a) and Corollaries H₂, H₃)
satisfy (W1) and the first case of (W2). Those of Corollary H′, over a ray ρ₀ ⊆ H with a
neighbour off H, satisfy (W1) with φ_s the conormal of H, and (W2). Put
  Q(γ) := {μ ∈ ℚ⁴ : μ·η(s) = 0 for every s}.

> **Proposition ZW (density along an arc of wall contacts) [P].** In Setting W let γ be an arc
> of wall contacts.
> * (a) dim Q(γ) ≤ 2, and if dim Q(γ) = 2 then C′ ⊆ (ℝv₀ + P)⊗ℂ for the rational plane
>   P := Q(γ)^⊥, so C′ lies in a rational hyperplane. If C′ lies in no rational hyperplane, or in
>   an irrational real hyperplane, then dim Q(γ) ≤ 1.
> * (b) If dim Q(γ) ≤ 1, the exponential points of X × W are Zariski dense in X × W.
>
> Gallinaro's theorem is not used.

*Proof.*
1. **The arc.** The rulings ℂγ(s) are pairwise distinct. Indeed η(s) ∉ ℝv₀, since Lemma W₈ and
   Theorem LS_W need ζ₀ not to be a multiple of a real vector, and if cγ(s) = γ(s′) with
   c ∈ ℂ^×, comparing real parts gives (1 − Re c)v₀ = Im c·η(s), so c = 1. If [η(s)] were
   constant on an interval, then γ(s) ∈ span_ℂ(v₀, η(s₀)) there, and the irreducible cone C′,
   which contains these infinitely many rulings, would be the real plane span_ℂ(v₀, η(s₀)). So
   [η] is not locally constant, and η(s), η′(s) are independent except at finitely many s.
   Shrinking the arc, assume they are independent everywhere, and that the
   finitely many special rulings of C′ (singular, on another component, or non-reduced) miss it.
   Euler and differentiation along the arc give φ_s·γ(s) = 0 and φ_s·γ′(s) = 0, since
   φ_s = ℓ_sL(γ(s)) is in the row space of L(γ(s)) and γ′(s) ∈ T_{γ(s)}C′. Taking real and
   imaginary parts: φ_s·v₀ = φ_s·η(s) = φ_s·η′(s) = 0.
2. **(a).** If dim Q(γ) ≥ 3, η(s) lies on a fixed line, against step 1. If dim Q(γ) = 2, then
   η(s) ∈ P := Q(γ)^⊥ for all s, and γ(s) ∈ (ℝv₀ + P)⊗ℂ, a rational subspace of dimension ≤ 3.
   It contains infinitely many rulings of C′, hence C′. If C′ also lies in an irrational real
   hyperplane H, then either ℝv₀ + P is a rational hyperplane, different from H, and C′ lies in
   the real plane H ∩ (ℝv₀ + P) (a real plane, excluded), or ℝv₀ + P = P and C′ = P_ℂ is a real
   plane, excluded.
3. **(b), dim Q(γ) = 0: Theorem ZI.** For μ ∈ ℤ⁴ ∖ 0, s ↦ μ·η(s) is real-analytic and not
   identically 0, so it has finitely many zeros. Off a countable set of s, η(s) has ℚ-linearly
   independent coordinates, that is (I) holds at ζ₀ := γ(s), and Lemma W₈ applies there (in the
   second case of (W2), φ_s = q is rational and q·η ≡ 0, so dim Q(γ) ≥ 1: this case does not
   occur). Theorem ZI of `DENSITY_IRRATIONAL.md` §3 applies at the face chart of W₈ (τ = ρ₀,
   r = 1, Γ := Γ_{ρ₀}):
   * (N): ζ₀ is a smooth point of Z(Φ_top) (C is reduced there, off the special rulings); (b)
     holds by step 1 of Lemma W₈; (a) holds along Γ as W is schön; (E) holds at the generic point
     of Γ, as h is not constant (some a_P ≠ 0, since (i) of Lemma W₈ fails).
   * *Σ ≠ ∅ without Theorem BG.* Lemma 1 there uses Theorem BG only to find a point of Σ. Since
     φ_s is real, λ := φ_sE_τ is a real row, and H := closure(λℤ³) ⊆ ℝ. Corollary FK1 (with its
     refinement in step 4 of Lemma W₈) gives γ̃ ∈ Γ̃ with h(γ̃) + c′ ∈ −2πiH ⊆ iℝ; the set of such
     γ̃ is the level set {Re(h + c′) = 0} near it, a union of real curves, so γ̃ can be taken
     non-critical for h and in Γ°. Then b := log γ̃ + iθ, with θ ∈ ℝ³ solving
     λθ = i(h(γ̃) + c′) ∈ ℝ, satisfies λb + c′ = 0 and e^bγ̃^{−1} = e^{iθ}: (b, γ̃) ∈ Σ.

   So Theorem ZI gives density.
4. **(b), dim Q(γ) = 1: the slab.** Let Q(γ) = ℚμ with μ ∈ ℤ⁴ primitive. Then
   Σ_W := {Kη(s)/2π : K > 0, s ∈ [0, 1]} ⊆ μ^⊥ is the cone over an arc (ω := η/|η|; ω, ω′ are
   independent by step 1), and it lies in no rational plane, as dim Q(γ) = 1. Two cases.
   * *Case A: φ_s ∉ ℝμ.* This holds for all but finitely many s unless φ_s ∈ ℝμ on an interval;
     then φ_s ≡ ±μ/|μ| and Case B applies. Shrink the arc so that it holds everywhere. Let n(s)
     be a unit vector of μ^⊥ orthogonal to span(η(s), η′(s)), real-analytic in s. Then
     φ_s·n(s) ≠ 0: otherwise φ_s, which kills η(s) and η′(s) by step 1, would kill μ^⊥ and lie in
     ℝμ.
   * *Case B: φ_s ≡ μ/|μ|* (up to sign), so that C′ ⊆ μ^⊥ ⊗ ℂ: the real hyperplane case with
     H = μ^⊥ rational.
5. **The sheets that carry points.** Fix δ₀ ∈ ℝ⁴ with μ·δ₀ = −j₀, j₀ ∈ ℤ, and put
   δ(s, t) := δ₀ + t n(s) (with n(s) as in Case A; in Case B any unit normal of span(η, η′) in
   μ^⊥). For K > 0 consider the sheet p = p(K, s, t) := Kη(s)/2π + δ(s, t), so μ·p = −j₀. In the
   normalisation of Theorem FK at ζ₀ = γ(s) with ε = 1/K, the sheet enters the scalar
   γ̃-equation of Corollary FK1 (after ŵ is eliminated) only through ℓ_sL(2πi(p − Kη(s)/2π)) =
   2πiφ_s·δ(s, t): the components along v₀ are absorbed by the coordinate u, and
   φ_s·η(s) = 0. So that equation reads
   h_s(γ̃) + c′(s) + 2πiφ_s·δ(s, t) = O(1/K).
   * *Case A.* By FK1 at some s* where Lemma W₈ applies, h_s*(Γ̃) meets −2πiℝ − c′(s*) in a
     relatively open set, so there are a non-critical γ̃* and t* with
     h_{s*}(γ̃*) + c′(s*) + 2πiφ_{s*}·δ(s*, t*) = 0 (the slope φ_{s*}·n(s*) is non-zero). The
     implicit function theorem gives a solution γ̃₀(s, t) for (s, t) in a compact box
     J × [t₁, t₂] around (s*, t*), with t₁ < t₂, at which h_s is étale.
   * *Case B, first case of (W2).* λ = μE_τ/|μ| is rational, and the γ̃-equation is
     s^μ(γ̃) = e^{−c′(s)}·(1 + O(1/K)) (the rational case of FK1, every branch occurring), which
     does not involve t. Lemma W₈ applies at some s*, so e^{−c′(s*)} is attained on Γ; by
     Rouché's theorem (step 4 of Lemma W₈ if the point is critical) the zeros persist, uniformly
     for s in a box J around s* and t in any [t₁, t₂].
   * *Case B, second case of (W2).* Theorem LS_W⁺ applies at γ(s*) for some offset δ*. Its
     coefficients c_{m,j}(ŵ₁; δ) are real-analytic in (s, δ); as in step 2 of Lemma CH there is a
     box J × [t₁, t₂] on which the least j with a non-vanishing coefficient, and the vanishing
     pattern of the c_{m,j} up to it, are constant (with δ = δ(s, t)).

   The proofs of Theorem FK (steps 3–4), Lemma W₈ (step 4) and Theorem LS_W⁺ are applications of
   the implicit function theorem and of Rouché's theorem whose margins depend continuously on
   (s, t) on the compact box. As in step 3 of Lemma CH, there is K₀ such that every sheet
   p(K, s, t) ∈ ℤ⁴ with (s, t) ∈ J × [t₁, t₂] and K ≥ K₀ carries an exponential point (y, e^y)
   of X × W with y = Kγ(s) + O(1) (O(log K) at LS_W⁺, in the real direction of the corner), and
   with Im y = 2πp + O(1). The zero is isolated: it is a non-degenerate zero of the
   implicit-function step, or one of the finitely many zeros of a Rouché domain.
6. **Chart regions and the count.** Near O_{ρ₀} (or near the corner point of LS_W⁺), W is a
   graph over (u, γ̃) (over (u₀, u₁) at a corner), and s = u^{v₀}G(u, γ̃)^{E_τ}
   (s = u₀^{v₀}u₁^{v₁}G^{e} at a corner). Take S := {(u, γ̃) : 0 < |u| < r₀, arg u ∈ I, γ̃ ∈ D}
   for an open interval I of length < 2π and a small disc D ⊆ Γ° around a point of
   γ̃₀(J × [t₁, t₂]), and ℓ := v₀ Log u + E_τ log G, with branches on S; at a corner, products
   of sectors. Im ℓ is bounded, and finitely many such S cover the points of step 5 (shrink the
   box first, so that γ̃ stays in one disc). Keep an S that carries a fixed fraction of them.
   * At a point (y, x) of step 5 in S, 𝔪(y, x) = (y − ℓ(x))/2πi ∈ ℤ⁴, and 2π(𝔪 − p) =
     Im(y − 2πip) − Im ℓ = O(1). So 𝔪 lies within O(1) of Σ_W, μ·𝔪 takes boundedly many values,
     and a point comes from at most N₁ sheets p, as in step 5 of Lemma CH.
   * By Lemma TS(b), in the affine lattice {p ∈ ℤ⁴ : μ·p = −j₀} ≅ ℤ³ with Σ_W, p₀ := δ₀ and the
     box J × [t₁, t₂], at least c₁T² sheets p(K, s, t) with |p| ≤ T occur. So at least c₂T²
     points with |y| ≤ T, all in one S. By the pigeonhole principle one value −j₁ of μ·𝔪 carries
     at least c₃T² of them; they lie in 𝒮_S for q := μ and j₁.
7. **Conclusion.** The hypotheses of Proposition ZS hold with q := μ, j₀ := j₁, Σ := Σ_W ⊆ μ^⊥
   (a cone over an arc in no rational plane) and these points: they lie in 𝒮_S, have 𝔪 ∈ ℤ⁴, are
   isolated in their 𝔪-fibres (the fibre of 𝔪 over p is the zero set of x ↦ Φ(2πip + ℓ(x)) − x̄
   in S, where X = {Φ = x̄}, and the zeros of step 5 are isolated), and satisfy
   dist(Im y/2π, Σ_W) ≤ C. So the exponential points are Zariski dense. ∎

* **What is left on an arc: dim Q(γ) = 2.** Then the canonical sheets of the points of the arc lie
  in finitely many lattice planes parallel to the rational plane P, and a 2-dimensional zero set
  can contain them. That is the situation of Lemma PL, whose (PL3) is not known here. By (a) it
  needs C′ in a rational hyperplane ℝv₀ + P, and in the real hyperplane case of Corollary H′ it
  needs H rational.
* **It occurs.** Let H = {y₄ = 0} and C′ = {y₄ = 0, y₁² + y₂² + y₃² = 0}, which is real (defined
  over ℝ), without real points, and not dividing. For every rational v₀ ∈ H the contacts over
  −v₀ are the ζ = −v₀ + iη with η ∈ H, |η| = |v₀| and v₀·η = 0 (real and imaginary parts of
  (−v₀ + iη)·(−v₀ + iη) = 0): a circle in the rational plane v₀^⊥ ∩ H. More generally this holds
  for C′ = {q·y = 0, B(y, y) = 0} with B a rational quadratic form definite on q^⊥. For a
  non-quadratic cone in q^⊥ ⊗ ℂ the arcs are not planar in general (`num/zw_check.py`, §7).
* **Proposition ZW needs neither (S) nor any condition at the real points.** In Case A it uses
  the irrational real row φ_s only through the open set of normal offsets that FK1 provides.

## 5. The density form of Theorem N4

Call a component C′ of C, along which C is generically reduced, *of real type* if its real points
are Zariski dense in it, and *planar-walled* if
* C′ is not of real type and lies in a rational hyperplane q^⊥ ⊗ ℂ;
* no maximal cone of Trop(W) crosses q^⊥ at a direction that is not exceptional for C′
  (Lemma RH); and
* for every ray ℝ₊v₀ ⊆ q^⊥ of Trop(W) with a neighbour off q^⊥ and v₀ not exceptional for C′,
  every arc of non-real contacts of C′ over −v₀ has its imaginary parts in a rational plane
  (dim Q(γ) = 2 in the notation of §4).

> **Theorem N4_Z (density for the test case n = 4) [P, Gal].** Let X ⊆ ℂ⁴ be an irreducible
> surface that is a complete intersection, and W ⊆ (ℂ^×)⁴ a schön surface, with X × W free and
> rotund. Suppose that the cone C of X at infinity is generically reduced. Then the exponential
> points of X × W are Zariski dense in X × W, except possibly in the following two cases.
> * (Z1) W is invariant under a one-dimensional subtorus, and no good ray of the reduced product
>   X′ × W′ of Lemma CYL satisfies the hypotheses of Proposition Z_CYL or Proposition Z_CYL′.
> * (Z2) W is invariant under no one-dimensional subtorus, and every component of C is either a
>   rational real plane at which (E) fails, or planar-walled; at least one is planar-walled.
>
> Gallinaro's Theorem 8.8 enters only at real-type components in no rational hyperplane (through
> Corollary GG with s = 0), as in Theorem N4.

*Proof.* If W is invariant under a one-dimensional subtorus and (Z1) fails, Proposition Z_CYL or
Z_CYL′ (`PRODUCTS_SURFACE.md` §1) gives density. So assume W is invariant under no
one-dimensional subtorus. Then Lemma D2 with r = 1 does not occur, and Lemma CYL is never
needed. By Lemma G4 not every component is a rational real plane at which (E) fails. Let C′ be a
component which is neither such a plane nor planar-walled. We show density, by the type of C′.
1. **C′ of real type, in no rational hyperplane.** C′ is not a rational plane. Let O ⊆ C′_ℝ be
   the open set of real points that are smooth on C. If (E) failed on a non-empty open subset of
   O, Lemma D2 would give r = 1 (excluded) or r = 2 (then C′ is a rational plane). So (E) holds
   on a dense open subset of O. For μ ∈ ℤ⁴ ∖ 0, the real-analytic set O ∩ μ^⊥ is nowhere dense
   in O, since C′_ℝ is Zariski dense in C′ and C′ ⊄ μ^⊥ ⊗ ℂ. By Baire there is ξ₀ ∈ O with (E)
   and ℚ-linearly independent coordinates. Then the rational part of the row space at ξ₀ is 0
   (s = 0; a rational covector μ killing T_{ξ₀}C′ would kill ξ₀), Corollary GG [Gal] gives the
   chart (Corollary RT, step 3), and Theorem ZI gives density: (N) holds (C smooth at ξ₀, W
   smooth at its generic points, (E)), and (I) is the independence of the coordinates of ξ₀.
2. **C′ of real type, in a rational hyperplane q^⊥ ⊗ ℂ, not a rational plane.** Let O be as in
   step 1. As there, (E) holds on a dense open subset of O. The rational part of the row space
   at ξ ∈ O contains q. If it had dimension 2 on a non-empty open subset of O, then by
   countability one rational plane would contain Re T_ξ for ξ in an open set, hence C′ would be
   that rational plane. So off a nowhere dense set it is ℚq: s = 1. At such ξ, T_ξC is real, so
   ξ is of real type. Choose a non-empty open cone O₁ ⊆ O of such points with (E): Setting R of
   §3 holds.
   * If c_M is not constant on C′, Corollary ZG gives density.
   * If c_M is constant, take ξ* ∈ O₁ with Re T_{ξ*} in only one rational hyperplane (true off
     a nowhere dense set, as above), and off the lines of C′_ℝ that lie on a ray of Trop(W) or in
     the span of a maximal cone. These are finitely many, since C′ is not a rational plane, and
     they contain the exceptional directions of Lemma NC(b) (ξ ∈ ℝv_D, or ξ in the span of a
     corner). Corollary RP₀ applies at ξ*, and since W is invariant under no one-dimensional
     subtorus, it gives one of the charts (K1)–(K4) of §3 with (ν⁺). Corollary ZS₁ gives
     density.
3. **C′ a rational plane.** Then (E) holds, as C′ is not a plane at which (E) fails. Corollary ZP
   gives density.
4. **C′ not of real type, in no real hyperplane.** ℙ(C′) has finitely many real points, so C′ is
   not dividing (its real locus does not disconnect the normalisation).
   * If C′ is real (conjugation-invariant), Corollary H₃ gives exponential points, by Theorem E_m
     at an isolated contact in the relative interior of a maximal cone (step 1 of Theorem H) or by
     Lemma W₈ on an infinite set A_p of ray contacts (step 2 of Theorem H).
   * If C′ is not real, Theorem H (no real point; (S) holds trivially) or Theorem HR (a real
     point) gives them, by the same two charts or by Lemma CYL, which is excluded.
   * At an E_m contact Theorem Z_m gives density: its (a)–(c) are the hypotheses of Theorem E_m
     (σ has regular ends, W being schön), (d) is the generic reducedness of C, and (e) is the
     freeness of X.
   * An infinite A_p contains an arc of wall contacts in the sense of §4 (step 2 of Theorem H:
     R(γ(s)) = ℝφ_s off finitely many s, and Lemma W₈ applies at all but countably many s). C′
     lies in no real hyperplane, so dim Q(γ) ≤ 1 by Proposition ZW(a), and Proposition ZW(b)
     gives density.
5. **C′ not of real type, in an irrational real hyperplane H ⊗ ℂ.** C′ lies in no other real
   hyperplane, since otherwise it would be a real plane. W is invariant under no one-dimensional
   subtorus, so some relevant direction of Corollary H′ is not exceptional for C′ (the remark
   after Corollary H′: for C′ not of real type, all relevant directions exceptional means C′ is
   a non-real plane through a real v₀ with all of them on ℝv₀, and then W is T_{v₀}-invariant
   by Lemma RL). Corollary H′ gives exponential points by Theorem E_m at a crossing cone (density
   by Theorem Z_m, as in step 4), or by Lemma W₈ on an arc over a ray of H with a neighbour off H
   (an arc of wall contacts: (ii) of Lemma W₈ needs H rational). By Proposition ZW(a),
   dim Q(γ) ≤ 1, and Proposition ZW(b) gives density.
6. **C′ not of real type, in a rational hyperplane q^⊥ ⊗ ℂ.** As in step 5, Corollary H′ applies.
   C′ is not planar-walled. So either a maximal cone crosses q^⊥ at a direction that is not
   exceptional for C′, and Theorem E_m applies there (first and third bullets of the proof of
   Corollary H′), with density by Theorem Z_m; or some ray ℝ₊v₀ ⊆ q^⊥ with a neighbour off q^⊥
   and v₀ not exceptional carries an arc γ of contacts over −v₀ with dim Q(γ) ≤ 1. By Lemma RH
   and the second bullet of the proof of Corollary H′, R = ℝq along this arc off finitely many
   points, and Lemma W₈ or, for free X, Theorem LS_W⁺ applies along it: it is an arc of wall
   contacts. Proposition ZW(b) gives density. ∎

* **What the residue is.** (Z1) is item 7 of `ASSEMBLY_E2.md` §3 for r = 1: ramified end-type
  rays with Re γ₀ ≠ 0 and the other cases that Propositions Z_CYL and Z_CYL′ leave. (Z2) needs a
  component that is not of real type, lies in a rational hyperplane, is crossed transversally
  by no cone of Trop(W) at a non-exceptional direction, and satisfies a rational relation of
  rank 2 on every wall arc; the example after Proposition ZW (a definite rational quadric cone
  in q^⊥ ⊗ ℂ) has the last property. Both are non-generic: (Z2) asks for countably many closed
  conditions on C′, given Trop(W).
* **What is not used.** Neither Proposition D2₀⁺ nor Theorem RO₂ (items 2 and 5): Theorem N4 does
  not end at them, and neither does Theorem N4_Z. Nor the charts at isolated real points
  (Corollaries GG₀, RP₀ at isolated points, the case (β) of Theorem LS₂): at a component that is
  not of real type, Theorems H, HR and Corollary H′ take over (§6).
* **Without Gallinaro.** Step 1 is the only use. Without it the proof gives density unless every
  component is a rational plane at which (E) fails, planar-walled, or of real type in no
  rational hyperplane (or (Z1) holds); Theorem N4 has the same dependence, through Corollary
  RT.

## 6. The charts Theorem N4_Z does not need, and what is left

**Status of the charts listed in `MISSING.md` §3 for n = 4.**
* *Corollary RP and Lemma FC.* Density-good: Corollary ZG (moving coincidence value) and
  Corollary ZS₁ with (K1)–(K4) (rigid value). Corollary RP's step 4 (omitted value, Theorem GC,
  then LS₂(α) or LS₂c) and step 5 (attained value: GG₁, LSᵢ, or Lemma FC and LS₂(α)) are the
  charts (K3), (K1), (K2), (K4).
* *Corollary RP₂, coset case with E_κ ⊆ B, and its LS₂(α) chart.* Density-good: Proposition CS
  and Corollary ZP (§1), for every rational plane with (E), with neither (CI) nor schön W.
* *s = 1 log-scale points at real corner charts at irrational directions; (Seg), (ν₁).* On a
  component of real type with s = 1 these are the charts (K3) of Lemma CH, and Corollary ZS₁
  gives density with no condition on one ray or one segment: Lemma CH moves the direction in an
  open set, and Lemma TS replaces the ray and segment counts of Propositions Z_LS₂, Z_LS₂c and
  Z_LS₂ι.
* *Corollary RP₀ at a point of a real-type component.* Points near ξ₀ are points of an open set
  O of Setting R, so the same holds.
* *Corollary RP₀ at an isolated real point ξ₀ of a component that is not of real type; case (β)
  and (D-free).* Not density-good in general, and not needed: at such a component Theorem N4_Z
  uses Theorems H, HR and Corollary H′ (steps 4–6 of its proof), which end at E_m and at wall
  arcs. What is known there is unchanged: Proposition Z_LS₂ (rational ξ₀, (ρ) on one ray),
  Proposition Z_LS₂c (spiralling corner rays), Proposition Z_LS₂β (rational ξ₀, case (β),
  (D-free)), Proposition Z_LS₂ι (irrational ξ₀, segments, (Seg) and (ν₁)), and Theorem ZR for
  GG₁ points. The obstruction is real: at an isolated ξ₀ the chart sheets lie within O(1) of
  one ray, O(T) of them with |y| ≤ T, so only the one-dimensional tools apply (Lemmas RR_K, UF,
  RK), and the aligned resonances of Theorem ZR (`MISSING.md` §3, first bullet) remain.
* *Theorem E_m.* Density by Theorem Z_m (X free, C generically reduced).
* *Lemma W₈ and Theorem LS_W⁺.* Proposition ZW: density along every arc of wall contacts with
  dim Q(γ) ≤ 1; open when the imaginary parts of the arc lie in a rational plane.
* *Corollary KD₃.* Is itself a density statement; Corollary ZP completes it.
* *Proposition D2₀⁺ and Theorem RO₂.* Not used by Theorem N4 or N4_Z. Proposition Z_RO₂ gives
  density at RO₂ points for rational ξ₀ under (RO-D) and (RO-w); D2₀⁺ has no density statement.
* *Lemma CYL.* Propositions Z_CYL and Z_CYL′, with the residue (Z1).

**Gaps found.**
1. *Planar wall arcs* (Z2). On an arc of wall contacts with dim Q(γ) = 2, the canonical sheets
   lie in finitely many lattice planes, and a polynomial can vanish on them: this is the (PL3)
   question of Lemma PL. It needs C′ in a rational hyperplane, and it occurs for every ray when
   C′ is a quadric cone {q·y = 0, B(y, y) = 0} with B rational and definite on q^⊥ (§4), and for
   special rays of other cones (`num/zw_check.py`). A different chart at such a component (an E_m
   contact, or a chart at a ray of Trop(W) inside q^⊥) would avoid it; none is known.
2. *Lemma TS and Proposition ZS are written for n = 4:* 2-dimensional cones in a lattice of rank
   3. For n ≥ 5 the slabs are around cones of dimension n − 2 in rank n − 1. The proof (cell
   decomposition, then equidistribution along lines in one lattice direction) should extend,
   but that is not written.

## 7. Numerical checks

All scripts are in `num/`; each `NAME_check.out` was produced by running
`python3 NAME_check.py` (Python 3, mpmath, numpy, sympy). They are evidence [N], not proofs.
* **`num/cs_check.py`** (Proposition CS, Corollary ZP). The example of `num/rp2_check.py`, case (ii)
  of Corollary RP₂: X = {(y₃ − c₀)ℓ₁ = 1, y₄ℓ₂ + μ = 0},
  W = {w₃ = e^{c₀} + (w₄ − a)w₁, w₂ = 1 + w₁ + w₄}, m = (1, 0), E_κ = {w₃ = e^{c₀}} ⊆ B, d = 1,
  j′ = 1. On the 64 sheets k ∈ [60, 67] × [42, 49] the fixed-point map Φ of step 5 has a fixed
  point, the same from six random starts in P_k (spread 7·10⁻⁴²), giving an exponential point
  (X-residual 2·10⁻⁴⁸, distance of e^y from W 3·10⁻⁴²). The point lies in Q_k:
  |a* − a_k|/|a_k| ≤ 0.12·log|k|/|k| and |b* − b_k| ≤ 0.031 < ρ₀/4; the Lipschitz constant of Φ
  at t* is ≤ 0.10·log|k|/|k| (in the scaled norm of Q_k), and |u − 2πik| ≤ 1.6 log|k|. The 64
  points are distinct. Rank test for Corollary ZP: on 80 exponential points from sheets with
  20 ≤ k₁ ≤ 400, k₂/k₁ ∈ [0.4, 1.3], the 45 monomials of degree ≤ 2 in (y, w) have numerical rank
  33, as on 80 random points of X × W (45 − 33 = 12 = dim I(X × W)_{≤2}). A narrow box of sheets
  would not do for this test: smooth functions sampled on a small grid have geometrically
  decaying singular values.
* **`num/ts_check.py`** (Lemma TS). In lattice coordinates, for the irrational plane
  σ = √2x₁ + √3x₂, the curved cone σ = (x₁² + 3x₂²)^{1/2} and the rational plane
  σ = (x₁ + 2x₂)/3, over the sector 1/3 ≤ x₂/x₁ ≤ 1:
  (b) the fraction of lattice points with slab offset in [s₁, s₂] tends to s₂ − s₁ (0.1000 and
  0.0200 for the plane, 0.0990 and 0.0190 for the curved cone at T = 4000);
  (a) the fraction with ‖σ(x) + c‖ < η is 2η uniformly in c for the irrational plane, tends to 2η
  for the curved cone (relative deviation 0.40, 0.27, 0.18 at T = 1000, 2000, 4000 for η = 0.01:
  slowly, because of the directions where the slope is a rational with small denominator), and
  is 1/3 for the rational plane whatever η < 1/6;
  (w) on windows of length 2000 at norm ~10¹⁰ whose slope is not within 0.005 of (1/m)ℤ, m ≤ 20,
  the hit fraction is within 0.0015 of 2η for 90% of windows (step 2's estimate (★)).
* **`num/zw_check.py`** (Proposition ZW). In H = {y₄ = 0}: for the quadric cone y₁² + y₂² + y₃² = 0
  the contacts over −v₀ satisfy v₀·η = 0 exactly (sympy), and sampled arcs over three rational v₀
  are planar with normal v₀: dim Q(γ) = 2. For the quartic y₁⁴ + y₂⁴ + y₃⁴ + y₁²y₂² = 0 the arcs
  over v₀ = (1, 2, 0) and (2, −1, 3) are not planar (third singular value 9·10⁻⁴ and 8·10⁻³ at
  40 digits): dim Q(γ) = 1 and Proposition ZW(b) applies. Over (1, 1, 0) the arc found lies in
  the rational plane η₁ + η₂ = 0, where z₂ = z̄₁ and f(−v₀ + iη) is real.
