"""Test: are the connected components of S^3 minus S(Re C) convex (each inside an open hemisphere)?
C = {sum z^2 = 0, z4 = a.z'}, a = b + i c (quadric cone, k = 2, n = 4, degree 2)."""
import numpy as np, sys
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.optimize import linprog
seed = int(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 300000   # argv[3]: points checked per kNN edge
rng = np.random.default_rng(seed)
b, c = rng.normal(size=3), rng.normal(size=3) * rng.uniform(0.05, 1.5)
B, C = b, c
def margin(Vs):
    Vs = Vs / np.linalg.norm(Vs, axis=1)[:, None]
    vp, v4 = Vs[:, :3], Vs[:, 3]
    n1 = np.broadcast_to(C, vp.shape); d1 = vp @ B - v4
    n2 = vp + v4[:, None] * B;          d2 = -v4 * (vp @ C)
    dirn = np.cross(n1, n2); nd = np.linalg.norm(dirn, axis=1)
    out = np.full(len(Vs), -1.0)          # degenerate -> treat as "in K" (conservative)
    ok = nd > 1e-12
    dirn = dirn[ok] / nd[ok, None]
    Nm = np.stack([n1[ok], n2[ok]], axis=1)
    G = Nm @ np.transpose(Nm, (0, 2, 1))
    rhs = np.stack([d1[ok], d2[ok]], axis=1)[:, :, None]
    w0 = (np.transpose(Nm, (0, 2, 1)) @ np.linalg.solve(G, rhs))[:, :, 0]
    cv = vp[ok] @ C
    A2 = 1 + (dirn @ B) ** 2
    A1 = 2 * np.sum(w0 * dirn, axis=1) + 2 * (cv + w0 @ B) * (dirn @ B)
    A0 = np.sum(w0 * w0, axis=1) + (cv + w0 @ B) ** 2 - 1.0
    out[ok] = A0 - A1 ** 2 / (4 * A2)
    return out
X = rng.normal(size=(N, 4)); X /= np.linalg.norm(X, axis=1)[:, None]
m = margin(X); U = X[m > 0]
print(f"seed {seed}: |c|={np.linalg.norm(c):.2f}  coverage of S^3 by Re C = {np.mean(m <= 0):.3f}; complement points {len(U)}", flush=True)
tree = cKDTree(U); d, idx = tree.query(U, k=10)
I = np.repeat(np.arange(len(U)), 9); J = idx[:, 1:].ravel()
# validate edges: margin > 0 at 8 interior points of the chord (short, so chord ~ geodesic)
s = np.linspace(0, 1, int(sys.argv[3]) if len(sys.argv) > 3 else 10)[1:-1]
ok = np.ones(len(I), bool)
for t in s:
    ok &= margin((1 - t) * U[I] + t * U[J]) > 0
A = coo_matrix((np.ones(ok.sum()), (I[ok], J[ok])), shape=(len(U), len(U)))
ncomp, lab = connected_components(A, directed=False)
sizes = np.bincount(lab); order = np.argsort(-sizes)
big = [l for l in order if sizes[l] > 0.01 * len(U)]
print(f"  components with >1% of complement points: {len(big)}, sizes {[int(sizes[l]) for l in big]} (of {len(U)})", flush=True)
for l in big:
    P = U[lab == l]
    # hemisphere test: find e with <x,e> >= t for all x, maximise t (LP on a subsample)
    sub = P[rng.choice(len(P), min(len(P), 4000), replace=False)]
    res = linprog(c=np.r_[np.zeros(4), -1], A_ub=np.c_[-sub, np.ones(len(sub))], b_ub=np.zeros(len(sub)),
                  bounds=[(-1, 1)] * 4 + [(None, 1)])
    t_hemi = -res.fun if res.success else np.nan
    # antipodal test: is -x in the same component for points x?
    _, ia = tree.query(-P[:2000], k=1)
    anti_same = np.mean(lab[ia] == l)
    # convexity test: random pairs, geodesic must avoid K
    viol = 0; tot = 0; worst = np.inf
    for _ in range(3000):
        x, y = P[rng.integers(len(P))], P[rng.integers(len(P))]
        if x @ y < -0.98: continue
        tt = np.linspace(0, 1, 600)[:, None]
        G = (1 - tt) * x + tt * y
        mm = margin(G); tot += 1
        if mm.min() <= 0: viol += 1
        worst = min(worst, mm.min())
    print(f"  comp size {len(P)}: hemisphere margin t = {t_hemi:.4f} (>0: inside an open hemisphere); "
          f"antipodes in same component: {anti_same:.3f}; geodesic pairs hitting K: {viol}/{tot}", flush=True)
