"""Numerical check for Lemma E2chi (PRODUCTS_SURFACE.md section 2g): at a real component of real
type, a crossing of the real tangent planes with a maximal cone gives E_m contacts.

Setting (n = 4).  C = {F1 = F2 = 0} with the real quadratic forms
  F1 = y1^2 + y2^2 - y3^2 - 2 y4^2 + 0.3 y1 y3,   F2 = y1 y2 - y3 y4 + 0.5 y2^2 - 0.4 y4^2,
a real cone over a quartic curve with smooth real points (real type).  W = C1 x C2, a product of
two lines, with nine maximal cones.  T(xi) := T_xi C_R is the real tangent plane at a real point.
Checks:
  1. The real locus is one oval.  For each cone sigma, the points of the oval where T(xi) meets
     span sigma (tangents oriented continuously along the oval), split by whether the line
     T(xi) cap span sigma meets relint sigma.
  2. At one crossing xi0 for cone(e1, e4): transversality (p, q independent), and the contacts
     of Lemma E2chi: for small s > 0 the point w = G(a(tau) + i(s x0 + r y0)) of C with
     Im w in relint sigma, with tau = s^2 tau~ and r = s^3 r~, (tau~, r~) -> (alpha, beta).
  3. Each contact zeta = i w is a simple root of F(V omega + 2 pi i theta) = 0, with Re omega in
     the open negative orthant.
  4. Control (Lemma E2, step 5): at a real point where T(xi) cap span sigma = 0, the roots near
     omega = 0 have Re omega = 0.
  5. Exponential points of X x W, X = {F + lin + const = 0}, at one contact, K = 2^10 10^j.
  6. Other contacts: random theta, Newton from random starts, at the nine cones.
"""
import random
import numpy as np
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, sqrt,
                    lu_solve, det)

mp.dps = 50
I2PI = 2j * pi
random.seed(11)
rng = np.random.default_rng(3)
C13, C08, C05, C04 = mpf('0.3'), mpf('0.8'), mpf('0.5'), mpf('0.4')


def F(z):
    y1, y2, y3, y4 = z
    return [y1 * y1 + y2 * y2 - y3 * y3 - 2 * y4 * y4 + C13 * y1 * y3,
            y1 * y2 - y3 * y4 + C05 * y2 * y2 - C04 * y4 * y4]


def dF(z):
    y1, y2, y3, y4 = z
    return matrix([[2 * y1 + C13 * y3, 2 * y2, -2 * y3 + C13 * y1, -4 * y4],
                   [y2, y1 + y2, -y4, -y3 - C08 * y4]])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}

# ---------------------------------------------------------------- 1. the oval and crossings
def Fnp(y):
    y1, y2, y3, y4 = y
    return np.array([y1*y1+y2*y2-y3*y3-2*y4*y4+0.3*y1*y3, y1*y2-y3*y4+0.5*y2*y2-0.4*y4*y4])


def dFnp(y):
    y1, y2, y3, y4 = y
    return np.array([[2*y1+0.3*y3, 2*y2, -2*y3+0.3*y1, -4*y4], [y2, y1+y2, -y4, -y3-0.8*y4]])


def proj_np(y):
    for _ in range(50):
        r = np.concatenate([Fnp(y), [0.5 * (y @ y - 1)]])
        J = np.vstack([dFnp(y), y])
        dy = np.linalg.lstsq(J, -r, rcond=None)[0]
        y = y + dy
        if np.linalg.norm(dy) < 1e-15:
            break
    return y


def tan_np(y):
    return np.linalg.svd(np.vstack([dFnp(y), y]))[2][-1]


def trace(y0, h=2e-3):
    ys, t, y = [y0], tan_np(y0), y0.copy()
    for k in range(10 ** 6):
        yn = proj_np(y + h * t)
        tn = tan_np(yn)
        if tn @ t < 0:
            tn = -tn
        y, t = yn, tn
        ys.append(y)
        if k > 50 and min(np.linalg.norm(y - y0), np.linalg.norm(y + y0)) < 1.5 * h:
            return np.array(ys)


