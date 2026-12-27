"""Numerical check for Lemma W6 (PRODUCTS_SURFACE.md section 2h): at a contact with a real tangent
plane, Re(C') covers a neighbourhood of Re zeta unless the second fundamental form is real.

Setting (n = 4).  zeta0 = -e1 + i theta0, P0 := span(e1, theta0), and real n, l with
P0 = {n.y = l.y = 0}.  F1 = (n.y)(m.y) + y^T Q1 y, F2 = (l.y)(m'.y) + y^T Q2 y with complex m, m',
Q_i, and Q_i zeta0 = 0.  Then zeta0 in C, T_zeta0 C = P0 (x) C is the complexification of a real
plane (dim R = 2), and the second fundamental form is l(h)^2 c with
c = -(alpha1/(m.zeta0), alpha2/(m'.zeta0)) in the coordinates (n., l.) of R^4/P0.
Checks:
  1. C has no real points (random search), zeta0 is a smooth point, dim R(zeta0) = 2.
  2. c is not a complex multiple of a real vector.  For 200 random unit u and eps = 1e-4, 1e-6,
     Re zeta = Re zeta0 + eps u has exactly two solutions zeta in C near zeta0, at distance
     O(eps^(1/2)), as for the model (a, b) -> (a, -Re(c l(b)^2)), of degree 2.
  3. Q2 chosen so that c is real up to a complex factor: the second order covers only a line.
     The points are still covered, two preimages each, but at the larger distance eps^(1/3):
     the cubic term along the null directions of Re(c l(b)^2) decides.
  4. Control, a fold (dim R = 1): the directions u with n.u < 0 (about half) have no solution
     near zeta0, the others two.  Directions in the tangent hyperplane n^perp are all reached:
     the fold image contains its tangent hyperplane (Lemma F of RI_DIM2.md, Lemma W6(iv)).
  5. W = C1 x C2 (two lines): the three maximal cones at the ray e1 get contacts near zeta0,
     simple roots with Re omega in the open negative orthant; exponential points at one of them.
"""
import random
import numpy as np
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, sqrt, conj,
                    lu_solve, arg)

mp.dps = 30
I2PI = 2j * pi
random.seed(5)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


theta0 = [mpf('0.3'), mpf('0.7'), mpf('-0.4'), mpf('0.9')]
zeta0 = [mpc(-1, theta0[0]), mpc(0, theta0[1]), mpc(0, theta0[2]), mpc(0, theta0[3])]
e1 = [mpf(1), mpf(0), mpf(0), mpf(0)]
# n, l: a basis of (e1, theta0)^perp
nvec = [mpf(0), mpf(1), mpf('0.5'), -(theta0[1] + mpf('0.5') * theta0[2]) / theta0[3]]
lvec = [mpf(0), mpf('-0.2'), mpf(1), -(-mpf('0.2') * theta0[1] + theta0[2]) / theta0[3]]
assert fabs(dot(nvec, theta0)) < 1e-35 and fabs(dot(lvec, theta0)) < 1e-35
mvec = [mpc('0.4', '0.3'), mpc('-0.2', '0.5'), mpc('0.6', '-0.1'), mpc('0.1', '0.2')]
mpvec = [mpc('-0.3', '0.2'), mpc('0.5', '0.1'), mpc('0.2', '0.4'), mpc('-0.6', '0.3')]


def sym_killing(zeta, seed):
    """a random complex symmetric 4x4 matrix Q with Q zeta = 0"""
    rnd = random.Random(seed)
    A = matrix(4, 4)
    for i in range(4):
        for j in range(4):
            A[i, j] = mpc(rnd.uniform(-1, 1), rnd.uniform(-1, 1))
    A = (A + A.T) / 2
    # project: Q = P^T A P with P = I - z w^T, w^T z = 1 (w = conj(z)/|z|^2), so P z = 0
    z = matrix(zeta)
    w = matrix([conj(c) for c in zeta]) / sum(fabs(c) ** 2 for c in zeta)
    Pm = matrix(4, 4)
    for i in range(4):
        for j in range(4):
            Pm[i, j] = (1 if i == j else 0) - z[i] * w[j]
    Q = Pm.T * A * Pm
    assert max(fabs(c) for c in Q * z) < 1e-30
    return Q


Q1 = sym_killing(zeta0, 1)
Q2 = sym_killing(zeta0, 2)


