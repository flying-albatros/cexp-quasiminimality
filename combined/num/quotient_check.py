"""Numerical checks for combined/STRUCTURE_QUOTIENT.md, sections 4 and 5.

Part 1 (Theorem QA, Example QK).  n = 5, k = 3, r = 2, case A.
  X = {z_j = -(i/2pi) B_j(y')},  B_1 = y2(y1+y3),  B_2 = y3(y1+2 y2),
  W = {(phi_1(t), phi_2(t), phi_3(t), s4, s5 = phi_1(t) + s4)},  phi_i = (t-p_i)/(t-q_i).
  The punctures of W' have u_P = +-e_i and B_j(u_P, u_P) = 0, and the leading coefficient A is
  imaginary on i R^3: hypothesis (Tie) of Proposition D2_A fails at every puncture.
  Exponential points must be found over the compact part of W'.
Part 2 (Theorem QB, Question OV).  n = 4, k = r = 2, case B, C = 2 Pi_C.
  X = {y1 = i y2, y3 = 2 pi i ((y2/2 pi i)^2 + 1/2)} x C_{y4},
  W = {s2 = 1 + s1, s4 = 1 + s3}.  s3 omits the value -1 on every fibre.  At the exponential
  points of X' x W' near s1 = 0, exp(y3) is exponentially close to -1, but not equal to it.
"""
import random
from mpmath import mp, mpf, mpc, log, exp, pi, fabs, nint, im, re, sqrt

I = mpc(0, 1)

