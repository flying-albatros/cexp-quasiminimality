# Unpinned D2 planes (case A): the two-scale core at a non-reduced rational plane, n = 4

**State.** Existence and the lower count; density is not attempted. The pinned ends and case B
are in `MULT_PLANES.md`. Existence without any condition is Theorem QA of `STRUCTURE_QUOTIENT.md`
when C = m·Π_ℂ, or when some unpinned sheet has a leading coefficient a of varying direction
(Corollaries QM₄, QU there). The charts here locate the points and count them, and they are needed
when a has constant direction and Π_ℂ is not all of C. Main findings:
* At a rational plane Π_ℂ ⊆ C where (E) fails and y′ is unpinned (y′ ≍ |z|^θ, 0 < θ < 1), the
  quotient condition e^{y′} ∈ W′ near a puncture P of W′ is ONE equation
  q(z) = ⟨n_P, y′⟩ − ⟨n_P, ℓ_P(u)⟩ = 2πik, k ∈ ℤ, with u exponentially small. Each level set
  Σ_k is a curve with a tail asymptotic to a zero direction ζ₁ of f = ⟨n_P, a⟩.
* On a tail, the fibre condition is an exponential sum Σ_λ c̃_λ e^{λ·z + o_λ log u}. The u-orders
  o_λ enter only at the sublinear scale |z|^θ, so the full support Λ of the fibre equation
  counts, not the limit fibre: the case "fibre degenerating at the end of W′" is harmless, and
  "all μ_λ equal" cannot occur unless W is invariant under a one-dimensional subtorus.
* The end of W′ is reached in a sector of opening π/θ > π in arg w; edge normals of a polygon
  meet every open arc of length π. So no sign condition is left (Proposition UP).
* Points come in a two-parameter family (k, j): ≫ R^{1+θ} points in B_R (Proposition UPC).
* Real zero directions (as for rational X and W′) need a tropical condition (T5) on the fibre
  equation G(u, s_Π) along the tail (Proposition UP_ℝ); the basic example X = {y₃ = y₁², y₄ = y₂²}
  satisfies it for every k ≠ 0 (Lemma UPB).
* Where the charts degenerate (Corollary UP₅, §6): (Δ1) a(ζ₁) = 0 with ⟨r*, y′⟩ bounded on the
  tails, (Δ2) real ζ₁ with (T5) failing, (Δ3) all zeros of ⟨n, a⟩ at bad directions (branch
  directions of X → Π_ℂ). The example of `GLOBAL_N4.md` §1.1 is of type (Δ3); there, as at two
  punctures of the basic example, explicit tails still give points (remark after Lemma UPB).

## 0. Setting and notation

* n = 4. X ⊆ ℂ⁴ an irreducible surface, W ⊆ (ℂ^×)⁴ a free irreducible surface, X × W free and
  rotund. Neither "complete intersection" nor "schön" is used in this note.
* Π ⊆ ℚ⁴ a rational plane with Π_ℂ a component of C. After a unimodular change of coordinates
  Π = 0 ⊕ ℚ², y = (y′, z), y′ = π(y) ∈ ℂ², z ∈ ℂ², s = (s′, s_Π), T_Π = {1} × (ℂ^×)².
* (E) fails at Π with R = Π (Lemma D2 of `PRODUCTS_SURFACE.md` §2d): W ⊆ W′ × T_Π is fibred by
  curves in T_Π-cosets over the free curve W′ := [π](W) ⊆ (ℂ^×)². We assume W is not invariant
  under a one-dimensional subtorus (otherwise Lemma CYL gives the points).
* **The puncture data.** Let P be a place at infinity of the normalisation of W̄′ (a puncture).
  Near P, W′ is parametrised by s′ = u^{v}g(u), 0 < |u| < ε, with v = v_P = m v₀, v₀ ∈ ℤ²
  primitive, m ≥ 1, g holomorphic, g(0) ∈ (ℂ^×)². Complete v₀ to a basis (v₀, v₁) of ℤ², with
  dual basis (r*, n) (so ⟨r*, v₀⟩ = ⟨n, v₁⟩ = 1, ⟨r*, v₁⟩ = ⟨n, v₀⟩ = 0). Fix a branch
  ℓ := log g on |u| < ε and put c_P := ⟨n, ℓ(0)⟩.
* **The fibre equation.** The generic fibre of W → W′ is a curve in T_Π over ℂ(W′), so it is
  {G = 0} for an irreducible Laurent polynomial G ∈ ℂ(W′)[s_Π^{±1}]. Pull its coefficients back
  to the branch at P and scale: G(u, s_Π) = Σ_{λ∈Λ} c_λ(u)s_Π^λ, c_λ holomorphic on |u| < ε,
  c_λ ≢ 0 for λ ∈ Λ (the support), min_λ o_λ = 0 where o_λ := ord_{u=0} c_λ, and
  c_λ(u) = u^{o_λ}(c̃_λ + O(u)), c̃_λ ≠ 0.
* **Facts used about G.**
  * (G-a) For 0 < |u| < ε′ small, {(u^v g(u), s_Π) : G(u, s_Π) = 0} ⊆ W. Indeed the set
    {G = 0} ⊆ {0 < |u| < ε′} × T_Π is a hypersurface; G(u, ·) ≢ 0 for every small u ≠ 0, since
    the c_λ have no common zero near 0 except possibly u = 0; so every component dominates the
    u-disc, and its generic points lie in W, which is closed in (ℂ^×)⁴.
  * (G-b) Λ − Λ spans ℝ². Otherwise Λ ⊆ λ₀ + ℤe, G = s^{λ₀}h(s^e), and every generic fibre is
    a union of cosets of the one-dimensional subtorus {s^e = 1}; then W is invariant under it.
* **Two consequences of the puncture chart.** For y′ ∈ ℂ² with Re⟨r*, y′⟩ < −M (M large) let
  u = u(y′) be the unique solution with |u| < ε of u^m e^{⟨r*, ℓ(u)⟩} = e^{⟨r*, y′⟩} close to
  e^{(⟨r*, y′⟩ − ⟨r*, ℓ(0)⟩)/m}, a contraction since the u-derivative of the right side of
  u = exp((⟨r*, y′⟩ − ⟨r*, ℓ(u)⟩)/m) is O(|u|). (The other m − 1 solutions are other choices of
  the m-th root; any fixed choice works below.) It is holomorphic in y′, and
  log u = (⟨r*, y′⟩ − ⟨r*, ℓ(u)⟩)/m, so |u| ≤ C e^{Re⟨r*, y′⟩/m}.
  * (Q) If q(y′) := ⟨n, y′⟩ − ⟨n, ℓ(u(y′))⟩ ∈ 2πiℤ, then e^{y′} = u^v g(u) ∈ W′. Indeed
    y′ − v log u − ℓ(u) has ⟨r*, ·⟩ = 0 and ⟨n, ·⟩ = q(y′), so it is q(y′)v₁ ∈ 2πiℤ².
  * (F) If moreover G(u(y′), e^z) = 0, then e^y ∈ W, by (G-a).
  So near P the condition "e^y ∈ W" becomes two equations, q = 2πik and G(u, e^z) = 0, and k ∈ ℤ
  is a free lattice index. This is the difference with the pinned case of Lemma D2₀, where
  y′ → −b₀ stays in a compact part of log W′.

## 1. The end of X over Π_ℂ on a sheet

Notation. Let Σ_X ⊆ ℙ(Π_ℂ) be the finite set of *bad directions*: those where Π_ℂ meets another
component of C, and the asymptotic directions of the branch curve of p: X → ℂ²_z, (y′, z) ↦ z
(as in Lemma ME of `MULT_GLOBAL.md`). Fix a basis ζ₁, ζ₂ of ℂ² with [ζ₁] ∉ Σ_X, and
write z = w(ζ₁ + σζ₂), with w = e^{w̃}. For R, δ > 0 put
𝒟_{R,δ} := {(w̃, σ) : Re w̃ > log R, |σ| < δ}, a simply connected domain.

