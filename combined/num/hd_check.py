"""Example HD: Theorem LS2(beta) needs Theta = kappa*exp(-k h_D/lambda) non-constant
(PRODUCTS_SURFACE.md, section 4, Lemma HD and Example HD).

n = 4, b = 1, a1 = 0.
    X:  Phi1 = y3*y2 + c1p,   Phi2 = (y1 + y2 - tau*y4)*(y2 + beta*y1) + c2p,
    W:  s = (s1, s2, 1 + s1*s2, 1 + s1*(1 + s2)).
xi0 = (-1, 1, 0, 0) is a smooth point of C, with rows q = e3 and L2' = (1, 1, 0, -tau).
chi = s3 = 1 + s1*s2 omits w* = 1 on W; the branch is p3 = 0.

* D = {s1 = 0} (v_rho = e1), u = s1, gamma = s2: kappa = gamma, h_D = log gamma, lambda = 1,
  so Theta = 1 is constant although h_D is non-constant and injective.  On the chart the rows
  combine to  exp(2 pi i tau p4) * y2 = -c1p * (1 + O(1/K)).
* D' = {s2 = 0} (v = e2), u' = s2, gamma' = s1: kappa' = gamma', h = log gamma' - tau log(1+gamma'),
  Theta' = (1 + gamma')^tau is non-constant, and Theorem LS2(beta) applies (normalised
  coordinate ut = u'*gamma', normalised h_D = -tau*log(1 + gamma')).
"""
from mpmath import mp, mpf, mpc, log, exp, pi, sqrt, nint, fabs, nstr, re, im, findroot, log1p

mp.dps = 100
I2PI = 2j * pi
beta = mpf('0.3')
c1p = mpc(0, '-0.7')          # arg(-c1p) = pi/2
c2p = mpc('0.4', '0.3')


def rows(y, K):
    """Normalised X-rows: Phi1/(2 pi i K), Phi2/(2 pi i K (1 - beta))."""
    y1, y2, y3, y4 = y
    tau = rows.tau
    return [(y3 * y2 + c1p) / (I2PI * K),
            ((y1 + y2 - tau * y4) * (y2 + beta * y1) + c2p) / (I2PI * K * (1 - beta))]


def y_D(L, g, p1, p2, p4):
    """Chart at D: u = e^L, gamma = e^g."""
    u, gam = exp(L), exp(g)
    return [I2PI * p1 + L, I2PI * p2 + g, log1p(u * gam), I2PI * p4 + log1p(u * (1 + gam))]


def y_Dp(Lt, w, p1, p2, p4):
    """Chart at D': ut = u'*gamma' = e^Lt (normalised), w = log(1 + gamma')."""
    gp = exp(w) - 1
    ut = exp(Lt)
    lg = log(gp)
    return [I2PI * p1 + lg, I2PI * p2 + Lt - lg, log1p(ut),
            I2PI * p4 + w + log1p(ut * exp(-w))]


def newton(f, x0, tol=None, maxit=60):
    try:
        x = findroot(f, x0, tol=tol or mpf(10) ** (-mp.dps + 15), maxsteps=maxit)
        return [x[0], x[1]], True
    except Exception:
        return None, False


def part1(tau, label, p4max):
    rows.tau = tau
    print("=" * 100)
    print("Part 1%s: chart at D, tau = %s.  Theta = 1 there." % (label, nstr(tau, 6)))
    print("  The exact rows force  omega := -c1p*exp(-2 pi i tau p4)/y2 = 1 + O(1/K).")
    print("  %3s %24s %12s %12s %10s %s" % ("p4", "K = |y2|/2pi (pred.)", "p2", "|omega-1|",
                                           "1/K", "Newton from the predicted point"))
    for p4 in range(1, p4max + 1):
        Y2 = -c1p * exp(-I2PI * tau * p4)          # predicted y2
        R = Y2 / I2PI                               # predicted p2 + g/(2 pi i)
        p2 = int(nint(re(R)))
        if p2 == 0:
            continue
        g0 = I2PI * (R - p2)                        # so that y2 = 2 pi i R
        K = fabs(Y2) / (2 * pi)
        omega = -c1p * exp(-I2PI * tau * p4) / (I2PI * p2)
        L0 = log(-c1p / Y2) - g0
        f = lambda L, g: rows(y_D(L, g, -p2, p2, p4), K)
        x, ok = newton(f, [L0, g0])
        if ok:
            y = y_D(x[0], x[1], -p2, p2, p4)
            res = max(fabs(v) for v in rows(y, K))
            near = fabs(exp(x[0])) * K < 10 and fabs(x[1]) < 10
            msg = "%s: |u| = %s, g = %s, resid %s" % (
                "chart point" if near else "converged far from D (not a chart point)",
                nstr(fabs(exp(x[0])), 3), nstr(x[1], 4), nstr(res, 3))
        else:
            msg = "no convergence"
        print("  %3d %24s %12d %12s %10s %s" % (p4, nstr(K, 6), p2, nstr(fabs(omega - 1), 3),
                                               nstr(1 / K, 3), msg))


