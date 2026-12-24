# Constructions 7 and 8 (Round 6).
#  7. Light cone: V = {Phi = x} x L, L a line in (C^x)^3, Phi = y1^2 + y2^2 - y3^2.  Phi_d vanishes on
#     the real light cone, which contains lattice points (3,4,5): on those sheets |Phi| grows only
#     linearly, the escape route Proposition D had to exclude.
#     Prediction: for every x there are solutions on every far sheet t*(3,4,5), near the points of L
#     where s1^3 s2^4 = s3^5 (there 3 y1 + 4 y2 - 5 y3 is a multiple of 2 pi i).
#  8. W a surface: V = X x W in C^4 x (C^x)^4, W = {a.s = 1, b.s = 1}, X = {Phi1 = x, Phi2 = 0}
#     (n = 4, dim pi_1 = 2; ends of exp^{-1}(W) are 2-dimensional).
import numpy as np, warnings; warnings.filterwarnings("ignore")
rng = np.random.default_rng(31)

def newton(F, Y, iters=80, h=1e-6, cap=1e3):
    n = Y.shape[1]
    for _ in range(iters):
        F0 = F(Y)
        J = np.empty(Y.shape + (n,), dtype=complex)
        for j in range(n):
            e = np.zeros(n); e[j] = h
            J[:, :, j] = (F(Y + e) - F(Y - e)) / (2*h)
        bad = ~(np.isfinite(J).all(axis=(1, 2)) & np.isfinite(F0).all(axis=1))
        J[bad] = np.eye(n); F0[bad] = 0                       # park diverged starts
        sc = np.abs(J).max(axis=(1, 2)) + 1e-300
        bad = np.abs(np.linalg.det(J / sc[:, None, None])) < 1e-13
        J[bad] = np.eye(n); F0[bad] = 0                       # park (near-)singular starts
        step = np.linalg.solve(J, F0[:, :, None])[:, :, 0]
        Y = Y - step; Y[~np.isfinite(Y)] = 1e3; Y[np.abs(Y) > cap] = cap
    r = np.abs(F(Y)).sum(1)
    return Y[(r < 1e-8 * max(1, cap / 1e3)) & (np.abs(Y).max(1) < cap / 2)]

def track(F_of_x, y, x0, x1, steps=300):
    for t in np.linspace(0, 1, steps + 1)[1:]:
        S = newton(F_of_x(x0 + t*(x1 - x0)), y[None], iters=8)
        if len(S) == 0: return None
        y = S[0]
    S = newton(F_of_x(x1), y[None], iters=30)
    return S[0] if len(S) else None

def scan(F_of_x, xs, dim, imspan, label):
    found, misses = {}, []
    for x in xs:
        Y = rng.uniform(-5, 5, (3000, dim)) + 1j*rng.uniform(-imspan, imspan, (3000, dim))
        S = newton(F_of_x(x), Y)
        if len(S): found[x] = S[np.argmin(np.linalg.norm(S, axis=1))]
        else: misses.append(x)
    rescued = 0
    for x in misses:
        for x0 in sorted(found, key=lambda z: abs(z - x))[:6]:
            if track(F_of_x, found[x0], x0, x) is not None: rescued += 1; break
    ms = [np.linalg.norm(v) for v in found.values()]
    print(f"[{label}] {len(xs)} targets: random starts found solutions for {len(found)}; "
          f"{len(misses)} misses, {rescued} of them reached by continuation; "
          f"min|y| over targets {min(ms):.1f}..{max(ms):.1f}")

# ---------- Construction 7 ----------
a = rng.normal(size=3) + 1j*rng.normal(size=3); b = rng.normal(size=3) + 1j*rng.normal(size=3)
def F7(x):
    return lambda Y: np.column_stack([np.exp(Y) @ a - 1, np.exp(Y) @ b - 1,
                                      Y[:,0]**2 + Y[:,1]**2 - Y[:,2]**2 - x])
xs = [u + 1j*v for u in np.linspace(-60, 60, 7) for v in np.linspace(-60, 60, 7)] + \
     list(np.linspace(-150, 150, 11))
scan(F7, xs, 3, 40, "7 light cone, grid")
# far sheets along the isotropic lattice vector k = t*(3,4,5)
A = np.array([a, b]); s0 = np.linalg.lstsq(A, np.ones(2), rcond=None)[0]
d = np.linalg.svd(A)[2][-1].conj()                 # direction of the line L: A d = 0
P = np.polynomial.polynomial
lin = [P.Polynomial([s0[i], d[i]]) for i in range(3)]
poly = lin[0]**3 * lin[1]**4 - lin[2]**5           # s1^3 s2^4 - s3^5 on L
pts = [s0 + tau*d for tau in poly.roots()]
k = np.array([3, 4, 5])
for x in [0, 25 + 40j, -100j]:
    counts = []
    for t in [5, 10, 20, 40, 100, 1000]:
        # sheet correction j with 3 j1 + 4 j2 - 5 j3 = -m, where 3 log p1 + 4 log p2 - 5 log p3 = 2 pi i m
        ms_ = [np.round(np.imag(k @ (np.log(p) * np.array([1, 1, -1]) * 0 + np.log(p) * np.array([1, 1, 1])) * 0
               + (3*np.log(p[0]) + 4*np.log(p[1]) - 5*np.log(p[2])).imag / (2*np.pi))) for p in pts]
        starts = np.array([np.log(p) + 2j*np.pi*(-m*np.array([3, -2, 0]) + t*k) for p, m in zip(pts, ms_)])
        starts = np.concatenate([starts + 2j*np.pi*np.array(dk) for dk in
                                 [(0,0,0), (0,0,1), (0,1,0), (1,0,0), (0,0,-1)]])
        S = newton(F7(x), starts, cap=1e6)
        # keep solutions that stayed on the sheet they started from (within one sheet per coordinate)
        on_sheet = [s for s in S if np.min(np.abs(s.imag[None, :] - starts.imag).max(1)) < 2*np.pi]
        counts.append(f"t={t}: {len(np.unique(np.round(np.array(on_sheet),6), axis=0)) if on_sheet else 0}")
    print(f"   x = {x}: solutions found on the far sheet t*(3,4,5): " + ", ".join(counts))

# ---------- Construction 8 ----------
a4 = rng.normal(size=4) + 1j*rng.normal(size=4); b4 = rng.normal(size=4) + 1j*rng.normal(size=4)
def F8(x):
    return lambda Y: np.column_stack([np.exp(Y) @ a4 - 1, np.exp(Y) @ b4 - 1,
                                      Y[:,0]*Y[:,1] + Y[:,2]*Y[:,3] - x,
                                      Y[:,0]**2 - Y[:,1]*Y[:,2] + Y[:,3]])
xs = [u + 1j*v for u in np.linspace(-40, 40, 7) for v in np.linspace(-40, 40, 7)] + \
     list(np.linspace(-100, 100, 11))
scan(F8, xs, 4, 25, "8 W a surface, grid")
