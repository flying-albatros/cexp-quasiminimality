"""Check for combined/WEIGHTED_WALLS.md, Theorem RWH (real components with a hypersurface as image).

n = 5, k = 2, r = 3, W = {(t, 1 + t, v, 1 + v, v - 2 + t)}, e = 2.
Part N: X = {y1 = sqrt2*y2 + d + z3/y2^3, z1 = y2^2/(2 pi i) + a*i*y2}: the image of X_2 in N is
  the irrational hyperplane y1 = sqrt2*y2. t0 is fixed on |t| = e^d |1+t|^sqrt2, and the
  lattice points K = k2 are those for which the imaginary part of the first row is nearly right.
Part R: X = {z1 + sqrt2*z2 = d + c*z3/y2^3, z1 = (y1^2 + y1*y2)/(2 pi i) + a*i*y1}: the image in R is
  the irrational hyperplane z1 + sqrt2*z2 = 0. v0 is fixed on |v||1+v|^sqrt2 = e^d, and t solves the
  second equation.
"""
from mpmath import mp, mpf, mpc, pi, log, exp, sqrt, findroot, nint

I = mpc(0, 1)
c = mpf(1)


def report(K, s, s0, size, res):
    print(f"  K = {K:5d}: solution {mp.nstr(s, 8):>26s}, distance to the limit {mp.nstr(abs(s - s0), 3):>9s}, "
          f"{size}, residual < 1e{int(mp.ceil(log(res + mpf(10) ** (-mp.dps), 10)))}")


def best(target, lo, hi):
    """integer m in [lo, hi] minimising the distance of sqrt2*m - target to the integers"""
    s2 = sqrt(mpf(2))
    return min(range(lo, hi), key=lambda m: abs(s2 * m - target - nint(s2 * m - target)))


print("Part N")
for a in (mpf(1) / 4, -mpf(1) / 4):
    for lo, hi in ((5, 20), (50, 200), (500, 2000)):
        mp.dps = 40
        d = mpf(1) / 5
        ph = mpf(5) / 2
        rho = findroot(lambda x: x - sqrt(mpf(2)) * log(abs(1 + exp(x + I * ph))) - d, (-2, 0),
                       solver="anderson")
        t0 = exp(rho + I * ph)
        # log t + 2 pi i k1 = sqrt2 (log(1+t) + 2 pi i k2) + d
        want = (log(t0) - sqrt(mpf(2)) * log(1 + t0)).imag / (2 * pi)
        K = best(want, lo, hi)
        mp.dps = 40 + 3 * K
        s2 = sqrt(mpf(2))
        k1 = int(nint(s2 * K - want))
        d = mpf(1) / 5
        # Re z1 = 2 K log|1+t| - 2 pi a K: end v -> 0 if negative, v -> oo if positive
        sg = -1 if log(abs(1 + t0)) * 2 - 2 * pi * a < 0 else 1

        def eqs(w, om):
            """log t = w, log v = om"""
            y2 = 2 * pi * I * K + log(1 + exp(w))
            z3 = (log(exp(om) - 2 + exp(w)) if sg < 0
                  else om + log(1 + (exp(w) - 2) * exp(-om))) + 2 * pi * I * (K * K // 2)
            return (w + 2 * pi * I * k1 - s2 * y2 - d - c * z3 / y2 ** 3,
                    om - (y2 ** 2 / (2 * pi * I) + a * I * y2) + 2 * pi * I * k3)
        y2 = 2 * pi * I * K + log(1 + t0)
        z1 = y2 ** 2 / (2 * pi * I) + a * I * y2
        k3 = int(nint(z1.imag / (2 * pi)))
        s = findroot(eqs, (log(t0), z1 - 2 * pi * I * k3), tol=mpf(10) ** (-mp.dps + 20), maxsteps=40)
        res = max(abs(x) for x in eqs(*s))
        report(K, exp(s[0]), t0, f"log|v|/K = {mp.nstr(s[1].real / K, 6)}", res)

print("Part R")
for a in (mpf(1) / 4, -mpf(1) / 4):
    for lo, hi in ((5, 20), (50, 200), (500, 2000)):
        mp.dps = 60
        s2 = sqrt(mpf(2))
        d = mpf(1) / 5
        ph = mpf(1)
        rho = findroot(lambda x: x + s2 * log(abs(1 + exp(x + I * ph))) - d, (-3, 1),
                       solver="anderson")
        v0 = exp(rho + I * ph)
        want = -(log(v0) + s2 * log(1 + v0)).imag / (2 * pi)
        # y1 = log t + 2 pi i K, y2 = log(1+t) + 2 pi i K: 3 log|t| + log|1+t| = 2 pi a
        K = hi - 1
        rt = findroot(lambda x: 3 * x + log(abs(1 + exp(x + I * ph))) - 2 * pi * a, (-4, 2),
                      solver="anderson")
        t0 = exp(rt + I * ph)
        y1, y2 = 2 * pi * I * K + log(t0), 2 * pi * I * K + log(1 + t0)
        z1 = (y1 ** 2 + y1 * y2) / (2 * pi * I) + a * I * y1
        m0 = z1.imag / (2 * pi)              # k_z1 close to m0, k_z1 + sqrt2*k_z2 = want
        kz2 = min((int(nint(-m0 / s2)) + j for j in range(-K // 5, K // 5)),
                  key=lambda m: abs(want - s2 * m - nint(want - s2 * m)))
        kz1 = int(nint(want - s2 * kz2))

        def eqr(w, om):
            """log t = w, log v = om"""
            y1, y2 = 2 * pi * I * K + w, 2 * pi * I * K + log(1 + exp(w))
            Z1 = om + 2 * pi * I * kz1
            z3 = log(exp(om) - 2 + exp(w)) + 2 * pi * I * (K * K // 2)
            return ((Z1 - ((y1 ** 2 + y1 * y2) / (2 * pi * I) + a * I * y1)) / K,
                    Z1 + s2 * (log(1 + exp(om)) + 2 * pi * I * kz2) - d - c * z3 / y2 ** 3)
        s = findroot(eqr, (log(t0), log(v0)), tol=mpf(10) ** (-80), maxsteps=60)
        res = max(abs(x) for x in eqr(*s))
        report(K, exp(s[1]), v0, f"t = {mp.nstr(exp(s[0]), 6)}, |t - t0| = "
               f"{mp.nstr(abs(exp(s[0]) - t0), 3)}", res)
