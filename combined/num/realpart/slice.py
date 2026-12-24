"""Exact great-circle slices of K = S(Re C) for C = {z^T S1 z = z^T S2 z = 0} in C^4 (k = 2, degree 4).
For a real 2-plane Q, K ∩ S(Q) = {±ell(theta)} where, for each theta, the real hyperplane m(theta)^perp
(containing Q) cuts C in 4 complex lines C zeta_i, and ell = Re(i zeta/<m',zeta>) is the line P_zeta ∩ Q."""
import numpy as np
def make_cone(rng):
    sym = lambda: (lambda S: (S + S.T) / 2)(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))
    return sym(), sym()
def slice_angles(S1, S2, q1, q2, r1, r2, T=4000):
    th = np.linspace(0, np.pi, T, endpoint=False)
    mp = np.cos(th)[:, None] * r1 + np.sin(th)[:, None] * r2            # m'(theta), (T,4)
    Bm = np.stack([np.broadcast_to(q1, mp.shape), np.broadcast_to(q2, mp.shape), mp], axis=2)   # (T,4,3)
    A = [np.einsum('tia,ij,tjb->tab', Bm, S, Bm) for S in (S1, S2)]     # (T,3,3) restricted conics
    a = [M[:, 0, 0] for M in A]; h = [M[:, 0, 1] for M in A]; b = [M[:, 1, 1] for M in A]
    g = [M[:, 0, 2] for M in A]; f = [M[:, 1, 2] for M in A]; c = [M[:, 2, 2] for M in A]
    def poly_mul(x, y):  # batch polynomial multiply, coefficient arrays (T,deg+1) low->high
        out = np.zeros((x.shape[0], x.shape[1] + y.shape[1] - 1), complex)
        for i in range(x.shape[1]):
            out[:, i:i + y.shape[1]] += x[:, i:i + 1] * y
        return out
    def pad(x, n): return np.concatenate([x, np.zeros((x.shape[0], n - x.shape[1]), complex)], axis=1)
    Bp = [np.stack([2 * g[j], 2 * h[j]], 1) for j in range(2)]           # B_j(p2) = 2g + 2h p2
    Cp = [np.stack([c[j], 2 * f[j], b[j]], 1) for j in range(2)]         # C_j(p2)
    U = Cp[1] * a[0][:, None] - Cp[0] * a[1][:, None]                    # a1 C2 - a2 C1  (deg 2)
    V = Bp[1] * a[0][:, None] - Bp[0] * a[1][:, None]                    # a1 B2 - a2 B1  (deg 1)
    W = poly_mul(Bp[0], Cp[1]) - poly_mul(Bp[1], Cp[0])                  # B1 C2 - B2 C1  (deg 3)
    R = pad(poly_mul(U, U), 5) - pad(poly_mul(V, W), 5)                  # resultant, deg 4 in p2
    lead = R[:, 4]
    comp = np.zeros((len(th), 4, 4), complex)
    comp[:, 1:, :3] = np.eye(3)
    comp[:, :, 3] = -R[:, :4] / lead[:, None]
    p2 = np.linalg.eigvals(comp)                                         # (T,4)
    Uv = U[:, :1] + U[:, 1:2] * p2 + U[:, 2:3] * p2 ** 2
    Vv = V[:, :1] + V[:, 1:2] * p2
    p1 = -Uv / Vv                       # from a2*eq1 - a1*eq2:  (a2B1-a1B2) p1 + (a2C1-a1C2) = 0
    # eigvals returns roots in arbitrary order: re-order each row to continue the branches of the previous
    # row (greedy nearest-neighbour matching on (p1,p2) in C^2), so columns are continuous branches
    import itertools
    perms = np.array(list(itertools.permutations(range(4))))
    Z = np.stack([p1, p2], axis=2)                                       # (T,4,2)
    Zn = Z / (1 + np.linalg.norm(Z, axis=2, keepdims=True))            # bounded copy used only for matching
    for t in range(1, len(th)):
        cost = np.linalg.norm(Zn[t - 1][None, :, :] - Zn[t][perms], axis=2).sum(1)
        pbest = perms[np.argmin(cost)]
        Z[t] = Z[t, pbest]; Zn[t] = Zn[t, pbest]
    p1, p2 = Z[..., 0], Z[..., 1]
    d = np.stack([np.imag(p1), np.imag(p2)], axis=2)                    # ell direction in (q1,q2) coords (sign irrelevant)
    alpha = np.mod(np.arctan2(d[..., 1], d[..., 0]), np.pi)             # (T,4) angles mod pi
    # closing join theta=pi -> theta=0: same 4 lines, possibly permuted; append matched row
    cost = np.abs(np.mod(alpha[-1][None, :] - alpha[0][perms] + np.pi / 2, np.pi) - np.pi / 2).sum(1)
    alpha = np.concatenate([alpha, alpha[0][perms[np.argmin(cost)]][None, :]], axis=0)
    return th, alpha
def hits(alpha, lo, hi):
    """does the swept set of line-angles (mod pi) meet the open angular interval (lo,hi) mod pi?
    consecutive samples are joined by the shorter arc (mod pi)."""
    a0 = alpha[:-1]; a1 = alpha[1:]       # last row is the matched closing row (theta = pi)
    da = np.mod(a1 - a0 + np.pi / 2, np.pi) - np.pi / 2
    L = (hi - lo) % np.pi
    s = np.mod(a0 - lo, np.pi)            # position of start relative to lo
    e = s + da
    inside = lambda u: (np.mod(u, np.pi) > 0) & (np.mod(u, np.pi) < L)
    # segment [s, e] (real line, then mod pi) meets (0, L) + k pi ?
    mn, mx = np.minimum(s, e), np.maximum(s, e)
    k = np.floor(mn / np.pi)
    hit = inside(s) | inside(e) | (mx - mn >= np.pi) | (np.floor(mx / np.pi) > k) & (mx > (k + 1) * np.pi) | \
          ((mn < k * np.pi + L) & (mx > k * np.pi))
    return bool(hit.any())
def frame(x, y=None, rng=None):
    """orthonormal q1,q2 spanning Q (q1 = x direction) and r1,r2 spanning Q^perp"""
    if y is None: y = rng.normal(size=4)
    M = np.linalg.qr(np.stack([x, y] + list(np.eye(4)[:2]), axis=1))[0]
    q1, q2, r1, r2 = M.T
    if q1 @ x < 0: q1 = -q1
    return q1, q2, r1, r2
def member(S1, S2, x, rng, T=4000, tol=None):
    """x in K iff the line angle of x (0 in its own frame) is swept by some branch.
    Use tol=1e-9 (exact crossing test); a larger tol counts near-misses as hits."""
    q1, q2, r1, r2 = frame(x, None, rng)
    th, al = slice_angles(S1, S2, q1, q2, r1, r2, T)
    eps = tol if tol else 1e-3
    return hits(al, -eps, eps)
def visible(S1, S2, x, y, T=4000):
    """short geodesic [x,y] avoids K ?"""
    q1, q2, r1, r2 = frame(x, y)
    th, al = slice_angles(S1, S2, q1, q2, r1, r2, T)
    ang = np.arctan2(y @ q2, y @ q1)       # angle of y in the frame (x has angle 0)
    lo, hi = (0.0, ang) if ang > 0 else (ang, 0.0)
    return not hits(al, lo, hi)
