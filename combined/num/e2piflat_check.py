"""Numerical check for Lemma E2pi-flat (PRODUCTS_SURFACE.md section 2b): a flat star at the ray.

In Lemma E2pi, a flat star means that every neighbour of rho lies in H_rho = span(xi0, p, v_rho),
so b_sigma = n*(v) = 0 at every cone sigma = cone(v_rho, v) at rho, and Lemma E2pi(a) is empty.
Write v = v_xi xi0 + v_p p + v_v v_rho.  Then the points of a half-branch with Re zeta in span sigma
must have Y = 0, which forces the coordinate along v to be
    beta = -(m eps^m / (j_b v_p R_eps)) e_eps u^(j0 - j_b + m) (1 + o(1)),
where j_b < j0 is the least j with b_j != 0 and R_eps := eps^(j_b) b_(j_b) is real; the coordinate
along v_rho is still a_eps u^(j1) (1 + o(1)).  So sigma gets contacts iff a_eps e_eps eps^m v_p R_eps < 0,
and balancing at rho (on the p-coordinates of the neighbours) supplies a cone, unless every v_p = 0.

Setting: case B of num/e2pi_check.py (kappa = 0, nu_3 on pi_T(e1), mu on the same line, j0 = 5,
j_b = 2), in a basis with xi0 and p orthogonal to e2, so that H_rho = e2^perp contains the whole
star e3, e4, -e3-e4 of e1 in W = C1 x C2.
Checks: the star is flat (b_sigma = 0); the law for beta and A' at the three cones at e1; the sign
law; the contacts are simple roots of F(V omega + 2 pi i theta) = 0; exponential points at one cone.
"""
from fractions import Fraction
import sympy as sp
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, lu_solve)

mp.dps = 60
I2PI = 2j * pi
XI0 = [mpf(1), mpf(0), mpf(1), mpf(2)]
PV = [mpf(2), mpf(0), mpf('0.5'), mpf('-0.8')]
E1 = [mpf(1), mpf(0), mpf(0), mpf(0)]
NV = [mpf('0.3'), mpf(1), mpf(-2), mpf('0.7')]
Bm = matrix([[XI0[r], PV[r], E1[r], NV[r]] for r in range(4)])
Binv = Bm ** -1
NSTAR = [Binv[3, r] for r in range(4)]
cs = sp.symbols('c0:4')
c0, c1, c2, c3 = cs
aB = {2: sp.Rational(7, 10), 3: sp.Rational(1, 5) + sp.Rational(4, 5) * sp.I,
      4: sp.Rational(-1, 2) + sp.Rational(3, 10) * sp.I}
bB = {2: sp.Rational(-3, 5), 3: sp.Rational(9, 10), 4: sp.Rational(-2, 5),
      5: sp.Rational(3, 10) - sp.Rational(7, 10) * sp.I}
d = 5
Pv = sum(aB[j] * c0 ** (d - j) * c1 ** j for j in aB)
Pn = sum(bB[j] * c0 ** (d - j) * c1 ** j for j in bB)
Fsym = [sp.expand(c0 ** (d - 1) * c2 - Pv), sp.expand(c0 ** (d - 1) * c3 - Pn)]
Fl = [sp.lambdify(cs, f, 'mpmath') for f in Fsym]
dFl = [[sp.lambdify(cs, sp.diff(f, c), 'mpmath') for c in cs] for f in Fsym]
aa = {j: mpc(sp.re(x), sp.im(x)) for j, x in aB.items()}
bb = {j: mpc(sp.re(x), sp.im(x)) for j, x in bB.items()}


def F(y):
    c = Binv * matrix(y)
    return [f(*[c[k] for k in range(4)]) for f in Fl]


def dF(y):
    c = Binv * matrix(y)
    G = matrix([[dFl[i][k](*[c[r] for r in range(4)]) for k in range(4)] for i in range(2)])
    return G * Binv


def toy(c):
    return [sum(Bm[r, k] * c[k] for k in range(4)) for r in range(4)]


def curve(t):
    return [mpc(1), t, sum(aa[j] * t ** j for j in aa), sum(bb[j] * t ** j for j in bb)]


RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}
print("=" * 100)
print("Basis xi0 = (1, 0, 1, 2), p = (2, 0, 0.5, -0.8), v = e1, n = (0.3, 1, -2, 0.7): H_rho = e2^perp")
j1, j0, jb = 3, 5, 2
good = []
for wn, wv in RAYS2.items():
    w = [mpf(x) for x in wv]
    co = lu_solve(matrix([[XI0[r], PV[r], E1[r]] for r in (0, 2, 3)]), matrix([w[r] for r in (0, 2, 3)]))
    vxi, vp, vv = co[0], co[1], co[2]
    resid = max(fabs(vxi * XI0[r] + vp * PV[r] + vv * E1[r] - w[r]) for r in range(4))
    bs = sum(NSTAR[r] * w[r] for r in range(4))
    assert resid < 1e-50 and fabs(bs) < 1e-50
    V = [E1, w]
    import numpy as np
    ann = np.linalg.svd(np.array([[float(x) for x in V[0]], [float(x) for x in V[1]]]))[2][2:]
    ANN = [[mpf(x) for x in row] for row in ann]
    for q_ in range(2):
        G = matrix([[V[0][r] for r in range(4)], [V[1][r] for r in range(4)]])
        row = matrix(ANN[q_])
        corr = lu_solve(G * G.T, G * row)
        ANN[q_] = [row[r] - corr[0] * V[0][r] - corr[1] * V[1][r] for r in range(4)]
    line = "  cone(e1, %-6s): b = %s, (v_xi, v_p, v_v) = (%s, %s, %s)" % (
        wn, nstr(bs, 2), nstr(vxi, 4), nstr(vp, 4), nstr(vv, 4))
    print(line)
    for eps in (1, -1):
        a_eps = eps ** j1 * im(aa[j1])
        e_eps = eps ** j0 * im(bb[j0])
        R_eps = eps ** jb * re(bb[jb])
        pred_sign = a_eps * e_eps * eps * vp * R_eps < 0
        ratA, ratB, sg = [], [], []
        for ex in (6, 8, 10, 12):
            u = mpf(2) ** -ex
            s = eps * u

            def eqs(ell, ww):
                t = s + 1j * ww
                z = toy(curve(t))
                zeta = [I2PI * (1 + 1j * ell) * z[r] for r in range(4)]
                return [sum(ANN[q_][r] * re(zeta[r]) for r in range(4)) for q_ in range(2)]
            sol = findroot(eqs, [mpf(10) ** -14, mpf(10) ** -14], tol=mpf(10) ** -55)
            t = s + 1j * sol[1]
            z = toy(curve(t))
            zeta = [I2PI * (1 + 1j * sol[0]) * z[r] for r in range(4)]
            x = [-re(zeta[r]) / (2 * pi) for r in range(4)]
            Vm = matrix([[V[0][r], V[1][r]] for r in range(4)])
            cf = lu_solve(Vm.T * Vm, Vm.T * matrix(x))
            Ap, beta = cf[0], cf[1]
            predA = a_eps * u ** j1
            predB = -(eps * e_eps / (jb * vp * R_eps)) * u ** (j0 - jb + 1)
            ratA.append(fabs(Ap / predA - 1))
            ratB.append(fabs(beta / predB - 1))
            sg.append(1 if (Ap > 0 and beta > 0) else (-1 if (Ap < 0 and beta < 0) else 0))
            if ex == 6 and sg[-1] != 0:
                good.append((wn, V, eps, s, sol, sg[-1]))
        assert ratA[3] < ratA[1] and ratB[3] < ratB[1] and ratA[3] < 0.01 and ratB[3] < 0.01
        assert (sg[3] != 0) == pred_sign
        print("    eps = %+d: A'/(a u^3) - 1 = %s, beta/pred - 1 = %s (u = 2^-12); contacts %s"
              " (predicted %s)" % (eps, nstr(ratA[3], 2), nstr(ratB[3], 2),
                                   {1: "near +2 pi i xi0", -1: "near -2 pi i xi0", 0: "none"}[sg[3]],
                                   "yes" if pred_sign else "no"))
print("  j1 + j0 + j_b + 1 = %d is odd, so the two half-branches have opposite signs and every flat"
      " cone with v_p != 0 gets contacts" % (j1 + j0 + jb + 1))
assert len(set(g[0] for g in good)) == 3

# simple root and exponential points at the first good cone
wn, V, eps, s, sol, sgn = good[0]
s = eps * mpf('0.15')
import numpy as np
ann = np.linalg.svd(np.array([[float(x) for x in V[0]], [float(x) for x in V[1]]]))[2][2:]
ANN = [[mpf(x) for x in row] for row in ann]


