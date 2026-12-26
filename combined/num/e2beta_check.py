"""Numerical check of Lemma E2beta (PRODUCTS_SURFACE.md section 2b): first-order E_m contacts on a
cuspidal branch at a real point that is singular on its component, where the tangent cone is
non-reduced (Lemma TC needed reducedness).

Setting (n = 4), xi0 = (1, 2, 1, 1).
  F1 = Q1(y) = (a.y)^2 + (l.y)(b.y),   F2 = (l.y)(m.y) + Q2(y),
with complex a, b, l orthogonal to xi0 and Q2 a quadratic form with xi0 in its kernel.  So
grad F1(xi0) = 0: xi0 is singular on C.  On the smooth surface {F2 = 0} (tangent plane l^perp),
F1 restricts to u^2 + c v^3 + ..., u = a.h, v along tau in l^perp cap a^perp: the curve P(C) has a
cusp at [xi0] with tangent line P(span(xi0, tau)), and the tangent cone of C there is that plane
counted twice.  The branch is not real (tau is not real modulo xi0), and its tangent plane
T_B = span(xi0, tau) = ker L_B, L_B := (l ; a), has real part r_B^perp with dim R_B = 1.

Lemma E2beta(a): at a cone sigma with the sign condition for r_B and xi0 not in span sigma, the
first-order contact of T_B (Lemma E2 for L_B) persists to C, on one of the two sheets of the cusp,
and Theorem E_m gives exponential points.

W = C1 x C2 (two lines), with the nine cones cone(v0, v).
Checks:
  1. grad F1(xi0) = 0, grad F2(xi0) != 0: xi0 is singular on C; the tangent cone is a double plane.
  2. r_B, and the cones with (r_B.v1)(r_B.v2) < 0 and xi0 not in span sigma.
  3. At two such cones (with balanced first-order data): theta = xi0 + eps eta,
     eps = 2^-10 ... 2^-22, with Im(M_B) eta in the open negative orthant; the
     exact roots of F(V omega + 2 pi i theta) = 0 near eps omega_1 (two of them, one per sheet,
     splitting like eps^{3/2}); Re omega -> eps Re omega_1, in the open negative orthant.
  4. Exponential points from the contact at eps = 2^-10 (theta rounded to 2^-16), for
     K = 2^16 * 10^j, j = 2..6 (Newton, with continuation downwards in K as fallback).
"""
import math
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, sqrt, pi, findroot, nstr, re, im, exp, log, fabs,
                    lu_solve, svd_r)

mp.dps = 60
I2PI = 2j * pi


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


xi0 = [mpf(1), mpf(2), mpf(1), mpf(1)]
ua = [xi0[1], -xi0[0], mpf(0), mpf(0)]
ub = [mpf(0), mpf(0), xi0[3], -xi0[2]]
uc = [xi0[3], mpf(0), mpf(0), -xi0[0]]


def comb(c):
    return [c[0] * ua[k] + c[1] * ub[k] + c[2] * uc[k] for k in range(4)]


a = comb([mpc('0.6', '0.3'), mpc('-0.2', '0.5'), mpc('0.4', '-0.1')])
b = comb([mpc('-0.3', '0.2'), mpc('0.5', '0.4'), mpc('0.1', '-0.6')])
l = comb([mpc('0.2', '-0.7'), mpc('0.9', '0.1'), mpc('-0.4', '0.3')])
m = [mpc('-0.3', '0.2'), mpc('0.6'), mpc('0.1', '0.4'), mpc('0.5', '-0.1')]
BETA = (mpc('0.4', '0.1'), mpc('-0.5', '0.3'), mpc('0.2', '0.2'), mpc('-0.1', '0.35'))


def Q2(z):
    p, q, r = dot(ua, z), dot(ub, z), dot(uc, z)
    return BETA[0] * p * q + BETA[1] * q * q + BETA[2] * r * r + BETA[3] * p * r


def F(z):
    return [dot(a, z) ** 2 + dot(l, z) * dot(b, z), dot(l, z) * dot(m, z) + Q2(z)]


