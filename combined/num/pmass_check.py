"""Checks for combined/POSITIVE_MASS.md (section 8).

Part 1: boundary complexes: (Bal), Hodge index, Lemma RDE(a) on Example SR5, Theorem PM(a).
Part 2: linear spaces: some cone has a contact on an open set of theta iff (E) holds (Prop. NRP).
Part 3: (TC): the contacts of a non-real cone near i*xi are those of its tangent space.
Part 4: Proposition HB on the rank-one cone (n = 6): contacts survive translations a -> 0.
Part 5: Proposition PF (n = 5, r = 2): a non-real cone, finite over the base, has contacts.
"""
import numpy as np

rng = np.random.default_rng(20261231)


# ---------- complexes: vertices v_i, edges (i, j, w), self-intersections ----------
def sr5_complex():
    """W = {(a, 1+a, 2+a, c, a+c)}: lines a=0, a=-1, a=-2, c=0, a+c=0, infinity;
    blow up the 4-fold point at infinity (Q1) and the triple point (0, 0) (Q0)."""
    e = np.eye(5, dtype=int)
    v = [e[0], e[1], e[2], e[3], e[4], -e.sum(0)]
    v += [e[0] + e[1] + e[2] - e.sum(0), e[0] + e[3] + e[4]]
    A0, A1, A2, C, S, INF, Q1, Q0 = range(8)
    edges = [(Q1, A0), (Q1, A1), (Q1, A2), (Q1, INF), (Q0, A0), (Q0, C), (Q0, S),
             (A1, C), (A1, S), (A2, C), (A2, S), (C, INF), (S, INF)]
    selfint = [1 - 2, 1 - 1, 1 - 1, 1 - 1, 1 - 1, 1 - 1, -1, -1]
    return np.array(v), edges, selfint


def tensor_complex():
    """n = 6: W = {(t, t-b1, t-b2, t-b3, s, t+s)}: base a generic line in (C*)^4."""
    e = np.eye(6, dtype=int)
    v = [e[0], e[1], e[2], e[3], e[4], e[5], -e.sum(0)]
    v += [e[0] + e[1] + e[2] + e[3] - e.sum(0), e[0] + e[4] + e[5]]
    A0, A1, A2, A3, C, S, INF, Q1, Q0 = range(9)
    edges = [(Q1, A0), (Q1, A1), (Q1, A2), (Q1, A3), (Q1, INF), (Q0, A0), (Q0, C), (Q0, S)]
    edges += [(a, b) for a in (A1, A2, A3) for b in (C, S)] + [(C, INF), (S, INF)]
    selfint = [1 - 2, 0, 0, 0, 0, 0, 0, -1, -1]
    return np.array(v), edges, selfint


def generic_plane_complex(n):
    """W a generic affine plane in C^n: n + 1 lines in general position."""
    e = np.eye(n, dtype=int)
    v = list(e) + [-e.sum(0)]
    edges = [(i, j) for i in range(n + 1) for j in range(i + 1, n + 1)]
    return np.array(v), edges, [1] * (n + 1)


def intersection_matrix(v, edges, selfint):
    Q = np.diag(np.array(selfint, dtype=float))
    for i, j in edges:
        Q[i, j] = Q[j, i] = 1
    return Q


# ---------- solving two polynomial equations in two unknowns ----------
def solve2(f, d, tol=1e-7):
    """All solutions of f(w1, w2) = 0 (two polynomials of total degree <= d), numerically."""
    N = d * d + 1
    pts = np.exp(2j * np.pi * np.arange(N) / N) * 1.3
    s = np.exp(2j * np.pi * np.arange(d + 1) / (d + 1))
    det = []
    for p in pts:
        vals = np.array([f(p, x) for x in s])          # (d+1, 2)
        c = np.array([np.fft.fft(vals[:, k]) / (d + 1) for k in (0, 1)])  # coefficients in w2
        S = np.zeros((2 * d, 2 * d), complex)
        for r in range(d):
            S[r, r:r + d + 1] = c[0][::-1]
            S[d + r, r:r + d + 1] = c[1][::-1]
        det.append(np.linalg.det(S))
    coef = np.fft.fft(det) / N / 1.3 ** np.arange(N)
    coef[abs(coef) < 1e-11 * abs(coef).max()] = 0
    out = []
    for w1 in np.roots(coef[::-1]):
        vals = np.array([f(w1, x) for x in s])
        c = np.array([np.fft.fft(vals[:, k]) / (d + 1) for k in (0, 1)])
        for k in (0, 1):
            ck = c[k].copy()
            ck[abs(ck) < 1e-11 * abs(ck).max()] = 0
            for w2 in np.roots(ck[::-1]):
                w = np.array([w1, w2])
                for _ in range(30):
                    F = f(*w)
                    h = 1e-6
                    J = np.array([(f(w[0] + h, w[1]) - f(w[0] - h, w[1])) / (2 * h),
                                  (f(w[0], w[1] + h) - f(w[0], w[1] - h)) / (2 * h)]).T
                    if abs(np.linalg.det(J)) < 1e-13:
                        break
                    step = np.linalg.solve(J, F)
                    w = w - step
                    if abs(step).max() < 1e-13:
                        break
                if abs(f(*w)).max() < 1e-9 * (1 + abs(w).max() ** d) and \
                        all(abs(w - u).max() > tol * (1 + abs(w).max()) for u in out):
                    out.append(w)
    return out


