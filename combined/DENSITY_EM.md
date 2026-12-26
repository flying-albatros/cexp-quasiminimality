# Zariski density at higher-dimensional ends (Theorem Z_m)

This note proves that the exponential points produced by Theorem E_m (`END_ROUCHE_GENERAL.md`
§3(c)) are Zariski dense, for every dimension m of W, when X is free. It closes `ROADMAP.md`
§7.1, A8, for products.

**Status.**
* **Theorem Z_m [P], new.** It extends Theorem Z_E of `KRONECKER.md` §5.1 from curves (m = 1)
  to all m. It replaces Proposition Z of `END_ROUCHE_GENERAL.md` §4 for products. That
  proposition's proof fails for m ≥ 1 (`REVIEW.md` #A7).
* **Corollary G_Z [P], new.** Theorem G of `GOOD_FANS.md` with Zariski density. For W schön
  and a generically reduced cone at infinity without real points, X × W has Zariski-dense
  exponential points for almost every linear position of X.
* **Numerics:** `num/density_check.py`, output in `num/density_check.out`; see §8.
* *Update (§5, Lemma 5′ and Proposition Z_m′).* The face case also works when the end is reached
  at a rate e^{−cℓ^θ} with θ < 1 and the phases carry intermediate terms such as t^{1/2}. This
  removes the no-tie conditions of the E⁺₂ and E⁺⁺₂ densities in `PRODUCTS_SURFACE.md`, for free
  X.
* *Update (`DENSITY_IRRATIONAL.md`, Theorem ZI).* When Im ζ₀ has ℚ-linearly independent
  coordinates, the same conclusion follows from a shorter argument. That argument needs neither
  freeness of X nor the frequency-separation and Lindemann–Weierstrass steps, and it extends to
  face contacts (Theorem FK) and to real directions (Theorem GK). Theorem Z_m remains the result
  for resonant ζ₀.
* Written once and checked once, by the same author. It needs an independent check.

**What it means for the route.** Theorem Z_m needs only Theorem E_m's hypotheses plus:
* X irreducible and free. In Bays–Kirby's setting both are given, since V is free and
  irreducible.
* The cone at infinity generically reduced. This is a Zariski-open condition.

So at a K-generic parameter, density holds wherever existence via E_m holds. Apart from
non-reduced top forms, the only remaining obstacle for products is the existence question
itself: degenerate contact and real loci (ROADMAP §4.5 and §6).

---

## 1. Statement

**Setting** (as in `END_ROUCHE_GENERAL.md` §1 and §3(c)).
* n ≥ 2 and 1 ≤ m ≤ n − 1.
* σ = cone(v₁, …, v_m) is unimodular. Complete it to a ℤ-basis (V | E) of ℤⁿ, with V = [v₁ … v_m]
  and E = [e₁ … e_{n−m}], and write (V | E)⁻¹ = [V*; E*].
* Toric coordinates on (ℂ^×)ⁿ: s = u^V τ^E, with u ∈ (ℂ^×)^m and τ ∈ (ℂ^×)^{n−m}.
* W ⊆ (ℂ^×)ⁿ is irreducible of dimension m, with a **regular end** along σ. That is, a point
  p = (u = 0, τ_p) of the closure W̄ in ℂ^m × (ℂ^×)^{n−m}, at which W̄ is smooth and transverse
  to {u = 0}. Then near p, W̄ = {τ = g(u)} with g holomorphic on a polydisc |u_i| < ρ₀ and
  g(0) = τ_p.
* X = {Φ₁ = x₁, …, Φ_m = x_m} ⊆ ℂⁿ, and C := Z(Φ_{1,top}, …, Φ_{m,top}).
* The **leading system** at θ ∈ ℝⁿ is Φ_top(Vω + 2πiθ) = 0, in ω ∈ ℂ^m.
* X is **free** if no λ ∈ ℚⁿ ∖ {0} is constant on X.

> **Theorem Z_m.** Assume:
> * (a) W has a regular end along σ, as above;
> * (b) X is irreducible of dimension n − m;
> * (c) for some θ ∈ ℝⁿ the leading system has an isolated root ω₀ with Re ω₀ in the open
>   negative orthant;
> * (d) the scheme Z(Φ_top) is generically reduced along each irreducible component of C through
>   ζ₀ := Vω₀ + 2πiθ;
> * (e) X is free.
>
> Then the exponential points of X × W are Zariski dense in X × W.

