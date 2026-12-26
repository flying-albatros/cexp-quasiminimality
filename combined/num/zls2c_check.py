"""Numerical check for Propositions Z_LS2c and Z_LS2beta (PRODUCTS_SURFACE.md section 4d):
density on spiralling corner rays and on the rays of single drifting sheets.

Part A (spiralling corner, Proposition Z_LS2c).
  The example of zls2_check.py with r = (0, 0, r3, -1), r3 = 1.2 + 0.8 i complex, so L2' is not
  real modulo q, and zeta = (L2'.v_rho)/(L2'.v_rho') = -r3 is not real.
  Lambda = 1 (k = 1, k' = 0), so (CC) is Re(1/Lambda) > 0 and Re(zeta/Lambda) < 0: it holds.
  Along one ray of sheets (0, K, p3, p4), the points spiral: arg u2 = Im L2 tends to -infinity
  like -0.8 Re(-L1), while Re L2 / Re L1 -> 6/5 is rational.
  Checked:
  (A1) the corner-chart points on one ray for K = 10^2 ... 10^30 (Newton from the LS2c
       prediction; residuals, e^y on W);
  (A2) the spiral: 5 L2 - 6 L1 = 4i L1 + const + O(u) diverges. On a Puiseux branch through the
       corner with exponent ratio 6/5 it would converge. So the ray curve lies in no analytic curve
       germ there (Lemma ND_P(b)), although the ratio is rational;
  (A3) a rank test on 60 points of this one ray, at 140 digits: the 45 monomials of degree <= 2
       in (y, s) have the rank of random points of X x W.
Part B (one drifting sheet, Proposition Z_LS2beta).
  The case (beta) example of ls2_check.py (k = 1). Its sheet (p3, p4) = (1, -1) carries points of
  Theorem LS2(beta) only for K in a window near 10^3 ... 10^5. Here the solution on that sheet is
  continued in K, by Newton with small steps in log K, from K = 10^3 to 10^30.
  Checked:
  (B1) the continued solution exists all the way, with log|u| / log K -> -1. Its point g of the
       boundary curve D winds around the corner g = -cc of D: Im log(cc + g) decreases linearly in
       log K, while |cc + g| stays small. There zeta = l3/(3 l4) has Re zeta > 0 (small), so the
       winding slowly recedes from the corner instead of converging to it;
  (B2) at integer K every point of the continued curve is an exponential point (e^y on W);
  (B3) rank tests on 60 integer points of this one sheet, inside the window and far beyond it
       (K near 10^8), at 140 digits: the rank of random points of X x W.
"""
import sys
import os
from itertools import combinations_with_replacement
from mpmath import (mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, nstr, re, im, matrix,
                    svd_c, rand)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ls2_check as LB                                   # Part B data (no output on import)

I2PI = 2j * pi

# ---------------------------------------------------------------- Part A: data (zls2_check, r3 complex)
R3, R4 = mpc('1.2', '0.8'), mpf(-1)
mu0, a3, a4, b1 = mpf('0.9'), mpf('-0.4'), mpf('0.3'), mpf('0.25')
g33, g34, g44 = mpf('0.6'), mpf('-0.35'), mpf('0.45')
e2c, e3c, e4c = mpf('0.5'), mpf('0.3'), mpf('-0.2')
f2c, f3c, f4c, f11 = mpf('-0.3'), mpf('0.45'), mpf('0.2'), mpf('0.15')
lin1 = [mpc('0.3', '0.2'), mpc('-0.5', '0.4'), mpc('0.2', '-0.3'), mpc('0.1', '0.25')]
lin2 = [mpc('-0.2', '0.5'), mpc('0.4', '0.1'), mpc('0.35', '-0.2'), mpc('-0.15', '0.3')]
k10, k20 = mpc('0.1', '-0.2'), mpc('-0.3', '0.1')
x1, x2 = mpc('0.6', '0.3'), mpc('-0.4', '0.5')
kappa, aa, bb, cc, d0, ee = (mpc('0.6', '0.8'), mpc('0.5', '-0.3'), mpc('0.3', '0.2'),
                             mpc('-0.2', '0.4'), mpc('1.3', '0.6'), mpc('0.4', '-0.25'))


def F1(y):
    return (y[0] * (mu0 * y[1] + a3 * y[2] + a4 * y[3]) + b1 * y[0] ** 2
            + g33 * y[2] ** 2 + g34 * y[2] * y[3] + g44 * y[3] ** 2)


def F2(y):
    return ((R3 * y[2] + R4 * y[3]) * (e2c * y[1] + e3c * y[2] + e4c * y[3])
            + y[0] * (f2c * y[1] + f3c * y[2] + f4c * y[3]) + f11 * y[0] ** 2)


def Phi1(y):
    return F1(y) + sum(lin1[i] * y[i] for i in range(4)) + k10