def make(Q1, Q2):
    def F(y):
        Y = matrix(y)
        return [dot(nvec, y) * dot(mvec, y) + (Y.T * Q1 * Y)[0],
                dot(lvec, y) * dot(mpvec, y) + (Y.T * Q2 * Y)[0]]

    def dF(y):
        Y = matrix(y)
        g1 = [nvec[k] * dot(mvec, y) + dot(nvec, y) * mvec[k] + 2 * (Q1 * Y)[k] for k in range(4)]
        g2 = [lvec[k] * dot(mpvec, y) + dot(lvec, y) * mpvec[k] + 2 * (Q2 * Y)[k] for k in range(4)]
        return matrix([g1, g2])
    return F, dF


def cvec(Q1, Q2):
    # l(h): a linear form on T = P0 (x) C vanishing on zeta0; parametrise T by h = a e1 + b theta0
    # h^T Q_i h = alpha_i l(h)^2 with l(h) = (coefficient determinant with zeta0)
    # zeta0 = -1*e1 + i*theta0, so l(a e1 + b theta0) := a*i + b (vanishes at a = -1, b = i).
    def Qform(Q, a, b):
        h = matrix([a * e1[k] + b * theta0[k] for k in range(4)])
        return (h.T * Q * h)[0]
    al1 = Qform(Q1, 1, 0) / (1j) ** 2       # h = e1: l = i
    al2 = Qform(Q2, 1, 0) / (1j) ** 2
    # consistency: at h = theta0, l = 1
    assert fabs(Qform(Q1, 0, 1) - al1) < 1e-30 and fabs(Qform(Q2, 0, 1) - al2) < 1e-30
    return [-al1 / dot(mvec, zeta0), -al2 / dot(mpvec, zeta0)]


def newton_t(F, dF, y, t, steps=30):
    """solve F(y + i t) = 0 for real t, by Newton's method with the analytic Jacobian"""
    for _ in range(steps):
        z = [y[k] + 1j * t[k] for k in range(4)]
        f = F(z)
        D = dF(z)
        J = matrix(4, 4)
        r = matrix(4, 1)
        for i in range(2):
            r[2 * i], r[2 * i + 1] = re(f[i]), im(f[i])
            for k in range(4):
                d = 1j * D[i, k]
                J[2 * i, k], J[2 * i + 1, k] = re(d), im(d)
        try:
            dt = lu_solve(J, -r)
        except ZeroDivisionError:
            return None
        t = [t[k] + dt[k] for k in range(4)]
        if max(fabs(dt[k]) for k in range(4)) < mpf(10) ** -25:
            z = [y[k] + 1j * t[k] for k in range(4)]
            return t if max(fabs(c) for c in F(z)) < mpf(10) ** -24 else None
    return None


def predicted(c, y):
    """the two preimages of the leading model (a, b) -> (a, -Re(c l(b)^2)) near zeta0"""
    d = [y[k] - re(zeta0[k]) for k in range(4)]
    eta = [dot(nvec, d), dot(lvec, d)]
    A = matrix([[re(c[0]), -im(c[0])], [re(c[1]), -im(c[1])]])
    try:
        wv = lu_solve(A, matrix([-eta[0], -eta[1]]))
    except ZeroDivisionError:
        return []
    L = sqrt(mpc(wv[0], wv[1]))
    out = []
    for s in (1, -1):
        Ls = s * L
        b = [im(Ls) * e1[k] + re(Ls) * theta0[k] for k in range(4)]
        out.append([theta0[k] + b[k] for k in range(4)])
    return out


def dist0(y, t):
    return sqrt(sum((y[k] - re(zeta0[k])) ** 2 + (t[k] - theta0[k]) ** 2 for k in range(4)))


def preimages(F, dF, c, y, scale, radius, tries=6, extra=()):
    """solutions zeta = y + i t of F = 0 with |zeta - zeta0| < radius"""
    starts = predicted(c, y) if c is not None else []
    starts += [[theta0[k] + scale * mpf(random.gauss(0, 2)) for k in range(4)]
               for _ in range(tries)]
    starts += [list(e) for e in extra]
    sols = []
    for t0 in starts:
        t = newton_t(F, dF, y, t0)
        if t is None:
            continue
        if dist0(y, t) < radius and all(max(fabs(t[k] - s[k]) for k in range(4)) > 1e-12
                                        for s in sols):
            sols.append(t)
    return sols