**Remarks on the statement.**
* By the symmetry (ω, θ) ↦ (−ω, −θ), the open positive orthant works too (`END_ROUCHE_GENERAL.md`
  §2).
* (a)–(c) are the hypotheses of Theorem E_m.
* (d) and (e) hold for generic coefficients.
* (e) cannot be dropped. If X ⊆ {λ·y = c} with λ ∈ ℤⁿ, every exponential point satisfies
  s^λ = e^c. So the exponential points lie in X × (W ∩ {s^λ = e^c}), which is a proper
  subvariety unless W ⊆ {s^λ = e^c}. §8 shows this numerically.
* (d) is used only to reach a simple root (Lemma 8), and (e) only in the face case of §5. In the
  vertex case of §4, neither is needed once a simple root is available.

## 2. Algebraic approximants and exponential points on every lattice point

By Lemma 8 (§6), we may assume that ω₀ is a **simple** root, after moving θ slightly. Replacing θ
by θ − V V*θ, which changes ω₀ by 2πiV*θ, we may also take θ = Eκ̄₀ with κ̄₀ ∈ ℝ^{n−m}.

**The root branch.**
* Put Ψ(ω, κ) := Vω + 2πiEκ. This is a linear isomorphism ℂ^m × ℂ^{n−m} → ℂⁿ.
* The roots of the leading system at κ are the fibre over κ of S := Ψ⁻¹(C) → ℂ^{n−m}.
* The root is simple, so by the implicit function theorem it extends to a holomorphic branch
  ω₀(κ) near κ̄₀. The leading system is homogeneous, so the branch is homogeneous of degree 1:
  ω₀(λκ) = λω₀(κ).
* Let Θ be an open cone in ℝ^{n−m} around κ̄₀ on which Re ω₀ < 0 componentwise.
* Fix a closed subcone Θ′ ⊂ Θ with non-empty interior, and a linear form ℓ that is positive on
  Θ′ ∖ 0.
* Put α := E log τ_p. For κ ∈ ℂ^{n−m} write ỹ(κ) := Vw̃(κ) + α + 2πiEκ (Lemma 1), and for
  κ ∈ ℤ^{n−m} write y(κ) := Vw(κ) + E log g(e^{w(κ)}) + 2πiEκ (Lemma 2).

> **Lemma 1 (algebraic approximants).** There are a connected open set U ⊂ ℂ^{n−m}, containing
> {κ ∈ Θ′ : ℓ(κ) ≥ R}, and a holomorphic w̃: U → ℂ^m, such that:
> * (i) Φ(ỹ(κ)) = x on U;
> * (ii) w̃(λκ) = λ·ω(κ, 1/λ), with ω analytic near (Θ′ ∩ {ℓ = 1}) × {0} and ω(κ, 0) = ω₀(κ);
> * (iii) the coordinates of w̃ are algebraic over ℂ(κ).

*Proof.*
* Let Φ_{j,i} be the degree-i part of Φ_j. Put
  F_j(ω, κ, ε) := Σ_i ε^{d_j − i}Φ_{j,i}(Vω + 2πiEκ + εα) − ε^{d_j}x_j.
  This is a polynomial with F(ω, κ, 0) = Φ_top(Vω + 2πiEκ).
* For ε = 1/λ ≠ 0, F(ω, κ, ε) = 0 is equivalent to Φ(λ(Vω + 2πiEκ) + α) = x.
* ∂_ωF is invertible at (ω₀(κ), κ, 0). The analytic implicit function theorem and compactness of
  Θ′ ∩ {ℓ = 1} give ω(κ, ε). Set w̃(λκ) := λω(κ, 1/λ), for λ in a sector around ℝ_{>0} with
  |λ| > R.
* (iii): the graph of w̃ is an open subset of an irreducible component of
  {(w, κ) : Φ(Vw + α + 2πiEκ) = x}. That component is generically finite over the κ-space,
  because the projection is étale along the graph. ∎

