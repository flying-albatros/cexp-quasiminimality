"""
node_check.py -- Theorem LSD(II.a) of NONSCHON_N4.md: the first-order chart at a node of the boundary.

W = {s1 = (s2 - 1)(s3 - 1), s4 = s2 + s3}, the graph over (s2, s3). Over the ray e1 the boundary
{s1 = 0} = {s2 = 1} u {s3 = 1} has a node at P: (s2, s3, s4) = (1, 1, 2), so W is not schoen.
W itself (with u = s2 - 1, t = s3 - 1) is snc near P: two divisors D1 = {u = 0}, D2 = {t = 0},
both with v = e1, crossing at the dependent corner P, and s = (u t)^{e1} (1, 1+u, 1+t, 2+u+t).
chi = s2 s3 / s4 (q = (0,1,1,-1), q.e1 = 0) is (1+t)/(2+t) on D1 and (1+u)/(2+u) on D2, so
w* = chi(P) = 1/2 is omitted on D1 and D2 minus P.  f = log(2 chi) = (u + t)/2 + ...: the zero
set of f near P is not D1 or D2, so the first-order chart at the node applies (N_P = 2).

Variant N (X not free, X in {q.y = -log 2}): the q-row is exactly f = 0; the points run into the
node with |u| ~ |t| ~ e^{Re W/2}, both exponentially small.
Variant F (X free, q.y + log 2 = 1/ell1(y)): one of u, t is ~ 2/(K ell1(zeta0)), the other
exponentially small (the two log-scale ends of the annulus u t = e^W).
"""
import mpmath as mp
import random

mp.mp.dps = 200
random.seed(4)
I2PI = 2j * mp.pi


def rc(s=1.0):
    return mp.mpc(random.uniform(-s, s), random.uniform(-s, s))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def quad(M, z):
    return sum(M[i][j] * z[i] * z[j] for i in range(4) for j in range(4))


def W_res(s):
    return max(abs(s[0] - (s[1] - 1) * (s[2] - 1)), abs(s[3] - (s[1] + s[2])))


q = [0, 1, 1, -1]
th = [mp.mpf('0.37'), mp.mpf('0.21'), mp.mpf('0.18'), mp.mpf('0.39')]   # q.theta = 0
om = mp.mpc('-0.9', '0.35')
z0 = [om + I2PI * th[0], I2PI * th[1], I2PI * th[2], I2PI * th[3]]
M = [[rc() for _ in range(4)] for _ in range(4)]
M = [[(M[i][j] + M[j][i]) / 2 for j in range(4)] for i in range(4)]
M[0][0] = -(quad(M, z0) - M[0][0] * z0[0] ** 2) / z0[0] ** 2
lam = [rc() for _ in range(4)]
x2 = rc(3)
l1 = [rc() for _ in range(4)]
print("zeta0 =", [mp.nstr(c, 6) for c in z0], "; q.zeta0 =", mp.nstr(dot(q, z0), 3),
      "; Q(zeta0) =", mp.nstr(quad(M, z0), 3))
print("chi on D1: (1+t)/(2+t) = 1/2 only at t = 0; on D2 likewise: w* = 1/2 omitted off P")


def yfam(Wv, u, k):
    t = mp.exp(Wv) / u
    return [Wv + I2PI * k[0], mp.log(1 + u) + I2PI * k[1], mp.log(1 + t) + I2PI * k[2],
            mp.log(2 + u + t) + I2PI * k[3]], t


def run(variant):
    print("\nVariant %s" % variant)
    for K in [10, 20, 40, 80, 160, 320]:
        k = [int(mp.nint(K * c)) for c in th]
        k[3] = k[1] + k[2]  # the coincidence branch q.kappa = 0
        if variant == "N":
            def X(y):
                return [dot(q, y) + mp.log(2), quad(M, y) + dot(lam, y) - x2]
            u0 = 1j * mp.exp(K * om / 2)
        else:
            def X(y):
                return [(dot(q, y) + mp.log(2)) * dot(l1, y) - 1, quad(M, y) + dot(lam, y) - x2]
            u0 = 2 / (K * dot(l1, z0))
        if variant == "N":
            # well-scaled unknown mu = u e^{-W/2}, so that u = mu e^{W/2}, t = e^{W/2}/mu
            f = lambda Wv, mu: X(yfam(Wv, mu * mp.exp(Wv / 2), k)[0])
            start = (K * om, mp.mpc(0, 1))
        else:
            f = lambda Wv, u: X(yfam(Wv, u, k)[0])
            start = (K * om, u0)
        try:
            sol = mp.findroot(f, start)
        except Exception as e:
            print("  K = %4d: no convergence (%s)" % (K, str(e)[:40]))
            continue
        u = sol[1] * mp.exp(sol[0] / 2) if variant == "N" else sol[1]
        y, t = yfam(sol[0], u, k)
        s = [mp.exp(c) for c in y]
        extra = ""
        if variant == "N":
            extra = ", |u|/e^{Re W/2} = %.4f, |t|/e^{Re W/2} = %.4f" % (
                float(abs(u) / mp.exp(sol[0].real / 2)), float(abs(t) / mp.exp(sol[0].real / 2)))
        else:
            extra = ", K u = %s, |t| = %.1e" % (mp.nstr(K * u, 6), float(abs(t)))
        print("  K = %4d: res(X) = %.1e, res(W) = %.1e, |u| = %.1e, |t| = %.1e, |2chi - 1| = %.1e%s"
              % (K, float(max(abs(c) for c in X(y))), float(W_res(s)), float(abs(u)), float(abs(t)),
                 float(abs(2 * s[1] * s[2] / s[3] - 1)), extra))
    if variant == "F":
        print("  predicted K u -> 2/ell1(zeta0) =", mp.nstr(2 / dot(l1, z0), 6))


run("N")
run("F")
