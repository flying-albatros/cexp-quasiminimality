# Lemma G for N = 2: uniform toroidal asymptotics at infinity, written out

**Status, stated plainly.** This note writes out the proof of Lemma G of `BADPOINT.md` §2,
which was previously only sketched. I believe the argument below is complete at the level of
detail usual in a paper. It is standard toroidal geometry: a toric partial compactification,
Abhyankar's lemma with parameters, and Newton polyhedra. It is **not machine-checked**, and
nobody but me has read it. Section 7 says how it plugs into the Lean files, and §8 lists what
I regard as the remaining risks.

It also records two corrections to `BADPOINT.md` found while writing this:
* the coefficients on a wall live on a finite cover of the h-annulus, not on the annulus itself;
* the "basis switch" of §3(c) does not change F (it multiplies F by q). It only changes which
  monomial one calls the dominant one. The argument survives; see §6.

---

## 0. Setting

* The parameter space is P = (z, Z) ∈ ℂ^{2n}, and P(t) = (λ(t), e^{λ(t)}). By Wilkie's (15),
  P(t) is algebraically independent over E₀ for **every** t ∈ [0, 1].
* The system f(P, W, E) = 0 consists of f₁, f₂ ∈ E₀[P, W, E]. After an integral change of
  basis of Λ, write the coordinates as (x, y) and E = (E₁, E₂) with E₁ = e^x, E₂ = e^y.
* 𝒴 is the irreducible component of {f = 0} that contains the path. It is unique and does
  not change along the path, because the path consists of smooth points of the fibres: the
  2×4 Jacobian has rank 2 there.
* 𝒴_P is the fibre over P. By genericity, the components of 𝒴_{P(t)} are the specialisations
  of the components over the generic point η, for every t.
* As in `BADPOINT.md` §0, assume π : 𝒴_P → 𝔸²_{(x, E₁)} is dominant. It is then generically
  finite of degree d, and y and E₂ are algebraic over ℂ(x, E₁).

## 1. Spreading out, and why genericity gives uniformity in t

Every construction below is algebraic over the generic point η. A finite number of
polynomial conditions on P cuts out where it degenerates. Precisely, there is a nonzero
Θ ∈ E₀[P] such that all the data below vary **analytically and without collision** over
U = {Θ ≠ 0}:
* the fan Σ;
* the excluded points b_j(P);
* the ramification indices e;
* the non-vanishing of finitely many leading coefficients.

Since P(r) is generic, Θ(P(r)) ≠ 0. Fix a compact ball B ∋ P(r) inside U. Then P(t) ∈ B for
t ∈ [r − η₀, r]. **Every analytic statement below holds uniformly for P ∈ B**, with
coefficients holomorphic in P. This is the only use of genericity in Lemma G.

## 2. The toric partial compactification at x = ∞

Put u = 1/x and T = (ℂ*)² with coordinates (u, E₁). For |x| ≥ R we are in
{0 < |u| ≤ 1/R} ⊂ T.

* The cocharacter (a, b) ∈ ℤ² is the curve s ↦ (s^a, s^b) as s → 0. Along it,
  |E₁| = |u|^{b/a} = |x|^{−b/a}. So for a > 0 it describes approach to x = ∞ with
  **slope** s = −b/a, in the sense of `BADPOINT.md`.
* The two rays (0, ±1) describe E₁ → 0 or E₁ → ∞ at bounded x.
* A fan Σ with support {a ≥ 0} gives a toric variety X_Σ ⊃ T. The closure of
  {|u| ≤ 1/R} in X_Σ is **compact**, because its tropicalisation {log|u| ≤ −log R} has
  recession cone {a ≥ 0} = |Σ|.

**Walls.** A ray ρ = (a, b) with a > 0, primitive, gives a boundary divisor D_ρ. Its open
orbit O_ρ ≅ ℂ* has coordinate the character

  h_ρ = χ^m,  m ⊥ ρ primitive,  i.e.  h_ρ = x^{k} E₁^{l} with (k, l) = ±(−b, −a), so l ≠ 0.

The size of h_ρ is |x|^{k + l s}, which equals 1 exactly at slope s = −b/a. This is the wall
unit of `BADPOINT.md`, and the slope-0 wall h = E₁ is the ray (1, 0). The integer exponents
(k, l) are exactly the data of `CexpQM/Assembly.lean`.

**Corners.** A 2-dimensional cone σ = ⟨ρ₁, ρ₂⟩ gives a torus-fixed point p_σ. Subdividing,
we may assume every cone is **regular**. Then near p_σ there are coordinates (v₁, v₂), the
dual-basis characters, so v_i = x^{α_i}E₁^{β_i} with integer exponents. In them, p_σ is the
origin, and D_{ρ₁}, D_{ρ₂} are {v₁ = 0} and {v₂ = 0}.