def contacts(F, d, v, edges, theta, a, radius=np.inf, centre=0):
    """Contacts y = i theta + a + w1 v_i + w2 v_j of {F = 0} with the relint of sigma_ij + a."""
    found = []
    for i, j in edges:
        g = lambda x, y: F(1j * theta + a + x * v[i] + y * v[j])
        for w in solve2(g, d):
            y = 1j * theta + a + w[0] * v[i] + w[1] * v[j]
            if w[0].real > 0 and w[1].real > 0 and np.linalg.norm(y - centre) < radius:
                found.append((i, j, y))
    return found


# ---------- Part 1 ----------
print("Part 1: boundary complexes")
for name, (v, edges, si) in [("SR5", sr5_complex()), ("tensor, n = 6", tensor_complex()),
                             ("generic plane, n = 5", generic_plane_complex(5))]:
    Q = intersection_matrix(v, edges, si)
    ev = np.linalg.eigvalsh(Q)
    print(f"  {name}: |Q V| = {abs(Q @ v).max():.0f} (balancing with self-intersections), "
          f"signs of Q: + {np.sum(ev > 1e-9)}, - {np.sum(ev < -1e-9)}, 0 {np.sum(abs(ev) < 1e-9)}")
v, edges, si = sr5_complex()
mx = 0
for a in (-1, 2, 3):
    for b in (-2, 3, 0.5):
        L = np.array([[1, 0, -a, 0, 0], [0, 1, -b, 0, 0]])
        mx = max(mx, max(abs(np.linalg.det(L @ np.array([v[i], v[j]]).T)) for i, j in edges))
print(f"  SR5: max |det(L V_sigma)| over the 9 components and {len(edges)} cones = {mx:.1e}"
      " -> leading count 0 at every component")
# Lemma RDE(a) against the rank of L dlog at random points of W
def dlogW(a, c):
    s = np.array([a, 1 + a, 2 + a, c, a + c])
    return np.array([[1, 1, 1, 0, 1], [0, 0, 0, 1, 1]]).T / s[:, None]
agree = 0
for trial in range(200):
    if trial % 2:
        L = np.zeros((2, 5), complex)
        L[:, :3] = rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3))
    else:
        L = rng.normal(size=(2, 5)) + 1j * rng.normal(size=(2, 5))
    a, c = rng.normal(size=2) + 1j * rng.normal(size=2)
    r1 = abs(np.linalg.det(L @ dlogW(a, c))) > 1e-9
    r2 = max(abs(np.linalg.det(L @ np.array([v[i], v[j]]).T)) for i, j in edges) > 1e-9
    agree += r1 == r2
print(f"  Lemma RDE(a): rank L dlog = 2 iff some det(L V_sigma) != 0: {agree}/200 random L agree")

# ---------- Part 2 ----------
print("Part 2: linear T = ker L (n = 5): fraction of theta with a contact, over 2000 theta")


def lin_count(L, v, edges, theta, radius=np.inf):
    n = 0
    for i, j in edges:
        M = L @ np.array([v[i], v[j]]).T
        if abs(np.linalg.det(M)) > 1e-9:
            w = np.linalg.solve(M, -1j * L @ theta)
            y = 1j * theta + w[0] * v[i] + w[1] * v[j]
            n += w[0].real > 1e-12 and w[1].real > 1e-12 and np.linalg.norm(y) < radius
    return n


def cx(k):
    return rng.normal(size=k) + 1j * rng.normal(size=k)


