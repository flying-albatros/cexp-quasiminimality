"""Numerical check for Lemma E2tau+ (PRODUCTS_SURFACE.md section 2a): at an isolated real point xi0
where a non-real component C' is tangent to its conjugate, the first order k at which the two
differ decides, through nu_k := Im g_k(p) mod T_R (g the graph of C' over T at xi0):
    Re omega = -2 pi alpha^k (coordinates of nu_k in pi_T(v1), pi_T(v2)) + O(alpha^(k+1)).
For k even this is Lemma E2tau's law (k = 2: nu_2 = -nu_I/2); for k odd both signs of nu_k occur.

Setting (n = 4).  In an adapted real basis (xi0, p, n1, n2) = columns of B, F_i(y) = c^T M_i c with
c = B^{-1} y and M_i complex symmetric: M_i[1,1] = M_i[1,2] = 0 (xi0 in C, p in ker L),
M_i[1,3], M_i[1,4] real (L real: dim R = 2), M_i[2,2] real (the 2-jet is real).
  * k = 3: M_i[2,3], M_i[2,4] non-real;
  * k = 4: M_i[2,3], M_i[2,4] real, the block M_i[3..4, 3..4] non-real.
Checks, for k = 3 and k = 4:
  1. L is real (dim R(xi0) = 2); the graph satisfies Im g(alpha p) / alpha^k -> Im g_k(p) != 0,
     Im g(alpha p) / alpha^(k-1) -> 0 (the jets agree below order k).
  2. At all nine cones of W = C1 x C2: exact roots for theta = xi0 + tau u, tau -> 0, give
     Re omega / (-2 pi alpha^k coords(nu_k)) -> 1.
  3. The cones with contacts in the open negative orthant are those with nu_k (k even), or
     +-nu_k (k odd), in relint pi_T(sigma); at least one exists (degree argument).
  4. Exponential points at one good cone, K = 2^10 10^j.
"""
import random
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, sqrt,
                    lu_solve)

mp.dps = 50
I2PI = 2j * pi
rnd = random.Random(17)

Bcols = [[mpf('1'), mpf('2'), mpf('1'), mpf('1')],          # xi0
         [mpf('2'), mpf('-1'), mpf('0.5'), mpf('-1.5')],    # p
         [mpf('0.3'), mpf('1'), mpf('-2'), mpf('0.4')],     # n1
         [mpf('-1'), mpf('0.2'), mpf('0.7'), mpf('2')]]     # n2
B = matrix([[Bcols[j][i] for j in range(4)] for i in range(4)])
Binv = B ** -1
xi0, pvec = Bcols[0], Bcols[1]


def rc(s=1.0):
    return mpc(rnd.uniform(-s, s), rnd.uniform(-s, s))


def rr(s=1.0):
    return mpf(rnd.uniform(-s, s))


def make_M(k):
    Ms = []
    for i in range(2):
        M = matrix(4, 4)
        M[0, 2] = M[2, 0] = rr() + 1.5 * (i == 0)
        M[0, 3] = M[3, 0] = rr() + 1.5 * (i == 1)
        M[1, 1] = rr()
        if k == 3:
            M[1, 2] = M[2, 1] = rc()
            M[1, 3] = M[3, 1] = rc()
        else:
            M[1, 2] = M[2, 1] = rr()
            M[1, 3] = M[3, 1] = rr()
        for (a, b) in [(2, 2), (2, 3), (3, 3)]:
            M[a, b] = M[b, a] = rc() if k == 4 else rc()
        Ms.append(M)
    return Ms


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}
A1, B1 = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2, B2 = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def lg(z, zz):
    return log(zz) + log(z / zz)


def onW(sv):
    d1 = fabs(sv[1] - (A1 + B1 * sv[0])) / (fabs(sv[1]) + fabs(A1) + fabs(B1 * sv[0]))
    d2 = fabs(sv[3] - (A2 + B2 * sv[2])) / (fabs(sv[3]) + fabs(A2) + fabs(B2 * sv[2]))
    return max(d1, d2)