def unit(rnd):
    u = [mpf(rnd.gauss(0, 1)) for _ in range(4)]
    nu = sqrt(dot(u, u))
    return [c / nu for c in u]


print("=" * 100)
F, dF = make(Q1, Q2)
print("1. The cone and the point")
# local minimisation of |F|^2 on the real unit sphere (Gauss-Newton from 200 random starts)
Fn = lambda y: np.array([complex(v) for v in F([mpf(float(x)) for x in y])])
rr = np.random.default_rng(9)
best = 10.0
for _ in range(200):
    y = rr.normal(size=4)
    y /= np.linalg.norm(y)
    for _ in range(30):
        f = Fn(y)
        J = np.zeros((4, 4))
        for k in range(4):
            dy = np.zeros(4)
            dy[k] = 1e-7
            df = (Fn(y + dy) - f) / 1e-7
            J[:, k] = [df[0].real, df[0].imag, df[1].real, df[1].imag]
        r = np.array([f[0].real, f[0].imag, f[1].real, f[1].imag])
        Jt = J - np.outer(J @ y, y)                 # stay on the sphere
        step = np.linalg.lstsq(Jt, -r, rcond=None)[0]
        y = y + step - (step @ y) * y
        y /= np.linalg.norm(y)
    best = min(best, float(np.max(np.abs(Fn(y)))))
print("  min of max|F_i(y)| over real unit y (Gauss-Newton from 200 starts) = %.3g: no real points"
      % best)
assert best > 1e-3
D = dF(zeta0)
print("  F(zeta0) =", [nstr(c, 3) for c in F(zeta0)], "; dF(zeta0) rows proportional to n and l:",
      nstr(max(fabs(D[0, k] - dot(mvec, zeta0) * nvec[k]) + fabs(D[1, k] - dot(mpvec, zeta0) * lvec[k])
               for k in range(4)), 3))
print("  so T_zeta0 C = {n.y = l.y = 0} = span(e1, theta0) (x) C, real: dim R(zeta0) = 2")
c = cvec(Q1, Q2)
cr = [re(x) for x in c]
ci = [im(x) for x in c]
detc = cr[0] * ci[1] - cr[1] * ci[0]
print("  c = (%s, %s); det(Re c, Im c) = %s (non-zero: c is not a complex multiple of a real vector)"
      % (nstr(c[0], 5), nstr(c[1], 5), nstr(detc, 5)))
assert fabs(detc) > 1e-3
print("=" * 100)
print("2. Re zeta = Re zeta0 + eps u: solutions near zeta0 (200 random unit u; starts: the two")
print("   predicted by the model (a, b) -> (a, -Re(c l(b)^2)) and six random ones)")
base = [re(x) for x in zeta0]
for eps in [mpf(10) ** -4, mpf(10) ** -6]:
    counts, dmax = {}, mpf(0)
    ru = random.Random(21)
    for _ in range(200):
        u = unit(ru)
        y = [base[k] + eps * u[k] for k in range(4)]
        sols = preimages(F, dF, c, y, sqrt(eps), 40 * sqrt(eps))
        counts[len(sols)] = counts.get(len(sols), 0) + 1
        dmax = max([dmax] + [dist0(y, t) for t in sols])
    print("  eps = %s: number of solutions -> number of directions: %s; max |zeta - zeta0|/eps^(1/2)"
          " = %s" % (nstr(eps, 2), counts, nstr(dmax / sqrt(eps), 4)))
    assert set(counts) == {2}
print("=" * 100)
print("3. c real up to a complex factor: the second order covers only a line, and the cubic term")
print("   takes over along its null directions, at the larger scale eps^(1/3)")
lam = mpf('0.7') * dot(mpvec, zeta0) / dot(mvec, zeta0)
Q2c = lam * Q1
Fc, dFc = make(Q1, Q2c)
cc = cvec(Q1, Q2c)
detcc = re(cc[0]) * im(cc[1]) - re(cc[1]) * im(cc[0])
print("  Q2 = lambda Q1 with lambda (m.zeta0)/(m'.zeta0) = 0.7 real: det(Re c, Im c) = %s"
      % nstr(detcc, 3))
