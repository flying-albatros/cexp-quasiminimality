"""Numerical check of Theorem PCZ (combined/DENSITY_CURVE.md): Zariski density of the exponential
points of X x W, W a free curve, in the coincidence cases where the limit-set argument is blind.

Setting (n = 3, d = 3, q = e1):
    Phi = (y1 + kap) T2(y) + y1 U1(y) + phi.y + c0,   X = {Phi = x}.
Then Phi_3 = y1 T2 and Phi_2 = kap T2 + y1 U1.  So every xi in q^perp with T2(xi) != 0 is a smooth
real zero of Phi_3 with grad Phi_3(xi) = T2(xi) e1, and c/mu = Phi_2(xi)/T2(xi) = kap: the
coincidence value s1 = e^(-kap) is the same in every direction (case (B0) of KRONECKER.md).  The
points of Corollary K2 and Theorem LS+ all have y1 -> -kap and s -> one point of W-bar, so their
limit set at infinity is P(q^perp) x {point}, of dimension n - 2 = 1.

Curves.
  A (Theorem LS+, value omitted).  W: s(t) = (e^(-kap)(1 + kap1 t), t(1 + a t), b0 + t).  s1 omits
    e^(-kap) on W; it is the boundary value at the puncture P = {t = 0}, v_P = (0, 1, 0).
    Exponential points near P: y = 2 pi i p + (log h1(u), L + log h2(u), log h3(u)), u = e^L = t.
  B (Corollary K2, value attained).  W: s(t) = (e^(-kap)(1 + kap1 t), c2 + t, b0 + t), with
    s1 = e^(-kap) at the interior point t = 0.  Exponential points y = 2 pi i p + log s(t).
  C (control, W not free).  W0: s(t) = (e^(-kap), t(1 + a t), b0 + t) lies in the coset
    {s1 = e^(-kap)}.  Its exponential points near infinity have y1 = -kap, and X meets {y1 = -kap}
    in a line: density fails, as Lemma A predicts (it is where freeness is used).
Rays: p = (0, 3, -2) + m (0, 2, 5), and for A also three more rays.

Part 1.  Exponential points on the rays, by Newton from the leading-order prediction.
Part 2.  Lemma A: the ray curve {(Y(p1 + m w, u, Log u), s(u)) : Phi(Y) = x} is Zariski dense.  It
         is sampled at 150 well-spread values of u, solving the polynomial equation for m.
Part 3.  The exponential points of Part 1 themselves.

Rank test.  Polynomials on X x W are polynomials in (y, t) modulo Phi - x (t is a coordinate on W,
and s(t) is polynomial in t).  For a point set, form the matrix with columns y^a t^e (|a| + e <= D)
after centring and scaling each coordinate (an affine change, which does not change the rank).  If
no polynomial of degree <= D outside (Phi - x) vanishes on the set, its rank is
h(D) = C(D+4, 4) - C(D+1, 4) = 34, 65, 111 for D = 3, 4, 5; for the projection to X (columns y^a)
it is C(D+3, 3) - C(D, 3).  In the control the sets lie in {y1 = -kap}: rank <= C(D+2, 2) in
(y, t) (ray curve), and <= D + 1 in y (points on a line).
A test is counted as RESOLVED when every dropped singular value is at the precision floor and every
kept one is at least 20 orders of magnitude above the cut, so that the rank does not depend on the
cut.  Point sets on one ray converge to a point of W-bar like 1/m; for them, at high degree, the
singular values decay continuously into the cut, and no rank is claimed (they are listed).
Run with the working precision as argument (the committed output uses 130 digits).
"""
import itertools
import sys
import time
from math import comb

from mpmath import mp, mpf, mpc, log, exp, pi, findroot, fabs, nstr, matrix, svd_c

DPS = int(sys.argv[1]) if len(sys.argv) > 1 else 60
mp.dps = DPS
I2PI = 2j * pi

# ------------------------------------------------------------------ coefficients
A2 = [[mpc('0.7', '0.2'), mpc('0.3', '-0.4'), mpc('-0.5', '0.1')],
      [mpc('0.3', '-0.4'), mpc('-0.6', '0.5'), mpc('0.4', '0.3')],
      [mpc('-0.5', '0.1'), mpc('0.4', '0.3'), mpc('0.9', '-0.6')]]
