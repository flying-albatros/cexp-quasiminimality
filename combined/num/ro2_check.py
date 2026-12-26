"""Numerical check of Theorem RO_2 (PRODUCTS_SURFACE.md section 2d): the R-orbit chart at a ray of
Trop(W) inside R, when (E) fails at the real points of C with dim R = 2.

Example (n = 4, R = span(e3, e4), real X).
  Phi_1 = y1 (y4 + 0.5 y1) + l1.y + c1,   Phi_2 = y2 (y4 - 0.7 y2) + l2.y + c2.
  C contains C' = R_C = {y1 = y2 = 0}, so C' + R_C = C'.  At xi0 = e4, L(xi0) = (e1*; e2*): the row
  space is rational (s = 2) and lies in R^perp.
W = {s2 = 1 + s1, s4 = a + b s3}: fibred by the lines {s4 = a + b s3} in cosets of T_R, over the
  quotient curve W' = {s2 = 1 + s1}.  L dlog on W is (dlog s1, dlog s2), of rank 1: (E) fails
  at every real point of C', so Theorem GK and Corollary GG do not apply.
Ray rho = e3 of Trop(W), in R: near its boundary curve D = {s3 = 0}, s = (w, 1 + w, u, a + b u).
Contacts: zeta_eta = 2 pi i xi0 + eta e3 lies in C' for every eta; Re zeta_eta = (Re eta) e3.
  The leading system at K zeta_eta + Z is  Z_k + ctil_k(eta) = 0,  with
  ctil_k(eta) = l_k4 + eta l_k3 / (2 pi i),
  so the limit system on D x {eta} is
      log w + ctil_1(eta) = 0,   log(1 + w) + 2 pi i p2 + ctil_2(eta) = 0        (*)
  -- two equations in the two unknowns (w, eta).  A root with Re eta0 < 0 gives, for every
  integer K, an exponential point
      y = (y1, y2, K eta, 2 pi i K + log(a + b u)),  u = e^{K eta},  e^{y2} = 1 + e^{y1},
  with (y1, eta) -> (-ctil_1(eta0), eta0) at rate 1/K and |u| = e^{K Re eta} -> 0.
Controls:
  (b) with l13 = l23 = 0 (ctil constant along e3) the system (*) is overdetermined and has no root.
  (c) (E) fails: the 2x2 matrix L dlog has rank 1 at random points of W.
"""
from mpmath import mp, mpf, mpc, exp, log, pi, findroot, fabs, nstr, re, im, matrix, det, mpmathify
import random

mp.dps = 50
I2PI = 2j * pi
A_W, B_W = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
L1 = [mpf('0.3'), mpf('-0.4'), mpf('0.9'), mpf('0.25')]
L2 = [mpf('-0.2'), mpf('0.5'), mpf('-0.6'), mpf('0.45')]
C1, C2 = mpf('0.35'), mpf('-0.55')


def Phi(y, l1=L1, l2=L2):
    return [y[0] * (y[3] + mpf('0.5') * y[0]) + sum(l1[j] * y[j] for j in range(4)) + C1,
            y[1] * (y[3] - mpf('0.7') * y[1]) + sum(l2[j] * y[j] for j in range(4)) + C2]


def ctil(eta, l1=L1, l2=L2):
    return (l1[3] + eta * l1[2] / I2PI, l2[3] + eta * l2[2] / I2PI)


def limit_roots(l1=L1, l2=L2, p2range=range(-6, 7)):
    roots = []
    for p2 in p2range:
        for sr in (0.5, 1.5, 3.0, 6.0, 10.0):
            for ti in (-6.0, -2.0, 0.0, 2.0, 6.0):
                def F(eta):
                    c = ctil(eta, l1, l2)
                    w = exp(-c[0])
                    return log(1 + w) + I2PI * p2 + c[1]
                try:
                    eta = findroot(F, mpc(-sr, ti), tol=mpf(10) ** (-40), maxsteps=80)
                except Exception:
                    continue
                if fabs(F(eta)) < mpf(10) ** (-30) and re(eta) < -mpf('0.05') and \
                        all(fabs(eta - r[1]) > mpf(10) ** (-10) for r in roots):
                    roots.append((p2, eta))
    return roots


