"""Numerical check of Theorem Z_BC2 (PRODUCTS_SURFACE.md section 4d): Zariski density of the BC_2
points of the rigid s = 2 example of num/s2_check.py (kind P: a point coincidence at a generic
point of a boundary curve), through a lattice plane of sheets.

Setting (as in num/s2_check.py):
    Phi_i = (y1 + c01) A_i(y) + (y2 + c02) B_i(y) + al_i y1 + be_i y2 + k_i,   X = {Phi = x},
    W:  s = (w1 (1 + a t1 + b t2), w2 (1 + c t1 + d t2), t1 (1 + e t2), g0 + t2).
The sheets are all p = (0, 0, p3, p4) with (p3, p4) near the ray K (1, 2): a lattice PLANE.
Exponential points: y = 2 pi i p + log s(t1, t2), solved for (log t1, t2) from the prediction.

Rank test.  Evaluate all monomials of degree <= D in the 8 coordinates (y, s) at
  (ref)   random points of X x W            -> rank r_ref = dim of the degree-<=D part of the
                                               coordinate ring of X x W;
  (plane) exponential points over a 2-dimensional set of sheets (p3, p4 - 2 p3 = delta);
  (ray)   exponential points over the single ray delta = 0.
Zariski density predicts rank(plane) = r_ref: no polynomial of degree <= D vanishes on the
exponential points unless it vanishes on X x W.  The ray is printed for comparison.
"""
from itertools import combinations_with_replacement
import random
from mpmath import mp, mpf, mpc, log, exp, pi, findroot, fabs, nstr, matrix, lu_solve, svd_c, sqrt

mp.dps = 110
I2PI = 2j * pi

A = [[mpc('0.7', '0.2'), mpc('-0.3', '0.5'), mpc('0.4', '-0.1'), mpc('0.9', '0.3')],
     [mpc('-0.2', '0.6'), mpc('0.5', '0.1'), mpc('-0.6', '0.4'), mpc('0.3', '-0.7')]]
B = [[mpc('0.35', '-0.45'), mpc('0.8', '0.25'), mpc('0.15', '0.6'), mpc('-0.4', '0.2')],
     [mpc('0.6', '0.3'), mpc('-0.25', '0.55'), mpc('0.7', '-0.35'), mpc('0.2', '0.45')]]
AL = [mpc('0.3', '-0.2'), mpc('-0.5', '0.4')]
BE = [mpc('0.45', '0.15'), mpc('0.2', '-0.6')]
KK = [mpc('0.25', '0.35'), mpc('-0.4', '0.1')]
XV = [mpc('0.6', '-0.3'), mpc('0.15', '0.5')]
C0 = [mpc('0.4', '0.3'), mpc('-0.2', '0.5')]
W1, W2 = exp(-C0[0]), exp(-C0[1])
a, b, c, d = mpc('0.7', '-0.4'), mpc('0.3', '0.9'), mpc('-0.5', '0.6'), mpc('0.8', '0.2')
e, g0 = mpc('0.45', '-0.35'), mpc('1.3', '0.5')
XI0 = [0, 0, 1, 2]


def lin(cf, y):
    return sum(ci * yi for ci, yi in zip(cf, y))


def Phi(y):
    return [(y[0] + C0[0]) * lin(A[i], y) + (y[1] + C0[1]) * lin(B[i], y)
            + AL[i] * y[0] + BE[i] * y[1] + KK[i] - XV[i] for i in range(2)]


M = matrix([[lin(A[0], XI0), lin(B[0], XI0)], [lin(A[1], XI0), lin(B[1], XI0)]])
n_vec = matrix([KK[i] - XV[i] - AL[i] * C0[0] - BE[i] * C0[1] for i in range(2)])
nu = -lu_solve(M, n_vec)


def s_of(t1, t2):
    return [W1 * (1 + a * t1 + b * t2), W2 * (1 + c * t1 + d * t2), t1 * (1 + e * t2), g0 + t2]


def y_of(p, L1, t2):
    t1 = exp(L1)
    logs = [-C0[0] + log(1 + a * t1 + b * t2), -C0[1] + log(1 + c * t1 + d * t2),
            L1 + log(1 + e * t2), log(g0 + t2)]
    return [I2PI * pj + lj for pj, lj in zip(p, logs)], t1, t2


def exp_point(p3, p4):
    K = mpf(p3)
    f = [nu[0] / (I2PI * K), nu[1] / (I2PI * K)]
    det = a * d - b * c
    t1p, t2p = (d * f[0] - b * f[1]) / det, (-c * f[0] + a * f[1]) / det
    p = [0, 0, p3, p4]
    sol = findroot(lambda L1, X2: Phi(y_of(p, L1, X2)[0]), [log(t1p), t2p], tol=mpf(10) ** (-95),
                   maxsteps=200)
    y, t1, t2 = y_of(p, sol[0], sol[1])
    assert max(fabs(v) for v in Phi(y)) < mpf(10) ** (-90)
    return y + s_of(t1, t2)


