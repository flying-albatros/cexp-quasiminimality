#!/usr/bin/env python3
"""
Example I of CURVE_FIBRES.md section 7h: the cancellation case A = 0, B != 0 of the skeleton
chart (Theorem LS_V', exponential-linear balance).

Same V as Example E (lsv_check.py), but with the real direction xi0 = (0, 2, 3), so that
r := xi2/xi3 = 2/3 and the coupling coefficient A = gamma (a2* - r a3*)/zeta2 = gamma (2 - 3r)/zeta2
VANISHES at the balance position a* = (0, 2, 3).  Then
   y2 - r y3 = 2 pi i (p2 - r p3) + (1 - 2r) log s2 + 2r log y2 - r log y3 + O(1/K)
has no log K term, but keeps the term (1 - 2r) log s2 = -(1/3) log s2, i.e. B = -gamma/3 != 0.
With s2 = K^2 e^u, multiplying the s1-equation by y2 gives the balance
   zeta2^2 e^{-u} - (gamma/3) u + C(p) = 0,
   C(p) = gamma [2 pi i (p2 - (2/3) p3) - (2/3) log(zeta3/zeta2^2)] - S,  S = -(c0-x) zeta2/(zeta2 + beta zeta3).
This exponential-linear equation has a simple zero u_m near -log(...) + 2 pi i m for every
large |m| (Lemma EL), for every lattice point.  So s2 ~ K^2 e^{u_m}: no log K drift (in case
A != 0, Example E, s2 ~ K^2/log K).  We take m = 1 and m = 2, refine by the self-consistent
leading-order balance of lsv_check.py, and run Newton on the full system.
"""
import mpmath as mp

mp.mp.dps = 50
TPI = 2j * mp.pi
kap = mp.mpc(0.4, 0.3)
beta = mp.mpc(0.5, 1.2)
b = mp.mpc(0.7, -0.2)
gam = mp.mpc(0.9, 0.4)
c0mx = mp.mpc(1.3, 0.4)          # c0 - x
xi = [mp.mpf(0), mp.mpf(2), mp.mpf(3)]
r = xi[1] / xi[2]
ek = mp.exp(-kap)


def F(y):
    s = [mp.exp(v) for v in y]
    return mp.matrix([
        (y[0] + kap) * (y[1] + beta * y[2]) + c0mx,
        y[1] * s[0] * s[1] - ek * y[1] * (s[1] + y[1]) - gam * ek * (y[1] - r * y[2]) * s[1],
        y[1] ** 2 * s[2] - y[2] * (y[1] ** 2 + b * y[1] * s[1] + s[1] ** 2)])


def J(y):
    s = [mp.exp(v) for v in y]
    M = mp.matrix(3, 3)
    M[0, 0] = y[1] + beta * y[2]
    M[0, 1] = y[0] + kap
    M[0, 2] = beta * (y[0] + kap)
    M[1, 0] = y[1] * s[0] * s[1]
    M[1, 1] = (s[0] * s[1] + y[1] * s[0] * s[1] - ek * (s[1] + y[1]) - ek * y[1] * (s[1] + 1)
               - gam * ek * s[1] - gam * ek * (y[1] - r * y[2]) * s[1])
    M[1, 2] = gam * ek * r * s[1]
    M[2, 0] = 0
    M[2, 1] = (2 * y[1] * s[2] - y[2] * (2 * y[1] + b * s[1] + b * y[1] * s[1] + 2 * s[1] ** 2))
    M[2, 2] = y[1] ** 2 * s[2] - (y[1] ** 2 + b * y[1] * s[1] + s[1] ** 2)
    return M


def newton(Fs, Js, y0, tol=mp.mpf(10) ** -40, maxit=100):
    y = mp.matrix(y0)
    for _ in range(maxit):
        f = Fs(y)
        nf = mp.norm(f)
        if nf < tol:
            return y, nf
        try:
            dy = mp.lu_solve(Js(y), -f)
        except ZeroDivisionError:
            return y, nf
        lam = mp.mpf(1)
        for _ in range(40):
            yn = y + lam * dy
            if mp.norm(Fs(yn)) < nf:
                break
            lam /= 2
        y = yn
    return y, mp.norm(Fs(y))


def u_zero(p, m):
    """Zero u_m of zeta2^2 e^{-u} - (gamma/3) u + C(p), near -log(((gamma/3)u - C)/zeta2^2) + 2 pi i m."""
    z2, z3 = TPI * xi[1], TPI * xi[2]
    S = -c0mx * z2 / (z2 + beta * z3)
    C = gam * (TPI * (p[1] - r * p[2]) - r * mp.log(z3 / z2 ** 2)) - S
    h = lambda u: z2 ** 2 * mp.exp(-u) - gam * u / 3 + C
    u = TPI * m
    for _ in range(200):
        u = -mp.log((gam * u / 3 - C) / z2 ** 2) + TPI * m
    for _ in range(60):
        du = -h(u) / (-z2 ** 2 * mp.exp(-u) - gam / 3)
        u += du
        if abs(du) < mp.mpf(10) ** -40:
            break
    return u, h(u)