pts = []
for _ in range(400):
    y = proj_np(rng.normal(size=4))
    if np.linalg.norm(Fnp(y)) < 1e-12:
        pts.append(y)
ovals = []
for p in pts:
    if any(min(np.min(np.linalg.norm(o - p, axis=1)), np.min(np.linalg.norm(o + p, axis=1))) < 1e-2
           for o in ovals):
        continue
    ovals.append(trace(p))
print("=" * 100)
print("1. The real locus: %d oval(s) found from %d random real points (traced with step 2e-3)" % (
    len(ovals), len(pts)))
assert len(ovals) == 1
oval = ovals[0]
TAN = [tan_np(oval[0])]
for y in oval[1:]:
    t = tan_np(y)
    TAN.append(t if t @ TAN[-1] > 0 else -t)
cross = {}
for n0, v0 in RAYS1.items():
    for n1, v1 in RAYS2.items():
        f = np.array([np.linalg.det(np.array([v0, v1, y, t])) for y, t in zip(oval, TAN)])
        idx = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
        rel = []
        for i in idx:
            y, t = oval[i], TAN[i]
            a, b, c0, c1 = np.linalg.svd(np.array([y, t, -np.array(v0, float),
                                                    -np.array(v1, float)]).T)[2][-1]
            if c0 * c1 > 0:
                rel.append(i)
        cross[(n0, n1)] = rel
        print("  cone(%-6s,%-6s): T(xi) meets span sigma at %2d points of the oval, in relint "
              "sigma at %d" % (n0, n1, len(idx), len(rel)))
        assert len(idx) % 2 == 0 and (len(rel) == 0) == ((n0, n1) == ("e1", "e3"))

# ---------------------------------------------------------------- 2. one crossing, refined
CONE = ("e1", "e4")
v1, v2 = [mpf(c) for c in RAYS1[CONE[0]]], [mpf(c) for c in RAYS2[CONE[1]]]
i0 = cross[CONE][0]
xc = [mpf(c) for c in oval[i0]]
tc = [mpf(c) for c in TAN[i0]]


def curve(tau):
    """the real point xi of C with <xi, xc> = 1 and <xi, tc> = tau, and xi' (d/dtau)"""
    sol = findroot(lambda a, b, c, d: F([a, b, c, d]) + [dot([a, b, c, d], xc) - 1,
                                                          dot([a, b, c, d], tc) - tau],
                   [xc[k] + tau * tc[k] for k in range(4)], tol=mpf(10) ** -45)
    xi = [sol[k] for k in range(4)]
    D = dF(xi)
    A = matrix([[D[0, k] for k in range(4)], [D[1, k] for k in range(4)], xc, tc])
    xp = lu_solve(A, matrix([0, 0, 0, 1]))
    return xi, [xp[k] for k in range(4)]


def fcross(tau):
    xi, xp = curve(tau)
    return det(matrix([v1, v2, xi, xp]))


tau0 = findroot(fcross, (mpf(0), mpf(10) ** -4), tol=mpf(10) ** -40)
xi0, t0 = curve(tau0)
# x0 in T0 cap span sigma: a xi0 + b t0 - c2 v2 = v1 (consistent at the crossing)
A = matrix([[xi0[k], t0[k], -v2[k]] for k in range(4)])
ab = lu_solve(A.T * A, A.T * matrix(v1))
x0 = [ab[0] * xi0[k] + ab[1] * t0[k] for k in range(4)]
c1, c2 = mpf(1), ab[2]
if c2 < 0:
    raise SystemExit("not a relint crossing")
