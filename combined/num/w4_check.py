"""Numerical check of Lemma W4 (PRODUCTS_SURFACE.md section 2, real-part regime): a contact on a ray
is pushed into a maximal cone, at first order if the real-part map is a local diffeomorphism there
and at second order at a fold (n = 4).

Setting.  zeta0 = -e1 + i theta0 is a point of C = Z(F1, F2), with Re zeta0 on the ray e1 of
W = C1 x C2 (two lines; the neighbours of e1 are e3, e4, -e3-e4).
  F1 = (n.z)(m.z) + Q1(z),   F2 = (l.z)(m'.z) + Q2(z),
with n.zeta0 = l.zeta0 = 0 and Q_k quadratic forms with zeta0 in their kernel, so that
L(zeta0) = ((m.zeta0) n ; (m'.zeta0) l).
  * Fold case: n = n0 real.  Then R(zeta0) := (row space) cap R^4 = R n0, n0.e1 = 0 (Euler), and
    T = T_zeta0 C contains the real vector u.  Lemma W4(b): with kappa := Re II_{n0}(u, u),
    II_{n0} = Hessian of F1/(m.zeta0) on T, the contact branch at cone(e1, v) has
        (n0.v) Re w = kappa s^2 / 2 + O(|tau|^3),
    where theta = theta0/2pi + tau e and h_1 = alpha zeta0 + i s u is the first-order part.  So
    only the cones with kappa (n0.v) < 0 carry contacts with -Re zeta in their interior.
  * Control (no fold): n complex, so that R(zeta0) = 0.  Lemma W4(a): Re w changes sign with tau
    at first order, at every neighbouring cone.
Checks:
  1. fold: the sign law at the three cones over 60 random directions, and the quantitative law
     Re w / tau^2 -> kappa s_e^2 / (2 n0.v) along a transverse direction e;
  2. control: both signs of Re w at all three cones, |Re w| ~ tau;
  3. fold: exponential points at the good cone, K = 2^12 * 10^j, j = 1..5.
"""
import random
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, pi, findroot, nstr, re, im, exp, log, fabs, lu_solve,
                    sqrt)

mp.dps = 50
I2PI = 2j * pi


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


th0 = [mpf('0.3'), mpf(1), mpf('-0.5'), mpf('0.7')]
z0 = [mpc(-1, th0[0]), mpc(0, th0[1]), mpc(0, th0[2]), mpc(0, th0[3])]


def kill(v, j):
    v = list(v)
    v[j] = v[j] - dot(v, z0) / z0[j]
    return v


lr = kill([mpc('0.4', '0.2'), mpc('-0.3', '0.5'), mpc('0.6', '-0.1'), mpc('0.1', '0.3')], 1)
A = [kill([mpc('0.5', '0.1'), mpc('0.2', '-0.4'), mpc('0.3', '0.3'), mpc('-0.6', '0.2')], 2),
     kill([mpc('-0.2', '0.6'), mpc('0.4', '0.1'), mpc('-0.1', '0.5'), mpc('0.3', '-0.2')], 3),
     kill([mpc('0.7', '-0.3'), mpc('-0.5', '0.2'), mpc('0.2', '0.4'), mpc('0.1', '0.1')], 0)]
m1 = [mpc('0.5', '0.1'), mpc('0.2'), mpc('0.4', '-0.3'), mpc('-0.2', '0.6')]
m2 = [mpc('-0.3', '0.2'), mpc('0.6'), mpc('0.1', '0.4'), mpc('0.5', '-0.1')]
AL = (mpc('0.7', '0.4'), mpc('-0.2', '0.5'), mpc('0.3', '-0.6'), mpc('0.25', '0.15'))
BE = (mpc('0.4', '0.1'), mpc('-0.5', '0.3'), mpc('0.2', '0.2'), mpc('-0.1', '0.35'))


def Q1(z):
    a, b, c = [dot(x, z) for x in A]
    return AL[0] * a * a + AL[1] * b * c + AL[2] * c * c + AL[3] * a * b


def Q2(z):
    a, b, c = [dot(x, z) for x in A]
    return BE[0] * a * b + BE[1] * b * b + BE[2] * c * c + BE[3] * a * c


