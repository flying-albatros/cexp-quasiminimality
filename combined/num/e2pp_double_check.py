"""Proposition IR / Lemma BIR (BRANCHES_M.md section 3): Theorem E++_2 at a DOUBLE root of (#).

n = 4, C' = {y1 = y2 = 0}, S = (y1, y2), real points xi = (0, 0, xi3, xi4).
  X:  Phi1 = (y1 - y2)^2 + l1(y) + k1,     Q1 = (w1 - w2)^2          (order m = 2 along C')
      Phi2 = y1*y2       + l2(y) + k2,     Q2 = w1*w2
  with l2 = -(1/4) l1 on C' (that is, on the y3, y4 part), so that c2(xi) = -c1(xi)/4 for every xi.
  (TQ) holds: (w1 - w2)^2 = w1 w2 = 0 only at w = 0.
  (#): (w1 - w2)^2 = A, w1 w2 = -A/4 with A := -c1(xi)/(2 pi i). Its roots are the two DOUBLE
  roots W0 = (s sqrt(A)/2) (1, -1), s = +-1, at EVERY xi: no simple root exists.
  W = {s : (s1, 1/s2, s3, s4) in W0}, W0 a generic plane with a regular corner at s1' = s2' = 0;
  so W has a regular corner along sigma = cone(e1, -e2), N_sigma = diag(1, -1), and
  S(relint sigma) is the open 4th quadrant, which contains Im W0 for the right sign s.
Predictions (theta = 1/2): (y1, y2) = 2 pi i K^(1/2) (W0 + o(1)); Re y1 -> -oo, Re y2 -> +oo;
two exponential points per lattice point near the double root (local degree 2); and, because the
root is double, |W - W0| decays like K^(-1/4) instead of K^(-1/2).
Exact splitting: with u = w1 - w2, v = w1 + w2 the system (#) perturbed by (eps1, eps2) reads
u^2 = A - eps1, v^2 = -(eps1 + 4 eps2), where eps_i := (Phi_i - Q_i(y1, y2) - k_i - c_i-part)
/((2 pi i)^2 K). Here eps1 + 4 eps2 = (L1 + 4 L2)(y) / ((2 pi i)^2 K) + O(1/K) and (L1 + 4 L2)
vanishes on the y3, y4 part, so v^2 = eps* K^(-1/2) + O(K^(-3/4)) with
eps* := -((L1+4L2)_1 W0_1 + (L1+4L2)_2 W0_2) / (2 pi i). Hence two points, W - W0 = (v/2)(1, 1)
+ O(K^(-1/2)), v = +-sqrt(eps*) K^(-1/4): they split along (1, 1), and |W - W0| K^(1/4) tends to
|eps*|^(1/2)/sqrt(2).
"""
from mpmath import mp, mpc, mpf, sqrt, exp, log, pi, findroot, nstr, im, re, matrix, det

mp.dps = 60
I2PI = 2j * pi
# W0: 1 + s1' + s2' + a s3 + b s4 = 0,  1 + 2 s1' + 3 s2' + c s3 + d s4 = 0
a, b, c, d = mpc('0.7', '0.2'), mpc('-0.4', '0.5'), mpc('0.3', '-0.6'), mpc('0.9', '0.1')
L1 = [mpc('0.2', '0.1'), mpc('-0.3', '0.2'), mpc('0.5', '-0.1'), mpc('0.4', '0.3')]
L2 = [mpc('-0.15', '0.25'), mpc('0.35', '0.05'), -L1[2] / 4, -L1[3] / 4]
k1, k2 = mpc('0.3', '-0.2'), mpc('-0.1', '0.4')


def lin(Lc, y):
    return sum(Lc[i] * y[i] for i in range(4))


def s34(s1, s2):
    r1, r2 = -(1 + s1 + s2), -(1 + 2 * s1 + 3 * s2)
    dt = a * d - b * c
    return (r1 * d - b * r2) / dt, (a * r2 - c * r1) / dt


def ys(y1, y2, p3, p4):
    s3, s4 = s34(exp(y1), exp(-y2))          # s1' = e^{y1}, s2' = e^{-y2}
    return [y1, y2, I2PI * p3 + log(s3), I2PI * p4 + log(s4)]


def eqs(y1, y2, p3, p4, K):
    y = ys(y1, y2, p3, p4)
    e1 = ((y[0] - y[1]) ** 2 + lin(L1, y) + k1) / (I2PI ** 2 * K)
    e2 = (y[0] * y[1] + lin(L2, y) + k2) / (I2PI ** 2 * K)
    return [e1, e2]


