# Proposition D made rigorous: the End–Rouché theorem

**Status, stated plainly.** This note gives a complete proof, at the level of a paper, of an
existence theorem for exponential points on varieties V = X × W, with W a curve. It is a
corrected and strengthened form of **Proposition D** from `disproof_side/ATTEMPTS.md` (Round 5).
That version was only a sketch, and its "solution count is locally constant" step is not
meaningful as stated, because the count is often infinite (§4).

* It uses only standard facts: Puiseux expansions at a place of a curve, and Rouché's theorem in
  one variable.
* It is **not** machine-checked: Mathlib has no Rouché theorem.
* The numerical check is `combined/num/end_rouche_check.py` (§5).
* Literature: I found this case neither in the proved cases of EAC listed by Aslanyan–Gallinaro
  (arXiv:2409.12860, §3, as summarised in `disproof_side/REPORT.md` §2) nor in Mantova–Masser
  (arXiv:2303.05592, Thms 1.1–1.2, which treat dim π₁(V) = 1 and n = 2). The method is
  elementary, so it may be folklore. An expert should be asked.

---

## 1. Statement

Notation:
* y = (y₁, …, yₙ) are the additive coordinates and s = (s₁, …, sₙ) the multiplicative ones.
* An *exponential point* of V ⊆ ℂⁿ × (ℂ^×)ⁿ is a point (y, e^y) ∈ V.
* For a polynomial Φ ∈ ℂ[y] of degree d ≥ 1, Φ_d is its top-degree homogeneous part.
* W ⊆ (ℂ^×)ⁿ is an irreducible algebraic curve. A *puncture* of W is a place P of its smooth
  projective model that lies over no point of W. Its *valuation vector* is
  v = (ord_P s₁, …, ord_P sₙ) ∈ ℤⁿ.

Since W is a closed affine curve in the torus, it has at least one puncture, and every valuation
vector is nonzero: at a puncture some coordinate tends to 0 or ∞.

> **Theorem E (End–Rouché).** Let v be the valuation vector of a puncture of W. Suppose
>
> (⋆) Φ_d has a zero ζ ∈ ℂⁿ whose real part is a negative real multiple of v,
>     Re ζ = −c·v with c > 0, and ω ↦ Φ_d(ζ + ωv) is not identically zero.
>
> Then for **every** x ∈ ℂ the variety V_x = {Φ = x} × W has **infinitely many** exponential
> points.
>
> In fact for all large K ∈ ℕ there is a solution on the lattice sheet K·θ, of size about K, at
> the position predicted in §2.

> **Corollary D′ (Proposition D, rigorous and strengthened).** Let n ≥ 2. Suppose Φ_d(iξ) ≠ 0
> for every ξ ∈ ℝⁿ ∖ {0}. Then for every irreducible curve W ⊆ (ℂ^×)ⁿ and every x ∈ ℂ, the
> variety {Φ = x} × W has infinitely many exponential points.

Compared with Proposition D as sketched in `ATTEMPTS.md`:
* no freeness assumption on W is needed;
* the conclusion is infinitely many solutions for every x, not just one;
* the proof does not go through "no escape" at all.

For n ≥ 3 and Φ nonlinear, V = X × W lies in the region that `disproof_side/REPORT.md` §2 lists
as open: 2 ≤ dim π₁(V) = n − 1 ≤ n − 1, and V is not of the form L × W.

## 2. Proof of Theorem E

**Step 1: the end of exp⁻¹(W).** Let σ be a local parameter at the puncture P. Each sᵢ is a
rational function on the model, so near P

  sᵢ = aᵢ σ^{vᵢ} (1 + hᵢ(σ)),   aᵢ ≠ 0,  hᵢ holomorphic,  hᵢ(0) = 0,

for 0 < |σ| < ρ. Shrink ρ so that |hᵢ| < 1/2 there. Fix logarithms αᵢ = Log aᵢ and put
Lᵢ(σ) = Log(1 + hᵢ(σ)), which is holomorphic for |σ| < ρ. For w ∈ ℂ with Re w < log ρ, and for
k ∈ ℤⁿ, define

  y(w, k) := v·w + α + L(e^w) + 2πi·k.

Then e^{yᵢ(w,k)} = aᵢ e^{vᵢ w}(1 + hᵢ(e^w)) = sᵢ(σ) with σ = e^w, a point of W. So **every
y(w, k) is the additive part of an exponential point of W**, and the only equation left to solve
is Φ(y(w, k)) = x.