def part1():
    print("Part 1: points over the compact part of W' when (Tie) fails at every puncture")
    p = [mpc('0.3', '0.7'), mpc('-1.1', '0.2'), mpc('0.9', '-1.3')]
    q = [mpc('1.7', '0.4'), mpc('-0.6', '-0.8'), mpc('0.1', '1.9')]
    c = -I / (2 * pi)

    def l(t):
        return [log(t - p[i]) - log(t - q[i]) for i in range(3)]

    def dl(t):
        return [1 / (t - p[i]) - 1 / (t - q[i]) for i in range(3)]

    def B(y):
        return y[1] * (y[0] + y[2]), y[2] * (y[0] + 2 * y[1])

    def dB(y, d):
        return (d[1] * (y[0] + y[2]) + y[1] * (d[0] + d[2]),
                d[2] * (y[0] + 2 * y[1]) + y[2] * (d[0] + 2 * d[1]))

    kap = [mpf(1), sqrt(mpf(2)) / 2, -sqrt(mpf(3))]
    # (Tie): on each leaf the direction of Re A is constant
    for i in range(3):
        u = [mpf(1) if j == i else mpf(0) for j in range(3)]
        vals = []
        for tau in (mpc(-1, '0.3'), mpc(-2, '-1.7'), mpc('-0.5', 4)):
            z = B([tau * u[j] + 2 * pi * I * kap[j] for j in range(3)])
            a = [re(c * z[0]) / re(tau), re(c * z[1]) / re(tau)]
            vals.append(a)
        spread = max(fabs(vals[a][j] - vals[0][j]) for a in range(3) for j in range(2))
        print("  leaf along e_%d: Re A/Re tau = (%s, %s), spread %s" % (
            i + 1, mp.nstr(vals[0][0], 6), mp.nstr(vals[0][1], 6), mp.nstr(spread, 2)))
    random.seed(1)
    for K in (10, 10**2, 10**4, 10**8, 10**16):
        k = [int(nint(K * x)) for x in kap]

        def yy(t):
            lt = l(t)
            return [2 * pi * I * k[j] + lt[j] for j in range(3)]

        def zz(t):
            b = B(yy(t))
            return c * b[0], c * b[1]

        found = []
        tries = 0
        while len(found) < 3 and tries < 400:
            tries += 1
            t = mpc(random.uniform(-3, 3), random.uniform(-3, 3))
            # leading balance |e^{z1}| = |e^{z2}| or one of them against phi_1
            for pair in (0, 1, 2):
                s = t
                ok = True
                for it in range(60):
                    z1, z2 = zz(s)
                    d1, d2 = [c * x for x in dB(yy(s), dl(s))]
                    ph = (s - p[0]) / (s - q[0])
                    dph = ((s - q[0]) - (s - p[0])) / (s - q[0])**2
                    g, dg = {0: (z2 - z1, d2 - d1), 1: (z1 - log(-ph), d1 - dph / ph),
                             2: (z2 - log(ph), d2 - dph / ph)}[pair]
                    g = mpc(re(g), im(g) - 2 * pi * nint(im(g) / (2 * pi)))
                    st = g / dg
                    if fabs(st) > mpf('0.1'):
                        st = st / fabs(st) * mpf('0.1')
                    s = s - st
                    if fabs(s) > 20:
                        ok = False
                        break
                    if fabs(st) < mpf(10)**(-mp.dps + 25):
                        break
                else:
                    ok = False
                if not ok:
                    continue
                # Newton on the true equation, normalised by the largest term
                for it in range(60):
                    z1, z2 = zz(s)
                    d1, d2 = [c * x for x in dB(yy(s), dl(s))]
                    ph = (s - p[0]) / (s - q[0])
                    dph = ((s - q[0]) - (s - p[0])) / (s - q[0])**2
                    m = max(re(z1), re(z2), mpf(0))
                    e1, e2, e0 = exp(z1 - m), exp(z2 - m), exp(-m)
                    g = e2 - e1 - ph * e0
                    dg = d2 * e2 - d1 * e1 - dph * e0
                    st = g / dg
                    s = s - st
                    if fabs(st) < mpf(10)**(-mp.dps + 25) or fabs(s) > 20:
                        break
                res = fabs(g)
                dist = min(min(fabs(s - x) for x in p), min(fabs(s - x) for x in q))
                if res < mpf(10)**(-mp.dps + 40) and dist > mpf('0.02') and fabs(s) < 20:
                    if all(fabs(s - f[0]) > mpf(10)**(-mp.dps + 45) for f in found):
                        found.append((s, res, dist, pair))
        print("  K = %.0e: %d points; " % (K, len(found)) + "; ".join(
            "t = %s, dist to punctures %s, residual %s" % (
                mp.nstr(f[0], 6), mp.nstr(f[2], 3), mp.nstr(f[1], 2)) for f in found))

def part2():
    print("Part 2: omitted value -1 of s3; e^{y3} + 1 at the quotient points, k2 = 1..8")
    for k2 in range(1, 9):
        # unknown y2 near 2 pi i k2, y1 = i y2, e^{y2} = 1 + e^{y1}
        y2 = 2 * pi * I * k2
        for it in range(200):
            new = 2 * pi * I * k2 + log(1 + exp(I * y2))
            if fabs(new - y2) < mpf(10)**(-mp.dps + 10):
                y2 = new
                break
            y2 = new
        s1 = exp(I * y2)
        y3 = 2 * pi * I * ((y2 / (2 * pi * I))**2 + mpf(1) / 2)
        s3 = exp(y3)
        gap = s3 + 1
        s4 = 1 + s3
        y4 = log(s4)
        chk = max(fabs(exp(y2) - 1 - s1), fabs(exp(y4) - 1 - exp(y3)))
        print("  k2 = %d: |s1| = %s, |e^{y3}+1| = %s, ratio to 2 k2 |s1| = %s, Re y4 = %s, "
              "residual %s" % (k2, mp.nstr(fabs(s1), 6), mp.nstr(fabs(gap), 6),
                               mp.nstr(fabs(gap) / (2 * k2 * fabs(s1)), 12),
                               mp.nstr(re(y4), 8), mp.nstr(chk, 2)))

if __name__ == "__main__":
    mp.dps = 110
    part1()
    part2()
