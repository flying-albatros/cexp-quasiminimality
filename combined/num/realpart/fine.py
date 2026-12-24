import numpy as np
exec(open('cone.py').read().split("rng = np.random.default_rng(1)")[0])
rng = np.random.default_rng(1)
b, c = rng.normal(size=3), rng.normal(size=3) * rng.uniform(0.2, 2)      # trial-0 data (same stream)
V = rng.normal(size=(20000, 4)); V /= np.linalg.norm(V, axis=1)[:, None]
best = None
for _ in range(3000):
    P = np.linalg.qr(rng.normal(size=(4, 2)))[0]
    ph = np.linspace(0, np.pi, 90)
    d = np.array([in_A(P @ np.array([np.cos(t), np.sin(t)]), b, c) for t in ph])
    if best is None or d.max() < best[0]: best = (d.max(), P)
P = best[1]
ph = np.linspace(0, np.pi, 200001)
d = np.array([in_A(P @ np.array([np.cos(t), np.sin(t)]), b, c) for t in ph], dtype=float)
i = np.nanargmax(d)
print(f"trial-0 plane, 200001 points: max disc = {np.nanmax(d):.4g} at phi = {ph[i]:.5f}; "
      f"#None = {np.isnan(d).sum()}; #disc>=0: {(d >= 0).sum()}")
# what happens near the maximiser: plane normals n1, n2 of in_A nearly parallel?
v = P @ np.array([np.cos(ph[i]), np.sin(ph[i])])
n1, n2 = c, v[:3] + v[3] * b
print("sin(angle(n1,n2)) at maximiser:", np.linalg.norm(np.cross(n1, n2)) / np.linalg.norm(n1) / np.linalg.norm(n2))
# reverse question: for random planes, how often does the circle avoid Re C_X? (fine sampling)
cnt = 0
for k in range(300):
    Q = np.linalg.qr(rng.normal(size=(4, 2)))[0]
    dd = np.array([in_A(Q @ np.array([np.cos(t), np.sin(t)]), b, c) for t in np.linspace(0, np.pi, 4001)], dtype=float)
    cnt += np.nanmax(dd) < 0
print(f"random planes whose circle misses Re C_X (4001-point check): {cnt}/300")