> **Lemma 2 (exponential points on every lattice point).** There are R, c > 0 such that for every
> κ ∈ ℤ^{n−m} ∩ Θ′ with ℓ(κ) ≥ R there is w(κ) with:
> * |w(κ) − w̃(κ)| ≤ e^{−c|κ|};
> * |e^{w_i(κ)}| ≤ e^{−c|κ|} for each i;
> * y(κ) is an exponential point of X × W, and |y(κ) − ỹ(κ)| ≤ Ce^{−c|κ|}.

*Proof.*
* On a small ball around w̃(κ), Re w_i ≤ ℓ(κ)·max_{Θ′∩{ℓ=1}} Re ω₀,i + O(1) ≤ −2c|κ|. So u = e^w is in the
  polydisc of g, and E(log g(e^w) − log g(0)) = O(e^{−2c|κ|}).
* Compare H(w) := Φ(Vw + E log g(e^w) + 2πiEκ) − x with H̃(w) := Φ(Vw + α + 2πiEκ) − x. After
  scaling the j-th equation by λ^{−d_j}, H̃ has an invertible derivative at its simple zero w̃(κ),
  of size ≍ 1/λ. The difference H − H̃ is poly(|κ|)·e^{−2c|κ|}.
* Rouché's theorem for holomorphic maps, on the sphere of radius e^{−c|κ|}, gives a zero w(κ)
  of H in that ball.
* Then y(κ) ∈ X, and e^{y(κ)} = u^V g(u)^E ∈ W with u = e^{w(κ)} ∈ (ℂ^×)^m. ∎

Different lifts k = Vt + Eκ ∈ ℤⁿ of κ give the same point, since y(w + 2πit, κ) = y(w, κ). So
the exponential points of this end form a family indexed by the lattice points of an open cone
in ℤ^{n−m}.

> **Lemma 3.** ỹ: U → X is an immersion. So if a polynomial vanishes on ỹ(U′), for some
> non-empty open U′ ⊆ U, it vanishes on X.

*Proof.*
* dỹ(δ) = V dw̃(δ) + 2πiEδ, and (V | E) is invertible. So dỹ(δ) = 0 forces δ = 0, and dỹ has
  rank n − m = dim X.
* An immersed (n − m)-manifold cannot lie in Sing X, so ỹ(U′) contains an open subset of X_reg.
* X is irreducible. ∎

## 3. Expansion at the end, and the main estimate

* Let f ∈ ℂ[y, s^{±1}] vanish at every exponential point y(κ), and suppose that f does not
  vanish on X × W. We derive a contradiction.
* Write f = Σ_β c_β(y)s^β, a finite sum. Near p, s^β = u^{Vᵀβ}G_β(u), where G_β := g^{Eᵀβ} is
  holomorphic and non-vanishing. So
  f(y, s(u)) = Σ_{j ∈ ℤ^m} f_j(y) u^j,
  where each f_j is a polynomial of degree ≤ D := max deg c_β. The support lies in the finite
  union 𝒜 := ⋃_β (Vᵀβ + ℕ^m), and the coefficient norms satisfy ‖f_j‖ ≤ Mρ₁^{−|j|}.
* Let supp_X := {j : f_j|_X ≢ 0}.
  * It is **non-empty**. Otherwise f vanishes on X × (an open subset of W near p), hence on the
    irreducible X × W.
  * Let 𝒩 := conv(supp_X) + ℝ^m_{≥0}. This polyhedron has finitely many vertices, all in
    supp_X.
  * For a ∈ ℝ^m_{>0}, the minimum of ⟨·, a⟩ on 𝒩 is attained on a bounded face Δ(a).

**Directions.**
* Put ā(κ) := −Re ω₀(κ/ℓ(κ)), a real-analytic map on Θ with values in ℝ^m_{>0}.
* Let 𝒟 be the finite set of differences of vertices of 𝒩. The set of κ ∈ Θ at which
  ⟨d, ā(κ)⟩ ≠ 0 for every d ∈ 𝒟 with ⟨d, ā⟩ ≢ 0 is open and dense, and Δ(ā(κ)) is locally
  constant on it.
* Fix a closed subcone Θ″ ⊂ Θ′ with non-empty interior on which Δ(ā) =: Δ is constant, and a
  vertex j₀ of Δ. Then:
  * ⟨j − j₀, ā⟩ = 0 on Θ″, for j ∈ Δ;
  * by compactness, ⟨j − j₀, ā⟩ ≥ δ₂ + c₃|j − j₀| on Θ″, for j ∈ supp_X ∖ Δ.

