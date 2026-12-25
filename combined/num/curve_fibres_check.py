#!/usr/bin/env python3
"""
Numerical check of the K-adic Kronecker chart (Theorem GKK, edge case) for
non-products with curve fibres (e = 1).

Example A (irrational real direction, limit fibre T1 empty):
  n = 3, Phi = y1^2 + y2^2 - y3^2 + phi.y + c0 - x,
  G2 = s2 - y2*s1 - 1,  G3 = s3 - y3*s1 - 1.
  xi0 = (1, sqrt2, sqrt3).  The top-degree limit fibre {-zeta2 s1 = 0, ...} is
  empty, so Theorem GK has nothing to work with.  The K-adic tropical curve of
  the fibre has vertex (-1,0,0) and rays (1,1,1), (-1,0,0), (0,-1,0), (0,0,-1).
  The hyperplane l^perp, l = 2 J xi0, crosses it at two interior edge points:
     chart 1: a = (-1, 0, -1/sqrt3) on the ray w = (0,0,-1);
     chart 2: a = (-1,0,0) + k1 (1,1,1), k1 = 1/(1+sqrt2-sqrt3), on w = (1,1,1).
  Prediction: for EVERY lattice point p near K xi0 there is an exponential
  point y = 2 pi i p + a log K + log t, t on the initial orbit, fixed by
  l.(2 pi i delta + log t) + c = 0.  Error O(K^-eta) with eta = 1/sqrt3 (chart 1)
  and O((log K)^2/K) (chart 2).

Example B (rational real direction q = e1, coincidence value omitted on W0):
  W0 = {(e^-kappa (1+t)/t, t, 1 + b t + t^2)}, a free curve on which s1 omits
  e^-kappa.  V is W0 twisted by y:  (s1/y2, s2/y2, s3/y3) in W0, i.e.
  G2 = s1 s2 - e^-kappa y2 (y2 + s2),
  G3 = y2^2 s3 - y3 (y2^2 + b y2 s2 + s2^2),
  Phi = (y1 + kappa)(y2 + beta y3) + c0 - x  (beta non-real).
  For the product X x W0 the Kronecker condition (Corollary K2) asks s1 to take
  the value e^-kappa on W0, which it omits.  For the twisted V the K-adic curve
  is Trop(W0) + (1,1,1); q^perp = {a1 = 0} crosses the ray w = (-1,0,0) at
  a = (0,1,1), an interior point.  Prediction: an exponential point for every
  (p2, p3) near K(xi2, xi3), with y1 -> -kappa, s2 ~ -y2, s3 ~ (2-b) y3.
"""
import mpmath as mp

mp.mp.dps = 60
TWO_PI_I = 2j * mp.pi


def newton(F, J, y0, tol=mp.mpf(10) ** (-45), maxit=80):
    y = mp.matrix(y0)
    for it in range(maxit):
        f = F(y)
        nf = mp.norm(f)
        if nf < tol:
            return y, nf, it
        dy = mp.lu_solve(J(y), -f)
        # damped step if needed
        lam = mp.mpf(1)
        for _ in range(30):
            yn = y + lam * dy
            if mp.norm(F(yn)) < nf:
                break
            lam /= 2
        y = yn
    return y, mp.norm(F(y)), maxit