def lead_pred(p, m):
    """Start from the exponential-linear balance (zero u_m), then refine by the self-consistent
       leading-order balance  s2 = y2/(sigma_X - gamma (y2 - r y3)/y2),  s3 = y3 (s2/y2)^2."""
    K = (p[1] * xi[1] + p[2] * xi[2]) / (xi[1] ** 2 + xi[2] ** 2)
    z2, z3 = TPI * xi[1], TPI * xi[2]
    u, hres = u_zero(p, m)
    L = mp.matrix([2 * mp.log(K) + u, 3 * mp.log(K) + 2 * u + mp.log(z3 / z2 ** 2)])

    def R(L):
        y2, y3 = TPI * p[1] + L[0], TPI * p[2] + L[1]
        sX = -c0mx / (y2 + beta * y3)
        return mp.matrix([mp.exp(L[0]) * (sX - gam * (y2 - r * y3) / y2) - y2,
                          mp.exp(L[1]) * y2 ** 2 - y3 * mp.exp(2 * L[0])])
    for _ in range(80):
        f = R(L)
        hh = mp.mpf(10) ** -30
        Jm = mp.matrix(2, 2)
        for j in range(2):
            Lp = L.copy(); Lp[j] += hh
            col = (R(Lp) - f) / hh
            Jm[0, j], Jm[1, j] = col[0], col[1]
        dL = mp.lu_solve(Jm, -f)
        L = L + dL
        if mp.norm(dL) < mp.mpf(10) ** -35:
            break
    y2, y3 = TPI * p[1] + L[0], TPI * p[2] + L[1]
    return K, [-kap - c0mx / (y2 + beta * y3), y2, y3], u, hres


def prod_pred(p):
    """Product-style balance (no coupling): s2 = y2/sigma_X."""
    K = (p[1] * xi[1] + p[2] * xi[2]) / (xi[1] ** 2 + xi[2] ** 2)
    y2l, y3l = TPI * K * xi[1], TPI * K * xi[2]
    sXl = -c0mx / (y2l + beta * y3l)
    return y2l / sXl


z2c = TPI * xi[1]
print("xi0 = (0, 2, 3): A-coefficient 2 - 3r = %s, B = -gamma/3 = %s" % (mp.nstr(2 - 3 * r, 6), mp.nstr(-gam / 3, 5)))
print("%9s %2s %4s %11s %13s %14s %18s %18s %10s" %
      ("K", "m", "#p", "max dev", "max K*dev", "max |L2-2logK-u|", "log|s2|-2logK-Re u", "min|s2/s2p| (no c.)", "max relres"))
allok = True
for E in (2, 3, 4, 6, 8):
    K0 = mp.mpf(10) ** E
    pc = [0, int(mp.nint(K0 * xi[1])), int(mp.nint(K0 * xi[2]))]
    for mbr in (1, 2):
        devs, kd, du, dre, rat, ress = [], [], [], [], [], []
        pts = []
        n = 0
        for m2 in (-2, -1, 0, 1, 2):
            for m3 in (-2, -1, 0, 1, 2):
                p = [pc[0], pc[1] + m2, pc[2] + m3]
                K, y0, u, hres = lead_pred(p, mbr)
                scl = [1 / K, 1 / K ** 4, 1 / K ** 7]
                Fs = lambda yy: mp.matrix([scl[i] * F(yy)[i] for i in range(3)])
                Js = lambda yy: mp.matrix([[scl[i] * J(yy)[i, j] for j in range(3)] for i in range(3)])
                ys, rr = newton(Fs, Js, y0)
                dev = mp.norm(ys - mp.matrix(y0))
                L2 = ys[1] - TPI * p[1]
                ok = rr < mp.mpf(10) ** -35 and dev < 1 and abs(hres) < mp.mpf(10) ** -30
                for q in pts:
                    if mp.norm(ys - q) < mp.mpf(10) ** -10:
                        ok = False
                pts.append(ys)
                allok = allok and ok
                n += 1
                s2 = mp.exp(L2)
                devs.append(dev); kd.append(dev * K); ress.append(rr)
                du.append(abs(L2 - 2 * mp.log(K) - u))
                dre.append(mp.log(abs(s2)) - 2 * mp.log(K) - mp.re(u))
                rat.append(abs(s2 / prod_pred(p)))
        print("%9s %2d %4d %11s %13s %14s %18s %18s %10s" % (
            mp.nstr(K0, 3), mbr, n, mp.nstr(max(devs), 3), mp.nstr(max(kd), 4), mp.nstr(max(du), 4),
            "%s..%s" % (mp.nstr(min(dre), 3), mp.nstr(max(dre), 3)), mp.nstr(min(rat), 3), mp.nstr(max(ress), 3)))
print("(dev: distance from the self-consistent leading-order balance; |L2 - 2 log K - u|: distance of")
print(" log s2 from the exponential-linear prediction 2 log K + u_m.  No log log K drift: log|s2| - 2 log K")
print(" stays at Re u_m, unlike case A != 0 of Example E.  |s2/s2p|: ratio to the product-style guess.)")
print("\nSUMMARY: every run converged, one point per lattice point and branch m, as Lemma EL predicts:", allok)