**Interior of a wall.** Near a point of O_ρ there are coordinates (h, v). Here h = h_ρ, and v
is a character with ⟨ρ, v⟩ = 1, vanishing on D_ρ. For h in a compact subset of ℂ*, |v| → 0 as
|x| → ∞.

## 3. The bad curve, and the choice of the fan

There is a nonempty Zariski-open V ⊂ 𝔸²_{(x,E₁)}, defined over E₀(P), over which:
* π is **finite étale**;
* the leading coefficients of the minimal polynomials of y and E₂ over ℂ[x, E₁] do not vanish.

Let Δ ⊃ 𝔸² ∖ V be a curve defined over E₀(P). Δ contains the branch locus, the locus where π
fails to be finite, and the polar loci of y and E₂.

Each branch of Δ at infinity in T has a tropical direction (a, b) ∈ ℤ². These are the
exponents of its Puiseux parametrisation u ~ c₁s^a, E₁ ~ c₂s^b. There are finitely many.

**Choice of Σ (first step).** Σ contains every such direction with a > 0. Then the closure Δ̄
of Δ in X_Σ meets the boundary near x = ∞ only in the open orbits O_ρ (a > 0), at finitely
many points. In particular Δ̄ passes through no corner p_σ with σ ⊂ {a > 0}.
* Branches with a = 0 meet D_{(0,±1)} at points u = c ≠ 0, so |x| = 1/|c|. Taking
  R > max 1/|c| removes them.
* The corners p_σ with σ ∋ (0, ±1) lie on {u = 0}. Δ̄ avoids them too, because a branch through
  such a corner would have a tropical direction inside σ, hence a > 0, and such directions are
  rays of Σ.

**Excluded points (first kind).** These are the points of Δ̄ ∩ O_ρ, written in the coordinate h_ρ:
b_{ρ,1}(P), …, b_{ρ,N_ρ}(P) ∈ ℂ*. By §1 they are holomorphic in P ∈ B and pairwise distinct.

## 4. Local structure: Abhyankar's lemma with parameters

**Corner charts.** Fix a regular cone σ and ρ₀ > 0 small. Put
Q_σ = {|v₁| < 2ρ₀, |v₂| < 2ρ₀} × B. Since Δ̄ ∌ p_σ for every P ∈ B, and Δ̄ is closed, we may
take ρ₀ so small that Δ̄ ∩ Q_σ = ∅. Then π is finite étale over

  Q_σ* = (punctured bidisc) × B,  with π₁(Q_σ*) = ℤ².

Every connected finite cover of Q_σ* is a Kummer cover, dominated by (w₁, w₂) ↦ (w₁^e, w₂^e)
for some e. So each branch of y over Q_σ* is a holomorphic function of (w₁, w₂, P) on
(punctured bidisc) × B.

It is **meromorphic** along w₁w₂ = 0. The minimal polynomial of y has coefficients that are
Laurent polynomials in v. Its leading coefficient is a unit times a monomial, after
monomialising it (§5). So |y| ≤ C|v|^{−M}, and Riemann's extension theorem applies. Hence

  y = Σ_{i, j ≥ −J} c_{ij}(P) v₁^{i/e} v₂^{j/e},   convergent for |v_i| < 2ρ₀, P ∈ B,

with c_{ij} holomorphic in P. The same holds for E₂. Since v₁, v₂ are monomials in x and E₁,
this is a **generalised Puiseux series Σ c_{α,ν} x^α E₁^ν**, as claimed in `BADPOINT.md`.

**Wall charts.** Fix a wall ρ and δ > 0. Let K_ρ = {ρ₀ ≤ |h| ≤ 1/ρ₀} minus the open δ-discs
around the b_{ρ,j}(P(r)). For t near r, the moving points b_{ρ,j}(P(t)) stay within δ/2 of
b_{ρ,j}(P(r)).

Cover K_ρ by finitely many discs D_i whose doubles avoid the excluded points. Over each
(2D_i) × {0 < |v| < ρ₁} × B, the map π is finite étale, and π₁ = ℤ. Hence

  y = Σ_{j ≥ −J} c_j(h, P) v^{j/e},   c_j holomorphic on 2D_i × B.

By compactness, ρ₁ can be chosen for all i at once.

