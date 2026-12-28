"""GLOBAL_N4.md section 2: Lemma TB, Lemma HT and Corollary HF1.

Part 1 (Lemma TB). Fan F = L1 x L2 in R^4, with L1 the tropical line {e1, e2, -e1-e2} in
coordinates 1, 2 and L2 the same in coordinates 3, 4: nine cones cone(a, b), weight 1, balanced.
xi = e1 is a ray. The boundary loop at a real point with real tangent plane span(e1, e2) and
k = 2 is b(theta) = normalise(Re zeta(eps e^{i theta})), zeta(t) = xi + t p + t^2 g2 + t^3 g3,
with p = e2 and g2, g3 in N (x) C, N = span(e3, e4), Re g2 along e3 + e4. So the edge towards
-e3-e4 lies on the half circle S- of Corollary H5+.
 * lk(b, c_q) is computed globally: stereographic projection of S^3 to R^3, polygons, and the
   exact Gauss integral for pairs of segments (Klenin-Langowski). c_q has coefficient <a^b, q>
   on the arc from a to b.
 * The winding numbers n_e at the three edges at xi are computed locally, as signed crossings of
   each edge with a cone over the loop from a base point near xi (Moller-Trumbore).
 * Lemma TB predicts lk(b, c_q) = <xi ^ u, q> with u = sum_e n_e (lattice edge vector), for every
   q, and in particular 0 for q = xi ^ v.

Part 2 (Lemma HT, Corollary HF1). h_M(zeta) = <M, Re zeta ^ Im zeta>.
 * On a generic branch zeta(t) = xi + t p + t^2 g2 + t^3 g3: h_M changes sign on small circles
   |t| = r for M of rank 4 and for M = xi ^ m with m generic; it has one sign for M = xi ^ p.
 * The same on a cusp zeta(t) = xi + t^2 p + t^3 g3 + t^4 g4 + t^5 g5 (multiplicity m = 2):
   both signs at order r^2 (rank 4) and r^5 (M = xi ^ m), one sign for M = xi ^ p.
 * Globally on the cone over the rational curve [zeta(t)] (not in a hyperplane), h_{xi ^ p}
   takes both signs: by Corollary HF1 a constant sign would put the curve in a hyperplane.
 * With g2, g3 on one non-real line C n_c of N (x) C the curve lies in the non-real hyperplane
   span_C(xi, p, n_c), and h_{xi ^ p} = |g(t)/n_c|^2 det_N(Re n_c, Im n_c) has one sign.
"""
import numpy as np

rng = np.random.default_rng(7)


def wedge(a, b):
    return np.outer(a, b) - np.outer(b, a)


def pair(X, Q):
    """<X, Q> := X ^ Q / vol for antisymmetric 4x4 X, Q."""
    return (X[0, 1] * Q[2, 3] - X[0, 2] * Q[1, 3] + X[0, 3] * Q[1, 2]
            + X[1, 2] * Q[0, 3] - X[1, 3] * Q[0, 2] + X[2, 3] * Q[0, 1])


e = np.eye(4)
A = [e[0], e[1], -e[0] - e[1]]
B = [e[2], e[3], -e[2] - e[3]]
cones = [(a, b) for a in A for b in B]

# ---------------------------------------------------------------- Part 1
xi, p = e[0], e[1]
h = 0.7 * (e[2] + e[3]) / np.sqrt(2)
eperp = (e[2] - e[3]) / np.sqrt(2)
g2 = h + 1j * (0.3 * h + 0.5 * eperp)
g3 = (0.2 * e[2] - 0.4 * e[3]) + 1j * (0.6 * e[2] + 0.1 * e[3])


def zeta(t):
    t = np.asarray(t)[..., None]
    return xi + t * p + t ** 2 * g2 + t ** 3 * g3


def unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def loop(eps, npts):
    th = np.linspace(0, 2 * np.pi, npts, endpoint=False)
    return unit(np.real(zeta(eps * np.exp(1j * th))))


