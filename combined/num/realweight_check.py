"""Check for combined/WEIGHTED_WALLS.md, Theorem RWD (real component of a weighted cone).

n = 5, k = 2, r = 3, W = {(t, 1 + t, v, 1 + v, v - 2 + t)}, e = 2, X the threefold
  z1 = (y1^2 + sqrt2*y2^2)/(2 pi i) + a1*i*y1,   z2 = y1*y2/(2 pi i) + a2*i*y2   (z3 free).
X_2 (a1 = a2 = 0) is real and dominates both factors. The real parts of the two equations are of
size K (scale T bounded in the proof): Theta(t) has to lie on one of the rays spanned by the
images -(1,0), -(0,1), (1,1) of the fibre curve. The script finds t0 with Theta(t0) on the ray, rounds
the lattice points, and runs Newton's method for (t, log v) on the full system.
"""
from mpmath import mp, mpf, mpc, pi, log, exp, sqrt, findroot, nint, arg, mpmathify

I = mpc(0, 1)


def theta(t, a):
    """limit of Re(z1, z2)/K for y' = 2 pi i K (1,1) + (log t, log(1+t))"""
    A, B = log(abs(t)), log(abs(1 + t))
    return 2 * A + 2 * sqrt(mpf(2)) * B - 2 * pi * a[0], A + B - 2 * pi * a[1]


def run(ray, a, phases, Ks):
    print(f"ray {ray}, a = ({mp.nstr(a[0], 3)}, {mp.nstr(a[1], 3)})")
    f = {"v -> 0": lambda th: (th[1], th[0]), "v -> -1": lambda th: (th[0], th[1]),
         "v -> oo": lambda th: (th[0] - th[1], -th[0])}[ray]
    t0 = None
    for ph in phases:                      # one real equation on the ray arg t = ph
        g = lambda rho: f(theta(exp(rho + I * ph), a))[0]
        grid = [mpf(j) / 10 for j in range(-120, 121)]
        for x, y in zip(grid, grid[1:]):
            if g(x) * g(y) < 0:
                rho = findroot(g, (x, y), solver="anderson")
                if f(theta(exp(rho + I * ph), a))[1] < -mpf(3) / 20:
                    t0 = exp(rho + I * ph)
        if t0 is not None:
            break
    if t0 is None:
        print("  no point of Theta on this open ray for the sampled phases")
        return
    for K in Ks:
        mp.dps = 50 + 12 * K

        def zz(w):
            y1, y2 = 2 * pi * I * K + w, 2 * pi * I * K + log(1 + exp(w))
            return ((y1 ** 2 + sqrt(mpf(2)) * y2 ** 2) / (2 * pi * I) + a[0] * I * y1,
                    y1 * y2 / (2 * pi * I) + a[1] * I * y2)
        w0 = log(t0)
        z = zz(w0)
        # one equation for t on the end of the fibre curve, then log of the local coordinate
        if ray == "v -> 0":
            k2 = nint(z[1].imag / (2 * pi))
            w = findroot(lambda w: zz(w)[1] - 2 * pi * I * k2, w0)
            k1, om = 0, zz(w)[0]           # log v = om
            eq = lambda w, om: (zz(w)[0] - om, zz(w)[1] - log(1 + exp(om)) - 2 * pi * I * k2)
        elif ray == "v -> -1":
            k1 = nint((z[0].imag - pi) / (2 * pi))
            w = findroot(lambda w: zz(w)[0] - I * pi - 2 * pi * I * k1, w0)
            om = zz(w)[1]                  # log(1 + v) = om
            eq = lambda w, om: (zz(w)[0] - log(1 - exp(om)) - I * pi - 2 * pi * I * k1,
                                zz(w)[1] - om)
        else:
            k2 = nint((z[0] - z[1]).imag / (2 * pi))
            w = findroot(lambda w: zz(w)[0] - zz(w)[1] - 2 * pi * I * k2, w0)
            om = -zz(w)[0]                 # log v = -om
            eq = lambda w, om: (zz(w)[0] + om,
                                zz(w)[1] + om - log(1 + exp(om)) + 2 * pi * I * k2)
        s = findroot(eq, (w, om), tol=mpf(10) ** (-mp.dps + 20), maxsteps=40)
        res = max(abs(x) for x in eq(*s))
        print(f"  K = {K:4d}: t = {mp.nstr(exp(s[0]), 8):>26s}, Re(log coordinate)/K = "
              f"{mp.nstr(s[1].real / K, 8):>11s}, |t - t0| = {mp.nstr(abs(exp(s[0]) - t0), 3)},"
              f" residual < 1e{int(mp.ceil(log(res + mpf(10) ** (-mp.dps), 10)))}")


Ks = (4, 16, 64)
for a in ((mpf(0), mpf(0)), (mpf("0.3"), mpf("-0.1")), (mpf("-0.2"), mpf("0.25"))):
    for ray in ("v -> 0", "v -> -1", "v -> oo"):
        mp.dps = 30
        run(ray, a, [mpf(1) / 2, mpf(3) / 2, mpf(5) / 2, mpf(29) / 10, mpf(31) / 10], Ks)