The c_j are **algebraic in h**. Over the field ℂ(P)(h), the element y is algebraic over
ℂ(P)(h)(v), because ℂ(x, E₁) = ℂ(h, v). Newton–Puiseux in v over a field of characteristic 0
puts all coefficients in one finite extension of ℂ(P)(h). The analytic expansion agrees with
the algebraic one on each D_i.

So the c_j are meromorphic functions on a compact Riemann surface Σ_ρ → ℙ¹_h. Over K_ρ they are
multivalued only through the monodromy of Σ_ρ. This is the correction to `BADPOINT.md`: there,
c_α was described as analytic on the annulus minus discs. It is analytic on the corresponding
finite cover. Nothing in the Speed Lemma uses single-valuedness: the residue argument in
`LOCKING.md` is already phrased on Σ_ρ.

**Covering.** Fix ρ₀, δ, ρ₁ as above. Then there is R such that the set {|x| ≥ R} is covered by
three kinds of region:
* the corner charts {|v₁|, |v₂| < 2ρ₀} with σ ⊂ {a ≥ 0};
* the wall charts {h ∈ K_ρ, |v| < ρ₁};
* the **excluded discs** {|h_ρ − b| < δ, |v| < ρ₁}.

This follows from compactness of the closure of {|u| ≤ 1/R} in X_Σ, as R → ∞. Near a wall, a
point is either near a corner (|h| < 2ρ₀ or > 1/(2ρ₀)), or has h ∈ K_ρ, or lies in an
excluded disc.

## 5. Monomialisation of the leading terms (second refinement of Σ)

The Speed Lemma needs more than convergence. It needs, in each chart, one **dominant term with a
unit cofactor**, for the finitely many series
* F₀ := the series part of F = A − log B, see §6;
* 𝔡F₀, where 𝔡 = x·d/dx along E₁ = e^x;
* the leading coefficients of the minimal polynomials, used in §4.

Note that 𝔡 maps convergent Laurent–Puiseux series in v^{1/e} to series of the same kind. This is
because 𝔡(x^αE₁^ν) = (α + νx)x^αE₁^ν, and x = u^{−1} is itself a monomial.

**Lemma (toric monomialisation).** Let g be a nonzero convergent Laurent–Puiseux series at a
regular corner, and let Γ₊(g) = conv(supp g) + ℝ²₊ be its Newton polyhedron. Subdivide σ by the
normal fan of Γ₊(g), then regularise. At each new corner, g = c·w^{m}·U(w) with c ≠ 0, U
convergent and U(0) = 1. Here m is the vertex of Γ₊(g) selected by the new cone. On each new
wall, g = w^{m}·(φ(h) + O(|v|^{1/e})), where the **initial form** φ is a Laurent polynomial in
h, the sum over the corresponding edge.

*Proof.* Let A be the matrix of the new cone's generators, and substitute w = w'^{A}. Every
exponent m' of g satisfies ⟨a_i, m'⟩ ≥ ⟨a_i, m⟩ for both generators a_i. So
g = w'^{Am}·g̃(w'), where g̃ is a convergent power series with g̃(0) = coefficient of m ≠ 0. On
a ray, the exponents on the selected edge give the initial form. ∎

Apply this to the finitely many series above, in every corner chart. The number of new rays is
finite, and each is a new wall with a unit h = x^kE₁^l, l ≠ 0.

**Excluded points (second kind).** These are the zeros in ℂ* of the initial forms on all walls,
old and new, of the series above. On the original walls, they include the zeros of the leading
coefficients C_β(h) and of the leading coefficient of 𝔡F in the wall expansion. These are the
"virtual walls" and "zeros of leading coefficients" of `BADPOINT.md`.

By §1, all of these points are holomorphic in P ∈ B and pairwise distinct. Points on
different walls are distinguished by slope. This is the hypothesis `hwall` of
`not_tendsto_of_linear_speed_off_walls`.

## 6. Statement proved, and the corrections to `BADPOINT.md` §3

**Lemma G (proved form).** There are:
* finitely many walls, given by primitive (k, l) ∈ ℤ² with l ≠ 0 and distinct slopes;
* on each wall, finitely many excluded points b ≠ 0;
* constants ρ₀, ρ₁, R, η₀, depending on δ.

These are such that, for t ∈ [r − η₀, r) and every x with |x| ≥ R outside all excluded discs
{|x^kE₁^l − b| < δ}, x lies in a corner chart or a wall chart of §4. In that chart:
* **corner:** F₀ = c·m*·U and 𝔡F₀ = c′·M·U′, with c, c′ ≠ 0 holomorphic in P, |U − 1|, |U′ − 1| ≤ 1/2,
  and m*, M monomials;