nx = sqrt(dot(x0, x0))
x0 = [c / nx for c in x0]
c1, c2 = c1 / nx, c2 / nx
res_x0 = max(fabs(x0[k] - c1 * v1[k] - c2 * v2[k]) for k in range(4))
cosang = fabs(dot(x0, xi0)) / sqrt(dot(xi0, xi0))
print("=" * 100)
print("2. The first relint crossing on cone(%s, %s), at xi0 =" % CONE, [nstr(c, 8) for c in xi0])
print("  x0 = c1 v1 + c2 v2 in T(xi0) with (c1, c2) = (%s, %s) > 0, |cos angle(x0, xi0)| = %s" % (
    nstr(c1, 6), nstr(c2, 6), nstr(cosang, 6)), "; defect", nstr(res_x0, 3))
assert c1 > 0 and c2 > 0 and cosang < 0.99 and res_x0 < mpf(10) ** -35
# orthonormal frames of T0 and N0
def gs(vs):
    out = []
    for v in vs:
        w = list(v)
        for u in out:
            p = dot(w, u)
            w = [w[k] - p * u[k] for k in range(4)]
        n = sqrt(dot(w, w))
        out.append([c / n for c in w])
    return out


Nn = []
for e in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]):
    wv = [mpf(c) for c in e]
    for u in gs([xi0, t0]) + Nn:
        pr = dot(wv, u)
        wv = [wv[k] - pr * u[k] for k in range(4)]
    if sqrt(dot(wv, wv)) > 0.3 and len(Nn) < 2:
        nn = sqrt(dot(wv, wv))
        Nn.append([c / nn for c in wv])
_ucache = [mpc(0), mpc(0)]


def G(z):
    """the point of C over z in T0 (x) C, near xi0: z + g(z), g(z) in N0 (x) C"""
    u = findroot(lambda u1, u2: F([z[k] + u1 * Nn[0][k] + u2 * Nn[1][k] for k in range(4)]),
                 _ucache, tol=mpf(10) ** -45)
    _ucache[0], _ucache[1] = u[0], u[1]
    return [z[k] + u[0] * Nn[0][k] + u[1] * Nn[1][k] for k in range(4)]


_ann = np.linalg.svd(np.array([[float(c) for c in v1], [float(c) for c in v2]]))[2][2:]
ANN = [[mpf(c) for c in row] for row in _ann]   # rows span the annihilator of span sigma


def pi_s(y):  # R^4 -> R^4 / span sigma
    return [dot(ANN[0], y), dot(ANN[1], y)]


def coords(y):  # y in span sigma: y = m1 v1 + m2 v2
    B = matrix([[v1[k], v2[k]] for k in range(4)])
    m = lu_solve(B.T * B, B.T * matrix(y))
    return m[0], m[1]


y0 = xi0
q = pi_s(y0)


H1 = matrix([[1, 0, C13 / 2, 0], [0, 1, 0, 0], [C13 / 2, 0, -1, 0], [0, 0, 0, -2]])
H2 = matrix([[0, C05, 0, 0], [C05, C05, 0, 0], [0, 0, 0, -C05], [0, 0, -C05, -C04]])


def d2F(a, b):  # the Hessian forms of F1, F2 (F is quadratic, so d^3 F = 0)
    a, b = matrix(a), matrix(b)
    return matrix([2 * (a.T * H1 * b)[0], 2 * (a.T * H2 * b)[0]])