def full_point(K, p2, eta0):
    c = ctil(eta0)
    y1_0 = -c[0]

    def y_of(y1, eta):
        u = exp(K * eta)
        return [y1, log(1 + exp(y1)) + I2PI * p2, K * eta, I2PI * K + log(A_W + B_W * u)]
    sol = findroot(lambda y1, eta: Phi(y_of(y1, eta)), [y1_0, eta0], tol=mpf(10) ** (-40), maxsteps=100)
    y1, eta = sol[0], sol[1]
    y = y_of(y1, eta)
    res = max(fabs(v) for v in Phi(y))
    # exponential point check: e^y on W
    s = [exp(v) for v in y]
    onW = max(fabs(s[1] - (1 + s[0])), fabs(s[3] - (A_W + B_W * s[2])))
    return y1, eta, y, res, onW, fabs(y1 - y1_0) + fabs(eta - eta0)


def main():
    print("=" * 100)
    print("(a) roots of the limit system (*) with Re eta < 0, and the exponential points they give")
    roots = limit_roots()
    print("  found %d roots with Re eta0 < 0 (p2 in -6..6); the first few:" % len(roots))
    for p2, eta in roots[:6]:
        print("    p2 = %3d   eta0 = %s" % (p2, nstr(eta, 12)))
    assert len(roots) >= 3
    for p2, eta0 in roots[:3]:
        print("  root p2 = %d, eta0 = %s:" % (p2, nstr(eta0, 10)))
        print("    %8s %22s %12s %12s %12s %12s" % ("K", "Re y3 = K Re eta", "|u|", "resid", "e^y on W", "K*dev"))
        for K in (10, 30, 100, 300, 1000, 3000, 10000):
            y1, eta, y, res, onW, dev = full_point(K, p2, eta0)
            print("    %8d %22s %12s %12s %12s %12s" % (K, nstr(re(y[2]), 8), nstr(exp(re(y[2])), 3),
                                                       nstr(res, 2), nstr(onW, 2), nstr(K * dev, 5)))
            assert res < mpf(10) ** (-25) and onW < mpf(10) ** (-25)
            assert re(eta) < 0 and K * dev < 500
    print("=" * 100)
    print("(b) control: l13 = l23 = 0, so ctil does not depend on eta; (*) then asks")
    print("    log(1 + e^{-l14}) + 2 pi i p2 + l24 = 0, which fails for every p2:")
    l1b = L1[:2] + [mpf(0), L1[3]]
    l2b = L2[:2] + [mpf(0), L2[3]]
    w = exp(-l1b[3])
    gap = min(fabs(log(1 + w) + I2PI * p2 + l2b[3]) for p2 in range(-50, 51))
    print("    min over |p2| <= 50 of |log(1 + e^{-l14}) + 2 pi i p2 + l24| = %s" % nstr(gap, 8))
    assert gap > mpf('0.1')
    rb = limit_roots(l1b, l2b, range(-3, 4))
    print("    roots found by the same search: %d" % len(rb))
    assert len(rb) == 0
    print("=" * 100)
    print("(c) (E) fails on W: the matrix L dlog = (dlog s1, dlog s2) restricted to T W has rank 1")
    random.seed(1)
    for _ in range(3):
        s1 = mpc(random.uniform(0.2, 2), random.uniform(-1, 1))
        s3 = mpc(random.uniform(0.2, 2), random.uniform(-1, 1))
        # tangent vectors of W at (s1, 1+s1, s3, a+b s3): d/ds1 and d/ds3
        t1 = [1, 1, 0, 0]
        t3 = [0, 0, 1, B_W]
        s = [s1, 1 + s1, s3, A_W + B_W * s3]
        M = matrix([[t1[0] / s[0], t3[0] / s[0]], [t1[1] / s[1], t3[1] / s[1]]])
        print("    at s1 = %s, s3 = %s: det(L dlog) = %s" % (nstr(s1, 4), nstr(s3, 4), nstr(det(M), 3)))
        assert fabs(det(M)) < mpf(10) ** (-40)
    print("=" * 100)
    print("(a): every root with Re eta0 < 0 gives a point for every K tested, converging at rate 1/K, with")
    print("     u = e^{K eta} -> 0 exponentially: the points run into the end of W along the ray e3.")
    print("(b): without the variation of the first-order data along R there is no root.")
    print("(c): Theorem GK's limit system is degenerate here, so the chart is genuinely needed.")


if __name__ == "__main__":
    main()
