import numpy as np, sys
from scipy.optimize import least_squares
from slice import *
rng = np.random.default_rng(int(sys.argv[1]))
S1, S2 = make_cone(rng)          # same cones as ci.py qq <seed>
F = lambda z: np.concatenate([[(z @ S1 @ z).real, (z @ S2 @ z).real], [(z @ S1 @ z).imag, (z @ S2 @ z).imag]])
def brute(v):
    for sc in [0.5, 1, 2, 5, 10, 30]:
        for _ in range(30):
            r = least_squares(lambda w: F(v + 1j * w) / (1 + np.linalg.norm(w)) ** 2, rng.normal(size=4) * sc)
            if np.linalg.norm(F(v + 1j * r.x)) < 1e-9 * (1 + np.linalg.norm(r.x)) ** 2: return True
    return False
n = 200; A = []; Bv = []
for i in range(n):
    v = rng.normal(size=4); v /= np.linalg.norm(v)
    A.append(member(S1, S2, v, rng, T=4000, tol=1e-9)); Bv.append(brute(v))
A, Bv = np.array(A), np.array(Bv)
print(f"ci.py qq seed {sys.argv[1]}: slice coverage {A.mean():.3f}; brute-force coverage {Bv.mean():.3f}; "
      f"brute finds a witness where slice says no: {np.sum(Bv & ~A)}; slice yes, brute none: {np.sum(A & ~Bv)}")
