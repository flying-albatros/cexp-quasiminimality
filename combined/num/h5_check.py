"""Corollary H5 (PRODUCTS_SURFACE.md, section 2i): the boundary loop at a real point with real
tangent plane and even first non-real order is null in the complement of the edges.

Chart: xi = e1, xi^perp = R^3 with coordinates (p, N) = (e2, e3, e4). The branch is
xi + tau p + g(tau p), g(tau p) = sum_j tau^j g_j, g_j in N (x) C. The loop is
gamma(theta) = Re(beta(eps e^{i theta})), beta = tau p + g(tau p). The edges of Gamma at xi are
rays R_+ u_i from 0. The class of gamma in H_1(R^3 minus (0 and the rays)) = H_1(S^2 minus the
points u_i) is given by the winding numbers around u_1..u_{m-1} after stereographic projection
from u_m. Corollary H5 predicts all zero when Re g_2 = h != 0 and no u_i lies in span(p, h).
"""
import numpy as np

rng = np.random.default_rng(3)


def loop(gs, eps, M=20000):
    th = np.linspace(0, 2 * np.pi, M, endpoint=False)
    tau = eps * np.exp(1j * th)
    pcoord = tau.real
    n = np.zeros((M, 2), complex)
    for j, g in gs.items():
        n += np.outer(tau ** j, g)
    return np.column_stack([pcoord, n.real])


def winding_numbers(curve, dirs):
    """Winding numbers of the radial projection of curve around dirs[:-1], seen from dirs[-1]."""
    c = curve / np.linalg.norm(curve, axis=1, keepdims=True)
    q = dirs[-1] / np.linalg.norm(dirs[-1])
    # rotate so that q is the north pole, then project stereographically from it
    a = np.array([1.0, 0, 0]) if abs(q[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - (a @ q) * q
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(q, e1)

    def stereo(x):
        z = x @ q
        return (x @ e1 + 1j * (x @ e2)) / (1 - z)

    w = stereo(c)
    out = []
    for d in dirs[:-1]:
        d = d / np.linalg.norm(d)
        z0 = stereo(d[None, :])[0]
        ang = np.unwrap(np.angle(w - z0))
        closing = np.angle((w[0] - z0) / (w[-1] - z0))  # last step, back to the start
        out.append(int(round((ang[-1] - ang[0] + closing) / (2 * np.pi))))
    return out


def min_dist_to_rays(curve, dirs):
    best = np.inf
    for d in dirs:
        d = d / np.linalg.norm(d)
        t = np.clip(curve @ d, 0, None)
        best = min(best, np.min(np.linalg.norm(curve - np.outer(t, d), axis=1) /
                               np.linalg.norm(curve, axis=1)))
    return best


def run(name, gs, dirs, eps_list, expect_zero):
    print(name)
    for eps in eps_list:
        cur = loop(gs, eps)
        wn = winding_numbers(cur, dirs)
        dmin = min_dist_to_rays(cur, dirs)
        print(f"  eps={eps:.0e}  winding numbers {wn}  min angular distance to the rays {dmin:.2e}")
        if expect_zero:
            assert all(v == 0 for v in wn), wn
    return


# k = 2: g2 = h + i m with h != 0. Random edge directions off span(p, h).
h = np.array([0.7, -0.4])
m = np.array([0.3, 0.9])
gs = {2: h + 1j * m, 3: rng.normal(size=2) + 1j * rng.normal(size=2),
      4: rng.normal(size=2) + 1j * rng.normal(size=2)}
dirs = [rng.normal(size=3) for _ in range(5)]
run("k = 2, five random edges", gs, dirs, [1e-2, 1e-3, 1e-4], True)
# Edges in N, and edges with a large p-component, still off span(p, h).
dirs2 = [np.array([0, 0.4, 0.7]), np.array([0, -0.4, -0.7]), np.array([5.0, 0.1, 0.3]),
         np.array([-3.0, -0.2, 0.5]), np.array([0.1, -1.0, 0.2])]
run("k = 2, edges in N and nearly along +-p", gs, dirs2, [1e-2, 1e-3, 1e-4], True)
# k = 4: g2, g3 real, g4 non-real.
gs4 = {2: h + 0j, 3: np.array([0.2, 0.5]) + 0j, 4: np.array([0.1, -0.3]) + 1j * np.array([0.6, 0.2])}
run("k = 4, five random edges", gs4, dirs, [1e-2, 1e-3], True)
# Excluded case: an edge along -h (in N, inside span(p, h)). The loop passes at the swing
# through -eps^2 h; for k = 2 the two passes there differ by O(eps^3) in the direction Im g2, so
# the winding around the edge -h can be non-zero.
dirs_bad = [np.array([0.0, -h[0], -h[1]]), rng.normal(size=3), rng.normal(size=3)]
run("excluded: an edge along -h (k = 2)", gs, dirs_bad, [1e-2, 1e-3], False)
print("all cases as Corollary H5 predicts")
