"""
ciex_check.py -- the complete-intersection replacement for the example of GLOBAL_N4.md 1.1.

X = {y2 = -sqrt(2) y1,  y1^3 = y3^2 + y4^2 + y3} in C^4,
W = {w2 = w1 + 2,  w4 = w1 + w3} in (C^x)^4.

Part A (exact, sympy):
  A1  cone ideal: top forms of a Groebner basis generate (y2 + sqrt2*y1, y1^3), so C = 3*Pi_C,
      Pi = span(e3, e4); for the old example {y2 = y1^2, y3 = y1^3} the cone ideal is
      (y1^2, y1*y2, y2^2 - y1*y3), with no linear form (not a complete intersection).
  A2  deg X = 3 (a generic plane meets X in 3 points).
  A3  additive freeness: the affine-linear functions vanishing on X are the multiples of
      y2 + sqrt2*y1 (numerical rank on sample points), which is not a rational relation.
  A4  no rational u != 0 with X + C u = X (rotundity, Proposition RS).
  A5  W: (E) fails at Pi (rank of (dlog w1, dlog w2) on W is 1); W free; W not invariant
      under any 1-dim subtorus; the fibres W_{w'} are lines w4 = w1 + w3.
  A6  (B2): the fibre conic (y3 + 1/2)^2 + y4^2 = y1^3 + 1/4 is smooth and irreducible unless
      y1^3 = -1/4.
Part B (numerics, numpy + mpmath):
  B1  zeros of the quotient function g(y) = e^{-sqrt2 y} - e^{y} - 2 (exponential points of
      X' x W'), counted against (1 + sqrt2) T / pi.
  B2  for each quotient zero, the number of exponential points on the fibre conic with
      ||y|| <= R (argument principle on an annulus in the parameter tau of the conic);
      N(R) for R = 25 ... 1600, the fitted exponent, N(R)/R^{5/3} and N(R)/R^2.
  B3  explicit exponential points of X x W at 50 digits, with residuals.
Norm used for counting: ||y||^2 = 3|y1|^2 + |y3 + 1/2|^2 + |y4|^2 (equal to |y|^2 up to the
bounded shift of y3, since |y2|^2 = 2|y1|^2).
"""
import numpy as np
import mpmath as mp
import sympy as sp

print("=" * 78)
print("Part A: exact checks")
print("=" * 78)
y1, y2, y3, y4 = Y = sp.symbols('y1 y2 y3 y4')
r2 = sp.sqrt(2)


def top_form(p):
    P = sp.Poly(sp.expand(p), *Y)
    d = P.total_degree()
    return sp.expand(sum(c * sp.prod([v ** e for v, e in zip(Y, m)])
                         for m, c in zip(P.monoms(), P.coeffs()) if sum(m) == d))


# A1: cone ideals
I_new = [y2 + r2 * y1, y1 ** 3 - y3 ** 2 - y4 ** 2 - y3]
G_new = sp.groebner(I_new, *Y, order='grevlex', extension=True)
tops_new = [top_form(g) for g in G_new.exprs]
print("A1 new X: Groebner basis:", G_new.exprs)
print("   top forms:", tops_new)
G_tops = sp.groebner(tops_new, *Y, order='grevlex', extension=True)
G_ref = sp.groebner([y2 + r2 * y1, y1 ** 3], *Y, order='grevlex', extension=True)
print("   ideal of top forms == (y2 + sqrt2*y1, y1^3):", G_tops.exprs == G_ref.exprs)
print("   the top forms are a regular sequence (Z has dim 2): Z(y2+sqrt2 y1, y1^3) = {y1=y2=0},"
      " length 3")
I_old = [y2 - y1 ** 2, y3 - y1 ** 3]
G_old = sp.groebner(I_old, *Y, order='grevlex')
tops_old = [top_form(g) for g in G_old.exprs]
print("A1 old X {y2=y1^2, y3=y1^3}: top forms of Groebner basis:", tops_old)
print("   degree-1 top forms:", [t for t in tops_old if sp.Poly(t, *Y).total_degree() == 1])
print("   tops of the given equations:", [top_form(p) for p in I_old],
      "-> Z = {y1 = 0}, of dimension 3: not a complete intersection in the notes' sense")

