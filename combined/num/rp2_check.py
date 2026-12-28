"""Corollary RP2 (PRODUCTS_SURFACE.md, section 2i): a rational plane with a moving coincidence value.

X = {(y3 - c0) l1(y) = 1, y4 l2(y) + mu(y) = 0}. Its asymptotic cone contains the rational plane
Pi_C = {y3 = y4 = 0}, Pi = span(e1, e2), s = 2 with q1 = e3, q2 = e4. Along the end over Pi,
y3 -> c0 (constant) and y4 -> -mu/l2 (a non-constant function of the direction), so the
coincidence value w*(xi) = (e^{c0}, e^{-mu(xi)/l2(xi)}) moves inside the coset {w3 = kap}.
W = {w3 = kap + (w4 - a) w1, w2 = 1 + w1 + w4}, kap = e^{c0}. On chi'^{-1}(kap) = {w3 = kap} the
second character w4 is constant (= a), so the moving w*(xi) is omitted for generic xi, and
Corollary GG gives nothing. The boundary curve over -e1 (w1 -> 0) is D = {(1 + g, kap, g)}: w3 = kap
on it and w4 = g is not constant. Corollary RP2: the chart of Theorem LS2(alpha) with the rational
second row q'' = e4 applies at D. In the rigid structure the L-coefficient of the frozen term has
first component d_V c' = 0, so the transversality hypothesis of Theorem BC2(a) fails at D.
We check:
 1. the boundary curves over +e1 and -e1;
 2. Df at a point of D (f is etale) and the frozen direction nu (tangent to f(D));
 3. exponential points with e^y -> D, |u| ~ 1/K, by Newton in (u, g).
"""
import mpmath as mp

mp.mp.dps = 80
c0 = mp.mpc(0.3, 0.2)
kap = mp.exp(c0)
a = mp.mpc(0.6, -0.9)
L1 = [mp.mpc(1, 0.3), mp.mpc(2, 0), mp.mpc(-1, 0.5), mp.mpc(3, 0)]
L2 = [mp.mpc(2, 0), mp.mpc(-1, 0.2), mp.mpc(1, 0), mp.mpc(1, -0.7)]
MU = [mp.mpc(0.5, 1), mp.mpc(1, 0), mp.mpc(0, 0.4), mp.mpc(0.2, 0)]


def lin(L, y):
    return sum(L[i] * y[i] for i in range(4))


def wpt(u, g):
    return [u, 1 + u + g, kap + (g - a) * u, g]


def onW(w):
    return max(abs(w[2] - kap - (w[3] - a) * w[0]), abs(w[1] - 1 - w[0] - w[3]))


print("1. Boundary curves of W over the rays +e1 and -e1")
for sgn, name in ((1, "+e1 (w1 -> oo)"), (-1, "-e1 (w1 -> 0)")):
    rows = []
    for g in (mp.mpc(0.2, 0.1), mp.mpc(-0.5, 0.3), mp.mpc(1.4, -0.2)):
        if sgn == 1:
            w1 = mp.mpf(10) ** 12
            w4 = a + g / w1        # keeps w3 finite
        else:
            w1 = mp.mpf(10) ** -12
            w4 = g
        w = [w1, 1 + w1 + w4, kap + (w4 - a) * w1, w4]
        rows.append(w)
    print("  ray %-15s (w2, w3, w4) limits:" % name)
    for w in rows:
        print("     ", tuple(mp.nstr(t, 6) for t in w[1:]) if sgn == -1 else
              ("w2 ~ w1 -> oo", mp.nstr(w[2], 6), mp.nstr(w[3], 6)))
    if sgn == -1:
        print("    w3 = kap on D:", all(abs(w[2] - kap) < 1e-10 for w in rows),
              "; w4 varies:", abs(rows[0][3] - rows[1][3]) > 0.1)

print("\n2. f = log(chi/w*) at P = (u, g) = (0, g0) on D, and the frozen direction")
g0 = mp.mpc(-0.4, 1.1)
# f1 = log(w3/kap) = log(1 + (g - a)u/kap), f2 = log(w4/g0) = log(g/g0)
Df = mp.matrix([[(g0 - a) / kap, 0], [0, 1 / g0]])
print("  Df(P) =", [[mp.nstr(Df[i, j], 5) for j in range(2)] for i in range(2)],
      " det =", mp.nstr(mp.det(Df), 5))