LIN = [[mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')],
       [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'), mpc('0.5', '0.2')]]
CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]


def Phi(y):
    f = F(y)
    return [f[i] + dot(LIN[i], y) + CON[i] for i in range(2)]


A1, B1 = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2, B2 = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}


def onW(s):
    d1 = fabs(s[1] - (A1 + B1 * s[0])) / (fabs(s[1]) + fabs(A1) + fabs(B1 * s[0]))
    d2 = fabs(s[3] - (A2 + B2 * s[2])) / (fabs(s[3]) + fabs(A2) + fabs(B2 * s[2]))
    return max(d1, d2)


def logh(n0, n1, t1, t2):
    def lg(z, z0):
        return log(z0) + log(z / z0)
    h = {"e1": [mpc(0), lg(A1 + B1 * t1, A1)], "e2": [lg((t1 - A1) / B1, -A1 / B1), mpc(0)],
         "-e1-e2": [mpc(0), lg(B1 + A1 * t1, B1)]}[n0]
    g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
         "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[n1]
    return h + g


print("=" * 100)
print("1. The singular point")
g1 = [2 * dot(a, xi0) * a[k] + dot(b, xi0) * l[k] + dot(l, xi0) * b[k] for k in range(4)]
g2 = [dot(m, xi0) * l[k] + dot(l, xi0) * m[k] for k in range(4)]
print("  |grad F1(xi0)| =", nstr(max(fabs(c) for c in g1), 3), "  |grad F2(xi0)| =",
      nstr(max(fabs(c) for c in g2), 6), "  |F(xi0)| =", nstr(max(fabs(c) for c in F(xi0)), 3))
# tau in l^perp cap a^perp, independent of xi0: solve l.tau = 0, a.tau = 0, xi0.tau = 0, e.tau = 1
M4 = matrix(4, 4)
rhs = matrix([0, 0, 0, 1])
rows = [l, a, xi0, [mpf('0.3'), mpf('-0.2'), mpf('0.7'), mpf('0.1')]]
for i in range(4):
    for k in range(4):
        M4[i, k] = rows[i][k]
tau = lu_solve(M4, rhs)
tau = [tau[k] for k in range(4)]
# is tau real modulo xi0?  the real span of xi0, Re tau, Im tau has dimension 3
S = matrix([[xi0[k] for k in range(4)], [re(t) for t in tau], [im(t) for t in tau]])
sv = svd_r(S, compute_uv=False)
print("  tangent direction tau of the cusp (mod xi0); singular values of (xi0, Re tau, Im tau):",
      [nstr(sv[k], 4) for k in range(3)], "-> the branch is not real")
assert sv[2] > 1e-3
# the cusp: on F2 = 0 near xi0, F1 ~ u^2 + c v^3 with c = -Q2(tau)(b.tau)/(m.xi0)
c3 = -Q2(tau) * dot(b, tau) / dot(m, xi0)
print("  cubic coefficient c of the cusp u^2 + c v^3:", nstr(c3, 6), "(non-zero: an A_2 cusp)")
assert fabs(c3) > 1e-3
# r_B: real vector killing span(xi0, Re tau, Im tau)
M4 = matrix(4, 4)
for k in range(4):
    M4[0, k] = xi0[k]
    M4[1, k] = re(tau[k])
    M4[2, k] = im(tau[k])
    M4[3, k] = [mpf('0.1'), mpf('0.9'), mpf('-0.4'), mpf('0.3')][k]
rB = lu_solve(M4, matrix([0, 0, 0, 1]))
rB = [rB[k] for k in range(4)]
nr = max(fabs(x) for x in rB)
rB = [x / nr for x in rB]
LB = [l, a]
print("  r_B =", [nstr(x, 6) for x in rB])

print("=" * 100)
print("2. Cones with the sign condition for r_B and xi0 not in their span")
cand = []
for n0, v0 in RAYS1.items():
    for n1, v in RAYS2.items():
        s1, s2 = dot(rB, v0), dot(rB, v)
        Vm = matrix([[v0[k], v[k], xi0[k]] for k in range(4)])
        sing = svd_r(Vm, compute_uv=False)[2] < 1e-20      # xi0 in span sigma
        ok = s1 * s2 < 0 and not sing
        print("  cone(%-6s,%-6s): r_B.v = (%s, %s)  %s" % (n0, n1, nstr(s1, 4), nstr(s2, 4),
              "sign condition" if ok else ""))
        if ok:
            cand.append((n0, n1))
assert cand

print("=" * 100)
print("3. Contacts on the cusp near 2 pi i xi0, and exponential points")
# keep the cones whose first-order Re omega is not dominated by one coordinate
cand = [(n0, n1) for (n0, n1) in cand
        if min(fabs(dot(rB, RAYS1[n0])), fabs(dot(rB, RAYS2[n1]))) >
        mpf('0.1') * max(fabs(dot(rB, RAYS1[n0])), fabs(dot(rB, RAYS2[n1])))]
print("  balanced cones used:", cand)
for (n0, n1) in cand[:2]:
    v0, v = RAYS1[n0], RAYS2[n1]
    V = [v0, v]
    LBV = matrix([[dot(LB[i], V[j]) for j in range(2)] for i in range(2)])
    MB = [[sum((LBV ** -1)[i, j] * LB[j][k] for j in range(2)) for k in range(4)] for i in range(2)]
    ImM = [[im(MB[i][k]) for k in range(4)] for i in range(2)]
    # Im(M_B) has rank one (dim R_B = 1), with image the line R(-r_B.v2, r_B.v1); take a generic
    # real eta and flip its sign so that Im(M_B) eta lies in the open negative orthant
    eta = [mpf('0.31'), mpf('-0.74'), mpf('0.52'), mpf('0.17')]
    img = [sum(ImM[i][k] * eta[k] for k in range(4)) for i in range(2)]
    if img[0] > 0:
        eta = [-x for x in eta]
        img = [-x for x in img]
    assert img[0] < 0 and img[1] < 0
    nrm = max(fabs(x) for x in eta)
    eta = [x / nrm for x in eta]
    om1 = [-I2PI * sum(MB[i][k] * eta[k] for k in range(4)) for i in range(2)]
    print("  cone(%s, %s): first-order contact of T_B: Re omega_1 = (%s, %s)" % (
        n0, n1, nstr(re(om1[0]), 6), nstr(re(om1[1]), 6)))
    assert re(om1[0]) < 0 and re(om1[1]) < 0
    print("    %10s %30s %30s %12s" % ("eps", "Re omega (sheet 1) / eps", "Re omega (sheet 2) / eps",
                                       "split/eps^1.5"))
    keep = None
    for eps in [mpf(1) / 2 ** j for j in (10, 13, 16, 19, 22)]:
        theta = [xi0[k] + eps * eta[k] for k in range(4)]

        def eqs(w0, w):
            return F([w0 * v0[k] + w * v[k] + I2PI * theta[k] for k in range(4)])
        roots = []
        for d in ([1, 0], [0, 1], [-1, 0], [0, -1], [1, 1], [1, -1]):
            st = [eps * om1[0] + eps ** mpf(1.5) * d[0], eps * om1[1] + eps ** mpf(1.5) * d[1]]
            try:
                rt = findroot(eqs, st, tol=mpf(10) ** -45, maxsteps=80)
            except Exception:
                continue
            rt = [rt[0], rt[1]]
            if max(fabs(rt[i] - eps * om1[i]) for i in range(2)) < 10 * eps ** mpf(1.25):
                if all(max(fabs(rt[i] - q[i]) for i in range(2)) > 1e-30 for q in roots):
                    roots.append(rt)
        assert len(roots) == 2, len(roots)
        split = max(fabs(roots[0][i] - roots[1][i]) for i in range(2)) / eps ** mpf(1.5)
        print("    %10s %14s %14s  %14s %14s %12s" % (
            nstr(eps, 4), nstr(re(roots[0][0]) / eps, 7), nstr(re(roots[0][1]) / eps, 7),
            nstr(re(roots[1][0]) / eps, 7), nstr(re(roots[1][1]) / eps, 7), nstr(split, 5)))
        for rt in roots:
            assert re(rt[0]) < 0 and re(rt[1]) < 0
        if eps == mpf(1) / 2 ** 10:
            keep = (theta, roots[0])
    # exponential points from the contact at eps = 2^-10, with theta rounded to 2^-16
    theta, rt = keep
    DEN = 2 ** 16
    theta_frac = [Fraction(round(float(t) * DEN), DEN) for t in theta]
    th = [mpf(x.numerator) / x.denominator for x in theta_frac]
    rt = findroot(lambda w0, w: F([w0 * v0[k] + w * v[k] + I2PI * th[k] for k in range(4)]),
                  rt, tol=mpf(10) ** -45)
    w0, w = rt[0], rt[1]
    print("    contact at rational theta (2^-16): omega0 = (%s, %s), Re omega0 < 0: %s" % (
        nstr(w0, 8), nstr(w, 8), re(w0) < 0 and re(w) < 0))
    assert re(w0) < 0 and re(w) < 0
    print("    %13s %10s %9s %9s" % ("K", "|w/K-om0|", "res/K^2", "W defect"))
    # Newton from K*omega0; if that fails, from K*omega0 plus the O(1) correction found at the
    # next larger K (continuation downwards in K: the relative correction is O(1/K))
    rows_out, corr = [], [mpc(0), mpc(0)]
    for K in reversed([DEN * 10 ** j for j in range(2, 7)]):
        k = [int(Fraction(K) * t) for t in theta_frac]

        def y_of(x0, x1):
            hh = logh(n0, n1, exp(x0), exp(x1))
            return [x0 * v0[i] + x1 * v[i] + hh[i] + I2PI * k[i] for i in range(4)]
        try:
            sol = findroot(lambda x0, x1: Phi(y_of(x0, x1)), [K * w0, K * w],
                           tol=mpf(10) ** -40, maxsteps=200)
        except ValueError:       # near the cusp the basin is small: carry the O(1) correction
            sol = findroot(lambda x0, x1: Phi(y_of(x0, x1)),
                           [K * w0 + corr[0], K * w + corr[1]], tol=mpf(10) ** -40, maxsteps=200)
        x = [sol[0], sol[1]]
        corr = [x[0] - K * w0, x[1] - K * w]
        yy = y_of(*x)
        res = max(fabs(c) for c in Phi(yy)) / K ** 2
        dev = max(fabs(x[0] / K - w0), fabs(x[1] / K - w))
        s = [exp(c) for c in yy]
        rows_out.append((K, dev, res, onW(s)))
        assert res < mpf(10) ** -30 and re(x[0]) < 0 and re(x[1]) < 0 and onW(s) < 1e-35
    for (K, dev, res, wd) in reversed(rows_out):
        print("    %13d %10s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(wd, 2)))
print("=" * 100)
print("The tangent cone at xi0 is a double plane, so Lemma TC as stated does not apply; the two")
print("sheets of the cusp each carry a contact near eps*omega_1 (split ~ eps^1.5), with Re omega in")
print("the open negative orthant, and Theorem E_m gives the points.")