def eqs(ell, ww):
    t = s + 1j * ww
    z = toy(curve(t))
    zeta = [I2PI * (1 + 1j * ell) * z[r] for r in range(4)]
    return [sum(ANN[q_][r] * re(zeta[r]) for r in range(4)) for q_ in range(2)]


so = findroot(eqs, [mpf(10) ** -6, mpf(10) ** -6], tol=mpf(10) ** -50)
t = s + 1j * so[1]
z = toy(curve(t))
zeta = [sgn * I2PI * (1 + 1j * so[0]) * z[r] for r in range(4)]
th = [im(x) / (2 * pi) for x in zeta]
DEN = 2 ** 16
thf = [Fraction(round(float(x) * DEN), DEN) for x in th]
thr = [mpf(x.numerator) / x.denominator for x in thf]
Vm = matrix([[V[0][r], V[1][r]] for r in range(4)])
omr = lu_solve(Vm.T * Vm, Vm.T * matrix([re(x) for x in zeta]))
om0 = findroot(lambda p1, p2: F([p1 * V[0][r] + p2 * V[1][r] + I2PI * thr[r] for r in range(4)]),
               [mpc(omr[0]), mpc(omr[1])], tol=mpf(10) ** -50)
om0 = [om0[0], om0[1]]
J = dF([om0[0] * V[0][r] + om0[1] * V[1][r] + I2PI * thr[r] for r in range(4)]) * Vm
dJ = J[0, 0] * J[1, 1] - J[0, 1] * J[1, 0]
print("=" * 100)
print("cone(e1, %s), eps = %+d, s = %s: theta rounded to 2^-16, omega0 = (%s, %s), |det| = %s" % (
    wn, eps, nstr(s, 3), nstr(om0[0], 6), nstr(om0[1], 6), nstr(fabs(dJ), 3)))
assert re(om0[0]) < 0 and re(om0[1]) < 0 and fabs(dJ) > 1e-6
A1c, B1c = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2c, B2c = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def lg(zz, z0):
    return log(z0) + log(zz / z0)


def Phi(yv):
    f = F(yv)
    return [f[i] + sum(LIN[i][r] * yv[r] for r in range(4)) + CON[i] for i in range(2)]


print("    %14s %11s %12s %9s" % ("K", "|w/K-om0|", "res/K^5", "W defect"))
for j in range(5):
    K = DEN * 10 ** (2 + j)
    kk = [int(Fraction(K) * x) for x in thf]

    def y_of(p1, p2):
        t1, t2 = exp(p1), exp(p2)
        h = [mpc(0), lg(A1c + B1c * t1, A1c)]
        g = {"e3": [mpc(0), lg(A2c + B2c * t2, A2c)], "e4": [lg((t2 - A2c) / B2c, -A2c / B2c), mpc(0)],
             "-e3-e4": [mpc(0), lg(B2c + A2c * t2, B2c)]}[wn]
        hh = h + g
        return [p1 * V[0][i] + p2 * V[1][i] + hh[i] + I2PI * kk[i] for i in range(4)]
    sl = findroot(lambda p1, p2: [c / K ** 4 for c in Phi(y_of(p1, p2))], [K * om0[0], K * om0[1]],
                  tol=mpf(10) ** -40, maxsteps=200)
    x = [sl[0], sl[1]]
    yy = y_of(*x)
    res = max(fabs(c) for c in Phi(yy)) / K ** 5
    dev = max(fabs(x[0] / K - om0[0]), fabs(x[1] / K - om0[1]))
    sv = [exp(c) for c in yy]
    dW = max(fabs(sv[1] - (A1c + B1c * sv[0])) / (fabs(sv[1]) + fabs(A1c)),
             fabs(sv[3] - (A2c + B2c * sv[2])) / (fabs(sv[3]) + fabs(A2c)))
    print("    %14d %11s %12s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(dW, 2)))
    assert res < 1e-35 and re(x[0]) < 0 and re(x[1]) < 0
print("=" * 100)
print("With the whole star of e1 in H_rho, Lemma E2pi(a) is empty, but Y = 0 forces a coordinate")
print("beta ~ u^(j0 - j_b + m) along the other ray, with a sign that balancing makes right at some cone.")
