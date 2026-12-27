"""Numerical check for Theorem LS_W (PRODUCTS_SURFACE.md section 2h): the log-scale chart at a wall
corner.  At a ray contact whose boundary row is rational, Corollary FK1 needs the character
chi = s^q to take the coincidence value w* = e^{-c'} on the boundary curve of the ray.  When it
omits w*, w* is its limit at a corner of that curve, over a cone sigma in q^perp, and the
exponential points run into that corner at the log scale: |u1|^k ~ |P|/K.

Setting (n = 4).  q = (0, 0, 1, -1), H = q^perp (x) C, rational.
    X = { (y3 - y4 + c0) l1(y) = 1,  y.A y + lam.y + c2 = 0 },   c0 = log B2,
so C = C' u C'', C' = H cap {Q = 0} (no real points: Im A > 0 on q^perp), and along the end of X
over C', q.y = -c0 + 1/l1(y) -> -c0: c' = c0 is constant on C'.  X is free.
W = C1 x C2, C1 = {s2 = A1 + B1 s1}, C2 = {s4 = A2 + B2 s3}.  q vanishes on e1, e2, -e1-e2 and
on -e3-e4, and is +1, -1 on e3, e4: each maximal cone lies on one side of q^perp (Lemma W7(b)),
and the cones cone(v, -e3-e4) lie in it.
Checks:
  1. C' has no real points; a contact zeta0 on the ray e1; (b): L e1 != 0; the boundary row is q,
     c' = c0, w* = 1/B2.
  2. FK1 fails: on Gamma_e1 = C2, chi = s3/s4 = s3/(A2 + B2 s3) omits 1/B2 (its value at the
     puncture s3 = oo, over the cone sigma = cone(e1, -e3-e4) in q^perp).
  3. Theorem LS_W: near the corner, s = u0^e1 u1^(-e3-e4) t2^e2 t3^e3 with t2 = A1 + B1 u0,
     t3 = (1 - A2 u1)/B2, so chi = w*(1 - A2 u1): beta = -A2, k = 1.  The l-row gives
     u1 ~ -1/(A2 K l1(zeta0)).  Exponential points for K = 10^3 ... 10^9, with e^y -> the corner.
"""
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, nint)
import random

mp.dps = 50
I2PI = 2j * pi
rnd = random.Random(11)
Q_ = [mpf(0), mpf(0), mpf(1), mpf(-1)]
AR = matrix([[mpf('0.7'), mpf('0.2'), mpf('-0.4'), mpf('0.1')],
             [mpf('0.2'), mpf('-0.5'), mpf('0.3'), mpf('0.6')],
             [mpf('-0.4'), mpf('0.3'), mpf('0.9'), mpf('-0.2')],
             [mpf('0.1'), mpf('0.6'), mpf('-0.2'), mpf('-0.8')]])
AI = matrix([[mpf('1.0'), mpf('0.1'), mpf('0.2'), mpf('0')],
             [mpf('0.1'), mpf('1.2'), mpf('-0.1'), mpf('0.3')],
             [mpf('0.2'), mpf('-0.1'), mpf('0.8'), mpf('0.1')],
             [mpf('0'), mpf('0.3'), mpf('0.1'), mpf('1.1')]])
A = matrix(4, 4)
for a in range(4):
    for b in range(4):
        A[a, b] = mpc(AR[a, b], AI[a, b])
