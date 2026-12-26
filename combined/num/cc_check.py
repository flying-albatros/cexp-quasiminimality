"""Numerical check of Theorem CC_ED (combined/SURFACE_FIBRES.md, section 6): the corner chart of
Theorem LS2c for a non-product with equal-degree fibre equations, where the y-dependence of the
fibre enters the coincidence row at the same order as the next-order X-term N1' (the coupling).

The example (n = 4, real type, case (gamma), s = 1).
* xi0 = (0, 1, sqrt2 + sqrt3, 1), q = e1, r = (0, sqrt2, -1, sqrt3), with q.xi0 = r.xi0 = 0.
* F1 = y1 (a.y) + b1 y1^2 + Q(w1, w2), w1 = (sqrt2 + sqrt3) y2 - y3, w2 = y4 - y2;
  F2 = (r.y)(e.y) + y1 (f.y) + f11 y1^2.  Real top forms; complex linear terms and constants.
  Then grad F1(xi0) = mu e1 and grad F2(xi0) = lam r + l1 e1: real type, row space span(e1, r).
* Fibre over y (equal degree: it depends on y only through the degree-0 ratio (y2 - y4)/y4):
      s1 = w(y) (1 + kappa u1),  s2 = u1 (1 + a u2),  s3 = u2 (1 + b u1 + c u2),
      s4 = d0 + u1 + e u2,       w(y) := wX (1 + beta (y2 - y4)/y4),
  where wX := exp(-c1/mu) is the coincidence value of X.  For every y, s1 omits w(y) on the fibre
  (s1 = w(y) only on u1 = 0, where s2 = 0).  Coincidence curve D = {u1 = 0} over v_rho = e2,
  corner with D' = {u2 = 0} over v_rho' = e3: r.v_rho = sqrt2 > 0 > -1 = r.v_rho' (sign condition).
* The parameters are tuned so that the next-order X-term N1'(Z) = Phi1(Z) - x1 vanishes
  identically, as a polynomial in L1 = log u1, along the leading-order chart family
  Z = (z1, L1, sqrt2 L1 + B', z4).  So condition (nu) of Theorem LS2c FAILS for the product
  (beta = 0) at this order.
* For beta != 0 the coincidence row reads
      log(1 + kappa u1) = -N1'/(2 pi i K mu) - log(1 + beta (y2 - y4)/y4),
  and (y2 - y4)/y4 = (Z2 - Z4)/(2 pi i K) + O(1/K^2) with Z2 ~ L1 ~ -log K.  So the coupling term
  beta (Z2 - Z4) is of size log K, and (nu_V) holds: Theorem CC_ED predicts
      u1 ~ -beta (L1 - z4) / (2 pi i K kappa),   Re L1 / log K -> -1,   Re L2 / Re L1 -> sqrt 2.

What is checked.
(1) The tuning: N1' restricted to the chart family vanishes (coefficients of L1^2, L1, 1).
(2) beta = 0.3: for K = 10^3 ... 10^30, Newton from the coupled prediction converges to an
    exponential point of V on the sheet p = (0, K, round((sqrt2 + sqrt3) K), K).  Reported: the
    rates, |u1/pred - 1| for the coupled prediction, and the size of the product-style prediction
    u1 = (exp(-N1'/(2 pi i K mu)) - 1)/kappa, which misses the point by orders of magnitude.
(3) beta = 0 (the product): (nu) fails, and the corner chart moves one K-adic level deeper
    (Theorem LS2+, PRODUCTS_SURFACE.md section 4a).  Along the exact chart family, the second row
    moves Z3 by N2(Z0)/(2 pi i K lam), so the first row's next-order term is
    N1'(Z) = dN1/dZ3 (Z0) . N2(Z0)/(2 pi i K lam) + ...: the coefficient nu_2 of depth j0 = 2.
    Prediction: log(1 + kappa u1) = -N1'(Z)/(2 pi i K mu), so |u1| ~ (log K)^3/K^2.  Checked:
    |u1/pred_2 - 1| -> 0, Re L1/log K -> -2, Re L2/Re L1 -> sqrt 2.
"""
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, nstr, re, nint

mp.dps = 160
I2PI = 2j * pi
S2, S3 = sqrt(2), sqrt(3)
XI = [mpf(0), mpf(1), S2 + S3, mpf(1)]
R = [mpf(0), S2, mpf(-1), S3]

