# Real parts of complex cones vs. balanced fans (`LOW_PROJECTION.md` §7)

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
| `recheck.py` | Wide search (|Im ζ| up to 100) for directions a quick search missed | cl: all found (coverage 100%, as Theorem OD predicts); qq: 1% and 9% genuinely missing |
| `n5.py` | Three complex quadrics in ℂ⁵ (k = 2 < n/2) against balanced 3-fans | 0/18 miss |

Usage: `python3 ci.py <seed> qq|cl`, `python3 recheck.py <seed> qq|cl`, `python3 n5.py <seed>`.
