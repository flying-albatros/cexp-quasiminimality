"""Proposition BC2_i (PRODUCTS_SURFACE.md, section 4b): a curve in the fibre of chi, s = 2.

X = X1 x X2 with X1 = {(y1 - a)(y2 - b) = e1} and X2 = {(y3 - c)(y4 - d) = e2}, a product of two
hyperbolas. Its cone at infinity contains the rational plane Pi_C = {y1 = y3 = 0}, Pi =
span(e2, e4), with q1 = e1, q2 = e3 and the constant coincidence value w* = (e^a, e^c): the rigid
case. At order 1/K the q-rows are y1 - a = e1/(y2 - b), y3 - c = e2/(y4 - d), so the frozen term
n(xi) is proportional to (e1/xi2, e2/xi4): constant along the branch at fixed xi, with a
direction that moves with xi.
W = {w1 = A + (w3 - C)(1 + w2), w4 = B + w2 + w3}, A = e^a, C = e^c. Then chi = (w1, w3) has the
curve F = {(A, g, C, B + g + C)} in its fibre over w*, so Corollary GG (isolated point
coincidences) does not apply. Near F, with t = w3 - C, f = log(chi/w*) = t (g(gam) + O(t)),
g(gam) = ((1 + gam)/A, 1/C), and [g] : F -> P^1 is not constant.
Proposition BC2_i: where [g(gam1)] = [n(xi)], there are exponential points with |t| ~ 1/K.
We check:
 1. [g] on F and the predicted gam1(xi);
 2. points by Newton in (t, gam), for two directions xi and K up to 10^8, |t| K bounded,
    gam -> gam1(xi).
"""
import mpmath as mp

mp.mp.dps = 80
a, b = mp.mpc(0.3, 0.4), mp.mpc(-0.7, 0.2)
c, d = mp.mpc(-0.2, 0.5), mp.mpc(0.4, -0.3)
e1, e2 = mp.mpc(1.3, -0.4), mp.mpc(0.6, 0.9)
A, C = mp.exp(a), mp.exp(c)
B = mp.mpc(0.8, 0.1)


def wpt(t, gam):
    return [A + t * (1 + gam), gam, C + t, B + gam + C + t]


def onW(w):
    return max(abs(w[0] - A - (w[2] - C) * (1 + w[1])), abs(w[3] - B - w[1] - w[2]))


def eqs(t, gam, k):
    w = wpt(t, gam)
    y = [mp.log(w[i]) + 2j * mp.pi * k[i] for i in range(4)]
    return [(y[0] - a) * (y[1] - b) - e1, (y[2] - c) * (y[3] - d) - e2], y, w


def newton(t, gam, k, it=80):
    for _ in range(it):
        f, y, w = eqs(t, gam, k)
        h = mp.mpf(10) ** -45
        ft, _, _ = eqs(t * (1 + h), gam, k)
        fg, _, _ = eqs(t, gam + h, k)
        J = mp.matrix([[(ft[0] - f[0]) / (t * h), (fg[0] - f[0]) / h],
                       [(ft[1] - f[1]) / (t * h), (fg[1] - f[1]) / h]])
        dx = mp.lu_solve(J, mp.matrix([-f[0], -f[1]]))
        t, gam = t + dx[0], gam + dx[1]
        if max(abs(dx[0] / t), abs(dx[1])) < mp.mpf(10) ** -60:
            break
    f, y, w = eqs(t, gam, k)
    return t, gam, f, y, w


print("1. [g] on F: [g(gam)] = [(1 + gam) C / A : 1], not constant")
for gam in (mp.mpf(0.5), mp.mpc(-0.3, 1), mp.mpf(2)):
    print("   gam = %-12s [g] = %s" % (mp.nstr(gam, 4), mp.nstr((1 + gam) * C / A, 8)))

print("\n2. Exponential points near F (k1 = k3 = 0, since log A = a and log C = c)")
worst_res, worst_w, ratios = 0, 0, []
for (x2, x4) in ((mp.mpf(1), mp.mpf('0.6')), (mp.mpf(1), mp.mpf('-1.7'))):
    # [n(xi)] = [e1/xi2 : e2/xi4]; [g(gam1)] = [n] gives gam1 = A e1 xi4/(C e2 xi2) - 1
    gam1 = A * e1 * x4 / (C * e2 * x2) - 1
    print("  xi = (0, %s, 0, %s): gam1 = %s" % (x2, x4, mp.nstr(gam1, 10)))
    for K in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8):
        k = [0, int(mp.nint(x2 * K)), 0, int(mp.nint(x4 * K))]
        t0 = C * e2 / (2j * mp.pi * k[3])
        t, gam, f, y, w = newton(t0, gam1, k)
        res = max(abs(f[0]), abs(f[1]))
        worst_res = max(worst_res, res)
        worst_w = max(worst_w, onW(w))
        ratios.append(abs(t) * K)
        print("    K=%-9d |t|K=%-10s gam=%-26s |gam-gam1|=%-9s res=%s"
              % (K, mp.nstr(abs(t) * K, 6), mp.nstr(gam, 8), mp.nstr(abs(gam - gam1), 3),
                 mp.nstr(res, 3)))
        assert res < mp.mpf(10) ** -30
        assert abs(gam - gam1) < 20 * mp.log(K) / K
        assert 0.01 < abs(t) * K < 100

print("\n  max residual %s, max distance of e^y from W %s" % (mp.nstr(worst_res, 3), mp.nstr(worst_w, 3)))
print("  |t|K in [%s, %s]: |t| ~ 1/K (k = 1), gam -> gam1(xi), which moves with xi"
      % (mp.nstr(min(ratios), 4), mp.nstr(max(ratios), 4)))
assert worst_w < mp.mpf(10) ** -40
print("OK")