**The main estimate.**
* At κ ∈ ℤ^{n−m} ∩ Θ″ with ℓ(κ) ≥ R, we have u(κ)^j = e^{⟨j, w(κ)⟩}, and
  −Re w(κ) = ℓ(κ)ā(κ) + O(1).
* Divide f(y(κ), e^{y(κ)}) = 0 by u(κ)^{j₀}. The terms with j ∉ Δ add up to
  O(|κ|^D e^{−δ₂ℓ(κ)}).
* Then replace (y, w) by (ỹ, w̃), with exponentially small error by Lemma 2. The factors e^{⟨j − j₀, w̃⟩}
  with j ∈ Δ are bounded above and below.

This gives:

  (★) |G(κ)| ≤ C|κ|^{D′}e^{−c₄|κ|} for κ ∈ ℤ^{n−m} ∩ Θ″, ℓ(κ) ≥ R′, where
      G(κ) := Σ_{j ∈ Δ∩ℤ^m} c_j(κ) e^{g_j(κ)},  c_j := f_j∘ỹ,  g_j := ⟨j − j₀, w̃⟩.

Here c_j and g_j are holomorphic on U and algebraic over ℂ(κ), and c_{j₀} ≢ 0 by Lemma 3.

## 4. The vertex case: Δ = {j₀}

Then G = c_{j₀}. Suppose c_{j₀} ≢ 0.
* Let Σ_{i=0}^r a_i(κ)T^i be its minimal polynomial over ℂ[κ]. Then a₀ ≢ 0, and
  |a₀(κ)| ≤ |c_{j₀}(κ)|·poly(|κ|) ≤ poly(|κ|)·e^{−c₄|κ|} at the lattice points of Θ″.
* But the top-degree form of a₀ is non-zero on an open subcone. There |a₀(κ)| ≥ c|κ|^{deg a₀}
  for large κ. This is a contradiction.
* So c_{j₀} ≡ 0, and f_{j₀} vanishes on X by Lemma 3, contradicting j₀ ∈ supp_X. ∎

This is the argument of Theorem Z_E. It uses neither (e) nor, beyond the existence of the
approximants, (d). For m = 1 the face Δ is always a vertex.

## 5. The face case: dim Δ ≥ 1

Now the leading terms can tie. Example: an edge of 𝒩 orthogonal to ā(κ) for all κ in Θ″. The
non-free control of §8 shows that a tie can then make f vanish at all exponential points. So
freeness must enter.

**Along a line.**
* Fix e ∈ ℤ^{n−m} ∩ int Θ″ and κ₀ ∈ ℤ^{n−m}. Then κ₀ + te ∈ int Θ″ for t ∈ ℕ large, and
  κ₀ + te ∈ U for t in a sector Ω around ℝ_{>0} with |t| large.
* By Lemma 1(ii), g_j(κ₀ + te) = t·h_j(e) + η_j(1/t), where h_j := ⟨j − j₀, ω₀⟩ and η_j is analytic
  at 0.
* Also c_j(κ₀ + te) = t^D ĉ_j(1/t), with ĉ_j analytic at 0.
* For j ∈ Δ, h_j(e) = −ℓ(e)⟨j − j₀, ā(e)⟩ + i·Im h_j(e) is **purely imaginary**.
* Group Δ ∩ ℤ^m into classes 𝒞 by φ_j := h_j(e)/i mod 2π. Let ψ_𝒞 be the common value and
  n_j := (φ_j − ψ_𝒞)/2π ∈ ℤ. At integers t, e^{t h_j(e)} = e^{iψ_𝒞 t}. So

  G(κ₀ + te) = Σ_𝒞 e^{iψ_𝒞 t}·t^D b_𝒞(1/t),  b_𝒞(s) := Σ_{j∈𝒞} ĉ_j(s)e^{η_j(s)}.

> **Lemma 5 (frequency separation).** Let ψ₁, …, ψ_L be distinct mod 2π, and let b₁, …, b_L be
> analytic at 0. If |Σ_l t^D b_l(1/t)e^{iψ_l t}| ≤ Ce^{−ct} for all large integers t, then every
> b_l ≡ 0.