n_fold = [mpf(0), mpf('0.85'), mpf(1), mpf('-0.5')]                 # real, kills e1 and theta0
n_ctrl = kill([mpc(0), mpc('0.85', '0.3'), mpc(1, '-0.4'), mpc('-0.5', '0.2')], 2)  # complex


def make_F(nn):
    def F(z):
        return [dot(nn, z) * dot(m1, z) + Q1(z), dot(lr, z) * dot(m2, z) + Q2(z)]
    return F


LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]
A1, B1 = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2, B2 = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
NB = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}
v0 = [1, 0, 0, 0]


def onW(s):
    d1 = fabs(s[1] - (A1 + B1 * s[0])) / (fabs(s[1]) + fabs(A1) + fabs(B1 * s[0]))
    d2 = fabs(s[3] - (A2 + B2 * s[2])) / (fabs(s[3]) + fabs(A2) + fabs(B2 * s[2]))
    return max(d1, d2)


def logh(n1, t1, t2):
    def lg(z, zz):
        return log(zz) + log(z / zz)
    h = [mpc(0), lg(A1 + B1 * t1, A1)]                     # end e1 of C1
    g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
         "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[n1]
    return h + g


def root(F, v, theta, start=(-1, 0)):
    def eqs(w0, w):
        return F([w0 * v0[k] + w * v[k] + I2PI * theta[k] for k in range(4)])
    rt = findroot(eqs, [mpc(start[0]), mpc(start[1])], tol=mpf(10) ** -40, maxsteps=60)
    return rt[0], rt[1]


Ff = make_F(n_fold)
print("=" * 100)
print("1. The fold case")
print("  |F(zeta0)| =", nstr(max(fabs(x) for x in Ff(z0)), 3))
M = matrix(4, 4)
rows = [n_fold, [re(x) for x in lr], [im(x) for x in lr], [mpf('0.2'), mpf('0.1'), mpf('-0.3'), mpf('0.5')]]
for i in range(4):
    for k in range(4):
        M[i, k] = rows[i][k]
u = lu_solve(M, matrix([0, 0, 0, 1]))
u = [u[k] for k in range(4)]
kappa = re(2 * Q1(u) / dot(m1, z0))
print("  R(zeta0) = R n0 with n0 =", [nstr(x, 3) for x in n_fold], "; n0.e1 =", nstr(dot(n_fold, v0), 2),
      "; real tangent vector u =", [nstr(x, 5) for x in u])
print("  kappa = Re II_n0(u, u) =", nstr(kappa, 8), "; L(zeta0) e1 != 0:",
      nstr(max(fabs(dot(n_fold, v0)), fabs(dot(lr, v0))), 4))
random.seed(1)
print("  %-12s %8s %10s | %18s | %14s %14s" % ("cone", "n0.v", "predicted", "signs of Re w (+/-)",
                                               "Re w/tau^2", "kappa s^2/2n.v"))
good = []
for name, v in NB.items():
    nv = dot(n_fold, v)
    pos = neg = 0
    for trial in range(60):
        eta = [mpf(random.uniform(-1, 1)) for _ in range(4)]
        theta = [th0[k] / (2 * pi) + mpf('1e-3') * eta[k] for k in range(4)]
        _, w = root(Ff, v, theta)
        pos += re(w) > 0
        neg += re(w) < 0
    # quantitative law along a fixed transverse direction e
    e = [mpf('0.1'), mpf('0.7'), mpf('-0.4'), mpf('0.55')]
    V = matrix([[v0[k], v[k]] for k in range(4)])
    Lm = matrix([[dot(m1, z0) * n_fold[k] for k in range(4)], [dot(m2, z0) * lr[k] for k in range(4)]])
    LV = Lm * V
    Mm = LV ** -1 * Lm
    ev = matrix(e)
    h1 = [I2PI * (e[k] - sum(V[k, j] * (Mm * ev)[j] for j in range(2))) for k in range(4)]
    # decompose h1 = alpha zeta0 + beta u (exact in T): least squares on two coordinates
    D = matrix([[z0[0], u[0]], [z0[1], u[1]]])
    ab = D ** -1 * matrix([h1[0], h1[1]])
    resid = max(fabs(h1[k] - ab[0] * z0[k] - ab[1] * u[k]) for k in range(4))
    assert resid < 1e-30 and fabs(im(ab[0])) < 1e-30 and fabs(re(ab[1])) < 1e-30
    s_e = im(ab[1])
    pred = kappa * s_e ** 2 / (2 * nv)
    vals = []
    for tau in (mpf('1e-5'), mpf('-1e-5')):
        _, w = root(Ff, v, [th0[k] / (2 * pi) + tau * e[k] for k in range(4)])
        vals.append(re(w) / tau ** 2)
    meas = (vals[0] + vals[1]) / 2
    okc = kappa * nv < 0
    if okc:
        good.append(name)
    print("  cone(e1,%-6s) %8s %10s | %8d / %-8d | %14s %14s %s" % (
        name, nstr(nv, 3), "-" if okc else "+", pos, neg, nstr(meas, 8), nstr(pred, 8),
        "good" if okc else ""))
    assert (neg == 60 and pos == 0) if okc else (pos == 60 and neg == 0)
    assert fabs(meas - pred) < 1e-5 * fabs(pred)
