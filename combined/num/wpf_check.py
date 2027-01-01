"""Checks for combined/PRODUCT_MASS.md (Theorems RIG and WPF). Double precision, fixed seeds.

Part 1: contacts of a hypersurface {f = 0} without imaginary points with a spanning fan of rays.
Part 2: contacts of Z = {f(x) = g(z)} in C^3 x C^3, f, g: C^3 -> C^2 homogeneous, with a product of
        two fans, in cases that Lemma PSY does not cover (weights p:q odd).
Part 3: the same for split Z (no contact expected) and a near-split family.
"""
import numpy as np
from itertools import combinations_with_replacement as cwr

FAN = np.vstack([np.eye(3), -np.ones(3)])


def polys(rng, d, m=2):
    """m random complex forms of degree d in 3 variables."""
    mons = list(cwr(range(3), d))
    return mons, rng.normal(size=(m, len(mons))) + 1j * rng.normal(size=(m, len(mons)))


def restrict(F, base, u):
    """Coefficients (ascending) of F_l(base + s u)."""
    mons, c = F
    d = len(mons[0])
    out = np.zeros((c.shape[0], d + 1), complex)
    for k, mon in enumerate(mons):
        p = np.array([1 + 0j])
        for i in mon:
            p = np.convolve(p, [base[i], u[i]])
        out += np.outer(c[:, k], p)
    return out


def solve(a, b):
    """Solutions (s,t) of a_l(s) - b_l(t) = 0, l = 1, 2."""
    ds, dt = a.shape[1] - 1, b.shape[1] - 1
    # eliminate the top power of t: q(s,t) = lam1*eq1 + lam2*eq2 has no t^dt
    lam = np.array([b[1, dt], -b[0, dt]])
    A, B = lam @ a, lam @ b            # A(s) - B(t) = 0, deg B <= dt - 1
    N = ds * dt
    R = 1.5
    pts = R * np.exp(2j * np.pi * np.arange(N + 1) / (N + 1))
    vals = []
    for s in pts:                      # product over the roots t of eq 1 of the other equation
        p = b[0].copy()
        p[0] -= np.polyval(a[0][::-1], s)
        rt = np.roots(p[::-1])
        vals.append(np.prod(np.polyval(A[::-1], s) - np.polyval(B[::-1], rt)))
    co = np.fft.fft(vals) / (N + 1) / R ** np.arange(N + 1)
    sol = []
    for s in np.roots(co[::-1]):
        p = b[0].copy()
        p[0] -= np.polyval(a[0][::-1], s)
        rt = np.roots(p[::-1])
        t = rt[np.argmin(abs(np.polyval(A[::-1], s) - np.polyval(B[::-1], rt)))]
        v = np.array([s, t])
        for _ in range(6):
            e = np.array([np.polyval(a[l][::-1], v[0]) - np.polyval(b[l][::-1], v[1])
                          for l in (0, 1)])
            J = np.array([[np.polyval(np.polyder(a[l][::-1]), v[0]),
                           -np.polyval(np.polyder(b[l][::-1]), v[1])] for l in (0, 1)])
            v = v - np.linalg.solve(J, e)
        sol.append(v)
    return np.array(sol)


def distinct(sol):
    return all(abs(sol[i] - sol[j]).max() > 1e-7 for i in range(len(sol)) for j in range(i))


def count(rng, F, G, trials):
    """Mean number of contacts for Gaussian imaginary parts theta; share with none."""
    tot, none, bad = 0, 0, 0
    for _ in range(trials):
        th = rng.normal(size=6)
        x0, z0 = 1j * th[:3], 1j * th[3:]
        c = 0
        for u in FAN:
            a = restrict(F, x0, u)
            for v in FAN:
                sol = solve(a, restrict(G, z0, v))
                bad += not distinct(sol)
                c += int(np.sum((sol[:, 0].real > 0) & (sol[:, 1].real > 0)))
        tot += c
        none += c == 0
    return tot / trials, none / trials, bad


print("Part 1: f = y1^2 + y2^2 - 1, fan e1, e2, -(1,1)")
rng = np.random.default_rng(1)
rays = np.array([[1, 0], [0, 1], [-1, -1]])
for R in (0.5, 2, 8):
    cnt = 0
    for _ in range(4000):
        th = R * rng.uniform(-1, 1, 2)
        for u in rays:
            r = np.roots([u @ u, 2j * th @ u, -(th @ th) - 1])
            cnt += np.sum(r.real > 1e-9)
    print(f"  quadric without imaginary points, |theta| < {R}: mean contacts {cnt / 4000:.3f}")

print("Part 2: Z = {f(x) = g(z)}, degrees (deg f, deg g), weights deg g : deg f")
for (df, dg) in ((1, 3), (3, 1), (3, 3), (3, 5)):
    for seed in (1, 2, 3):
        rng = np.random.default_rng(100 * df + 10 * dg + seed)
        F, G = polys(rng, df), polys(rng, dg)
        m, no, bad = count(rng, F, G, 40)
        print(f"  degrees ({df},{dg}) seed {seed}: mean contacts {m:7.3f}, share of theta"
              f" without contact {no:.3f}, unresolved {bad}")

print("Part 3: f(x) = eps-perturbation: eps*f(x) = g(z), degrees (3,3)")
rng = np.random.default_rng(7)
F, G = polys(rng, 3), polys(rng, 3)
for eps in (1, 1e-2, 1e-4):
    m, no, bad = count(np.random.default_rng(8), (F[0], eps * F[1]), G, 40)
    print(f"  eps = {eps:g}: mean contacts {m:.3f}, share without {no:.3f}, unresolved {bad}")
hits = 0
for _ in range(400):                   # eps = 0: g(i theta + t v) = 0, two equations for one t
    z0 = 1j * rng.normal(size=3)
    for v in FAN:
        b = restrict(G, z0, v)
        r0, r1 = np.roots(b[0][::-1]), np.roots(b[1][::-1])
        hits += np.min(abs(r0[:, None] - r1[None, :])) < 1e-6
print(f"  eps = 0 (split, N x Y): contacts for {hits} of 1600 (theta, ray)")