*Proof.*
* Otherwise, let r be the least order of vanishing at 0 among the non-zero b_l, and β_l the
  coefficient of s^r in b_l. Then S(t) := Σ_l β_l e^{iψ_l t} = O(1/t) on the integers.
* But (1/T)Σ_{t≤T}|S(t)|² → Σ_l|β_l|² > 0, because the frequencies are distinct mod 2π. ∎

By (★) and Lemma 5, every b_𝒞 ≡ 0. Multiply by e^{iψ_𝒞 t}: for each class 𝒞, on Ω,

  (★★) Σ_{j∈𝒞} c_j(κ₀ + te)·e^{γ̂_j(t)} ≡ 0,  γ̂_j(t) := g_j(κ₀ + te) − 2πin_j t.

The functions c_j(κ₀ + te) and γ̂_j are algebraic over ℂ(t). Indeed, w̃(κ₀ + te) is a simple
solution of m polynomial equations in m unknowns, with coefficients polynomial in t.

> **Lemma 6 (functional Lindemann–Weierstrass in one variable).** Let 𝔽 be a field of functions
> on a connected open Ω ⊆ ℂ, algebraic over ℂ(t) and closed under d/dt. If γ₁, …, γ_N ∈ 𝔽 and
> γ_i − γ_l ∉ ℂ for i ≠ l, then e^{γ₁}, …, e^{γ_N} are linearly independent over 𝔽.

*Proof.*
* First, if γ ∈ 𝔽 and e^γ ∈ 𝔽, then γ is constant. Both are meromorphic on a compact Riemann
  surface. At a pole of a non-constant γ, e^γ would have an essential singularity.
* Now take a relation Σ a_ie^{γ_i} = 0 of minimal length N ≥ 2. Divide by a_Ne^{γ_N} and
  differentiate.
* By minimality the coefficients vanish: (a_i/a_N)′ = −(a_i/a_N)(γ_i − γ_N)′. So
  e^{γ_i − γ_N} ∈ 𝔽, and γ_i − γ_N ∈ ℂ, a contradiction. ∎

**The dichotomy on each line.** Apply Lemma 6 to the terms of (★★) for the class of j₀ that do
not vanish identically on the line. Then either
* (i) c_{j₀}(κ₀ + te) ≡ 0; or
* (ii) for some j ≠ j′ in that class, γ̂_j − γ̂_{j′} is constant. Writing D_{jj′} := g_j − g_{j′} =
  ⟨j − j′, w̃⟩ and N_{jj′}(e) := (h_j(e) − h_{j′}(e))/2πi ∈ ℤ, this means

  e·∇D_{jj′}(κ₀ + te) ≡ 2πi N_{jj′}(e).

  Note that N_{jj′}(e) does not depend on κ₀.

> **Lemma 7 (parallel lines).** Let φ be holomorphic on U and algebraic over ℂ(κ). Suppose that
> for every κ₀ in a set whose image in ℂ^{n−m}/ℂe is Zariski dense, φ vanishes on a non-empty
> open subset of the line κ₀ + ℂe (within U). Then φ ≡ 0.

*Proof.*
* If φ ≢ 0, the constant term a₀ of its minimal polynomial is a non-zero polynomial.
* On each such line, a₀ = −φ·Σ_{i≥1}a_iφ^{i−1} vanishes on an open set, so the polynomial a₀
  vanishes on the whole line. These lines are Zariski dense in ℂ^{n−m}, so a₀ ≡ 0. ∎

**Conclusion of the face case.**
* *Fix e.* Every class of ℤ^{n−m}/ℤe contains a line of the kind above, and these classes are
  Zariski dense in ℂ^{n−m}/ℂe. There are finitely many alternatives, (i) or (ii) for one of the
  pairs, so one of them holds on a Zariski-dense set of lines.
  * (i) on such a set gives c_{j₀} ≡ 0 by Lemma 7, which is excluded.
  * So some pair p(e) = (j, j′) satisfies e·∇D_{p(e)} ≡ 2πiN_{p(e)}(e) on all of U, again by
    Lemma 7.
* *Vary e* over the lattice points of int Θ″, a Zariski-dense set. One pair p = (j, j′) occurs
  for a Zariski-dense set of e. That set contains a basis e₁, …, e_{n−m} of ℚ^{n−m}. Hence
  ∇D_p ≡ 2πip₀ on U, where p₀ ∈ ℚ^{n−m} solves ⟨p₀, e_i⟩ = N_p(e_i). Integrating,
  D_p(κ) = 2πi⟨p₀, κ⟩ + c₀.
