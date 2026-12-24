"""C = {Q1 = Q2 = 0} in C^4, Q1 = sum z^2 (no real points), Q2 random complex: degree 4, and
C ∩ conj(C) = {0} for generic Q2. Direct tests by least squares (no closed forms):
 (a) coverage: for random unit v, is there w in R^4 with Q1(v+iw) = Q2(v+iw) = 0 ?
 (b) for balanced 2-fans: is there zeta in C, zeta != 0, with Re(zeta) in some 2-cone?"""
import numpy as np, itertools, sys
from scipy.optimize import least_squares
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
kind = sys.argv[2] if len(sys.argv) > 2 else 'qq'
rng = np.random.default_rng(seed)
sym = lambda: (lambda S: (S + S.T) / 2)(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))
if kind == 'qq':                      # two complex quadrics: degree 4 (even)
    S1, S2 = sym(), sym()
    Q1 = lambda z: np.einsum('...i,ij,...j->...', z, S1, z)
    Q2 = lambda z: np.einsum('...i,ij,...j->...', z, S2, z)
    Q1b = lambda z: np.einsum('...i,ij,...j->...', z, S1.conj(), z)
    Q2b = lambda z: np.einsum('...i,ij,...j->...', z, S2.conj(), z)
else:                                 # complex cubic + complex linear form: degree 3 (odd)
    T = rng.normal(size=(4, 4, 4)) + 1j * rng.normal(size=(4, 4, 4)); l = rng.normal(size=4) + 1j * rng.normal(size=4)
    Q1 = lambda z: np.einsum('...i,...j,...k,ijk->...', z, z, z, T)
    Q2 = lambda z: z @ l
    Q1b = lambda z: np.einsum('...i,...j,...k,ijk->...', z, z, z, T.conj())
    Q2b = lambda z: z @ l.conj()
def F(z): q = np.array([Q1(z), Q2(z)]); return np.concatenate([q.real, q.imag])
# C ∩ conj(C) = {0}?  minimise |Q1|+|Q2|+|conj Q2| over unit z
def cc(x):
    z = x[:4] + 1j * x[4:]; z = z / np.linalg.norm(z)
    return np.array([abs(Q1(z)), abs(Q2(z)), abs(Q1b(z)), abs(Q2b(z))])
m_cc = min(np.linalg.norm(least_squares(cc, rng.normal(size=8)).fun) for _ in range(200))
def in_A(v, tries=40):
    for _ in range(tries):
        r = least_squares(lambda w: F(v + 1j * w), rng.normal(size=4) * rng.choice([0.5, 1, 2]))
        if np.linalg.norm(r.fun) < 1e-10: return True
    return False
V = rng.normal(size=(400, 4)); V /= np.linalg.norm(V, axis=1)[:, None]
cov = np.mean([in_A(v) for v in V])
print(f"{kind} seed {seed}: min over unit z of |(Q1,Q2,Q1bar,Q2bar)| = {m_cc:.3f} (C∩conj C = 0 if > 0); coverage of S^3 by Re C: {cov:.2f}", flush=True)
def cone_hit(ra, rb, tries=150):
    """least squares in (s, w): zeta = (1-s) ra + s rb + i w, with s in (0,1); 4 eqs, 5 unknowns"""
    best = np.inf
    for _ in range(tries):
        x0 = np.r_[rng.uniform(0.02, 0.98), rng.normal(size=4) * rng.choice([0.5, 1, 2])]
        r = least_squares(lambda x: F((1 - x[0]) * ra + x[0] * rb + 1j * x[1:]), x0,
                          bounds=([1e-6] + [-np.inf] * 4, [1 - 1e-6] + [np.inf] * 4))
        best = min(best, np.linalg.norm(r.fun))
        if best < 1e-10: return True, best
    return False, best
r1 = [np.array([-1., 0]), np.array([0., -1]), np.array([1., 1])]
prod_rays = [np.r_[r, 0, 0] for r in r1] + [np.r_[0, 0, r] for r in r1]
prod_cones = [(i, j) for i in range(3) for j in range(3, 6)]
E = list(np.eye(4)) + [-np.ones(4)]
berg_cones = list(itertools.combinations(range(5), 2))
misses = 0
for f in range(10):
    while True:
        M = rng.integers(-4, 5, size=(4, 4))
        if abs(np.linalg.det(M)) > 0.5: break
    rays, cones = ([M @ r for r in prod_rays], prod_cones) if f % 2 == 0 else ([M @ r for r in E], berg_cones)
    res = [cone_hit(rays[i], rays[j]) for (i, j) in cones]
    hit = any(h for h, _ in res)
    if not hit:
        misses += 1
        print(f"   fan {f}: NO cone hit; residual minima per cone: {[round(b, 4) for _, b in res]}", flush=True)
print(f"{kind} seed {seed}: fans missing Re C: {misses}/10", flush=True)
