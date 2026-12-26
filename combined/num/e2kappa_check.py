"""Numerical check of Lemma E2kappa (PRODUCTS_SURFACE.md section 2b): a singular branch with a real
tangent line, here a REAL cusp of a REAL cone, gives E_m contacts at second order.

Setting (n = 4), xi0 = (1, 2, 1, 1), all coefficients real:
  F1 = (a.y)^2 + (l.y)(b.y),   F2 = (l.y)(m.y) + Q2(y),   a, b, l orthogonal to xi0.
C is real, and P(C) has a real A_2 cusp at [xi0]: on {F2 = 0}, F1 = u^2 + c v^3 + ..., u = a.h,
h = v tau + u u~ + ..., with tau in ker(l, a) and l.u~ = 0, a.u~ = 1.  Its tangent plane
T_B = span(xi0, tau) is real, T_R = ker_R(l, a), and the real branch v = t^2, u = sqrt(-c) t^3
(c < 0) carries the smooth real points of C near xi0, where C is of real type: Re omega = 0.

Lemma E2kappa: with t = rho |s|^{1/m}, rho^{2m} = 1, the side s < 0 of the cusp (rho = +-i) consists
of non-real points of the real curve, and there
    Re omega = +- 2 pi sqrt(-c) |s|^{3/2} (LV)^{-1} (0, 1)^T + o(|s|^{3/2}),
in the coordinates x -> (l.x, a.x) of R^4 / T_R.  So a cone sigma whose image under these
coordinates contains +-(0, 1) in its interior carries E_m contacts, and the projected fan covers
R^2 (degree argument), so some cone does.

W = C1 x C2 (two lines).  Checks:
  1. C real, xi0 a real cusp (c < 0 real), real tangent plane.
  2. theta = xi0 + h tau (the real side): the roots near 0 have Re omega = 0 (real type).
  3. theta = xi0 - h tau: two roots, Re omega / h^{3/2} -> +- 2 pi sqrt(-c) (LV)^{-1}(0,1), at all
     nine cones; the good cones are those where (LV)^{-1}(0,1) has both entries of one sign.
  4. Exponential points at the good cones, for K = 2^14 * 10^j, j = 2..6.
  5. The |det|-weighted count of the cones whose image contains (0, 1), resp. -(0, 1).
"""
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, sqrt, pi, findroot, nstr, re, im, exp, log, fabs,
                    lu_solve)

mp.dps = 60
I2PI = 2j * pi


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


xi0 = [mpf(1), mpf(2), mpf(1), mpf(1)]
ua = [xi0[1], -xi0[0], mpf(0), mpf(0)]
ub = [mpf(0), mpf(0), xi0[3], -xi0[2]]
uc = [xi0[3], mpf(0), mpf(0), -xi0[0]]


def comb(c):
    return [c[0] * ua[k] + c[1] * ub[k] + c[2] * uc[k] for k in range(4)]


a = comb([mpf('0.6'), mpf('-0.2'), mpf('0.4')])
b = comb([mpf('-0.3'), mpf('0.5'), mpf('0.1')])
l = comb([mpf('0.27'), mpf('0.9'), mpf('-0.4')])
m = [mpf('-0.3'), mpf('0.6'), mpf('0.1'), mpf('0.5')]
BETA = (mpf('0.4'), mpf('-0.5'), mpf('0.2'), mpf('-0.1'))


def Q2(z):
    p, q, r = dot(ua, z), dot(ub, z), dot(uc, z)
    return BETA[0] * p * q + BETA[1] * q * q + BETA[2] * r * r + BETA[3] * p * r


def F(z):
    return [dot(a, z) ** 2 + dot(l, z) * dot(b, z), dot(l, z) * dot(m, z) + Q2(z)]


LIN = [[mpf('0.3'), mpf('0.1'), mpf('-0.4'), mpf('0.2')],
       [mpf('-0.1'), mpf('0.35'), mpf('0.15'), mpf('0.5')]]