* *The rational form.* Put q := j − j′ ∈ ℤ^m ∖ {0} and λ := qᵀV* − p₀ᵀE* ∈ ℚⁿ. λ ≠ 0, since
  λV = qᵀ. Then

  λ·(ỹ(κ) − α) = ⟨q, w̃(κ)⟩ − 2πi⟨p₀, κ⟩ = c₀ on U.

  By Lemma 3, λ is constant on X. This contradicts (e). ∎

So in both cases no f exists, which proves Theorem Z_m.

**What the face case shows.** A tie can make the exponential points from an end non-dense only
through an exact identity ⟨q, w̃⟩ = 2πi⟨p₀, κ⟩ + const. Such an identity is precisely a rational
affine relation on X. A frequency coincidence mod 2π on some sublattice does not suffice. Neither
does a slowly varying ratio u^q, which is what occurs in §8.

**Intermediate terms (Lemma 5′, Proposition Z_m′).** *Added with `PRODUCTS_SURFACE.md` §§2c and
2e.* At some charts the approximants are still algebraic over ℂ(κ), but the end is reached only
at the rate e^{−cℓ(κ)^θ} with θ < 1, and along a line the phases g_j carry terms of intermediate
size, such as t^{1/2}. Examples are the E⁺₂ and E⁺⁺₂ points there, when their no-tie conditions
fail. The face case still works, with Lemma 5′ in place of Lemma 5.

> **Lemma 5′ (separation with intermediate terms) [P].** Let N ≥ 1 and 0 < θ ≤ 1. For
> l = 1, …, L let ψ_l ∈ ℝ, let b_l be analytic at 0, and let P_l(t) = Σ_k γ_{l,k}t^{a_k} be a
> finite sum with exponents a_k ∈ (1/N)ℤ ∩ (0, 1), such that Re P_l only involves exponents
> a_k < θ. Suppose the pairs (ψ_l mod 2π, P_l) are distinct. If
> |Σ_l t^D b_l(t^{−1/N})e^{iψ_l t + P_l(t)}| ≤ Ce^{−ct^θ} for all large integers t, then every
> b_l ≡ 0.

*Proof.* Suppose not, and drop the l with b_l ≡ 0.
* **Growth.** Two of the functions Re P_l either coincide or differ by at least c′t^a, for some
  a > 0 and all large t. Let ρ be the largest of them in this order, and 𝒮 the set of l with
  Re P_l = ρ. Since ρ = o(t^θ), dividing by t^De^ρ gives
  S(t) := Σ_{l∈𝒮} b_l(t^{−1/N})e^{iψ_l t + i Im P_l(t)} → 0 along the integers.
* **Leading coefficients.** Let r be the least order at 0 of the b_l with l ∈ 𝒮, and β_l the
  coefficient of s^r in b_l. Then S′(t) := Σ_{l∈𝒮} β_le^{iψ_l t + i Im P_l(t)} = O(t^{−1/N}).
* **Mean square.** For l ≠ l′ in 𝒮 put α := ψ_l − ψ_{l′} and F := Im P_l − Im P_{l′}. They are
  not both trivial, and (1/T)Σ_{t≤T}e^{i(αt + F(t))} → 0:
  * if F is constant, then α ∉ 2πℤ and the sum is geometric;
  * if α ∉ 2πℤ and F is not constant, partial summation against the bounded sums Σ_{s≤t}e^{iαs}
    bounds the sum by O(1 + Σ_{t≤T}|F′(t)|) = O(T^a) with a < 1;
  * if α ∈ 2πℤ, then F is not constant, F′ → 0 monotonically and t|F′(t)| → ∞, so F(t)/2π is
    equidistributed mod 1 by Fejér's theorem.
* So (1/T)Σ_{t≤T}|S′(t)|² → Σ_{l∈𝒮}|β_l|² > 0, which contradicts S′ → 0. ∎

