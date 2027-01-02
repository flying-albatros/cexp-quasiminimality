"""Check for combined/INTERMEDIATE_SCALES.md, W = {(t, 1 + t, v, 1 + v, v - 2 + t)}.

Part A (Theorem ISL): X = {z1 = y1*y2/(2 pi i), z2^2 = y1*z3 + y2}; N x {z1 = z2 = 0} is double.
  kappa3 = K, kappa2 = round(x*sqrt K): y1 -> 2 pi i x^2, so t -> e^{2 pi i x^2}, |t| = 1.
Part B (Theorem FHM): X = {z1 = y1*z3, z2^2 = y2*z3}, double over {z2 = 0}.
  kappa_R = K*(x, 0, 1): y1 -> x, and log(1 + v) = +-sqrt(2 pi i K y2), real part -> +-oo.
"""
from mpmath import mp, mpf, mpc, pi, log, exp, sqrt, findroot, nstr, nint
mp.dps = 60
I = mpc(0, 1)


def cexp(x):
    """exp, with values below 10^-70 replaced by 0: they make later logarithms very slow"""
    return mpc(0) if x.real < -165 else exp(x)


def newton2(f, a, b, steps=14):
    """undamped Newton for two unknowns, difference quotients; returns the residual too"""
    for _ in range(steps):
        h1, h2 = mpf(10) ** -25, mpf(10) ** -25 * (1 + abs(b))
        u, v = f(a, b)
        u1, v1 = f(a + h1, b)
        u2, v2 = f(a, b + h2)
        ua, va, ub, vb = (u1 - u) / h1, (v1 - v) / h1, (u2 - u) / h2, (v2 - v) / h2
        d = ua * vb - ub * va
        a, b = a - (u * vb - ub * v) / d, b - (ua * v - va * u) / d
    return a, b, max(abs(x) for x in f(a, b))


print("Part A")
for x, k2 in ((mpf('0.3'), 0), (mpf('0.45'), 1), (mpf('0.55'), -1), (mpf('1.2'), 0)):
    lim = 2 * pi * I * x ** 2
    n = nint(x ** 2)                       # y1 = log t + 2 pi i n
    w0 = lim - 2 * pi * I * n
    b0 = 1 + exp(w0)
    def logs(w):
        y1, y2 = w + 2 * pi * I * n, log(b0) + log((1 + exp(w)) / b0) + 2 * pi * I * k2
        return y1, y2, exp(y1 * y2 / (2 * pi * I))
    v0 = logs(w0)[2]
    print(f"  x = {nstr(x, 3)}, kappa'_2 = {k2}: predicted t = {nstr(exp(w0), 8)}, |v| -> {nstr(abs(v0), 5)}")
    for K in (10 ** 4, 10 ** 8, 10 ** 12, 10 ** 16):
        kk = nint(x * sqrt(mpf(K)))
        def eq(w):
            y1, y2, v = logs(w)
            z2 = log(1 + v0) + log((1 + v) / (1 + v0)) + 2 * pi * I * kk
            s3 = v0 - 2 + exp(w0)
            z3 = log(s3) + log((v - 2 + exp(w)) / s3) + 2 * pi * I * K
            return (z2 ** 2 - y1 * z3 - y2) / K
        w = findroot(eq, w0, tol=mpf(10) ** -80, maxsteps=80)
        print(f"    K = {nstr(mpf(K), 3)}: sqrt(K)*|t - e^(2 pi i x^2)| = "
              f"{nstr(sqrt(mpf(K)) * abs(exp(w) - exp(w0)), 6)}")

print("Part B")
for x, sg in ((mpf(1), 1), (mpf(1), -1), (mpf(-2), 1), (mpf(-2), -1)):
    w0 = mpc(x)
    y20 = log(1 + exp(w0))
    print(f"  x = {nstr(x, 3)}, sign {sg}: limit of log(s2)/sqrt(K) = {nstr(sg * sqrt(2 * pi * I * y20), 8)}")
    for K in (10 ** 3, 10 ** 5, 10 ** 7, 10 ** 9):
        # unknowns w = log t, om = log(1 + v); for sg = -1, v is close to -1
        def eqs(w, om):
            if sg > 0:
                lv = om + log(1 - cexp(-om))
                l3 = om + log(1 + (exp(w) - 3) * cexp(-om))
            else:
                lv = pi * I + log(1 - cexp(om))
                l3 = log(cexp(om) - 3 + exp(w))
            z3 = l3 + 2 * pi * I * K
            return (lv + 2 * pi * I * nint(x * K) - w * z3) / K, (om ** 2 - log(1 + exp(w)) * z3) / K
        s = newton2(eqs, w0, sg * sqrt(2 * pi * I * K * y20))
        assert s[2] < mpf(10) ** -45
        print(f"    K = {nstr(mpf(K), 3)}: |t - t0| = {nstr(abs(exp(s[0]) - exp(w0)), 4)}, "
              f"log(s2)/sqrt(K) = {nstr(s[1] / sqrt(mpf(K)), 8)}")
