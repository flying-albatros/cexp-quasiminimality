"""Numerical check for Lemma E2tau-ray (PRODUCTS_SURFACE.md section 2a): when the leading direction
nu_k of Lemma E2tau+ lies on the image pi_T(rho) of a ray rho, the contacts at the cones at rho
approach the ray, and the next order decides.  With nu_k = c w0 (w0 = pi_T(v_rho)) and
    mu := Im g_{k+1}(p) + 2 Re g_2(p, Lambda nu_k),   Lambda nu_k := c v_rho - nu_k in T_R,
the transverse part of Re zeta mod T_R is -2 pi alpha^(k+1) mu_perp.  With b_sigma the
pi_T(v)-coordinate of mu in the basis (w0, pi_T(v)), the contacts near 2 pi i xi0 at
sigma = cone(v_rho, v) have Re omega ~ -2 pi (alpha^k c, alpha^(k+1) b_sigma): in the open negative
orthant (contacts near 2 pi i xi0) or the open positive one (their negatives, contacts near
-2 pi i xi0) for the sign of alpha with sign(alpha^k c) = sign(alpha^(k+1) b_sigma).  So every cone
at rho with span sigma cap T_R = 0 gets contacts as soon as mu is not on the line R w0.

Setting: as in num/e2tauplus_check.py with k = 3, but the normal basis n1, n2 is chosen so that
nu_3 = c pi_T(e1) exactly (rho = the ray e1 of W = C1 x C2).
Checks:
  1. nu_3 lies on pi_T(e1): at the three cones at e1 its second coordinate vanishes.
  2. At those cones: Re omega_2 / (-2 pi alpha^4 b_sigma) -> 1, and the sign law for contacts near
     2 pi i xi0 (negative orthant) and near -2 pi i xi0 (positive orthant, by zeta -> -zeta).
  3. All three cones at e1 get contacts; exponential points at one of them.
"""
import random
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, sqrt,
                    lu_solve)

mp.dps = 60
I2PI = 2j * pi
rnd = random.Random(17)


def rc(s=1.0):
    return mpc(rnd.uniform(-s, s), rnd.uniform(-s, s))


def rr(s=1.0):
    return mpf(rnd.uniform(-s, s))


# M_i in adapted coordinates (k = 3), as in e2tauplus_check.py
Ms = []
for i in range(2):
    M = matrix(4, 4)
    M[0, 2] = M[2, 0] = rr() + 1.5 * (i == 0)
    M[0, 3] = M[3, 0] = rr() + 1.5 * (i == 1)
    M[1, 1] = rr()
    M[1, 2] = M[2, 1] = rc()
    M[1, 3] = M[3, 1] = rc()
    for (a, b) in [(2, 2), (2, 3), (3, 3)]:
        M[a, b] = M[b, a] = rc()
    Ms.append(M)
LN = matrix([[2 * Ms[i][0, 2], 2 * Ms[i][0, 3]] for i in range(2)])


def Bc(x, y):
    return matrix([(matrix(x).T * Ms[i] * matrix(y))[0] for i in range(2)])


def gN(v):            # N-part (adapted) -> 4-vector
    return [0, 0, v[0], v[1]]


e2 = [0, 1, 0, 0]
g2 = lu_solve(LN, -Bc(e2, e2))
g3 = lu_solve(LN, -2 * Bc(e2, gN(g2)))
g4 = lu_solve(LN, -2 * Bc(e2, gN(g3)) - Bc(gN(g2), gN(g2)))
nu = [im(g3[0]), im(g3[1])]
assert max(fabs(im(g2[0])), fabs(im(g2[1]))) < 1e-40