U1 = [mpc('0.25', '0.6'), mpc('-0.7', '0.15'), mpc('0.35', '-0.45')]
PHI = [mpc('-0.3', '0.5'), mpc('0.8', '0.35'), mpc('-0.45', '-0.6')]
C0, XV = mpc('0.2', '-0.35'), mpc('0.65', '0.3')
KAP, KAP1 = mpc('0.4', '0.3'), mpc('0.6', '0.8')
AA, B0, C2 = mpc('0.7', '-0.4'), mpc('1.3', '0.5'), mpc('-0.8', '0.6')


def T2(y):
    return sum(A2[i][j] * y[i] * y[j] for i in range(3) for j in range(3))


def lin(c, y):
    return sum(ci * yi for ci, yi in zip(c, y))


def Phi(y):
    return (y[0] + KAP) * T2(y) + y[0] * lin(U1, y) + lin(PHI, y) + C0


def sigma_lead(p):
    """Leading-order balance sigma (2 pi i)^2 T2(p) + 2 pi i (phi.p - kap U1(p)) = 0."""
    return -(lin(PHI, p) - KAP * lin(U1, p)) / (I2PI * T2(p))


# ------------------------------------------------------------------ solvers
def point_A(p):
    """Example A: unknown L = log u near the puncture t = 0 (v_P = (0, 1, 0))."""
    def y_of(L):
        u = exp(L)
        return [-KAP + log(1 + KAP1 * u), I2PI * p[1] + L + log(1 + AA * u), I2PI * p[2] + log(B0 + u)]
    u0 = sigma_lead(p) / KAP1
    L = findroot(lambda L: Phi(y_of(L)) - XV, log(u0), tol=mpf(10) ** (-(DPS - 8)), maxsteps=200)
    u = exp(L)
    y = y_of(L)
    return y, u, fabs(Phi(y) - XV), fabs(u / u0 - 1)


def point_B(p):
    """Example B: unknown t near the interior point t = 0."""
    def y_of(t):
        return [-KAP + log(1 + KAP1 * t), I2PI * p[1] + log(C2 + t), I2PI * p[2] + log(B0 + t)]
    t0 = sigma_lead(p) / KAP1
    t = findroot(lambda t: Phi(y_of(t)) - XV, t0, tol=mpf(10) ** (-(DPS - 8)), maxsteps=200)
    y = y_of(t)
    return y, t, fabs(Phi(y) - XV), fabs(t / t0 - 1)


def point_C(p):
    """Control: W0 = {(e^-kap, t(1 + a t), b0 + t)} lies in the coset {s1 = e^-kap}; y1 = -kap.
    Unknown L = log u near the puncture t = 0 (v = (0, 1, 0))."""
    def y_of(L):
        u = exp(L)
        return [-KAP, I2PI * p[1] + L + log(1 + AA * u), I2PI * p[2] + log(B0 + u)]
    # Phi(-kap, y') - x = al.y' + r is affine in y' (al = phi' - kap u')
    al2, al3 = PHI[1] - KAP * U1[1], PHI[2] - KAP * U1[2]
    r = Phi([-KAP, mpf(0), mpf(0)]) - XV
    L0 = -(r + al3 * (I2PI * p[2] + log(B0))) / al2 - I2PI * p[1]
    L = findroot(lambda L: Phi(y_of(L)) - XV, L0, tol=mpf(10) ** (-(DPS - 8)), maxsteps=200)
    u = exp(L)
    y = y_of(L)
    return y, u, fabs(Phi(y) - XV), fabs(L / L0 - 1)


def collect(solver, rays, ms, label, show=6):
    pts, worst_res, maxu = [], mpf(0), mpf(0)
    print("-" * 100)
    print(label)
    shown = 0
    for (p0, w) in rays:
        for m in ms:
            p = [0, p0[0] + m * w[0], p0[1] + m * w[1]]
            try:
                y, t, res, dev = solver(p)
            except Exception as exc:  # pragma: no cover - reported, not hidden
                print("   p = %s: Newton failed (%s)" % (p, type(exc).__name__))
                continue
            if fabs(t) > 0.5:
                print("   p = %s: root left the chart (|t| = %s), dropped" % (p, nstr(fabs(t), 3)))
                continue
            pts.append(y + [t])
            worst_res = max(worst_res, res)
            maxu = max(maxu, fabs(t))
            if shown < show or m == ms[-1]:
                print("   p = (0, %4d, %4d)   t = %-34s |t/t_lead - 1| = %-9s resid = %s"
                      % (p[1], p[2], nstr(t, 12), nstr(dev, 2), nstr(res, 2)))
                shown += 1
    print("   %d points, max |t| = %s, worst residual |Phi(y) - x| = %s"
          % (len(pts), nstr(maxu, 3), nstr(worst_res, 2)))
    return pts