CON = [mpf('0.25'), mpf('-0.15')]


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


M4 = matrix(4, 4)
rows = [l, a, xi0, [mpf('0.3'), mpf('-0.2'), mpf('0.7'), mpf('0.1')]]
for i in range(4):
    for k in range(4):
        M4[i, k] = rows[i][k]
tau = lu_solve(M4, matrix([0, 0, 0, 1]))
tau = [tau[k] for k in range(4)]
c = -Q2(tau) * dot(b, tau) / dot(m, xi0)
print("=" * 100)
print("1. A real cusp of a real cone")
print("  all coefficients real; grad F1(xi0) = 0, |grad F2(xi0)| =",
      nstr(max(fabs(dot(m, xi0) * l[k]) for k in range(4)), 5))
print("  real tangent direction tau =", [nstr(x, 6) for x in tau], "; cusp u^2 + c v^3 with c =",
      nstr(c, 8), "(< 0: the real branch is v = t^2 >= 0)")
assert c < 0


def roots_near(V, theta, h):
    def eqs(w0, w):
        return F([w0 * V[0][k] + w * V[1][k] + I2PI * theta[k] for k in range(4)])
    roots = []
    for st in ([h, h], [-h, h], [h, -h], [-h, -h], [h * 1j, h], [h, h * 1j], [0.5 * h, -0.3j * h],
               [-0.4j * h, 0.7 * h]):
        try:
            rt = findroot(eqs, [mpc(st[0]), mpc(st[1])], tol=mpf(10) ** -45, maxsteps=100)
        except Exception:
            continue
        rt = [rt[0], rt[1]]
        if max(fabs(x) for x in rt) < 50 * h and all(
                max(fabs(rt[i] - q[i]) for i in range(2)) > 1e-25 for q in roots):
            roots.append(rt)
    return roots


print("=" * 100)
print("2.-3. Contacts near 2 pi i xi0 on both sides of the cusp")
good, worst = [], mpf(0)
for n0, v0 in RAYS1.items():
    for n1, v in RAYS2.items():
        V = [v0, v]
        LV = matrix([[dot(l, v0), dot(l, v)], [dot(a, v0), dot(a, v)]])
        pred = LV ** -1 * matrix([0, 1])
        pred = [2 * pi * sqrt(-c) * pred[0], 2 * pi * sqrt(-c) * pred[1]]
        real_side = max(max(fabs(re(x)) for x in r) for r in
                        roots_near(V, [xi0[k] + mpf('1e-4') * tau[k] for k in range(4)], mpf('1e-4')))
        h = mpf('1e-6')
        rts = roots_near(V, [xi0[k] - h * tau[k] for k in range(4)], h)
        assert len(rts) == 2
        meas = sorted([[re(r[0]) / h ** mpf(1.5), re(r[1]) / h ** mpf(1.5)] for r in rts],
                      key=lambda x: x[0])
        p_sorted = sorted([pred, [-pred[0], -pred[1]]], key=lambda x: x[0])
        dev = max(fabs(meas[i][j] - p_sorted[i][j]) for i in range(2) for j in range(2)) / \
            max(fabs(x) for x in pred)
        worst = max(worst, dev)
        ok = pred[0] * pred[1] > 0
        if ok:
            good.append((n0, n1))
        print("  cone(%-6s,%-6s): real side max|Re w| = %8s | Re w/h^1.5 at h=1e-6: (%s, %s) and"
              " (%s, %s); predicted +-(%s, %s) %s" % (
                  n0, n1, nstr(real_side, 2), nstr(meas[0][0], 6), nstr(meas[0][1], 6),
                  nstr(meas[1][0], 6), nstr(meas[1][1], 6), nstr(pred[0], 6), nstr(pred[1], 6),
                  "good" if ok else ""))
        assert real_side < 1e-25
