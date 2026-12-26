"""Numerical check for Proposition Z_LS2 (PRODUCTS_SURFACE.md section 4d): density from one ray
of sheets at the corner chart, case (gamma), with a rational direction xi0.

Setting (n = 4, real top forms, so L is real: case gamma).
  xi0 = e2 (rational), q = e1, r = (0, 0, sqrt 2, -1), so the row space of L(xi0) is
  span(e1, r) and q is its only rational direction (s = 1). ker L(xi0) meets Z^4 in Z e2, so the
  sheets near K xi0 form rays (0, K, p3, p4), K in N.
  F1 = y1 (mu y2 + a3 y3 + a4 y4) + b1 y1^2 + Q(y3, y4)
  F2 = (sqrt2 y3 - y4)(e2 y2 + e3 y3 + e4 y4) + y1 (f2 y2 + f3 y3 + f4 y4) + f11 y1^2
  Phi_i = F_i + (complex linear part) + (complex constant).
W: s = (w*(1 + kappa u1), d0 + u1 + ee u2, u1 (1 + aa u2), u2 (1 + bb u1 + cc u2)), with the
corner u = 0 on the rays v_rho = e3, v_rho' = e4. So s^q = s1 omits w* on W, and
zeta = (r.v_rho)/(r.v_rho') = -sqrt 2: the sign condition holds and t = -zeta = sqrt 2 is
irrational.

Checked:
 (1) the corner-chart points on one ray of sheets (0, K, p3, p4), for K = 10^2 ... 10^30 (Newton
     from the LS2c prediction; residuals);
 (2) Re L2 / Re L1 -> t = sqrt 2 along the ray. Puiseux branches at the corner have rational
     limits of log|u2| / log|u1|, so the ray curve lies in no analytic curve germ there
     (Lemma ND_P), and no character s^mu is constant on it;
 (3) a rank test: the 45 monomials of degree <= 2 in (y, s), evaluated at 60 exponential points
     of this single ray, have the same numerical rank as at random points of X x W, at 140
     digits. So no quadric vanishes on the points of one ray unless it vanishes on X x W. The
     singular values along a ray decay geometrically, as for any one-parameter analytic family,
     so higher degrees need correspondingly higher precision.
"""
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, nstr, re, matrix, svd_c, rand
from itertools import combinations_with_replacement

mp.dps = 60
I2PI = 2j * pi
S2 = sqrt(2)
R3, R4 = S2, mpf(-1)

# real top-form coefficients (case gamma)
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


# linear data at xi0 = e2: grad F1 = mu0 e1, grad F2 = (f2, 0, e2 r3, e2 r4)
mu, l1, e_ = mu0, f2c, e2c
c1, c2 = lin1[1], lin2[1]                    # Phi_{i,1}(xi0)
logw = -c1 / mu                              # coincidence branch j0 = 0
wstar = exp(logw)
cpp = c2 - l1 * c1 / mu


def s_of(u1, u2):
    return [wstar * (1 + kappa * u1), d0 + u1 + ee * u2, u1 * (1 + aa * u2),
            u2 * (1 + bb * u1 + cc * u2)]


def ys(La, Lb, K, p3, p4):
    u1, u2 = exp(La), exp(Lb)
    return [logw + log(1 + kappa * u1), I2PI * K + log(d0 + u1 + ee * u2),
            I2PI * p3 + La + log(1 + aa * u2), I2PI * p4 + Lb + log(1 + bb * u1 + cc * u2)]


def point(K, p3, p4):
    K = mpf(K)
    B = I2PI * e_ * (R3 * p3 + R4 * p4) + cpp      # second row: e(sqrt2 L1 - L2) + B = 0
    L1 = -log(K)
    for _ in range(100):
        L2 = S2 * L1 + B / e_
        Z = [logw, log(d0), I2PI * p3 + L1, I2PI * p4 + L2]
        N1 = Phi1(Z) - x1
        L1 = log((exp(-N1 / (I2PI * K * mu)) - 1) / kappa)
    KK = K ** 2
    Fn = lambda La, Lb: [(Phi1(ys(La, Lb, K, p3, p4)) - x1) / KK,
                         (Phi2(ys(La, Lb, K, p3, p4)) - x2) / KK]
    sol = findroot(Fn, (L1, S2 * L1 + B / e_), tol=mpf(10) ** (-(mp.dps - 15)), maxsteps=100)
    La, Lb = sol[0], sol[1]
    res = max(fabs(v) for v in Fn(La, Lb))
    y = ys(La, Lb, K, p3, p4)
    s = [exp(v) for v in y]
    # e^y on W, with the lattice part 2 pi i p removed first (it would cost digits at K = 10^30)
    pl = [0, K, p3, p4]
    sw = s_of(exp(La), exp(Lb))
    wres = max(fabs(exp(y[i] - I2PI * pl[i]) - sw[i]) / fabs(sw[i]) for i in range(4))
    return La, Lb, y, s, res, wres


P3, P4 = 1, -2                                     # one ray of sheets (0, K, P3, P4)


