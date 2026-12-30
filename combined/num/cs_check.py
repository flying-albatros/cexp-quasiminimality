"""Proposition CS and Corollary ZP (DENSITY_N4.md, section 1) on the example of num/rp2_check.py.

X = {(y3 - c0) l1(y) = 1, y4 l2(y) + mu(y) = 0}, W = {w3 = kap + (w4 - a) w1, w2 = 1 + w1 + w4},
kap = e^{c0}. Coordinates: u = (y1, y2), v = (y3, y4) = z(u) on X, s' = (w1, w2), chi = (w3, w4).
The rational plane is Pi = span(e1, e2). z0(xi) = (c0, -mu(xi)/l2(xi)), so m = (1, 0),
e^{m.z0} = kap, and E_kap = {w3 = kap} lies in the bad set B of chi (its preimage needs w1 = 0).
A(u) = y3 - c0 = 1/l1(y): j' = 1. deg chi = 1 (w1 = (w3 - kap)/(w4 - a)).

Checks, for every k in a box of sheets in a narrow cone around xi:
 1. the fixed-point map Phi(t) = z(2 pi i k + lambda(t)) - z0(xi) of step 5 has a fixed point t*
    reached from 6 random starts in the polydisc P_k (one point per sheet: d = 1);
 2. |a* - a_k|/|a_k| and |b* - b_k| are small (the point lies in Q_k), and the Lipschitz constant
    of Phi at t* is O(log|k|/|k|) (so Phi is a contraction near t*);
 3. y = (u, z(u)) is an exponential point: e^y in W, X-residual tiny; u - 2 pi i k = O(log|k|);
 4. the points of different sheets are distinct;
 5. a rank test for Corollary ZP: on 80 exponential points from sheets spread over many
    directions and scales (xi := k for each sheet), the monomials of degree <= 2 in (y, w) have
    the same numerical rank as on random points of X x W. (A narrow box of sheets is useless for
    this: functions sampled on a small grid have geometrically decaying singular values.)
"""
import random
import mpmath as mp

mp.mp.dps = 50
random.seed(1)
c0 = mp.mpc(0.3, 0.2)
kap = mp.exp(c0)
a = mp.mpc(0.6, -0.9)
L1 = [mp.mpc(1, 0.3), mp.mpc(2, 0), mp.mpc(-1, 0.5), mp.mpc(3, 0)]
L2 = [mp.mpc(2, 0), mp.mpc(-1, 0.2), mp.mpc(1, 0), mp.mpc(1, -0.7)]
MU = [mp.mpc(0.5, 1), mp.mpc(1, 0), mp.mpc(0, 0.4), mp.mpc(0.2, 0)]


def lin(L, y):
    return sum(L[i] * y[i] for i in range(4))


def Xres(y):
    return [(y[2] - c0) * lin(L1, y) - 1, y[3] * lin(L2, y) + lin(MU, y)]


def z_of_u(u, v0=None):
    """Solve the X-equations for v = (y3, y4) given u = (y1, y2), by Newton."""
    if v0 is None:
        y = [u[0], u[1], 0, 0]
        v0 = [c0, -lin(MU, y) / lin(L2, y)]
    v = list(v0)
    for _ in range(60):
        y = [u[0], u[1], v[0], v[1]]
        f = Xres(y)
        h = mp.mpf(10) ** -30
        J = mp.matrix(2, 2)
        for j in range(2):
            vv = list(v)
            vv[j] += h
            fj = Xres([u[0], u[1], vv[0], vv[1]])
            J[0, j] = (fj[0] - f[0]) / h
            J[1, j] = (fj[1] - f[1]) / h
        d = mp.lu_solve(J, mp.matrix([-f[0], -f[1]]))
        v = [v[0] + d[0], v[1] + d[1]]
        if max(abs(d[0]), abs(d[1])) < mp.mpf(10) ** -40:
            break
    return v


def z0(xi):
    y = [xi[0], xi[1], 0, 0]
    return [c0, -lin(MU, y) / lin(L2, y)]


xi = [mp.mpf(1), mp.mpf(0.7)]
z0xi = z0(xi)
wstar = [kap, mp.exp(z0xi[1])]
rho0 = mp.mpf(0.5)
print("w* = (kap, %s); |w*_2 - a| = %s, |w*_2 + 1| = %s (w* off the other components of B)"
      % (mp.nstr(wstar[1], 8), mp.nstr(abs(wstar[1] - a), 4), mp.nstr(abs(wstar[1] + 1), 4)))


def sigma(t):
    """The sheet of chi over w* e^t (d = 1): w3 = kap e^a, w4 = w*_2 e^b."""
    w3 = kap * mp.exp(t[0])
    w4 = wstar[1] * mp.exp(t[1])
    w1 = (w3 - kap) / (w4 - a)
    return [w1, 1 + w1 + w4, w3, w4]


