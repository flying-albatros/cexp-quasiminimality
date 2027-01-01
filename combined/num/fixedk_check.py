"""Check for combined/FIXED_BASE.md (Theorem PHX): kappa' fixed, the fibre lattice part -> infinity.

W = {(t, 1 + t, v, 1 + v, v - 2 + t)}, X = {z1 = y1*y2/(2 pi i), G = 0}.
Example A: G = y1*z2 - z3 + y2^3 + 1, top form in z~ = (z2, z3): y1*z2 - z3 depends on y'.
  With z~ = 2 pi i K (th2, th3) + O(1): y1 -> th3/th2 =: rho, so t -> e^rho for kappa' = 0.
Example B: G = (y1 + y2 - 1)*(z2 + sqrt2*z3) + y1^2, top form u(y')*g0(z~):
  t(1+t) -> e for kappa' = 0.
"""
from mpmath import mp, mpf, mpc, pi, log, exp, sqrt, findroot, nstr
mp.dps = 50
I = mpc(0, 1)


def point(w, k):
    """y1 = w = log t (+2 pi i k[0]); z1 is forced, s_R determined by v = e^{z1}"""
    y1, y2 = w + 2 * pi * I * k[0], log(1 + exp(w)) + 2 * pi * I * k[1]
    v = exp(y1 * y2 / (2 * pi * I))
    return y1, y2, v, log(1 + v), log(v - 2 + exp(w))


def run(name, G, w0, k, th):
    print(name)
    for K in (10, 100, 1000, 10 ** 4, 10 ** 6):
        def f(w):
            y1, y2, v, a, b = point(w, k)
            return G(y1, y2, a + 2 * pi * I * K * th[0], b + 2 * pi * I * K * th[1]) / K
        w = findroot(f, w0, tol=1e-60, maxsteps=60)
        print(f"  K = {K:8d}: t = {nstr(exp(w), 10):>34s}, K*|t - t0| = "
              f"{nstr(K * abs(exp(w) - exp(w0)), 6):>9s}, |v| = {nstr(abs(point(w, k)[2]), 5)}")


GA = lambda y1, y2, z2, z3: y1 * z2 - z3 + y2 ** 3 + 1
GB = lambda y1, y2, z2, z3: (y1 + y2 - 1) * (z2 + sqrt(mpf(2)) * z3) + y1 ** 2
run("A, kappa' = (0,0), theta = (2,1)", GA, mpc(0.5), (0, 0), (2, 1))
run("A, kappa' = (0,2), theta = (3,-2)", GA, mpc(-2) / 3, (0, 2), (3, -2))
tb = (-1 + sqrt(1 + 4 * exp(mpf(1)))) / 2
run("B, kappa' = (0,0), theta = (1,1)", GB, log(mpc(tb)), (0, 0), (1, 1))
run("B, kappa' = (3,-3), theta = (1,2)", GB, log(mpc(tb)), (3, -3), (1, 2))