L1 = [mpc('0.4', '0.3'), mpc('-0.2', '0.5'), mpc('0.6', '-0.1'), mpc('0.1', '0.7')]
LAM = [mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')]
C2c = mpc('-0.15', '0.3')
A1c, B1c = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2c, B2c = mpc('0.5', '-0.7'), mpc('1.1', '0.2')
C0 = log(B2c)


def dot(u, v):
    return sum(u[i] * v[i] for i in range(4))


def Qf(y):
    return sum(y[a] * A[a, b] * y[b] for a in range(4) for b in range(4))


def Phi(y):
    return [(y[2] - y[3] + C0) * dot(L1, y) - 1, Qf(y) + dot(LAM, y) + C2c]


print("=" * 100)
# 1. no real points of C' (Im Q > 0 on q^perp), and a contact on e1
mn = mpf(10)
for _ in range(3000):
    x = [mpf(rnd.gauss(0, 1)) for _ in range(3)]
    v = [x[0], x[1], x[2], x[2]]
    nv = fabs(sum(t * t for t in v)) ** 0.5
    mn = min(mn, im(Qf([t / nv for t in v])))
print("1. Im Q >= %s on the unit sphere of q^perp (sampled): C' = H cap {Q = 0} has no real points"
      % nstr(mn, 3))
assert mn > 0


def contact(y1, start):
    def eqs(b, c):
        z = [-1 + 1j * y1, 1j * b, 1j * c, 1j * c]
        qq = Qf(z)
        return [re(qq), im(qq)]
    s = findroot(eqs, [mpf(start[0]), mpf(start[1])], tol=mpf(10) ** -45)
    return [-1 + 1j * y1, 1j * s[0], 1j * s[1], 1j * s[1]]


z0 = None
for y1 in [mpf(x) / 4 for x in range(-8, 9)]:
    for st in [(a, b) for a in (-2, -1, -0.5, 0.5, 1, 2) for b in (-2, -1, -0.5, 0.5, 1, 2)]:
        try:
            z0 = contact(y1, st)
            break
        except Exception:
            continue
    if z0 is not None:
        break
assert z0 is not None
print("   contact on the ray e1: zeta0 = (%s, %s, %s, %s), Q(zeta0) = %s" % (
    tuple(nstr(t, 6) for t in z0) + (nstr(fabs(Qf(z0)), 2),)))
l1z = dot(L1, z0)
gQ = [2 * sum(A[a, b] * z0[b] for b in range(4)) for a in range(4)]
print("   L = (l1(zeta0) q ; grad Q): L e1 = (0, %s) != 0 [(b)]; l1(zeta0) = %s" % (
    nstr(gQ[0], 5), nstr(l1z, 5)))
assert fabs(gQ[0]) > 1e-3
print("   the row with l L = q is l = (1/l1(zeta0), 0); c' = l.(c0 l1(zeta0), lam.zeta0) = c0;"
      " w* = e^{-c0} = 1/B2 = %s" % nstr(1 / B2c, 6))
# 2. FK1 fails
print("2. On Gamma_e1 = C2, chi = s3/(A2 + B2 s3) is a Moebius map of s3 in C* - {-A2/B2}; it omits"
      " 0, oo and 1/B2 (its limit as s3 -> oo, over cone(e1, -e3-e4) in q^perp): FK1's exception")
# 3. the chart
th = [im(z0[r]) / (2 * pi) for r in range(4)]
om0 = z0[0]
beta = -A2c
print("3. Corner chart: t3 = (1 - A2 u1)/B2, chi = w*(1 - A2 u1), beta = %s, k = 1; prediction"
      " u1 ~ -1/(A2 K l1(zeta0))" % nstr(beta, 4))
print("    %12s %22s %22s %11s %12s %10s %10s" % ("K", "u1", "u1 K A2 l1(zeta0)", "|w0/K-om0|",
                                                  "residual", "W defect", "|s3/s4-w*|"))
for j in range(7):
    K = 10 ** (3 + j)
    k2 = int(nint(K * th[1]))
    m1 = int(nint(-K * th[3]))

    def yv(w0, u1):
        w1 = log(u1) + I2PI * m1
        t3 = (1 - A2c * u1) / B2c
        return [w0, log(A1c + B1c * exp(w0)) + I2PI * k2, -w1 + log(t3), -w1]
    u1g = -1 / (A2c * K * l1z)
    sol = findroot(lambda w0, u1: [Phi(yv(w0, u1))[0], Phi(yv(w0, u1))[1] / K],
                   [K * om0, u1g], tol=mpf(10) ** -40, maxsteps=300)
    w0, u1 = sol[0], sol[1]
    y = yv(w0, u1)
    ph = Phi(y)
    res = max(fabs(ph[0]) / K, fabs(ph[1]) / K ** 2)
    sv = [exp(t) for t in y]
    dW = max(fabs(sv[1] - (A1c + B1c * sv[0])) / (fabs(sv[1]) + fabs(A1c)),
             fabs(sv[3] - (A2c + B2c * sv[2])) / (fabs(sv[3]) + fabs(A2c)))
    print("    %12d %22s %22s %11s %12s %10s %10s" % (
        K, nstr(u1, 4), nstr(u1 * K * A2c * l1z, 6), nstr(fabs(w0 / K - om0), 3), nstr(res, 2),
        nstr(dW, 2), nstr(fabs(sv[2] / sv[3] - 1 / B2c), 3)))
    assert re(w0) < 0 and res < 1e-35 and dW < 1e-30
    assert fabs(u1 * K * A2c * l1z + 1) < 20.0 * log(K) / K
print("=" * 100)
print("At the rational wall exception of Corollary FK1 (the coincidence value omitted on the")
print("boundary curve), the exponential points run into the corner where the value is attained,")
print("with |u1| ~ 1/K: the log-scale chart of Theorem LS_W.")