assert fabs(detcc) < 1e-25
for eps in [mpf(10) ** -4, mpf(10) ** -6, mpf(10) ** -8]:
    counts, d3 = {}, []
    ru = random.Random(21)
    for _ in range(60):
        u = unit(ru)
        y = [base[k] + eps * u[k] for k in range(4)]
        sols = preimages(Fc, dFc, None, y, eps ** (mpf(1) / 3), 30 * eps ** (mpf(1) / 3), tries=16)
        counts[len(sols)] = counts.get(len(sols), 0) + 1
        d3 += [dist0(y, t) for t in sols]
    print("  eps = %s: solutions -> directions: %s; |zeta - zeta0|/eps^(1/3) in [%s, %s],"
          " /eps^(1/2) up to %s" % (nstr(eps, 2), counts, nstr(min(d3) / eps ** (mpf(1) / 3), 3),
                                    nstr(max(d3) / eps ** (mpf(1) / 3), 3),
                                    nstr(max(d3) / sqrt(eps), 3)))
    assert counts.get(0, 0) <= 6
print("=" * 100)
print("4. Control: a fold (dim R = 1).  The image is one side of a hypersurface tangent to n^perp")
al = (theta0[0] - 1j * dot(theta0, theta0)) / (-1 + 1j * theta0[0])
kvec = [al * e1[k] + theta0[k] for k in range(4)]
assert fabs(dot(kvec, zeta0)) < 1e-25
lcx = [lvec[k] + mpf('0.6') * kvec[k] for k in range(4)]


def make_fold():
    def F(y):
        Y = matrix(y)
        return [dot(nvec, y) * dot(mvec, y) + (Y.T * Q1 * Y)[0],
                dot(lcx, y) * dot(mpvec, y) + (Y.T * Q2 * Y)[0]]

    def dF(y):
        Y = matrix(y)
        g1 = [nvec[k] * dot(mvec, y) + dot(nvec, y) * mvec[k] + 2 * (Q1 * Y)[k] for k in range(4)]
        g2 = [lcx[k] * dot(mpvec, y) + dot(lcx, y) * mpvec[k] + 2 * (Q2 * Y)[k] for k in range(4)]
        return matrix([g1, g2])
    return F, dF


Ff, dFf = make_fold()
# the real kernel direction u0 of T: real u with n.u = 0 and lcx.u = 0
Mr = matrix([nvec, [re(x) for x in lcx], [im(x) for x in lcx]])
u0 = np.linalg.svd(np.array(Mr.tolist(), dtype=float))[2][-1]
u0 = [mpf(x) for x in u0]
print("  R(zeta0) = R n, T cap R^4 = R u0 with |n.u0| + |lcx.u0| = %s" % nstr(
    fabs(dot(nvec, u0)) + fabs(dot(lcx, u0)), 3))
for eps in [mpf(10) ** -4, mpf(10) ** -6]:
    counts, signs = {}, {}
    ru = random.Random(21)
    for _ in range(200):
        u = unit(ru)
        y = [base[k] + eps * u[k] for k in range(4)]
        ex = [[theta0[k] + s * sqrt(eps) * u0[k] for k in range(4)] for s in (-8, -3, -1, 1, 3, 8)]
        sols = preimages(Ff, dFf, None, y, sqrt(eps), 40 * sqrt(eps), tries=6, extra=ex)
        counts[len(sols)] = counts.get(len(sols), 0) + 1
        key = (len(sols) > 0, dot(nvec, u) > 0)
        signs[key] = signs.get(key, 0) + 1
    print("  eps = %s: solutions -> directions: %s; (solved, n.u > 0) -> directions: %s" % (
        nstr(eps, 2), counts, signs))
    assert counts.get(0, 0) >= 60 and (signs.get((True, True), 0) == 0 or
                                        signs.get((True, False), 0) == 0)
print("  directions in the tangent hyperplane n^perp of the fold (Lemma F: the image contains it)")
nn = sqrt(dot(nvec, nvec))
for eps in [mpf(10) ** -4, mpf(10) ** -6]:
    counts = {}
    ru = random.Random(33)
    for _ in range(60):
        u = unit(ru)
        pr = dot(u, nvec) / nn ** 2
        u = [u[k] - pr * nvec[k] for k in range(4)]
        nu = sqrt(dot(u, u))
        u = [x / nu for x in u]
        y = [base[k] + eps * u[k] for k in range(4)]
        ex = [[theta0[k] + s * sqrt(eps) * u0[k] for k in range(4)] for s in (-8, -3, -1, 1, 3, 8)]
        sols = preimages(Ff, dFf, None, y, sqrt(eps), 40 * sqrt(eps), tries=6, extra=ex)
        counts[len(sols)] = counts.get(len(sols), 0) + 1
    print("  eps = %s, u in n^perp: solutions -> directions: %s" % (nstr(eps, 2), counts))
    assert counts.get(0, 0) == 0