def rank_test(pts, D, cut, use_t, label, expect, alt):
    """Numerical rank of the normalised monomial matrix; y-only (use_t False) or in (y, t)."""
    nv = 4 if use_t else 3
    mons = [e for e in itertools.product(range(D + 1), repeat=nv) if sum(e) <= D]
    # an affine change of each coordinate does not change the rank, and it conditions the
    # monomial matrix: centre at the mean and scale to modulus <= 1
    cen = [sum(pt[k] for pt in pts) / len(pts) for k in range(nv)]
    rad = [max(fabs(pt[k] - cen[k]) for pt in pts) for k in range(nv)]
    pts = [[(pt[k] - cen[k]) / rad[k] for k in range(nv)] for pt in pts]
    M = matrix(len(pts), len(mons))
    for i, pt in enumerate(pts):
        for j, e in enumerate(mons):
            v = mpf(1)
            for k in range(nv):
                v *= pt[k] ** e[k]
            M[i, j] = v
    for j in range(M.cols):
        nrm = max(fabs(M[i, j]) for i in range(M.rows))
        for i in range(M.rows):
            M[i, j] /= nrm
    t0 = time.time()
    S = svd_c(M, compute_uv=False)
    sv = sorted([S[i] for i in range(len(S))], reverse=True)
    smax = sv[0]
    kept = [s for s in sv if s > smax * mpf(10) ** (-cut)]
    dropped = [s for s in sv if s <= smax * mpf(10) ** (-cut)]
    # resolved: every dropped value sits at the precision floor and every kept value is at least
    # 20 orders of magnitude above the cut, so the rank does not depend on where the cut is put
    lo_kept = kept[-1] / smax
    hi_drop = dropped[0] / smax if dropped else mpf(0)
    resolved = hi_drop <= mpf(10) ** (-(DPS - 8)) and lo_kept >= mpf(10) ** (-(DPS - 30))
    print("   %-13s D = %d: %3d x %3d, rank %3d  [dense: %3d; %s]  smallest kept %-8s"
          " largest dropped %-8s %s"
          % (label, D, len(pts), len(mons), len(kept), expect, alt, nstr(lo_kept, 2),
             nstr(hi_drop, 2) if dropped else "none",
             "" if resolved else " <- no gap: unresolved at this precision"))
    sys.stdout.flush()
    return len(kept), resolved