# real top-form coefficients
A = [mpf('0.35'), mpf('0.7'), mpf('-0.4'), mpf('0.3')]
b1, g, gp = mpf('0.25'), mpf('0.6'), mpf('-0.35')
gpp = S3 * gp - 3 * g                      # kills the L1^2 coefficient of N1' on the chart family
E = [mpf('0.2'), mpf('0.5'), mpf('0.3'), mpf('-0.2')]
FF = [mpf('0.1'), mpf('-0.3'), mpf('0.45'), mpf('0.2')]
f11 = mpf('0.15')
# complex lower-order data; lin1[1] and x1 are tuned below
lin1 = [mpc('0.3', '0.2'), None, mpc('0.2', '-0.3'), mpc('0.1', '0.25')]
lin2 = [mpc('-0.2', '0.5'), mpc('0.4', '0.1'), mpc('0.35', '-0.2'), mpc('-0.15', '0.3')]
k10, k20 = mpc('0.1', '-0.2'), mpc('-0.3', '0.1')
x2 = mpc('-0.4', '0.5')
kappa, aa, bb, cc, d0, ee = (mpc('0.6', '0.8'), mpc('0.5', '-0.3'), mpc('0.3', '0.2'),
                             mpc('-0.2', '0.4'), mpc('1.3', '0.6'), mpc('0.4', '-0.25'))
dot = lambda u, v: sum(u[i] * v[i] for i in range(4))


def F1(y, l1v):
    w1 = (S2 + S3) * y[1] - y[2]
    w2 = y[3] - y[1]
    return y[0] * dot(A, y) + b1 * y[0] ** 2 + g * w1 ** 2 + gp * w1 * w2 + gpp * w2 ** 2


def F2(y):
    return dot(R, y) * dot(E, y) + y[0] * dot(FF, y) + f11 * y[0] ** 2


mu = dot(A, XI)                            # grad F1(xi0) = mu e1
lam, l1 = dot(E, XI), dot(FF, XI)          # grad F2(xi0) = lam r + l1 e1
z4 = log(d0)


def data(lin12):
    l1v = [lin1[0], lin12, lin1[2], lin1[3]]
    c1 = dot(l1v, XI)
    c2 = dot(lin2, XI)
    z1 = -c1 / mu
    cpp = c2 - l1 * c1 / mu
    Bp = S3 * z4 + cpp / lam               # Z3 = sqrt2 Z2 + sqrt3 Z4 + c''/lam on the chart family
    return l1v, c1, z1, cpp, Bp


def N1_on_family(L1, lin12, x1):
    l1v, c1, z1, cpp, Bp = data(lin12)
    Z = [z1, L1, S2 * L1 + Bp, z4]
    return F1(Z, l1v) + dot(l1v, Z) + k10 - x1


def tune():
    # coefficient of L1 (the L1^2 one is zero by the choice of gpp): solve for lin1[1]
    def lin_coeff(lin12):
        h = mpf(1)
        return (N1_on_family(h, lin12, 0) - N1_on_family(-h, lin12, 0)) / (2 * h)
    lin12 = findroot(lin_coeff, mpc('-0.5', '0.4'), tol=mpf(10) ** (-150))
    x1 = N1_on_family(0, lin12, 0)          # kills the constant term
    return lin12, x1


