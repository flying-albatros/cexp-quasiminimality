#!/usr/bin/env python3
"""
Example F of CURVE_FIBRES.md section 7f: a Rouche edge chart (Corollary EK deg) at a NON-SCHOEN point.

n = 3.  X = {Phi = 0}, Phi = S + phi.y + c0 with S = y1^2 - 1.5 y2^2 + 0.5 y3^2 (a real
quadric cone), real direction xi0 = (1, 1, 1), l = grad S(xi0) = (2, -3, 1).
Fibres:
   G2 = y2 (s1 - 1)^2 - s2,     G3 = s3 - y3 s2 - 1,
so the fibre over y is the rational curve mu -> (1 + mu, y2 mu^2, 1 + y3 y2 mu^2).
K-adic curve: vertices (0,-1,0) and (0,1,2), joined by an edge of direction w = (0,1,1) and
weight 2, on which s1 = 1 + mu with mu ~ K^tau, tau in (-1, 0).  At an interior point a of
that edge the initial form of G2 is zeta2 (t1 - 1)^2: the initial degeneration is a DOUBLE
w-orbit, and (TR)(iii) fails.  The initial forms still cut out a curve (condition (iii deg)):
Gamma_a = {t1 = 1, t3 = zeta3 t2}.  l^perp crosses the edge transversally at tau = -1/4,
a = (0, 1/2, 3/2) (l.w = -2).

Prediction of Corollary EK deg: the limit system has an isolated zero of local degree 2 (the
multiplicity of the orbit) over every lattice point, so every lattice point near K xi0 carries
two exponential points, counted with multiplicity.  Refined description by the annulus
coordinate mu_hat = mu K^{1/4}: the limit equation l.(2 pi i delta + log t) + c = 0 fixes
log mu_hat; the two sheets +-mu_hat give the two points, with s1 - 1 = K^{-1/4} mu_hat.  The
zoomed coordinate has depth 1/4, so the predicted error is O(K^{-1/4}).  Lattice points that
differ by a multiple of w carry the same points (the orbit coordinate absorbs the shift).
"""
import itertools
import mpmath as mp

mp.mp.dps = 50
TPI = 2j * mp.pi
phi = [mp.mpc(0.3, 0.2), mp.mpc(-0.5, 0.1), mp.mpc(0.7, -0.4)]
c0 = mp.mpc(1.1, -0.3)
A = [mp.mpf(1), mp.mpf(-1.5), mp.mpf(0.5)]
xi = [mp.mpf(1), mp.mpf(1), mp.mpf(1)]
zeta = [TPI * v for v in xi]
ell = [2 * A[i] * xi[i] for i in range(3)]
c = sum(phi[i] * xi[i] for i in range(3))
a = [mp.mpf(0), mp.mpf(1) / 2, mp.mpf(3) / 2]
w = [0, 1, 1]
print("S(xi0) = %s,  l = %s,  l.a = %s,  l.w = %s" % (
    mp.nstr(sum(A[i] * xi[i] ** 2 for i in range(3)), 3), [mp.nstr(v, 4) for v in ell],
    mp.nstr(sum(ell[i] * a[i] for i in range(3)), 3), mp.nstr(sum(ell[i] * w[i] for i in range(3)), 3)))


def F(y):
    s = [mp.exp(v) for v in y]
    return mp.matrix([sum(A[i] * y[i] ** 2 for i in range(3)) + sum(phi[i] * y[i] for i in range(3)) + c0,
                      y[1] * (s[0] - 1) ** 2 - s[1],
                      s[2] - y[2] * s[1] - 1])


def J(y):
    s = [mp.exp(v) for v in y]
    M = mp.matrix(3, 3)
    for i in range(3):
        M[0, i] = 2 * A[i] * y[i] + phi[i]
    M[1, 0] = 2 * y[1] * (s[0] - 1) * s[0]
    M[1, 1] = (s[0] - 1) ** 2 - s[1]
    M[1, 2] = 0
    M[2, 0] = 0
    M[2, 1] = -y[2] * s[1]
    M[2, 2] = s[2] - s[1]
    return M


