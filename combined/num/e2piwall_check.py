"""Numerical check for Corollary W8' (PRODUCTS_SURFACE.md section 2h): when the branch projected
from a ray is real (the exception (c) of Lemma E2pi), the points of the half-branch whose real
part lies on the ray are wall contacts, and Corollary FK1 of FACE_KRONECKER.md gives exponential
points there, by Lemma W8.

Setting: case D of num/e2pi_check.py.  n = 4, adapted basis xi0 = (1, 2, 1, 1),
p = (2, -1, 0.5, -0.8), v = e1, n = (0.3, 1, -2, 0.7); the branch
    [xi0 + t (p + kappa e1) + phi(t) e1 + psi(t) n],  kappa = 0.4 + 0.7 i,  psi real,
cut out by two quartics F1 = c0^3 c2 - ..., F2 = c0^3 c3 - ... in adapted coordinates; C' is not
real (kappa is not), and its tangent plane at xi0 has R = R n*, which vanishes on the ray e1 of
W = C1 x C2.  The projection from e1 is the real branch [eta0 + t p + psi(t) n]: at the three
cones at e1 the contacts of the half-branches stay on the ray (num/e2pi_check.py, case D).
Checks:
  1. The ray family zeta(s) = 2 pi i (xi0 + s (p + kappa e1) + phi(s) e1 + psi(s) n), s real:
     Re zeta(s) = -2 pi Im(kappa s + phi(s)) e1, on the ray e1 for s > 0.
  2. At zeta0 = zeta(0.05): R(zeta0) = R n0 (one real row), n0 kills e1, L e1 != 0 (condition (b)),
     a_P = n0(e3), n0(e4), n0(-e3-e4) != 0, and n0 moves with s (so it is rational for at most
     countably many s).
  3. FK1: Lambda = n0 E = (n0_2, n0_3, n0_4) real, h(s3) = Lambda . log(A1, s3, A2 + B2 s3) on
     Gamma_e1 = C2; a point with Re h = 0; kappa = nint(K theta0) + delta with Lambda kappa close to
     -Im h / 2 pi; Newton for y = (w, log(A1 + B1 e^w) + 2 pi i k2, log s3 + 2 pi i k3,
     log(A2 + B2 s3) + 2 pi i k4) on X = {F + lin + const = 0}, K = 10^4 ... 10^9.
"""
import sympy as sp
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, nint,
                    lu_solve)
import numpy as np

mp.dps = 60
I2PI = 2j * pi
XI0 = [mpf(1), mpf(2), mpf(1), mpf(1)]
PV = [mpf(2), mpf(-1), mpf('0.5'), mpf('-0.8')]
E1 = [mpf(1), mpf(0), mpf(0), mpf(0)]
NV = [mpf('0.3'), mpf(1), mpf(-2), mpf('0.7')]
Bm = matrix([[XI0[r], PV[r], E1[r], NV[r]] for r in range(4)])
Binv = Bm ** -1
cs = sp.symbols('c0:4')
kap_s = sp.Rational(2, 5) + sp.Rational(7, 10) * sp.I
a_s = {2: sp.Rational(3, 10) - sp.Rational(1, 5) * sp.I, 3: sp.Rational(1, 7) * sp.I}
b_s = {2: sp.Rational(4, 5), 3: sp.Rational(-1, 2), 4: sp.Rational(3, 10)}
d = 4
c0, c1, c2, c3 = cs
Pv = kap_s * c0 ** (d - 1) * c1 + sum(a_s[j] * c0 ** (d - j) * c1 ** j for j in a_s)
Pn = sum(b_s[j] * c0 ** (d - j) * c1 ** j for j in b_s)
Fsym = [sp.expand(c0 ** (d - 1) * c2 - Pv), sp.expand(c0 ** (d - 1) * c3 - Pn)]
Fl = [sp.lambdify(cs, f, 'mpmath') for f in Fsym]
dFl = [[sp.lambdify(cs, sp.diff(f, c), 'mpmath') for c in cs] for f in Fsym]
kap = mpc(sp.re(kap_s), sp.im(kap_s))
aa = {j: mpc(sp.re(x), sp.im(x)) for j, x in a_s.items()}
bb = {j: mpf(sp.re(x)) for j, x in b_s.items()}


def F(y):
    c = Binv * matrix(y)
    return [f(*[c[k] for k in range(4)]) for f in Fl]


def dF(y):
    c = Binv * matrix(y)
    G = matrix([[dFl[i][k](*[c[r] for r in range(4)]) for k in range(4)] for i in range(2)])
    return G * Binv


