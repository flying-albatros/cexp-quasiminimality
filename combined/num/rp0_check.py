"""Corollary RP0 (PRODUCTS_SURFACE.md, section 2i) at an isolated real point of a non-real component.

X = {(y4 - c0) la(y) = 1, F(y1, y2, y3) + mu(y) = 0}, F = l1 l2 + i l3^2 with real linear forms
l1 = y2 - al y3, l2 = y1 + y2 + 2 y3, l3 = y1 - be y3 (al = sqrt 2, be = sqrt 3 / 5). The cone C
contains the non-real quadric cone C' = {y4 = 0, F = 0}. Its real points are {l3 = 0, l1 l2 = 0};
at xi0 = (be, al, 1, 0) (l1 = l3 = 0) the tangent plane is T = {y4 = 0, l1 = 0}, real, with
Re T = span(e1, al e2 + e3) in the one rational hyperplane e4^perp: real type, s = 1, and
Re T meets Q^4 in the line Q e1, with xi0 not on it.
W = {w2 = b + (w4 - ws)(1 + 1/w1), w3 = c + (w4 - ws)}, ws = e^{c0}, as in num/fc_check.py: the
fibre chi^{-1}(ws) of chi = w4 is one T_{e1}-coset, h_F is constant on it, and by Lemma FC the
boundary curve D = {(b + tau, c, ws)} over -e1 is a coincidence curve in case (alpha).
Corollary RP0 predicts exponential points y = log w + 2 pi i k with k/K -> xi0 and e^y -> D,
|u| ~ 1/K. We find them by Newton in (u, tau) on the exact equations of X.
"""
import mpmath as mp

mp.mp.dps = 80
al = mp.sqrt(2)
be = mp.sqrt(3) / 5
c0 = mp.mpc(0.3, 0.2)
ws = mp.exp(c0)
b = mp.mpc(1.5, 0.5)
cc = mp.mpc(0.7, -0.4)
LA = [mp.mpc(1, 0.3), mp.mpc(2, 0), mp.mpc(-1, 0.5), mp.mpc(3, 0)]
MU = [mp.mpc(0.3, 0.2), mp.mpc(0.5, 0), mp.mpc(0, -0.4), mp.mpc(1, 0)]


def l1(y):
    return y[1] - al * y[2]


def l2(y):
    return y[0] + y[1] + 2 * y[2]


def l3(y):
    return y[0] - be * y[2]


def lin(L, y):
    return sum(L[i] * y[i] for i in range(4))


xi0 = [be, al, mp.mpf(1), mp.mpf(0)]
print("xi0 = (%s, %s, 1, 0): l1 = %s, l3 = %s, l2 = %s, la = %s"
      % (mp.nstr(be, 6), mp.nstr(al, 6), mp.nstr(l1(xi0), 3), mp.nstr(l3(xi0), 3),
         mp.nstr(l2(xi0), 6), mp.nstr(lin(LA, xi0), 6)))
# gradient of F at xi0 is l2(xi0) grad l1 (real): the tangent plane is real
cpp = lin(MU, xi0) / l2(xi0)
print("c'' = mu(xi0)/l2(xi0) = %s" % mp.nstr(cpp, 8))


def wpt(u, tau):
    s = tau * u
    return [u, b + s * (1 + 1 / u), cc + s, ws + s]


def onW(w):
    return max(abs(w[1] - b - (w[3] - ws) * (1 + 1 / w[0])), abs(w[2] - cc - (w[3] - ws)))


def eqs(u, tau, k):
    w = wpt(u, tau)
    y = [mp.log(w[i]) + 2j * mp.pi * k[i] for i in range(4)]
    F = l1(y) * l2(y) + 1j * l3(y) ** 2
    return [(y[3] - c0) * lin(LA, y) - 1, F + lin(MU, y)], y, w


def newton(u, tau, k, it=80):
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
    return u, tau, f, y, w


worst_res, worst_w, ratios, worst_dir = 0, 0, [], 0
for K in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8):
    k3 = K
    k = [int(mp.nint(be * k3)), int(mp.nint(al * k3)), k3, 0]
    # leading order: log(b + tau) = al log c - 2 pi i (k2 - al k3) - c''
    target = al * mp.log(cc) - 2j * mp.pi * (k[1] - al * k[2]) - cpp
    tau0 = mp.exp(target) - b
    # put log w2 on the right sheet
    k[1] += int(mp.nint((mp.im(target) - mp.arg(b + tau0)) / (2 * mp.pi)))
    y0 = [2j * mp.pi * k[i] for i in range(4)]
    y0[0] += mp.log(mp.mpf(1) / K)
    u0 = ws / (tau0 * lin(LA, y0))
    u, tau, f, y, w = newton(u0, tau0, k)
    res = max(abs(f[0]), abs(f[1]))
    worst_res = max(worst_res, res)
    worst_w = max(worst_w, onW(w))
    ratios.append(abs(u) * K)
    ny = mp.sqrt(sum(abs(t) ** 2 for t in y))
    nx = mp.sqrt(sum(t ** 2 for t in xi0))
    # angle between y/|y| and i xi0 (complex projective distance)
    ip = sum(mp.conj(y[i]) * 1j * xi0[i] for i in range(4))
    dist = mp.sqrt(max(0, 1 - abs(ip) ** 2 / (ny ** 2 * nx ** 2)))
    worst_dir = dist
    print("  K=%-9d |u|K=%-10s tau=%-28s |tau-tau0|=%-9s res=%-9s dist([y], [xi0])=%s"
          % (K, mp.nstr(abs(u) * K, 6), mp.nstr(tau, 8), mp.nstr(abs(tau - tau0), 3),
             mp.nstr(res, 3), mp.nstr(dist, 3)))
    assert res < mp.mpf(10) ** -30
    assert 0.001 < abs(u) * K < 1000
    assert abs(tau - tau0) < 20 * mp.log(K) ** 2 / K + 1e-30
    assert dist < 10 * mp.log(K) / K

print("\n  max residual %s, max distance of e^y from W %s" % (mp.nstr(worst_res, 3), mp.nstr(worst_w, 3)))
print("  |u|K in [%s, %s]; [y] -> [xi0], a real point of the non-real component C'"
      % (mp.nstr(min(ratios), 4), mp.nstr(max(ratios), 4)))
assert worst_w < mp.mpf(10) ** -40
print("OK")
