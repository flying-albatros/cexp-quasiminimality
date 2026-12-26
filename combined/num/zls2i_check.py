"""Numerical check for Proposition Z_LS2iota(beta) (PRODUCTS_SURFACE.md section 4d): density at
an irrational real point xi0, case (beta), along one segment of sheets in a rational direction.

Setting (n = 4). xi0 = (0, 1, sqrt 2, sqrt 3) lies in no proper rational subspace of q^perp,
q = e1. So ker L(xi0) contains no lattice vector: there are no rays of sheets.
  F1 = y1 (mu0 y2 + a3 y3 + a4 y4) + b1 y1^2 + Q(y3 - sqrt2 y2, y4 - sqrt3 y2),
  F2 = (r . y)(e . y) + y1 (f . y) + f11 y1^2,   with r = (0, r2, r3, r4), r . xi0 = 0,
so grad F1(xi0) = mut e1 and grad F2(xi0) = (f.xi0, E r2, E r3, E r4), E := e . xi0. The row space
of L(xi0) meets Q^4 in Q e1 only (s = 1), and L2' = E (0, r2, r3, r4) is not real modulo e1
(r3/r4 is not real): case (beta), with lambda = L2'.e3 = E r3 != 0 and G = L2'(e1^perp cap Z^4)
dense in C.
W: s(u, g) = (w* (1 + kappa u), g, u (1 + a g + b u), (cc + g)^3 (1 + e u)) as in ls2_check.py,
so s1 = s^q omits w* = exp(-c1/mut), with the coincidence curve D = {u = 0} over e3.

The segment. omega = (0, 326491, 461728, 565499) approximates the direction of xi0 to 2*10^-4
(simultaneous approximation of sqrt 2 and sqrt 3). Along p_j = p0 + j omega, j = 0..59, starting
near K = 1.2*10^6, the offset delta = p - K xi0 (K = p2) changes by 0.013 in all, while K grows by
a factor 17. So the segment behaves like a window of Proposition Z_LS2beta: u and the point g of
D move, and the sheet offset stays almost fixed.
Checked:
  (1) the chart point on every sheet of the segment (Newton, continued along the segment;
      residuals; e^y on W);
  (2) the motion along the segment: log|u| / log K, and the arc traced by g on D;
  (3) a rank test at 140 digits: the 45 monomials of degree <= 2 in (y, s), evaluated at the 60
      exponential points of the segment, have the rank of random points of X x W.
"""
import math
from itertools import combinations_with_replacement
from mpmath import (mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, nstr, re, im, matrix,
                    svd_c, rand, floor)

# ---------------------------------------------------------------- data (exact decimals)
mu0, a3, a4, b1 = mpf('0.9'), mpf('-0.4'), mpf('0.3'), mpf('0.25')
qA, qB, qC = mpc('0.6', '0.1'), mpc('-0.35', '0.2'), mpc('0.45', '-0.15')
r3c, r4c = mpc('0.6', '0.25'), mpc('-0.2', '0.55')
e2c, e3c, e4c = mpf('0.5'), mpf('0.3'), mpf('-0.2')
f2c, f3c, f4c, f11 = mpc('-0.3', '0.1'), mpc('0.45', '0.2'), mpc('0.2', '-0.1'), mpf('0.15')
lin1 = [mpc('0.3', '0.2'), mpc('-0.5', '0.4'), mpc('0.2', '-0.3'), mpc('0.1', '0.25')]
lin2 = [mpc('-0.2', '0.5'), mpc('0.4', '0.1'), mpc('0.35', '-0.2'), mpc('-0.15', '0.3')]
k10, k20 = mpc('0.1', '-0.2'), mpc('-0.3', '0.1')
x1, x2 = mpc('0.6', '0.3'), mpc('-0.4', '0.5')
kappa, aa, bb, cc, ee = (mpc('0.6', '0.8'), mpc('0.5', '-0.3'), mpc('0.3', '0.2'),
                         mpc('1.2', '0.4'), mpc('0.4', '-0.2'))
OMEGA = (0, 326491, 461728, 565499)
G0 = mpc('0.7', '0.4')                        # target point of D for the start of the segment
NSEG = 60