def toy(c):
    return [sum(Bm[r, k] * c[k] for k in range(4)) for r in range(4)]


def zeta_of(s):
    c = [mpc(1), s, kap * s + sum(aa[j] * s ** j for j in aa), sum(bb[j] * s ** j for j in bb)]
    return [I2PI * x for x in toy(c)]


print("=" * 100)
print("1. The ray family of the real projected half-branch (case D of num/e2pi_check.py):")
for s in [mpf('0.01'), mpf('0.02'), mpf('0.05'), mpf('0.1')]:
    z = zeta_of(s)
    print("   s = %-5s Re zeta = (%s, %s, %s, %s)" % (nstr(s, 2), nstr(re(z[0]), 6), nstr(re(z[1]), 2),
                                                    nstr(re(z[2]), 2), nstr(re(z[3]), 2)))
    assert max(fabs(re(z[r])) for r in (1, 2, 3)) < 1e-50 and re(z[0]) < 0
    assert max(fabs(x) for x in F(z)) < 1e-45


def real_row(z):
    L = dF(z)
    M = np.array([[float(re(L[i, r])) for r in range(4)] + [float(im(L[i, r])) for r in range(4)]
                  for i in range(2)])
    # real covectors in the row space: a, b real with Re(a L1 + b L2 ...) ... use the 4 real rows
    rows = np.array([[float(re(L[0, r])) for r in range(4)], [float(im(L[0, r])) for r in range(4)],
                     [float(re(L[1, r])) for r in range(4)], [float(im(L[1, r])) for r in range(4)]])
    return L, rows


s0 = mpf('0.05')
z0 = zeta_of(s0)
L = dF(z0)
# dim R = dim(T cap R^4): T = ker L; real kernel of the 4 real rows (Re L, Im L)
Rr = np.array([[float(re(L[i, r])) for r in range(4)] for i in range(2)] +
              [[float(im(L[i, r])) for r in range(4)] for i in range(2)])
svals = np.linalg.svd(Rr)[1]
print("2. At zeta0 = zeta(%s): singular values of (Re L; Im L): %s -> dim(T cap R^4) = 1, so"
      " R(zeta0) = R n0" % (nstr(s0, 2), ", ".join("%.3g" % x for x in svals)))
assert svals[2] > 1e-4 and svals[3] < 1e-12
# n0: the real covector in the complex row space; find complex (a, b) with a L1 + b L2 real


def n0_of(Lm):
    """The real covector n0 = Re(a L1 + b L2) with Im(a L1 + b L2) = 0 (dim R = 1)."""
    cols = [[im(Lm[0, r]) for r in range(4)], [re(Lm[0, r]) for r in range(4)],
            [im(Lm[1, r]) for r in range(4)], [re(Lm[1, r]) for r in range(4)]]
    M = matrix([[cols[c][r] for c in range(4)] for r in range(4)])
    U, S, V = mp.svd_r(M)
    k = [V[3, c] for c in range(4)]           # a_r, a_i, b_r, b_i
    a_, b_ = mpc(k[0], k[1]), mpc(k[2], k[3])
    comb = [a_ * Lm[0, r] + b_ * Lm[1, r] for r in range(4)]
    imres = max(fabs(im(x)) for x in comb)
    n = [re(x) for x in comb]
    nm = max(fabs(x) for x in n)
    return [x / nm for x in n], imres / nm, S


n0, imres, S = n0_of(L)
print("   n0 = (%s): Im part of the row combination %s; n0.e1 = %s (Euler)" % (
    ", ".join(nstr(x, 6) for x in n0), nstr(imres, 2), nstr(n0[0], 2)))
assert imres < 1e-40 and fabs(n0[0]) < 1e-40
Le1 = [L[0, 0], L[1, 0]]
print("   (b): L e1 = (%s, %s) != 0" % (nstr(Le1[0], 4), nstr(Le1[1], 4)))
assert max(fabs(x) for x in Le1) > 1e-3
aP = [n0[2], n0[3], -n0[2] - n0[3]]
print("   a_P = n0(e3), n0(e4), n0(-e3-e4) = %s" % ", ".join(nstr(x, 5) for x in aP))
assert min(fabs(x) for x in aP) > 1e-3
for s in [mpf('0.02'), mpf('0.1')]:
    nn, ir, _ = n0_of(dF(zeta_of(s)))
    if nn[3] * n0[3] < 0:
        nn = [-x for x in nn]
    print("   at s = %s: n0 = (%s): it moves with s" % (nstr(s, 2), ", ".join(nstr(x, 6) for x in nn)))