def part1_curve(tau, p4):
    """On {Phi2 = 0} near D, row 1 is essentially independent of gamma."""
    rows.tau = tau
    Y2 = -c1p * exp(-I2PI * tau * p4)
    p2 = int(nint(re(Y2 / I2PI)))
    K = fabs(Y2) / (2 * pi)
    print("  Row 1 on the curve {Phi2 = 0}, sheet (p1, p2, 0, p4) = (-p2, %d, 0, %d), K = %s,"
          % (p2, p4, nstr(K, 6)))
    print("  at gamma = e^g for g on a circle (u solved from row 2):")
    vals = []
    for j in range(6):
        g = mpf('0.3') + mpf('0.8') * exp(2j * pi * j / 6)
        L0 = I2PI * tau * p4 - g                    # leading-order row 2
        f2 = lambda L: rows(y_D(L, g, -p2, p2, p4), K)[1]
        L = findroot(f2, L0, tol=mpf(10) ** (-80))
        r1 = rows(y_D(L, g, -p2, p2, p4), K)[0]
        vals.append(r1)
        print("    g = %-24s |u| = %-10s K * row 1 = %s" % (nstr(g, 4), nstr(fabs(exp(L)), 4),
                                                             nstr(K * r1, 10)))
    spread = max(fabs(v - vals[0]) for v in vals)
    print("    K * (spread over the circle) = %s, while K * |row 1| = %s" % (
        nstr(K * spread, 3), nstr(K * fabs(vals[0]), 3)))


def part2(tau, w0, Kexps):
    rows.tau = tau
    print("=" * 100)
    print("Part 2: chart at D', tau = %s.  Theta' = (1 + gamma')^tau, normalised h = -tau log(1+gamma')."
          % nstr(tau, 6))
    print("  Drifting sheets from Theorem LS2(beta), target w0 = log(1 + gamma'0) = %s" % nstr(w0, 4))
    print("  %8s %8s %6s %22s %12s %12s %10s %10s" % ("K", "m", "p4", "w = log(1+gamma')",
                                                    "|u'|*K", "resid", "e^y on W", "Lt+logK"))
    for e in Kexps:
        K = mpf(10) ** e
        p2 = int(K)
        ut = -c1p / (I2PI * K)
        Lt0 = log(ut)
        T = (-Lt0 + tau * w0) / I2PI               # m - tau*p4 = T
        p4 = int(nint(-im(T) / im(tau)))
        m = int(nint(re(T) + re(tau) * p4))
        w1 = (Lt0 + I2PI * (m - tau * p4)) / tau
        p1 = m - p2
        f = lambda Lt, w: rows(y_Dp(Lt, w, p1, p2, p4), K)
        x, ok = newton(f, [Lt0, w1])
        if not ok:
            print("  %8s  Newton failed" % ("1e%d" % e))
            continue
        y = y_Dp(x[0], x[1], p1, p2, p4)
        res = max(fabs(v) for v in rows(y, K))
        gp = exp(x[1]) - 1
        up = exp(x[0]) / gp
        # e^y on W: check s3 = 1 + s1*s2 and s4 = 1 + s1*(1 + s2)
        s = [exp(v) for v in y]
        onW = max(fabs(s[2] - 1 - s[0] * s[1]), fabs(s[3] - 1 - s[0] * (1 + s[1])))
        print("  %8s %8d %6d %22s %12s %12s %10s %10s" % ("1e%d" % e, m, p4, nstr(x[1], 6),
                                                         nstr(fabs(up) * K, 6), nstr(res, 3),
                                                         nstr(onW, 3), nstr(re(x[0]) + log(K), 5)))
        assert onW < mpf(10) ** (-(mp.dps - e - 20)), onW


if __name__ == "__main__":
    tauA = sqrt(2) + mpc(0, '0.8')
    tauB = mpc(0, '0.8')
    part1(tauA, "A (Re tau = sqrt 2)", 14)
    part1_curve(tauA, 10)
    part1(tauB, "B (Re tau = 0)", 14)
    part2(tauA, mpc('3.2', '3.1'), [2, 3, 4, 6, 8, 10, 15, 20, 25, 30])
