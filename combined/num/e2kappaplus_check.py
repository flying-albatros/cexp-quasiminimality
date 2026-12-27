"""Numerical check for Lemma E2kappa+ (PRODUCTS_SURFACE.md section 2b): a singular real branch
whose first normal Puiseux coefficient is real at an exponent divisible by m (the degenerate case
of Lemma E2kappa) is decided by the first exponent j* where Im(rho^j c_j) != 0 for some 2m-th
root of unity rho.  For m >= 2, j* is always finite.

Setting (n = 4).  The real rational quintic curve [1 : t^2 : t^4 + t^5 : 2t^4 - t^5] in adapted
coordinates c, with a rhamphoid cusp at [e1]: m = 2, tangent line e2, normal coefficients
c4 = (1, 2) (real, 2 | 4: Lemma E2kappa is degenerate) and c5 = (1, -1), so j* = 5 and
d_rho = Im(rho^5) c5 = +-c5 for rho = +-i.  Two real cubics F1, F2 through the curve (exact
linear algebra), moved to general position by y = A c.  C' = the cone over the curve is a real
component of C = {F1 = F2 = 0}; W = C1 x C2 (two lines).
Checks:
  1. The cubics vanish on the curve; C is reduced along it; the branch data.
  2. At every cone with span sigma cap T_R = 0: contacts zeta = 2 pi i (1 + i mu) A(1, u, n(t)),
     u = t^2 = s + i y, s < 0, solved for (mu, y); Re omega / |s|^(5/2) -> -2 pi coords(d_rho).
  3. The cones with +-d_rho in relint pi_T(sigma) get contacts with Re omega in the open negative
     orthant, the others none; at least one does.
  4. The contacts are simple roots of F(V omega + 2 pi i theta) = 0; exponential points of X x W,
     X = {F + lin + const = 0}, at one good cone, K = 2^10 10^j.
"""
import random
from fractions import Fraction
import sympy as sp
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, sqrt,
                    lu_solve)

mp.dps = 50
I2PI = 2j * pi
rnd = random.Random(23)

# ---- 1. cubics through the curve (exact)
s_, t_ = sp.symbols('s t')
gam = [s_ ** 5, s_ ** 3 * t_ ** 2, s_ * t_ ** 4 + t_ ** 5, 2 * s_ * t_ ** 4 - t_ ** 5]
cs = sp.symbols('x1:5')
monos = sorted(sp.itermonomials(cs, 3, 3), key=sp.default_sort_key)
assert len(monos) == 20
rows = []
for mono in monos:
    val = sp.expand(mono.subs(dict(zip(cs, gam)), simultaneous=True))
    rows.append(sp.Poly(val, s_, t_))
deg_terms = [(15 - j, j) for j in range(16)]
Mlin = sp.Matrix([[rows[k].coeff_monomial(s_ ** a * t_ ** b) for k in range(20)]
                  for (a, b) in deg_terms])
ns = Mlin.nullspace()
print("=" * 100)
print("1. Cubics through the quintic [1 : t^2 : t^4 + t^5 : 2t^4 - t^5]: a %d-dimensional space"
      % len(ns))
assert len(ns) >= 2
coef = [[Fraction(rnd.randint(-5, 5)) for _ in range(len(ns))] for _ in range(2)]
Fc_sym = []
for i in range(2):
    v = sum((sp.Rational(coef[i][j].numerator, coef[i][j].denominator) * ns[j]
             for j in range(len(ns))), sp.zeros(20, 1))
    Fc_sym.append(sum(v[k] * monos[k] for k in range(20)))
for i in range(2):
    assert sp.expand(Fc_sym[i].subs(dict(zip(cs, gam)), simultaneous=True)) == 0
Afl = [[Fraction(rnd.randint(-9, 9), 7) + (i == j) for j in range(4)] for i in range(4)]  # y = A c
A = matrix([[mpf(x.numerator) / x.denominator for x in row] for row in Afl])
Ainv = A ** -1
Fc_l = [sp.lambdify(cs, Fc_sym[i], 'mpmath') for i in range(2)]
dFc_l = [[sp.lambdify(cs, sp.diff(Fc_sym[i], c), 'mpmath') for c in cs] for i in range(2)]


def F(y):
    c = Ainv * matrix(y)
    return [Fc_l[i](*[c[k] for k in range(4)]) for i in range(2)]


def dF(y):
    c = Ainv * matrix(y)
    G = matrix([[dFc_l[i][k](*[c[r] for r in range(4)]) for k in range(4)] for i in range(2)])
    return G * Ainv


def curve(t):     # adapted coordinates, affine chart c1 = 1
    return [mpc(1), t ** 2, t ** 4 + t ** 5, 2 * t ** 4 - t ** 5]