for name, (v, edges, si) in [("SR5 surface", sr5_complex()),
                             ("generic plane", generic_plane_complex(5))]:
    for kind in ("R = 0", "R = line", "ray in T, R = 0", "cylindrical along e4, e5"):
        worst, zero = 1.0, 0
        for t in range(12):
            L = np.array([cx(5), cx(5)])
            if kind == "R = line":
                L[0] = rng.normal(size=5)
            if kind.startswith("ray"):
                L[:, 1] = 0                                # e2 in T, a ray of both fans
            if kind.startswith("cyl"):
                L[:, 3:] = 0
            fr = np.mean([lin_count(L, v, edges, rng.normal(size=5)) > 0 for _ in range(2000)])
            worst = min(worst, fr)
            zero += fr == 0
        print(f"  {name:14s} {kind:26s}: smallest fraction {worst:.3f}, zero for {zero}/12 L")

# ---------- Part 3 ----------
print("Part 3: (TC) at a smooth real point with (E), n = 5, generic plane")
v, edges, si = generic_plane_complex(5)
xi = np.array([1.0, 2.0, -1.0, 0.5, 1.5])
Q1, Q2 = [(lambda A: (A + A.T) / 2)(rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5)))
          for _ in range(2)]
P = np.outer(xi, xi) / (xi @ xi) ** 2
Q1, Q2 = Q1 - (xi @ Q1 @ xi) * P, Q2 - (xi @ Q2 @ xi) * P
F = lambda y: np.array([y @ Q1 @ y, y @ Q2 @ y])
L = np.array([2 * Q1 @ xi, 2 * Q2 @ xi])
for K in (1e2, 3e2, 1e3):
    ok = tot = 0
    for t in range(40):
        th = rng.normal(size=5)
        near = contacts(F, 2, v, edges, K * xi + th, np.zeros(5), radius=10,
                        centre=1j * K * xi)
        ok += len(near) == lin_count(L, v, edges, th, 10)
        tot += len(near)
    print(f"  K = {K:.0e}: contacts near i K xi = contacts of the tangent space for {ok}/40 theta"
          f" (mean number {tot / 40:.2f})")

# ---------- Part 4 ----------
print("Part 4: the rank-one cone B(z)y21 = A(z)y11, B(z)y22 = A(z)y12 (n = 6, R = <e5, e6>)")
v, edges, si = tensor_complex()
F = lambda y: np.array([y[5] * y[2] - (y[4] + (0.7 + 0.6j) * y[5]) * y[0],
                        y[5] * y[3] - (y[4] + (0.7 + 0.6j) * y[5]) * y[1]])
pt = np.concatenate([cx(2), [0, 0], cx(2)])
A, B = pt[4] + (0.7 + 0.6j) * pt[5], pt[5]
pt[2], pt[3] = A / B * pt[0], A / B * pt[1]
L = np.array([[-A, 0, B, 0, -pt[0], pt[2] - (0.7 + 0.6j) * pt[0]],
              [0, -A, 0, B, -pt[1], pt[3] - (0.7 + 0.6j) * pt[1]]])
print(f"  (E) at a random point: max |det(L V_sigma)| = "
      f"{max(abs(np.linalg.det(L @ np.array([v[i], v[j]]).T)) for i, j in edges):.2f}")
adir = rng.normal(size=6)
thetas = [rng.uniform(-1, 1, size=6) for _ in range(60)]
for eps in (0.3, 0.1, 0.03, 0.01, 0.003):
    c = [len(contacts(F, 2, v, edges, th, eps * adir, radius=4)) for th in thetas]
    print(f"  |a| ~ {eps:<6}: mean number of contacts with |y| < 4 per theta in [-1,1]^6: "
          f"{np.mean(c):.3f}")

# ---------- Part 5 ----------
print("Part 5: non-real cones finite over y' (n = 5, R = <e4, e5>, SR5 surface)")
v, edges, si = sr5_complex()
for name, F in [
        ("y4^2 = y1^2 + i y2 y3, y5 = i y1", lambda y: np.array(
            [y[3] ** 2 - y[0] ** 2 - 1j * y[1] * y[2], y[4] - 1j * y[0]])),
        ("y4^2 = y1 y2, y5^2 = -y3^2 + (1+i) y1 y2", lambda y: np.array(
            [y[3] ** 2 - y[0] * y[1], y[4] ** 2 + y[2] ** 2 - (1 + 1j) * y[0] * y[1]])),
        ("y4 = y1, y5^2 = y1^2 + y2^2 + y3^2 (real)", lambda y: np.array(
            [y[3] - y[0], y[4] ** 2 - y[0] ** 2 - y[1] ** 2 - y[2] ** 2]))]:
    c = [len(contacts(F, 2, v, edges, rng.normal(size=5), np.zeros(5))) for _ in range(60)]
    print(f"  {name}: mean number of contacts {np.mean(c):.2f}, positive for "
          f"{np.mean(np.array(c) > 0):.2f} of theta")