# 3. the wall chart
A1c, B1c = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2c, B2c = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]
Lam = [n0[1], n0[2], n0[3]]
th0 = [im(z0[r]) / (2 * pi) for r in range(4)]
om0 = z0[0]
print("3. FK1 at the wall e1: Lambda = n0 E = (%s); Lambda theta0 = %s (Euler); omega0 = %s" % (
    ", ".join(nstr(x, 5) for x in Lam), nstr(sum(Lam[k] * th0[k + 1] for k in range(3)), 2),
    nstr(om0, 6)))
assert fabs(sum(Lam[k] * th0[k + 1] for k in range(3))) < 1e-40


def hfun(s3):     # c' = 0: the quartics have no cubic terms
    return Lam[0] * log(A1c) + Lam[1] * log(s3) + Lam[2] * log(A2c + B2c * s3)


r3 = findroot(lambda x: re(hfun(mpc(x, '0.4'))), mpf('0.6'))
s3s = mpc(r3, '0.4')
dh = Lam[1] / s3s + Lam[2] * B2c / (A2c + B2c * s3s)
tgt = -im(hfun(s3s)) / (2 * pi)
print("   s3* = %s: Re h = %s, h' = %s; target for Lambda kappa: %s" % (
    nstr(s3s, 6), nstr(re(hfun(s3s)), 2), nstr(dh, 4), nstr(tgt, 6)))
assert fabs(dh) > 1e-3


def lg(zz, z0_):
    return log(z0_) + log(zz / z0_)


def Phi(y):
    f = F(y)
    return [f[i] + sum(LIN[i][r] * y[r] for r in range(4)) + CON[i] for i in range(2)]


print("    %12s %12s %14s %10s %11s %10s %10s" % ("K", "delta", "Lam.k - tgt", "|s3-s3*|",
                                                  "|w/K-om0|", "res/K^4", "W defect"))
for j in range(6):
    K = 10 ** (4 + j)
    base = [int(nint(K * th0[r])) for r in range(4)]
    best = None
    for rad in range(0, 25):
        for d2 in range(-rad, rad + 1):
            for d3 in range(-rad, rad + 1):
                for d4 in range(-rad, rad + 1):
                    if max(abs(d2), abs(d3), abs(d4)) != rad:
                        continue
                    kk = [base[1] + d2, base[2] + d3, base[3] + d4]
                    err = fabs(sum(Lam[q] * kk[q] for q in range(3)) - tgt)
                    if err < 0.02 and (best is None or err < best[0]):
                        best = (err, d2, d3, d4)
        if best is not None:
            break
    err, d2, d3, d4 = best
    k2, k3, k4 = base[1] + d2, base[2] + d3, base[3] + d4

    def yv(w, s3):
        return [w, lg(A1c + B1c * exp(w), A1c) + I2PI * k2, log(s3) + I2PI * k3,
                log(A2c + B2c * s3) + I2PI * k4]
    sol = findroot(lambda w, s3: Phi(yv(w, s3)), [K * om0, s3s], tol=mpf(10) ** -40, maxsteps=300)
    w, s3 = sol[0], sol[1]
    y = yv(w, s3)
    res = max(fabs(x) for x in Phi(y)) / K ** 4
    sv_ = [exp(t) for t in y]
    dW = max(fabs(sv_[1] - (A1c + B1c * sv_[0])) / (fabs(sv_[1]) + fabs(A1c)),
             fabs(sv_[3] - (A2c + B2c * sv_[2])) / (fabs(sv_[3]) + fabs(A2c)))
    print("    %12d %12s %14s %10s %11s %10s %10s" % (
        K, "(%d,%d,%d)" % (d2, d3, d4), nstr(sum(Lam[q] * [k2, k3, k4][q] for q in range(3)) - tgt, 3),
        nstr(fabs(s3 - s3s), 3), nstr(fabs(w / K - om0), 3), nstr(res, 2), nstr(dW, 2)))
    assert re(w) < 0 and res < 1e-40 and dW < 1e-35 and fabs(s3 - s3s) < 0.1
    assert fabs(w / K - om0) < 300.0 / K
print("=" * 100)
print("Where Lemma E2pi leaves a real projected half-branch, its points on the ray are wall")
print("contacts with moving real boundary data n0, and Corollary FK1 gives exponential points.")