print("=" * 100)
print("5. Contacts at the three cones next to the ray e1, and exponential points")
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}
A1, B1 = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2, B2 = mpc('0.5', '-0.7'), mpc('1.1', '0.2')


def lg(z, zz):
    return log(zz) + log(z / zz)


def onW(sv):
    d1 = fabs(sv[1] - (A1 + B1 * sv[0])) / (fabs(sv[1]) + fabs(A1) + fabs(B1 * sv[0]))
    d2 = fabs(sv[3] - (A2 + B2 * sv[2])) / (fabs(sv[3]) + fabs(A2) + fabs(B2 * sv[2]))
    return max(d1, d2)


good = None
for name, v in RAYS2.items():
    V = [e1, [mpf(x) for x in v]]
    b = mpf('0.01')
    y = [-e1[k] - b * V[1][k] for k in range(4)]
    sols = preimages(F, dF, c, y, sqrt(b), 40 * sqrt(b))
    out = []
    for t in sols:
        zeta = [y[k] + 1j * t[k] for k in range(4)]
        th = [t[k] / (2 * pi) for k in range(4)]
        om = [mpf(-1), -b]
        J = dF(zeta) * matrix([[V[0][k], V[1][k]] for k in range(4)])
        dJ = J[0, 0] * J[1, 1] - J[0, 1] * J[1, 0]
        out.append(nstr(fabs(dJ), 3))
        if good is None and fabs(dJ) > 1e-6:
            good = (name, V, th, om)
    print("  cone(e1, %-6s): %d contacts with Re zeta = -e1 - 0.01 v, |det J| = %s" % (
        name, len(sols), ", ".join(out)))
    assert len(sols) >= 1
name, V, th, om = good
LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def Phi(y):
    f = F(y)
    return [f[i] + dot(LIN[i], y) + CON[i] for i in range(2)]


DEN = 2 ** 10
thf = [Fraction(round(float(x) * DEN), DEN) for x in th]
thr = [mpf(x.numerator) / x.denominator for x in thf]
om0 = findroot(lambda a, b: F([a * V[0][k] + b * V[1][k] + I2PI * thr[k] for k in range(4)]),
               [mpc(om[0]), mpc(om[1])], tol=mpf(10) ** -35)
om0 = [om0[0], om0[1]]
print("  at cone(e1, %s), theta rounded to 2^-10: omega0 = (%s, %s)" % (name, nstr(om0[0], 8),
                                                                       nstr(om0[1], 8)))
assert re(om0[0]) < 0 and re(om0[1]) < 0
print("    %12s %11s %9s %9s" % ("K", "|w/K-om0|", "res/K^2", "W defect"))
for K in [DEN * 10 ** j for j in range(1, 5)]:
    kk = [int(Fraction(K) * t) for t in thf]

    def y_of(a, b2):
        t1, t2 = exp(a), exp(b2)
        h = [mpc(0), lg(A1 + B1 * t1, A1)]
        g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
             "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[name]
        hh = h + g
        return [a * V[0][i] + b2 * V[1][i] + hh[i] + I2PI * kk[i] for i in range(4)]
    sol = findroot(lambda a, b2: Phi(y_of(a, b2)), [K * om0[0], K * om0[1]], tol=mpf(10) ** -30,
                   maxsteps=200)
    x = [sol[0], sol[1]]
    yy = y_of(*x)
    res = max(fabs(cv) for cv in Phi(yy)) / K ** 2
    dev = max(fabs(x[0] / K - om0[0]), fabs(x[1] / K - om0[1]))
    print("    %12d %11s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(onW([exp(cv) for cv in yy]),
                                                                           2)))
    assert res < mpf(10) ** -25 and re(x[0]) < 0 and re(x[1]) < 0
print("=" * 100)
print("A real tangent plane at a non-real contact is not an obstruction when c is not real: Re(C)")
print("covers a neighbourhood of Re zeta0 (two preimages, as for z -> z^2), so every cone at the")
print("ray gets isolated contacts.  When c is real the cubic term takes over, at the scale")
print("eps^(1/3).  At a fold half the directions are missed, but not those of the tangent")
print("hyperplane, so a star tangent to the fold still gets contacts.")
