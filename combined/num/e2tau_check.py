"""Numerical check of Lemma E2tau (PRODUCTS_SURFACE.md section 2a): a smooth real point of a
non-real component of C whose tangent plane is real (the component is tangent to its conjugate).

Setting (n = 4).  F_k = (r_k.z)(m_k.z) + Q_k(z), k = 1, 2, with REAL r_1, r_2 (r_k.xi0 = 0) and
complex quadratic forms Q_k with xi0 in their kernel.  Then L(xi0) = ((m_k.xi0) r_k) is real up to
GL_2(C), so dim R(xi0) = 2 and Lemma E2 is blind at first order: Re omega vanishes to first order
at every cone.  But C is not real near xi0, and the second order gives
    Re omega = pi tau^2 alpha^2 (LV)^{-1} Im H(p, p) + O(tau^3),
where T_R = ker_R L = span(xi0, p), H = normalised Hessians, theta = xi0 + tau u, and
P u = alpha p + beta xi0 (P the projection onto T along span V).  With y := Im H(p, p) in the
coordinates x -> L x of R^4 / T_R, the cone sigma = cone(v1, v2) carries contacts near -xi0
(resp. xi0) with Re omega in the open negative orthant iff y (resp. -y) lies in relint
cone(L v1, L v2).  The images L(sigma) cover R^2 (degree argument), so some cone works unless y = 0
or y lies on the image of a ray.

W = C1 x C2 (two lines in (C^x)^2), whose nine cones all project injectively here.
Checks:
  1. dim R = 2: the real row space has rank 2; y != 0.
  2. At all nine cones: Re omega / tau^2 -> pi alpha^2 (LV)^{-1} y (exact contacts, tau -> 0).
  3. At the good cone(s): exponential points for K = 2^12 * 10^j, j = 1..5.
  4. Control: at the other cones no contact of the branch has Re omega in the open orthant for
     |tau| <= 0.01, near xi0 or near -xi0.
"""
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, sqrt, pi, findroot, nstr, re, im, exp, log, fabs)

mp.dps = 60
I2PI = 2j * pi


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


xi0 = [mpf(1), mpf(2), mpf(1), mpf(1)]
r1 = [mpf(1), mpf(1), mpf(-3), mpf(0)]
r2 = [mpf(1), mpf(0), mpf(1), mpf(-2)]
p_hat = [mpf(2), mpf(-2), mpf(0), mpf(1)]
assert dot(r1, xi0) == 0 and dot(r2, xi0) == 0 and dot(r1, p_hat) == 0 and dot(r2, p_hat) == 0
m1 = [mpc('0.5', '0.1'), mpc('0.2'), mpc('0.4', '-0.3'), mpc('-0.2', '0.6')]
m2 = [mpc('-0.3', '0.2'), mpc('0.6'), mpc('0.1', '0.4'), mpc('0.5', '-0.1')]
ua = [xi0[1], -xi0[0], mpf(0), mpf(0)]
ub = [mpf(0), mpf(0), xi0[3], -xi0[2]]
uc = [xi0[3], mpf(0), mpf(0), -xi0[0]]
ALPHA = (mpc('0.7', '0.4'), mpc('-0.2', '0.5'), mpc('0.3', '-0.6'), mpc('0.25', '0.15'))
BETA = (mpc('0.4', '0.1'), mpc('-0.5', '0.3'), mpc('0.2', '0.2'), mpc('-0.1', '0.35'))


def Q1(z):
    a, b, c = dot(ua, z), dot(ub, z), dot(uc, z)
    return ALPHA[0] * a * a + ALPHA[1] * b * c + ALPHA[2] * c * c + ALPHA[3] * a * b


def Q2(z):
    a, b, c = dot(ua, z), dot(ub, z), dot(uc, z)
    return BETA[0] * a * b + BETA[1] * b * b + BETA[2] * c * c + BETA[3] * a * c


def F(z):
    return [dot(r1, z) * dot(m1, z) + Q1(z), dot(r2, z) * dot(m2, z) + Q2(z)]


LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def Phi(y):
    f = F(y)
    return [f[i] + dot(LIN[i], y) + CON[i] for i in range(2)]


A1, B1 = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2, B2 = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}


def onW(s):
    d1 = fabs(s[1] - (A1 + B1 * s[0])) / (fabs(s[1]) + fabs(A1) + fabs(B1 * s[0]))
    d2 = fabs(s[3] - (A2 + B2 * s[2])) / (fabs(s[3]) + fabs(A2) + fabs(B2 * s[2]))
    return max(d1, d2)


def logh(n0, n1, t1, t2):
    def lg(z, z0):
        return log(z0) + log(z / z0)
    h = {"e1": [mpc(0), lg(A1 + B1 * t1, A1)], "e2": [lg((t1 - A1) / B1, -A1 / B1), mpc(0)],
         "-e1-e2": [mpc(0), lg(B1 + A1 * t1, B1)]}[n0]
    g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
         "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[n1]
    return h + g


