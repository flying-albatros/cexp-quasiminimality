"""Check of the image lemma behind Proposition HQ2 (GLOBAL_N4.md §2).

D is an affine complex curve in E_C = C^2, R(eta) := Re(w eta) in R^2, for a fixed w in C^x.
(a) A branch at infinity with a non-real direction e: R(D) contains the exterior of a disc.
(b) A real direction xi = e1 with a simple tangency (eta1 = k s^2 + O(s), eta2 = s): R(D) is the
    complement of a parabolic region around ONE half-line of R xi, of direction sign(Re(k/w)).
For a ray from a base point in direction (cos phi, sin phi) we test whether its points at
distance L lie in R(D), by solving Re(w eta(s)) = x for s with Newton's method from many starts.
"""
import numpy as np

rng = np.random.default_rng(1)
w = 0.7 - 1.1j


def solve(F, J, x, starts):
    for s0 in starts:
        s = s0
        for _ in range(60):
            f = F(s) - x
            if np.hypot(*f) < 1e-10 * (1 + np.hypot(*x)):
                return s
            Jm = J(s)
            try:
                d = np.linalg.solve(Jm, f)
            except np.linalg.LinAlgError:
                break
            s = s - (d[0] + 1j * d[1])
            if abs(s) > 1e9:
                break
    return None


def make(eta, deta):
    def F(s):
        z = w * eta(s)
        return np.array([z[0].real, z[1].real])

    def J(s):  # real Jacobian of s = a + ib -> R(eta(s))
        dz = w * deta(s)
        return np.array([[dz[0].real, -dz[0].imag], [dz[1].real, -dz[1].imag]])
    return F, J


def test(eta, deta, L_list, phis, label, scale):
    F, J = make(eta, deta)
    print(label)
    for phi in phis:
        d = np.array([np.cos(phi), np.sin(phi)])
        hits = []
        for L in L_list:
            x = 3.0 * np.array([0.3, -0.2]) + L * d
            starts = []
            for sc in scale(L):
                starts += [sc * np.exp(2j * np.pi * kk / 24) for kk in range(24)]
                starts += list(sc * (rng.normal(size=8) + 1j * rng.normal(size=8)))
            hits.append(solve(F, J, x, starts) is not None)
        print(f"  ray direction {np.degrees(phi):7.1f} deg:  hit at L = "
              + " ".join(f"{L:g}:{'y' if h else 'n'}" for L, h in zip(L_list, hits)))


L_list = [1e2, 1e3, 1e4, 1e5]
phis = np.radians([0, 45, 90, 135, 180, 225, 270, 315])

e = np.array([1.0, 0.4 + 0.9j])          # a non-real asymptotic direction
c = np.array([0.5 - 0.2j, 1.3])
test(lambda s: s * e + c + np.array([0.2, -0.1]) / s,
     lambda s: e - np.array([0.2, -0.1]) / s**2,
     L_list, phis, "(a) eta = s e + c + O(1/s), e non-real:", lambda L: [L / 3, L, 3 * L])

k = w * (0.6 + 0.8j)
gamma = k / w
print(f"(b) Re(k/w) = {gamma.real:+.3f}: the excluded half-line should be at "
      f"{0 if gamma.real > 0 else 180} deg")
test(lambda s: np.array([k * s**2 + (0.3 + 0.2j) * s + 0.4, s]),
     lambda s: np.array([2 * k * s + (0.3 + 0.2j), 1.0 + 0j]),
     L_list, phis, "    eta = (k s^2 + (0.3+0.2i) s + 0.4, s):",
     lambda L: [np.sqrt(L) / 3, np.sqrt(L), 3 * np.sqrt(L), L / 3, L, 3 * L])

# exact image for the parabola: X <= |g|^2 Y^2 / Re g - Re(...) with g = k/w (here w*eta1 = k*w s^2):
# check on a grid against the closed form of the excluded region, for eta1 = k s^2, eta2 = s.
F, J = make(lambda s: np.array([k * s**2, s]), lambda s: np.array([2 * k * s, 1.0 + 0j]))
gp = (k * w) / w**2   # Re(w*k*s^2) with s = (Y + i tau)/w gives Re(gp (Y + i tau)^2)
bad = 0
for X in np.linspace(-50, 50, 21):
    for Y in np.linspace(-7, 7, 15):
        inside_excl = (np.sign(gp.real) * X > abs(gp)**2 * Y**2 / abs(gp.real) + 1e-6)
        s = solve(F, J, np.array([X, Y]),
                  [5 * np.exp(2j * np.pi * kk / 16) for kk in range(16)]
                  + [0.5 * np.exp(2j * np.pi * kk / 8) for kk in range(8)])
        if (s is not None) == inside_excl:
            bad += 1
print(f"    exact parabola eta = (k s^2, s): image = complement of the parabolic region"
      f" sign(Re g) X > |g|^2 Y^2/|Re g|, g = k/w;  mismatches on a 21 x 15 grid: {bad}")