print("  f(D) = {0} x C: tangent direction (0, 1)")
# rows on Pi: y3 - c0 - 1/l1 = 0, y4 + mu/l2 = 0; c(xi) = (-c0, mu(xi)/l2(xi)).
# The L-coefficient of the frozen term N is d_V c(xi0) with V = v_D = -e1 (the remark after BC2).
xi0 = [mp.mpf(1), mp.mpf(0.7), 0, 0]
h = mp.mpf(10) ** -30
c2 = lambda x: lin(MU, x) / lin(L2, x)
xm = [xi0[0] - h, xi0[1], 0, 0]
nu = (0, (c2(xm) - c2(xi0)) / h)
print("  nu = d_V c(xi0) = (%s, %s): the first component is 0 since c' = -c0 is constant,"
      % (nu[0], mp.nstr(nu[1], 6)))
print("  so nu is tangent to f(D) and Theorem BC2(a) does not apply as stated")
assert abs(nu[1]) > 1e-3

print("\n3. Exponential points near D")


def eqs(u, g, k):
    w = wpt(u, g)
    y = [mp.log(w[i]) + 2j * mp.pi * k[i] for i in range(4)]
    return [(y[2] - c0) * lin(L1, y) - 1, y[3] * lin(L2, y) + lin(MU, y)], y, w


def newton(u, g, k, it=80):
    for _ in range(it):
        f, y, w = eqs(u, g, k)
        hh = mp.mpf(10) ** -45
        fu, _, _ = eqs(u * (1 + hh), g, k)
        fg, _, _ = eqs(u, g + hh, k)
        J = mp.matrix([[(fu[0] - f[0]) / (u * hh), (fg[0] - f[0]) / hh],
                       [(fu[1] - f[1]) / (u * hh), (fg[1] - f[1]) / hh]])
        d = mp.lu_solve(J, mp.matrix([-f[0], -f[1]]))
        u, g = u + d[0], g + d[1]
        if max(abs(d[0] / u), abs(d[1])) < mp.mpf(10) ** -60:
            break
    f, y, w = eqs(u, g, k)
    return u, g, f, y, w


worst_res, worst_w, ratios, worst_dg = 0, 0, [], 0
for K in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8):
    for ratio in (mp.mpf(0.7), mp.mpf(-1.9)):
        k = [K, int(mp.nint(ratio * K)), 0, 0]
        xi = [mp.mpf(k[0]), mp.mpf(k[1]), 0, 0]
        # leading order: log g + 2 pi i k4 = -mu(xi)/l2(xi), u = kap/((g - a) l1(y))
        g_lead = mp.exp(-c2(xi))
        k[3] = 0
        y0 = [2j * mp.pi * k[i] for i in range(4)]
        y0[0] += mp.log(mp.mpf(1) / K)
        u0 = kap / ((g_lead - a) * lin(L1, y0))
        u, g, f, y, w = newton(u0, g_lead, k)
        res = max(abs(f[0]), abs(f[1]))
        worst_res = max(worst_res, res)
        worst_w = max(worst_w, onW(w))
        worst_dg = max(worst_dg, abs(g - g_lead))
        ratios.append(abs(u) * K)
        print("  K=%-9d k2=%-10d |u|K=%-10s g=%-26s |g-g_lead|=%-9s res=%s"
              % (K, k[1], mp.nstr(abs(u) * K, 6), mp.nstr(g, 8), mp.nstr(abs(g - g_lead), 3),
                 mp.nstr(res, 3)))
        assert res < mp.mpf(10) ** -30
        assert abs(g - g_lead) < 10 / mp.log(K)
        assert 0.001 < abs(u) * K < 1000
        # the omitted value: w4 = g is far from a, so w* is not attained on W
        assert abs(g - a) > 0.5

print("\n  max residual %s, max distance of e^y from W %s, max |g - g_lead| %s"
      % (mp.nstr(worst_res, 3), mp.nstr(worst_w, 3), mp.nstr(worst_dg, 3)))
print("  |u|K in [%s, %s]: log|u| = -log K + O(1)" % (mp.nstr(min(ratios), 4), mp.nstr(max(ratios), 4)))
assert worst_w < mp.mpf(10) ** -40
print("OK")