assert max(fabs(c) for c in (dF(xi0) * matrix(t0) - d2F(xi0, t0))) < mpf(10) ** -45
NM = matrix([[Nn[0][k], Nn[1][k]] for k in range(4)])
SN = dF(xi0) * NM                                  # dF(xi0) restricted to N0, invertible
d2g_tx = NM * lu_solve(SN, -d2F(t0, x0))           # d^2 g(xi0)(t0, x0), implicit differentiation
d2g_xx = NM * lu_solve(SN, -d2F(x0, x0))
d3g_xxx = NM * lu_solve(SN, -3 * d2F(x0, [d2g_xx[k] for k in range(4)]))
p = pi_s([d2g_tx[k] for k in range(4)])
cc = [c / 6 for c in pi_s([d3g_xxx[k] for k in range(4)])]
# cross-check d^2 g against a finite difference of the graph G
hfd = mpf(10) ** -12
gfd = [(G([xi0[k] + hfd * t0[k] + hfd * x0[k] for k in range(4)])[j]
        - G([xi0[k] + hfd * t0[k] - hfd * x0[k] for k in range(4)])[j]
        - G([xi0[k] - hfd * t0[k] + hfd * x0[k] for k in range(4)])[j]
        + G([xi0[k] - hfd * t0[k] - hfd * x0[k] for k in range(4)])[j]) / (4 * hfd * hfd)
       for j in range(4)]
print("  d^2 g(t0, x0) by implicit differentiation vs finite differences: defect %s" % nstr(
    max(fabs(gfd[j] - d2g_tx[j]) for j in range(4)), 3))
detpq = p[0] * q[1] - p[1] * q[0]
alpha = (cc[0] * q[1] - cc[1] * q[0]) / detpq
beta = (p[0] * cc[1] - p[1] * cc[0]) / detpq
print("  transversality: det(p, q) = %s (non-zero);  c = alpha p + beta q with alpha = %s, beta = %s"
      % (nstr(detpq, 6), nstr(alpha, 8), nstr(beta, 8)))
assert fabs(detpq) > 1e-3 and fabs(alpha) > 1e-3


def contact(s, guess):
    def eq(tt, rr):
        tau, r = s * s * tt, s ** 3 * rr
        z = [xi0[k] + tau * t0[k] + 1j * (s * x0[k] + r * y0[k]) for k in range(4)]
        w = G(z)
        return [im(c) / s ** 3 for c in pi_s(w)]
    sol = findroot(eq, guess, tol=mpf(10) ** -38)
    tt, rr = sol[0], sol[1]
    tau, r = s * s * tt, s ** 3 * rr
    z = [xi0[k] + tau * t0[k] + 1j * (s * x0[k] + r * y0[k]) for k in range(4)]
    return tt, rr, G(z)


print("    %8s %13s %13s %10s %10s   %s" % ("s", "tau/s^2", "r/s^3", "Im w/s: c1", "c2",
                                            "|tau/s^2 - alpha|/s^2"))
print("    (the contacts w(s) = G(a(tau) + i(s x0 + r y0)) with pi(Im w) = 0, by Newton in tau/s^2, r/s^3)")
guess = [alpha, beta]
contacts = {}
errs = []
for s in [mpf(2) ** -k for k in (3, 5, 7, 9, 11, 13)]:
    tt, rr, w = contact(s, guess)
    guess = [tt, rr]
    imw = [im(c) for c in w]
    # Im w = m1 v1 + m2 v2 exactly (pi_s(Im w) = 0)
    m1, m2 = coords(imw)
    assert max(fabs(c) for c in pi_s(imw)) < mpf(10) ** -35 * s ** 3
    assert m1 > 0 and m2 > 0
    contacts[s] = w
    print("    %8s %13s %13s %10s %10s   %s" % (nstr(s, 4), nstr(tt, 10), nstr(rr, 10),
          nstr(m1 / s, 7), nstr(m2 / s, 7), nstr(fabs(tt - alpha) / s ** 2, 4)))
    errs.append((s, fabs(tt - alpha), fabs(rr - beta)))
print("  Im w / s -> (c1, c2) = (%s, %s): Im w lies in relint sigma for s > 0; tau has the sign"
      % (nstr(c1, 7), nstr(c2, 7)))
print("  of alpha for both signs of s (one side of the crossing).")
assert fabs(tt - alpha) < 1e-6 and fabs(rr - beta) < 1e-6
assert all(e[1] / e[0] ** 2 < 2 and e[2] / e[0] ** 2 < 2 for e in errs)   # O(s^2)