def Lx(x):
    return [dot(r1, x), dot(r2, x)]


# normalised Hessians on T: G_k = F_k/(m_k.xi0) has gradient r_k at xi0; on T, H_k(p,p) = 2Q_k(p)/(m_k.xi0)
y_vec = [im(2 * Q1(p_hat) / dot(m1, xi0)), im(2 * Q2(p_hat) / dot(m2, xi0))]
print("=" * 100)
print("1. First-order data")
print("  L(xi0) = diag(m_k.xi0) (r1; r2): real up to GL_2(C), so dim R = 2 (r1, r2 independent)")
print("  T_R = span(xi0, p), p =", [str(int(x)) for x in p_hat])
print("  y := Im H(p, p) in the coordinates x -> (r1.x, r2.x):", [nstr(c, 8) for c in y_vec])
assert max(fabs(c) for c in y_vec) > 1e-3


def contact(V, theta, start=(0, 0)):
    def eqs(w0, w):
        return F([w0 * V[0][k] + w * V[1][k] + I2PI * theta[k] for k in range(4)])
    s = findroot(eqs, [mpc(start[0]), mpc(start[1])], tol=mpf(10) ** -50, maxsteps=60)
    return s[0], s[1]


def transverse(V):
    g = [mpf('0.3'), mpf('-0.7'), mpf('0.45'), mpf('0.2')]
    basis = []
    for b in [V[0], V[1], xi0]:
        b = [mpf(x) for x in b]
        for c in basis:
            b = [b[k] - dot(b, c) * c[k] for k in range(4)]
        nb = sqrt(dot(b, b))
        basis.append([x / nb for x in b])
    for c in basis:
        g = [g[k] - dot(g, c) * c[k] for k in range(4)]
    ng = sqrt(dot(g, g))
    return [x / ng for x in g]


def predicted(V, u):
    """pi alpha^2 (LV)^{-1} y, with P u = alpha p + beta xi0."""
    LV = matrix([[dot(r1, V[0]), dot(r1, V[1])], [dot(r2, V[0]), dot(r2, V[1])]])
    # P u = u - V (LV)^{-1} L u, which lies in T_R = span(xi0, p)
    c = LV ** -1 * matrix(Lx(u))
    Pu = [u[k] - c[0] * V[0][k] - c[1] * V[1][k] for k in range(4)]
    # solve Pu = alpha p + beta xi0 by least squares on two coordinates
    M = matrix([[p_hat[0], xi0[0]], [p_hat[3], xi0[3]]])
    ab = M ** -1 * matrix([Pu[0], Pu[3]])
    res = max(fabs(Pu[k] - ab[0] * p_hat[k] - ab[1] * xi0[k]) for k in range(4))
    assert res < 1e-40
    return [pi * ab[0] ** 2 * x for x in (LV ** -1 * matrix(y_vec))], LV


print("=" * 100)
print("2. The second-order law: Re omega / tau^2 at theta = xi0 + tau u (mean over tau = +-1e-5)")
print("  %-18s %8s | %28s | %28s | %s" % ("cone", "det LV", "measured", "predicted", "good at"))
good = []
worst = mpf(0)
for n0, v0 in RAYS1.items():
    for n1, v in RAYS2.items():
        V = [v0, v]
        u = transverse(V)
        pred, LV = predicted(V, u)
        vals = []
        for tau in (mpf('1e-5'), mpf('-1e-5')):
            w0, w = contact(V, [xi0[k] + tau * u[k] for k in range(4)])
            vals.append([re(w0) / tau ** 2, re(w) / tau ** 2])
        meas = [(vals[0][i] + vals[1][i]) / 2 for i in range(2)]
        where = None
        if pred[0] < 0 and pred[1] < 0:
            where = "+xi0"
        elif pred[0] > 0 and pred[1] > 0:
            where = "-xi0"
        if where:
            good.append((n0, n1, where))
        print("  cone(%-6s,%-6s) %8s | %13s %14s | %13s %14s | %s" % (
            n0, n1, nstr(LV[0, 0] * LV[1, 1] - LV[0, 1] * LV[1, 0], 3), nstr(meas[0], 8),
            nstr(meas[1], 8), nstr(pred[0], 8), nstr(pred[1], 8), where or "-"))
        dev = max(fabs(meas[i] - pred[i]) for i in range(2)) / max(fabs(c) for c in pred)
        worst = max(worst, dev)
        assert dev < 1e-5