> **Lemma UP₁ (the expansion on a sheet) [P].** For δ small and R large, the points
> (y′, z) ∈ X with z = e^{w̃}(ζ₁ + σζ₂), (w̃, σ) ∈ 𝒟_{R,δ} and |y′| < ε₀|z| are the graphs of
> m holomorphic maps Y = Y^{(l)}: 𝒟_{R,δ} → ℂ², m the multiplicity of Π_ℂ in C.
> For each of them there are N ≥ 1 and functions c_θ (θ ∈ (1/N)ℤ, θ < 1), holomorphic on
> |σ| < δ and algebraic over ℂ(σ), with
>   Y(w̃, σ) = Σ_{θ} c_θ(σ) e^{θw̃},
> convergent uniformly on 𝒟_{R,δ}; and Y(w̃ + 2πiN, σ) = Y(w̃, σ). Put θ_Y := max{θ : c_θ ≢ 0}.
> If X is additively free and C = m·Π_ℂ, then 0 < θ_Y < 1 for some sheet Y.
> * For a linear form λ on ℂ² let θ_λ := max{θ : ⟨λ, c_θ⟩ ≢ 0} (= −∞ if ⟨λ, Y⟩ ≡ 0) and
>   f_λ := ⟨λ, c_{θ_λ}⟩. Then ⟨λ, Y⟩ = f_λ(σ)e^{θ_λ w̃} + O(e^{(θ_λ − 1/N)Re w̃}).
> * Derivative bounds (Cauchy): on 𝒟_{2R,δ/2}, |∂^a_{w̃}∂^b_σ(Y − Σ_{θ ≥ θ₀} c_θe^{θw̃})| ≤
>   C_{a,b}e^{θ₁ Re w̃}, θ₁ the largest exponent below θ₀.

*Proof.* Lemma ME(a), (b) of `MULT_GLOBAL.md` (with u = z, v = y′ there; their q is our N),
applied on the closed disc Θ := {[ζ₁ + σζ₂] : |σ| ≤ δ} ⊆ ℙ(Π_ℂ) ∖ Σ_X: the cover is unramified
over U_Θ, π₁(U_Θ) ≅ ℤ generated by w ↦ e^{2πi}w, so each branch is a single-valued holomorphic
function of (e^{w̃/N}, σ) on {|e^{w̃}| > R} × {|σ| < δ}, bounded by ε₀|w|, hence a Laurent series in
e^{−w̃/N} with finitely many positive powers and coefficients holomorphic in σ (Cauchy integrals in
e^{−w̃/N}). The coefficient of e^{w̃} vanishes because |Y| = o(|w|) (Proposition SP(b) of
`MULT_PLANES.md`; it uses only that every direction of X near Θ lies in Π_ℂ, which holds
as [ζ₁ + σζ₂] ∉ Σ_X). Algebraicity: Y is a root of the minimal polynomial P(T, z) of a coordinate
of y′ over ℂ(z) (Proposition SP(c) gives it for C = m·Π_ℂ; in general take any non-zero
P ∈ ℂ[z][T] vanishing on X). Substituting z = w(ζ₁ + σζ₂) gives a polynomial in T over
ℂ(σ)[w]. Its roots in the field of Puiseux series in w^{−1} over the algebraic closure of ℂ(σ),
which is algebraically closed, include the series of Y, by uniqueness of the expansion for each
fixed σ; so every c_θ is algebraic over ℂ(σ). The derivative bounds are Cauchy's estimates on
polydiscs of radius 1/2 in w̃ and δ/2 in σ. Finally, for C = m·Π_ℂ and X free, Proposition SP(c)
gives a direction ζ ∉ Σ_X and a branch of y₁ or y₂ with |y′(tζ)| ≍ |t|^{θ(X)}, θ(X) ∈ (0, 1);
take ζ₁ := ζ. ∎

*Remark (the homogeneous form).* With z₁, z₂ the coordinates of z in the basis (ζ₁, ζ₂),
w = z₁ and σ = z₂/z₁, so a_θ(z) := c_θ(z₂/z₁)z₁^θ is homogeneous of degree θ (multivalued
through z₁^θ = e^{θw̃}), and y′ = Σ_θ a_θ(z). Write a := a_{θ_Y} and θ := θ_Y; this is the
expansion y′ = a(z) + o(|z|^θ), with all lower terms explicit.

## 2. The quotient tails Σ_k

Fix a sheet Y (Lemma UP₁) with θ := θ_Y ∈ (0, 1) and a puncture P of W′ with data
(v₀, r*, n, ℓ, c_P) (§0). Put θ_n := θ_λ and f := f_λ for λ = n (Lemma UP₁), and
κ(σ) := ⟨r*, c_θ(σ)⟩, κ := κ(0). Note: ⟨n, c_θ(0)⟩ = 0 when f(0) = 0 and θ_n = θ, and
⟨n, c_θ⟩ ≡ 0 when θ_n < θ; in both cases c_θ(0) = κv₀, so **κ ≠ 0 iff a(ζ₁) ≠ 0**.
For an open interval J ⊆ ℝ put H_{J,R} := {w̃ : Re w̃ > log R, Im w̃ ∈ J}.

> **Lemma UP₂ (quotient tails at a zero direction) [P].** Suppose (i) θ_n > 0 and f has a zero
> of order μ ≥ 1 at σ = 0; (ii) κ ≠ 0. Let J be an open interval whose closure lies in
> {φ ∈ ℝ : Re(κe^{iθφ}) < 0}. Then there is a finite set K_exc ⊆ ℤ, empty if μ = 1, such that
> for every k ∈ ℤ ∖ K_exc there are R_k and μ holomorphic functions σ_{k,1}, …, σ_{k,μ} on
> H_{J,R_k} with the following properties, where z_{k,i}(w̃) := e^{w̃}(ζ₁ + σ_{k,i}(w̃)ζ₂) and
> Y_{k,i}(w̃) := Y(w̃, σ_{k,i}(w̃)):
> * (a) σ_{k,i}(w̃) → 0 as Re w̃ → ∞, uniformly for Im w̃ ∈ J;
> * (b) (Y_{k,i}, z_{k,i}) ∈ X, u_{k,i} := u(Y_{k,i}) is defined and q(Y_{k,i}) = 2πik, so
>   e^{Y_{k,i}} = u_{k,i}^v g(u_{k,i}) ∈ W′;
> * (c) ⟨r*, Y_{k,i}(w̃)⟩ = κe^{θw̃}(1 + o(1)); in particular Re⟨r*, Y_{k,i}⟩ ≤ −c e^{θ Re w̃}.
> * (d) (uniform version, μ = 1) For every δ₁ ∈ (0, δ] there are δ″ > 0 and R such that for every
>   k ∈ ℤ and every w̃ ∈ H_{J,R} with |k| ≤ δ″e^{θ_n Re w̃} the equation q(Y(w̃, σ)) = 2πik has
>   exactly one root σ = σ_k(w̃) in |σ| < δ, and |σ_k(w̃)| < δ₁; σ_k is holomorphic in w̃ there,
>   and Re⟨r*, Y(w̃, σ_k)⟩ ≤ −c e^{θ Re w̃}.

*Proof.*
1. **The chart is defined.** On 𝒰 := H_{J,R} × {|σ| < δ},
   Re⟨r*, Y⟩ = Re(κ(σ)e^{θw̃}) + O(e^{(θ−1/N)Re w̃}) ≤ −c e^{θ Re w̃}, for δ small (κ(σ) is
   continuous, J̄ compact) and R large. So u(w̃, σ) := u(Y(w̃, σ)) is defined and holomorphic on 𝒰
   (§0), with |u| ≤ C exp(−(c/m)e^{θ Re w̃}).
2. **Normalised equation.** On 𝒰 put Q_k := e^{−θ_n w̃}(q(Y) − 2πik). By Lemma UP₁,
   Q_k = f(σ) + ε_k with
   ε_k = Σ_{θ′<θ_n} ⟨n, c_{θ′}(σ)⟩e^{(θ′−θ_n)w̃} − (c_P + 2πik)e^{−θ_n w̃}
   − ⟨n, ℓ(u) − ℓ(0)⟩e^{−θ_n w̃},
   so |ε_k| ≤ C e^{−Re w̃/N} + (|c_P| + 2π|k|)e^{−θ_n Re w̃} + C|u|.
3. **Rouché in σ.** Take δ so small that f has no zero in 0 < |σ| ≤ δ, and put
   m_δ′ := min_{|σ| = δ′}|f| > 0 for δ′ ≤ δ. Where |ε_k| < m_δ on |σ| ≤ δ, Q_k(w̃, ·) has
   exactly μ zeros in |σ| < δ (counted with multiplicity), and they lie in |σ| < δ′ once
   |ε_k| < m_{δ′}. For fixed k, ε_k → 0 uniformly, which gives (a). For μ = 1 the zero is simple
   and σ_k(w̃) = (2πi)^{−1}∮_{|σ|=δ} σ ∂_σQ_k/Q_k dσ is holomorphic.