print("  max relative deviation from the prediction at h = 1e-6 (the next term is O(h): c4 is real):",
      nstr(worst, 3))
assert worst < 1e-2
print("  good cones:", good)
assert good
# 5. degree count
cnt = {1: 0, -1: 0}
for n0, v0 in RAYS1.items():
    for n1, v in RAYS2.items():
        LV = matrix([[dot(l, v0), dot(l, v)], [dot(a, v0), dot(a, v)]])
        for sg in (1, -1):
            cc = LV ** -1 * matrix([0, sg])
            if cc[0] > 0 and cc[1] > 0:
                cnt[sg] += abs(LV[0, 0] * LV[1, 1] - LV[0, 1] * LV[1, 0])
print("  |det|-weighted number of cones whose image contains (0,1): %s, -(0,1): %s" % (
    nstr(cnt[1], 4), nstr(cnt[-1], 4)))
assert fabs(cnt[1] - cnt[-1]) < 1e-30 and cnt[1] > 0

print("=" * 100)
print("4. Exponential points at the good cones")
for (n0, n1) in good:
    v0, v = RAYS1[n0], RAYS2[n1]
    V = [v0, v]
    h = mpf(1) / 2 ** 9
    theta = [xi0[k] - h * tau[k] for k in range(4)]
    DEN = 2 ** 14
    theta_frac = [Fraction(round(float(t) * DEN), DEN) for t in theta]
    th = [mpf(x.numerator) / x.denominator for x in theta_frac]
    rts = [r for r in roots_near(V, th, h) if re(r[0]) < 0 and re(r[1]) < 0]
    assert rts
    w0, w = rts[0]
    print("  cone(%s, %s): theta = xi0 - 2^-9 tau rounded to 2^-14; contact omega0 = (%s, %s)" % (
        n0, n1, nstr(w0, 8), nstr(w, 8)))
    print("    %13s %10s %9s %9s" % ("K", "|w/K-om0|", "res/K^2", "W defect"))
    # Newton from K*omega0; near the cusp the basin is small, so fall back on continuation
    # downwards in K, carrying the O(1) correction found at the next larger K
    rows_out, corr = [], [mpc(0), mpc(0)]
    for K in reversed([DEN * 10 ** j for j in range(2, 7)]):
        k = [int(Fraction(K) * t) for t in theta_frac]

        def y_of(x0, x1):
            hh = logh(n0, n1, exp(x0), exp(x1))
            return [x0 * v0[i] + x1 * v[i] + hh[i] + I2PI * k[i] for i in range(4)]
        try:
            sol = findroot(lambda x0, x1: Phi(y_of(x0, x1)), [K * w0, K * w],
                           tol=mpf(10) ** -40, maxsteps=200)
        except ValueError:
            sol = findroot(lambda x0, x1: Phi(y_of(x0, x1)),
                           [K * w0 + corr[0], K * w + corr[1]], tol=mpf(10) ** -40, maxsteps=200)
        x = [sol[0], sol[1]]
        corr = [x[0] - K * w0, x[1] - K * w]
        yy = y_of(*x)
        res = max(fabs(cc) for cc in Phi(yy)) / K ** 2
        dev = max(fabs(x[0] / K - w0), fabs(x[1] / K - w))
        s = [exp(cc) for cc in yy]
        rows_out.append((K, dev, res, onW(s)))
        assert res < mpf(10) ** -30 and re(x[0]) < 0 and re(x[1]) < 0 and onW(s) < 1e-35
    for (K, dev, res, wd) in reversed(rows_out):
        print("    %13d %10s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(wd, 2)))
print("=" * 100)
print("C is real and of real type at the smooth real points of the cusp branch, where Re omega = 0;")
print("on the other side of the cusp the non-real points give contacts with Re omega ~ |s|^{3/2},")
print("and the cones whose image contains +-(0, 1) carry E_m exponential points.")