# A2: degree via a random plane
rng = np.random.default_rng(1)
a = [sp.Rational(int(v), 7) for v in rng.integers(-20, 20, 5)]
b = [sp.Rational(int(v), 5) for v in rng.integers(-20, 20, 5)]
L1 = a[0] + a[1] * y1 + a[2] * y2 + a[3] * y3 + a[4] * y4
L2 = b[0] + b[1] * y1 + b[2] * y2 + b[3] * y3 + b[4] * y4
sol = sp.solve([I_new[0], L1, L2], [y2, y3, y4], dict=True)[0]
cub = sp.Poly(sp.expand(I_new[1].subs(sol)), y1)
print("A2 restriction of X to a random plane is a polynomial in y1 of degree", cub.degree(),
      "with", len(sp.Poly(cub).nroots()), "roots -> deg X = 3")

# A3: affine-linear relations on X (numerical rank)
pts = []
for _ in range(12):
    t1 = complex(*rng.normal(size=2)); t3 = complex(*rng.normal(size=2))
    t4 = np.sqrt(t1 ** 3 - t3 ** 2 - t3)
    pts.append([1, t1, -np.sqrt(2) * t1, t3, t4])
Mx = np.array(pts)
sv = np.linalg.svd(Mx, compute_uv=True)
null = sv[2].conj()[-1]
null = null / null[2]
print("A3 singular values of [1, y1, y2, y3, y4] on 12 points of X:", np.round(sv[1], 6))
print("   null vector (normalised, coefficient of y2 = 1):", np.round(null, 12),
      "= (0, sqrt2, 1, 0, 0): not a multiple of a rational vector")

# A4: X + C u = X for rational u
u1, u2, u3, u4, s = sp.symbols('u1 u2 u3 u4 s')
print("A4 invariance of y2 + sqrt2*y1 needs u2 + sqrt2*u1 = 0, i.e. u1 = u2 = 0 for rational u")
Q = y3 ** 2 + y4 ** 2 + y3
dQ = sp.expand(Q.subs({y3: y3 + s * u3, y4: y4 + s * u4}) - Q)
eqs = sp.Poly(dQ, y3, y4, s).coeffs()
print("   Q(y + s u) - Q(y) = 0 identically forces", sp.solve(eqs, [u3, u4], dict=True))

# A5: W
w1, w3 = sp.symbols('w1 w3')
Wpar = [w1, w1 + 2, w3, w1 + w3]
J = sp.Matrix([[sp.diff(sp.log(Wpar[k]), v) for v in (w1, w3)] for k in range(2)])
print("A5 (E) at Pi: det of d(log w1, log w2)/d(w1, w3) on W =", sp.simplify(J.det()),
      "(rank 1: W' = {w2 = w1 + 2} is a curve, Pi in R(W))")
print("   W free: w1, w1 + 2, w3, w1 + w3 are pairwise non-associate irreducibles, so no"
      " monomial in them is constant")
print("   T_u-invariance would need w2 - w1 = 2 and w4 - w1 - w3 = 0 to be stable under"
      " w -> lam^u w: forces u = 0 (checked by hand in MULT_PLANES.md 5)")
print("   fibre over w' = (w1, w1 + 2): {w4 = w1 + w3}, a free line in (C^x)^2; punctures at"
      " w3 -> 0 (e3), w4 -> 0 (e4), w3, w4 -> oo (-e3-e4)")

# A6: (B2)
F = (y3 + sp.Rational(1, 2)) ** 2 + y4 ** 2 - (y1 ** 3 + sp.Rational(1, 4))
print("A6 fibre conic minus (y1^3 + 1/4):", sp.expand(F - (y3 ** 2 + y4 ** 2 + y3 - y1 ** 3)),
      "-> smooth irreducible conic iff y1^3 != -1/4")

