"""Numerical check for Lemma E2pi (PRODUCTS_SURFACE.md section 2b): projecting from a ray.

Setting (n = 4).  A real point xi0 of a component C', a branch B of P(C') at [xi0] of multiplicity
m, a ray rho = R+ v of Trop(W) with v not in the tangent plane T_B, and (H): T_B + C v real.
In a real basis (xi0, p, v, n) of R^4 with H = span(xi0, p, v), the branch is
    [xi0 + t^m (p + kappa v) + phi(t) v + psi(t) n],   phi = sum a_j t^j,  psi = sum b_j t^j  (j > m),
and pi_rho(B) = [eta0 + t^m p + psi(t) n] is its projection from [v].  For a 2m-th root of unity eps
(the half-branch t in eps R+, s = t^m of sign eps^m):
    j0 = least j with Im(eps^j b_j) != 0,  e = Im(eps^j0 b_j0);
    kappa not real: j1 = m, a = eps^m Im kappa;  kappa = 0: j1 = least j with Im(eps^j a_j) != 0,
    a = Im(eps^j1 a_j1).
Lemma E2pi: if j1 < j0 < oo, at sigma = cone(v, w) with b := n*(w) != 0 the contacts of the
half-branch satisfy  -Re zeta / 2 pi = u^j1 a (1 + o(1)) v + u^j0 (e / b)(1 + o(1)) w,  u = |s|^(1/m),
so they lie in -relint sigma (near 2 pi i xi0) or in relint sigma (their negatives, near
-2 pi i xi0) iff a e b > 0.  If j0 = oo they lie on the ray (control).

W = C1 x C2 (two lines), rho = e1, whose cones are cone(e1, e3), cone(e1, e4), cone(e1, -e3-e4).
Cases:
  A1  zero ray (kappa not real), smooth, b2 real, b3 not real: j0 = 3.  Lemma E2rho is blind
      (q(v0) = 2 Im b2 / (Im kappa)^2 = 0); the cones with b Im(kappa) Im(b3) > 0 get contacts.
  A2  zero ray, smooth, b2, b3 real, b4 not real: j0 = 4, every cone at rho gets contacts.
  B   real tangent plane (kappa = 0), k = j1 = 3 with nu_3 on pi_T(e1), mu on the same line
      (b4 real): Lemma E2tau' is blind; j0 = 5, cones with b Im(a3) Im(b5) > 0.
  C   zero ray at a singular branch (m = 2): b3 real, b4 not real; eps = +-1: j0 = 4,
      eps = +-i: j0 = 3, of opposite signs, so every cone at rho gets contacts.
  D   control: zero ray, smooth, every b_j real (pi_rho(B) real): contacts on the ray only.
Checks: the law (ratios -> 1), the sign law, simple roots of F(V omega + 2 pi i theta) = 0 at the
contacts, exponential points of X x W, X = {F + lin + const = 0}, in cases A1 and C.
"""
import random
from fractions import Fraction
import sympy as sp
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, lu_solve)

mp.dps = 60
I2PI = 2j * pi
rnd = random.Random(31)

# ---- adapted basis: y = Bm c, columns xi0, p, v = e1, n
XI0 = [mpf(1), mpf(2), mpf(1), mpf(1)]
PV = [mpf(2), mpf(-1), mpf('0.5'), mpf('-0.8')]
E1 = [mpf(1), mpf(0), mpf(0), mpf(0)]
NV = [mpf('0.3'), mpf(1), mpf(-2), mpf('0.7')]
Bm = matrix([[XI0[r], PV[r], E1[r], NV[r]] for r in range(4)])
Binv = Bm ** -1
NSTAR = [Binv[3, r] for r in range(4)]          # n*: kills xi0, p, v; n*(n) = 1


def toy(c):
    return [sum(Bm[r, k] * c[k] for k in range(4)) for r in range(4)]


cs = sp.symbols('c0:4')