print("  good cones:", good)

print("=" * 100)
print("2. Control: no fold (n complex, R(zeta0) = 0)")
Fc = make_F(n_ctrl)
print("  |F(zeta0)| =", nstr(max(fabs(x) for x in Fc(z0)), 3))
for name, v in NB.items():
    pos = neg = 0
    mx = mpf(0)
    for trial in range(60):
        eta = [mpf(random.uniform(-1, 1)) for _ in range(4)]
        theta = [th0[k] / (2 * pi) + mpf('1e-3') * eta[k] for k in range(4)]
        _, w = root(Fc, v, theta)
        pos += re(w) > 0
        neg += re(w) < 0
        mx = max(mx, fabs(re(w)))
    print("  cone(e1,%-6s): signs of Re w: %d positive, %d negative; max|Re w|/eps = %s" % (
        name, pos, neg, nstr(mx / mpf('1e-3'), 4)))
    assert pos > 0 and neg > 0

print("=" * 100)
print("3. Exponential points at the good cone(s) of the fold case")


def Phi(y):
    f = Ff(y)
    return [f[i] + dot(LIN[i], y) + CON[i] for i in range(2)]


e = [mpf('0.1'), mpf('0.7'), mpf('-0.4'), mpf('0.55')]
for name in good:
    v = NB[name]
    tau = mpf(1) / 64
    theta_r = [th0[k] / (2 * pi) + tau * e[k] for k in range(4)]
    DEN = 2 ** 12
    theta_frac = [Fraction(round(float(t) * DEN), DEN) for t in theta_r]
    th = [mpf(x.numerator) / x.denominator for x in theta_frac]
    w0, w = root(Ff, v, th)
    print("  cone(e1, %s): theta = theta0/2pi + tau e rounded to 2^-12, tau = 1/64" % name)
    print("    contact omega0 = (%s, %s); Re omega0 < 0: %s" % (nstr(w0, 10), nstr(w, 10),
                                                               re(w0) < 0 and re(w) < 0))
    assert re(w0) < 0 and re(w) < 0
    print("    %10s %10s %9s %9s" % ("K", "|w/K-om0|", "res/K^2", "W defect"))
    for K in [DEN * 10 ** j for j in range(1, 6)]:
        k = [int(Fraction(K) * t) for t in theta_frac]

        def y_of(x0, x1):
            hh = logh(name, exp(x0), exp(x1))
            return [x0 * v0[i] + x1 * v[i] + hh[i] + I2PI * k[i] for i in range(4)]
        sol = findroot(lambda x0, x1: Phi(y_of(x0, x1)), [K * w0, K * w], tol=mpf(10) ** -35,
                       maxsteps=200)
        x = [sol[0], sol[1]]
        yy = y_of(*x)
        res = max(fabs(c) for c in Phi(yy)) / K ** 2
        dev = max(fabs(x[0] / K - w0), fabs(x[1] / K - w))
        s = [exp(c) for c in yy]
        print("    %10d %10s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(onW(s), 2)))
        assert res < mpf(10) ** -25 and re(x[0]) < 0 and re(x[1]) < 0 and onW(s) < 1e-30
print("=" * 100)
print("At the fold only the cone with kappa (n0.v) < 0 receives the contact, at second order;")
print("without a fold every neighbouring cone does, at first order.")