def arc(a, b, npts):
    """Great-circle arc from a^ to b^, clustered at both ends."""
    a, b = unit(a), unit(b)
    ang = np.arccos(np.clip(a @ b, -1, 1))
    w = unit(b - (a @ b) * a)
    # clustered near a: the loop sits near xi^
    phi = ang * (np.linspace(0, 1, npts) ** 3)
    return np.cos(phi)[:, None] * a + np.sin(phi)[:, None] * w


# stereographic projection from a generic pole
pole = unit(rng.normal(size=4))
Qf, _ = np.linalg.qr(np.column_stack([pole, rng.normal(size=(4, 3))]))
frame = Qf[:, 1:4]


def stereo(x):
    return (x @ frame) / (1 - x @ pole)[..., None]


def gauss_segments(P, R):
    """Sum over segment pairs of the exact Gauss integral; P closed loop (m,3), R open path (k,3)."""
    p1, p2 = P, np.roll(P, -1, axis=0)
    total = 0.0
    for j in range(len(R) - 1):
        p3, p4 = R[j], R[j + 1]
        r13, r14, r23, r24 = p3 - p1, p4 - p1, p3 - p2, p4 - p2
        n = [np.cross(r13, r14), np.cross(r14, r24), np.cross(r24, r23), np.cross(r23, r13)]
        n = [v / np.linalg.norm(v, axis=1, keepdims=True) for v in n]
        om = sum(np.arcsin(np.clip(np.sum(n[i] * n[(i + 1) % 4], axis=1), -1, 1)) for i in range(4))
        r12, r34 = p2 - p1, p4 - p3
        sgn = np.sign(np.sum(np.cross(r34[None, :], r12) * r13, axis=1))
        total += np.sum(om * sgn)
    return total / (4 * np.pi)


def local_windings(eps, npts, base):
    """Signed crossings of each edge at xi with the cone over the loop from `base` (chart near xi)."""
    L = loop(eps, npts)
    # gnomonic chart at xi: x -> x / (x . xi) - xi, coordinates in xi^perp
    C = (L / (L @ xi)[:, None] - xi)[:, 1:]     # xi = e1, so xi^perp has coordinates 2..4
    base = base[1:]
    out = []
    for b in B:
        r = (b - (b @ xi) * xi)[1:]    # edge direction in the chart (the arc from xi^ to b^)
        r = r / np.linalg.norm(r)
        cnt = 0
        for i in range(npts):
            v0, v1, v2 = base, C[i], C[(i + 1) % npts]
            e1, e2 = v1 - v0, v2 - v0
            pv = np.cross(r, e2)
            det = e1 @ pv
            if abs(det) < 1e-18:
                continue
            tv = -v0
            u = (tv @ pv) / det
            qv = np.cross(tv, e1)
            v = (r @ qv) / det
            tt = (e2 @ qv) / det
            if u >= 0 and v >= 0 and u + v <= 1 and tt > 0:
                cnt += 1 if det > 0 else -1
        out.append(cnt)
    return out


print("Part 1: Lemma TB on F = L1 x L2, xi = e1, k = 2 loop")
eps = 0.05
L3 = stereo(loop(eps, 600))
arcs3 = [stereo(arc(a, b, 500)) for a, b in cones]
G = np.array([gauss_segments(L3, R) for R in arcs3])
base = 0.3 * eps * unit(np.array([0.0, 0.31, -0.77, 0.52]))
n_loc = local_windings(eps, 600, base)
print("  local winding numbers at the edges towards e3, e4, -e3-e4:", n_loc)
u = sum(n * b for n, b in zip(n_loc, B))
for trial in range(6):
    if trial < 4:
        Q = rng.normal(size=(4, 4))
        Q = Q - Q.T
        tag = "random q"
    else:
        Q = wedge(xi, rng.normal(size=4))
        tag = "q = xi ^ v"
    coeff = np.array([pair(wedge(a, b), Q) for a, b in cones])
    lk = coeff @ G
    pred = pair(wedge(xi, u), Q)
    print("  %-10s  lk(b, c_q) = %+.6f   <xi ^ u, q> = %+.6f" % (tag, lk, pred))
    assert abs(lk - pred) < 1e-3, (lk, pred)
