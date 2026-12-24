"""Independent check of slice membership: for random x, locate the theta where a branch of the slice sweep
crosses the direction of x, refine by bisection, recover zeta in C with Re(zeta) ∝ x by solving the two
conics directly (least squares, no slice code), and report the residuals."""
import numpy as np, sys
from scipy.optimize import least_squares
import slice as SL
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 2
rng = np.random.default_rng(seed)
S1, S2 = SL.make_cone(rng)
def angles_at(fr, ths):
    old = SL.np.linspace
    try:
        SL.np.linspace = lambda a, b, T, endpoint=False: ths
        return SL.slice_angles(S1, S2, *fr, T=len(ths))[1][:-1]
    finally:
        SL.np.linspace = old
def crossing_theta(x, T=20000):
    fr = SL.frame(x, None, rng)
    th, al = SL.slice_angles(S1, S2, *fr, T)
    rel = np.mod(al[:-1] + np.pi / 2, np.pi) - np.pi / 2       # branch angles relative to x
    for i in range(4):
        idx = np.where((np.sign(rel[:-1, i]) != np.sign(rel[1:, i])) & (np.abs(rel[:-1, i] - rel[1:, i]) < 0.5))[0]
        if len(idx):
            t0, t1 = th[idx[0]], th[idx[0] + 1]
            a0 = rel[idx[0], i]                                     # value of the crossing branch at t0
            for _ in range(50):
                tm = 0.5 * (t0 + t1)
                rb = np.mod(angles_at(fr, np.array([tm])) + np.pi / 2, np.pi) - np.pi / 2
                am = rb[0, np.argmin(abs(rb[0] - a0))]               # follow the same branch (continuity)
                if np.sign(a0) != np.sign(am): t1 = tm
                else: t0, a0 = tm, am
            return 0.5 * (t0 + t1), fr
    return None
def zeta_from(th, fr, x):
    q1, q2, r1, r2 = fr
    mp = np.cos(th) * r1 + np.sin(th) * r2
    B = np.stack([q1, q2, mp], 1)
    A1, A2 = B.T @ S1 @ B, B.T @ S2 @ B
    best = None
    for _ in range(200):
        def Fp(u):
            p = np.r_[u[0] + 1j * u[1], u[2] + 1j * u[3], 1.0]
            e = np.array([p @ A1 @ p, p @ A2 @ p]); return np.r_[e.real, e.imag]
        r = least_squares(Fp, rng.normal(size=4) * rng.choice([0.3, 1, 3, 10, 30]), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.linalg.norm(r.fun) < 1e-12:
            p = np.r_[r.x[0] + 1j * r.x[1], r.x[2] + 1j * r.x[3], 1.0]
            z = B @ p; z = 1j * z / (mp @ z)                       # rotate so that Re z lies in span(q1,q2)
            v = z.real / np.linalg.norm(z.real)
            err = min(np.linalg.norm(v - x), np.linalg.norm(v + x))
            if best is None or err < best[0]: best = (err, z)
    return best
for trial in range(12):
    x = rng.normal(size=4); x /= np.linalg.norm(x)
    w = crossing_theta(x)
    if w is None: print("  no crossing: x not in K"); continue
    err, z = zeta_from(*w, x)
    z = z / np.linalg.norm(z.real) * np.sign(z.real @ x)
    print(f"  x in K: witness zeta with Re zeta = x up to {err:.1e}; |Q1|={abs(z@S1@z):.1e} |Q2|={abs(z@S2@z):.1e}; "
          f"|Im zeta|/|Re zeta| = {np.linalg.norm(z.imag):.1f}", flush=True)
