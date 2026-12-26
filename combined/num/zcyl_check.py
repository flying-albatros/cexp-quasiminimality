"""Numerical check for Proposition Z_CYL (PRODUCTS_SURFACE.md section 1): density for a
cylindrical surface W = W' x C^x (D2 with r = 1), in the rational-slope case.

Setting (n = 3).
  X  = {Phi1 = y1 (y1 + y2) + a y2 + b = 0,  Phi2 = y2 y3 - c0 y2^2 - e y1 y2 - d = 0},
       so X' = pi(X) = {Phi1 = 0} in C^2 and X -> X' is an isomorphism: y3 = c0 y2 + e y1 + d/y2.
  W' = {s2 = 1 + s1} (a free curve), W = W' x C^x, so W is invariant under T_R with R = Q e3.
Exponential points of X x W: y in X with e^{(y1, y2)} in W'. The ray of type (c1) of Proposition
GR: y1 = log s1 (p1 = 0), y2 = log(1 + s1) + 2 pi i m, with s1 solving Phi1 = 0; y1 -> -a.
The lift has y3 = c0 y2 + ... = 2 pi i c0 m + (tame), so gamma0 = 2 pi i c0, and c0 = 1/2 is
rational: e^{y3} only changes sign with the parity of m.

Checked:
 (1) the exponential points along the ray, m = 20, 22, ..., and that s3 = e^{y3} alternates in
     sign with m while |s3| converges (the rational slope);
 (2) a rank test at 120 digits: the 28 monomials of degree <= 2 in (y1, y2, y3, s1, s2, s3) at
     points of this one ray have the same rank as at random points of X x W, for d != 0 (X free);
 (3) control, d = 0 (X in the rational plane y3 = (y1 + y2)/2, not free): every exponential point
     satisfies s3^2 = s1 s2, and the ray rank drops by one.
"""
from mpmath import mp, mpf, mpc, log, exp, pi, findroot, fabs, nstr, matrix, svd_c, rand, sqrt
from itertools import combinations_with_replacement

mp.dps = 120
I2PI = 2j * pi
A, B = mpc('0.7', '0.2'), mpc('-0.3', '0.5')
C0, E = mpf(1) / 2, mpf(1) / 2


def phi1(y1, y2):
    return y1 * (y1 + y2) + A * y2 + B


def ray_point(m, D):
    # unknown L1 = y1 = log s1; y2 = log(1 + e^{L1}) + 2 pi i m
    def F(L1):
        y2 = log(1 + exp(L1)) + I2PI * m
        return phi1(L1, y2) / y2
    L1 = findroot(F, -A, tol=mpf(10) ** (-(mp.dps - 15)), maxsteps=200)
    y1 = L1
    y2 = log(1 + exp(L1)) + I2PI * m
    y3 = C0 * y2 + E * y1 + D / y2
    s1, s2, s3 = exp(y1), exp(y2), exp(y3)
    res = max(fabs(phi1(y1, y2)), fabs(y2 * y3 - C0 * y2 ** 2 - E * y1 * y2 - D),
              fabs(s2 - 1 - s1))
    return [y1, y2, y3, s1, s2, s3], res


def random_point(D):
    while True:
        y2 = mpc(rand() * 6 - 3, rand() * 6 - 3)
        # y1^2 + y2 y1 + (A y2 + B) = 0
        disc = y2 ** 2 - 4 * (A * y2 + B)
        y1 = (-y2 + sqrt(disc)) / 2
        if fabs(y2) < mpf('0.3'):
            continue
        y3 = C0 * y2 + E * y1 + D / y2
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
    floor = mpf(10) ** (-(mp.dps - 40))
    return sum(1 for v in sv if v > floor)


mons = monomials(2)
ms = list(range(20, 20 + 2 * 50, 2)) + list(range(21, 21 + 2 * 10, 2))
print("=" * 92)
print("ray y2 = log(1 + s1) + 2 pi i m; c0 = 1/2 (rational slope), e = 1/2")
print("  %6s %24s %14s %12s" % ("m", "s3", "|s3|", "resid"))
for m in (20, 21, 22, 23, 100, 101):
    v, res = ray_point(m, mpf('0.4'))
    print("  %6d %24s %14s %12s" % (m, nstr(v[5], 8), nstr(fabs(v[5]), 10), nstr(res, 3)))
print("  s3 changes sign with the parity of m, as e^{2 pi i c0 m} = (-1)^m; |s3| converges.")

for label, D in (("free X (d = 0.4)", mpf('0.4')), ("control, X not free (d = 0)", mpf(0))):
    print("=" * 92)
    print(label + ": %d monomials of degree <= 2" % len(mons))
    rows_gen = [evalrow(random_point(D), mons) for _ in range(len(mons) + 12)]
    sv_gen = sing_vals(rows_gen)
    rk_gen = numrank(sv_gen)
    rows_ray, worst = [], mpf(0)
    for m in ms:
        v, res = ray_point(m, D)
        worst = max(worst, res)
        rows_ray.append(evalrow(v, mons))
    sv_ray = sing_vals(rows_ray)
    rk_ray = numrank(sv_ray)
    print("  random points of X x W: rank %d; around the cut: %s | %s"
          % (rk_gen, nstr(sv_gen[rk_gen - 1], 3), nstr(sv_gen[rk_gen], 3)))
    print("  %d ray points (m = 20..118 even, 21..39 odd): rank %d; around the cut: %s | %s"
          % (len(ms), rk_ray, nstr(sv_ray[rk_ray - 1], 3), nstr(sv_ray[rk_ray], 3)))
    print("  worst residual of the ray points: %s" % nstr(worst, 3))
    if D != 0:
        assert rk_ray == rk_gen
    else:
        v, _ = ray_point(40, D)
        print("  control relation s3^2 - s1 s2 at a ray point: %s" % nstr(fabs(v[5] ** 2 - v[3] * v[4]), 3))
        assert rk_ray == rk_gen - 1
print("=" * 92)
print("Free X: one ray already has the full degree-2 rank of X x W. Non-free X: one relation more.")