class Case:
    def __init__(self, name, m, kappa, a, b, Fsym, degs):
        self.name, self.m, self.kappa, self.a, self.b = name, m, kappa, a, b
        self.degs = degs
        self.Fsym = Fsym
        self.Fl = [sp.lambdify(cs, f, 'mpmath') for f in Fsym]
        self.dFl = [[sp.lambdify(cs, sp.diff(f, c), 'mpmath') for c in cs] for f in Fsym]

    def curve(self, t):         # adapted coordinates, chart c0 = 1
        m = self.m
        ph = sum(self.a[j] * t ** j for j in self.a)
        ps = sum(self.b[j] * t ** j for j in self.b)
        return [mpc(1), t ** m, self.kappa * t ** m + ph, ps]

    def F(self, y):
        c = Binv * matrix(y)
        return [f(*[c[k] for k in range(4)]) for f in self.Fl]

    def dF(self, y):
        c = Binv * matrix(y)
        G = matrix([[self.dFl[i][k](*[c[r] for r in range(4)]) for k in range(4)]
                    for i in range(2)])
        return G * Binv

    def data(self, eps):
        m = self.m
        j0, e = None, None
        for j in sorted(self.b):
            v = im(eps ** j * self.b[j])
            if fabs(v) > 1e-40:
                j0, e = j, v
                break
        if fabs(im(self.kappa)) > 1e-40:
            j1, a = m, re(eps ** m) * im(self.kappa)
        else:
            j1, a = None, None
            for j in sorted(self.a):
                v = im(eps ** j * self.a[j])
                if fabs(v) > 1e-40:
                    j1, a = j, v
                    break
        return j0, e, j1, a


def graph_eqs(d, kappa, a, b):
    """c0^(d-1) c2 = kappa c0^(d-1) c1 + sum a_j c0^(d-j) c1^j, same for c3 with b (smooth, m = 1)."""
    c0, c1, c2, c3 = cs
    kap = sp.nsimplify(kappa)
    Pv = kap * c0 ** (d - 1) * c1 + sum(sp.nsimplify(a[j]) * c0 ** (d - j) * c1 ** j for j in a)
    Pn = sum(sp.nsimplify(b[j]) * c0 ** (d - j) * c1 ** j for j in b)
    return [sp.expand(c0 ** (d - 1) * c2 - Pv), sp.expand(c0 ** (d - 1) * c3 - Pn)]


def cplx(z):
    return mpc(sp.re(z), sp.im(z))


cases = []
# A1: zero ray, j0 = 3
kA = sp.Rational(2, 5) + sp.Rational(7, 10) * sp.I
aA = {2: sp.Rational(3, 10) - sp.Rational(1, 5) * sp.I, 3: sp.Rational(-1, 2) + sp.Rational(1, 4) * sp.I}
bA = {2: sp.Rational(4, 5), 3: sp.Rational(1, 2) + sp.Rational(3, 5) * sp.I}
cases.append(Case("A1", 1, cplx(kA), {j: cplx(x) for j, x in aA.items()},
                  {j: cplx(x) for j, x in bA.items()}, graph_eqs(3, kA, aA, bA), (3, 3)))
# A2: zero ray, j0 = 4
bA2 = {2: sp.Rational(4, 5), 3: sp.Rational(-3, 10), 4: sp.Rational(1, 5) - sp.Rational(9, 10) * sp.I}
aA2 = {2: sp.Rational(3, 10) - sp.Rational(1, 5) * sp.I, 4: sp.Rational(1, 3) * sp.I}
cases.append(Case("A2", 1, cplx(kA), {j: cplx(x) for j, x in aA2.items()},
                  {j: cplx(x) for j, x in bA2.items()}, graph_eqs(4, kA, aA2, bA2), (4, 4)))
# B: real tangent plane, k = 3 on pi_T(e1), mu on the line, j0 = 5
aB = {2: sp.Rational(7, 10), 3: sp.Rational(1, 5) + sp.Rational(4, 5) * sp.I,
      4: sp.Rational(-1, 2) + sp.Rational(3, 10) * sp.I}
bB = {2: sp.Rational(-3, 5), 3: sp.Rational(9, 10), 4: sp.Rational(-2, 5),
      5: sp.Rational(3, 10) - sp.Rational(7, 10) * sp.I}
cases.append(Case("B", 1, mpc(0), {j: cplx(x) for j, x in aB.items()},
                  {j: cplx(x) for j, x in bB.items()}, graph_eqs(5, 0, aB, bB), (5, 5)))