print()
print("=" * 78)
print("Part B: numerics")
print("=" * 78)
SQ2 = np.sqrt(2.0)


def g(y):
    return np.exp(-SQ2 * y) - np.exp(y) - 2


def quotient_zeros(T):
    """All zeros of g with |Im y| <= T (they lie in -6 < Re y < 6)."""
    mp.mp.dps = 30
    found = []
    for x0 in np.arange(-3, 3.01, 0.75):
        for t0 in np.arange(-T - 1, T + 1.01, 0.4):
            try:
                z = mp.findroot(lambda y: mp.exp(-mp.sqrt(2) * y) - mp.exp(y) - 2,
                                mp.mpc(x0, t0), tol=1e-25, maxsteps=50)
            except Exception:  # noqa: BLE001
                continue
            z = complex(z)
            if abs(z.imag) <= T and abs(z.real) < 6 and abs(g(z)) < 1e-9:
                if all(abs(z - w) > 1e-6 for w in found):
                    found.append(z)
    return sorted(found, key=lambda v: v.imag)


def winding(fun, path):
    """Winding number of fun along a closed path given as an array (refined until steps small)."""
    while True:
        vals = fun(path)
        ph = np.angle(vals)
        d = np.diff(np.concatenate([ph, ph[:1]]))
        d = (d + np.pi) % (2 * np.pi) - np.pi
        if np.max(np.abs(d)) < 0.5:
            return int(round(np.sum(d) / (2 * np.pi)))
        n = len(path)
        path = np.interp(np.arange(2 * n) / 2, np.arange(n + 1),
                         np.concatenate([path, path[:1]]).real) + 1j * np.interp(
            np.arange(2 * n) / 2, np.arange(n + 1), np.concatenate([path, path[:1]]).imag)


T_count = 60.0
qz = quotient_zeros(T_count)
# argument-principle check on the rectangle [-6, 6] x [-T, T]
nb = 40000
edges = np.concatenate([
    np.linspace(-6 - 1j * T_count, 6 - 1j * T_count, nb, endpoint=False),
    np.linspace(6 - 1j * T_count, 6 + 1j * T_count, nb, endpoint=False),
    np.linspace(6 + 1j * T_count, -6 + 1j * T_count, nb, endpoint=False),
    np.linspace(-6 + 1j * T_count, -6 - 1j * T_count, nb, endpoint=False)])
print(f"B1 zeros of g with |Im y| <= {T_count}: Newton found {len(qz)}, argument principle"
      f" {winding(g, edges)}, (1 + sqrt2) T / pi = {(1 + SQ2) * T_count / np.pi:.2f}")
print("   Re y of the zeros lies in [%.3f, %.3f]" % (min(z.real for z in qz),
                                                     max(z.real for z in qz)))