4. **μ ≥ 2: the sheets are single-valued.** Put t := e^{−w̃/N}. By Lemma UP₁,
   Q⁰(t, σ) := e^{−θ_n w̃}(⟨n, Y⟩ − c_P) + c_P e^{−θ_n w̃}
   = Σ_{θ′ ≤ θ_n} ⟨n, c_{θ′}(σ)⟩t^{N(θ_n − θ′)} is holomorphic on {|t| < R^{−1/N}} × {|σ| < δ},
   including t = 0, with Q⁰(0, σ) = f(σ); and Q_k = Q⁰ − (c_P + 2πik)t^{Nθ_n} + O(|u|).
   * *The critical curve does not depend on k.* ∂_σQ⁰(0, ·) = f′ has a zero of order μ − 1 at 0
     and no other zero in |σ| ≤ δ. By the Weierstrass preparation theorem, for |t| small the zeros
     of ∂_σQ⁰(t, ·) in |σ| < δ lie on finitely many branches σ = β_b(t), b = 1, …, B ≤ μ − 1, each
     a convergent series in t^{1/e_b} with β_b(0) = 0.
   * *Exceptional k.* Put g_b(t) := t^{−Nθ_n}Q⁰(t, β_b(t)), a convergent Laurent series in t^{1/e_b}
     with finitely many negative powers. The algebraic equation Q⁰ = (c_P + 2πik)t^{Nθ_n} has a
     multiple root in |σ| < δ at t exactly when g_b(t) = c_P + 2πik for some b. If g_b is not
     constant, g_b − c_P − 2πik has no zeros in a punctured neighbourhood of t = 0. If g_b is
     constant, it excludes at most one k. Let K_exc be the set of excluded k (at most μ − 1
     of them).
   * *Algebraic sheets.* For k ∉ K_exc and |t| small, the μ roots of the algebraic equation in
     |σ| < δ are simple, so they form an unramified cover of a punctured t-disc; pulled back to the
     simply connected H_{J,R_k}, they are μ holomorphic functions σ⁰_{k,i}, each a convergent series
     in t^{1/e} for some e (bounded, so the punctured disc extends). Their discriminant and the
     values ∂_σQ⁰(t, σ⁰_{k,i}(t)) are non-zero such series, so for |t| small
     |σ⁰_{k,i} − σ⁰_{k,i′}| ≥ c|t|^{a} (i ≠ i′) and |∂_σQ⁰(t, σ⁰_{k,i})| ≥ c|t|^{a}, some a > 0.
   * *Perturbation.* By Taylor's formula with |∂²_σQ⁰| ≤ C, on the circle
     |σ − σ⁰_{k,i}| = r(t) := c′|t|^{2a} (c′ small) one has
     |Q⁰ − (c_P + 2πik)t^{Nθ_n}| ≥ c″|t|^{3a},
     while Q_k minus this is O(|u|) = O(exp(−c e^{θ Re w̃})), exponentially small in |t|^{−1}.
     So Rouché gives exactly one zero σ_{k,i} of Q_k in each of these disjoint discs, and these are
     all μ zeros. Each is holomorphic in w̃ (residue formula), and σ_{k,i} → 0, which is (a).
5. **(b)** is (Q) of §0, since q(Y_{k,i}) = 2πik. **(c)**: on 𝒰,
   ⟨r*, Y⟩ = κ(σ)e^{θw̃} + O(e^{(θ − 1/N)Re w̃}), and κ(σ_{k,i}) → κ ≠ 0.
6. **(d).** Choose δ″ with 2πδ″ < min(m_{δ₁}, m_δ)/3 and then R with the other two terms of the
   bound of step 2 below min(m_{δ₁}, m_δ)/3. Then step 3 applies on |σ| = δ and on |σ| = δ₁:
   one zero in |σ| < δ, and it lies in |σ| < δ₁. The bound on Re⟨r*, Y⟩ is step 1. ∎

*Remark.* Steps 3–4 replace the implicit function theorem of Proposition D2₀⁺, and need no
condition on the order μ of the zero or on the next-order terms of y′. The analogue in the
pinned case is Corollary PN₁(d)–(e) of `MULT_PLANES.md`. Here the lattice index k is free,
and only finitely many k can make the algebraic level curve non-reduced.

## 3. The fibre condition along a tail (Proposition UP)

For ζ ∈ ℂ² put ι_ζ(λ) := λ·ζ = λ₁ζ_1 + λ₂ζ_2 for λ ∈ ℝ². If ζ is not a complex multiple of a
real vector, ι_ζ: ℝ² → ℂ is an ℝ-linear isomorphism (a real λ ≠ 0 with λ·ζ = 0 makes ζ a
multiple of (λ₂, −λ₁)). Then P_ζ := ι_ζ(conv Λ) is a convex polygon with non-empty interior, by
(G-b). Call φ ∈ ℝ an *edge direction* of P_ζ if max_{λ∈Λ} Re(e^{iφ}λ·ζ) is attained at an edge.
Since Re(e^{iφ}μ) = ⟨μ, e^{−iφ}⟩ in ℂ = ℝ², this means that e^{−iφ} is an outward normal of an
edge.

> **Lemma UP₃ (edge directions) [P].** If ζ is not a complex multiple of a real vector, every open
> interval of length π in ℝ contains an edge direction of P_ζ.

*Proof.* Let ν_E be the outward unit normals of the edges E of P_ζ. Then Σ_E |E|ν_E = 0. If an
open interval of length π contained no edge direction, the ν_E would lie in a closed half-plane
{⟨·, h⟩ ≥ 0}, h ≠ 0; the relation forces ⟨ν_E, h⟩ = 0 for all E, so P_ζ would have only the two
normal directions ±h^⊥ and empty interior. ∎

> **Proposition UP (the unpinned chart along a quotient tail) [P].** Let P be a puncture of W′
> with the data of §0, and Λ − Λ spanning ℝ² (G-b). Let ζ₁, ζ₂ ∈ ℂ², with ζ₁ not a complex
> multiple of a real vector, θ ∈ (0, 1), k ∈ ℤ, J ⊆ ℝ an open interval, R, c, C > 0, and let
> σ: H_{J,R} → ℂ and Y: H_{J,R} → ℂ² be holomorphic, with w := e^{w̃} and
> z(w̃) := w(ζ₁ + σ(w̃)ζ₂), such that:
> * (T1) y(w̃) := (Y(w̃), z(w̃)) ∈ X;
> * (T2) Re⟨r*, Y⟩ ≤ −c|w|^θ and |Y| ≤ C|w|^θ;
> * (T3) q(Y) = 2πik (so e^{Y} ∈ W′, by (Q));
> * (T4) |σ| ≤ δ₁ on H_{J,R}, where δ₁ > 0 depends only on Λ, ζ₁, ζ₂, η and the edge below.
>
> Let φ be an edge direction of P_{ζ₁} with [φ − 2η, φ + 2η] ⊆ J for some η > 0 (one exists if
> J has length > π, by Lemma UP₃). Let E be its edge, Λ_E = {λ_a + ie : i ∈ I_E} the λ with
> λ·ζ₁ ∈ E (e primitive, 0, N_E ∈ I_E), ν_e := e·ζ₁, and X_ℓ(U) (ℓ = 1, …, N_E) the roots of the
> edge polynomial p_E(X, U) := Σ_{i∈I_E} c̃_{λ_a+ie}U^{o_{λ_a+ie}}X^i. Then:
> * (a) There is j₀ such that for every ℓ and every j ∈ ℤ with |j| ≥ j₀ and
>   arg(2πij/ν_e) ≡ φ (mod 2π) there is an exponential point y(w̃*) of X × W with
>   |w* − 2πij/ν_e| ≤ ε₀|j|, where w* = e^{w̃*} and Im w̃* is within 2η of φ. Distinct j give
>   distinct points. Here ε₀ = O(δ₁) + o(1) as j → ∞.
> * (b) (Uniformity.) There is j* depending only on Λ, c̃_λ, o_λ, ζ₁, ζ₂, the chart at P, η, θ,
>   c, C and δ₁ (not on R, k, or σ beyond (T4)) such that (a) holds for every j with |j| ≥ j*
>   and 2π|j|/|ν_e| ≥ 3R.
> * (c) If σ → 0 uniformly as Re w̃ → ∞, (T4) holds on H_{J,R′} for R′ large, and then
>   w*/(2πij/ν_e) → 1 as |j| → ∞.
>
> In particular X × W has infinitely many exponential points, with |z| → ∞, Re⟨r*, y′⟩ → −∞,
> |y′| = O(|z|^θ) and [z] within O(δ₁) of [ζ₁] (tending to [ζ₁] in case (c)).