# ---------------------------------------------------------------- Example A
def example_A():
    print("=" * 78)
    print("Example A: irrational real direction, empty limit fibre (GK blind)")
    print("=" * 78)
    phi = [mp.mpc(0.3, 0.2), mp.mpc(-0.5, 0.1), mp.mpc(0.7, -0.4)]
    c0 = mp.mpc(1.1, -0.3)
    x = mp.mpc(2.0, 0.5)
    xi = [mp.mpf(1), mp.sqrt(2), mp.sqrt(3)]
    Jd = [1, 1, -1]
    zeta = [TWO_PI_I * v for v in xi]
    ell = [2 * Jd[i] * xi[i] for i in range(3)]          # grad Phi_2 (xi0)
    c = sum(phi[i] * xi[i] for i in range(3))             # Phi_1(xi0)
    print("Phi_2(xi0) =", mp.nstr(sum(Jd[i] * xi[i] ** 2 for i in range(3)), 5))
    print("limit fibre T1(xi0): top parts -zeta2*s1, -zeta3*s1 -> no torus zeros")

    def Phi(y):
        return (y[0] ** 2 + y[1] ** 2 - y[2] ** 2
                + sum(phi[i] * y[i] for i in range(3)) + c0 - x)

    def F(y):
        s = [mp.exp(y[i]) for i in range(3)]
        return mp.matrix([Phi(y),
                          s[1] - y[1] * s[0] - 1,
                          s[2] - y[2] * s[0] - 1])

    def Jac(y):
        s = [mp.exp(y[i]) for i in range(3)]
        M = mp.matrix(3, 3)
        M[0, 0] = 2 * y[0] + phi[0]
        M[0, 1] = 2 * y[1] + phi[1]
        M[0, 2] = -2 * y[2] + phi[2]
        M[1, 0] = -y[1] * s[0]
        M[1, 1] = s[1] - s[0]
        M[1, 2] = 0
        M[2, 0] = -y[2] * s[0]
        M[2, 1] = 0
        M[2, 2] = s[2] - s[0]
        return M

    k1 = 1 / (1 + mp.sqrt(2) - mp.sqrt(3))
    charts = {
        1: dict(a=[mp.mpf(-1), mp.mpf(0), -1 / mp.sqrt(3)], eta=1 / mp.sqrt(3)),
        2: dict(a=[-1 + k1, k1, k1], eta=mp.mpf(1)),
    }
    la = {k: sum(ell[i] * charts[k]['a'][i] for i in range(3)) for k in charts}
    print("l.a (must vanish):", {k: mp.nstr(abs(la[k]), 3) for k in la})
    lw2 = ell[0] + ell[1] + ell[2]
    print("chart 1: w = (0,0,-1), l.w = %s;  chart 2: w = (1,1,1), l.w = %s"
          % (mp.nstr(-ell[2], 6), mp.nstr(lw2, 6)))

    def predict(chart, p):
        K = sum(p[i] * xi[i] for i in range(3)) / sum(v * v for v in xi)
        delta = [p[i] - K * xi[i] for i in range(3)]
        a = charts[chart]['a']
        ld = sum(ell[i] * delta[i] for i in range(3))
        if chart == 1:
            L1 = mp.log(-1 / zeta[2])
            L2 = mp.log(1 - zeta[1] / zeta[2])
            L3 = (-c - TWO_PI_I * ld - ell[0] * L1 - ell[1] * L2) / ell[2]
            L = [L1, L2, L3]
        else:
            base = [mp.mpc(0), mp.log(zeta[1]), mp.log(zeta[2])]
            Lam = (-c - TWO_PI_I * ld - ell[1] * base[1] - ell[2] * base[2]) / lw2
            L = [Lam + base[i] for i in range(3)]
        y = [TWO_PI_I * p[i] + a[i] * mp.log(K) + L[i] for i in range(3)]
        return K, delta, y

    allok = True
    for chart in (1, 2):
        eta = charts[chart]['eta']
        print("\n-- chart %d (eta = %s) --" % (chart, mp.nstr(eta, 4)))
        print("%10s %5s %10s %12s %14s %10s" %
              ("K", "#p", "max|dl|", "max dev", "max K^eta dev", "max relres"))
        for E in (2, 3, 4, 5, 6, 8):
            K0 = mp.mpf(10) ** E
            base = [int(mp.nint(K0 * v)) for v in xi]
            devs, scaled, ress, dls = [], [], [], []
            npts = 0
            for m1 in (-1, 0, 1):
                for m2 in (-1, 0, 1):
                    for m3 in (-1, 0, 1):
                        p = [base[0] + m1, base[1] + m2, base[2] + m3]
                        K, delta, y0 = predict(chart, p)
                        Mj = mp.mpf(0) if chart == 1 else k1
                        sc_ = [1 / K ** 2, 1 / K ** Mj, 1 / K ** Mj]
                        Fs = lambda yy: mp.matrix([sc_[i] * F(yy)[i] for i in range(3)])
                        Js = lambda yy: mp.matrix([[sc_[i] * Jac(yy)[i, j] for j in range(3)] for i in range(3)])
                        ys, res, it = newton(Fs, Js, y0)
                        # residual is relative: rows divided by K^2, K^M2, K^M3
                        ok = res < mp.mpf(10) ** (-40)
                        dev = mp.norm(ys - mp.matrix(y0))
                        # the solution must keep the same lattice point:
                        # Im y - 2 pi p stays bounded and Re y matches a log K
                        if not ok or dev > 1:
                            allok = False
                        npts += 1
                        devs.append(dev)
                        scaled.append(dev * K ** eta / (1 if chart == 1 else mp.log(K) ** 2))
                        ress.append(res)
                        dls.append(mp.norm(mp.matrix(delta)))
            print("%10s %5d %10s %12s %14s %10s" % (
                mp.nstr(K0, 3), npts, mp.nstr(max(dls), 3), mp.nstr(max(devs), 3),
                mp.nstr(max(scaled), 4), mp.nstr(max(ress), 3)))
        if chart == 2:
            print("   (chart 2 column 5 is K |dev| / (log K)^2)")
    print("\nExample A: all Newton runs converged near the prediction:", allok)
    return allok