def Phi(t, k):
    w = sigma(t)
    lam = [mp.log(w[0]), mp.log(w[1])]
    u = [2j * mp.pi * k[0] + lam[0], 2j * mp.pi * k[1] + lam[1]]
    v = z_of_u(u)
    return [v[0] - z0xi[0], v[1] - z0xi[1]], u, v, w


def fixed_point(t, k, it=200):
    for _ in range(it):
        tn = Phi(t, k)[0]
        if max(abs(tn[0] - t[0]), abs(tn[1] - t[1])) < mp.mpf(10) ** -38:
            return tn
        t = tn
    return None


K0, M = 60, 8
box = [(K0 + i, int(mp.nint(mp.mpf(0.7) * K0)) + j) for i in range(M) for j in range(M)]
pts, worst = [], {"rel_a": 0, "db": 0, "lip": 0, "res": 0, "onW": 0, "spread": 0, "du": 0}
for k in box:
    vk = z_of_u([2j * mp.pi * k[0], 2j * mp.pi * k[1]])
    ak, bk = vk[0] - z0xi[0], vk[1] - z0xi[1]
    lk = mp.log(abs(mp.mpc(k[0], k[1])))
    rad = [abs(ak) / (4 * lk ** 2), rho0 / (8 * lk ** 2)]
    sols = []
    for _ in range(6):
        t0 = [ak + rad[0] * mp.rect(random.random(), 2 * mp.pi * random.random()),
              bk + rad[1] * mp.rect(random.random(), 2 * mp.pi * random.random())]
        ts = fixed_point(t0, k)
        assert ts is not None, k
        sols.append(ts)
    spread = max(max(abs(s[0] - sols[0][0]), abs(s[1] - sols[0][1])) for s in sols)
    ts = sols[0]
    _, u, v, w = Phi(ts, k)
    y = [u[0], u[1], v[0], v[1]]
    # Lipschitz constant of Phi at ts (max-norm operator norm, finite differences)
    h = mp.mpf(10) ** -25
    cols = []
    for j in range(2):
        tt = list(ts)
        tt[j] += h * (abs(ak) if j == 0 else 1)
        pj = Phi(tt, k)[0]
        cols.append([(pj[i] - ts[i]) / (h * (abs(ak) if j == 0 else 1)) for i in range(2)])
    # scale the a-direction by |a_k|: the polydisc is |a - a_k| < c|a_k|, |b - b_k| < rho0/4
    lip = max(abs(cols[0][0]) + abs(cols[1][0]) * 1 / abs(ak),
              abs(cols[0][1]) * abs(ak) + abs(cols[1][1]))
    ew = [mp.exp(y[i]) for i in range(4)]
    res = max(abs(r) for r in Xres(y))
    onW = max(abs(ew[2] - kap - (ew[3] - a) * ew[0]), abs(ew[1] - 1 - ew[0] - ew[3]))
    du = max(abs(u[0] - 2j * mp.pi * k[0]), abs(u[1] - 2j * mp.pi * k[1])) / lk
    rel_a = abs(ts[0] - ak) / abs(ak)
    worst["rel_a"] = max(worst["rel_a"], rel_a * abs(mp.mpc(*k)) / lk)
    worst["db"] = max(worst["db"], abs(ts[1] - bk))
    worst["lip"] = max(worst["lip"], lip * abs(mp.mpc(*k)) / lk)
    worst["res"] = max(worst["res"], res)
    worst["onW"] = max(worst["onW"], onW)
    worst["spread"] = max(worst["spread"], spread)
    worst["du"] = max(worst["du"], du)
    assert rel_a < 0.25 and abs(ts[1] - bk) < rho0 / 4
    pts.append((y, ew))

print("sheets k in [%d, %d] x [%d, %d]: %d sheets, %d points found (d = 1)"
      % (box[0][0], box[-1][0], box[0][1], box[-1][1], len(box), len(pts)))
print("  max over the box of |a* - a_k|/|a_k| * |k|/log|k| = %s   (so a* is in Q_k)"
      % mp.nstr(worst["rel_a"], 5))
print("  max |b* - b_k| = %s  (< rho0/4 = %s)" % (mp.nstr(worst["db"], 5), mp.nstr(rho0 / 4, 3)))
print("  max Lipschitz constant of Phi at t*, times |k|/log|k| = %s" % mp.nstr(worst["lip"], 5))
print("  max spread of the fixed points from 6 random starts in P_k = %s" % mp.nstr(worst["spread"], 3))
print("  max |u - 2 pi i k|/log|k| = %s" % mp.nstr(worst["du"], 5))
print("  max X-residual %s, max distance of e^y from W %s"
      % (mp.nstr(worst["res"], 3), mp.nstr(worst["onW"], 3)))