*Proof.* Constants c_i, C_i depend only on the data in (b).
1. **The sector.** Let S := {w : |w| > 2R, |arg w − φ| < η}, with arg w := Im w̃, so that
   w̃ ↦ w is injective on the corresponding half-strip (4η < 2π may be assumed). For w ∈ S the disc
   of radius η/2 about w̃ lies in H_{J,R}, so Cauchy's estimate gives |∂_{w̃}σ| ≤ 2δ₁/η, hence
   |d(wσ)/dw| = |σ + ∂_{w̃}σ| ≤ C₁δ₁. Likewise |d⟨r*, Y⟩/dw| = |∂_{w̃}⟨r*, Y⟩|/|w| ≤ C₁|w|^{θ−1}.
2. **The puncture coordinate.** Put U(w) := u(Y(w)) (§0). On S, log U = (⟨r*, Y⟩ − ⟨r*, ℓ(U)⟩)/m
   is holomorphic, |log U| ≤ C₂|w|^θ, Re log U ≤ −(c/m)|w|^θ + C₂, |d log U/dw| ≤ C₂|w|^{θ−1}.
3. **The fibre function.** F(w) := G(U(w), e^{z(w)}) = Σ_λ c̃_λU^{o_λ}(1 + r_λ(U))e^{λ·z(w)}, with
   |r_λ(U)| ≤ C₃|U|. By (T1), (T3), (Q) and (F), a zero of F is an exponential point.
4. **Margin off the edge.** Let h(φ) := max_λ Re(e^{iφ}λ·ζ₁), attained exactly on Λ_E, and
   3γ := min_{λ∉Λ_E}(h(φ) − Re(e^{iφ}λ·ζ₁)) > 0. For λ ∉ Λ_E and |arg w − φ| ≤ η₁,
   Re((λ − λ_a)·z(w)) ≤ |w|(−3γ + C₄η₁ + C₄δ₁) ≤ −2γ|w|, if η₁ ≤ min(η, γ/2C₄) and δ₁ ≤ γ/2C₄.
5. **The edge roots.** The vertices λ_a, λ_b := λ_a + N_Ee of the edge lie in Λ, so the
   coefficients of X⁰ and X^{N_E} in p_E are non-zero monomials in U. By Puiseux's theorem each
   root is a convergent series in U^{1/M} (some M), X_ℓ(U) = γ_ℓU^{s_ℓ}(1 + O(|U|^{1/M})) with
   γ_ℓ ≠ 0 and s_ℓ ∈ ℚ the slopes of the Newton polygon of p_E in the (i, o)-plane. With
   U^{1/M} := e^{(log U)/M}, w ↦ X_ℓ(U(w)) is holomorphic and non-vanishing on S, and
   log X_ℓ(U(w)) = s_ℓ log U + log γ_ℓ + O(|U|^{1/M}).
6. **Predicted zeros.** Fix ℓ and put Ψ(w) := e·z(w) − log X_ℓ(U(w)). Then
   Ψ(w) − ν_ew = (e·ζ₂)wσ − s_ℓ log U − log γ_ℓ + O(|U|^{1/M}), so by steps 1–2
   |Ψ(w) − ν_ew| ≤ C₅(δ₁|w| + |w|^θ) and |Ψ′(w) − ν_e| ≤ C₅(δ₁ + |w|^{θ−1}).
   Since Re(e^{iφ}ν_e) = 0, w⁰_j := 2πij/ν_e has argument φ for the j of one sign, and
   |w⁰_j| = 2π|j|/|ν_e|. On |w − w⁰_j| = ε₀|w⁰_j|, with ε₀ := sin η₁ (so the disc lies in S for
   |j| large), |ν_e(w − w⁰_j)| = |ν_e|ε₀|w⁰_j| exceeds
   |Ψ(w) − ν_ew| ≤ C₅(2δ₁ + (|w⁰_j|/2)^{θ−1})|w⁰_j|
   once δ₁ ≤ |ν_e|ε₀/(4C₅) and |j| is large. By Rouché, Ψ = 2πij has exactly one root w_j there.
   In case (c), δ₁ may be taken smaller as |j| grows, so ε₀ → 0 is allowed: w_j/w⁰_j → 1.
7. **Rouché for F.** Fix ρ > 0 with ρ|ν_e| < 1/2 and ρ|ν_e| < d_g/4 for every quotient
   g = γ_{ℓ′}/γ_ℓ ≠ 1 with s_{ℓ′} = s_ℓ, where d_g := dist(log g, 2πiℤ) > 0.
   Let D_j := {|w − w_j| ≤ ρ}.
   Factor F = T·(Π + E₁ + E₂) with T := c̃_{λ_b}U^{o_b}e^{λ_a·z}, X(w) := e^{e·z(w)},
   * Π := Π_{ℓ′}(X − X_{ℓ′}(U)) = p_E(X, U)/(c̃_{λ_b}U^{o_b}),
   * E₁ := Σ_{λ∈Λ_E} c̃_λU^{o_λ}X^{i_λ}r_λ(U)/(c̃_{λ_b}U^{o_b}),
     E₂ := Σ_{λ∉Λ_E} c̃_λU^{o_λ}(1 + r_λ(U))e^{(λ−λ_a)·z}/(c̃_{λ_b}U^{o_b}).
   Let M := Π_{ℓ′} max(|X|, |X_{ℓ′}(U)|).
   * Each monomial of Π is bounded by 2^{N_E}M (its coefficients are elementary symmetric
     functions of the roots), so |E₁| ≤ C₆|U|M.
   * M ≥ Π_{ℓ′}|X_{ℓ′}| = |c̃_{λ_a}/c̃_{λ_b}||U|^{o_a−o_b}, so by step 4 and |log U| ≤ C₂|w|^θ,
     |E₂|/M ≤ C₆|U|^{−o_a}e^{−2γ|w|} ≤ C₆ exp(o_aC₂|w|^θ − 2γ|w|).
   * On ∂D_j: put ξ := X/X_ℓ(U) = e^{Ψ(w)−Ψ(w_j)}, so ξ = e^x with |x − ν_e(w − w_j)| ≤ ρC₅(δ₁ +
     |w|^{θ−1}) =: ρβ. For ℓ′ with s_{ℓ′} ≠ s_ℓ, X_{ℓ′}/X_ℓ → 0 or ∞ as U → 0, so the factor
     |X − X_{ℓ′}|/max(|X|, |X_{ℓ′}|) → 1. For s_{ℓ′} = s_ℓ, X_{ℓ′}/X_ℓ → g. If g = 1 (this includes
     ℓ′ = ℓ), |e^x − g| ≥ |x|/2 − o(1) ≥ ρ|ν_e|/4 for β small. If g ≠ 1, dist(x − log g, 2πiℤ) ≥
     d_g/2, so |e^x − g| ≥ c(d_g). Hence |Π| ≥ c₇(ρ)M on ∂D_j, for δ₁ small and |j| large.
   So |E₁ + E₂| < |Π| on ∂D_j for |j| ≥ j₀ (as |U| ≤ C exp(−(c/m)|w|^θ) and |w| ≍ |j|), and Π,
   F/T are holomorphic on D_j. Π vanishes at w_j, since X(w_j) = X_ℓ(U(w_j)). By Rouché, F has a
   zero w* ∈ D_j.
8. **Distinct points.** |Ψ(w*) − 2πij| ≤ ρ(|ν_e| + β) < 1 < π, so j is the integer nearest to
   Ψ(w*)/2πi, and w* determines j. The point y(w̃*) determines w* (as z determines w and σ near
   [ζ₁]). The conditions "|j| large" used above are of two kinds: |w| ≥ R* for an R* depending
   only on the data of (b) (the o(1) terms are explicit powers of |w| and of |U|), and
   D(w⁰_j, ε₀|w⁰_j|) ⊆ S, which holds when |w⁰_j| ≥ 3R and ε₀ ≤ 1/3. This gives (b). ∎