print("  good cones:", good)
assert good
print("  max relative deviation measured/predicted over the nine cones: %s" % nstr(worst, 3))
# the degree of the projected fan: |det|-weighted counts of the cones whose image contains -y and +y
cnt = {+1: 0, -1: 0}
for n0, v0 in RAYS1.items():
    for n1, v in RAYS2.items():
        LV = matrix([[dot(r1, v0), dot(r1, v)], [dot(r2, v0), dot(r2, v)]])
        for sg in (1, -1):
            c = LV ** -1 * matrix([sg * y_vec[0], sg * y_vec[1]])
            if c[0] > 0 and c[1] > 0:
                cnt[sg] += abs(LV[0, 0] * LV[1, 1] - LV[0, 1] * LV[1, 0])
print("  |det|-weighted number of cones over -y: %s, over +y: %s (equal: the projected fan is"
      " balanced, of constant degree)" % (nstr(cnt[-1], 3), nstr(cnt[1], 3)))
assert cnt[1] == cnt[-1] and cnt[1] > 0

print("=" * 100)
print("3. Exponential points at the good cones")
for (n0, n1, where) in good:
    v0, v = RAYS1[n0], RAYS2[n1]
    V = [v0, v]
    u = transverse(V)
    sgn0 = 1 if where == "+xi0" else -1
    base = [sgn0 * x for x in xi0]
    pred, _ = predicted(V, u)
    best, cur = None, (0, 0)
    for j in range(1, 81):
        tau = mpf(j) / 400
        cur = contact(V, [base[k] + tau * u[k] for k in range(4)], start=cur)
        a, b = re(cur[0]), re(cur[1])
        pa, pb = [-sgn0 * 0 + c * tau ** 2 for c in pred]
        if sgn0 < 0:
            pa, pb = -pa, -pb
        if a < 0 and b < 0 and fabs(a - pa) < mpf('0.3') * fabs(pa) and fabs(b - pb) < mpf('0.3') * fabs(pb):
            best = (tau, cur)
    tau, start = best
    DEN = 2 ** 12
    theta_frac = [Fraction(round(float(base[k] + tau * u[k]) * DEN), DEN) for k in range(4)]
    theta = [mpf(x.numerator) / x.denominator for x in theta_frac]
    w0, w = contact(V, theta, start=start)
    print("  cone(%s, %s) near %s: tau = %s, theta rounded to 2^-12" % (n0, n1, where, nstr(tau, 4)))
    print("    exact contact omega0 = (%s, %s);  Re omega0 < 0: %s" % (nstr(w0, 10), nstr(w, 10),
                                                                       re(w0) < 0 and re(w) < 0))
    assert re(w0) < 0 and re(w) < 0
    print("    %10s %24s %24s %10s %9s %9s" % ("K", "w1/K", "w2/K", "|w/K-om0|", "res/K^2", "W defect"))
    for K in [DEN * 10 ** j for j in range(1, 6)]:
        k = [int(Fraction(K) * t) for t in theta_frac]

        def y_of(x0, x1):
            hh = logh(n0, n1, exp(x0), exp(x1))
            return [x0 * v0[i] + x1 * v[i] + hh[i] + I2PI * k[i] for i in range(4)]
        sol = findroot(lambda x0, x1: Phi(y_of(x0, x1)), [K * w0, K * w], tol=mpf(10) ** -45,
                       maxsteps=100)
        x = [sol[0], sol[1]]
        yy = y_of(*x)
        res = max(fabs(c) for c in Phi(yy)) / K ** 2
        dev = max(fabs(x[0] / K - w0), fabs(x[1] / K - w))
        s = [exp(c) for c in yy]
        print("    %10d %24s %24s %10s %9s %9s" % (K, nstr(x[0] / K, 12), nstr(x[1] / K, 12),
                                                  nstr(dev, 3), nstr(res, 2), nstr(onW(s), 2)))
        assert res < mpf(10) ** -35 and re(x[0]) < 0 and re(x[1]) < 0 and onW(s) < 1e-40

print("=" * 100)
print("4. Control: the other cones, near xi0 and near -xi0, |tau| <= 0.01 (continuation)")
gset = {(a, b) for (a, b, _) in good}
for n0, v0 in RAYS1.items():
    for n1, v in RAYS2.items():
        if (n0, n1) in gset:
            continue
        V = [v0, v]
        u = transverse(V)
        hits = 0
        for sgn0 in (1, -1):
            base = [sgn0 * x for x in xi0]
            for sg in (1, -1):
                cur = (0, 0)
                for j in range(1, 101):
                    tau = sg * mpf(j) / 10000
                    cur = contact(V, [base[k] + tau * u[k] for k in range(4)], start=cur)
                    if re(cur[0]) < 0 and re(cur[1]) < 0:
                        hits += 1
        print("  cone(%-6s,%-6s): orthant contacts near +-xi0 with |tau| <= 0.01: %d of 400" % (n0, n1, hits))
        assert hits == 0
print("=" * 100)
print("dim R = 2 at xi0, so Lemma E2 is blind at first order at every cone; the second order puts")
print("Re omega on the ray -(LV)^{-1} y (resp. +) and the cones whose image contains -+y carry E_m points.")