def Phi2(y):
    return F2(y) + sum(lin2[i] * y[i] for i in range(4)) + k20


c1, c2 = lin1[1], lin2[1]
zeta = -R3                                    # lambda / lambda' = (e r3) / (e r4)


def set_dps(d):
    """Set the precision, and recompute the derived constants at it: 2 pi i (kept at a lower
    precision it would put e^y off W by K times its error) and the coincidence value of X, so
    that it agrees with the omitted value of W to the working precision."""
    global I2PI, logw, wstar, cpp
    mp.dps = d
    I2PI = 2j * pi
    LB.I2PI = 2j * pi
    logw = -c1 / mu0
    wstar = exp(logw)
    cpp = c2 - f2c * c1 / mu0
    LB.logw = -LB.c1 / LB.mu
    LB.cpp = LB.c2 - LB.l1 * LB.c1 / LB.mu


set_dps(60)


def s_of(u1, u2):
    return [wstar * (1 + kappa * u1), d0 + u1 + ee * u2, u1 * (1 + aa * u2),
            u2 * (1 + bb * u1 + cc * u2)]


def ys(La, Lb, K, p3, p4):
    u1, u2 = exp(La), exp(Lb)
    return [logw + log(1 + kappa * u1), I2PI * K + log(d0 + u1 + ee * u2),
            I2PI * p3 + La + log(1 + aa * u2), I2PI * p4 + Lb + log(1 + bb * u1 + cc * u2)]


def pointA(K, p3, p4):
    K = mpf(K)
    B = I2PI * e2c * (R3 * p3 + R4 * p4) + cpp      # second row: e (r3 L1 - L2) + B = 0
    L1 = -log(K)
    for _ in range(100):
        L2 = R3 * L1 + B / e2c
        Z = [logw, log(d0), I2PI * p3 + L1, I2PI * p4 + L2]
        N1 = Phi1(Z) - x1
        L1 = log((exp(-N1 / (I2PI * K * mu0)) - 1) / kappa)
    KK = K ** 2
    Fn = lambda La, Lb: [(Phi1(ys(La, Lb, K, p3, p4)) - x1) / KK,
                         (Phi2(ys(La, Lb, K, p3, p4)) - x2) / KK]
    sol = findroot(Fn, (L1, R3 * L1 + B / e2c), tol=mpf(10) ** (-(mp.dps - 15)), maxsteps=100)
    La, Lb = sol[0], sol[1]
    res = max(fabs(v) for v in Fn(La, Lb))
    y = ys(La, Lb, K, p3, p4)
    pl = [0, K, p3, p4]
    sw = s_of(exp(La), exp(Lb))
    wres = max(fabs(exp(y[i] - I2PI * pl[i]) - sw[i]) / fabs(sw[i]) for i in range(4))
    return La, Lb, y, sw, res, wres


# ---------------------------------------------------------------- rank-test helpers
VARS = 8


def monomials(D):
    out = [()]
    for d in range(1, D + 1):
        out += list(combinations_with_replacement(range(VARS), d))
    return out


def evalrow(v, mons):
    row = []
    for m in mons:
        val = mpc(1)
        for i in m:
            val *= v[i]
        row.append(val)
    nrm = sqrt(sum(fabs(c) ** 2 for c in row))
    return [c / nrm for c in row]


def sing_vals(rows):
    return sorted([fabs(v) for v in svd_c(matrix(rows), compute_uv=False)], reverse=True)


def numrank(sv):
    floor = mpf(10) ** (-(mp.dps - 40))
    return sum(1 for v in sv if v > floor)


def random_point(P1, P2, X1, X2, s_rand):
    while True:
        y1 = mpc(rand() * 4 - 2, rand() * 4 - 2)
        y2 = mpc(rand() * 4 - 2, rand() * 4 - 2)
        try:
            sol = findroot(lambda a, b: [P1([y1, y2, a, b]) - X1, P2([y1, y2, a, b]) - X2],
                           (mpc(rand() * 2 - 1, rand() * 2 - 1), mpc(rand() * 2 - 1, rand() * 2 - 1)),
                           tol=mpf(10) ** (-(mp.dps - 15)), maxsteps=60)
        except (ValueError, ZeroDivisionError):
            continue
        y = [y1, y2, sol[0], sol[1]]
        if max(fabs(v) for v in y) > 8:
            continue
        return y + s_rand()


def report_rank(label, rows_gen, rows_ray, nray):
    sv_gen, sv_ray = sing_vals(rows_gen), sing_vals(rows_ray)
    rg, rr = numrank(sv_gen), numrank(sv_ray)
    print("  random points of X x W: rank %d of %d; around the cut: %s | %s"
          % (rg, len(rows_gen[0]), nstr(sv_gen[rg - 1], 3), nstr(sv_gen[rg], 3)))
    print("  %s (%d points): rank %d; around the cut: %s | %s"
          % (label, nray, rr, nstr(sv_ray[rr - 1], 3),
             nstr(sv_ray[rr], 3) if rr < len(sv_ray) else "-"))
    assert rr == rg, "the points satisfy an extra relation"