def newton(Fs, Js, y0, tol=mp.mpf(10) ** -40, maxit=100):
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


def predict(p, sheet):
    K = sum(p[i] * xi[i] for i in range(3)) / sum(v * v for v in xi)
    delta = [p[i] - K * xi[i] for i in range(3)]
    ld = sum(ell[i] * delta[i] for i in range(3))
    # l.log t = l2 log(zeta2 mu^2) + l3 log(zeta2 zeta3 mu^2) = 2 (l2 + l3) log mu + const
    const = ell[1] * mp.log(zeta[1]) + ell[2] * mp.log(zeta[1] * zeta[2])
    Lmu = (-c - TPI * ld - const) / (2 * (ell[1] + ell[2]))
    mu_hat = sheet * mp.exp(Lmu)
    logt = [mp.mpc(0), mp.log(zeta[1]) + 2 * Lmu, mp.log(zeta[1] * zeta[2]) + 2 * Lmu]
    y = [TPI * p[i] + a[i] * mp.log(K) + logt[i] for i in range(3)]
    # the zoomed coordinate: s1 = 1 + K^{-1/4} mu_hat, i.e. y1 = 2 pi i p1 + log(1 + ...)
    y[0] = TPI * p[0] + mp.log(1 + K ** (-mp.mpf(1) / 4) * mu_hat)
    return K, y, mu_hat


print("%9s %5s %12s %16s %16s %10s %9s" % ("K", "#runs", "max dev", "K^{1/4} max dev", "sheets distinct",
                                         "max relres", "#distinct"))
allok = True
for E in (2, 3, 4, 6, 8):
    K0 = mp.mpf(10) ** E
    pc = [int(mp.nint(K0 * v)) for v in xi]
    devs, ress = [], []
    distinct = True
    n = 0
    allsols = []
    for m in itertools.product((-1, 0, 1), repeat=3):
        p = [pc[i] + m[i] for i in range(3)]
        sols = []
        for sheet in (1, -1):
            K, y0, mh = predict(p, sheet)
            scl = [1 / K ** 2, 1 / K ** 1, 1 / K ** mp.mpf(1.5)]
            Fs = lambda yy: mp.matrix([scl[i] * F(yy)[i] for i in range(3)])
            Js = lambda yy: mp.matrix([[scl[i] * J(yy)[i, j] for j in range(3)] for i in range(3)])
            ys, rr = newton(Fs, Js, y0)
            dev = mp.norm(ys - mp.matrix(y0))
            ok = rr < mp.mpf(10) ** -35 and dev < 1
            allok = allok and ok
            devs.append(dev); ress.append(rr)
            sols.append(ys)
            allsols.append(ys)
            n += 1
        if mp.norm(sols[0] - sols[1]) < mp.mpf(10) ** -20:
            distinct = False
    allok = allok and distinct
    reps = []
    for ys in allsols:
        if all(mp.norm(ys - r) > mp.mpf(10) ** -20 for r in reps):
            reps.append(ys)
    allok = allok and len(reps) == 30
    print("%9s %5d %12s %16s %16s %10s %9d" % (
        mp.nstr(K0, 3), n, mp.nstr(max(devs), 3), mp.nstr(max(devs) * K0 ** (mp.mpf(1) / 4), 4),
        distinct, mp.nstr(max(ress), 3), len(reps)))
print("\n27 lattice points x 2 sheets per K.  (TR)(iii) fails at the chart point: in_a(G2) = zeta2 (t1 - 1)^2"
      " has zero differential on in_a(C).\nTwo exponential points (sheets +-mu_hat) over every lattice"
      " point; the 27 lattice points fall into 15 classes mod w = (0,1,1), so 30 distinct points.")
print("SUMMARY: every run converged near the intrinsic-chart prediction:", allok)
