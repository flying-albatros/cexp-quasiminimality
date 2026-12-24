"""k = 2 < n/2: C = {Q1 = Q2 = Q3 = 0} in C^5 (complex quadrics; surface cone, degree 8, no real
points generically). Re C is 4-dimensional in R^5: no degree argument applies. Balanced 3-fans in R^5:
Bergman fan of a generic 3-space in (C^x)^5 (20 cones), and (tropical line) x (tropical plane), both
after random integer linear maps. Does Re C meet some 3-cone?  zeta = sum l_i r_i + i w, l in the
open simplex: 6 real equations, 7 unknowns."""
import numpy as np, itertools, sys
from scipy.optimize import least_squares
seed = int(sys.argv[1]); rng = np.random.default_rng(100 + seed)
Ss = [(lambda S: (S + S.T) / 2)(rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))) for _ in range(3)]
F = lambda z: np.concatenate([[(z @ S @ z).real for S in Ss], [(z @ S @ z).imag for S in Ss]])
def cone_hit(R, tries=120):
    for _ in range(tries):
        x0 = np.r_[rng.normal(size=3), rng.normal(size=5) * rng.choice([0.5, 1, 2, 5])]
        def f(x):
            l = np.exp(x[:3]); l = l / l.sum()            # open simplex
            return F(l @ R + 1j * x[3:])
        r = least_squares(f, x0)
        if np.linalg.norm(r.fun) < 1e-10 and np.exp(r.x[:3]).min() / np.exp(r.x[:3]).sum() > 1e-6:
            return True
    return False
E5 = list(np.eye(5)) + [-np.ones(5)]
berg = [(list(c)) for c in itertools.combinations(range(6), 3)]
t1 = [np.array([-1., 0]), np.array([0., -1]), np.array([1., 1])]
E3 = list(np.eye(3)) + [-np.ones(3)]
prod_rays = [np.r_[r, 0, 0, 0] for r in t1] + [np.r_[0, 0, r] for r in E3]
prod_cones = [[i, 3 + j, 3 + k] for i in range(3) for j, k in itertools.combinations(range(4), 2)]
miss = 0
for f in range(6):
    while True:
        M = rng.integers(-3, 4, size=(5, 5))
        if abs(np.linalg.det(M)) > 0.5: break
    rays, cones = ([M @ r for r in E5], berg) if f % 2 == 0 else ([M @ r for r in prod_rays], prod_cones)
    hit = any(cone_hit(np.array([rays[i] for i in c])) for c in cones)
    miss += (not hit)
    print(f"  seed {seed} fan {f} ({'Bergman' if f % 2 == 0 else 'line x plane'}): {'meets' if hit else 'MISSES'} Re C", flush=True)
print(f"n5 seed {seed}: fans missing Re C: {miss}/6")