* **wall:** F₀ = Σ_{α ≤ β} C_α(h, P) x^α, and similarly for 𝔡F₀. The coefficients are
  algebraic in h (on Σ_ρ) and holomorphic in P. The coefficients that are not identically zero
  are bounded away from 0 on K_ρ × B.

**What F₀ is.** On a chart, B = b·(monomial)·U_B with U_B a unit. So
log B = ν_B·x + δ_B·log x + log b + log U_B, with ν_B, δ_B ∈ ℚ, because the exponents of the
monomial are rational. Therefore

  F = A − log B = F₀ − δ_B log x − const,   F₀ := A − ν_B x − log U_B,

where F₀ is a convergent Laurent–Puiseux series.

**Correction about §3(c).** For y′ = q(y − ν x) we have A′ = q(A − νx) and
log B′ = q(log B − νx), so **F′ = qF**. The switch therefore does not produce a new equation.
What it does is identify the dominant monomial of F₀, as follows.
* By property 1, y′ → ∞ along the path.
* A′ = qF₀ + q log U_B differs from qF₀ by a bounded term.
* So the dominant monomial m* of F₀ in a chart visited by the path at late times is
  **nonconstant, with |m*| → ∞ along the path**. This is exactly the input that the shift lemma
  needs: p* ≠ 0 in `CexpQM.shift_lemma`.

On the path F itself is constant (it lies in 2πiℤ). So m* may grow only as fast as δ_B·log x
allows. This is harmless: the Speed Lemma compares F_t and 𝔡F with |m*|, not with |F|.

**Speed in a corner chart.** F_t = ∂_t F₀ − ∂_t log b. The first term has support in supp F₀
with holomorphic coefficients, and the second is bounded, so |F_t| ≤ C|m*|. The shift lemma, applied at weights in the open cone, together with the
monomialisation of 𝔡F₀, gives |M| ≥ |m*| on the chart. Hence

  |𝔡F| ≥ |𝔡F₀| − |δ_B| ≥ (|c′|/2)|M| − |δ_B| ≥ c|m*|,   once |m*| is large,

and `CexpQM.speed_of_domination` gives |x′| ≤ C|x|.

**Speed in a wall chart.** This is `BADPOINT.md` §3(b) and Lemma L of `LOCKING.md`, with β the top
exponent of F₀ (β > 0 by the previous paragraph). The case analysis uses only:
* that the C_α are algebraic on Σ_ρ;
* the log-transcendence lemma (`CexpQM.eq_zero_of_algebraic_affine_log`) for β ≠ 1;
* the residue computation on Σ_ρ for β = 1.

The zeros of the resulting leading coefficient of 𝔡F are excluded points of the second kind.

## 7. How this plugs into the machine-checked part

| Statement | Where |
|---|---|
| Linear speed ⇒ no escape | `CexpQM/Speed.lean` |
| Shift lemma (corner-chart algebra), speed from domination | `CexpQM/ShiftLemma.lean` |
| Log-transcendence (wall case β ≠ 1) | `CexpQM/LogTranscendence.lean` |
| Linear speed off finitely many excluded points on finitely many walls ⇒ no escape | `CexpQM/Assembly.lean`, `not_tendsto_of_linear_speed_off_walls` |

The Assembly theorem takes as hypotheses:
* finitely many (k_p, l_p, b_p) with l_p ≠ 0, b_p ≠ 0;
* distinct points lie on walls of different slope, or on the same wall with different values;
* linear speed when |x| ≥ R and all |x^{k_p}e^{l_p x} − b_p| ≥ δ.

§§3–6 produce exactly these data, with b_p := b_p(P(r)). The moving points b_p(P(t)) are
absorbed by doubling δ.

The non-formal inputs are therefore:
* this note (Lemma G);
* the case analysis of the wall charts, which is a few lines of algebra plus the residue
  theorem;
* Steps 1–3 of `N2_WACP.md` (property 1).

## 8. Remaining risks

1. **Regularity of the fan and Kummer covers with parameters.** These are standard, but I
   have not checked every detail of "π₁ = ℤ² ⇒ Kummer" in the presence of the parameter ball B.
   B is contractible, so π₁ does not change, and the covering is then a product.
2. **Meromorphy at the boundary.** This relies on monomialising the leading coefficient of
   the minimal polynomial before bounding |y|. That coefficient is in the list of §5.
3. **Property 1** (Steps 1–3 of `N2_WACP.md`) remains the least checked part of the whole N = 2
   chain. It depends on the exact form of Wilkie's (A)/(B) lemma and on the genericity
   notions of his paper.
4. The wall case analysis (`BADPOINT.md` §3(b)) has now been done twice by hand, but not by a
   second person.