def main():
    lin12, x1 = tune()
    l1v, c1, z1, cpp, Bp = data(lin12)
    wX = exp(z1)
    Phi1 = lambda y: F1(y, l1v) + dot(l1v, y) + k10
    Phi2 = lambda y: F2(y) + dot(lin2, y) + k20
    print("(1) Tuning: lin1[1] =", nstr(lin12, 8), "  x1 =", nstr(x1, 8))
    cs = [N1_on_family(t, lin12, x1) for t in (mpf(0), mpf(1), mpf(-1), mpf(2))]
    print("    N1' on the chart family at L1 = 0, 1, -1, 2:", ", ".join(nstr(fabs(c), 3) for c in cs))
    print("    mu =", nstr(mu, 6), " lam =", nstr(lam, 6), " (real type: L = (mu e1; lam r + l1 e1))")

    def solve(beta, K, guess_level):
        p2, p3, p4 = K, int(nint((S2 + S3) * K)), K
        delta3 = p3 - (S2 + S3) * K

        def ys(y1, La, Lb):
            u1, u2 = exp(La), exp(Lb)
            return [y1, I2PI * p2 + La + log(1 + aa * u2), I2PI * p3 + Lb + log(1 + bb * u1 + cc * u2),
                    I2PI * p4 + log(d0 + u1 + ee * u2)]

        def wfun(y):
            return wX * (1 + beta * (y[1] - y[3]) / y[3])

        KK = mpf(K) ** 2

        def Fsys(y1, La, Lb):
            y = ys(y1, La, Lb)
            u1 = exp(La)
            return [y1 - log(wfun(y)) - log(1 + kappa * u1), (Phi1(y) - x1) / KK, (Phi2(y) - x2) / KK]

        # leading-order prediction: second row L2 = sqrt2 L1 + B, first row with the coupling
        B = Bp - I2PI * delta3
        lk = log(mpf(K))
        L1 = -guess_level * lk
        for _ in range(60):
            L2 = S2 * L1 + B
            Z = [z1, L1, I2PI * delta3 + L2, z4]
            N1 = Phi1(Z) - x1
            yv = ys(z1, L1, L2)
            u1 = (exp(-N1 / (I2PI * K * mu)) / (1 + beta * (yv[1] - yv[3]) / yv[3]) - 1) / kappa
            if beta == 0 and fabs(u1) == 0:
                break
            L1 = log(u1) if u1 != 0 else L1
        pred_c = exp(L1)
        Z = [z1, L1, I2PI * delta3 + S2 * L1 + B, z4]
        pred_0 = (exp(-(Phi1(Z) - x1) / (I2PI * K * mu)) - 1) / kappa
        sol = findroot(Fsys, (z1, L1, S2 * L1 + B), tol=mpf(10) ** (-300), maxsteps=200)
        y1, La, Lb = sol[0], sol[1], sol[2]
        res = max(fabs(v) for v in Fsys(y1, La, Lb))
        return La, Lb, res, pred_c, pred_0, lk

    print("\n(2) beta = 0.3 (non-product): the coupled corner chart.")
    print("  %6s %12s %12s %12s %14s %16s %10s" % ("K", "ReL1/logK", "ReL2/logK", "ReL2/ReL1",
                                                  "|u1/pred_c-1|", "|pred_0|/|u1|", "resid"))
    for ex in (3, 4, 6, 8, 12, 20, 30):
        K = 10 ** ex
        La, Lb, res, pc, p0, lk = solve(mpf('0.3'), K, 1)
        u1 = exp(La)
        print("  %6s %12s %12s %12s %14s %16s %10s" % (
            "1e%d" % ex, nstr(re(La) / lk, 7), nstr(re(Lb) / lk, 7), nstr(re(Lb) / re(La), 7),
            nstr(fabs(u1 / pc - 1), 3), nstr(fabs(p0) / fabs(u1), 3), nstr(res, 3)))
        assert res < mpf(10) ** (-120)
        assert re(La) < -3 and re(Lb) < -3
        assert fabs(u1 / pc - 1) < mpf('0.1')

    print("\n(3) beta = 0 (the product): (nu) fails, and the chart moves to depth j0 = 2 (Theorem LS2+).")
    print("  %6s %12s %12s %16s %10s" % ("K", "ReL1/logK", "ReL2/ReL1", "|u1/pred_2-1|", "resid"))
    for ex in (6, 10, 15, 20, 30):
        K = 10 ** ex
        p2, p3, p4 = K, int(nint((S2 + S3) * K)), K
        delta3 = p3 - (S2 + S3) * K

        def ys(y1, La, Lb):
            u1, u2 = exp(La), exp(Lb)
            return [y1, I2PI * p2 + La + log(1 + aa * u2), I2PI * p3 + Lb + log(1 + bb * u1 + cc * u2),
                    I2PI * p4 + log(d0 + u1 + ee * u2)]
        KK = mpf(K) ** 2

        def Fsys(y1, La, Lb):
            y = ys(y1, La, Lb)
            return [y1 - log(wX) - log(1 + kappa * exp(La)), (Phi1(y) - x1) / KK, (Phi2(y) - x2) / KK]
        # depth-2 prediction: N1'(Z) ~ dN1/dZ3(Z0) * dZ3, dZ3 = N2(Z0)/(2 pi i K lam)
        L1 = -2 * log(mpf(K))
        for _ in range(80):
            Z0 = [z1, L1, S2 * L1 + Bp, z4]
            N2 = Phi2(Z0) - x2
            h = mpf(10) ** (-40)
            Zp, Zm = list(Z0), list(Z0)
            Zp[2] += h
            Zm[2] -= h
            dN1 = (Phi1(Zp) - Phi1(Zm)) / (2 * h)
            N1 = dN1 * N2 / (I2PI * K * lam)
            L1 = log((exp(-N1 / (I2PI * K * mu)) - 1) / kappa)
        pred2 = exp(L1)
        B = Bp - I2PI * delta3
        sol = findroot(Fsys, (z1, L1, S2 * L1 + B), tol=mpf(10) ** (-300), maxsteps=200)
        La, Lb = sol[1], sol[2]
        res = max(fabs(v) for v in Fsys(sol[0], La, Lb))
        lk = log(mpf(K))
        print("  %6s %12s %12s %16s %10s" % ("1e%d" % ex, nstr(re(La) / lk, 7), nstr(re(Lb) / re(La), 7),
                                           nstr(fabs(exp(La) / pred2 - 1), 3), nstr(res, 3)))
        assert res < mpf(10) ** (-120)
        assert fabs(exp(La) / pred2 - 1) < mpf('0.01')

if __name__ == "__main__":
    main()