def set_dps(d):
    """Set the precision and recompute every derived constant at it."""
    global I2PI, S2, S3, XI0, r2c, mut, Ec, c1, c2, cpp, logw, wstar, lam
    mp.dps = d
    I2PI = 2j * pi
    S2, S3 = sqrt(2), sqrt(3)
    XI0 = [mpf(0), mpf(1), S2, S3]
    r2c = -S2 * r3c - S3 * r4c                 # r . xi0 = 0
    mut = mu0 + a3 * S2 + a4 * S3              # grad F1(xi0) = mut e1
    Ec = e2c + e3c * S2 + e4c * S3             # e . xi0
    fx = f2c + f3c * S2 + f4c * S3             # f . xi0
    c1 = sum(lin1[i] * XI0[i] for i in range(4))
    c2 = sum(lin2[i] * XI0[i] for i in range(4))
    cpp = c2 - fx * c1 / mut
    logw = -c1 / mut
    wstar = exp(logw)
    lam = Ec * r3c                             # lambda = L2'.e3


def F1(y):
    t3, t4 = y[2] - S2 * y[1], y[3] - S3 * y[1]
    return (y[0] * (mu0 * y[1] + a3 * y[2] + a4 * y[3]) + b1 * y[0] ** 2
            + qA * t3 ** 2 + qB * t4 ** 2 + qC * t3 * t4)


def F2(y):
    return ((r2c * y[1] + r3c * y[2] + r4c * y[3]) * (e2c * y[1] + e3c * y[2] + e4c * y[3])
            + y[0] * (f2c * y[1] + f3c * y[2] + f4c * y[3]) + f11 * y[0] ** 2)


def Phi1(y):
    return F1(y) + sum(lin1[i] * y[i] for i in range(4)) + k10


def Phi2(y):
    return F2(y) + sum(lin2[i] * y[i] for i in range(4)) + k20


def gofeta(eta):
    return -cc + exp(eta)


def hD(eta):
    g = gofeta(eta)
    return Ec * (r2c * log(g) + r3c * log(1 + aa * g) + 3 * r4c * eta)


def y_of(Lv, eta, p):
    u, g = exp(Lv), gofeta(eta)
    return [logw + log(1 + kappa * u), I2PI * p[1] + log(g),
            I2PI * p[2] + Lv + log(1 + aa * g + bb * u), I2PI * p[3] + 3 * eta + log(1 + ee * u)]


def s_of(Lv, eta):
    u, g = exp(Lv), gofeta(eta)
    return [wstar * (1 + kappa * u), g, u * (1 + aa * g + bb * u), (cc + g) ** 3 * (1 + ee * u)]


def FX(Lv, eta, p):
    y = y_of(Lv, eta, p)
    return [Phi1(y) - x1, Phi2(y) - x2]


def predict(K, delta, eta):
    """Row 1 for L given (delta, g), as in ls2_check.py."""
    g = gofeta(eta)
    Z = [logw, log(g), I2PI * delta[0] + log(1 + aa * g), I2PI * delta[1] + 3 * eta]
    Lv = mpf(0)
    for _ in range(40):
        Z[2] = I2PI * delta[0] + Lv + log(1 + aa * g)
        Lv = log(-(Phi1(Z) - x1) / (I2PI * K * mut * kappa))
    return Lv


def start_sheet(K0):
    """A lattice sheet p0 near K0 xi0 whose offset solves row 2 at g = G0, up to 0.01."""
    eta0 = log(G0 + cc)
    delta = [mpf(0), mpf(0)]
    for _ in range(30):
        Lv = predict(K0, delta, eta0)
        rhs = -(lam * Lv + hD(eta0) + cpp) / (I2PI * Ec)     # r3 d3 + r4 d4 = rhs, d real
        det = re(r3c) * im(r4c) - im(r3c) * re(r4c)
        d3 = (re(rhs) * im(r4c) - im(rhs) * re(r4c)) / det
        d4 = (re(r3c) * im(rhs) - im(r3c) * re(rhs)) / det
        delta = [d3, d4]
    s2f, s3f = math.sqrt(2), math.sqrt(3)
    d3f, d4f = float(delta[0]), float(delta[1])
    for p2 in range(int(K0), int(K0) + 4000000):
        t3, t4 = p2 * s2f + d3f, p2 * s3f + d4f
        if abs(t3 - round(t3)) < 0.01 and abs(t4 - round(t4)) < 0.01:
            return (0, p2, round(t3), round(t4)), eta0
    raise RuntimeError("no sheet found")


def offset(p):
    return [p[2] - S2 * p[1], p[3] - S3 * p[1]]