*Remarks.*
* *No sign condition.* (T2) is the only condition on the side of the end of W′. When (T2) holds on
  a half-strip of width > π (as in Lemma UP₂(c), where the allowed set of Im w̃ has components of
  length π/θ > π), Lemma UP₃ supplies the edge. In Proposition D2₀⁺ the quotient point is interior
  to W′ and no sector is needed; here the sector is needed and is always wide enough.
* *The fibre may degenerate at the end of W′.* Only the full support Λ and the u-orders o_λ enter.
  The limit fibre G(0, ·) may be a monomial (the fibres escape to the toric boundary as s′ → P):
  then o_λ > 0 for all but one λ, and the slopes s_ℓ ≠ 0 move the zeros by O(|w|^θ) = o(|w|).
* *All μ_λ equal* cannot occur: ι_{ζ₁} is injective on Λ, and Λ is not collinear by (G-b). With
  ζ₁ a complex multiple of a real vector, ι_{ζ₁}(Λ) is a segment whose two edge directions are
  antipodal, every λ lies on that one edge, and the λ on it need not be collinear in ℤ²; that is
  the degenerate case (D-real) of §5.

> **Corollary UP₄ (exponential points at an unpinned zero direction) [P].** Let n = 4, X ⊆ ℂ⁴ an
> irreducible surface, W ⊆ (ℂ^×)⁴ a free irreducible surface fibred by curves in T_Π-cosets over
> W′ and not invariant under a one-dimensional subtorus. Let Y be a sheet of X over a disc of
> good directions around [ζ₁] (Lemma UP₁) with θ := θ_Y ∈ (0, 1), and P a puncture of W′. Suppose
> * (U1) θ_n > 0 and f = f_n vanishes at σ = 0 (to any order μ ≥ 1): [ζ₁] is a zero direction of
>   the leading non-zero term ⟨n, a_{θ_n}⟩ of ⟨n, y′⟩;
> * (U2) a(ζ₁) ≠ 0, where a = a_θ is the leading term of y′;
> * (U3) ζ₁ is not a complex multiple of a real vector.
>
> Then X × W has infinitely many exponential points. More precisely, for every k ∈ ℤ outside a
> finite set (empty if μ = 1), every sheet σ_{k,i} of Lemma UP₂ and every edge direction φ of
> P_{ζ₁} with Re(κe^{iθφ}) < 0 (for a lift φ ∈ ℝ; κ := ⟨r*, a(ζ₁)⟩), there are exponential
> points y_{k,j} = (Y_{k,i}, z_{k,i})(w̃_j) for all large |j| of one sign, with
> e^{w̃_j}/(2πij/ν_e) → 1, [z] → [ζ₁], e^{y′} → P along W′ and Re⟨r*, y′⟩ ≍ −|z|^θ.

*Proof.* By (U2), κ ≠ 0 (§2). The set {φ ∈ ℝ : Re(κe^{iθφ}) < 0} is a union of open intervals of
length π/θ > π. Take a component, and J inside it of length > π with closure in it. Lemma UP₂
gives, for k ∉ K_exc, tails σ_{k,i} on H_{J,R_k} with σ_{k,i} → 0, (Y_{k,i}, z_{k,i}) ∈ X,
q = 2πik, and Re⟨r*, Y_{k,i}⟩ ≤ −c|w|^θ; also |Y| ≤ C|w|^θ by Lemma UP₁. So (T1)–(T3) hold, and
(T4) holds on H_{J,R′} for R′ large. By Lemma UP₃ there is an edge direction φ of P_{ζ₁} in the
middle part of J of length π, with a margin η, and Proposition UP(c) applies. Every edge direction
with Re(κe^{iθφ}) < 0 lies in such a J. ∎

## 4. The two-scale count

Let N(R) be the number of exponential points y of X × W with |y| ≤ R.

> **Proposition UPC (the two-scale count) [P].** In Corollary UP₄ suppose also μ = 1. Then
> N(R) ≥ c R^{1+θ_n} for R large, c > 0. If ⟨n, a⟩ ≢ 0 (that is, a does not lie identically on the
> line ℂv_P; this holds for every puncture P with v_P not parallel to a, if a has a constant
> direction, and for all P otherwise), then θ_n = θ and N(R) ≥ cR^{1+θ}.

*Proof.* Fix J, φ, η as in the proof of Corollary UP₄, let δ₁ be as in Proposition UP for this
edge, and fix one root X_ℓ. Take δ″, R₀ from Lemma UP₂(d) for this δ₁. Let A ≥ 1 be such that
|y| ≤ A|w| for the points (Y(w̃, σ), w(ζ₁ + σζ₂)) with |σ| < δ (Lemma UP₁: |y′| = O(|w|^θ)).
1. **The tails.** For k ∈ ℤ put R_k := max(R₀, (|k|/δ″)^{1/θ_n}). On H_{J,R_k}, Lemma UP₂(d) gives
   the root σ_k with |σ_k| < δ₁, holomorphic, and with Re⟨r*, Y⟩ ≤ −c|w|^θ. So (T1)–(T4) hold
   on H_{J,R_k} with constants c, C, δ₁ independent of k.
2. **The points.** By Proposition UP(a)–(b), with the same j* for every k, each j with |j| ≥ j*,
   the right sign, and 3R_k ≤ 2π|j|/|ν_e| ≤ R/(2A) gives an exponential point y_{k,j} with
   |w*| ≤ (1 + ε₀)2π|j|/|ν_e| ≤ R/A (ε₀ ≤ 1/3 < 1), so |y_{k,j}| ≤ R.
3. **Distinct points.** q(y′) = 2πik recovers k from the point; for fixed k, step 8 of Proposition
   UP recovers j.
4. **Counting.** If |k| ≤ δ″(R/(12A))^{θ_n}, then 3R_k ≤ R/(4A) for R ≥ 12AR₀, and the admissible
   j fill an interval of length ≥ |ν_e|R/(8πA) − j*. So
   N(R) ≥ (2δ″(R/12A)^{θ_n} − 1)(|ν_e|R/(8πA) − j* − 1) ≥ cR^{1+θ_n}.
5. **θ_n = θ.** θ_n = θ iff ⟨n, c_θ⟩ ≢ 0 iff a is not identically a multiple of v₀ (as (r*, n) is
   dual to (v₀, v₁)). ∎

*Remark (the count and the leading count, Question MP).* By `GLOBAL_N4.md` §1.1 the count of order
R² in B_R is the mass on C of the tropical current of Trop(W), and a rational plane where (E) fails
carries none of it. When C = m·Π_ℂ is a single such plane, the leading count is 0, and Proposition
UPC shows that the actual count is still ≫ R^{1+θ}, with 1 + θ ∈ (1, 2). The two exponents are
the two lattice indices: j (the tentacle of the fibre over the edge E of P_{ζ₁}) runs over ≍ R
values, and k (the lattice 2πiℤ of the quotient condition, at scale |⟨n, y′⟩| ≍ R^θ) over
≍ R^θ values. In the pinned case of Lemma D2₀ and Proposition D2₀⁺, k is fixed and the count is
O(R) per zero direction. In the example of `GLOBAL_N4.md` §1.1 (C = 3·Π_ℂ, θ = 2/3) the count
≍ R^{5/3} = R^{1+θ} is exactly of this form: there k indexes the roots of t² = 2πik + O(1) and j
the logarithms of e^{y₄} = e^t + e^{t³}. We do not prove a matching upper bound in general. As
θ → 1 the exponent tends to the leading exponent 2. So a counting argument for non-reduced C must
see the order R^{1+θ(X)}, not R²; Question MP is not the right question there.

## 5. Real zero directions, and the basic example

When ζ₁ is a complex multiple of a real vector (as for every rational X with rational W′: the
zero directions of ⟨n, a⟩ are then often rational), ι_{ζ₁}(Λ) lies on a line, all of Λ lies on
the one edge, and the λ with equal λ·ζ₁ are separated only by sublinear terms. Then dominance is
decided along the balance curve itself. Scale w so that ζ₁ = ζ_ℝ ∈ ℝ² ∖ 0; the edge directions
of the segment ι_{ζ_ℝ}(conv Λ) are φ = ±π/2. Along a tail put
ℰ_λ(w) := λ·z(w) + o_λ log U(w) + log c̃_λ, so that F = Σ_λ e^{ℰ_λ}(1 + r_λ(U)).