# C: singular branch m = 2, zero ray: [1 : t^2 : kappa t^2 + a3 t^3 : b3 t^3 + b4 t^4]
kC = sp.Rational(-3, 10) + sp.Rational(1, 2) * sp.I
a3C = sp.Rational(6, 5) - sp.Rational(1, 5) * sp.I
b3C = sp.Rational(7, 10)
b4C = sp.Rational(-1, 5) + sp.Rational(3, 5) * sp.I
c0, c1, c2, c3 = cs
FC = [sp.expand(c0 * (c2 - kC * c1) ** 2 - a3C ** 2 * c1 ** 3),
      sp.expand(a3C * c0 * c3 - b3C * c0 * (c2 - kC * c1) - a3C * b4C * c1 ** 2)]
cases.append(Case("C", 2, cplx(kC), {3: cplx(a3C)}, {3: cplx(b3C), 4: cplx(b4C)}, FC, (3, 2)))
# D: control, zero ray, all b_j real
bD = {2: sp.Rational(4, 5), 3: sp.Rational(-1, 2), 4: sp.Rational(3, 10)}
aD = {2: sp.Rational(3, 10) - sp.Rational(1, 5) * sp.I, 3: sp.Rational(1, 7) * sp.I}
cases.append(Case("D", 1, cplx(kA), {j: cplx(x) for j, x in aD.items()},
                  {j: cplx(x) for j, x in bD.items()}, graph_eqs(4, kA, aD, bD), (4, 4)))

RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}


def contact(case, eps, s, V, ANN):
    m = case.m
    u = fabs(s) ** (mpf(1) / m)

    def tt(w):
        return eps * u * (1 + 1j * w / s) ** (mpf(1) / m)

    def eqs(ell, w):
        z = toy(case.curve(tt(w)))
        zeta = [I2PI * (1 + 1j * ell) * z[r] for r in range(4)]
        return [sum(ANN[q][r] * re(zeta[r]) for r in range(4)) for q in range(2)]
    sol = findroot(eqs, [mpf(10) ** -12, -mpf(10) ** -12], tol=mpf(10) ** -50)
    ell, w = sol[0], sol[1]
    z = toy(case.curve(tt(w)))
    zeta = [I2PI * (1 + 1j * ell) * z[r] for r in range(4)]
    Vm = matrix([[V[0][r], V[1][r]] for r in range(4)])
    x = [-re(zeta[r]) / (2 * pi) for r in range(4)]
    co = lu_solve(Vm.T * Vm, Vm.T * matrix(x))
    resid = max(fabs(x[r] - co[0] * V[0][r] - co[1] * V[1][r]) for r in range(4))
    return zeta, (co[0], co[1]), u, resid


def annihilator(V):
    import numpy as np
    ann = np.linalg.svd(np.array([[float(x) for x in V[0]], [float(x) for x in V[1]]]))[2][2:]
    ANN = [[mpf(x) for x in row] for row in ann]
    # refine to exact orthogonality
    for q in range(2):
        for _ in range(3):
            G = matrix([[V[0][r] for r in range(4)], [V[1][r] for r in range(4)]])
            row = matrix(ANN[q])
            corr = lu_solve(G * G.T, G * row)
            ANN[q] = [row[r] - corr[0] * V[0][r] - corr[1] * V[1][r] for r in range(4)]
    return ANN


GOOD = {}
print("=" * 100)
print("Adapted basis xi0 = %s, p = %s, v = e1, n = %s;  n*(e3), n*(e4) = %s, %s" % (
    [nstr(x, 3) for x in XI0], [nstr(x, 3) for x in PV], [nstr(x, 3) for x in NV],
    nstr(NSTAR[2], 4), nstr(NSTAR[3], 4)))