xi = (mpf(0), mpf(0), mpf(1), mpf(2))
c1 = L1[2] * xi[2] + L1[3] * xi[3]
c2 = L2[2] * xi[2] + L2[3] * xi[3]
A = -c1 / I2PI
print("c1(xi) =", nstr(c1, 8), "  c2(xi) =", nstr(c2, 8), "  c2 + c1/4 =", nstr(c2 + c1 / 4, 3))
roots = []
for s in (1, -1):
    W0 = (s * sqrt(A) / 2, -s * sqrt(A) / 2)
    J = matrix([[2 * (W0[0] - W0[1]), -2 * (W0[0] - W0[1])], [W0[1], W0[0]]])
    res = ((W0[0] - W0[1]) ** 2 - A, W0[0] * W0[1] + A / 4)
    print("root s=%+d: W0 = (%s, %s), residual %s, det Jacobian of (#) = %s, Im W0 in 4th quadrant:"
          " %s" % (s, nstr(W0[0], 8), nstr(W0[1], 8), nstr(max(abs(res[0]), abs(res[1])), 3),
                   nstr(det(J), 3), im(W0[0]) > 0 and im(W0[1]) < 0))
    roots.append(W0)
W0 = [r for r in roots if im(r[0]) > 0 and im(r[1]) < 0][0]
print("\nThe chosen double root W0 = (%s, %s); N^-1 Im W0 = (%s, %s) is in the open quadrant."
      % (nstr(W0[0], 8), nstr(W0[1], 8), nstr(im(W0[0]), 8), nstr(-im(W0[1]), 8)))
Lc = [L1[i] + 4 * L2[i] for i in range(2)]
epsstar = -(Lc[0] * W0[0] + Lc[1] * W0[1]) / I2PI
print("eps* = %s;  predicted limit of |W - W0| K^(1/4): %s" % (nstr(epsstar, 8),
      nstr(sqrt(abs(epsstar)) / sqrt(2), 6)))
print("\n%8s %4s %26s %12s %14s %10s %10s %10s" % ("K", "pt", "W1 = y1/(2 pi i K^1/2)", "|W-W0|",
      "|W-W0|K^(1/4)", "Re y1", "Re y2", "resid"))
dev = {}
for e in [2, 3, 4, 5, 6, 7, 8, 10, 12]:
    K = mpf(10) ** e
    p3, p4 = K * xi[2], K * xi[3]
    sc = I2PI * sqrt(K)
    sols = []
    # the cluster has local degree 2: start on both sides of W0 along the splitting direction
    for sg in (1, -1):
        v = sg * sqrt(epsstar) * K ** mpf(-0.25)
        start = [sc * (W0[0] + v / 2), sc * (W0[1] + v / 2)]
        try:
            sol = findroot(lambda u, v: eqs(u, v, p3, p4, K), start, tol=mpf(10) ** -45, maxsteps=200)
        except Exception:
            continue
        y1, y2 = sol[0], sol[1]
        if all(abs(y1 - t[0]) > mpf(10) ** -20 for t in sols):
            sols.append((y1, y2))
    for k, (y1, y2) in enumerate(sols):
        W = (y1 / sc, y2 / sc)
        dv = sqrt(abs(W[0] - W0[0]) ** 2 + abs(W[1] - W0[1]) ** 2)
        r = max(abs(q) for q in eqs(y1, y2, p3, p4, K))
        dev.setdefault(e, []).append(dv)
        print("%8s %4d %26s %12s %14s %10s %10s %10s" % ("1e%d" % e, k, nstr(W[0], 10), nstr(dv, 4),
              nstr(dv * K ** mpf(0.25), 5), nstr(re(y1), 6), nstr(re(y2), 6), nstr(r, 2)))
    if len(sols) == 2:
        (a1, a2), (b1, b2) = sols
        print("%8s      the two points: (W_a - W_b)/|W_a - W_b| = (%s, %s);  |W_a - W_b| K^(1/4) = %s"
              % ("", nstr((a1 - b1) / abs(a1 - b1) * abs(1), 5), nstr((a2 - b2) / abs(a1 - b1), 5),
                 nstr(abs((a1 - b1) / sc) * K ** mpf(0.25), 6)))
print("\nSlope of log|W - W0| against log K (first point of each K):")
es = sorted(dev)
for i in range(1, len(es)):
    e0, e1 = es[i - 1], es[i]
    sl = (log(dev[e1][0]) - log(dev[e0][0])) / ((e1 - e0) * log(10))
    print("   K = 1e%d -> 1e%d: slope %s" % (e0, e1, nstr(sl, 5)))
print("Number of exponential points found near the double root, per K:",
      {("1e%d" % e): len(v) for e, v in sorted(dev.items())})
