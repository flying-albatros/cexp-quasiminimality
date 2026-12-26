"""Proposition UO (PRODUCTS_SURFACE.md, section 2e): a non-curvilinear multiple real component
with unequal orders m1 = 2 < m2 = 3.

n = 4, C' = {y1 = y2 = 0} (S = (y1, y2)), real points xi = (0, 0, xi3, xi4).
    X:  Q1(y1, y2) + l1(y) = x1,      Q1 = y1^2 - 2 y2^2                  (order 2 along C')
        Q2(y1, y2) + P2(y) = x2,      Q2 = y1^3 + y2^3 + y1 y2^2          (order 3 along C')
    W:  1 + s1 + s2 + a s3 + b s4 = 0,  1 + 2 s1 + 3 s2 + c s3 + d s4 = 0  (a generic plane),
        with the regular end at the corner s1 = s2 = 0 of the cone (e1, e2), N_sigma = I.
Prediction (theta = 1 - 1/m2 = 2/3): (y1, y2) = 2 pi i K^theta (W0 + o(1)), with W0 = r0 lambda1,
lambda1 = (sqrt 2, 1) a simple root line of Q1, r0^3 Q2(lambda1) = -c2/(2 pi i) and
Im W0 in the open positive quadrant, so that s1, s2 = e^{y1}, e^{y2} are exponentially small.
"""
from mpmath import mp, mpc, mpf, sqrt, exp, log, pi, findroot, nstr, fabs, im, re, matrix

mp.dps = 60
I2PI = 2j * pi
a, b, c, d = mpc('0.7', '0.2'), mpc('-0.4', '0.5'), mpc('0.3', '-0.6'), mpc('0.9', '0.1')
l1 = [mpc('0.2', '0.1'), mpc('-0.3', '0.2'), mpc('0.5', '-0.1'), mpc('0.4', '0.3')]
x1, x2 = mpc('0.3', '-0.2'), mpc('-0.1', '0.4')
P2c = {(2, 2): mpc('0.6', '0.1'), (3, 3): mpc('0.5', '-0.2'), (2, 3): mpc('-0.3', '0.4'),
       (0, 2): mpc('0.2', '0.3'), (1, 3): mpc('-0.1', '0.2'), (0, 0): mpc('0.1', '0.1')}


def Q1(y1, y2):
    return y1 ** 2 - 2 * y2 ** 2


def Q2(y1, y2):
    return y1 ** 3 + y2 ** 3 + y1 * y2 ** 2


def P2(y):
    return sum(v * y[i] * y[j] for (i, j), v in P2c.items())


def s34(s1, s2):
    """The regular end: solve the two linear equations of W for (s3, s4)."""
    r1, r2 = -(1 + s1 + s2), -(1 + 2 * s1 + 3 * s2)
    det = a * d - b * c
    return (r1 * d - b * r2) / det, (a * r2 - c * r1) / det


S30, S40 = s34(0, 0)


def ys(y1, y2, p3, p4):
    s3, s4 = s34(exp(y1), exp(y2))
    return [y1, y2, I2PI * p3 + log(s3), I2PI * p4 + log(s4)]


def eqs(y1, y2, p3, p4, K):
    y = ys(y1, y2, p3, p4)
    th = mpf(2) / 3
    e1 = (Q1(y[0], y[1]) + sum(l1[i] * y[i] for i in range(4)) - x1) / ((I2PI) ** 2 * K ** (2 - 2 * th))
    e2 = (Q2(y[0], y[1]) + P2(y) - x2) / ((I2PI) ** 3 * K ** 2)
    return [e1, e2]


xi = (mpf(0), mpf(0), mpf(1), mpf(2))
c2 = P2([mpc(0), mpc(0), xi[2], xi[3]])          # Phi_{2,2}(xi)
lam = (sqrt(2), mpf(1))
cands = []
for j in range(3):
    r = (-c2 / (I2PI * Q2(*lam))) ** (mpf(1) / 3) * exp(I2PI * j / 3)
    W0 = (r * lam[0], r * lam[1])
    cands.append((j, W0))
print("c2 =", nstr(c2, 6), "  candidates W0 = r0*lambda1:")
for j, W0 in cands:
    print("   j=%d  W0 = (%s, %s)  Im in open quadrant: %s" % (j, nstr(W0[0], 6), nstr(W0[1], 6),
          im(W0[0]) > 0 and im(W0[1]) > 0))
good = [W0 for j, W0 in cands if im(W0[0]) > 0 and im(W0[1]) > 0]
W0 = good[0]
print("%10s %24s %24s %12s %12s %12s" % ("K", "W1 = y1/(2 pi i K^th)", "W2", "|W - W0|",
                                          "log10|s1|", "resid"))
for e in [3, 4, 5, 6, 8, 10, 12]:
    K = mpf(10) ** e
    p3, p4 = K * xi[2], K * xi[3]
    th = mpf(2) / 3
    sc = I2PI * K ** th
    y0 = [sc * W0[0], sc * W0[1]]
    sol = findroot(lambda u, v: eqs(u, v, p3, p4, K), y0, tol=mpf(10) ** -45, maxsteps=80)
    y1, y2 = sol[0], sol[1]
    W = (y1 / sc, y2 / sc)
    r = max(fabs(v) for v in eqs(y1, y2, p3, p4, K))
    y = ys(y1, y2, p3, p4)
    # check e^y on W
    s = [exp(v) for v in y]
    onW = max(fabs(1 + s[0] + s[1] + a * s[2] + b * s[3]), fabs(1 + 2 * s[0] + 3 * s[1] + c * s[2] + d * s[3]))
    print("%10s %24s %24s %12s %12s %12s  e^y on W: %s" % ("1e%d" % e, nstr(W[0], 8), nstr(W[1], 8),
          nstr(fabs(W[0] - W0[0]) + fabs(W[1] - W0[1]), 3), nstr(re(y1) / log(mpf(10)), 6),
          nstr(r, 3), nstr(onW, 3)))