def run(k):
    print("=" * 100)
    print("k = %d" % k)
    Ms = make_M(k)

    def F(y):
        c = Binv * matrix(y)
        return [(c.T * Ms[i] * c)[0] for i in range(2)]

    # 1. L real, the graph and its jets.  In adapted coordinates L_N g = 2 (M_i[1,3] g3 + M_i[1,4] g4)
    LN = matrix([[2 * Ms[i][0, 2], 2 * Ms[i][0, 3]] for i in range(2)])
    assert all(fabs(im(LN[i, j])) < 1e-40 for i in range(2) for j in range(2))

    def Fc(c):
        C = matrix(c)
        return [(C.T * Ms[i] * C)[0] for i in range(2)]

    def Bc(x, y):
        return [(matrix(x).T * Ms[i] * matrix(y))[0] for i in range(2)]
    e2 = [0, 1, 0, 0]
    g2 = lu_solve(LN, -matrix(Fc(e2)))
    g2v = [0, 0, g2[0], g2[1]]
    g3 = lu_solve(LN, -2 * matrix(Bc(e2, g2v)))
    g3v = [0, 0, g3[0], g3[1]]
    if k == 3:
        gk = [g3[0], g3[1]]
    else:
        rhs = -2 * matrix(Bc(e2, g3v)) - matrix(Fc(g2v))
        g4 = lu_solve(LN, rhs)
        gk = [g4[0], g4[1]]
    nuk_ad = [im(gk[0]), im(gk[1])]            # adapted N-coordinates of Im g_k(p)
    print("  L real: max |Im L_N| = 0 (dim R(xi0) = 2); Im g2(p) = %s, Im g3(p) = %s" % (
        nstr(max(fabs(im(g2[0])), fabs(im(g2[1]))), 2), nstr(max(fabs(im(g3[0])), fabs(im(g3[1]))),
                                                             3)))
    print("  nu_k = Im g_k(p) in adapted N-coordinates: (%s, %s)" % (nstr(nuk_ad[0], 6),
                                                                     nstr(nuk_ad[1], 6)))
    # the graph, numerically: solve F(xi0 + a p + g) = 0 for g in N (adapted coordinates)
    print("    %10s %22s %22s" % ("alpha", "|Im g/alpha^k - nu_k|", "|Im g|/alpha^(k-1)"))
    gs = [mpc(0), mpc(0)]
    nun = sqrt(nuk_ad[0] ** 2 + nuk_ad[1] ** 2)
    for e in [4, 6, 8, 10, 12, 14]:
        al = mpf(2) ** -e
        sol = findroot(lambda u, v: Fc([1, al, u, v]), gs, tol=mpf(10) ** -45)
        gs = [sol[0], sol[1]]
        d = max(fabs(im(gs[j]) / al ** k - nuk_ad[j]) for j in range(2))
        lo = max(fabs(im(gs[j])) for j in range(2)) / al ** (k - 1)
        print("    %10s %22s %22s" % (nstr(al, 4), nstr(d, 4), nstr(lo, 4)))
    assert d < 1e-2 * nun and lo < 1e-2 * nun     # both O(alpha)
    # nu_k in standard coordinates (a representative in span(n1, n2))
    nuk = [B[r, 2] * nuk_ad[0] + B[r, 3] * nuk_ad[1] for r in range(4)]
    # 2.-3. the cones
    u = [rr() for _ in range(4)]
    good = []
    print("  cone            coords(nu_k)            Re omega/(-2 pi alpha^k coords) at tau=+-2^-12  "
          "orthant contacts")
    for n0, va in RAYS1.items():
        for n1, vb in RAYS2.items():
            V = [[mpf(x) for x in va], [mpf(x) for x in vb]]
            Mx = matrix([[V[0][r], V[1][r], xi0[r], pvec[r]] for r in range(4)])
            cc = lu_solve(Mx, matrix(nuk))
            coords = [cc[0], cc[1]]
            ratios, signs = [], []
            for tau in [mpf(2) ** -12, -mpf(2) ** -12, mpf(2) ** -14, -mpf(2) ** -14]:
                th = [xi0[r] + tau * u[r] for r in range(4)]
                om = findroot(lambda a, b: F([a * V[0][r] + b * V[1][r] + I2PI * th[r]
                                              for r in range(4)]), [mpc(0), mpc(0)],
                              tol=mpf(10) ** -45)
                dd = lu_solve(Mx, matrix([th[r] - xi0[r] for r in range(4)]))
                al = dd[3]
                pred = [-2 * pi * al ** k * coords[j] for j in range(2)]
                ratios.append(max(fabs(re(om[j]) / pred[j] - 1) for j in range(2)))
                signs.append(re(om[0]) < 0 and re(om[1]) < 0)
            has = any(signs)
            if k % 2 == 1:
                expect = (coords[0] > 0 and coords[1] > 0) or (coords[0] < 0 and coords[1] < 0)
            else:
                expect = coords[0] > 0 and coords[1] > 0
            assert has == expect and ratios[2] < 1e-2 and ratios[3] < 1e-2
            if has:
                good.append((n0, n1, V, u, signs))
            print("  cone(%-6s,%-6s) (%9s, %9s)   %s   %s" % (
                n0, n1, nstr(coords[0], 4), nstr(coords[1], 4),
                ", ".join(nstr(x, 3) for x in ratios), "yes" if has else "no"))
    print("  good cones: %d" % len(good))
    assert len(good) >= 1
    # 4. exponential points at the first good cone
    n0, n1, V, u, signs = good[0]
    tau = [mpf(2) ** -12, -mpf(2) ** -12, mpf(2) ** -14, -mpf(2) ** -14][signs.index(True)]
    Mx = matrix([[V[0][r], V[1][r], xi0[r], pvec[r]] for r in range(4)])
    alpha_u = lu_solve(Mx, matrix(u))[3]
    tau = (1 if tau > 0 else -1) * mpf('0.08') / fabs(alpha_u)   # |alpha| = 0.08, same sign
    DEN = 2 ** 10
    om_c = [mpc(0), mpc(0)]                  # follow the branch of omega(theta) from theta = xi0
    for j in range(1, 41):
        thj = [xi0[r] + tau * j / 40 * u[r] for r in range(4)]
        om_c = findroot(lambda a, b: F([a * V[0][r] + b * V[1][r] + I2PI * thj[r]
                                        for r in range(4)]), om_c, tol=mpf(10) ** -45)
        om_c = [om_c[0], om_c[1]]
    thf = [Fraction(round(float(xi0[r] + tau * u[r]) * DEN), DEN) for r in range(4)]
    th = [mpf(x.numerator) / x.denominator for x in thf]
    om0 = findroot(lambda a, b: F([a * V[0][r] + b * V[1][r] + I2PI * th[r] for r in range(4)]),
                   om_c, tol=mpf(10) ** -45)
    om0 = [om0[0], om0[1]]
    print("  exponential points at cone(%s, %s): theta rounded to 2^-10, omega0 = (%s, %s)" % (
        n0, n1, nstr(om0[0], 6), nstr(om0[1], 6)))
    assert re(om0[0]) < 0 and re(om0[1]) < 0

    def Phi(y):
        f = F(y)
        return [f[i] + dot(LIN[i], y) + CON[i] for i in range(2)]
    print("    %12s %11s %9s %9s" % ("K", "|w/K-om0|", "res/K^2", "W defect"))
    for K in [DEN * 10 ** j for j in range(3, 8)]:
        kk = [int(Fraction(K) * t) for t in thf]

        def y_of(a, b2):
            t1, t2 = exp(a), exp(b2)
            h = {"e1": [mpc(0), lg(A1 + B1 * t1, A1)], "e2": [lg((t1 - A1) / B1, -A1 / B1), mpc(0)],
                 "-e1-e2": [mpc(0), lg(B1 + A1 * t1, B1)]}[n0]
            g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
                 "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[n1]
            hh = h + g
            return [a * V[0][i] + b2 * V[1][i] + hh[i] + I2PI * kk[i] for i in range(4)]
        sol = findroot(lambda a, b2: Phi(y_of(a, b2)), [K * om0[0], K * om0[1]], tol=mpf(10) ** -40,
                       maxsteps=200)
        x = [sol[0], sol[1]]
        yy = y_of(*x)
        res = max(fabs(c) for c in Phi(yy)) / K ** 2
        dev = max(fabs(x[0] / K - om0[0]), fabs(x[1] / K - om0[1]))
        print("    %12d %11s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(onW([exp(c) for c in yy]),
                                                                               2)))
        assert res < mpf(10) ** -30 and re(x[0]) < 0 and re(x[1]) < 0


run(3)
run(4)
print("=" * 100)
print("The first order at which C' and its conjugate differ decides: Re omega follows")
print("-2 pi alpha^k nu_k, with both signs for k odd, and some cone gets E_m contacts.")