for case in cases:
    print("=" * 100)
    # the equations vanish on the curve; C reduced along C'
    tt0 = mpc('0.21', '0.13')
    yt = toy(case.curve(tt0))
    fv = max(fabs(x) for x in case.F(yt))
    D = case.dF(yt)
    detm = max(fabs(D[0, a1] * D[1, b1] - D[0, b1] * D[1, a1]) for a1 in range(4) for b1 in range(4))
    roots = [mpc(1), mpc(-1)] if case.m == 1 else [mpc(1), mpc(-1), mpc(0, 1), mpc(0, -1)]
    print("Case %s: m = %d, kappa = %s;  |F| on the curve = %s, max 2x2 minor of dF there = %s" % (
        case.name, case.m, nstr(case.kappa, 3), nstr(fv, 2), nstr(detm, 3)))
    assert fv < 1e-45 and detm > 1e-3
    if case.m == 1 and fabs(im(case.kappa)) > 0:
        q = 2 * im(case.b.get(2, mpc(0))) / im(case.kappa) ** 2
        print("  Lemma E2rho: q(v0) = 2 Im b2 / (Im kappa)^2 = %s" % nstr(q, 4))
    if case.name == "B":
        print("  Lemma E2tau': k = 3, nu_3 = Im(a3) pi_T(e1); mu = Im g_4(p) = Im(a4) e1 + Im(b4) n"
              " has n-part %s: on the line, E2tau' blind" % nstr(im(case.b[4]), 3))
    for eps in roots:
        j0, e, j1, a = case.data(eps)
        print("  eps = %-8s j1 = %s, a = %-10s j0 = %s, e = %s" % (
            nstr(eps, 2), j1, nstr(a, 4) if a is not None else "-", j0 if j0 else "oo",
            nstr(e, 4) if e is not None else "-"))
    for wn, wv in RAYS2.items():
        V = [E1, [mpf(x) for x in wv]]
        ANN = annihilator(V)
        bsig = sum(NSTAR[r] * V[1][r] for r in range(4))
        line = "  cone(e1, %-6s) b = %-8s" % (wn, nstr(bsig, 4))
        anyc = False
        for eps in roots:
            j0, e, j1, a = case.data(eps)
            sgn = 1 if re(eps ** case.m) > 0 else -1
            rA, rB, signs = [], [], []
            for ex in ((6, 8, 10, 12) if case.m == 1 else (8, 12, 16, 20)):
                s = sgn * mpf(2) ** (-ex)
                zeta, (Ap, Bp), u, resid = contact(case, eps, s, V, ANN)
                assert resid < 1e-45
                rA.append(fabs(Ap / (a * u ** j1) - 1))
                if j0 is None:
                    rB.append(fabs(Bp) / u ** j1)
                    signs.append(0)
                else:
                    rB.append(fabs(Bp / ((e / bsig) * u ** j0) - 1))
                    signs.append(1 if (Ap > 0 and Bp > 0) else (-1 if (Ap < 0 and Bp < 0) else 0))
                if ex in (6, 8) and signs[-1] != 0 and (case.name, wn) not in GOOD:
                    GOOD[(case.name, wn)] = (eps, s)
            if j0 is None:
                pred = 0
                assert max(rB) < 1e-40 and rA[3] < rA[2] < rA[1] and rA[3] < 1e-2
                line += "| %s: on the ray (|B'|/u^j1 <= %s) " % (nstr(eps, 2), nstr(max(rB) + mpf(10) ** -99, 2))
            else:
                pred = (1 if a > 0 else -1) if a * e * bsig > 0 else 0
                assert all(x == pred for x in signs), (case.name, wn, eps, signs, pred)
                assert rA[3] < 0.05 and rB[3] < 0.05 and rB[3] < rB[1] and rA[3] <= rA[1] + 1e-30
                anyc = anyc or pred != 0
                line += "| %s: %s (pred %s), err %s/%s " % (
                    nstr(eps, 2), {1: "near +", -1: "near -", 0: "none"}[signs[3]],
                    {1: "+", -1: "-", 0: "none"}[pred], nstr(rA[3], 2), nstr(rB[3], 2))
        print(line)
print("=" * 100)
print("Good cones (a contact in -relint sigma or relint sigma from some half-branch):")
for key in sorted(GOOD):
    print("  case %s, cone(e1, %s): eps = %s" % (key[0], key[1], nstr(GOOD[key][0], 2)))

# ---- simple roots and exponential points (cases A1 and C)
A1c, B1c = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2c, B2c = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def lg(zz, z0):
    return log(z0) + log(zz / z0)


def onW(sv):
    d1 = fabs(sv[1] - (A1c + B1c * sv[0])) / (fabs(sv[1]) + fabs(A1c) + fabs(B1c * sv[0]))
    d2 = fabs(sv[3] - (A2c + B2c * sv[2])) / (fabs(sv[3]) + fabs(A2c) + fabs(B2c * sv[2]))
    return max(d1, d2)


