"""Numerical check for Proposition Z_CYL' (PRODUCTS_SURFACE.md section 1): density for a
cylindrical surface W = W' x C^x along a ramified branch, where the T_R-phase rotates like
the square root of the ray parameter.

Setting (n = 3).
  X  = {Phi1 = y1 (y1 + y2) + a y2 + b = 0,  Phi2 = y3^2 - i (y2 + c3) = 0},
  W' = {s2 = 1 + s1} (a free curve), W = W' x C^x, invariant under T_R with R = Q e3.
  X -> X' = {Phi1 = 0} is 2 : 1, and over the direction of the ray the cone C_X has the double
  point y3^2 = 0: the branch is ramified, and (U) of Proposition Z_CYL fails.
The ray of type (c1) of Proposition GR, as in zcyl_check.py: y1 = log s1, y2 = log(1 + s1) +
2 pi i m, with s1 solving Phi1 = 0. On it y3 = i sqrt(2 pi m) + O(m^(-1/2)): gamma0 = 0, and the
intermediate term P(m) = i sqrt(2 pi m) is purely imaginary. So s3 = e^{y3} has |s3| -> 1 and a
phase sqrt(2 pi m) that rotates without bound, slower than any linear phase.
Checked:
 (1) the exponential points along the ray: y3 - i sqrt(2 pi m) -> 0 like m^(-1/2), |s3| -> 1,
     and arg s3 grows like sqrt(2 pi m). Windows of length sqrt(m) hold a bounded change of the
     phase and about sqrt(m) integers, which is what Lemma UF needs;
 (2) a rank test at 120 digits: the 28 monomials of degree <= 2 in (y1, y2, y3, s1, s2, s3) at
     60 points of this one ray have the rank of random points of X x W.
"""
from itertools import combinations_with_replacement
from mpmath import mp, mpf, mpc, log, exp, pi, findroot, fabs, nstr, matrix, svd_c, rand, sqrt, im

mp.dps = 120
I2PI = 2j * pi
A, B = mpc('0.7', '0.2'), mpc('-0.3', '0.5')
C3 = mpc('0.4', '-0.3')


def phi1(y1, y2):
    return y1 * (y1 + y2) + A * y2 + B


def ray_point(m):
    def F(L1):
        y2 = log(1 + exp(L1)) + I2PI * m
        return phi1(L1, y2) / y2
    y1 = findroot(F, -A, tol=mpf(10) ** (-(mp.dps - 15)), maxsteps=200)
    y2 = log(1 + exp(y1)) + I2PI * m
    w = 1j * (y2 + C3)
    y3 = sqrt(w)
    if im(y3) < 0:                       # the branch y3 ~ + i sqrt(2 pi m)
        y3 = -y3
    s1, s2, s3 = exp(y1), exp(y2), exp(y3)
    res = max(fabs(phi1(y1, y2)), fabs(y3 ** 2 - 1j * (y2 + C3)), fabs(s2 - 1 - s1))
    return [y1, y2, y3, s1, s2, s3], res


def random_point():
    while True:
        y2 = mpc(rand() * 6 - 3, rand() * 6 - 3)
        disc = y2 ** 2 - 4 * (A * y2 + B)
        y1 = (-y2 + sqrt(disc)) / 2
        y3 = sqrt(1j * (y2 + C3))
        s1 = mpc(rand() * 2 - 1, rand() * 2 - 1)
        if fabs(1 + s1) < mpf('0.1'):
            continue
        s3 = mpc(rand() * 2 - 1, rand() * 2 - 1)
        return [y1, y2, y3, s1, 1 + s1, s3]


def monomials(D, nv=6):
    out = [()]
    for k in range(1, D + 1):
        out += list(combinations_with_replacement(range(nv), k))
    return out


def evalrow(v, mons):
    row = []
    for mm in mons:
        val = mpc(1)
        for i in mm:
            val *= v[i]
        row.append(val)
    nrm = sqrt(sum(fabs(c) ** 2 for c in row))
    return [c / nrm for c in row]


def sing_vals(rows):
    return sorted([fabs(v) for v in svd_c(matrix(rows), compute_uv=False)], reverse=True)


def numrank(sv):
    return sum(1 for v in sv if v > mpf(10) ** (-(mp.dps - 40)))


print("=" * 96)
print("ray y2 = log(1 + s1) + 2 pi i m; branch y3^2 = i (y2 + c3), ramified over the ray")
print("  %8s %22s %14s %14s %14s %10s" % ("m", "y3 - i sqrt(2 pi m)", "sqrt(m) * that", "|s3|",
                                         "arg s3 / sqrt(2 pi m)", "resid"))
worst = mpf(0)
for m in (10, 100, 1000, 10 ** 4, 10 ** 6, 10 ** 8):
    v, res = ray_point(m)
    worst = max(worst, res)
    dev = v[2] - 1j * sqrt(2 * pi * m)
    print("  %8d %22s %14s %14s %14s %10s" % (m, nstr(dev, 6), nstr(fabs(dev) * sqrt(m), 6),
                                             nstr(fabs(v[5]), 8), nstr(im(v[2]) / sqrt(2 * pi * m), 8),
                                             nstr(res, 3)))
print("  y3 = i sqrt(2 pi m) + O(m^-1/2): |s3| -> 1 and arg s3 = Im y3 grows like sqrt(2 pi m).")
print("  Over a window [m0, m0 + sqrt(m0)] the phase moves by about sqrt(pi/2) = %s, and the window"
      % nstr(sqrt(pi / 2), 5))
print("  holds about sqrt(m0) integers.")
assert worst < mpf(10) ** (-100)

mons = monomials(2)
print("=" * 96)
print("rank test in degree <= 2: %d monomials in (y1, y2, y3, s1, s2, s3), at %d digits"
      % (len(mons), mp.dps))
rows_gen = [evalrow(random_point(), mons) for _ in range(len(mons) + 12)]
ms = list(range(10, 10 + 2 * 60, 2))
rows_ray = []
for m in ms:
    v, res = ray_point(m)
    rows_ray.append(evalrow(v, mons))
sv_gen, sv_ray = sing_vals(rows_gen), sing_vals(rows_ray)
rg, rr = numrank(sv_gen), numrank(sv_ray)
print("  random points of X x W: rank %d; around the cut: %s | %s" % (rg, nstr(sv_gen[rg - 1], 3),
                                                                     nstr(sv_gen[rg], 3)))
print("  %d ray points (m = %d..%d, even): rank %d; around the cut: %s | %s"
      % (len(ms), ms[0], ms[-1], rr, nstr(sv_ray[rr - 1], 3),
         nstr(sv_ray[rr], 3) if rr < len(sv_ray) else "-"))
assert rr == rg, "the ray points satisfy an extra relation"
print("=" * 96)
print("One ray along a ramified branch has the full degree-2 rank of X x W.")