# adapted basis: xi0, p fixed; n1 fixed; n2 chosen so that nu[0] n1 + nu[1] n2 = c e1 + a xi0 + b p
xi0 = [mpf(1), mpf(2), mpf(1), mpf(1)]
pv = [mpf(2), mpf(-1), mpf('0.5'), mpf('-1.5')]
n1 = [mpf('0.3'), mpf(1), mpf(-2), mpf('0.4')]
c_, a_, b_ = mpf('0.9'), mpf('0.2'), mpf('-0.3')
e1 = [mpf(1), 0, 0, 0]
n2 = [(c_ * e1[r] + a_ * xi0[r] + b_ * pv[r] - nu[0] * n1[r]) / nu[1] for r in range(4)]
B = matrix([[xi0[r], pv[r], n1[r], n2[r]] for r in range(4)])
Binv = B ** -1


def F(y):
    cvec = Binv * matrix(y)
    return [(cvec.T * Ms[i] * cvec)[0] for i in range(2)]


nuk = [nu[0] * n1[r] + nu[1] * n2[r] for r in range(4)]        # = c e1 + a xi0 + b p
# Lambda nu = c e1 - nuk, in T_R; adapted coordinates (l1, l2, 0, 0)
lam = Binv * matrix([c_ * e1[r] - nuk[r] for r in range(4)])
assert fabs(lam[2]) < 1e-40 and fabs(lam[3]) < 1e-40
lam_ad = [lam[0], lam[1], 0, 0]
g2pl = lu_solve(LN, -Bc(e2, lam_ad))                            # g_2(p, Lambda nu)
mu_ad = [im(g4[q]) + 2 * re(g2pl[q]) for q in range(2)]
mu = [mu_ad[0] * n1[r] + mu_ad[1] * n2[r] for r in range(4)]   # representative in span(n1, n2)
print("=" * 100)
print("1. nu_3 = c e1 + a xi0 + b p with c = %s: nu_3 lies on pi_T(e1)" % nstr(c_, 3))
RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}
u = [rr() for _ in range(4)]
good = []
print("2. The cones at e1 (v1 = e1): coords(nu_3), b_sigma, Re omega_2/(-2 pi alpha^4 b) - 1 at"
      " tau = +-2^-10, +-2^-12; contacts")
for n1n, vb in RAYS2.items():
    V = [[mpf(x) for x in RAYS1["e1"]], [mpf(x) for x in vb]]
    Mx = matrix([[V[0][r], V[1][r], xi0[r], pv[r]] for r in range(4)])
    cn = lu_solve(Mx, matrix(nuk))
    cm = lu_solve(Mx, matrix(mu))
    bs = cm[1]
    rats, cont, contm = [], [], []
    for tau in [mpf(2) ** -10, -mpf(2) ** -10, mpf(2) ** -12, -mpf(2) ** -12]:
        th = [xi0[r] + tau * u[r] for r in range(4)]
        om = findroot(lambda a, b: F([a * V[0][r] + b * V[1][r] + I2PI * th[r] for r in range(4)]),
                      [mpc(0), mpc(0)], tol=mpf(10) ** -55)
        al = lu_solve(Mx, matrix([th[r] - xi0[r] for r in range(4)]))[3]
        rats.append(fabs(re(om[1]) / (-2 * pi * al ** 4 * bs) - 1))
        cont.append(re(om[0]) < 0 and re(om[1]) < 0)
        contm.append(re(om[0]) > 0 and re(om[1]) > 0)
    # near 2 pi i xi0: alpha^3 c > 0 and alpha^4 b > 0; near -2 pi i xi0: both < 0
    pred_p = any((s * c_ > 0) and (bs > 0) for s in (1, -1))
    pred_m = any((s * c_ < 0) and (bs < 0) for s in (1, -1))
    print("  cone(e1, %-6s): coords(nu) = (%s, %s), b = %s;  %s;  near +: %s (%s), near -: %s (%s)"
          % (n1n, nstr(cn[0], 4), nstr(cn[1], 3), nstr(bs, 4), ", ".join(nstr(x, 3) for x in rats),
             "yes" if any(cont) else "no", "pred. yes" if pred_p else "pred. no",
             "yes" if any(contm) else "no", "pred. yes" if pred_m else "pred. no"))
    assert fabs(cn[1]) < 1e-40 and rats[2] < rats[0] and rats[3] < rats[1] and rats[3] < 0.05
    assert any(cont) == pred_p and any(contm) == pred_m and (any(cont) or any(contm))
    if any(cont):
        good.append((n1n, V, [t for t, ok in zip([mpf(2) ** -10, -mpf(2) ** -10], cont[:2]) if ok]))
