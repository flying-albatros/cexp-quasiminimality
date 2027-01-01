"""Check for combined/REAL_ZEROS.md.

W = {(t, 1 + t, v, 1 + v, v - 2 + t)}, X = {z1 = y1*y2/(2 pi i), G = 0}.
Part A (irrational simple real zero): G = z2^2 - 2 z3^2 + y1*y2*z3 + y1^3,
  S = z2 - sqrt2*z3, theta = (sqrt2, 1), T = 2 sqrt2, a = (1, -sqrt2), H = -y1*y2/(2 sqrt2).
  Limit equation: F(t) := log s2 - sqrt2*log s3 - H(y') = -2 pi i tau, tau real.
  So every zero t* of f = Re F should be a limit of points of X x W.
Part B (rational simple real zero): G = z2*z3 - y1^2*z3 + y2, H = y1^2, limit z2 = y1^2:
  log(1 + v) + 2 pi i kappa2 = y1^2, v = exp(y1*y2/(2 pi i)), then kappa3 -> infinity.
"""
import math
from mpmath import mp, mpf, mpc, pi, log, exp, sqrt, findroot, nstr, re, im
mp.dps = 60
I, r2 = mpc(0, 1), sqrt(mpf(2))


def base(w, k):
    """w = log t near a given point; logs of s2, s3 are principal (constants go into kappa)"""
    y1, y2 = w + 2 * pi * I * k[0], log(1 + exp(w)) + 2 * pi * I * k[1]
    v = exp(y1 * y2 / (2 * pi * I))
    return y1, y2, 1 + v, v - 2 + exp(w)


def F(w, k):
    y1, y2, s2, s3 = base(w, k)
    return log(s2) - r2 * log(s3) + y1 * y2 / (2 * r2)


def zero_of_f(k, y):
    """zero of Re F on the line Im w = y, by bisection on a grid"""
    xs = [mpf(j) / 20 for j in range(-60, 61)]
    val = [re(F(x + I * y, k)) for x in xs]
    for a, b, fa, fb in zip(xs, xs[1:], val, val[1:]):
        if fa * fb < 0 and abs(fa) + abs(fb) < 20:
            for _ in range(180):
                m = (a + b) / 2
                fm = re(F(m + I * y, k))
                a, b, fa = (m, b, fm) if fa * fm > 0 else (a, m, fa)
            return a + I * y


def lattice(K, tau):
    """(k2, k3) near K*(sqrt2, 1) with k2 - sqrt2*k3 close to tau"""
    span = int(40 * math.log10(K) ** 2)
    best = None
    for k3 in range(K - span, K + span + 1):
        k2 = int(mp.nint(r2 * k3 + tau))
        e = abs(k2 - r2 * k3 - tau)
        if best is None or e < best[0]:
            best = (e, k2, k3)
    return best


print("Part A")
for k, y in (((0, 0), mpf('0.7')), ((1, 0), mpf('0.4')), ((1, -2), mpf('-0.5')), ((3, 2), mpf('0.3'))):
    w0 = zero_of_f(k, y)
    if w0 is None:
        print(f"  kappa' = {k}: no zero of f on this line")
        continue
    tau = -im(F(w0, k)) / (2 * pi)
    print(f"  kappa' = {k}: t* = {nstr(exp(w0), 8)}, |v*| = {nstr(abs(base(w0, k)[2] - 1), 5)}, "
          f"tau = {nstr(tau, 6)}")
    l2, l3 = log(base(w0, k)[2]), log(base(w0, k)[3])
    for K in (10 ** 2, 10 ** 4, 10 ** 6, 10 ** 9):
        eps, k2, k3 = lattice(K, tau)

        def eq(w):
            y1, y2, s2, s3 = base(w, k)
            z2 = l2 + log(s2 / exp(l2)) + 2 * pi * I * k2
            z3 = l3 + log(s3 / exp(l3)) + 2 * pi * I * k3
            return (z2 ** 2 - 2 * z3 ** 2 + y1 * y2 * z3 + y1 ** 3) / K
        w = findroot(eq, w0, tol=mpf(10) ** -80, maxsteps=80)
        print(f"    K = 10^{round(math.log10(K))}: kappa~ = ({k2}, {k3}), lattice error {nstr(eps, 3)}, "
              f"|t - t*| = {nstr(abs(exp(w) - exp(w0)), 4)}")

print("Part B")
for k in ((0, 0), (1, 0), (1, 1), (0, 1), (-1, 2)):
    def lim(w, kk):
        y1, _, s2, _ = base(w, k)
        return log(s2) + 2 * pi * I * kk - y1 ** 2
    found = []
    for a in range(-4, 5):
        for b in range(-5, 6, 2):
            w = mpc(mpf(a) / 2, mpf(b) / 2)
            try:
                kk = mp.nint(re((base(w, k)[0] ** 2 - log(base(w, k)[2])) / (2 * pi * I)))
                w0 = findroot(lambda w: lim(w, kk), w, tol=mpf(10) ** -80, maxsteps=60)
            except (ValueError, ZeroDivisionError, OverflowError):
                continue
            y1, y2, s2, s3 = base(w0, k)
            # stay away from the cuts of the principal logarithms, and from s2 = 0, oo
            if abs(im(w0)) < 3 and abs(im(log(1 + exp(w0)))) < 3 and abs(im(log(s2))) < 3 \
                    and mpf('1e-3') < abs(s2) < 1000 and abs(s2 - 1) > mpf('1e-3'):
                if all(abs(w0 - f[0]) > 1e-9 for f in found):
                    found.append((w0, kk))
    print(f"  kappa' = {k}: {len(found)} limit points found")
    for w0, kk in found[:2]:
        y1, _, s2, s3 = base(w0, k)
        h = mpf(10) ** -25
        d = (lim(w0 + h, kk) - lim(w0 - h, kk)) / (2 * h)
        pred = abs(base(w0, k)[1] / (2 * pi * d) * exp(w0))
        row = []
        for K in (10 ** 2, 10 ** 4, 10 ** 6):
            def eq(w):
                y1, y2, a, b = base(w, k)
                z3 = log(s3) + log(b / s3) + 2 * pi * I * K
                return lim(w, kk) + y2 / z3
            w = findroot(eq, w0, tol=mpf(10) ** -80, maxsteps=80)
            row.append(nstr(K * abs(exp(w) - exp(w0)), 6))
        print(f"    t* = {nstr(exp(w0), 7)}, kappa2 = {int(kk)}: K*|t - t*| = {row}, "
              f"predicted {nstr(pred, 6)}")