for cname, s_big in (("A1", mpf('0.09')), ("C", mpf('0.04'))):
    case = [c for c in cases if c.name == cname][0]
    keys = [k for k in sorted(GOOD) if k[0] == cname]
    assert keys
    wn = keys[0][1]
    eps, s0 = GOOD[keys[0]]
    s = (1 if s0 > 0 else -1) * s_big
    V = [E1, [mpf(x) for x in RAYS2[wn]]]
    ANN = annihilator(V)
    zeta, (Ap, Bp), u, resid = contact(case, eps, s, V, ANN)
    sign = 1 if Ap > 0 else -1          # -Re zeta/2pi = Ap e1 + Bp w; contact is sign*zeta
    zc = [sign * x for x in zeta]
    th = [im(x) / (2 * pi) for x in zc]
    DEN = 2 ** 16
    thf = [Fraction(round(float(x) * DEN), DEN) for x in th]
    thr = [mpf(x.numerator) / x.denominator for x in thf]
    Vm = matrix([[V[0][r], V[1][r]] for r in range(4)])
    om_r = lu_solve(Vm.T * Vm, Vm.T * matrix([re(x) for x in zc]))
    om0 = findroot(lambda p1, p2: case.F([p1 * V[0][r] + p2 * V[1][r] + I2PI * thr[r]
                                          for r in range(4)]),
                   [mpc(om_r[0]), mpc(om_r[1])], tol=mpf(10) ** -50)
    om0 = [om0[0], om0[1]]
    J = case.dF([om0[0] * V[0][r] + om0[1] * V[1][r] + I2PI * thr[r] for r in range(4)]) * Vm
    dJ = J[0, 0] * J[1, 1] - J[0, 1] * J[1, 0]
    print("=" * 100)
    print("Case %s, cone(e1, %s), eps = %s, s = %s: contact %s 2 pi i xi0; theta rounded to 2^-16:"
          % (cname, wn, nstr(eps, 2), nstr(s, 3), "near" if sign > 0 else "near -", ))
    print("  omega0 = (%s, %s), |det dF/domega| = %s" % (nstr(om0[0], 6), nstr(om0[1], 6),
                                                         nstr(fabs(dJ), 3)))
    assert re(om0[0]) < 0 and re(om0[1]) < 0 and fabs(dJ) > 1e-8

    def Phi(yv):
        f = case.F(yv)
        return [f[i] + sum(LIN[i][r] * yv[r] for r in range(4)) + CON[i] for i in range(2)]
    print("    %14s %11s %12s %9s" % ("K", "|w/K-om0|", "res/K^d", "W defect"))
    for j in range(5):
        K = DEN * 10 ** (2 + j)
        kk = [int(Fraction(K) * x) for x in thf]

        def y_of(p1, p2):
            t1, t2 = exp(p1), exp(p2)
            h = [mpc(0), lg(A1c + B1c * t1, A1c)]
            g = {"e3": [mpc(0), lg(A2c + B2c * t2, A2c)],
                 "e4": [lg((t2 - A2c) / B2c, -A2c / B2c), mpc(0)],
                 "-e3-e4": [mpc(0), lg(B2c + A2c * t2, B2c)]}[wn]
            hh = h + g
            return [p1 * V[0][i] + p2 * V[1][i] + hh[i] + I2PI * kk[i] for i in range(4)]
        sol = findroot(lambda p1, p2: Phi(y_of(p1, p2)), [K * om0[0], K * om0[1]],
                       tol=mpf(10) ** -40, maxsteps=200)
        x = [sol[0], sol[1]]
        yy = y_of(*x)
        ph = Phi(yy)
        res = max(fabs(ph[i]) / K ** case.degs[i] for i in range(2))
        dev = max(fabs(x[0] / K - om0[0]), fabs(x[1] / K - om0[1]))
        print("    %14d %11s %12s %9s" % (K, nstr(dev, 3), nstr(res, 2),
                                          nstr(onW([exp(c) for c in yy]), 2)))
        assert res < mpf(10) ** -35 and re(x[0]) < 0 and re(x[1]) < 0 and dev < 50.0 / K * 1e3
print("=" * 100)
print("Projecting from the ray decides: the first non-real order j0 of the projected branch and the")
print("lead sign a give contacts at the cones at rho with a e b > 0, in all four cases where Lemmas")
print("E2rho, E2tau' and E2kappa+ are blind; with a real projection (case D) they stay on the ray.")