def run_segment(K0, tol):
    p0, eta = start_sheet(K0)
    K = mpf(p0[1])
    Lv = predict(K, offset(p0), eta)
    sol = findroot(lambda a, b: FX(a, b, p0), (Lv, eta), tol=tol, maxsteps=100)
    Lv, eta = sol[0], sol[1]
    out = []
    for j in range(NSEG):
        p = tuple(p0[i] + j * OMEGA[i] for i in range(4))
        sol = findroot(lambda a, b: FX(a, b, p), (Lv, eta), tol=tol, maxsteps=100)
        Lv, eta = sol[0], sol[1]
        out.append((p, Lv, eta))
    return out


# ---------------------------------------------------------------- (1), (2)
set_dps(60)
K0 = 12 * 10 ** 5
seg = run_segment(K0, mpf(10) ** (-45))
print("=" * 100)
print("xi0 = (0, 1, sqrt2, sqrt3); case (beta): lambda = L2'.e3 = %s; omega = %s" % (nstr(lam, 5),
                                                                                    str(OMEGA)))
print("  %3s %11s %22s %11s %22s %9s %9s" % ("j", "K = p2", "offset (d3, d4)", "log|u|/lgK",
                                            "g on D", "resid/K", "e^y on W"))
worst = mpf(0)
for j, (p, Lv, eta) in enumerate(seg):
    K = mpf(p[1])
    y = y_of(Lv, eta, p)
    s = s_of(Lv, eta)
    res = max(fabs(v) for v in FX(Lv, eta, p)) / K
    wres = max(fabs(exp(y[i] - I2PI * p[i]) - s[i]) / fabs(s[i]) for i in range(4))
    worst = max(worst, res, wres)
    if j % 6 == 0 or j == NSEG - 1:
        d = offset(p)
        print("  %3d %11d %22s %11s %22s %9s %9s" % (
            j, p[1], "(%s, %s)" % (nstr(d[0], 6), nstr(d[1], 6)), nstr(re(Lv) / log(K), 6),
            nstr(gofeta(eta), 6), nstr(res, 2), nstr(wres, 2)))
h0, h1 = hD(seg[0][2]), hD(seg[-1][2])
print("  along the segment K grows by a factor %s, the offset moves by %s, and h_D(g) moves by %s"
      % (nstr(mpf(seg[-1][0][1]) / seg[0][0][1], 4),
         nstr(max(fabs(a - b) for a, b in zip(offset(seg[-1][0]), offset(seg[0][0]))), 3),
         nstr(fabs(h1 - h0), 4)))
print("  (lambda/k) log(K_end/K_start) = %s: the arc is driven by the growth of K, as in a window"
      % nstr(fabs(lam) * log(mpf(seg[-1][0][1]) / seg[0][0][1]), 4))
print("worst residual (X-equations / K, and e^y on W) = %s" % nstr(worst, 3))
assert worst < mpf(10) ** (-40)

# ---------------------------------------------------------------- (3) rank test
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
    return sum(1 for v in sv if v > mpf(10) ** (-(mp.dps - 40)))


def random_point():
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
        Lr = log(mpc(rand() * 0.6 + 0.1, rand() * 0.6 - 0.3))
        er = log(cc + mpc(rand() * 2 - 1, rand() * 2 - 1))
        return y + s_of(Lr, er)


set_dps(140)
mons = monomials(2)
print("=" * 100)
print("rank test in degree <= 2: %d monomials in (y1..y4, s1..s4), at %d digits" % (len(mons),
                                                                                  mp.dps))
seg = run_segment(K0, mpf(10) ** (-(mp.dps - 20)))
rows_seg = [evalrow(y_of(Lv, eta, p) + s_of(Lv, eta), mons) for (p, Lv, eta) in seg]
rows_gen = [evalrow(random_point(), mons) for _ in range(len(mons) + 15)]
sv_gen, sv_seg = sing_vals(rows_gen), sing_vals(rows_seg)
rg, rs = numrank(sv_gen), numrank(sv_seg)
print("  random points of X x W: rank %d; around the cut: %s | %s" % (rg, nstr(sv_gen[rg - 1], 3),
                                                                     nstr(sv_gen[rg], 3)))
print("  the %d points of the segment: rank %d; around the cut: %s | %s"
      % (NSEG, rs, nstr(sv_seg[rs - 1], 3), nstr(sv_seg[rs], 3) if rs < len(sv_seg) else "-"))
assert rs == rg, "the segment points satisfy an extra relation"
print("=" * 100)
print("One segment of sheets at an irrational xi0 has the full rank of X x W in degree <= 2: no")
print("quadric vanishes on its points unless it vanishes on X x W.")