def toy(c):
    return [sum(A[r, k] * c[k] for k in range(4)) for r in range(4)]


tt = mpc('0.3', '0.2')
yt = toy(curve(tt))
D = dF(yt)
detm = max(fabs(D[0, a] * D[1, b] - D[0, b] * D[1, a]) for a in range(4) for b in range(4))
print("  F vanishes on the curve exactly; at a generic point of it the 2x2 minors of dF reach %s"
      " (C reduced along C')" % nstr(detm, 3))
assert detm > 1e-6
xi0 = [A[r, 0] for r in range(4)]
tau = [A[r, 1] for r in range(4)]
N1 = [A[r, 2] for r in range(4)]
N2 = [A[r, 3] for r in range(4)]
c4 = (1, 2)
c5 = (1, -1)
print("  branch at [xi0] = [A e1]: m = 2, tangent tau = A e2; normal coefficients c4 = %s (real,"
      " 2 | 4: Lemma E2kappa degenerate), c5 = %s: j* = 5, d_rho = Im(rho^5) c5 = +-c5" % (c4, c5))

# ---- 2.-3. contacts at the cones
RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}
dvec = [c5[0] * N1[r] + c5[1] * N2[r] for r in range(4)]     # A(0, 0, c5)
good = []
print("=" * 100)
print("2.-3. Contacts on the side s = t^2 < 0 (t = +-i|s|^(1/2) to leading order)")
print("  cone            coords(c5)            rho, |ratio-1| at |s| = 2^-8, -12, -16, -20, orthant contacts")
for n0, va in RAYS1.items():
    for n1, vb in RAYS2.items():
        V = [[mpf(x) for x in va], [mpf(x) for x in vb]]
        Mx = matrix([[V[0][r], V[1][r], xi0[r], tau[r]] for r in range(4)])
        cc = lu_solve(Mx, matrix(dvec))
        coords = [cc[0], cc[1]]
        # annihilator of span sigma
        import numpy as np
        ann = np.linalg.svd(np.array([[float(x) for x in V[0]], [float(x) for x in V[1]]]))[2][2:]
        ANN = [[mpf(x) for x in row] for row in ann]
        out = []
        found = False
        for rho in (1j, -1j):
            rat = []
            sg = []
            for e in (8, 12, 16, 20):
                s = -mpf(2) ** -e

                def eqs(mu, y):
                    t = rho * sqrt(-s) * sqrt(1 + 1j * y / s)
                    z = toy(curve(t))
                    zeta = [I2PI * (1 + 1j * mu) * z[r] for r in range(4)]
                    rz = [re(zeta[r]) for r in range(4)]
                    return [sum(ANN[q][r] * rz[r] for r in range(4)) for q in range(2)]
                sol = findroot(eqs, [mpf(0), mpf(0)], tol=mpf(10) ** -45)
                mu, y = sol[0], sol[1]
                t = rho * sqrt(-s) * sqrt(1 + 1j * y / s)
                z = toy(curve(t))
                zeta = [I2PI * (1 + 1j * mu) * z[r] for r in range(4)]
                rz = [re(zeta[r]) for r in range(4)]
                om = lu_solve(matrix([[V[0][r], V[1][r]] for r in range(2)]), matrix(rz[:2])) \
                    if False else None
                # coordinates of Re zeta in v1, v2 (Re zeta in span sigma)
                Bm = matrix([[V[0][r], V[1][r]] for r in range(4)])
                om = lu_solve(Bm.T * Bm, Bm.T * matrix(rz))
                d_rho = im(rho ** 5)
                pred = [-2 * pi * (-s) ** (mpf(5) / 2) * d_rho * coords[q] for q in range(2)]
                rat.append(max(fabs(om[q] / pred[q] - 1) for q in range(2)))
                sg.append(om[0] < 0 and om[1] < 0)
                if e == 8 and sg[-1] and not found:
                    found = True
                    good.append((n0, n1, V, rho, s, mu, y))
            out.append("%+d %8s %8s %8s %8s %s" % (int(im(rho)), nstr(rat[0], 2), nstr(rat[1], 2),
                                                     nstr(rat[2], 2), nstr(rat[3], 2),
                                                     "yes" if all(sg[1:]) else "no"))
            ok_conv = rat[3] < rat[2] < rat[1] and rat[3] < 2e-3
        expect = (coords[0] > 0 and coords[1] > 0) or (coords[0] < 0 and coords[1] < 0)
        print("  cone(%-6s,%-6s) (%9s, %9s)   rho=i: %s | rho=-i: %s" % (
            n0, n1, nstr(coords[0], 4), nstr(coords[1], 4), out[0], out[1]))
        assert found == expect and ok_conv
print("  good cones: %d" % len(good))
assert len(good) >= 1