# ---------------------------------------------------------------- 3. simple roots
print("=" * 100)
print("3. zeta = i w as a root of F(V omega + 2 pi i theta) = 0, theta = Re w / 2 pi, V = (v1|v2)")
V = [v1, v2]
for s, w in contacts.items():
    zeta = [1j * c for c in w]
    om = list(coords([re(c) for c in zeta]))
    th = [re(c) / (2 * pi) for c in w]
    res = max(fabs(c) for c in F([om[0] * V[0][k] + om[1] * V[1][k] + I2PI * th[k]
                                  for k in range(4)]))
    D = dF(zeta)
    J = D * matrix([[V[0][k], V[1][k]] for k in range(4)])
    dJ = J[0, 0] * J[1, 1] - J[0, 1] * J[1, 0]
    print("    s = %-9s Re omega = (%s, %s), residual %s, |det J| = %s, |det J|/s = %s" % (
        nstr(s, 4), nstr(om[0], 6), nstr(om[1], 6), nstr(res, 2), nstr(fabs(dJ), 4),
        nstr(fabs(dJ) / s, 6)))
    assert om[0] < 0 and om[1] < 0 and res < mpf(10) ** -35 and fabs(dJ) > mpf(10) ** -20

# ---------------------------------------------------------------- 4. control
print("=" * 100)
print("4. Control (Lemma E2, step 5): a real point where T(xi) cap span sigma = 0")
f_oval = np.array([abs(np.linalg.det(np.array([[float(c) for c in v1], [float(c) for c in v2],
                                                y, t]))) for y, t in zip(oval, TAN)])
j1 = int(np.argmax(f_oval))
xi1 = [mpf(c) for c in oval[j1]]
xi1 = [c for c in findroot(lambda a, b, c, d: F([a, b, c, d]) + [dot([a, b, c, d], xi1) - 1,
                                                                  dot([a, b, c, d],
                                                                      [mpf(cc) for cc in
                                                                       TAN[j1]])],
                           xi1, tol=mpf(10) ** -45)]
for eps in [mpf('0.01'), mpf('0.001')]:
    eta = [eps * mpf(random.uniform(-1, 1)) for _ in range(4)]
    th = [(xi1[k] + eta[k]) / (2 * pi) for k in range(4)]
    om = findroot(lambda a, b: F([a * V[0][k] + b * V[1][k] + I2PI * th[k] for k in range(4)]),
                  [mpc(0), mpc(0)], tol=mpf(10) ** -45)
    print("    |eta| ~ %s: root omega = (%s, %s), |Re omega| = %s" % (
        nstr(eps, 2), nstr(om[0], 6), nstr(om[1], 6), nstr(max(fabs(re(om[0])), fabs(re(om[1]))),
                                                          2)))
    assert max(fabs(re(om[0])), fabs(re(om[1]))) < mpf(10) ** -40

# ---------------------------------------------------------------- 5. exponential points
print("=" * 100)
print("5. Exponential points at the contact with s = 2^-5")
LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def Phi(y):
    f = F(y)
    return [f[i] + dot(LIN[i], y) + CON[i] for i in range(2)]


A1, B1 = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2, B2 = mpc('0.5', '-0.7'), mpc('1.1', '0.2')


def lg(z, zz):
    return log(zz) + log(z / zz)


def onW(sv):
    d1 = fabs(sv[1] - (A1 + B1 * sv[0])) / (fabs(sv[1]) + fabs(A1) + fabs(B1 * sv[0]))
    d2 = fabs(sv[3] - (A2 + B2 * sv[2])) / (fabs(sv[3]) + fabs(A2) + fabs(B2 * sv[2]))
    return max(d1, d2)