# ---------------------------------------------------------------- Part A1, A2
P3, P4 = 1, -2
set_dps(100)
print("=" * 100)
print("Part A: spiralling corner chart, r3 = %s, zeta = -r3 = %s, Lambda = 1" % (nstr(R3, 3),
                                                                                nstr(zeta, 3)))
print("one ray of sheets (0, K, %d, %d)" % (P3, P4))
print("  %6s %11s %11s %11s %11s %13s %10s %10s" % ("K", "ReL1/logK", "ReL2/ReL1", "Im L2",
                                                   "|5L2-6L1|", "law residual", "resid",
                                                   "e^y in W"))
worst = mpf(0)
for ex in (2, 3, 4, 6, 8, 12, 20, 30):
    K = 10 ** ex
    La, Lb, y, s, res, wres = pointA(K, P3, P4)
    lk = log(mpf(K))
    worst = max(worst, res, wres)
    B = I2PI * e2c * (R3 * P3 + R4 * P4) + cpp
    law = fabs(5 * Lb - 6 * La - (5 * R3 - 6) * La - 5 * B / e2c)    # row 2: L2 = r3 L1 + B/e + O(u)
    print("  %6s %11s %11s %11s %11s %13s %10s %10s" % (
        "1e%d" % ex, nstr(re(La) / lk, 6), nstr(re(Lb) / re(La), 6), nstr(im(Lb), 6),
        nstr(fabs(5 * Lb - 6 * La), 6), nstr(law, 3), nstr(res, 3), nstr(wres, 3)))
    assert re(La) < -2 and re(Lb) < -2
print("  Re L2/Re L1 -> 6/5, a rational limit (slowly: the corrections are O(log log K/log K)).")
print("  But 5 L2 - 6 L1 = (5 r3 - 6) L1 + 5B/e + O(u) = 4i L1 + const + O(u) diverges (law residual):")
print("  the points spiral (arg u2 = Im L2 -> -oo), and lie on no Puiseux branch through the corner,")
print("  on which 5 log u2 - 6 log u1 would converge.")
print("worst residual (X-equations, and e^y on W) = %s" % nstr(worst, 3))
assert worst < mpf(10) ** (-45)

# ---------------------------------------------------------------- Part A3: rank test on one ray
set_dps(140)
mons = monomials(2)
print("=" * 100)
print("Part A, rank test in degree <= 2: %d monomials in (y1..y4, s1..s4)" % len(mons))
srandA = lambda: s_of(mpc(rand() - 0.5, rand() - 0.5), mpc(rand() - 0.5, rand() - 0.5))
rows_gen = [evalrow(random_point(Phi1, Phi2, x1, x2, srandA), mons) for _ in range(len(mons) + 15)]
KsA = list(range(40, 40 + 4 * 60, 4))
rows_ray = []
for K in KsA:
    La, Lb, y, s, res, wres = pointA(K, P3, P4)
    rows_ray.append(evalrow(y + s, mons))
report_rank("spiralling ray K = %d..%d" % (KsA[0], KsA[-1]), rows_gen, rows_ray, len(KsA))

# ---------------------------------------------------------------- Part B: one drifting sheet
k = 1
Q3, Q4 = 1, -1
zc = LB.l3 / (3 * LB.l4)                       # zeta at the corner g = -cc of D


def FB(Lv, ev, K):
    y = LB.y_of(Lv, ev, K, Q3, Q4, k)
    return [LB.Phi1(y) - LB.x1, LB.Phi2(y) - LB.x2]


def start_window(K):
    """The LS2(beta) prediction on the fixed sheet, as in ls2_check.py, then Newton."""
    eta = log(mpf('0.15')) - 0.5j * pi
    Lv = -log(K) / k
    for _ in range(60):
        eta = findroot(lambda e: LB.hD(e) + LB.l3 * Lv + LB.cpp + I2PI * (LB.l3 * Q3 + LB.l4 * Q4),
                       eta)
        g = LB.gofeta(eta)
        Z = [LB.logw, log(g), I2PI * Q3 + Lv + log(1 + LB.aa * g), I2PI * Q4 + 3 * eta]
        Lv = log(-(LB.Phi1(Z) - LB.x1) / (I2PI * K * LB.mu * LB.kappa)) / k
    sol = findroot(lambda a, b: FB(a, b, K), (Lv, eta), tol=mpf(10) ** (-(mp.dps - 15)))
    return sol[0], sol[1]