# the windings are defined up to a common shift, which does not change u (balancing at xi)
print("  sum of the edge vectors at xi:", sum(B))

# ---------------------------------------------------------------- Part 2
print("Part 2: Lemma HT and Corollary HF1")


def hM(M, Z):
    a, b = np.real(Z), np.imag(Z)
    return np.array([pair(M, wedge(x, y)) for x, y in zip(a, b)])


def signs_on_circle(M, gs, r, npts=720, m=1):
    th = np.linspace(0, 2 * np.pi, npts, endpoint=False)
    t = r * np.exp(1j * th)
    Z = xi + t[:, None] ** m * p + sum(t[:, None] ** j * g for j, g in gs.items())
    v = hM(M, Z)
    return v.min(), v.max()


gs = {2: g2, 3: g3}
Mp = wedge(xi, p)
Mr = rng.normal(size=(4, 4)); Mr = Mr - Mr.T
Mm = wedge(xi, rng.normal(size=4))
for name, M in [("rank 4", Mr), ("xi ^ m", Mm), ("xi ^ p", Mp)]:
    for r in (1e-2, 1e-3):
        lo, hi = signs_on_circle(M, gs, r)
        print("  M = %-6s r = %.0e  min %+.3e  max %+.3e  %s"
              % (name, r, lo, hi, "one sign" if lo * hi >= 0 else "both signs"))
    lo, hi = signs_on_circle(M, gs, 1e-3)
    assert (lo * hi >= 0) == (name == "xi ^ p")

gsc = {3: g3, 4: (0.3 * e[2] + 0.2 * e[3]) + 1j * (-0.5 * e[2] + 0.4 * e[3]),
       5: (-0.1 * e[2] + 0.7 * e[3]) + 1j * (0.2 * e[2] + 0.3 * e[3])}
for name, M in [("rank 4", Mr), ("xi ^ m", Mm), ("xi ^ p", Mp)]:
    for r in (1e-2, 1e-3):
        lo, hi = signs_on_circle(M, gsc, r, m=2)
        print("  cusp, M = %-6s r = %.0e  min %+.3e  max %+.3e  %s"
              % (name, r, lo, hi, "one sign" if lo * hi >= 0 else "both signs"))
    lo, hi = signs_on_circle(M, gsc, 1e-3, m=2)
    assert (lo * hi >= 0) == (name == "xi ^ p")

# global: the cone over [zeta(t)], t in C u {inf}
tt = (np.linspace(-6, 6, 241)[:, None] + 1j * np.linspace(-6, 6, 241)[None, :]).ravel()
Z = zeta(tt)
v = hM(Mp, Z)
print("  generic curve, M = xi ^ p: min %+.3f, max %+.3f over |Re t|, |Im t| <= 6 (both signs)"
      % (v.min(), v.max()))
assert v.min() < 0 < v.max()
nc = np.array([0, 0, 1.0, 0.4 + 0.9j])
gsH = {2: (0.8 - 0.3j) * nc, 3: (0.5 + 1.1j) * nc}
ZH = xi + tt[:, None] * p + sum(tt[:, None] ** j * g for j, g in gsH.items())
vH = hM(Mp, ZH)
dN = np.real(nc[2]) * np.imag(nc[3]) - np.real(nc[3]) * np.imag(nc[2])
gfac = np.abs((0.8 - 0.3j) * tt ** 2 + (0.5 + 1.1j) * tt ** 3) ** 2
print("  curve in span_C(xi, p, n_c): min %+.3e, max %+.3e; max |h - |g|^2 det_N| = %.1e"
      % (vH.min(), vH.max(), np.max(np.abs(vH - gfac * dN))))
assert vH.min() >= -1e-9 * max(1, vH.max())
print("all checks passed")