**Step 2: rescaling.** Let θ ∈ ℤⁿ, and let K ∈ ℕ be large. Put k = Kθ and w = Kω. Then

  y = K·(vω + 2πiθ) + c,   c := α + L(e^{Kω}),

with |c| ≤ M := |α| + log 2 + 1 whenever Re(Kω) < log ρ. Expand Φ = Σ_{e≤d} Φ_e by degree. On a
compact set Ω of ω and for |x| ≤ X,

  K^{−d}(Φ(y) − x) = p_θ(ω) + R_K(ω),   p_θ(ω) := Φ_d(vω + 2πiθ),   sup_Ω |R_K| ≤ C/K,

where C depends on Φ, Ω, M and X. Indeed every other term of Φ(Kz + c) has total degree < d in
K, with coefficients polynomial in z and c, and x/K^d ≤ X/K^d.

**Step 3: Rouché.** Suppose p_θ ≢ 0 has a zero ω₀ with Re ω₀ < 0.
* Take a closed disc D̄ = D̄(ω₀, r) with Re ω ≤ −η < 0 on D̄, such that p_θ has no zero on ∂D.
  This is possible because zeros of a nonzero polynomial are isolated. Put m := min_{∂D}|p_θ| > 0.
* For K > max(−log ρ/η, C/m):
  * Re(Kω) ≤ −Kη < log ρ on D̄, so Step 1 applies on all of D̄;
  * |R_K| < m on ∂D.
* The function F_K(ω) := K^{−d}(Φ(y(Kω, Kθ)) − x) = p_θ + R_K is holomorphic on a neighbourhood
  of D̄. By Rouché it has as many zeros in D as p_θ, so at least one, ω_K.
* Then y_K := y(Kω_K, Kθ) satisfies Φ(y_K) = x and e^{y_K} ∈ W.
* Also |y_K| ≥ K·min_{D̄}|vω + 2πiθ| − M → ∞. The minimum is positive because v and θ are real
  and Re ω ≠ 0 on D̄. So the y_K are pairwise distinct for large K, giving infinitely many
  solutions.

**Step 4: from (⋆) to an integral θ with a zero in the left half-plane.**
* Write ζ = −c v + iη₀ with η₀ ∈ ℝⁿ. Put q(ω) := Φ_d(vω + iη₀) = Φ_d(ζ + (ω + c)v).
* By (⋆), q ≢ 0, and q(−c) = 0 with −c < 0.
* For θ ∈ ℝⁿ near η₀/2π, the polynomial ω ↦ Φ_d(vω + 2πiθ) has coefficients near those of q. Its
  degree is bounded and its leading coefficient eventually nonzero, so by continuity of roots
  (Hurwitz for polynomials) it has a zero near −c. Choose such a θ ∈ ℚⁿ, θ = θ′/D with θ′ ∈ ℤⁿ.
* Homogeneity gives Φ_d(vω + 2πiθ′/D) = D^{−d} p_{θ′}(Dω). So p_{θ′} has a zero D·ω′ with
  negative real part.
* Step 3 applies with θ′. ∎

## 3. Proof of Corollary D′

Let v ∈ ℤⁿ ∖ {0} be the valuation vector of any puncture, and pick θ ∈ ℤⁿ not in ℝv. This is
possible since n ≥ 2.
* **Degree.** The ω^d-coefficient of p_θ(ω) = Φ_d(vω + 2πiθ) is Φ_d(v) = i^{−d}Φ_d(iv) ≠ 0. So
  p_θ has exactly d ≥ 1 zeros, counted with multiplicity.
* **No imaginary zeros.** If p_θ(iτ) = 0 with τ ∈ ℝ, then Φ_d vanishes at i(τv + 2πθ). Here
  τv + 2πθ ∈ ℝⁿ ∖ {0}, because θ ∉ ℝv. That contradicts the hypothesis.
* **Symmetry.** p_{−θ}(ω) = Φ_d(vω − 2πiθ) = (−1)^d p_θ(−ω). So the zeros of p_{−θ} are the
  negatives of those of p_θ.

Hence p_θ or p_{−θ} has a zero with negative real part. Step 3 applies directly, with no need
for Step 4. ∎

The hypothesis Φ_d(iξ) ≠ 0 holds, for example, for every form with real coefficients that is
definite on ℝⁿ: y₁² + y₂² + y₃², y₁⁴ + y₂⁴ + y₃⁴ + y₁²y₂², and so on.

