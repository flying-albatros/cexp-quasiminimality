"""Lemma RH (PRODUCTS_SURFACE.md, section 2i): contacts over a direction v of a real hyperplane.

C' = {g = 0} is a cone in H (x) C, with H = R^3 (the hyperplane x4 = 0 of R^4).
For v in H and u in v^perp, the points zeta = i*u + tau*v of C' have Re zeta = (Re tau) v.
A root tau with Re tau != 0 is a non-real contact over +v or -v.
Lemma RH: such contacts exist for an open set of u (an arc of contacts) unless v is
exceptional: C' a plane through v, or C' real with every real line through [v] meeting P(C')
only in real points.

For each (g, v) we sample u = cos(t) a + sin(t) b over t in [0, pi), with (a, b) an orthonormal
basis of v^perp, solve g(i u + tau v) = 0 for tau, and report the fraction of t with a root
|Re tau| > 1e-7. At the contacts we also check that grad g is not a complex multiple of a real
vector, so that R(zeta) = R e4* (the hypothesis R(zeta) = R n0 of Lemma W8): we report the median,
over sampled contacts, of the distance of the unit gradient from the complex multiples of real
vectors. It is small only near the real points of C'.
"""
import numpy as np

rng = np.random.default_rng(7)
N_T = 720


def coeffs_in_tau(g, u, v, deg):
    """Coefficients (highest first) of tau -> g(i u + tau v), by an FFT over a circle."""
    M = 4 * (deg + 1)
    R = 1.3
    w = np.exp(2j * np.pi * np.arange(M) / M)
    vals = np.array([g(1j * u + R * wk * v) for wk in w])
    c = np.fft.fft(vals) / M  # c[j] = coefficient of tau^j times R^j
    c = np.array([c[j] / R ** j for j in range(deg + 1)])
    c[np.abs(c) < 1e-11] = 0.0
    while len(c) > 1 and c[-1] == 0:
        c = c[:-1]
    return c[::-1]


def grad(g, z, h=1e-6):
    e = np.eye(3)
    return np.array([(g(z + h * e[k]) - g(z - h * e[k])) / (2 * h) for k in range(3)])


def real_multiple_defect(w):
    """min over phases of |Im(e^{i phi} w)| / |w|: zero iff w is a complex multiple of a real vector."""
    w = w / np.linalg.norm(w)
    phis = np.linspace(0, np.pi, 2001)
    return min(np.linalg.norm(np.imag(np.exp(1j * p) * w)) for p in phis)


def run(name, g, deg, v, expect):
    v = np.asarray(v, float)
    v = v / np.linalg.norm(v)
    a = np.linalg.svd(v[None, :])[2][1]
    b = np.cross(v, a)
    hits, maxre, defects = 0, 0.0, []
    for t in np.linspace(0, np.pi, N_T, endpoint=False):
        u = np.cos(t) * a + np.sin(t) * b
        c = coeffs_in_tau(g, u, v, deg)
        if len(c) < 2:
            continue
        roots = np.roots(c)
        good = [r for r in roots if abs(r.real) > 1e-7]
        if good:
            hits += 1
            r = max(good, key=lambda r: abs(r.real))
            maxre = max(maxre, abs(r.real))
            zeta = 1j * u + r * v
            assert abs(g(zeta)) < 1e-8 * max(1.0, np.linalg.norm(zeta) ** deg)
            if hits % 12 == 1:
                defects.append(real_multiple_defect(grad(g, zeta)))
    frac = hits / N_T
    status = "contacts" if hits else "none"
    ok = (hits > 0) == expect
    dmed = float(np.median(defects)) if defects else float("nan")
    print(f"{name:44s} v={np.round(v, 3)}  fraction of t with contacts {frac:.3f}  "
          f"max|Re tau| {maxre:.3f}  median grad-defect {dmed:.3f}  [{status}] {'OK' if ok else 'FAIL'}")
    assert ok
    if expect:
        assert dmed > 1e-2
    return frac


a_c = 0.3 + 0.8j
cases = []
# 1. Type (N): a non-real conic cone without real points.
gN = lambda z: z[0] ** 2 + z[1] ** 2 + a_c * z[2] ** 2
for v in [(1, 0, 0), (0, 0, 1), (0.4, -0.7, 0.3), (1, 1, 1)]:
    cases.append(("type (N) conic z1^2+z2^2+(0.3+0.8i)z3^2", gN, 2, v, True))
# 2. A random non-real cubic.
C3 = rng.normal(size=10) + 1j * rng.normal(size=10)
mons = [(i, j, 3 - i - j) for i in range(4) for j in range(4 - i)]
g3 = lambda z: sum(c * z[0] ** i * z[1] ** j * z[2] ** k for c, (i, j, k) in zip(C3, mons))
for v in [(1, 0, 0), (0.2, 0.9, -0.4), (-0.5, 0.1, 0.8)]:
    cases.append(("random non-real cubic", g3, 3, v, True))
# 3. A non-real plane through e1: span_C(e1, e2 + i e3) = {z3 = i z2}.
gP = lambda z: z[2] - 1j * z[1]
cases.append(("non-real plane span(e1, e2+ie3), v = e1", gP, 1, (1, 0, 0), False))
cases.append(("non-real plane span(e1, e2+ie3), v = e2", gP, 1, (0, 1, 0), True))
cases.append(("non-real plane span(e1, e2+ie3), v generic", gP, 1, (0.3, 0.5, -0.8), True))
# 4. The real light cone: exceptional exactly for timelike and lightlike v.
gL = lambda z: z[0] ** 2 + z[1] ** 2 - z[2] ** 2
cases.append(("light cone, timelike v", gL, 2, (0.3, 0.2, 1), False))
cases.append(("light cone, lightlike v (on the cone)", gL, 2, (0.6, 0.8, 1), False))
cases.append(("light cone, spacelike v", gL, 2, (1, 0.2, 0.3), True))
# 5. A real non-dividing cubic: y^2 z = x^3 + x z^2 + z^3, one real branch. No exceptional v.
gND = lambda z: z[1] ** 2 * z[2] - z[0] ** 3 - z[0] * z[2] ** 2 - z[2] ** 3
for v in [(0, 0, 1), (-0.68, 0, 1), (5, 0, 1), (0, 1, 0), (0.3, 0.4, 1)]:
    cases.append(("real non-dividing cubic y^2z=x^3+xz^2+z^3", gND, 3, v, True))
# 6. A real dividing cubic: y^2 z = x^3 - x z^2, an oval over [-1, 0] and an odd branch.
gD = lambda z: z[1] ** 2 * z[2] - z[0] ** 3 + z[0] * z[2] ** 2
cases.append(("real dividing cubic, v inside the oval", gD, 3, (-0.5, 0.1, 1), False))
cases.append(("real dividing cubic, v on the oval", gD, 3, (-1, 0, 1), False))
cases.append(("real dividing cubic, v between the branches", gD, 3, (0.5, 0, 1), True))
cases.append(("real dividing cubic, v beyond the odd branch", gD, 3, (2, 0, 1), True))

for c in cases:
    run(*c)
print("all", len(cases), "cases as Lemma RH predicts")
