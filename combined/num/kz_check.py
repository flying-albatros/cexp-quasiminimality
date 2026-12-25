#!/usr/bin/env python3
"""
Numerical check of the K-adic zero chart (Theorem KZ, CURVE_FIBRES.md 7c).

n = 2 (a check of the mechanism only), q = e1, xi0 = (0, 1), w* constant:
   Phi = (y1 - w*) y2 + c0 - x,
   G   = s1 s2 y2 - e^{w*} (s2 y2 + y2 - s2^2),
i.e. the fibre over y is the graph s1 = e^{w*} (1 + 1/s2 - s2/y2).
K-adic tropical curve of the fibre over y = 2 pi i K xi0: vertices (0,0) and
(0,1) on q^perp = {a1 = 0}, joined by an edge inside q^perp; rays (1,-1),
(-1,0) at (0,0) and (1,1), (-1,0) at (0,1).  No transverse crossing.  The
vertex curves s1 = e^{w*}(1 + 1/lam) and s1 = e^{w*}(1 - lam/zeta2) omit e^{w*}:
this is the residual case (R).  On the edge, s1 = e^{w*} at leading order, so
the limit system of Theorem GKK is degenerate there.

f = s1/e^{w*} - 1 = 1/s2 - s2/y2 has the simple zeros s2 = +-sqrt(y2), at the
K-adic position a_z = (0, 1/2); in lam = s2/K^{1/2}, f = K^{-1/2}(1/lam - lam/zeta2),
so nu(z) = 1/2 < 1 and the zero is K-adically simple.

Theorem KZ predicts an exponential point for every p (p1 is absorbed by the
branch), at y = (w*, 2 pi i p2 + (1/2) log K + log(+- sqrt(zeta2))) + O(K^{-1/2}).
"""
import mpmath as mp

mp.mp.dps = 50
TPI = 2j * mp.pi
ws = mp.mpc(0.3, 0.2)
c0mx = mp.mpc(0.7, -0.4)
ew = mp.exp(ws)
zeta2 = TPI


def F(y):
    s1, s2 = mp.exp(y[0]), mp.exp(y[1])
    return mp.matrix([(y[0] - ws) * y[1] + c0mx,
                      s1 * s2 * y[1] - ew * (s2 * y[1] + y[1] - s2 ** 2)])


def J(y):
    s1, s2 = mp.exp(y[0]), mp.exp(y[1])
    M = mp.matrix(2, 2)
    M[0, 0] = y[1]
    M[0, 1] = y[0] - ws
    M[1, 0] = s1 * s2 * y[1]
    M[1, 1] = (s1 * s2 * y[1] + s1 * s2 - ew * (s2 * y[1] + s2 + 1 - 2 * s2 ** 2))
    return M


def newton(Fs, Js, y0, tol=mp.mpf(10) ** -40, maxit=80):
    y = mp.matrix(y0)
    for _ in range(maxit):
        f = Fs(y)
        nf = mp.norm(f)
        if nf < tol:
            return y, nf
        dy = mp.lu_solve(Js(y), -f)
        lam = mp.mpf(1)
        for _ in range(40):
            yn = y + lam * dy
            if mp.norm(Fs(yn)) < nf:
                break
            lam /= 2
        y = yn
    return y, mp.norm(Fs(y))


print("GKK limit system on the edge orbit {(e^{w*}, mu)}: l.log t + c = T(xi0)(w* - w*) = 0"
      " identically -> degenerate (condition (b) fails).")
print("%10s %4s %5s %12s %16s %12s %10s" %
      ("K = p2", "sgn", "#p1", "max dev", "K^{1/2} max dev", "K|y1-w*|", "max relres"))
allok = True
for E in (2, 3, 4, 5, 6, 8):
    K = mp.mpf(10) ** E
    p2 = int(K)
    for sgn in (1, -1):
        devs, ress, y1d = [], [], []
        for p1 in (-1, 0, 1):
            y0 = [ws, TPI * p2 + mp.log(K) / 2 + mp.log(sgn * mp.sqrt(zeta2))]
            sc = [1 / K, 1 / K ** 2]          # natural sizes of Phi and G
            Fs = lambda yy: mp.matrix([sc[i] * F(yy)[i] for i in range(2)])
            Js = lambda yy: mp.matrix([[sc[i] * J(yy)[i, j] for j in range(2)] for i in range(2)])
            ys, rr = newton(Fs, Js, y0)
            dev = mp.norm(ys - mp.matrix(y0))
            ok = rr < mp.mpf(10) ** -35 and dev < 1
            allok = allok and ok
            devs.append(dev); ress.append(rr); y1d.append(abs(ys[0] - ws) * K)
        print("%10s %4d %5d %12s %16s %12s %10s" % (
            mp.nstr(K, 3), sgn, 3, mp.nstr(max(devs), 4),
            mp.nstr(max(devs) * mp.sqrt(K), 4), mp.nstr(max(y1d), 4), mp.nstr(max(ress), 3)))
print("\nSUMMARY: every run converged near the zero-chart prediction:", allok)