> **Proposition UP_ℝ (the chart at a real zero direction) [P].** Assume (T1)–(T3) of Proposition
> UP for a tail on H_{J,R} with ζ₁ = ζ_ℝ real, σ → 0 uniformly, and [τπ/2 − 2η, τπ/2 + 2η] ⊆ J for
> some τ ∈ {±1}, η > 0. Suppose
> * (T5) there are λ₁, λ₂ ∈ Λ with ν := (λ₂ − λ₁)·ζ_ℝ ≠ 0 and a function m(y) → ∞ as τy → +∞ such
>   that for w = x + iy in the sector |arg w − τπ/2| < η with Re ℰ_{λ₁}(w) = Re ℰ_{λ₂}(w),
>   Re ℰ_λ(w) ≤ Re ℰ_{λ₁}(w) − m(y) for every λ ∈ Λ ∖ {λ₁, λ₂}.
>
> Then X × W has infinitely many exponential points y(w̃_j), with w_j = x_j + iy_j, τy_j → +∞,
> x_j = o(|y_j|), and Ψ(w_j) = 2πij for all large |j| of one sign, where
> Ψ := ℰ_{λ₂} − ℰ_{λ₁} − iπ.

*Proof.* As in steps 1–3 of Proposition UP, on the sector S (now with σ → 0),
Ψ(w) = νw + o(|w|) and Ψ′ = ν + o(1), since (λ₂ − λ₁)·(z − wζ_ℝ) = ((λ₂ − λ₁)·ζ₂)wσ and log U are
o(|w|) with derivatives o(1).
1. **The balance curve.** For τy large, x ↦ Re Ψ(x + iy) on |x| ≤ ε|y| has derivative
   Re Ψ′ = ν + o(1) and takes the values ±νε|y| + o(|y|) at the ends, so it has exactly one zero
   x*(y), and |x*(y)| = o(|y|) as ε is arbitrary. By the implicit function theorem x* is C¹ with
   x*′ = Im Ψ′/Re Ψ′ = o(1), so g(y) := Im Ψ(x*(y) + iy) has g′ = Re Ψ′ + x*′Im Ψ′ = ν + o(1). Hence
   for every large |j| with sign(j) = sign(τν) there is y_j with g(y_j) = 2πj, and
   w_j := x*(y_j) + iy_j satisfies Ψ(w_j) = 2πij, Re ℰ_{λ₁}(w_j) = Re ℰ_{λ₂}(w_j).
2. **Rouché.** Let D_j := {|w − w_j| ≤ ρ} with ρ|ν| < 1/2. Write
   F = e^{ℰ_{λ₁}}[(1 − e^{Ψ}) + E], E := r_{λ₁} − r_{λ₂}e^{Ψ} + Σ_{λ≠λ₁,λ₂} e^{ℰ_λ−ℰ_{λ₁}}(1 + r_λ).
   On D_j, |Ψ − 2πij − ν(w − w_j)| ≤ ρ·o(1), so |1 − e^{Ψ}| ≥ ρ|ν|/4 on ∂D_j and |e^{Ψ}| ≤ e. The
   derivatives of the ℰ_λ are bounded on S, so by (T5) at w_j, |e^{ℰ_λ − ℰ_{λ₁}}| ≤ e^{−m(y_j)+Cρ}
   on D_j for λ ≠ λ₁, λ₂; and |r_λ| ≤ C|U| → 0. So |E| < |1 − e^{Ψ}| on ∂D_j for |j| large, and
   F has a zero in D_j, an exponential point by (Q) and (F).
3. **Distinct.** At a zero w* ∈ D_j, |Ψ(w*) − 2πij| < 1, so w* determines j. ∎

*Remark (what (T5) says).* With w = x + iy, Re ℰ_λ = ⟨λ, xζ_ℝ + h₁(y)⟩ + o_λh₂(y) + O(1), where
h₁ := Re(ζ₂·wσ) ∈ ℝ² and h₂ := Re log U < 0 (along w ≈ iy). So the dominant terms at
(x, y) are those of the tropical polynomial max_λ(⟨λ, X⟩ + o_λh + log|c̃_λ|) at
(h, X) = (h₂(y), xζ_ℝ + h₁(y)) ∈ ℝ³: the tropical surface of G(u, s_Π) in ℝ_u × ℝ², met by the
lines parallel to (0, ζ_ℝ) through the points (h₂(y), h₁(y)), which go to infinity sublinearly.
Such a line always meets the tropical surface (the maximising λ at x → ±∞ have different
λ·ζ_ℝ). (T5) asks that it meet it, for large |y|, in the relative interior of a 2-cell (an edge
of conv{(o_λ, λ)}), at distance → ∞ from the 1-cells. It fails only if every crossing tends to
the 1-skeleton, a closed condition on the leading sublinear terms of h₁, h₂. Since h₁ contains
the term Re(ζ₂·(2πik/A)w^{1−θ_n}) from the lattice index k (when f has a simple zero, f′(0) = A),
the lines move with k.

> **Lemma UPB (the basic example) [P].** Let X = {y₃ = y₁², y₄ = y₂²} and
> W = {s₂ = s₁ + 2, s₄ = s₁ + s₃}. Then X is a free complete intersection with C = 4·Π_ℂ,
> Π = span(e₃, e₄), π(X) = ℂ² and θ = 1/2; W is free, schön, fibred by lines in T_Π-cosets over
> W′ = {s₂ = s₁ + 2} and not invariant under a one-dimensional subtorus; X × W is rotund. At the
> puncture s₁ → ∞ of W′, ζ₁ = (1, 1) is a simple zero direction of ⟨n, a⟩, and for every k ≠ 0
> Proposition UP_ℝ applies on Σ_k, in both directions τ = ±1. So X × W has infinitely many
> exponential points, ≫ R^{3/2} of them in B_R.

*Proof.*
* *X.* X = {(t₁, t₂, t₁², t₂²)} ≅ ℂ², so it is irreducible, π(X) = ℂ², and C = Z(y₁², y₂²) = 4Π_ℂ.
  A rational affine relation m·y = c on X would be a polynomial identity in (t₁, t₂), so m = 0:
  X is free. X + v = X forces v = 0, so X × W is rotund by Proposition RS. y′ = (√z₁, √z₂) on the
  sheets, θ = 1/2, and Σ_X = {[e₃], [e₄]} (the branch lines z₂ = 0, z₁ = 0).
* *W.* W is a linear space meeting the torus, so schön, and free; G = s₄ − s₃ − s₁ with
  Λ = {(0,0), (1,0), (0,1)} not collinear, so (G-b) holds and no fibre is a coset.
* *The puncture P: s₁ → ∞.* u = 1/s₁, s′ = u^{(−1,−1)}(1, 1 + 2u), so v = (−1, −1), m = 1,
  v₀ = (−1, −1), v₁ = (0, −1), r* = (−1, 0), n = (1, −1), and q = y₁ − y₂ + log(1 + 2u).
  The fibre equation times u is G = u s₄ − u s₃ − 1: o_{(0,1)} = o_{(1,0)} = 1, o_{(0,0)} = 0 (the
  limit fibre is the monomial −1: the fibres escape to the boundary).
* *The tail.* With ζ₁ = (1, 1), ζ₂ = (0, 1), w = z₁, on the sheet y′ = (√z₁, √z₂) (principal
  roots on |arg w| < π − η): f(σ) = 1 − √(1 + σ) (θ_n = θ = 1/2), a simple zero with A = −1/2, and
  κ = ⟨r*, a(ζ₁)⟩ = −1, so Re(κe^{iφ/2}) < 0 for |φ| < π: J = (−π + η, π − η) has length > π.
  Lemma UP₂ gives Σ_k for every k: there y₂ = y₁ + 2πik + O(e^{−y₁}), so with t := y₁ = √w,
  z₂ = (t + 2πik)² + O(te^{−t}), wσ_k = 4πikt − 4π²k² + o(1), log U = −t.
* *(T5).* ℰ_{(0,0)} = iπ (from c̃ = −1), ℰ_{(1,0)} = w − t + iπ, ℰ_{(0,1)} = w − t + 4πikt + O(1).
  On |arg w − τπ/2| < η, t = √w has Re t ≍ |w|^{1/2} and τ Im t ≍ |w|^{1/2}. So
  Re ℰ_{(0,1)} − Re ℰ_{(1,0)} = −4πk Im t + O(1) → −∞ if τk > 0, and → +∞ if τk < 0. In the first
  case take (λ₁, λ₂) = ((0,0), (1,0)) and m(y) := 4πk Im t − C; in the second, ((0,0), (0,1)) and
  m(y) := −4πk Im t − C. In both, ν = 1 and m(y) ≍ |k||y|^{1/2} → ∞.