> **Proposition Z_m′ (the face case with intermediate terms) [P].** Suppose that, in the setting
> of §§3 and 5:
> * (★) holds with e^{−c₄ℓ(κ)^θ} in place of e^{−c₄|κ|}, for some 0 < θ ≤ 1;
> * along each line κ₀ + te, for j ∈ Δ, g_j(κ₀ + te) = t·h_j(e) + P_j(t) + η_j(t^{−1/N}) and
>   c_j(κ₀ + te) = t^Dĉ_j(t^{−1/N}), with h_j(e) purely imaginary, P_j as in Lemma 5′, and η_j,
>   ĉ_j analytic at 0.
>
> If X is free, there is no f as in §3. So the exponential points are Zariski dense.

*Proof.* Group Δ ∩ ℤ^m into classes 𝒞 by the pair (h_j(e)/i mod 2π, P_j). Lemma 5′, in place of
Lemma 5, gives (★★) for each class: within a class the terms tP_j are common and the linear
parts differ by 2πin_jt, so they come out as one factor. The rest of §5 uses only (★★) and the
algebraicity of c_j and g_j. Within a class P_j − P_{j′} = 0, so the dichotomy on each line, Lemma
7 and the conclusion are unchanged, and lead to a rational form constant on X. ∎

* The real parts of the intermediate terms separate the tied terms by growth, slower than the
  end does, and their imaginary parts by Fejér's theorem. Neither needs a no-tie condition.
* No numerical check of its own. Lemma 5′ is elementary, and §5 is checked in §8.

## 6. Isolated roots give simple roots; Theorem G with density

> **Lemma 8.** Under (c) and (d) there are θ′ arbitrarily close to θ and a simple root ω′ at θ′,
> arbitrarily close to ω₀. In particular Re ω′ < 0.

*Proof.*
* Under Ψ, roots at θ = Eκ̄ correspond to points of C over κ̄ under the projection
  π: C → ℂⁿ/span_ℂσ ≅ ℂ^{n−m}. Since ζ₀ is isolated in its fibre, π is finite near ζ₀, hence
  open and onto a neighbourhood of κ̄₀.
* Let B be the union of: the singular points of C; the points where the scheme Z(Φ_top) is not
  smooth; and the points where π|_C is not étale. By (d) and generic smoothness, B is a proper
  analytic subset near ζ₀. So π(B) is a proper analytic subset near κ̄₀.
* π(B) cannot contain a neighbourhood of κ̄₀ in ℝ^{n−m}: a holomorphic function vanishing on an
  open subset of ℝ^{n−m} vanishes identically.
* Choose real κ̄′ ∉ π(B) near κ̄₀. The fibre points over it are smooth points of the scheme with
  T_ζC ∩ span_ℂσ = {0}. That is exactly invertibility of ∂_ω Φ_top(Vω + 2πiEκ̄′), i.e. a simple
  root. ∎

> **Corollary G_Z (generic EAC for products, with density).** Let W ⊆ (ℂ^×)ⁿ be schön and
> irreducible of dimension m. Let Φ₁, …, Φ_m have top forms defining a generically reduced
> complete intersection C of dimension n − m without real points. Then there is a null set
> 𝒩 ⊂ GL_n(ℝ) such that, for A ∉ 𝒩 and every x for which X_{A,x} := {y : Φ(A⁻¹y) = x} is
> irreducible and free, X_{A,x} × W has Zariski-dense exponential points.

*Proof.*
* Trop(W) is good by Theorem W (ROADMAP §4.4; [P], in every codimension since the review).
* Lemma W⇒I gives, for A outside a null set that does not depend on x, an isolated contact of
  AC with the relative interior of a maximal cone of a unimodular fan structure on Trop(W).
  Since W is schön, that cone carries a regular end.
* The contact is a root of the leading system with Re ω in an open orthant, so (c) holds, up to
  the symmetry.
* (d) holds for AC because it holds for C.
* Theorem Z_m applies. ∎

Freeness of X_{A,x} holds for all A when X_x is not contained in an affine hyperplane. In
general it fails only for A in a countable union of proper subvarieties.

*Without schön (Lemma NS, `END_ROUCHE_GENERAL.md` §3(c)).* "Schön" is used only to have a regular
end at the cone of the contact. A log resolution W̃ of a tropical compactification has regular
ends at the m-dimensional cones of its boundary complex, which cover Trop(W). For almost every A
the contact direction lies in the relative interior of one of them. So Corollary G_Z holds for
every irreducible W with Trop W good.