w = contacts[mpf(2) ** -5]
DEN = 2 ** 10
thf = [Fraction(round(float(re(c) / (2 * pi)) * DEN), DEN) for c in w]
th = [mpf(x.numerator) / x.denominator for x in thf]
zeta = [1j * c for c in w]
om0 = findroot(lambda a, b: F([a * V[0][k] + b * V[1][k] + I2PI * th[k] for k in range(4)]),
               list(coords([re(c) for c in zeta])), tol=mpf(10) ** -45)
om0 = [om0[0], om0[1]]
print("  theta rounded to 2^-10; omega0 = (%s, %s); Re omega0 < 0: %s" % (
    nstr(om0[0], 10), nstr(om0[1], 10), re(om0[0]) < 0 and re(om0[1]) < 0))
assert re(om0[0]) < 0 and re(om0[1]) < 0
print("    %12s %11s %9s %9s" % ("K", "|w/K-om0|", "res/K^2", "W defect"))
for K in [DEN * 10 ** j for j in range(1, 6)]:
    k = [int(Fraction(K) * t) for t in thf]

    def y_of(a, b):
        t1, t2 = exp(a), exp(b)
        h = {"e1": [mpc(0), lg(A1 + B1 * t1, A1)], "e2": [lg((t1 - A1) / B1, -A1 / B1), mpc(0)],
             "-e1-e2": [mpc(0), lg(B1 + A1 * t1, B1)]}[CONE[0]]
        g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
             "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[CONE[1]]
        hh = h + g
        return [a * V[0][i] + b * V[1][i] + hh[i] + I2PI * k[i] for i in range(4)]
    sol = findroot(lambda a, b: Phi(y_of(a, b)), [K * om0[0], K * om0[1]], tol=mpf(10) ** -40,
                   maxsteps=200)
    x = [sol[0], sol[1]]
    yy = y_of(*x)
    res = max(fabs(c) for c in Phi(yy)) / K ** 2
    dev = max(fabs(x[0] / K - om0[0]), fabs(x[1] / K - om0[1]))
    sv = [exp(c) for c in yy]
    print("    %12d %11s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(onW(sv), 2)))
    assert res < mpf(10) ** -30 and re(x[0]) < 0 and re(x[1]) < 0 and onW(sv) < 1e-30

# ---------------------------------------------------------------- 6. other contacts
print("=" * 100)
print("6. Other contacts: 100 random theta in [-1,1]^4 per cone, 8 random Newton starts each")
for n0, va in RAYS1.items():
    for n1, vb in RAYS2.items():
        VV = [va, vb]
        hits = 0
        for t in range(100):
            theta = [mpf(random.uniform(-1, 1)) for _ in range(4)]
            found = False
            for s_ in range(8):
                st = [mpc(random.uniform(-4, 4), random.uniform(-4, 4)),
                      mpc(random.uniform(-4, 4), random.uniform(-4, 4))]
                try:
                    rt = findroot(lambda a, b: F([a * VV[0][k] + b * VV[1][k] + I2PI * theta[k]
                                                  for k in range(4)]), st, tol=mpf(10) ** -30,
                                  maxsteps=50)
                except Exception:
                    continue
                if re(rt[0]) < -1e-6 and re(rt[1]) < -1e-6:
                    found = True
                    break
            hits += found
        assert (hits > 0) == (len(cross[(n0, n1)]) > 0)
        print("    cone(%-6s,%-6s): theta with a root in the open negative orthant: %3d of 100" % (
            n0, n1, hits))
print("=" * 100)
print("Eight of the nine cones meet the real tangent planes of the oval in their relative interior.")
print("At such a crossing, Lemma E2chi gives simple contacts in the real-part regime, and Theorem")
print("E_m gives exponential points: no Kronecker chart and no Gallinaro theorem.  Away from the")
print("crossings the imaginary-regime roots have Re omega = 0, as Lemma E2 says.  Here the cones")
print("with a crossing in their relative interior are exactly those where the random search of")
print("part 6 finds contacts.")
