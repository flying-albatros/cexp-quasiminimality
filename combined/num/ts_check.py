"""Lemma TS (DENSITY_N4.md, section 2): lattice points in thin slabs around cones in R^3.

In lattice coordinates the slab around the cone Sigma = graph of sigma (homogeneous of degree 1)
over a sector Omega of R^2 is {x3 - sigma(x1, x2) in [s1, s2]}. We compare three cones:
  (L) the irrational plane sigma = sqrt(2) x1 + sqrt(3) x2;
  (Q) a curved cone, sigma = sqrt(x1^2 + 3 x2^2) (not linear: its gradient is not constant);
  (R) the rational plane sigma = (x1 + 2 x2)/3.
Over the sector Omega = {1/3 <= x2/x1 <= 1, x1 > 0} and |x| <= T we count
  N(T; s1, s2) := #{x in Z^2 cap Omega : |x| <= T, frac(-sigma(x)) in [s1, s2]}
= the number of lattice points p in the slab with offset in [s1, s2].
Checks:
 (b) N(T; s1, s2)/#(Z^2 cap Omega cap B_T) -> s2 - s1 for (L) and (Q) (Lemma TS(b): >= c T^2);
 (a) the mechanism of TS(a): for (L) and (Q) the fraction of lattice points with
     ||sigma(x) + c|| < eta is about 2 eta, uniformly in the shift c, so a graph within eta of
     Sigma carries about 2 eta T^2 lattice points; for (R) the fraction is 1/3 for every
     eta < 1/6 (lattice planes), which is why the lemma needs Sigma in no rational plane;
 (w) the window estimate (*) of step 2: on windows of length rho along x2 the fraction of hits
     is within the Erdos-Turan bound, except on windows whose direction is near a rational slope.
"""
import numpy as np

cones = {
    "L": lambda x1, x2: np.sqrt(2.0) * x1 + np.sqrt(3.0) * x2,
    "Q": lambda x1, x2: np.sqrt(x1 * x1 + 3.0 * x2 * x2),
    "R": lambda x1, x2: (x1 + 2.0 * x2) / 3.0,
}


def sector_points(T):
    x1 = np.arange(1, T + 1, dtype=np.float64)
    pts = []
    for a in x1:
        lo, hi = int(np.ceil(a / 3.0)), int(np.floor(a))
        b = np.arange(lo, hi + 1, dtype=np.float64)
        b = b[a * a + b * b <= T * T]
        pts.append(np.stack([np.full_like(b, a), b], axis=1))
    return np.concatenate(pts)


def frac(x):
    return x - np.floor(x)


print("(b) fraction of sector lattice points whose slab offset frac(-sigma) lies in [s1, s2]")
for T in (500, 1000, 2000, 4000):
    P = sector_points(T)
    line = "  T = %5d  #points = %8d " % (T, len(P))
    for name in ("L", "Q"):
        f = frac(-cones[name](P[:, 0], P[:, 1]))
        for (s1, s2) in ((0.2, 0.3), (0.5, 0.52)):
            r = np.mean((f >= s1) & (f <= s2))
            line += " %s[%.2f,%.2f]: %.4f" % (name, s1, s2, r)
    print(line)
    for name in ("L", "Q"):
        f = frac(-cones[name](P[:, 0], P[:, 1]))
        assert abs(np.mean((f >= 0.2) & (f <= 0.3)) - 0.1) < 0.01
        assert abs(np.mean((f >= 0.5) & (f <= 0.52)) - 0.02) < 0.004

print("\n(a) fraction of lattice points with ||sigma(x) + c|| < eta, max and min over 50 shifts c")
cs = np.linspace(0, 1, 50, endpoint=False)
dev = {}
for T in (1000, 2000, 4000):
    P = sector_points(T)
    for name in ("L", "Q", "R"):
        sig = cones[name](P[:, 0], P[:, 1])
        for eta in (0.05, 0.01):
            fr = np.array([np.mean(np.abs(frac(sig + c + 0.5) - 0.5) < eta) for c in cs])
            print("  T = %4d  %s  eta = %.3f   2 eta = %.4f   min %.4f   max %.4f"
                  % (T, name, eta, 2 * eta, fr.min(), fr.max()))
            dev[(T, name, eta)] = np.abs(fr - 2 * eta).max() / (2 * eta)
            if name == "L":
                assert dev[(T, name, eta)] < 0.02
            if name == "R":
                assert abs(fr.max() - 1.0 / 3.0) < 3e-3
for eta in (0.05, 0.01):
    d = [dev[(T, "Q", eta)] for T in (1000, 2000, 4000)]
    print("  Q, eta = %.2f: max relative deviation from 2 eta at T = 1000, 2000, 4000: %s"
          % (eta, ", ".join("%.3f" % x for x in d)))
    assert d[2] < d[0]
print("  (Q) converges slowly: near directions where the slope of sigma along x2 is a rational")
print("  with small denominator, windows are not equidistributed (the set Bad(M, eta) of step 2).")
print("  (R): for eta < 1/6 the best shift catches a third of all lattice points, whatever eta.")

print("\n(w) windows of length rho = 2000 along x2 at norm ~ 1e10 (so the curvature term rho^2/|x|")
print("    is below eta, as in step 4): hits of ||sigma(l, x2)|| < eta = 0.01, versus 2 eta rho;")
print("    windows whose slope is within 0.005 of (1/m)Z for some m <= 20 are skipped (Bad(M, eta))")
rho, eta = 2000, 0.01
rng = np.random.default_rng(3)
for name in ("L", "Q"):
    devs, nbad = [], 0
    for _ in range(400):
        l = float(rng.integers(10 ** 10, 2 * 10 ** 10))
        x20 = float(np.floor(l * rng.uniform(1 / 3, 1)))
        x2 = x20 + np.arange(rho, dtype=np.float64)
        sig = cones[name](np.full_like(x2, l), x2)
        beta = cones[name](l, x20 + 1.0) - cones[name](l, x20)
        near = min(abs(m * beta - round(m * beta)) for m in range(1, 21))
        if near < 0.005:
            nbad += 1
            continue
        hits = np.mean(np.abs(frac(sig + 0.5) - 0.5) < eta)
        devs.append(abs(hits - 2 * eta))
    devs = np.array(devs)
    print("  %s: 400 windows, %d skipped; |hits/rho - 2 eta|: mean %.4f, 90%% quantile %.4f,"
          " max %.4f" % (name, nbad, devs.mean(), np.quantile(devs, 0.9), devs.max()))
    assert devs.mean() < 0.003 and np.quantile(devs, 0.9) < 0.006
print("OK")