def sB(Lv, ev):
    u, g = exp(Lv), LB.gofeta(ev)
    return [exp(LB.logw) * (1 + LB.kappa * u), g, u * (1 + LB.aa * g + LB.bb * u),
            (LB.cc + g) ** 3 * (1 + LB.ee * u)]


def continue_sheet(K0, targets, marks=(), h=mpf('0.02')):
    """Continue the solution on the sheet (Q3, Q4) from K0 in log K; record it at the targets
    (integers) and at the marks (print only)."""
    Lv, ev = start_window(mpf(K0))
    t = log(mpf(K0))
    stops = sorted([(log(mpf(T)), 'T', T) for T in targets] + [(log(mpf(M)), 'M', M) for M in marks])
    out, prev = {}, None
    for (ts, kind, val) in stops:
        while t < ts:
            tn = min(t + h, ts)
            Kn = mpf(val) if tn == ts else exp(tn)
            dt = tn - t
            if prev is not None and prev[2] > 0:
                gL = Lv + (Lv - prev[0]) * dt / prev[2]
                ge = ev + (ev - prev[1]) * dt / prev[2]
            else:
                gL, ge = Lv - dt / k, ev
            sol = findroot(lambda a, b: FB(a, b, Kn), (gL, ge), tol=mpf(10) ** (-(mp.dps - 20)),
                           maxsteps=60)
            prev = (Lv, ev, dt)
            Lv, ev, t = sol[0], sol[1], tn
        if kind == 'T':
            out[val] = (Lv, ev)
        else:
            K = mpf(val)
            g = LB.gofeta(ev)
            y = LB.y_of(Lv, ev, K, Q3, Q4, k)
            sw = sB(Lv, ev)
            pl = [0, K, Q3, Q4]
            wres = max(fabs(exp(y[i] - I2PI * pl[i]) - sw[i]) / fabs(sw[i]) for i in range(4))
            res = max(fabs(v) for v in FB(Lv, ev, K)) / K
            print("  %6s %12s %13s %12s %14s %10s %10s" % (
                "1e%d" % round(float(log(K, 10))), nstr(re(Lv) / t, 6), nstr(fabs(LB.cc + g), 5),
                nstr(im(ev), 7), nstr(-im(ev) / (2 * pi), 5), nstr(res, 3), nstr(wres, 3)))
            assert res < mpf(10) ** (-(mp.dps - 30)) and wres < mpf(10) ** (-(mp.dps - 30))
    return out


set_dps(70)
print("=" * 100)
print("Part B: the case (beta) example of ls2_check.py (k = 1), one fixed sheet (p3, p4) = (%d, %d)"
      % (Q3, Q4))
print("  zeta at the corner g = -cc: l3/(3 l4) = %s (Re > 0: the winding recedes slowly)"
      % nstr(zc, 6))
print("  %6s %12s %13s %12s %14s %10s %10s" % ("K", "ReL/logK", "|cc + g|", "Im eta",
                                               "turns round -cc", "resid/K", "e^y in W"))
continue_sheet(1000, [], marks=[10 ** e for e in (3, 4, 5, 6, 8, 10, 12, 16, 20, 25, 30)])
print("  The sheet carries a solution for every K >= 10^3, not only in its window: g winds round")
print("  the corner g = -cc of D (Im eta = Im log(cc + g) decreases linearly in log K), while u -> 0")
print("  at the log-scale rate. At integer K these are exponential points (last column).")

set_dps(140)
print("=" * 100)
print("Part B, rank tests on the one sheet (%d, %d), degree <= 2" % (Q3, Q4))
srandB = lambda: sB(log(mpc(rand() * 0.6 + 0.1, rand() * 0.6 - 0.3)),
                    log(LB.cc + mpc(rand() * 2 - 1, rand() * 2 - 1)))
rows_gen = [evalrow(random_point(LB.Phi1, LB.Phi2, LB.x1, LB.x2, srandB), mons)
            for _ in range(len(mons) + 15)]
win = sorted(set(int(1000 * mpf('1.05') ** j) for j in range(60)))
far = sorted(set(int(10 ** 8 * mpf('1.05') ** j) for j in range(60)))
sols = continue_sheet(1000, win + far)
for label, Ks in (("window K = %d..%d" % (win[0], win[-1]), win),
                  ("far beyond the window, K = %d..%d" % (far[0], far[-1]), far)):
    rows = []
    for K in Ks:
        Lv, ev = sols[K]
        y = LB.y_of(Lv, ev, mpf(K), Q3, Q4, k)
        rows.append(evalrow(y + sB(Lv, ev), mons))
    report_rank(label, rows_gen, rows, len(Ks))
print("=" * 100)
print("One spiralling ray, and one drifting sheet followed far beyond its window, each have the")
print("full rank of X x W in degree <= 2: no quadric vanishes on their points unless it vanishes")
print("on X x W.")
