# The End–Rouché method in general: a sufficient criterion for exponential points

**Status, stated plainly.**
* **Theorem GER and Theorem E_m.** These extend Theorem E (`PROP_D.md`) from products with a
  curve to arbitrary varieties V. The proofs are complete at paper level, using standard facts:
  Puiseux/toric charts at infinity, and Rouché's theorem for holomorphic maps ℂ^m → ℂ^m. They
  are not machine-checked.
* **What genericity transfers to Bays–Kirby's setting** (§5) is proved. What it does *not*
  transfer is stated exactly.
* **Numerics** (`combined/num/ger_check.py`): solutions appear exactly where predicted, including
  `disproof_side`'s Construction 8, which lies outside every proved case of EAC.
* **No new case of the conjecture follows.** The method gives exponential points for large and
  explicit classes of V. Reducing *all* of EAC to it needs two inputs that I could not supply
  (§6).
* *Review (REVIEW.md §3):*
  * GER, E_m and the transfer description of §5 were re-derived and are correct. That includes
    the sign convention: σ is a cone of the toric fan, the end is u → 0, and Re y → −relint σ
    is the amoeba side.
  * Proposition Z is proved only for m = 0 (#A7). *Since then:* for products, density at ends
    of every dimension is proved by Theorem Z_m (`DENSITY_EM.md`), for free X.
  * The "geometric criterion" remark of §3(c) was false for m ≥ 2 and has been replaced (#A6).
  * Proposition T is restated (#A7).

---

## 1. Setting

V ⊆ ℂⁿ × (ℂ^×)ⁿ, with coordinates (y, s), is cut out (near the end considered) by
G₁, …, G_n ∈ ℂ[y, s^{±1}]. An exponential point is y ∈ ℂⁿ with G(y, e^y) = 0.

**Ends.** Let σ = cone(v₁, …, v_m) be a unimodular cone (0 ≤ m ≤ n). Complete v₁, …, v_m to a
ℤ-basis (v₁, …, v_m, e₁, …, e_{n−m}), and write V = [v₁ … v_m] and E = [e₁ … e_{n−m}]. Change
torus coordinates to s = u^V τ^E, with u ∈ (ℂ^×)^m and τ ∈ (ℂ^×)^{n−m}. Call σ **regular for
G** if each G_j = u^{b_j}·Ĝ_j with Ĝ_j polynomial in u and Ĝ_j(y, 0, τ) ≢ 0.

The **leading system on σ** is

  L_j(ζ, τ) := top-y-degree part of Ĝ_j(y, 0, τ), evaluated at y = ζ,   j = 1, …, n,

and we evaluate it at ζ = Vω + 2πiθ, with ω ∈ ℂ^m and θ ∈ ℝⁿ.

## 2. The theorem

> **Theorem GER (General End–Rouché).** Let σ be regular for G, and let θ ∈ ℝⁿ. Suppose the
> system
>
>   L_j(Vω + 2πiθ, τ) = 0   (j = 1, …, n),   in (ω, τ) ∈ ℂ^m × (ℂ^×)^{n−m},
>
> has an isolated solution (ω₀, τ₀) with all Re ω₀,ᵢ < 0. Then Z(G) has infinitely many
> exponential points. They lie near y = K(Vω₀ + 2πiθ) + E·log τ₀ for all large K (θ rational,
> K a multiple of its denominator), with e^y → τ₀ in the τ-coordinates and y/K converging at
> rate O(1/K).

**Proof.**
* **Rational, integral θ.** Isolated zeros of holomorphic maps persist under small
  perturbations (multivariable Rouché). So we may take θ rational. Each Lⱼ is homogeneous of
  degree dⱼ in y, so (ω, θ) ↦ (Dω, Dθ) rescales the system, and we may take θ ∈ ℤⁿ.
* **The ansatz.** For K ∈ ℕ, (ω, τ) near (ω₀, τ₀) and a holomorphic branch of log τ, put
  y := K(Vω + 2πiθ) + E log τ. Since Kθ ∈ ℤⁿ, we get e^y = u^V τ^E with u = e^{Kω}. So
  G(y, e^y) = 0 is a system in (ω, τ).
* **Size of the u-terms.** On a small closed ball B around (ω₀, τ₀) we have Re ωᵢ ≤ −c < 0, so
  |u| ≤ e^{−cK}. Since Ĝⱼ is polynomial in u, Ĝⱼ(y, u, τ) = Ĝⱼ(y, 0, τ) + O(e^{−cK}·poly(K)).
* **Rescaled limit.** Expanding by y-degree,
  K^{−dⱼ} Ĝⱼ(y, u, τ) = Lⱼ(Vω + 2πiθ, τ) + O(1/K),
  uniformly on B.
* **Rouché.** Rouché's theorem for holomorphic maps (Aizenberg–Yuzhakov, *Integral
  representations and residues*, §2; Lloyd, *Degree Theory*, Ch. 1) then gives a zero
  (ω_K, τ_K) ∈ B for all large K.
* **Conclusion.** The points y_K are exponential points of Z(G), and |y_K| ≍ K, so infinitely
  many of them are distinct. ∎

**Symmetry.** Each Lⱼ is homogeneous in y, so (ω, θ) ↦ (−ω, −θ) maps solutions to solutions. So
"all Re ω₀,ᵢ < 0" may be replaced by "all Re ω₀,ᵢ > 0". For m = 1 the sign condition is just
**ω₀ ∉ iℝ**.

## 3. Special cases

**(a) σ = 0: imaginary directions only.**
* *The criterion.* The leading system is G_j^{top}(2πiθ, τ) = 0 in τ ∈ (ℂ^×)ⁿ, and there is no
  sign condition. By Bernstein–Kushnirenko, it has isolated solutions for coefficients outside a
  proper Zariski-closed set whenever the y-top-degree s-supports have positive mixed volume.
* *Checked numerically.* Example 1 of `ger_check.py` (a non-product V) confirms this: e^y → τ₀
  at rate 1/K on the sheet K·θ.
* *Honest limitation.* An isolated solution for generic θ forces the projection π₁: V → ℂⁿ_y
  to be dominant, so case (a) only reaches the Brownawell–Masser class (dim π₁(V) = n), where
  EAC is already known. It adds explicit asymptotics there, not new cases.

**(b) Products with a curve, m = 1:** Theorem E of `PROP_D.md`.

**(c) Products with dim W = m: Theorem E_m.**

> **Theorem E_m.** Let X = {Φ₁ = x₁, …, Φ_m = x_m} ⊆ ℂⁿ, and let W ⊆ (ℂ^×)ⁿ be irreducible of
> dimension m. Suppose W has a **regular end** along a unimodular cone σ: a point p of a toric
> compactification W̄ lying in the orbit O_σ, where W̄ is smooth and transversal to O_σ. If for
> some θ ∈ ℝⁿ the top-form system
>
>   Φ_{j,top}(Vω + 2πiθ) = 0   (j = 1, …, m),   ω ∈ ℂ^m,
>
> has an isolated root ω₀ with Re ω₀ in an open orthant (all coordinates negative, or all
> positive), then X × W has infinitely many exponential points for **every** x ∈ ℂ^m.

*Proof.* Transversality makes W̄ near p a graph τ = g(u). This gives the explicit family
y(w, k) = Vw + E log g(e^w) + 2πik ∈ exp⁻¹(W). Then apply the proof of GER to the m equations
Φⱼ(y) = xⱼ, in ω alone. ∎

* **Where regular ends exist.** For schön W (Tevelev 2007, Hacking 2008), every maximal cone of
  a unimodular tropical fan gives regular ends. This includes linear spaces and generic complete
  intersections.
* **Regular ends without schön (Lemma NS).** *Added with `PRODUCTS_SURFACE.md`.* Schön is used
  only to have a regular end at every maximal cone. A log resolution gives regular ends at the
  cones of its boundary complex, which cover Trop(W). Theorem E_m does not use unimodularity of
  σ.

> **Lemma NS (regular ends from a log resolution) [P].** Let W ⊆ (ℂ^×)ⁿ be irreducible of
> dimension m. Let W̃ ⊇ W be a smooth complete variety whose boundary W̃ ∖ W is a simple normal
> crossings divisor E₁ ∪ … ∪ E_N. Such a W̃ exists by resolution of singularities, for instance
> as a log resolution of a tropical compactification. Put
> v_i := (ord_{E_i}s₁, …, ord_{E_i}s_n) ∈ ℤⁿ, and for I ⊆ {1, …, N} put E_I := ⋂_{i∈I}E_i and
> σ_I := cone(v_i : i ∈ I).
> * **(a)** Near a point P of E_I lying on no other E_j, with local coordinates in which
>   E_i = {u_i = 0} for i ∈ I, we have s = ∏_{i∈I}u_i^{v_i}·h(u) with h holomorphic and
>   non-vanishing near P.
> * **(b)** Trop(W) = ⋃_{E_I ≠ ∅} σ_I.
> * **(c)** Let σ be an m-dimensional cone of a fan structure on Trop(W). The points of relint σ
>   that lie in no σ_I of dimension < m form an open dense subset of σ. Each of them lies in the
>   relative interior of some σ_I with |I| = m, (v_i)_{i∈I} independent, and E_I a non-empty
>   finite set.
> * **(d)** At a contact ζ₀ with −Re ζ₀ in the open dense set of (c), Theorems E_m and Z_m apply
>   with V := (v_i)_{i∈I} and the end at a point of E_I. The exponential family is
>   y = Vw + log h(e^w) + 2πip with p ∈ ℤⁿ, and V need not be part of a ℤ-basis.

*Proof.*
1. **(a)** Each s_j is a unit on W, so its divisor on W̃ is Σ_i(ord_{E_i}s_j)E_i. Near P only the
   E_i with i ∈ I pass, with local equations u_i. So s_j = ∏_{i∈I}u_i^{(v_i)_j}·(unit).
2. **(b), ⊆.** A point of Trop(W) is a limit of points ν(s) := (ν(s₁), …, ν(s_n)), for
   ℝ-valued valuations ν of ℂ(W) trivial on ℂ (Bieri–Groves).
   * Since W̃ is complete, ν has a centre c on W̃, by the valuative criterion of properness.
   * If c ∈ W, the s_j are units at c, so ν(s) = 0.
   * Otherwise let I := {i : c ∈ E_i}. By (a), ν(s) = Σ_{i∈I}ν(u_i)v_i + ν(h), with ν(h) = 0
     because h is a unit at c, and ν(u_i) ≥ 0 because u_i is regular at c.
   * So ν(s) ∈ σ_I. There are finitely many σ_I, so their union is closed.
3. **(b), ⊇.** At a point of E_I lying on no other E_j, the monomial valuation with weights
   a_i ≥ 0 on the u_i gives ν(s) = Σa_iv_i, by (a).
4. **(c)** relint σ ⊆ Trop(W) is covered by the finitely many σ_I.
   * Those of dimension < m are nowhere dense in σ. So the others cover a dense open part of σ.
   * A point of that part in no lower-dimensional σ_I lies in the relative interior of an
     m-dimensional σ_I, whose boundary consists of cones σ_{I′} with I′ ⊆ I.
   * Since the boundary is snc of dimension m − 1, every non-empty E_I has |I| ≤ m. So |I| = m,
     the v_i are independent, and E_I is finite.
5. **(d)** By (a), s = u^Vh(u) near a point of E_I, with h holomorphic and non-vanishing.
   * The proof of Theorem E_m uses only this local form: y = Vw + log h(e^w) + 2πip lies in
     exp⁻¹(W) for p ∈ ℤⁿ, and Φ(y) = x is solved for w by Rouché, as in §2.
   * The leading system Φ_top(Vω + 2πiθ) = 0 depends on V only through span σ_I = span σ. Its
     isolated root has Re ω₀ < 0 exactly when −Re ζ₀ ∈ relint σ_I.
   * The proof of Theorem Z_m (`DENSITY_EM.md`) uses the expansion f(y, s(u)) = Σ_j f_j(y)u^j at
     the end. In the face case it uses a rational λ with λV = qᵀ in place of the dual basis,
     which exists since V has full rank. ∎

* **Where schön is still needed.** A contact whose direction is forced onto a lower-dimensional
  cone σ_I, for every log resolution, is a face contact of the resolution complex. Theorem FK
  (`FACE_KRONECKER.md`) needs extra conditions there.
  * Such a direction is a closed condition. For almost every linear position of X it does not
    occur: composing A with a real map that preserves span σ moves −Re ζ₀ freely in relint σ.
  * So Theorem G (`GOOD_FANS.md`) and Corollary G_Z (`DENSITY_EM.md`) hold for every irreducible
    W with Trop W good, schön or not.
* **Corners.** The corner charts of `PRODUCTS_SURFACE.md` (Lemma C, Lemma Q, Theorems GC, LS₂c,
  BC₂, E⁺₂, E⁺⁺₂) use a regular corner of a boundary curve. By (a), every crossing point of an
  snc compactification is one.
  * The toric blow-ups at a corner in the proof of Lemma Q are the weighted blow-ups of the
    crossing point in the coordinates (u₁, u₂).
  * So these results hold for every free surface W, with "boundary curve" and "corner" read on
    W̃.
* **The geometric criterion.** ~~The hypothesis holds if the real-part map Re: Z(Φ_top) → ℝⁿ hits
  ±relint σ at a point where it is a submersion.~~
  * ~~If 2(n − m) ≥ n and this map is onto ℝⁿ, every maximal cone of every Trop(W) qualifies, so
    X × W has exponential points for all W with regular ends.~~
  * Example: n = 2, m = 1, Φ_top = y₁² + y₂², where Re(Z) = ℝ².
  * *Revised in review, REVIEW.md #A6.* The struck-out criterion is false for m ≥ 2. Submersivity
    of Re at ζ₀ does not make ζ₀ isolated in C ∩ (ζ₀ + span_ℂ σ), C := Z(Φ_top). Example: n = 4,
    C = span_ℂ(e₁ + ie₂, e₃ + ie₄). Then Re: C → ℝ⁴ is a linear isomorphism, so it is onto and
    submersive everywhere. But for σ with span σ = span(e₁, e₂), C ∩ span_ℂ σ ∋ e₁ + ie₂, and
    every fibre is a line. The correct criterion: some ζ₀ ∈ C with Re ζ₀ ∈ ±relint σ is isolated
    in C ∩ (ζ₀ + span_ℂ σ), e.g. a smooth ζ₀ with T_{ζ₀}C ∩ span_ℂ σ = {0} (`LOW_PROJECTION.md`
    Theorem R(ii)). For m = 1 the two criteria agree: a complex line ℂη is complementary to a real
    line ℂv iff Re η, Im η are independent, i.e. iff Re is submersive on ℂη.
* **Checked numerically.** Example 2 of `ger_check.py` is `disproof_side` Construction 8:
  * n = 4, m = 2, W = {a·s = 1, b·s = 1} (a linear space, hence schön),
    X = {y₁y₂ + y₃y₄ = x, y₁² − y₂y₃ + y₄ = 0}.
  * On the flag cones (e₁, e₁+e₂), (e₁, e₁+e₄), (e₂, e₂+e₁) and (e₄, e₄+e₁) the criterion holds.
  * For x ∈ {0, 25 + 40i, −100}, Newton started at the predicted point converges to an
    exponential point, with |y/K − ζ₀| ≈ 1.5/K and residuals 10⁻¹⁸ to 10⁻³⁰.
    *Checked in review (REVIEW.md §7): the rate is 1.5/K to 2.8/K, depending on the cone.*
  * The other eight flag cones had no root in the open orthant for |θᵢ| ≤ 3, so the criterion
    is a genuine restriction, not automatic.

**(d) Non-product V in the open region** (2 ≤ dim π₁(V) ≤ n − 1). Here one needs cones with
m ≥ n − dim π₁(V). GER applies verbatim. The leading system couples the y-top forms with the
initial forms in τ.

## 4. Zariski density

For Bays–Kirby one needs exponential points that are Zariski-dense in V, not just infinitely
many.

> **Proposition Z.** In the situation of GER, suppose the set of θ for which the leading system
> has an isolated solution with the sign condition contains an open subset of ℝⁿ. Suppose also
> that the resulting branch θ ↦ (ω₀(θ), τ₀(θ)) is algebraic with complexification of dimension
> n − 1 after projectivising. Then the exponential points of V are Zariski-dense in V (for V
> irreducible and equal to the relevant component of Z(G)).

*Proof.*
* Let Z ⊊ V be a proper subvariety. Its points at infinity in this chart (limits of
  ([y], u, τ) as K → ∞) form a set of dimension ≤ dim Z − 1 ≤ n − 2.
* ~~The limits ([Vω₀(θ) + 2πiθ], τ₀(θ)) of our exponential points, over an open set of real θ,
  are Zariski-dense in an (n − 1)-dimensional set. This is because real points are Zariski-dense
  in complex space, and the branch is a generically finite algebraic correspondence.~~
* ~~So not all the exponential points can lie in Z.~~ ∎

*Revised in review, REVIEW.md #A7: the proof is valid only for m = 0. For m ≥ 1, Proposition Z is
unproved, status [C].*
* The struck-out step is false for m ≥ 1. If (ω₀, τ₀) solves the leading system at θ, then
  (ω₀ − 2πit, τ₀) solves it at θ + Vt, for every t ∈ ℝ^m, because
  V(ω₀ − 2πit) + 2πi(θ + Vt) = Vω₀ + 2πiθ.
* So the limit point ([Vω₀(θ) + 2πiθ], τ₀(θ)) is constant along θ + span σ, and also under
  θ ↦ λθ, λ > 0. The limit set therefore has dimension ≤ n − m − 1 ≤ n − 2. That is no larger
  than the bound for the points at infinity of Z, so no contradiction follows.
* For m = 0 (σ = 0) the limit set is {([2πiθ], τ₀(θ))}, and the argument works as written.
* For products with a curve (m = 1), Zariski density is proved by a different argument, which
  uses that the end coordinate is exponentially small (`KRONECKER.md` Theorem Z_E).
* ~~For m ≥ 2 the analogous argument is open (`ROADMAP.md` §7, A8).~~ *Done after the review
  for products, for every m:* `DENSITY_EM.md` Theorem Z_m, under the hypotheses of Theorem E_m
  plus freeness of X and generic reducedness of the top forms. For non-products (GER) density
  remains open.

## 5. Transfer to Bays–Kirby's setting

Bays–Kirby, Thm 11.6 (checked in arXiv:1512.04262): ℂ_exp is quasiminimal if it is
**generically Γ-closed over some countable K** (Def. 11.1). That definition only asks for
Zariski-dense exponential points on V where:
* V is a component of the fibre W_α of a K-definable family W → P;
* α is an exponential point, linearly independent over Γ(K);
* and α is therefore a **generic point of P = Loc(α/K)**.

The criterion of GER splits into two kinds of conditions:
* **Zariski-open conditions, defined over K.** The end σ is regular, and the leading system has
  an isolated solution for θ in a dense Zariski-open set of ℂⁿ. If these hold for the generic
  fibre, they hold on a nonempty K-Zariski-open subset of P, hence **at α**. Real θ are
  Zariski-dense in ℂⁿ, so a real θ is available.
* **The real sign condition** (Re ω₀ in an open orthant). This is semialgebraic. A K-generic α
  *can* lie on the real locus where it fails. For example, the coefficients of the fibre can be
  real when α is real.

> **Proposition T (what transfers).** Let W → P be K-definable, and suppose the leading system
> on a regular ray end (m = 1) of the generic fibre has an isolated root that is not identically
> purely imaginary in θ. Then for every α ∈ P outside a proper real-analytic subset R ⊂ P, every
> component of W_α carrying that end has infinitely many exponential points, and Zariski-dense
> ones under the hypotheses of Proposition Z. R is the set of α at which the root lies on iℝ for
> all real θ.
>
> *Revised in review, REVIEW.md #A7:*
> * "every α ∈ P outside R" should read "every α in the K-Zariski-open set P₀ ⊆ P where the end
>   stays regular and the root stays isolated, and outside R". P₀ contains every K-generic α.
>   Outside P₀ the leading system can degenerate.
> * The Zariski-density clause rests on Proposition Z, which is proved only for m = 0 (above).
>   So for m = 1 it is unproved in general. For products X × W with W a curve it holds by
>   `KRONECKER.md` Theorem Z_E. For products with ends of any dimension it holds by
>   `DENSITY_EM.md` Theorem Z_m, for free X.

So in Bays–Kirby's reduction, the End–Rouché method leaves exactly two residual classes:
1. **Degenerate families**: at the generic fibre, every regular end has a leading system without
   isolated solutions. This is a Zariski-closed, structural condition.
   * Example: Φ = y₁y₂y₃ with W a line (`disproof_side` Construction 3). Every leading system
     there has only imaginary roots or vanishes identically, yet numerics find solutions coming
     from next-order terms.
2. **Real loci**: the sign condition fails at α.
   * Example: L × W with L defined over ℝ. Here the roots are purely imaginary, and Gallinaro's
     Kronecker-type argument is what produces the solutions.
   * Example: y·e^y = 1 (n = 1). On the ray v = −1 the leading root ω = 2πiθ lies on iℝ, at the
     edge of the exponential-scale chart. The actual solutions live on the logarithmic scale
     Re y ≈ −log|y|, which the two-scale ansatz y = Kζ + O(1) cannot see.

## 6. What a full proof of EAC along these lines would need

1. **Multi-scale charts.** Replace the two-scale ansatz by the full set of asymptotic charts of
   (y, e^y)-space:
   * exponential scale (the cones σ above);
   * logarithmic scale, Re y = q·log|y| with q ∈ ℚ;
   * bounded scale.

   These are exactly the walls and corners of `proof_side/LEMMA_G.md`, there with units
   h = x^k E^l: there they serve *no escape*, here *existence*.
   * *Update (`CHART_COMPLETENESS.md` §2.2).* The first logarithmic-scale chart is now
     constructed (Theorem LS). Along a real direction it lets s approach a puncture with
     log|u| ≈ −log K, which is the y·e^y = 1 mechanism. It settles most of the residual cases of
     products with a curve. A "chart completeness" statement
   would say that for free rotund V, some chart has a non-degenerate leading system. That would
   settle residual class 1. It is the existence counterpart of the proof side's Lemma G / Speed
   Lemma, and I conjecture it holds (with rotundity providing the non-degeneracy). I have not
   proved it.
2. **Real loci.** A uniform Kronecker argument: when all leading roots are purely imaginary, the
   phases are dense in a torus and solutions are created rather than lost. This is the
   mechanism `disproof_side` observed in every real-degenerate construction (Rounds 5–6), and the
   one Gallinaro made rigorous for L × W. **Done for products with a curve** in `KRONECKER.md`
   (Theorems K and P); open for general V (that note, §7).
   * *Update (`BOUNDARY_EAC.md`).* At a real direction at infinity of a complete-intersection V,
     the problem left by Theorem GK is Gallinaro's L × W case itself, for ker L × T₁(ξ₀). So it is
     settled whenever L∘dlog is étale somewhere on T₁(ξ₀) and the row space of L contains no
     rational vector (Corollary GG). Otherwise one coincidence condition decides.
   * The same holds for degenerate contact in the real-part regime (Corollary FG).
   * What is left of item 2: non-rotund boundary data, rational coincidences, and Zariski
     density of the points obtained.

Together, these two items would imply generic EAC for the families that Bays–Kirby 11.6 needs,
and hence quasiminimality. They are the whole remaining difficulty on this route, and I claim
neither. The new content here is that everything *else* on this route is now an explicit,
rigorous criterion, confirmed numerically.

## 7. The real loci for products with a curve: superseded by `KRONECKER.md`

An earlier version of this section sketched a "second-order End–Rouché" for the case where every
leading root is purely imaginary. It claimed to produce solutions when ℓ = ∇Φ_d(iξ) has
ℝ-independent real and imaginary parts. **That sketch added nothing.** By Lemma R of
`KRONECKER.md`:
* at a puncture with Φ_d(v) ≠ 0, all leading roots are purely imaginary only if Φ_d is a complex
  multiple of a real hyperbolic form;
* then ℓ is a complex multiple of a real vector.

So whenever the sketch applied, Theorem E applied already.

The genuine mechanism in the real loci is the Kronecker mechanism of `KRONECKER.md` (Theorem K).
* Solutions sit on sheets p ≈ Kξ₀ along a real zero ξ₀ of Φ_d, with e^y in a *compact* part of W.
  They are not at the ends.
* They exist whenever ℓ·ℤⁿ is dense in a line (Corollary K1), or when a character of W takes a
  specific value (Corollary K2).

That note's Theorem P reduces products with a curve to an explicit non-generic residue. Its
Theorem Z_K gives Zariski density for real top forms. It also explains `disproof_side`
Constructions 3 and 7.