## 4. Remarks: scope, and what the sketch in `ATTEMPTS.md` got wrong

1. **The solution count is often infinite, so it cannot be "locally constant and positive".**
   Example: n = 2, Φ = y₁² + y₂², W = {s₁ + s₂ = 1}.
   * At the puncture s₁ → 0 we have v = (1, 0), y₁ = w and y₂ = 2πik₂ − e^w + O(e^{2w}).
   * So Φ = w² − 4π²k₂² + O(|k₂|e^{Re w}).
   * For every x and every k₂ there is a solution with w ≈ −2π|k₂| + O(1/|k₂|).
   * So there are infinitely many solutions for every x, sitting ever deeper in the end, and Φ is
     **not** proper on exp⁻¹(W).

   Theorem E explains this, and its proof avoids any appeal to properness or no escape.
2. **Generic forms satisfy (⋆).** For n ≥ 2 and a form Φ_d in a dense open set of forms of
   degree d (in the Euclidean topology), (⋆) holds for every v.
   * The real set {ζ ∈ Z(Φ_d) : Re ζ ∈ ℝv} has real dimension at least n − 1, and the part with
     Re ζ = 0 has dimension at most n − 2 generically.
   * Z(Φ_d) is invariant under ζ ↦ −ζ, so both signs of c occur.

   For d = 1 and Φ_d with non-real ratio of coefficients, this recovers exponential points on
   L × W (Gallinaro's theorem), a sanity check. This remark is a dimension count, not a full
   proof.
3. **Where (⋆) fails, second-order terms decide.** For Φ = y₁y₂y₃ (`ATTEMPTS.md`, Construction 3),
   every p_θ has only imaginary zeros or vanishes identically, so Theorem E says nothing. The
   numerics there still found solutions, coming from the next-order terms of the expansion.
   A Newton-polygon version of Step 2, scaling the end coordinate and the sheet index
   differently, is the natural next step.
   * *Done for multiple real factors:* `CHART_COMPLETENESS.md` §2.5, Theorem E⁺. The end
     coordinate scales like |p|^θ with θ = (m − 1 − k)/(m − k). For y₁y₂y₃ the factors are
     simple, so Theorem K and LS apply there instead (`CHART_COMPLETENESS.md` §2.4).
4. **Higher-dimensional W (conjectural).** Suppose dim W = m and X = {Φ₁ = x₁, …, Φ_m = x_m}.
   * At a regular end along a unimodular cone ⟨v₁, …, v_m⟩ of a tropical compactification of W,
     the same parametrisation y = Σ vⱼwⱼ + α + L(e^{w}) + 2πik works.
   * The multivariable Rouché theorem (local index of an isolated zero) then gives: if the
     top-form system Φ_{j,top}(Σ vⱼωⱼ + 2πiθ) = 0 has an isolated zero with all Re ωⱼ < 0, then
     every fibre has infinitely many exponential points.
   * This would cover `ATTEMPTS.md` Construction 8, which was numerical only. I have not written
     out the regularity of the end.
5. **What this gives for quasiminimality.** By Bays–Kirby, quasiminimality follows from EAC for
   (almost) all free rotund V. Theorem E settles one product class inside the open region, with
   full uniformity in x. It does **not** touch general V; the general V remains the open core on
   the EAC side.

## 5. Numerical confirmation (`combined/num/end_rouche_check.py`)

Setup:
* Φ = y₁² + y₂² + y₃², and W the line a + σb ⊂ (ℂ^×)³ (generic a, b).
* The puncture σ → ∞ has v = (−1, −1, −1). Take θ = (1, 0, 0).
* Then p_θ(ω) = 3ω² − 4πiω − 4π², with zero ω₀ = (2π/3)(i − √2), Re ω₀ < 0.

The script starts Newton at the predicted point K·ω₀ on sheet k = K·θ, then checks Φ(y) = x and
that e^y lies on W.
* For x ∈ {0, 1, 25 + 40i, −100i, 10⁴} and K ∈ {2, 5, 20, 100, 1000}, it always finds a solution.
* Residuals are ≤ 10⁻³³ (40-digit arithmetic).
* w/K → ω₀ at rate |w/K − ω₀| ≈ 1.36/K, as Step 2 predicts.
* For |x| = 10⁴ the approach starts later (K ≳ 20), as the bound C/K with C depending on |x|
  predicts.