**Transfer to Bays–Kirby** (compare Proposition T, `END_ROUCHE_GENERAL.md` §5).
* Regularity of the end, isolatedness of the root and (d) are Zariski-open conditions on the
  parameters, defined over K. So they hold at every K-generic α as soon as they hold on the
  generic fibre.
* Irreducibility and freeness of X_α × W_α are part of Bays–Kirby's hypotheses, since V_α is
  free and irreducible.
* So at a K-generic α at which the sign condition holds, the exponential points of X_α × W_α
  are Zariski dense, not just infinite.
* For products, this proves the density clause of Proposition T (`REVIEW.md` #A7), and its
  analogue for ends of any dimension.

## 7. What this does not cover

* **Non-reduced top forms**, where (d) fails, e.g. Φ_{1,top} = ℓ². Then the roots are multiple
  on the whole component, and w̃ has Puiseux expansions in fractional powers of |κ|.
  * The vertex case still works: a non-zero algebraic function cannot be super-polynomially
    small at all lattice points of a cone.
  * The face case would need Lemma 5 with phases Σ b_r t^{r/N}. That should follow from Weyl
    equidistribution, but it is not written out.
* **Non-products (Theorem GER).** There the algebraic approximants involve log τ along the
  boundary stratum, so they are exponential-algebraic. Density would need an Ax–Schanuel-type
  version of §5. Open.
* **The imaginary regime with dim W ≥ 2** (Kronecker points, `GENERAL_V.md`). Density there uses
  limit sets (Theorems Z_K and Z_GK1), and is open in the dense case. Not addressed here.
* **Existence.** Theorem Z_m adds no new existence result. Degenerate contact and the real loci
  (ROADMAP A4, A6) are untouched.

## 8. Numerical check (`num/density_check.py`, output `num/density_check.out`)

**The example.**
* n = 4, m = 2. W = {a·s = 1, b·s = 1} with random a, b (schön).
* End σ = cone(e₁, e₁ + e₂), where s₁ = u₁u₂ and s₂ = u₂.
* X = {Φ₁ = x₁, Φ₂ = x₂} with Φ₂ a random quadric, in two versions:
  * *face (X free):* Φ₁ = (y₁ − 2y₂)L(y) + l(y) + c₀;
  * *control (X not free):* Φ₁ = y₁ − 2y₂ − c₁.

In both versions the contacts on the component {ζ₁ = 2ζ₂} of C have Re ω₀ on the ray (1, 1).
So the end coordinates decay at the same rate: this is the face case of §5, with the edge
direction q = (1, −1). At leading order the only new quantity is r := s₁/s₂² = u₁/u₂ = e^{y₁−2y₂}.

**Results.**
1. *Lemma 2.* Exponential points exist at the lattice points of the sector 245°–285°.
   |w − w̃| decays exactly like |u| ≈ e^{−3.4|κ|}, from 1.3·10⁻¹ at |κ| = 1 to 3.8·10⁻¹² at
   |κ| ≈ 8. Residuals are 10⁻⁴⁷ or smaller at 50 digits.
2. *The ratio r.*
   * Face case: r drifts slowly, from 0.7603 − 0.1626i to 0.7276 − 0.1251i, near the ray at
     265°. On X, r = exp((x₁ − l(y) − c₀)/L(y)), and the exponent is a non-constant function of
     degree 0 in κ, not of the form 2πi⟨p₀, κ⟩ + const.
   * Control: r = e^{c₁} = 0.367657 − 0.292631i at every point.
3. *Rank test* on the 76 exponential points of the sector. Columns rⁱy^a with i ≤ e and
   |a| ≤ d. A relation Σ_i A_i(y)rⁱ = 0 not forced by I(X) would lower the rank below
   (e + 1)·h_X(d).
   * Face case: full rank in every test, e.g. 39 of 39 for (d, e) = (2, 2) and 50 of 50 for
     (3, 1). The smallest kept singular values, 6.6·10⁻²¹ and 1.5·10⁻²¹, are identical at 50
     and at 90 digits, while the dropped ones (the relations from I(X)) fall from 10⁻⁴⁸ to
     10⁻⁸⁹. So the kept ones are genuine.
   * Control: the rank is exactly h_X(d) = 4, 9, 16, with a gap of more than 40 orders of
     magnitude. This is the predicted relation s₁ = e^{c₁}s₂².
