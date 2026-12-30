"""Proposition LSB with a fractional drift (BRANCHES_M.md sections 5, 6): the corner chart of Theorem
LS2c on a branch at a DOUBLE root of g (the blind case of Corollary KS2 at a multiple root).

n = 4.  X:  Phi1 = y3 (y1 - w0)^2 + c0,            F1 = y1^2 y3 = S^2 T, S = y1, T = y3, m = 2,
            Phi2 = y2 y4 - sqrt2 y3^2 + l(y) + c,   F2 = y2 y4 - sqrt2 y3^2.
  C' = {y1 = 0, y2 y4 = sqrt2 y3^2}, multiplicity 2 in C, real, in the rational hyperplane e1^perp,
  not a plane. At xi0 = (0, sqrt2, 1, 1): l1 = e1, l2 = grad F2 = (0, 1, -2 sqrt2, sqrt2); the row
  space meets Q^4 in Q e1, so s = 1 with q = e1 and a = 1 (q not in C grad F2).
  g_xi(w) = xi3 (w - w0)^2: a DOUBLE root w0 (mu = 2); n0 = P_3(v0) = c0 != 0. Lemma KSB(c):
  the two branches at w0 form one sheet with k = 2, and y1 - w0 = +-(-c0/y3)^(1/2) (here exactly),
  so the first coincidence exponent is e1 = 1/2 with M_b = +-(-c0/(2 pi i xi3))^(1/2) != 0.
  W = {s1 = e^{w0}(1 + s3), s2 = 1 + s3 + s4}: chi = s1 omits w* = e^{w0} (s1 = e^{w0} iff s3 = 0);
  coincidence curve D = {s3 = 0} over v_rho = e3, chi - w* = w* u1 (k = 1). Corner with
  D' = {s2 = 0} over v_rho' = e2 (k' = 0): (u1, u2) = (s3, s2), s = (e^{w0}(1 + u1), u2, u1,
  u2 - 1 - u1) = u1^{e3} u2^{e2} h(u), h(0) = (e^{w0}, 1, 1, -1).
  lambda = l2.e3 = -2 sqrt2, lambda' = l2.e2 = 1, zeta = -2 sqrt2, Lambda = k - k' zeta = 1;
  (CC) holds: Re(1/Lambda) = 1 > 0, Re(zeta/Lambda) = -2 sqrt2 < 0 (the sign condition).
Prediction (Proposition LSB, corner, e1 = 1/2 < 1, M_b constant): for EVERY p with p1 = 0 and
|p - K xi0| bounded there is an exponential point, for each of the two branches, with
  (Re log u1, Re log u2) = (1/2) log K (-1, -2 sqrt2) + O(1) = (-(1/2) log K, -sqrt2 log K) + O(1).
Without the drift (e1 = 1, as at a simple root) the rate would be (-log K, -2 sqrt2 log K).
"""
from mpmath import mp, mpc, mpf, sqrt, exp, log, pi, findroot, nstr, re, im, nint

mp.dps = 50
I2PI = 2j * pi
w0 = mpf('0.3')
c0 = mpc('0.7', '-0.2')
Ll = [mpc('0.2', '0.1'), mpc('-0.3', '0.2'), mpc('0.5', '-0.1'), mpc('0.4', '0.3')]
cc = mpc('0.25', '0.15')
r2 = sqrt(2)


def ys(L1, L2, p):
    u1, u2 = exp(L1), exp(L2)
    return [w0 + log(1 + u1), I2PI * p[1] + L2, I2PI * p[2] + L1, I2PI * p[3] + log(u2 - 1 - u1)]


def eqs(L1, L2, p, K):
    y = ys(L1, L2, p)
    e1 = y[2] * (y[0] - w0) ** 2 + c0                  # Phi1 itself (it is O(1) on the branch)
    e2 = (y[1] * y[3] - r2 * y[2] ** 2 + sum(Ll[i] * y[i] for i in range(4)) + cc) / (I2PI * K)
    return [e1, e2]


xi0 = (mpf(0), r2, mpf(1), mpf(1))
print("xi0 =", [nstr(t, 8) for t in xi0], " F2(xi0) =", nstr(xi0[1] * xi0[3] - r2 * xi0[2] ** 2, 3))
print("lambda = -2 sqrt2 = %s, lambda' = 1, zeta = lambda/lambda' = %s, Lambda = 1" %
      (nstr(-2 * r2, 8), nstr(-2 * r2, 8)))
print("predicted rates: Re log u1 / log K -> -1/2,  Re log u2 / log K -> -sqrt2 = %s" % nstr(-r2, 8))
print("\n%3s %6s %13s %13s %16s %16s %22s %9s" % ("eps", "K", "Re L1/logK", "Re L2/logK",
      "Re L1+logK/2", "Re L2+sqrt2 logK", "u1 (y3/(-c0))^(1/2)", "resid"))
for eps in (1, -1):
    for e in [4, 6, 8, 10, 12, 16, 20]:
        K = mpf(10) ** e
        p = (0, nint(r2 * K), K, K)
        # Lemma KSB(c) start for u1, then row 2 (linear in L2) for L2
        Y3 = I2PI * p[2]
        L1s = log(eps * sqrt(-c0 / Y3))
        y = ys(L1s, mpf(-10), p)
        # Phi2 = 0 solved for y2: y2 (y4 + l_2) = sqrt2 y3^2 - l_1 y1 - l_3 y3 - l_4 y4 - c,
        # with y4 = 2 pi i p4 + log(-1) + O(u); then L2 = y2 - 2 pi i p2
        y2s = (r2 * y[2] ** 2 - Ll[0] * y[0] - Ll[2] * y[2] - Ll[3] * y[3] - cc) / (y[3] + Ll[1])
        L2s = y2s - I2PI * p[1]
        sol = findroot(lambda a, b: eqs(a, b, p, K), [L1s, L2s], tol=mpf(10) ** -35, maxsteps=200)
        L1, L2 = sol[0], sol[1]
        y = ys(L1, L2, p)
        res = max(abs(t) for t in eqs(L1, L2, p, K))
        lk = log(K)
        chk = exp(L1) * sqrt(y[2] / (-c0))
        print("%+3d %6s %13s %13s %16s %16s %22s %9s" % (eps, "1e%d" % e, nstr(re(L1) / lk, 8),
              nstr(re(L2) / lk, 8), nstr(re(L1) + lk / 2, 8), nstr(re(L2) + r2 * lk, 8),
              nstr(chk, 8), nstr(res, 2)))
print("\nBoth Re L1 + (1/2)log K and Re L2 + sqrt2 log K stay bounded (O(1)), as predicted for e1 < 1;")
print("the u1-column checks Lemma KSB(c): u1 = s3 = e^{y1 - w0} - 1 ~ +-(-c0/y3)^(1/2).")
