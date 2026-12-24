"""X = {y1^2+y2^2+y3^2+y4^2 = x, y4 = a.(y1,y2,y3)}, a = b + i c.  C_X = quadric cone, no real points.
For v in R^4, is v in Re(C_X)?  zeta = v + i w, w in R^4:
  linear:  w4 = c.v' + b.w',  c.w' = b.v' - v4
  Im Phi1: v'.w' + v4 w4 = 0
  Re Phi1: |w'|^2 + w4^2 = |v|^2
w' lies on a line (two planes in R^3); the last equation is a quadratic on that line."""
import numpy as np

def in_A(v, b, c):
    vp, v4 = v[:3], v[3]
    # planes: c.w' = b.vp - v4 ;  (vp + v4 b).w' = -v4 c.vp
    n1, d1 = c, b @ vp - v4
    n2, d2 = vp + v4 * b, -v4 * (c @ vp)
    N = np.array([n1, n2])
    if np.linalg.matrix_rank(N) < 2:
        return None
    w0 = np.linalg.lstsq(N, np.array([d1, d2]), rcond=None)[0]
    dirn = np.cross(n1, n2); dirn /= np.linalg.norm(dirn)
    # |w0 + t dirn|^2 + (c.vp + b.(w0 + t dirn))^2 = |v|^2
    A2 = 1 + (b @ dirn) ** 2
    A1 = 2 * (w0 @ dirn) + 2 * (c @ vp + b @ w0) * (b @ dirn)
    A0 = w0 @ w0 + (c @ vp + b @ w0) ** 2 - v @ v
    return A1 ** 2 - 4 * A2 * A0          # >= 0  iff  v in Re(C_X)

rng = np.random.default_rng(1)
for trial in range(6):
    b, c = rng.normal(size=3), rng.normal(size=3) * rng.uniform(0.2, 2)
    V = rng.normal(size=(20000, 4)); V /= np.linalg.norm(V, axis=1)[:, None]
    disc = np.array([in_A(v, b, c) for v in V])
    frac = np.mean(disc >= 0)
    # search for a 2-plane Pi with Pi ∩ A = {0}
    best = None
    for _ in range(3000):
        P = np.linalg.qr(rng.normal(size=(4, 2)))[0]
        ph = np.linspace(0, np.pi, 90)
        d = np.array([in_A(P @ np.array([np.cos(t), np.sin(t)]), b, c) for t in ph])
        m = d.max()
        if best is None or m < best[0]:
            best = (m, P)
    print(f"trial {trial}: |c|={np.linalg.norm(c):.2f}  fraction of S^3 in Re(C_X): {frac:.3f}   "
          f"best plane: max disc on its circle = {best[0]:.3f}  ({'MISSES A' if best[0] < 0 else 'meets A'})")
