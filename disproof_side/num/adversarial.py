# Adversarial search for an EAC failure in the open region (n = 3, dim pi_1 = 2, not L x W).
#
# Family (unknowns y1, y2; parameters theta = (x, c, d)):
#   G1 = c0 + c1 e^{y1} + c2 e^{y2} + c3 e^{x y1} + c4 y1 y2
#   G2 = d0 + d1 e^{y1} + d2 e^{y2} + d3 e^{x y2} + d4 y1 + d5 y2^2
# In EAC terms z = (y1, y2, x y1, x y2) modulo the linear relations: open region, with mixing.
#
# Why this search is meaningful: on a COMPACT set of parameters, if every member had an isolated
# solution then (Hurwitz) m(theta) = min |y| over solutions would be bounded.  An EAC failure
# inside the family must show up as m(theta) -> infinity.  So we MAXIMISE m.
#
# Run A: coefficient moduli confined to [0.3, 3] (uniformly non-degenerate family).
# Run B: moduli allowed down to 1e-4: lets the optimiser degenerate, to see WHERE it goes.
import numpy as np, warnings, sys, time
from scipy.optimize import differential_evolution
warnings.filterwarnings("ignore")
rng = np.random.default_rng(11)
STARTS = rng.uniform(-6, 6, (300, 2)) + 1j * rng.uniform(-6, 6, (300, 2))
CAP = 15.0

def unpack(t):
    x = t[0] + 1j * t[1]
    r = np.exp(t[2:13]); ph = t[13:24]
    co = r * np.exp(1j * ph)
    return x, co[:5], co[5:]

def solutions(x, c, d, starts, iters=60, box=25.0):
    Y = starts.copy()
    for _ in range(iters):
        y1, y2 = Y[:, 0], Y[:, 1]
        E1, E2, Ex1, Ex2 = np.exp(y1), np.exp(y2), np.exp(x * y1), np.exp(x * y2)
        G1 = c[0] + c[1]*E1 + c[2]*E2 + c[3]*Ex1 + c[4]*y1*y2
        G2 = d[0] + d[1]*E1 + d[2]*E2 + d[3]*Ex2 + d[4]*y1 + d[5]*y2**2
        a = c[1]*E1 + c[3]*x*Ex1 + c[4]*y2;  b = c[2]*E2 + c[4]*y1
        e = d[1]*E1 + d[4];                  f = d[2]*E2 + d[3]*x*Ex2 + 2*d[5]*y2
        det = a*f - b*e
        Y = Y - np.column_stack([(f*G1 - b*G2)/det, (-e*G1 + a*G2)/det])
        Y[~np.isfinite(Y)] = 1e3
    y1, y2 = Y[:, 0], Y[:, 1]
    G1 = c[0] + c[1]*np.exp(y1) + c[2]*np.exp(y2) + c[3]*np.exp(x*y1) + c[4]*y1*y2
    G2 = d[0] + d[1]*np.exp(y1) + d[2]*np.exp(y2) + d[3]*np.exp(x*y2) + d[4]*y1 + d[5]*y2**2
    ok = (np.abs(G1) + np.abs(G2) < 1e-9) & (np.abs(Y).max(axis=1) < box)
    return Y[ok]

def m(t):
    x, c, d = unpack(t)
    S = solutions(x, c, d, STARTS)
    return -(min(CAP, np.linalg.norm(S, axis=1).min()) if len(S) else CAP)

def run(lo_log, label, seed):
    bounds = [(-3, 3), (-2, 2)] + [(lo_log, np.log(3))] * 11 + [(0, 2*np.pi)] * 11
    t0 = time.time()
    res = differential_evolution(m, bounds, maxiter=50, popsize=12, seed=seed, tol=0,
                                 polish=False, updating="deferred", workers=4)
    x, c, d = unpack(res.x)
    big = rng.uniform(-12, 12, (6000, 2)) + 1j * rng.uniform(-12, 12, (6000, 2))
    S = solutions(x, c, d, big, iters=80, box=40.0)
    mv = np.linalg.norm(S, axis=1).min() if len(S) else np.inf
    print(f"[{label}] {time.time()-t0:.0f}s, optimiser's best m = {-res.fun:.2f}; "
          f"recheck with 6000 starts in |y|<40: m = {mv:.2f}, solutions found {len(S)}")
    print(f"   x = {x:.3f};  |c| = {np.round(np.abs(c),4)};  |d| = {np.round(np.abs(d),4)}")
    return res.x

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "A"
    if which == "A":
        for s in (1, 2):
            run(np.log(0.3), f"A seed {s}", s)
    else:
        for s in (1, 2):
            run(np.log(1e-4), f"B seed {s}", s)