assert worst["spread"] < mp.mpf(10) ** -30
assert worst["res"] < mp.mpf(10) ** -30 and worst["onW"] < mp.mpf(10) ** -30

mind = min(max(abs(p[0][i] - q[0][i]) for i in range(4))
           for ii, p in enumerate(pts) for q in pts[ii + 1:])
print("  minimal distance between points of different sheets: %s" % mp.nstr(mind, 4))
assert mind > 1

print("\n5. Rank test for Corollary ZP (monomials of degree <= 2 in y1..y4, w1..w4)")
mons = [()] + [(i,) for i in range(8)] + [(i, j) for i in range(8) for j in range(i, 8)]


def evalrow(y, w):
    v = list(y) + list(w)
    return [mp.fprod([v[i] for i in m]) if m else mp.mpf(1) for m in mons]


def numrank(rows):
    A = mp.matrix(rows)
    # column scaling, then singular values
    for j in range(A.cols):
        nrm = mp.sqrt(sum(abs(A[i, j]) ** 2 for i in range(A.rows)))
        for i in range(A.rows):
            A[i, j] /= nrm
    S = mp.svd_r(A, compute_uv=False) if False else mp.svd_c(A, compute_uv=False)
    sv = sorted([abs(S[i]) for i in range(len(S))], reverse=True)
    gaps = [(sv[i + 1] / sv[i], i + 1) for i in range(len(sv) - 1)]
    g, r = min(gaps)
    return r, sv, g


# Points spread over many directions and scales: for each sheet k take xi := k (so w* depends
# on k), and find the point of Proposition CS by the same fixed-point iteration.
wide = []
while len(wide) < 80:
    k1 = random.randint(20, 400)
    k = (k1, int(round(k1 * random.uniform(0.4, 1.3))))
    if any(k == kk for kk, _ in wide):
        continue
    xi = [mp.mpf(k[0]), mp.mpf(k[1])]
    z0xi = z0(xi)
    wstar = [kap, mp.exp(z0xi[1])]
    vk = z_of_u([2j * mp.pi * k[0], 2j * mp.pi * k[1]])
    ts = fixed_point([vk[0] - z0xi[0], vk[1] - z0xi[1]], k)
    assert ts is not None
    _, u, v, w = Phi(ts, k)
    y = [u[0], u[1], v[0], v[1]]
    ew = [mp.exp(y[i]) for i in range(4)]
    assert max(abs(r) for r in Xres(y)) < mp.mpf(10) ** -30
    assert abs(ew[2] - kap - (ew[3] - a) * ew[0]) + abs(ew[1] - 1 - ew[0] - ew[3]) < 1e-30
    wide.append((k, (y, ew)))
rows_exp = [evalrow(y, w) for _, (y, w) in wide]
rows_gen = []
for _ in range(len(wide)):
    u = [mp.mpc(random.uniform(-5, 1), random.uniform(120, 2500)),
         mp.mpc(random.uniform(-5, 1), random.uniform(50, 3000))]
    v = z_of_u(u)
    w1 = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
    w4 = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
    w = [w1, 1 + w1 + w4, kap + (w4 - a) * w1, w4]
    rows_gen.append(evalrow([u[0], u[1], v[0], v[1]], w))
r_e, sv_e, g_e = numrank(rows_exp)
r_g, sv_g, g_g = numrank(rows_gen)
print("  %d monomials; %d exponential points (sheets k with 20 <= k1 <= 400, k2/k1 in [0.4, 1.3]),"
      " %d random points of X x W" % (len(mons), len(wide), len(wide)))
print("  numerical rank on exponential points: %d (gap sigma_{r+1}/sigma_r = %s,"
      " sigma_r/sigma_1 = %s)" % (r_e, mp.nstr(g_e, 3), mp.nstr(sv_e[r_e - 1] / sv_e[0], 3)))
print("  numerical rank on random points:      %d (gap %s)" % (r_g, mp.nstr(g_g, 3)))
print("  expected: 45 - dim I(X x W)_{<=2} = 45 - 12 = 33 (the 2 equations of X,"
      " w3 - kap - (w4 - a) w1, and w2 - 1 - w1 - w4 times 1, y_i, w_i)")
print("  sigma_r/sigma_1 is small because w3 = kap e^a with |a| ~ 1/|k| makes some quadrics nearly")
print("  vanish on the points; it is still about 10^13 times the next singular value.")
assert r_e == r_g == 33
print("OK")
