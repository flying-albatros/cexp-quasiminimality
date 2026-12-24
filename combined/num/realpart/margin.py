import numpy as np, itertools
rng = np.random.default_rng(3)
# reproduce quadric 3 of fans.py (coverage 0.06)
exec(open('cone.py').read().split("rng = np.random.default_rng(1)")[0])
for qa in range(4):
    b, c = rng.normal(size=3), rng.normal(size=3) * rng.uniform(0.05, 1)
    V = rng.normal(size=(4000, 4)); V /= np.linalg.norm(V, axis=1)[:, None]
    _ = [in_A(v, b, c) for v in V]
    for f in range(60):
        while True:
            M = rng.integers(-4, 5, size=(4, 4))
            if abs(np.linalg.det(M)) > 0.5: break
B, C = b, c

def margin(Vs):
    """m(v) = min over the solution line of (|w|^2 - |v|^2)/|v|^2 ; v in Re C_X  iff  m <= 0.
    Vs: (N,4). Fully vectorised; degenerate (parallel normals) handled by treating as consistent plane."""
    Vs = Vs / np.linalg.norm(Vs, axis=1)[:, None]
    vp, v4 = Vs[:, :3], Vs[:, 3]
    n1 = np.broadcast_to(C, vp.shape); d1 = vp @ B - v4
    n2 = vp + v4[:, None] * B;          d2 = -v4 * (vp @ C)
    dirn = np.cross(n1, n2); nd = np.linalg.norm(dirn, axis=1)
    out = np.full(len(Vs), np.inf)
    ok = nd > 1e-12
    dirn = dirn[ok] / nd[ok, None]
    # particular solution: minimum-norm solution of the 2x3 system
    N = np.stack([n1[ok], n2[ok]], axis=1)                       # (m,2,3)
    G = N @ np.transpose(N, (0, 2, 1))                            # (m,2,2)
    rhs = np.stack([d1[ok], d2[ok]], axis=1)[:, :, None]
    w0 = (np.transpose(N, (0, 2, 1)) @ np.linalg.solve(G, rhs))[:, :, 0]
    cv = vp[ok] @ C
    A2 = 1 + (dirn @ B) ** 2
    A1 = 2 * np.sum(w0 * dirn, axis=1) + 2 * (cv + w0 @ B) * (dirn @ B)
    A0 = np.sum(w0 * w0, axis=1) + (cv + w0 @ B) ** 2 - 1.0
    out[ok] = A0 - A1 ** 2 / (4 * A2)
    return out

r1 = [np.array([-1., 0]), np.array([0., -1]), np.array([1., 1])]
prod_rays = np.array([np.r_[r, 0, 0] for r in r1] + [np.r_[0, 0, r] for r in r1])
prod_cones = [(i, j) for i in range(3) for j in range(3, 6)]
E = np.array(list(np.eye(4)) + [-np.ones(4)])
berg_cones = list(itertools.combinations(range(5), 2))
def fan_points(M, rays, cones, n):
    s = np.linspace(1e-4, 1 - 1e-4, n)[:, None]
    R = rays @ M.T
    return np.concatenate([(1 - s) * R[i] + s * R[j] for (i, j) in cones])
def score(M, rays, cones, n):
    return margin(fan_points(M, rays, cones, n)).min()        # want > 0 (fan misses Re C_X)
# validate margin against in_A
Vt = rng.normal(size=(3000, 4)); mt = margin(Vt)
agree = np.mean([(mt[i] <= 0) == ((lambda d: d is not None and d >= 0)(in_A(Vt[i] / np.linalg.norm(Vt[i]), B, C))) for i in range(3000)])
print(f"margin vs in_A agreement: {agree:.4f}")
for kind, rays, cones in [('product of tropical lines', prod_rays, prod_cones), ('Bergman fan', E, berg_cones)]:
    best = (-np.inf, None)
    for restart in range(30):
        M = rng.normal(size=(4, 4)); f = score(M, rays, cones, 400); step = 0.4
        for it in range(1500):
            M2 = M + step * rng.normal(size=(4, 4))
            if abs(np.linalg.det(M2)) < 1e-2: continue
            f2 = score(M2, rays, cones, 400)
            if f2 >= f: M, f = M2, f2
            if it % 300 == 299: step *= 0.6
        if f > best[0]: best = (f, M)
    f, M = best
    fine = score(M, rays, cones, 200001)
    print(f"{kind}: best min-margin over fan (400 pts/cone) = {f:.4g}; fine (200001 pts/cone) = {fine:.4g}  "
          f"-> {'FAN AVOIDS Re C_X' if fine > 0 else 'fan still meets Re C_X'}", flush=True)
    np.save(f'adv_{kind[:4]}.npy', M)
