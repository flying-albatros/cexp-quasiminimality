# Real parts of complex cones vs. balanced fans (`LOW_PROJECTION.md` §7, `RI_DIM2.md`)

Python 3 with numpy and scipy. Run each script from this folder. Several of them load `cone.py`
or `ci.py` with `exec`, so they must stay together.

| Script | What it does | Result reported in the note |
|---|---|---|
| `cone.py` | Closed-form membership test v ∈ Re(C_X) for the quadric-in-a-hyperplane family; coverage and a coarse plane search | coverage 41–69% (first 6 trials) |
| `verify.py` | Brute-force least-squares check of `cone.py` | agreement on 300/300 random directions |
| `fine.py` | Re-checks the coarse "plane missing Re(C_X)" at 200 001 points | the plane does meet Re(C_X), in a 0.37% window (sampling artefact); 0/300 random planes miss |
| `fans.py` | 240 random balanced 2-fans (product of tropical lines, Bergman fan of a plane) against 4 quadric cones | 0/240 miss |
| `margin.py` | Adversarial optimisation of fans against a robust margin, then a 200 001-point check | optimised fans still meet Re(C_X) (margin ≈ −1) |
| `ci.py` | Two complex quadrics (`qq`, degree 4) or cubic + linear (`cl`, degree 3), with C ∩ C̄ = 0; coverage and random fans | qq: coverage 81–98%, 0/30 fans miss; cl: 0/20 fans miss |
| `recheck.py` | Wide search (|Im ζ| up to 100) for directions a quick search missed | cl: all found (coverage 100%, as Theorem OD predicts); qq: reported 1% and 9% missing. **The 9% was wrong**: least squares missed witnesses with |Im ζ| ≈ 60·|Re ζ|; exact slicing gives 0.5% (see `slice_vs_bruteforce.py`) |
| `n5.py` | Three complex quadrics in ℂ⁵ (k = 2 < n/2) against balanced 3-fans | 0/18 miss |

Usage: `python3 ci.py <seed> qq|cl`, `python3 recheck.py <seed> qq|cl`, `python3 n5.py <seed>`.

## Added for `RI_DIM2.md`

| Script | What it does | Result reported in the note |
|---|---|---|
| `linkcheck.py` | Lemmas B and L: the tropical cycle oriented against a plane P is closed; its linking number with S(P) equals the stable degree | boundary ≤ 3·10⁻¹⁴ at every ray; \|lk\| = deg_P exactly (6 fans) → `linkcheck.out` |
| `slice.py` | Exact great-circle slices of K = S(Re C) for C = {Q₁ = Q₂ = 0} ⊆ ℂ⁴: the lines P_ζ ∩ Q swept as the real hyperplanes through Q rotate; roots matched between steps | membership is independent of the plane chosen through x: 0 of 600 test points disagree |
| `slice_vs_bruteforce.py` | Slice membership vs. least squares on the `ci.py` two-quadric cones | 600/600 agree; coverage 99.0%, 100%, 99.5% → `slice_vs_bruteforce_*.out` |
| `witness.py` | Recovers explicit ζ ∈ C with Re ζ ∥ x from the slices and checks them independently | 12/12: \|Q_j\| ≤ 10⁻¹², direction error ≤ 10⁻¹⁴; \|Im ζ\| up to 63·\|Re ζ\| → `witness.out` |
| `convex_quadric.py` | Theorem C test, degree 2: components of S³ ∖ S(Re C) via a kNN graph with checked edges; hemisphere LP; antipodes; geodesic test of random pairs | 4 cones: 2 antipodal convex components each, 0/24 000 pairs fail → `convex_quadric_*.out` (seed 2 needs `1200000 80`) |
| `convex_twoquadrics.py` | Same for two complex quadrics (degree 4), using exact slices for membership and visibility | 3 cones (coverage 66–92%): 2 or 4 convex components in antipodal pairs, 0/3 188 pairs fail → `convex_twoquadrics_*.out` |

Usage: `python3 convex_quadric.py <seed> <N> <checks per edge>`,
`python3 convex_twoquadrics.py <seed> <imag scale> <N>` (seeds 5, 23 with scale 0.1, and seed 3
with scale 1.0, were used), `python3 slice_vs_bruteforce.py <seed>`, `python3 witness.py <seed>`.