def ray_curve(example, p1, w, nsamp, seed=11):
    """Sample the ray curve {(Y(p1 + m w, u, Log u), s(u)) : F(m; u, Log u) = 0} at well-spread u
    (0.05 <= |u| <= 0.4, |arg u| <= 1.4).  F is a polynomial in m (degree 2 in A and B, 1 in C);
    take the root of largest modulus.  Returns points (y1, y2, y3, t)."""
    import random
    rnd = random.Random(seed)
    pts = []
    for _ in range(nsamp):
        r = mpf(rnd.uniform(0.05, 0.4))
        th = mpf(rnd.uniform(-1.4, 1.4))
        u = r * exp(1j * th)
        L = log(u)
        if example == "A":
            Z = [-KAP + log(1 + KAP1 * u), L + log(1 + AA * u), log(B0 + u)]
        elif example == "B":
            Z = [-KAP + log(1 + KAP1 * u), log(C2 + u), log(B0 + u)]
        else:
            Z = [-KAP, L + log(1 + AA * u), log(B0 + u)]
        Y = lambda m: [Z[0], I2PI * (p1[0] + m * w[0]) + Z[1], I2PI * (p1[1] + m * w[1]) + Z[2]]
        f0, f1, fm = Phi(Y(0)) - XV, Phi(Y(1)) - XV, Phi(Y(-1)) - XV
        a2, a1, a0 = (f1 + fm) / 2 - f0, (f1 - fm) / 2, f0
        if fabs(a2) > mpf(10) ** (-(DPS // 2)):
            disc = (a1 ** 2 - 4 * a2 * a0) ** 0.5
            roots = [(-a1 + disc) / (2 * a2), (-a1 - disc) / (2 * a2)]
        else:
            roots = [-a0 / a1]
        m = max(roots, key=lambda z: fabs(z))
        y = Y(m)
        assert fabs(Phi(y) - XV) < mpf(10) ** (-(DPS - 15)) * (1 + fabs(m)) ** 3
        pts.append(y + [u])
    return pts


if __name__ == "__main__":
    cut = DPS - 20
    print("working precision %d digits; singular values below 10^-%d of the largest count as zero"
          % (DPS, cut))
    ray1 = [((3, -2), (2, 5))]
    rays4 = [((3, -2), (2, 5)), ((1, 4), (5, 3)), ((-2, 1), (3, -4)), ((2, 2), (-1, 6))]
    results = []

    print("=" * 100)
    print("Part 1.  Exponential points on rays (the input of Lemma RR).")
    A1 = collect(point_A, ray1, list(range(4, 144)), "Example A (Theorem LS+, value omitted), ray p = (0,3,-2) + m(0,2,5):", show=3)
    B1 = collect(point_B, ray1, list(range(4, 144)), "Example B (Corollary K2, value attained), same ray:", show=3)
    C1 = collect(point_C, ray1, list(range(4, 144)), "Control C (W0 in the coset s1 = e^-kap, not free), same ray:", show=3)
    A4 = collect(point_A, rays4, list(range(4, 39)), "Example A, four rays (35 points each):", show=2)

    print("=" * 100)
    print("Part 2.  Lemma A: the ray curve through the points of Part 1 is Zariski dense in X x W.")
    print("         150 points of the curve at well-spread u; rank test in (y, t).")
    curves = [("A, ray curve", ray_curve("A", (3, -2), (2, 5), 150)),
              ("B, ray curve", ray_curve("B", (3, -2), (2, 5), 150)),
              ("C, ray curve", ray_curve("C", (3, -2), (2, 5), 150))]
    for D in (3, 4, 5):
        h = comb(D + 4, 4) - comb(D + 1, 4)
        for lab, pts in curves:
            r, res = rank_test(pts, D, cut, True, lab, h, "in y1 = -kap: <= %d" % comb(D + 2, 2))
            results.append((lab, D, r, h, comb(D + 2, 2), res, "(y,t)"))

    print("=" * 100)
    print("Part 3.  The exponential points themselves.  Their projection to X (rank test in y):")
    sets = [("A, four rays", A4), ("A, one ray", A1), ("B, one ray", B1), ("C, control", C1)]
    for D in (3, 4, 5, 6):
        h = comb(D + 3, 3) - comb(D, 3)
        for lab, pts in sets:
            r, res = rank_test(pts, D, cut, False, lab, h, "on a line: <= %d" % (D + 1))
            results.append((lab, D, r, h, D + 1, res, "y"))
    print("         and in (y, t):")
    for D in (3, 4, 5):
        h = comb(D + 4, 4) - comb(D + 1, 4)
        for lab, pts in sets[:3]:
            r, res = rank_test(pts, D, cut, True, lab, h, "relations would lower it")
            results.append((lab, D, r, h, None, res, "(y,t)"))

    print("=" * 100)
    good = [t for t in results if t[5]]
    bad = [t for t in results if not t[5]]
    ok = all((r <= bound) if lab.startswith("C") else (r == h) for (lab, D, r, h, bound, res, kind) in good)
    ctrl = [t for t in results if t[0].startswith("C")]
    print("%d of %d rank tests are resolved (a gap of >= 20 orders around the cut)." % (len(good), len(results)))
    print("In every resolved test the rank is the predicted one (A, B: full; C: deficient):", ok)
    print("Every control test is resolved and deficient:", all(t[5] and t[2] <= t[4] for t in ctrl))
    if bad:
        print("Unresolved at %d digits (singular values decay continuously into the cut; no rank is"
              " claimed for them):" % DPS)
        for (lab, D, r, h, bound, res, kind) in bad:
            print("   %-13s %-5s D = %d (numerical rank %d of %d)" % (lab, kind, D, r, h))
    assert ok and all(t[5] and t[2] <= t[4] for t in ctrl)
