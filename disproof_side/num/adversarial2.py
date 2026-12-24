# Iteration 2 of the adversarial search: block the escape routes found in iteration 1.
#  * coefficient moduli kept in [0.3, 3] (no equation may degenerate to a constant);
#  * x kept at distance >= 0.15 from p/q with q <= 3 (no rational-frequency degeneration).
# Families (unknowns y1, y2, parameter x):
#  A  : G1 = c0 + c1 e^{y1} + c2 e^{y2} + c3 e^{x y1} + c4 y1 y2
#       G2 = d0 + d1 e^{y1} + d2 e^{y2} + d3 e^{x y2} + d4 y1 + d5 y2^2
#  C  : (iterated exponential)
#       G1 = c0 + c1 e^{y1} + c2 e^{e^{y1}} + c3 y2 + c4 e^{x y2}
#       G2 = d0 + d1 e^{y2} + d2 y1 y2 + d3 e^{x y1} + d4 e^{y1+y2} + d5 y1^2
# Regions for x:  "real"  = Re x in [-3,3], Im x in [-0.05, 0.05]  (the e^{xy} loophole)
#                 "full"  = Re x in [-3,3], Im x in [-2, 2]
import numpy as np, warnings, sys, time
from scipy.optimize import differential_evolution
warnings.filterwarnings("ignore")
rng = np.random.default_rng(12)
STARTS = rng.uniform(-6, 6, (300, 2)) + 1j * rng.uniform(-6, 6, (300, 2))
CAP = 15.0
RATS = np.array(sorted({p / q for q in (1, 2, 3) for p in range(-9, 10)}))

def GA(x, c, d, y1, y2):
    return (c[0] + c[1]*np.exp(y1) + c[2]*np.exp(y2) + c[3]*np.exp(x*y1) + c[4]*y1*y2,
            d[0] + d[1]*np.exp(y1) + d[2]*np.exp(y2) + d[3]*np.exp(x*y2) + d[4]*y1 + d[5]*y2**2)
def GC(x, c, d, y1, y2):
    return (c[0] + c[1]*np.exp(y1) + c[2]*np.exp(np.exp(y1)) + c[3]*y2 + c[4]*np.exp(x*y2),
            d[0] + d[1]*np.exp(y2) + d[2]*y1*y2 + d[3]*np.exp(x*y1) + d[4]*np.exp(y1+y2)
            + d[5]*y1**2)
FAM = {"A": GA, "C": GC}

def solutions(G, x, c, d, starts, iters=60, box=25.0, h=1e-5):
    Y = starts.copy()
    for _ in range(iters):
        y1, y2 = Y[:, 0], Y[:, 1]
        g1, g2 = G(x, c, d, y1, y2)
        p1, p2 = G(x, c, d, y1 + h, y2); m1, m2 = G(x, c, d, y1 - h, y2)
        q1, q2 = G(x, c, d, y1, y2 + h); n1, n2 = G(x, c, d, y1, y2 - h)
        a, e = (p1 - m1) / (2*h), (p2 - m2) / (2*h)
        b, f = (q1 - n1) / (2*h), (q2 - n2) / (2*h)
        det = a*f - b*e
        Y = Y - np.column_stack([(f*g1 - b*g2)/det, (-e*g1 + a*g2)/det])
        Y[~np.isfinite(Y)] = 1e3
        Y[np.abs(Y) > 1e3] = 1e3
    g1, g2 = G(x, c, d, Y[:, 0], Y[:, 1])
    ok = (np.abs(g1) + np.abs(g2) < 1e-9) & (np.abs(Y).max(axis=1) < box)
    return Y[ok]

def unpack(t):
    x = t[0] + 1j*t[1]; co = np.exp(t[2:13]) * np.exp(1j*t[13:24])
    return x, co[:5], co[5:]

def obj(t, fam):
    G = FAM[fam]
    x, c, d = unpack(t)
    if np.min(np.abs(x - RATS)) < 0.15:
        return 0.0                          # forbidden region: worst possible score
    S = solutions(G, x, c, d, STARTS)
    return -(min(CAP, np.linalg.norm(S, axis=1).min()) if len(S) else CAP)

if __name__ == "__main__":
    fam, region = sys.argv[1], sys.argv[2]
    G = FAM[fam]
    im = 0.05 if region == "real" else 2.0
    bounds = [(-3, 3), (-im, im)] + [(np.log(0.3), np.log(3))]*11 + [(0, 2*np.pi)]*11
    for seed in (1, 2):
        t0 = time.time()
        res = differential_evolution(obj, bounds, args=(fam,), maxiter=120, popsize=12, seed=seed,
                                     tol=0, polish=False, updating="deferred", workers=4)
        x, c, d = unpack(res.x)
        big = rng.uniform(-12, 12, (6000, 2)) + 1j*rng.uniform(-12, 12, (6000, 2))
        S = solutions(G, x, c, d, big, iters=80, box=40.0)
        mv = np.linalg.norm(S, axis=1).min() if len(S) else np.inf
        print(f"[{fam}/{region} seed {seed}] {time.time()-t0:.0f}s: best m = {-res.fun:.2f}; "
              f"recheck (6000 starts, |y|<40): m = {mv:.2f}, {len(S)} converged; "
              f"x = {x:.3f}, dist to p/q (q<=3) = {np.min(np.abs(x-RATS)):.3f}; "
              f"min coeff modulus = {min(np.abs(c).min(), np.abs(d).min()):.2f}")