def refresh():
    """Recompute the derived constants at the current precision. (Kept at the old precision,
    2 pi i would put e^y off W by K * 10^(-60), which a rank test at 140 digits sees.)"""
    global I2PI, logw, wstar, cpp
    I2PI = 2j * pi
    logw = -c1 / mu
    wstar = exp(logw)
    cpp = c2 - l1 * c1 / mu


mp.dps = 100     # |y2| ~ 2 pi K costs log10(K) digits of absolute precision in y2
refresh()
print("=" * 96)
print("ray of sheets (0, K, %d, %d); t = -zeta = sqrt 2 = %s" % (P3, P4, nstr(S2, 12)))
print("  %8s %13s %13s %13s %11s %11s" % ("K", "ReL1/logK", "ReL2/logK", "ReL2/ReL1",
                                        "resid", "e^y in W"))
worst = mpf(0)
for ex in (2, 3, 4, 6, 8, 12, 20, 30):
    K = 10 ** ex
    La, Lb, y, s, res, wres = point(K, P3, P4)
    lk = log(mpf(K))
    worst = max(worst, res, wres)
    print("  %8s %13s %13s %13s %11s %11s" % ("1e%d" % ex, nstr(re(La) / lk, 8),
                                            nstr(re(Lb) / lk, 8), nstr(re(Lb) / re(La), 8),
                                            nstr(res, 3), nstr(wres, 3)))
    assert re(La) < -2 and re(Lb) < -2
print("  Re L2/Re L1 approaches sqrt 2 = 1.41421356; the nearest rationals with small denominators")
print("  (7/5 = 1.4, 17/12 = 1.41667, 41/29 = 1.41379) are excluded by the leading-order formula.")
print("worst residual (X-equations, and e^y on W) = %s" % nstr(worst, 3))
assert worst < mpf(10) ** (-45)

# ---------------------------------------------------------------- rank test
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


def random_point():
    # y in X: random (y1, y2), then Newton for (y3, y4); s in W: random (u1, u2)
    while True:
        y1 = mpc(rand() * 4 - 2, rand() * 4 - 2)
        y2 = mpc(rand() * 4 - 2, rand() * 4 - 2)
        try:
            sol = findroot(lambda a, b: [Phi1([y1, y2, a, b]) - x1, Phi2([y1, y2, a, b]) - x2],
                           (mpc(rand() * 2 - 1, rand() * 2 - 1), mpc(rand() * 2 - 1, rand() * 2 - 1)),
                           tol=mpf(10) ** (-(mp.dps - 15)), maxsteps=60)
        except (ValueError, ZeroDivisionError):
            continue
        y = [y1, y2, sol[0], sol[1]]
        if max(fabs(v) for v in y) > 8:
            continue
        u1 = mpc(rand() - 0.5, rand() - 0.5)
        u2 = mpc(rand() - 0.5, rand() - 0.5)
        return y + s_of(u1, u2)


def sing_vals(rows):
    A = matrix(rows)
    return sorted([fabs(v) for v in svd_c(A, compute_uv=False)], reverse=True)


def numrank(sv):
    # singular values above the noise floor of the working precision; the points along one ray
    # give geometrically decaying singular values (a one-parameter analytic family), so a fixed
    # gap ratio is not a usable cut
    floor = mpf(10) ** (-(mp.dps - 40))
    return sum(1 for v in sv if v > floor)


mp.dps = 140
refresh()
for D, Ks in ((2, list(range(40, 40 + 4 * 60, 4))),):
    mons = monomials(D)
    print("=" * 96)
    print("degree <= %d: %d monomials in (y1..y4, s1..s4)" % (D, len(mons)))
    rows_gen = [evalrow(random_point(), mons) for _ in range(len(mons) + 15)]
    sv_gen = sing_vals(rows_gen)
    rk_gen = numrank(sv_gen)
    rows_ray = []
    for K in Ks:
        La, Lb, y, s, res, wres = point(K, P3, P4)
        rows_ray.append(evalrow(y + s, mons))
    sv_ray = sing_vals(rows_ray)
    rk_ray = numrank(sv_ray)
    print("  random points of X x W: rank %d of %d; singular values around the cut: %s | %s"
          % (rk_gen, len(mons), nstr(sv_gen[rk_gen - 1], 3), nstr(sv_gen[rk_gen], 3)
             if rk_gen < len(sv_gen) else "-"))
    print("  %d points of the ray K = %d..%d: rank %d; singular values around the cut: %s | %s"
          % (len(Ks), Ks[0], Ks[-1], rk_ray, nstr(sv_ray[rk_ray - 1], 3),
             nstr(sv_ray[rk_ray], 3) if rk_ray < len(sv_ray) else "-"))
    print("  ray singular values: " + " ".join(nstr(v, 2) for v in sv_ray))
    assert rk_ray == rk_gen, "the ray points satisfy an extra relation"
print("=" * 96)
print("One ray of sheets has the full rank of X x W in degree <= 2: no quadric vanishes on its")
print("points unless it vanishes on X x W (5 relations: Phi1, Phi2 and three quadrics of W).")