# ---------------------------------------------------------------- Example B
def example_B():
    print("\n" + "=" * 78)
    print("Example B: rational direction q = e1, coincidence value omitted on W0")
    print("=" * 78)
    kap = mp.mpc(0.4, 0.3)
    beta = mp.mpc(0.5, 1.2)
    b = mp.mpc(0.7, -0.2)
    c0mx = mp.mpc(1.3, 0.4)        # c0 - x
    xi = [mp.mpf(0), mp.mpf(2), mp.mpf(3)]
    zeta = [TWO_PI_I * v for v in xi]
    ek = mp.exp(-kap)
    # check: s1 on W0 omits e^-kappa  (s1 = e^-k (1+t)/t = e^-k  <=>  1/t = 0)
    print("W0: s1 = e^-kappa (1+t)/t omits e^-kappa (attained only at t = oo)")
    print("roots of 1 + b t + t^2:", [mp.nstr(r, 5) for r in mp.polyroots([1, b, 1])])
    print("top-degree limit fibre: G2 top part = -e^-kappa y2^2 != 0 -> empty")

    def F(y):
        s = [mp.exp(y[i]) for i in range(3)]
        return mp.matrix([
            (y[0] + kap) * (y[1] + beta * y[2]) + c0mx,
            s[0] * s[1] - ek * y[1] * (y[1] + s[1]),
            y[1] ** 2 * s[2] - y[2] * (y[1] ** 2 + b * y[1] * s[1] + s[1] ** 2)])

    def Jac(y):
        s = [mp.exp(y[i]) for i in range(3)]
        M = mp.matrix(3, 3)
        M[0, 0] = y[1] + beta * y[2]
        M[0, 1] = y[0] + kap
        M[0, 2] = beta * (y[0] + kap)
        M[1, 0] = s[0] * s[1]
        M[1, 1] = s[0] * s[1] - ek * (2 * y[1] + s[1]) - ek * y[1] * s[1]
        M[1, 2] = 0
        M[2, 0] = 0
        M[2, 1] = (2 * y[1] * s[2] - y[2] * (2 * y[1] + b * s[1] + b * y[1] * s[1]
                                               + 2 * s[1] ** 2))
        M[2, 2] = y[1] ** 2 * s[2] - (y[1] ** 2 + b * y[1] * s[1] + s[1] ** 2)
        return M

    def predict(p):
        K = sum(p[i] * xi[i] for i in range(3)) / sum(v * v for v in xi)
        y = [-kap,
             TWO_PI_I * p[1] + mp.log(K) + mp.log(-zeta[1]),
             TWO_PI_I * p[2] + mp.log(K) + mp.log((2 - b) * zeta[2])]
        return K, y

    allok = True
    print("%10s %5s %12s %12s %12s %10s" %
          ("K", "#p", "max dev", "max K*dev", "max|y1+k|K", "max relres"))
    for E in (2, 3, 4, 5, 6, 8):
        K0 = mp.mpf(10) ** E
        base = [0, int(mp.nint(K0 * xi[1])), int(mp.nint(K0 * xi[2]))]
        devs, sc, y1s, ress = [], [], [], []
        n = 0
        for m1 in (-1, 0, 1):
            for m2 in (-2, -1, 0, 1, 2):
                for m3 in (-2, -1, 0, 1, 2):
                    p = [base[0] + m1, base[1] + m2, base[2] + m3]
                    K, y0 = predict(p)
                    sc_ = [1 / K, 1 / K ** 2, 1 / K ** 3]
                    Fs = lambda yy: mp.matrix([sc_[i] * F(yy)[i] for i in range(3)])
                    Js = lambda yy: mp.matrix([[sc_[i] * Jac(yy)[i, j] for j in range(3)] for i in range(3)])
                    ys, res, it = newton(Fs, Js, y0)
                    dev = mp.norm(ys - mp.matrix(y0))
                    # residual is relative: rows divided by K, K^2, K^3
                    ok = res < mp.mpf(10) ** (-40) and dev < 1
                    allok = allok and ok
                    n += 1
                    devs.append(dev)
                    sc.append(dev * K)
                    y1s.append(abs(ys[0] + kap) * K)
                    ress.append(res)
        print("%10s %5d %12s %12s %12s %10s" % (
            mp.nstr(K0, 3), n, mp.nstr(max(devs), 3), mp.nstr(max(sc), 4),
            mp.nstr(max(y1s), 4), mp.nstr(max(ress), 3)))
    print("(p1 does not enter: y1 = 2 pi i p1 + log t1 with t1 = e^-kappa e^{-2 pi i p1})")
    print("\nExample B: all Newton runs converged near the prediction:", allok)
    return allok


if __name__ == "__main__":
    okA = example_A()
    okB = example_B()
    print("\nSUMMARY: Example A ok = %s, Example B ok = %s" % (okA, okB))
