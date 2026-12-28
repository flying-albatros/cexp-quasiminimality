"""Lemma FC and Corollary RP (PRODUCTS_SURFACE.md, section 2i): an irrational real plane.

X = {(y4 - c0) l1(y) = 1, (y2 - al*y3 - c2) l2(y) = 1}, al = sqrt(2). Its asymptotic cone contains
the real plane Q_C = {y4 = 0, y2 = al*y3}, Q = span(e1, al*e2 + e3): irrational, in the one rational
hyperplane q^perp with q = e4, and Q meets Q^4 in the line Q e1. Both next-order constants are
constant on Q_C (c' = -c0, c'' = -c2), the rigid case.
W = {w2 = b + (w4 - ws)(1 + 1/w1), w3 = c + (w4 - ws)}, ws = e^{c0}. The coincidence fibre
chi^{-1}(ws), chi = w4, is the single coset F = {(t, b, c, ws)} of T_{e1}. On F the second row
h_F = log b - al*log c is constant, and Re(h_F - c2) != 0, so the chart of Corollary GG at F has
no points. Lemma FC: at one end of F (here w1 -> 0, the ray -e1) the boundary curve
D = {(b + tau, c, ws)} is a coincidence curve (chi = ws on it), in case (alpha) of Theorem LS2,
since e1 lies in Q. We check:
 1. the boundary curves over +e1 and -e1 (which one has chi constant);
 2. exponential points y in X with e^y in W near D, by Newton in (u, tau), u = w1, with
    |u| ~ 1/K as Theorem LS2(alpha) predicts for k = 1.
"""
import mpmath as mp

mp.mp.dps = 80
al = mp.sqrt(2)
c0 = mp.mpc(0.3, 0.2)
ws = mp.exp(c0)
b = mp.mpc(1.5, 0.5)
cc = mp.mpc(0.7, -0.4)
c2 = mp.mpc(0.4, 0.1)
L1 = [mp.mpc(1, 0.3), mp.mpc(2, 0), mp.mpc(-1, 0.5), mp.mpc(3, 0)]
L2 = [mp.mpc(2, 0), mp.mpc(-1, 0.2), mp.mpc(1, 0), mp.mpc(1, -0.7)]


def lin(L, y):
    return sum(L[i] * y[i] for i in range(4))


def wpt(u, tau):
    # the chart at D: u = w1 (transversal), tau = (w4 - ws)/u (coordinate along D)
    s = tau * u
    return [u, b + s * (1 + 1 / u), cc + s, ws + s]


def onW(w):
    return max(abs(w[1] - b - (w[3] - ws) * (1 + 1 / w[0])), abs(w[2] - cc - (w[3] - ws)))


print("1. Boundary curves of W over the rays +e1 and -e1")
for sgn, name in ((1, "+e1 (w1 -> oo)"), (-1, "-e1 (w1 -> 0)")):
    vals = []
    for sig in (mp.mpf(0.2), mp.mpc(-0.1, 0.3), mp.mpc(0.4, -0.2)):
        if sgn == 1:
            w1 = mp.mpf(10) ** 12
            w4 = ws + sig
        else:
            w1 = mp.mpf(10) ** -12
            w4 = ws + sig * w1
        w = [w1, b + (w4 - ws) * (1 + 1 / w1), cc + (w4 - ws), w4]
        vals.append((mp.nstr(w[1], 6), mp.nstr(w[2], 6), mp.nstr(w[3], 6)))
    chis = [v[2] for v in vals]
    print("  ray %-15s limits of (w2, w3, w4):" % name)
    for v in vals:
        print("     ", v)
    print("    chi = w4 constant on this curve:", len(set(chis)) == 1)

print("\n2. Exponential points near D (k4 = 0, since log ws = c0)")
R0 = mp.exp(mp.re(c2) + al * mp.log(abs(cc)))
print("  |b| = %s, required |b + tau| = %s (so Re(h_F - c2) = %s != 0)"
      % (mp.nstr(abs(b), 8), mp.nstr(R0, 8), mp.nstr(mp.log(abs(b)) - mp.re(c2) - al * mp.log(abs(cc)), 6)))


def eqs(u, tau, k):
    w = wpt(u, tau)
    y = [mp.log(w[i]) + 2j * mp.pi * k[i] for i in range(4)]
    return [(y[3] - c0) * lin(L1, y) - 1, (y[1] - al * y[2] - c2) * lin(L2, y) - 1], y, w


def newton(u, tau, k, it=60):
    for _ in range(it):
        f, y, w = eqs(u, tau, k)
        h = mp.mpf(10) ** -45
        fu, _, _ = eqs(u * (1 + h), tau, k)
        ft, _, _ = eqs(u, tau + h, k)
        J = mp.matrix([[(fu[0] - f[0]) / (u * h), (ft[0] - f[0]) / h],
                       [(fu[1] - f[1]) / (u * h), (ft[1] - f[1]) / h]])
        d = mp.lu_solve(J, mp.matrix([-f[0], -f[1]]))
        u, tau = u + d[0], tau + d[1]
        if max(abs(d[0] / u), abs(d[1])) < mp.mpf(10) ** -60:
            break
    f, y, w = eqs(u, tau, k)
    return u, tau, f, y, w, J


worst_res, worst_w, ratios = 0, 0, []
for K in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8):
    for frac in (mp.mpf(0.37), mp.mpf(-0.61)):
        k3 = K
        k2 = int(mp.nint(al * k3))
        k1 = int(mp.nint(frac * K))
        k = [k1, k2, k3, 0]
        theta = 2 * mp.pi * (al * k3 - k2)
        phi = mp.im(c2) + al * mp.arg(cc) + theta
        tau0 = R0 * mp.exp(1j * phi) - b
        # put the principal branch of log w2 on the right sheet
        k[1] += int(mp.nint((phi - mp.arg(b + tau0)) / (2 * mp.pi)))
        # leading-order u from row 1: (tau u / ws) l1(y) = 1, with y ~ 2 pi i k
        y0 = [2j * mp.pi * k[i] for i in range(4)]
        y0[0] += mp.log(mp.mpf(1) / K)
        u0 = ws / (tau0 * lin(L1, y0))
        u, tau, f, y, w, J = newton(u0, tau0, k)
        res = max(abs(f[0]), abs(f[1]))
        worst_res = max(worst_res, res)
        worst_w = max(worst_w, onW(w))
        ratios.append(abs(u) * K)
        ny = mp.sqrt(sum(abs(t) ** 2 for t in y))
        print("  K=%-9d k1=%-9d |u|K=%-10s tau=%-28s |tau-tau0|=%-9s res=%-9s |y|/K=%s"
              % (K, k1, mp.nstr(abs(u) * K, 6), mp.nstr(tau, 8), mp.nstr(abs(tau - tau0), 3),
                 mp.nstr(res, 3), mp.nstr(ny / K, 6)))
        assert res < mp.mpf(10) ** -30
        assert abs(tau - tau0) < 50 / mp.log(K)
        assert 0.01 < abs(u) * K < 100
        # the second row really sits on the required circle |b + tau| = R0
        assert abs(abs(w[1]) - R0) < 50 * abs(u) + 50 / K

print("\n  max residual %s, max distance of e^y from W %s" % (mp.nstr(worst_res, 3), mp.nstr(worst_w, 3)))
print("  |u|K stays in [%s, %s]: log|u| = -log K + O(1), as in Theorem LS2(alpha) with k = 1"
      % (mp.nstr(min(ratios), 4), mp.nstr(max(ratios), 4)))
assert worst_w < mp.mpf(10) ** -40
print("OK")