# ---- 4. simple roots and exponential points
print("=" * 100)
n0, n1, V, rho, s, mu, y = good[0]
s = -mpf('0.06')
ANN = None
import numpy as np
ann = np.linalg.svd(np.array([[float(x) for x in V[0]], [float(x) for x in V[1]]]))[2][2:]
ANN = [[mpf(x) for x in row] for row in ann]


def eqs(mu, y):
    t = rho * sqrt(-s) * sqrt(1 + 1j * y / s)
    z = toy(curve(t))
    zeta = [I2PI * (1 + 1j * mu) * z[r] for r in range(4)]
    rz = [re(zeta[r]) for r in range(4)]
    return [sum(ANN[q][r] * rz[r] for r in range(4)) for q in range(2)]


sol = findroot(eqs, [mpf(0), mpf(0)], tol=mpf(10) ** -45)
mu, y = sol[0], sol[1]
t = rho * sqrt(-s) * sqrt(1 + 1j * y / s)
z = toy(curve(t))
zeta = [I2PI * (1 + 1j * mu) * z[r] for r in range(4)]
Bm = matrix([[V[0][r], V[1][r]] for r in range(4)])
omr = lu_solve(Bm.T * Bm, Bm.T * matrix([re(x) for x in zeta]))
th = [im(x) / (2 * pi) for x in zeta]
DEN = 2 ** 10
thf = [Fraction(round(float(x) * DEN), DEN) for x in th]
thr = [mpf(x.numerator) / x.denominator for x in thf]
om0 = findroot(lambda a, b: F([a * V[0][r] + b * V[1][r] + I2PI * thr[r] for r in range(4)]),
               [mpc(omr[0]), mpc(omr[1])], tol=mpf(10) ** -40)
om0 = [om0[0], om0[1]]
J = dF([om0[0] * V[0][r] + om0[1] * V[1][r] + I2PI * thr[r] for r in range(4)]) * \
    matrix([[V[0][r], V[1][r]] for r in range(4)])
dJ = J[0, 0] * J[1, 1] - J[0, 1] * J[1, 0]
print("4. At cone(%s, %s), s = -0.06, theta rounded to 2^-10: omega0 = (%s, %s), |det J| = %s" % (
    n0, n1, nstr(om0[0], 6), nstr(om0[1], 6), nstr(fabs(dJ), 3)))
assert re(om0[0]) < 0 and re(om0[1]) < 0 and fabs(dJ) > 1e-8
A1, B1 = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2, B2 = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def lg(zz, z0):
    return log(z0) + log(zz / z0)


def onW(sv):
    d1 = fabs(sv[1] - (A1 + B1 * sv[0])) / (fabs(sv[1]) + fabs(A1) + fabs(B1 * sv[0]))
    d2 = fabs(sv[3] - (A2 + B2 * sv[2])) / (fabs(sv[3]) + fabs(A2) + fabs(B2 * sv[2]))
    return max(d1, d2)


def Phi(yv):
    f = F(yv)
    return [f[i] + sum(LIN[i][r] * yv[r] for r in range(4)) + CON[i] for i in range(2)]


print("    %12s %11s %9s %9s" % ("K", "|w/K-om0|", "res/K^3", "W defect"))
for K in [DEN * 10 ** j for j in range(3, 8)]:
    kk = [int(Fraction(K) * x) for x in thf]

    def y_of(a, b2):
        t1, t2 = exp(a), exp(b2)
        h = {"e1": [mpc(0), lg(A1 + B1 * t1, A1)], "e2": [lg((t1 - A1) / B1, -A1 / B1), mpc(0)],
             "-e1-e2": [mpc(0), lg(B1 + A1 * t1, B1)]}[n0]
        g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
             "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[n1]
        hh = h + g
        return [a * V[0][i] + b2 * V[1][i] + hh[i] + I2PI * kk[i] for i in range(4)]
    sol = findroot(lambda a, b2: Phi(y_of(a, b2)), [K * om0[0], K * om0[1]], tol=mpf(10) ** -30,
                   maxsteps=200)
    x = [sol[0], sol[1]]
    yy = y_of(*x)
    res = max(fabs(c) for c in Phi(yy)) / K ** 3
    dev = max(fabs(x[0] / K - om0[0]), fabs(x[1] / K - om0[1]))
    print("    %12d %11s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(onW([exp(c) for c in yy]),
                                                                           2)))
    assert res < mpf(10) ** -30 and re(x[0]) < 0 and re(x[1]) < 0
print("=" * 100)
print("The real rhamphoid cusp, degenerate for Lemma E2kappa (first normal coefficient at t^4,")
print("real), gets E_m contacts from its first odd exponent j* = 5, on the side where the real")
print("curve has no points, with Re omega ~ |s|^(5/2); exponential points follow.")