* *Count.* Let 0 < |k| ≤ δ″|w|^{1/2}. Lemma UP₂(d) gives σ_k with |σ_k| ≤ δ₁. In the proof of
  Proposition UP_ℝ, σ → 0 was used only to get Ψ′ = ν + o(1) and |x*| = o(|y|); with |σ| ≤ δ₁ one
  gets Ψ′ = ν + O(δ₁) + o(1) and |x*| = O(δ₁|y|), which suffice for δ₁ small. The margins: here
  Re ℰ_{(0,1)} − Re ℰ_{(1,0)} = −4πk Im t − 4π²k² + O(1), and |k| ≤ δ″|w|^{1/2} ≤ |Im t|/(2π) for δ″
  small, so the margin is ≥ 2π|k||Im t| − C ≥ c|y|^{1/2} in both cases, uniformly in k ≠ 0. The
  constants are then uniform in k, and the counting of Proposition UPC (steps 2–4) gives, for
  each of the ≍ R^{1/2} values of k, ≍ R values of j, with distinct points in B_R. ∎

*Remark (the other punctures of the basic example).* At s₁ → 0 (v = (1, 0), n = (0, 1)) and at
s₁ → −2 (v = (0, 1), n = (1, 0)), f = √z₂ resp. √z₁ vanishes only at the branch directions
[e₃], [e₄] ∈ Σ_X, so Lemma UP₂ does not apply. The tails are explicit there: y₂ = log 2 + 2πik
(resp. y₁ = log(−2) + 2πik) is constant on Σ_k, which is the line z₂ = (log 2 + 2πik)², and
Proposition UP_ℝ applies on it with w = z₁, ζ₁ = e₁, σ = z₂/w, Y = (−√w, y₂) (Re ⟨r*, Y⟩ =
−Re √w → −∞) and (λ₁, λ₂) = ((0,1), (1,0)): the term −s₁ = −U has o = 1 and is dominated by
e^{z₂} by the margin −Re log U = Re √w → ∞. This is the mechanism of the example of
`GLOBAL_N4.md` §1.1, where X is invariant under ℂe₄ and all zeros lie at the branch direction.

## 6. Zero directions exist; the corollary for C = m·Π_ℂ; the degenerate cases

Let Y be a sheet over a disc of good directions and P a puncture with θ_n = p/q > 0 (p, q ≥ 1
coprime). Put F(z) := ⟨n, a_{θ_n}(z)⟩, homogeneous of degree θ_n on the cone over the disc;
F^q is single-valued there (the only multivaluedness is e^{θ_n w̃}), holomorphic and homogeneous of
degree p. Fix a linear form ℓ₀ on Π_ℂ whose zero direction ζ_∞ is good and is not a zero of any
sheet's F (finitely many zeros on each compact set of good directions, by Lemma UP₁).

> **Lemma UPZ (zero directions exist) [P].** Continuing the sheets analytically over
> ℙ(Π_ℂ) ∖ Σ_X, the functions ψ := F^q/ℓ₀^p of the sheets with θ_n > 0 are the values of a
> meromorphic function ψ on a compact Riemann surface Ẑ (a union of components Ẑ₀, each finite of
> degree d₀ over ℙ(Π_ℂ)). On each Ẑ₀:
> * (a) ψ has poles of total order p·d₀ over ζ_∞, its other poles lie over Σ_X, and its zeros
>   have total order p·d₀ + (order of the poles over Σ_X) ≥ p·d₀ ≥ 1;
> * (b) a zero x of ψ over a good direction [ζ₁] is exactly a sheet (the local branch at x) on
>   which (U1) of Corollary UP₄ holds at ζ₁;
> * (c) the zeros all lie over the bad set Σ_X iff the divisor of ψ has no positive part over
>   ℙ(Π_ℂ) ∖ Σ_X; equivalently, the zeros over Σ_X have total order ≥ p·d₀ plus the order of the
>   poles over Σ_X. This is a closed condition on the data.
> * (d) If θ_n = θ and a has non-constant direction [a]: Ẑ₀ → ℙ¹, the zeros of F are the zeros
>   of a and the points of [a]^{−1}([v_P]) (P ranging over the punctures, with at least two
>   non-parallel v_P since W′ is free). If [a] ≡ [v_∞] is constant, the zeros of ⟨n_P, a⟩ for
>   v_P ∦ v_∞ are the zeros of a, where (U2) fails.

*Proof.* Over a simply connected good disc the m sheets are holomorphic (Lemma UP₁), and analytic
continuation along a path in ℙ(Π_ℂ) ∖ Σ_X carries sheets to sheets (Lemma ME(a) of
`MULT_GLOBAL.md` on overlapping discs), and the w-loop multiplies a_{θ_n} by e^{2πiθ_n},
which F^q does not see. So the polynomial Π_l(T − ψ^{(l)}) over the sheets has coefficients
single-valued and holomorphic on ℙ(Π_ℂ) ∖ (Σ_X ∪ {ζ_∞}), algebraic by Lemma UP₁, hence rational;
its normalised zero locus is Ẑ, and ψ is the coordinate T. Each component Ẑ₀ is compact, so
deg div(ψ) = 0 on it. Over ζ_∞ the numerator is finite and non-zero and ℓ₀^p vanishes to order p
on the base, so ψ has a pole of order p·e_x at each point x over ζ_∞ (e_x the ramification
index), of total order p·d₀. Over the other good directions F is holomorphic, so there are no
other poles there. This gives (a), and (c) is a rewriting. (b) is the definition (θ_n is constant
under continuation, since c_{θ′} ≡ 0 is preserved). (d): if θ_n = θ, F = ⟨n, a⟩ vanishes exactly
where a = 0 or a ∈ ℂv₀. ∎

> **Corollary UP₅ (C = m·Π_ℂ) [P].** Let n = 4, X ⊆ ℂ⁴ an irreducible free surface with
> C = m·Π_ℂ (Π a rational plane; then m ≥ 2), W ⊆ (ℂ^×)⁴ free, fibred by curves in T_Π-cosets
> over W′, not invariant under a one-dimensional subtorus, and X × W rotund. Then some sheet has
> θ_Y ∈ (0, 1), and X × W has infinitely many exponential points (≫ R^{1+θ_n} in B_R when the zero
> used is simple) unless, for every sheet Y with θ_Y > 0 and every puncture P of W′, one of the
> following holds:
> * (Δ0) θ_n ≤ 0, i.e. ⟨n_P, y′⟩ is bounded on the sheet;
> * (Δ1) every zero of ψ over a good direction has a(ζ₁) = 0, and is not covered by the remark
>   (Δ1) below;
> * (Δ2) every zero over a good direction with a(ζ₁) ≠ 0 has ζ₁ a complex multiple of a real
>   vector, and (T5) of Proposition UP_ℝ fails on every tail Σ_{k,i} (k ∉ K_exc) for τ = ±1;
> * (Δ3) ψ has no zero over a good direction (Lemma UPZ(c)).
> (Δ0) fails for at least one P on a sheet with θ_Y > 0: for all P if a has non-constant
> direction, and for v_P ∦ a otherwise (the v_P span ℝ²). Case A (π(X) dense) is not used.

*Proof.* m ≥ 2: if m = 1 then deg X = 1 (Proposition SP(a): deg p = deg X̄ = m) and X is an affine
plane parallel to Π_ℂ, on which y′ is constant, against freeness. A sheet with θ_Y ∈ (0, 1) exists
by Lemma UP₁. If (Δ0) fails, Lemma UPZ gives zeros of ψ. If one of them lies over a good
direction with a(ζ₁) ≠ 0 and ζ₁ ∉ ℂ·ℝ², Corollary UP₄ gives the points (Proposition UPC the
count); if ζ₁ ∈ ℂ·ℝ² and (T5) holds on some tail, Proposition UP_ℝ does. Otherwise one of
(Δ1)–(Δ3) holds for this pair (Y, P). The last sentence: ⟨n_P, a⟩ ≡ 0 iff a ∈ ℂv_P identically. ∎

