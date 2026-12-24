"""Convexity of the components of S^3 minus K, K = S(Re C), C = two complex quadrics (degree 4, elliptic
curve Z, C ∩ conj C = 0), using exact great-circle slices for membership and for visibility edges."""
import numpy as np, sys, time
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.optimize import linprog
from slice import *
seed = int(sys.argv[1]); eps = float(sys.argv[2]); N = int(sys.argv[3])
rng = np.random.default_rng(1000 + seed)
S1, S2 = make_cone(rng)
S1 = S1.real + 1j * eps * S1.imag; S2 = S2.real + 1j * eps * S2.imag
X = rng.normal(size=(N, 4)); X /= np.linalg.norm(X, axis=1)[:, None]
t0 = time.time()
inK = np.array([member(S1, S2, x, rng, T=3000, tol=1e-9) for x in X])
# frame-independence check on the non-members (a different plane through x must give the same answer)
U = X[~inK]
recheck = np.array([member(S1, S2, x, rng, T=6000, tol=1e-9) for x in U[:300]])
print(f"seed {seed}: coverage {inK.mean():.3f}; non-members re-tested with another plane and finer sweep: "
      f"{recheck.sum()} of {len(recheck)} flip to member  ({time.time()-t0:.0f}s)", flush=True)
tree = cKDTree(U); d, idx = tree.query(U, k=9)
I, J = [], []
for i in range(len(U)):
    for j in idx[i, 1:]:
        if j > i and visible(S1, S2, U[i], U[j], T=3000): I.append(i); J.append(j)
A = coo_matrix((np.ones(len(I)), (I, J)), shape=(len(U), len(U)))
nc, lab = connected_components(A, directed=False)
sizes = np.bincount(lab); order = np.argsort(-sizes)
print(f"  visibility graph: {len(I)} edges; components (sizes): {[int(sizes[l]) for l in order[:8]]}  ({time.time()-t0:.0f}s)", flush=True)
for l in order[:4]:
    P = U[lab == l]
    if len(P) < 20: break
    res = linprog(c=np.r_[np.zeros(4), -1], A_ub=np.c_[-P, np.ones(len(P))], b_ub=np.zeros(len(P)),
                  bounds=[(-1, 1)] * 4 + [(None, 1)])
    _, ia = tree.query(-P, k=1); anti = np.mean(lab[ia] == l)
    viol = tot = 0
    for _ in range(400):
        x, y = P[rng.integers(len(P))], P[rng.integers(len(P))]
        if x @ y < -0.98 or x @ y > 0.9999: continue
        tot += 1; viol += (not visible(S1, S2, x, y, T=4000))
    print(f"  component of {len(P)} pts: hemisphere margin {(-res.fun if res.success else np.nan):.4f}; "
          f"nearest-antipode in same component {anti:.2f}; random pairs NOT mutually visible: {viol}/{tot}", flush=True)