print("   five zeros:", [f"{z.real:.6f}{z.imag:+.6f}i" for z in qz[len(qz) // 2:len(qz) // 2 + 5]])


def fibre_count(y1v, R):
    """Exponential points (y3, y4) on the conic over y1v with ||y|| <= R."""
    rho = np.sqrt(complex(y1v) ** 3 + 0.25)
    kappa = (R ** 2 - 3 * abs(y1v) ** 2) / abs(rho) ** 2
    if kappa <= 1:
        return 0
    rp = np.sqrt(kappa + np.sqrt(kappa ** 2 - 1))
    rm = 1 / rp
    c1 = complex(y1v) + 1j * np.pi

    def Ffun(tau):
        t3 = -0.5 + rho * (tau + 1 / tau) / 2 + 1j * np.pi
        t4 = rho * (tau - 1 / tau) / 2j
        T = np.vstack([t4, t3, np.full_like(t4, c1)])
        M = np.max(T.real, axis=0)
        return np.sum(np.exp(T - M), axis=0)

    n = int(400 * R) + 2000
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return winding(Ffun, rp * np.exp(1j * th)) - winding(Ffun, rm * np.exp(1j * th))


# B2': one fibre: the count at each end of the conic grows linearly, with the slope
# (2 + sqrt2)/(2 pi sqrt2) = 0.3842 of an exponential polynomial with frequencies {-i, 0, 1}
for y1v in qz[len(qz) // 2: len(qz) // 2 + 2]:
    line = []
    for R in (100, 400, 1600):
        line.append(f"R = {R}: n/R = {fibre_count(y1v, R) / R:.4f}")
    print(f"B2' fibre over y1 = {y1v.real:.4f}{y1v.imag:+.4f}i:", "; ".join(line),
          f"(two ends: 2 x {(2 + SQ2) / (2 * np.pi * SQ2):.4f} = {(2 + SQ2) / (np.pi * SQ2):.4f})")

Rs = [25, 50, 100, 200, 400, 800, 1600]
NR = []
qz_big = quotient_zeros(max(Rs) ** (2 / 3) + 2)
for R in Rs:
    tot = 0
    nf = 0
    for z in qz_big:
        c = fibre_count(z, R)
        if c > 0:
            nf += 1
        tot += c
    NR.append(tot)
    print(f"B2 R = {R:4d}: fibres reached {nf:3d}, N(R) = {tot:7d}, N/R^(5/3) = "
          f"{tot / R ** (5 / 3):.4f}, N/R^2 = {tot / R ** 2:.4f}")
ex = np.polyfit(np.log(Rs[2:]), np.log(NR[2:]), 1)[0]
print(f"   fitted exponent of N(R) on R = 100 ... 1600: {ex:.4f}  (5/3 = {5 / 3:.4f})")
for i in range(1, len(Rs)):
    print(f"   local exponent log(N({Rs[i]})/N({Rs[i - 1]}))/log 2 = "
          f"{np.log(NR[i] / NR[i - 1]) / np.log(Rs[i] / Rs[i - 1]):.4f}")

# B3: explicit points at 50 digits
mp.mp.dps = 50
print("B3 explicit exponential points (polished on the full 4 x 4 system at 50 digits):")
S2 = mp.sqrt(2)


def full(a1, a2, a3, a4):
    return [a2 + S2 * a1, a1 ** 3 - a3 ** 2 - a4 ** 2 - a3,
            mp.exp(a2) - mp.exp(a1) - 2, mp.exp(a4) - mp.exp(a1) - mp.exp(a3)]


count = 0
for z in qz[len(qz) // 2: len(qz) // 2 + 3]:
    y1m = mp.findroot(lambda y: mp.exp(-S2 * y) - mp.exp(y) - 2, mp.mpc(z.real, z.imag))
    rho = mp.sqrt(y1m ** 3 + mp.mpf(1) / 4)
    for k in (3, 7, 15):
        # balance e^{y4} ~ e^{y3} at the tau -> oo end: omega (1 + i) = 1/2 + i pi (2k + 1)
        om = (mp.mpf(1) / 2 + 1j * mp.pi * (2 * k + 1)) / (1 + 1j)
        tau = 2 * om / rho
        def Ft(t):
            a3 = -mp.mpf(1) / 2 + rho * (t + 1 / t) / 2
            a4 = rho * (t - 1 / t) / 2j
            return mp.exp(a4) - mp.exp(y1m) - mp.exp(a3)
        try:
            tau = mp.findroot(Ft, tau)
        except Exception:  # noqa: BLE001
            continue
        a3 = -mp.mpf(1) / 2 + rho * (tau + 1 / tau) / 2
        a4 = rho * (tau - 1 / tau) / 2j
        sol = mp.findroot(full, (y1m, -S2 * y1m, a3, a4))
        res = max(abs(v) for v in full(*sol))
        nrm = mp.sqrt(sum(abs(v) ** 2 for v in sol))
        count += 1
        print(f"   y1 = {mp.nstr(sol[0], 10)}, k = {k:2d}: |y| = {mp.nstr(nrm, 8)},"
              f" y3 = {mp.nstr(sol[2], 10)}, max residual = {mp.nstr(res, 3)}")
print(f"   {count} points found")