**The degenerate cases, compared with those after Proposition D2₀⁺.**
* *All μ_λ equal (coset fibres in the zero direction).* Cannot occur: only the full support Λ
  matters, and it is not collinear when W is not invariant under a one-dimensional subtorus (G-b).
  With ζ₁ ∉ ℂ·ℝ², ι_{ζ₁} is even injective on Λ. [P]
* *The fibre degenerating at the end of W′.* Harmless (remark after Proposition UP): the u-orders
  o_λ enter only through the slopes of the edge polynomial, at the scale |w|^θ = o(|w|). [P]
* *B = 0 at a multiple zero.* Does not arise: Lemma UP₂ needs no condition on the order of the zero
  or on the next terms, because k is free; at most μ − 1 values of k are excluded. [P]
* *W′ singular at P.* Does not arise: only the branch of W′ at P (its normalisation) is used. [P]
* *(Δ1) a(ζ₁) = 0.* Along a tail Σ_{k,i}, σ_{k,i} differs from the algebraic root σ⁰_{k,i} by an
  exponentially small amount, and σ⁰_{k,i} is a Puiseux series in w (proof of Lemma UP₂). So
  ⟨r*, Y_{k,i}⟩ = κ″_k w^{θ″_k}(1 + o(1)) for a rational θ″_k ≤ θ and κ″_k ≠ 0, or it tends to a
  limit Λ_∞(k). The proof of Proposition UP uses (T2) only through Re⟨r*, Y⟩ ≤ −c|w|^{θ″} and
  |Y| ≤ C|w|^θ (to get Re log U → −∞ and |log U| = o(|w|)), so it applies verbatim when
  θ″_k ∈ (0, 1): the sector {Re(κ″_ke^{iθ″_kφ}) < 0} has components of length π/θ″_k > π, and
  Lemma UP₃ applies. [P] What is left of (Δ1) is θ″_k ≤ 0 for every k: then u does not tend to 0
  along Σ_k, the quotient point e^{y′} tends to a point of W′ (if Re Λ_∞(k) < −M, within the chart
  at P), and the pinned mechanism of Proposition D2₀⁺ would be needed with the lattice index k as
  parameter. Not treated.
* *(Δ2) ζ₁ real up to a scalar.* Proposition UP_ℝ treats it under (T5); its failure is the closed
  condition of the remark after Proposition UP_ℝ (every crossing of the lines with the tropical
  surface of G(u, s_Π) tends to its 1-skeleton). The basic example satisfies (T5) for every k ≠ 0
  (Lemma UPB). Not treated when (T5) fails for every k.
* *(Δ3) all zeros at bad directions.* At a branch direction the cover X → Π_ℂ is ramified along
  a curve asymptotic to the direction, and Lemma UP₁ fails. The tails Σ_k still exist in the
  examples (the remark after Lemma UPB, and `GLOBAL_N4.md` §1.1), where they are found by hand;
  Propositions UP and UP_ℝ apply to any tail satisfying (T1)–(T4) or (T1)–(T3), (T5), wherever
  it comes from. A general treatment needs the expansion of y′ near a branch direction in the two
  monomial variables of an embedded resolution of the branch curve together with the line at
  infinity (Jung–Abhyankar), and the tails there. Not treated.

## 7. Numerical checks [N]

Scripts and outputs are in `num/` (`NAME_check.py`, `NAME_check.out`, produced by running
the script; mpmath, 40–60 digits).

* **`upbasic_check.py`** (Lemma UPB, Proposition UP_ℝ; X = {y₃ = y₁², y₄ = y₂²},
  W = {s₂ = s₁ + 2, s₄ = s₁ + s₃}, θ = 1/2, real zero direction ζ₁ = (1, 1)).
  * A. Puncture s₁ → ∞, tails Σ_k for k = ±1, ±2, ±5, both directions τ = sign(j), j up to ±640,
    with the pair predicted by (T5) (((0,0),(1,0)) if τk > 0, ((0,0),(0,1)) if τk < 0). Newton's
    method converges for all 48 targets; the equations of W hold to ≤ 5·10⁻²⁹; Re y₁ → +∞ (so
    ⟨r*, y′⟩ → −∞), |y′|/|z|^{1/2} stays in [1.02, 1.19], and the margin |Re(z₂ − z₁)| (the distance
    of the third term) grows like |k||j|^{1/2}, from 108 to 3815.
  * B. *Degenerate test*, k = 0, where (T5) fails: Newton from the (T5) predictions converges to
    points far from them (|Δt₁| up to 4.9) or not at all, so the chart of Proposition UP_ℝ does not
    describe them; from the third-order prediction t₁² − 2t₁ + log(4t₁) = 2πij (the two t²-terms
    cancel to order te^{−t}) it converges, with |t₁ − prediction| from 1.6·10⁻³ (j = 10) down to
    1.3·10⁻²⁰ (j = 640). So this degenerate tail still carries points, through the next order.
  * C. Puncture s₁ → 0, where f = √z₂ vanishes only at the branch direction [e₃] (case (Δ3)), on
    the explicit tail y₂ = log(2 + e^{y₁}) + 2πik (remark after Lemma UPB): points for k = 0, 1
    (j up to 2560) and for k = 2 once |j| ≥ 2·10⁴ (the threshold R_k grows like k⁴, as the pair
    dominates only once Re y₁ < Re y₂²); Re y₁ → −∞, |y′|/|z|^{1/2} → 1.
  * D. Count: all 480 pairs (k, j) ∈ [1, 8] × [5, 64] give a point within 1 of the prediction, and
    the 480 points are distinct (Proposition UPC's injectivity of (k, j) ↦ point).
* **`uphalf_check.py`** (Propositions UP and UPC at a non-real zero direction, θ = 1/2:
  X = {y₁² = (Mz)₁ + c₁, y₂² = (Mz)₂ + c₂}, M, c random complex, the same W, puncture s₁ → ∞). X is
  the graph of z = M^{−1}(y₁² − c₁, y₂² − c₂), so it is irreducible, free and not invariant under
  any translation (rotund by Proposition RS), with C = 4Π_ℂ and π(X) = ℂ². ζ₁ = M^{−1}(1, 1) is a
  simple zero direction of ⟨n, a⟩, not a complex multiple of a real vector; κ = −1.
  * All three edges of the triangle P_{ζ₁} have their edge direction in the good arc |φ| < π, as
    Lemma UP₃ and the sector of opening π/θ = 2π predict, and each carries points: for k = 0, 1, −2
    and |j| = 20 … 1280 Newton converges with residuals ≤ 10⁻³², |y₂ − y₁ − 2πik| → 0 and
    Re⟨r*, y′⟩ → −∞, except for small |j| at k ≠ 0 (no convergence, or convergence to another
    exponential point not on Σ_k).
  * |w/w⁰_j − 1| decays like |j|^{−1/2} at fixed k (from 0.10 to 0.011 for k = 0 on the first edge),
    and grows with |k| at fixed j: the offset is the sublinear term (e·ζ₂)wσ_k ≍ |k||w|^{1/2}.
  * For k = 5 the points appear only from |j| ≈ 80–320 on, and not up to |j| = 1280 on one edge:
    the threshold R_k ≍ (|k|/δ″)^{1/θ_n} of Lemma UP₂(d) and Proposition UPC.
  * Count: on one edge, k ∈ [−3, 3] and 10 ≤ |j| ≤ 40 give 149 distinct points in |y| ≤ 423;
    k ∈ [−6, 6] and |j| = 10, 12, …, 160 give 654 distinct points in |y| ≤ 1735. Every solution
    found is a distinct point, as the injectivity of (k, j) ↦ point predicts. The failures (68 and
    334) are the pairs below the threshold |j| ≳ R_k|ν_e|/2π. This sampling of the (k, j) grid
    illustrates the two indices; it is not a test of the exponent 1 + θ.
* **`unpinned_check.py`** (Proposition UP, θ = 2/3): X = {y₁³ = G₁(y), y₂³ = G₂(y)}, G_k random of
  degree ≤ 2, C = 9Π_ℂ, the same W, puncture s₂ → 0 (k = 0), at the two (non-real) zero directions
  of q₁, on the cube-root sheets with Re y₂ < 0. 11 of 12 targets converge, at |z| = 41 … 1555, with
  residuals ≤ 5·10⁻⁵⁷, |y′|/|z|^{2/3} ∈ [0.75, 1.01] and Re y₂ → −∞, Re y₃ → −∞ (the third term of
  the fibre is exponentially small, as in step 4 of Proposition UP).