def random_point():
    """A random point of X x W: random (y3, y4), solve Phi = x for (y1, y2); random (t1, t2)."""
    while True:
        y3, y4 = [mpc(random.uniform(-2, 2), random.uniform(-2, 2)) for _ in range(2)]
        try:
            sol = findroot(lambda u, v: Phi([u, v, y3, y4]),
                           [mpc(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(2)],
                           tol=mpf(10) ** (-95), maxsteps=100)
        except Exception:
            continue
        y = [sol[0], sol[1], y3, y4]
        if max(fabs(v) for v in Phi(y)) < mpf(10) ** (-90):
            break
    t1, t2 = [mpc(random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6)) for _ in range(2)]
    return y + s_of(t1, t2)


def monomials(D):
    mons = [()]
    for deg in range(1, D + 1):
        mons += list(combinations_with_replacement(range(8), deg))
    return mons


def eval_matrix(points, mons, yscale):
    rows = []
    for P in points:
        v = [P[j] / yscale if j < 4 else P[j] for j in range(8)]
        row = []
        for m in mons:
            val = mpc(1)
            for j in m:
                val *= v[j]
            row.append(val)
        nrm = sqrt(sum(abs(x) ** 2 for x in row))
        rows.append([x / nrm for x in row])
    A_ = matrix(rows)
    # column normalisation
    for j in range(A_.cols):
        nrm = sqrt(sum(abs(A_[i, j]) ** 2 for i in range(A_.rows)))
        for i in range(A_.rows):
            A_[i, j] /= nrm
    return A_


def numrank(A_, label):
    S = svd_c(A_, compute_uv=False)
    sv = sorted([fabs(x) for x in S], reverse=True)
    # rank: largest gap in log10 of the singular values
    best, r = 0, len(sv)
    for i in range(len(sv) - 1):
        if sv[i + 1] == 0:
            gap = mpf(100)
        else:
            gap = log(sv[i] / sv[i + 1], 10)
        if gap > best:
            best, r = gap, i + 1
    print("  %-34s rank %3d of %3d   sv[r-1] = %s   sv[r] = %s   gap 10^%s" % (
        label, r, len(sv), nstr(sv[r - 1], 3), nstr(sv[r], 3) if r < len(sv) else "-",
        nstr(best, 3)))
    return r


def main():
    random.seed(7)
    noise = mpf(10) ** (-80)
    for D, width, K0 in ((2, 7, 6), (3, 9, 6)):
        mons = monomials(D)
        npts = len(mons) + 30
        print("=" * 104)
        print("degree <= %d: %d monomials in (y, s); %d points per family; noise floor 1e-80" % (D, len(mons), npts))
        ref = [random_point() for _ in range(npts)]
        r_ref = numrank(eval_matrix(ref, mons, mpf(3)), "(ref) random points of X x W")
        plane = []
        K = K0
        while len(plane) < npts:
            for dl in range(-(width // 2), width // 2 + 1):
                try:
                    plane.append(exp_point(K, 2 * K + dl))
                except Exception:
                    pass
            K += 1
        plane = plane[:npts]
        Kmax = K
        A_pl = eval_matrix(plane, mons, 2 * pi * 2 * Kmax)
        r_plane = numrank(A_pl, "(plane) sheets (p3, 2 p3 + delta)")
        ray = []
        K = K0
        while len(ray) < npts:
            try:
                ray.append(exp_point(K, 2 * K))
            except Exception:
                pass
            K += 1
        A_ray = eval_matrix(ray, mons, 2 * pi * 2 * K)
        S = sorted([fabs(x) for x in svd_c(A_pl, compute_uv=False)], reverse=True)
        Sr = sorted([fabs(x) for x in svd_c(A_ray, compute_uv=False)], reverse=True)
        print("  plane: sv[%d] = %s (above the noise floor), sv[%d] = %s (at it)" % (
            r_ref - 1, nstr(S[r_ref - 1], 3), r_ref, nstr(S[r_ref], 3)))
        print("  ray:   sv[%d] = %s, sv[%d] = %s" % (
            r_ref - 1, nstr(Sr[r_ref - 1], 3), r_ref, nstr(Sr[r_ref], 3)))
        assert r_plane == r_ref and S[r_ref - 1] > noise * mpf(10) ** 10 and S[r_ref] < noise
        print("  -> rank(plane) = rank(ref) = %d" % r_ref)
    print("=" * 104)
    print("No polynomial of degree <= 3 vanishes on the exponential points of the plane family unless it")
    print("vanishes on X x W, as Theorem Z_BC2 predicts (Lemma PL: a plane of sheets plus Ax's theorem).")


if __name__ == "__main__":
    main()
