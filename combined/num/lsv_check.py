#!/usr/bin/env python3
"""
Numerical check of the skeleton chart (Theorem LS_V, CURVE_FIBRES.md 7d) with a
coupling term.

n = 3, q = e1, xi0 = (0, xi2, xi3), r := xi2/xi3, w* = -kappa constant:
   Phi = (y1 + kappa)(y2 + beta y3) + c0 - x,
fibre over y: W0 = {(e^-k (1+t)/t, t, 1 + b t + t^2)} twisted by (1, y2, y3), plus a
coupling term that vanishes along the real direction itself:
   s1 = e^-k (1 + y2/s2) + gamma e^-k (y2 - r y3)/y2,    s3 = y3 (1 + b s2/y2 + s2^2/y2^2),
   G2 = y2 s1 s2 - e^-k y2 (s2 + y2) - gamma e^-k (y2 - r y3) s2,
   G3 = y2^2 s3 - y3 (y2^2 + b y2 s2 + s2^2).
K-adic curve: Trop(W0) + (0,1,1); its vertex (0,1,1) lies on q^perp, the vertex
curve omits e^{w*}, and the edge in direction (0,1,2) lies in q^perp with
f = s1/e^{w*} - 1 -> 0 along it: residual case (R) with constant w*.
On the K-adic leading fibre (y = K zeta0) the coupling term vanishes, so e^{w*} is
omitted over the Puiseux field too (no zero chart).

f_y = y2/s2 + gamma (y2 - r y3)/y2, and y2 - r y3 = Z2 - r Z3 contains
(a2* - r a3*) log K with a* = (0, 2, 3) the balance position on the edge.
Skeleton-chart prediction (Theorem LS_V, case A != 0):
   y2/s2 = sigma_X - gamma (y2 - r y3)/y2,   sigma_X := (x - c0)/(y2 + beta y3),
so s2 ~ K^2 / log K.  The product-style prediction (no coupling) would be
s2 = y2/sigma_X ~ K^2.  We solve the fixed-point form of the prediction, run
Newton on the full system from it, and compare with the no-coupling guess.
"""
import mpmath as mp

mp.mp.dps = 50
TPI = 2j * mp.pi
kap = mp.mpc(0.4, 0.3)
beta = mp.mpc(0.5, 1.2)
b = mp.mpc(0.7, -0.2)
gam = mp.mpc(0.9, 0.4)
c0mx = mp.mpc(1.3, 0.4)          # c0 - x
xi = [mp.mpf(0), mp.mpf(1), mp.mpf(3)]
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


def lead_pred(p):
    """Self-consistent leading-order skeleton balance of Theorem LS_V:
         s2 = y2 / (sigma_X - gamma (y2 - r y3)/y2),   s3 = y3 (s2/y2)^2,
       with y = 2 pi i p + log s (continuous branches), solved by Newton in (L2, L3).
       Dropped: relative O(y2/s2) in s3 and O(sigma_X^2) in f."""
    K = (p[1] * xi[1] + p[2] * xi[2]) / (xi[1] ** 2 + xi[2] ** 2)
    y2l, y3l = TPI * K * xi[1], TPI * K * xi[2]
    sXl = -c0mx / (y2l + beta * y3l)
    s2 = y2l / (sXl - gam * (2 - 3 * r) * mp.log(K) / y2l)
    L = mp.matrix([mp.log(s2), mp.log(y3l * (s2 / y2l) ** 2)])

    def R(L):
        y2, y3 = TPI * p[1] + L[0], TPI * p[2] + L[1]
        sX = -c0mx / (y2 + beta * y3)
        return mp.matrix([mp.exp(L[0]) * (sX - gam * (y2 - r * y3) / y2) - y2,
                          mp.exp(L[1]) * y2 ** 2 - y3 * mp.exp(2 * L[0])])
    for _ in range(60):
        f = R(L)
        h = mp.mpf(10) ** -30
        Jm = mp.matrix(2, 2)
        for j in range(2):
            Lp = L.copy(); Lp[j] += h
            col = (R(Lp) - f) / h
            Jm[0, j], Jm[1, j] = col[0], col[1]
        dL = mp.lu_solve(Jm, -f)
        L = L + dL
        if mp.norm(dL) < mp.mpf(10) ** -35:
            break
    y2, y3 = TPI * p[1] + L[0], TPI * p[2] + L[1]
    return K, [-kap - c0mx / (y2 + beta * y3), y2, y3]


def prod_pred(p):
    """Product-style balance (no coupling): s2 = y2/sigma_X."""
    K = (p[1] * xi[1] + p[2] * xi[2]) / (xi[1] ** 2 + xi[2] ** 2)
    y2l, y3l = TPI * K * xi[1], TPI * K * xi[2]
    sXl = -c0mx / (y2l + beta * y3l)
    return y2l / sXl


print("xi0 = (0, 1, 3): coupling coefficient (a2* - r a3*) = 2 - 3 r = %s" % mp.nstr(2 - 3 * r, 6))
print("%9s %4s %13s %13s %15s %16s %10s" %
      ("K", "#p", "max dev", "dev*K/logK", "min|s2/s2p|", "log|s2|-2logK", "max relres"))
allok = True
for E in (2, 3, 4, 6, 8):
    K0 = mp.mpf(10) ** E
    pc = [0, int(mp.nint(K0 * xi[1])), int(mp.nint(K0 * xi[2]))]
    devs, scs, rat, l2, ress = [], [], [], [], []
    pts = []
    n = 0
    for m1 in (0,):                       # p1 = q.p does not enter (absorbed by the branch)
        for m2 in (-2, -1, 0, 1, 2):
            for m3 in (-2, -1, 0, 1, 2):
                p = [pc[0] + m1, pc[1] + m2, pc[2] + m3]
                K, y0 = lead_pred(p)
                scl = [1 / K, 1 / K ** 4, 1 / K ** 7]
                Fs = lambda yy: mp.matrix([scl[i] * F(yy)[i] for i in range(3)])
                Js = lambda yy: mp.matrix([[scl[i] * J(yy)[i, j] for j in range(3)] for i in range(3)])
                ys, rr = newton(Fs, Js, y0)
                dev = mp.norm(ys - mp.matrix(y0))
                ok = rr < mp.mpf(10) ** -35 and dev < 1
                for q in pts:
                    if mp.norm(ys - q) < mp.mpf(10) ** -10:
                        ok = False
                pts.append(ys)
                allok = allok and ok
                n += 1
                s2 = mp.exp(ys[1])
                devs.append(dev); scs.append(dev * K / mp.log(K)); ress.append(rr)
                rat.append(abs(s2 / prod_pred(p)))
                l2.append(mp.log(abs(s2)) - 2 * mp.log(K))
    print("%9s %4d %13s %13s %15s %16s %10s" % (
        mp.nstr(K0, 3), n, mp.nstr(max(devs), 3), mp.nstr(max(scs), 4),
        mp.nstr(min(rat), 3), "%s..%s" % (mp.nstr(min(l2), 3), mp.nstr(max(l2), 3)),
        mp.nstr(max(ress), 3)))
print("(dev: distance to the self-consistent leading-order skeleton balance, with coupling.")
print(" |s2/s2p|: ratio to the product-style prediction without coupling; it tends to 0 like")
print(" 1/log K, and log|s2| - 2 log K ~ -log log K, i.e. s2 ~ K^2/log K.)")
print(" p1 = q.p is absorbed by the branch of log s1, so the box runs over (p2, p3).)")
print("\nSUMMARY: every run converged, one exponential point per lattice point (p2, p3):", allok)
