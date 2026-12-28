"""Proposition UD_c (PRODUCTS_SURFACE.md, section 4a): the corner balance with complex t.

Toy reduced row, as a function of L = log u1 (u2 = e^{tL} up to a constant):
  R(L) = e^{Lam L} + c1 e^{E1 L} K^{-1} + nu2 K^{-2},
with t = -2 + i, (k, k') = (2, 1), Lam = k + t k' = i, a u-term E1 = 1 (m = (1, 0)) at order
K^{-1} and nu_1 = 0 (so (u-dom) fails), and Re(1/Lam) = 0 (so (CC) of Theorem LS2c fails).
The corner sector is S = {Re w < 0, Re(t w) < 0}, w = L / log K.
For each K we take points w* on the boundary of the region where the e^{Lam L} term is largest,
start Newton at the nearest two-term root, and check that the zero found lies in S, near w*.
"""
import mpmath as mp

mp.mp.dps = 30
t = mp.mpc(-2, 1)
k, kp = 2, 1
Lam = k + t * kp
E1, c1, nu2 = mp.mpf(1), mp.mpf(0.8), mp.mpf(1.3)


def V(w):
    """Tropical values of the three terms at w = L / log K."""
    return {"kappa": mp.re(Lam * w), "u": mp.re(E1 * w) - 1, "nu": mp.mpf(-2)}


def in_S(w):
    return mp.re(w) < 0 and mp.re(t * w) < 0


# boundary points of the kappa-region inside S, found along rays w = s*dir
dirs = [mp.mpc(-1, 3), mp.mpc(-1, 5), mp.mpc(-1, 2.5)]
for d in dirs:
    d = d / abs(d)
    assert in_S(d)
    # first s where another term overtakes kappa
    lo, hi = mp.mpf(0.01), mp.mpf(50)
    for _ in range(80):
        mid = (lo + hi) / 2
        v = V(mid * d)
        if v["kappa"] >= max(v["u"], v["nu"]):
            lo = mid
        else:
            hi = mid
    ws = lo * d
    v = V(ws)
    rival = "u" if v["u"] > v["nu"] else "nu"
    print(f"ray {mp.nstr(d, 4)}: w* = {mp.nstr(ws, 5)}, kappa ties with the {rival}-term")
    for K in [mp.mpf(10) ** e for e in (5, 7, 9, 11)]:
        lk = mp.log(K)
        if rival == "u":
            dE, logc = Lam - E1, mp.log(-c1) - lk
        else:
            dE, logc = Lam, mp.log(-nu2) - 2 * lk
        # two-term roots L = (logc + 2 pi i n)/dE; choose n nearest to w*
        n = int(mp.nint((mp.im(ws * lk * dE) - mp.im(logc)) / (2 * mp.pi)))
        L0 = (logc + 2j * mp.pi * n) / dE
        R = lambda L: mp.e ** (Lam * L) + c1 * mp.e ** (E1 * L) / K + nu2 / K ** 2
        L = mp.findroot(R, L0)
        w = L / lk
        scale = abs(mp.e ** (Lam * L))
        print(f"  K=1e{int(mp.log10(K))}: |R|/|kappa-term| = {mp.nstr(abs(R(L)) / scale, 3)}, "
              f"w = {mp.nstr(w, 5)}, |w - w*| = {mp.nstr(abs(w - ws), 3)}, in S: {in_S(w)}, "
              f"|L - L0| = {mp.nstr(abs(L - L0), 3)}")
        assert in_S(w) and abs(R(L)) / scale < mp.mpf(10) ** -20 and abs(w - ws) < 3 / lk
print("zeros in the corner sector for every K, although (CC) and (u-dom) fail")