assert good
print("  the other six cones, for comparison (nu_3 in relint pi_T(sigma)?):")
for n0, va in RAYS1.items():
    if n0 == "e1":
        continue
    for n1n, vb in RAYS2.items():
        V = [[mpf(x) for x in va], [mpf(x) for x in vb]]
        Mx = matrix([[V[0][r], V[1][r], xi0[r], pv[r]] for r in range(4)])
        cn = lu_solve(Mx, matrix(nuk))
        print("    cone(%s, %s): coords(nu_3) = (%s, %s)" % (n0, n1n, nstr(cn[0], 4), nstr(cn[1], 4)))
print("=" * 100)
n1n, V, taus = good[0]
Mx = matrix([[V[0][r], V[1][r], xi0[r], pv[r]] for r in range(4)])
tau = taus[0] * 2 ** 5
om_c = [mpc(0), mpc(0)]
for j in range(1, 41):
    thj = [xi0[r] + tau * j / 40 * u[r] for r in range(4)]
    om_c = findroot(lambda a, b: F([a * V[0][r] + b * V[1][r] + I2PI * thj[r] for r in range(4)]),
                    om_c, tol=mpf(10) ** -55)
    om_c = [om_c[0], om_c[1]]
DEN = 2 ** 12
thf = [Fraction(round(float(xi0[r] + tau * u[r]) * DEN), DEN) for r in range(4)]
th = [mpf(x.numerator) / x.denominator for x in thf]
om0 = findroot(lambda a, b: F([a * V[0][r] + b * V[1][r] + I2PI * th[r] for r in range(4)]), om_c,
               tol=mpf(10) ** -55)
om0 = [om0[0], om0[1]]
print("3. Exponential points at cone(e1, %s): theta rounded to 2^-12, omega0 = (%s, %s)" % (
    n1n, nstr(om0[0], 6), nstr(om0[1], 6)))
assert re(om0[0]) < 0 and re(om0[1]) < 0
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


def Phi(y):
    f = F(y)
    return [f[i] + sum(LIN[i][r] * y[r] for r in range(4)) + CON[i] for i in range(2)]


Kmin = int(40 / min(-re(om0[0]), -re(om0[1]))) + 1
print("    %14s %11s %9s %9s" % ("K", "|w/K-om0|", "res/K^2", "W defect"))
for j in range(5):
    K = DEN * 10 ** (len(str(Kmin // DEN)) + j)
    kk = [int(Fraction(K) * t) for t in thf]

    def y_of(a, b2):
        t1, t2 = exp(a), exp(b2)
        h = [mpc(0), lg(A1 + B1 * t1, A1)]
        g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
             "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[n1n]
        hh = h + g
        return [a * V[0][i] + b2 * V[1][i] + hh[i] + I2PI * kk[i] for i in range(4)]
    sol = findroot(lambda a, b2: Phi(y_of(a, b2)), [K * om0[0], K * om0[1]], tol=mpf(10) ** -50,
                   maxsteps=200)
    x = [sol[0], sol[1]]
    yy = y_of(*x)
    res = max(fabs(c) for c in Phi(yy)) / K ** 2
    dev = max(fabs(x[0] / K - om0[0]), fabs(x[1] / K - om0[1]))
    print("    %14d %11s %9s %9s" % (K, nstr(dev, 3), nstr(res, 2), nstr(onW([exp(c) for c in yy]),
                                                                           2)))
    assert res < mpf(10) ** -40 and re(x[0]) < 0 and re(x[1]) < 0
print("=" * 100)
print("With nu_3 on the image of the ray e1, the next order (mu) puts the contacts of each cone at")
print("e1 on one side, as predicted: every cone at e1 gets contacts, near 2 pi i xi0 or -2 pi i xi0,")
print("and exponential points follow.")
