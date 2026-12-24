import numpy as np, itertools
exec(open('cone.py').read().split("rng = np.random.default_rng(1)")[0])
rng = np.random.default_rng(3)
r1 = [np.array([-1, 0]), np.array([0, -1]), np.array([1, 1])]
prod_rays = [np.r_[r, 0, 0] for r in r1] + [np.r_[0, 0, r] for r in r1]
prod_cones = [(i, j) for i in range(3) for j in range(3, 6)]
E = list(np.eye(4)) + [-np.ones(4)]                      # Bergman fan of a generic plane in (C^x)^4
berg_cones = list(itertools.combinations(range(5), 2))
def cone_meets_A(r_a, r_b, b, c, n=4001):
    s = np.linspace(1e-4, 1 - 1e-4, n)
    for t in s:
        v = (1 - t) * r_a + t * r_b; d = in_A(v / np.linalg.norm(v), b, c)
        if d is not None and d >= 0: return True
    return False
report = []
for qa in range(4):
    b, c = rng.normal(size=3), rng.normal(size=3) * rng.uniform(0.05, 1)
    V = rng.normal(size=(4000, 4)); V /= np.linalg.norm(V, axis=1)[:, None]
    cov = np.mean([(lambda d: d is not None and d >= 0)(in_A(v, b, c)) for v in V])
    miss = 0; tot = 0
    for f in range(60):
        while True:
            M = rng.integers(-4, 5, size=(4, 4))
            if abs(np.linalg.det(M)) > 0.5: break
        if f % 2 == 0: rays, cones, kind = [M @ r for r in prod_rays], prod_cones, 'prod'
        else:          rays, cones, kind = [M @ r for r in E], berg_cones, 'bergman'
        hit = any(cone_meets_A(rays[i], rays[j], b, c, n=801) for (i, j) in cones)
        tot += 1
        if not hit:
            # confirm with a much finer check before counting it
            hit = any(cone_meets_A(rays[i], rays[j], b, c, n=40001) for (i, j) in cones)
            if not hit:
                miss += 1; report.append((b, c, M, kind))
    print(f"quadric {qa}: coverage {cov:.2f}; balanced fans missing Re C_X entirely: {miss}/{tot}", flush=True)
np.save('misses.npy', np.array(report, dtype=object), allow_pickle=True)
