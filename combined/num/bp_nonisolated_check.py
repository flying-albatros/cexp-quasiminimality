"""Theorem BP (BRANCHES_M.md section 2) on a branch whose weighted initial system has NO isolated root.

n = 4, C' = {y1 = y2 = 0}, S = (y1, y2), real points xi = (0, 0, xi3, xi4).
  X:  Phi1 = y1^2 + l1(y) + k1,
      Phi2 = y1 y2 y3 + y2^3 + b(y),          b a generic quadratic form plus constants.
  C = Z(y1^2, y1 y2 y3 + y2^3) = C' with multiplicity 6 (2 * i(y1^2, y2) + i(y1^2, y1 y3 + y2^2)).
  Branches at 2 pi i K xi (Lemma BI): y1 = e1 (-l1(y))^(1/2) (1 + o(1)), and either
    (a) y2 ~ -b/(y1 y3) = O(K^(1/2))   (weight 1/2, one sheet with k = 2), or
    (b) y2 = e2 (-y1 y3)^(1/2) (1 + o(1)) = O(K^(3/4))   (weight 3/4, one sheet with k = 4),
  e1, e2 = +-1, so that sum k_D e_D = 2 + 4 = 6 = m_C'.
  The weighted initial system of Proposition NP at alpha = 3/4 is I(3/4) = (W1^2, xi3 W1 W2): its
  roots form the whole line {W1 = 0}, so neither Proposition NP nor Theorem E++_2 applies.
  The branch (b) has leading vector proportional to (0, 1) (on that line).
  W = {s : s^(A^-1) in W0}, W0 a generic plane with a regular corner at s1' = s2' = 0, and
  A = (v1, v2, e3, e4), v1 = e1 + e2, v2 = -e1. In z = A^-1 y: z1 = y2, z2 = y2 - y1, (z3, z4) =
  (y3, y4). N_sigma = [[1, -1], [1, 0]], N_sigma^-1 (0, 1) = (1, 1).
Prediction of Theorem BP: on a branch (b) with Re(y2 lead) < 0, there is an exponential point for
every lattice point p = (p3, p4) = K xi, with
  Re z / K^(3/4) = (r, r) + O(K^(-1/4)),   r := Re(y2 lead)/K^(3/4) (independent of K),
so both end coordinates s1' = e^(z1), s2' = e^(z2) are of size exp(-|r| K^(3/4)).
"""
from mpmath import mp, mpc, mpf, sqrt, exp, log, pi, findroot, nstr, re, im, matrix

mp.dps = 60
I2PI = 2j * pi
a, b, c, d = mpc('0.7', '0.2'), mpc('-0.4', '0.5'), mpc('0.3', '-0.6'), mpc('0.9', '0.1')
L1 = [mpc('0.2', '0.1'), mpc('-0.3', '0.2'), mpc('0.5', '-0.1'), mpc('0.4', '0.3')]
k1 = mpc('0.3', '-0.2')
Bq = {(0, 0): mpc('0.2', '0.1'), (1, 1): mpc('-0.1', '0.3'), (2, 2): mpc('0.6', '0.1'),
      (3, 3): mpc('0.5', '-0.2'), (2, 3): mpc('-0.3', '0.4'), (0, 2): mpc('0.2', '0.3'),
      (1, 3): mpc('-0.1', '0.2'), (0, 1): mpc('0.15', '-0.05')}
k2 = mpc('0.1', '0.1')


def bq(y):
    return sum(v * y[i] * y[j] for (i, j), v in Bq.items()) + k2


def s34(s1, s2):
    r1, r2 = -(1 + s1 + s2), -(1 + 2 * s1 + 3 * s2)
    dt = a * d - b * c
    return (r1 * d - b * r2) / dt, (a * r2 - c * r1) / dt


def ys(z1, z2, p3, p4):
    s3, s4 = s34(exp(z1), exp(z2))
    z3, z4 = I2PI * p3 + log(s3), I2PI * p4 + log(s4)
    return [z1 - z2, z1, z3, z4]                    # y = A z


def eqs(z1, z2, p3, p4, K):
    y = ys(z1, z2, p3, p4)
    e1 = (y[0] ** 2 + sum(L1[i] * y[i] for i in range(4)) + k1) / K
    e2 = (y[0] * y[1] * y[2] + y[1] ** 3 + bq(y)) / K ** mpf(2.25)
    return [e1, e2]


xi = (mpf(0), mpf(0), mpf(1), mpf(2))
lxi = L1[2] * xi[2] + L1[3] * xi[3]
print("I(3/4) = (W1^2, xi3 W1 W2); at a root (0, w2) its Jacobian is [[0, 0], [xi3 w2, 0]]:")
w2 = mpf(1)
Jm = matrix([[2 * 0, 0], [xi[2] * w2, xi[2] * 0]])
print("   at (0, 1): Jacobian rows %s, %s; det = %s; rank 1 < 2, and the root set {W1 = 0} is a"
      " line: no root is isolated." % ([nstr(Jm[0, j], 3) for j in range(2)],
                                         [nstr(Jm[1, j], 3) for j in range(2)], nstr(mp.det(Jm), 3)))
print("\nPredicted leading terms (per unit K^(1/2) for y1, K^(3/4) for y2):")
leads = []
for e1 in (1, -1):
    y1l = e1 * sqrt(-I2PI * lxi)
    for e2 in (1, -1):
        y2l = e2 * sqrt(-y1l * I2PI * xi[2])
        leads.append((e1, e2, y1l, y2l))
        print("   e1=%+d e2=%+d: y1/K^(1/2) -> %s, y2/K^(3/4) -> %s, r = Re = %s" %
              (e1, e2, nstr(y1l, 8), nstr(y2l, 8), nstr(re(y2l), 8)))
good = [t for t in leads if re(t[3]) < 0]
print("\n%3s %3s %7s %22s %22s %12s %12s %9s" % ("e1", "e2", "K", "Re z1/K^(3/4)", "Re z2/K^(3/4)",
      "dev*K^(1/4)", "y2/(-y1y3)^.5", "resid"))
for (e1, e2, y1l, y2l) in good:
    r = re(y2l)
    for e in [4, 6, 8, 10, 12, 16]:
        K = mpf(10) ** e
        p3, p4 = K * xi[2], K * xi[3]
        y1 = y1l * sqrt(K)
        y2 = y2l * K ** mpf(0.75)
        start = [y2, y2 - y1]
        sol = findroot(lambda u, v: eqs(u, v, p3, p4, K), start, tol=mpf(10) ** -40, maxsteps=200)
        z1, z2 = sol[0], sol[1]
        y = ys(z1, z2, p3, p4)
        res = max(abs(q) for q in eqs(z1, z2, p3, p4, K))
        dev = max(abs(re(z1) / K ** mpf(0.75) - r), abs(re(z2) / K ** mpf(0.75) - r))
        ratio = y[1] / (e2 * sqrt(-y[0] * y[2]))
        print("%+3d %+3d %7s %22s %22s %12s %12s %9s" % (e1, e2, "1e%d" % e,
              nstr(re(z1) / K ** mpf(0.75), 12), nstr(re(z2) / K ** mpf(0.75), 12), nstr(dev * K ** 0.25, 5),
              nstr(abs(ratio), 8), nstr(res, 2)))
    print("     prediction r = %s for both coordinates" % nstr(r, 12))
