"""Numerical check of Theorem E+ (CHART_COMPLETENESS.md, section 2.5).

Theorem E+ (multiple real factor at a puncture).  Let W be a free curve in (C^x)^n with a
puncture P of valuation vector v.  Suppose Phi_d = S^m T with S real, m >= 2, and let
k = ord_S(Phi_{d-1}).  If 2k < m, and v is transversal to the real zero set of S, then
{Phi = x} x W has exponential points y = 2 pi i (p + v t) + log h(u) with
    t = t0(p) + s,   t0(p) real,   s ~ |p|^theta * sigma,   theta = (m-1-k)/(m-k),
    sigma^(m-k) = A(xi),  Im sigma > 0,
so that Re(y) ~ -2 pi |p|^theta Im(sigma) v -> -infinity: the points run into the puncture.

Two examples with n = 3, W the line s(t) = alpha + beta t, P = {s1 -> 0}, v = e1, u = s1:
  Example 1: Phi = lam (a.y)^2 + b.y + c0           (m = 2, k = 0, theta = 1/2)
  Example 2: Phi = lam (a.y)^3 + gam y2 y3 + b.y + c0 (m = 3, k = 0, theta = 2/3)
with a = (1, sqrt 2, 0).  Here Phi_d = lam (a.y)^d has no simple real factor, so Theorem K
has no smooth real zero to work with.  Theorem E fails at every puncture: lam^{-1} Phi_d is
real and hyperbolic in every direction w with a.w != 0, and the punctures with a.v_P = 0
have Phi_d(v_P) = 0, so (*) cannot hold there.  This is case (P+-a) of Theorem P+.

For each lattice point p the script:
  * predicts s from the binomial edge (Theorem E+);
  * solves the exact equation Phi(y(L)) = x in L = log u by Newton's method, starting
    from the prediction, with y(L) built from the actual point u = e^L of W;
  * reports Im(s)/|p|^theta against Im(sigma), Re L, log10|u|, the residual, and the
    relative distance between the solution and the prediction.
"""
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, im, re, nstr, log10

mp.dps = 60

a = [mpf(1), sqrt(2), mpf(0)]          # real, irrational direction: S = a.y
lam = mpc('0.7', '0.4')
b = [mpc('0.3', '-0.5'), mpc('1.1', '0.2'), mpc('-0.6', '0.9')]
gam = mpc('0.45', '-0.8')
c0 = mpc('0.25', '-0.35')
x = mpc('1.3', '0.7')
alpha = [mpc('0.8', '0.3'), mpc('-0.5', '1.2'), mpc('1.4', '-0.7')]
beta = [mpc('1', '0'), mpc('0.6', '-0.8'), mpc('-0.9', '0.5')]
I2PI = 2j * pi


def s_of_u(u):
    """The point of W with first coordinate u (local parameter at P = {s1 -> 0})."""
    t = (u - alpha[0]) / beta[0]
    return [u, alpha[1] + beta[1] * t, alpha[2] + beta[2] * t]


def dot(v, w):
    return sum(vi * wi for vi, wi in zip(v, w))


def y_of(L, p):
    """Additive part of the exponential point over u = e^L, on the lattice sheet p."""
    s = s_of_u(exp(L))
    return [L + I2PI * p[0], log(s[1]) + I2PI * p[1], log(s[2]) + I2PI * p[2]]


def phi1(y):
    return lam * dot(a, y) ** 2 + dot(b, y) + c0


def phi2(y):
    return lam * dot(a, y) ** 3 + gam * y[1] * y[2] + dot(b, y) + c0


EXAMPLES = [
    # name, Phi, m, k, B1 on the real zero set (the coefficient that balances S^m), directions
    ("Example 1: lam(a.y)^2 + b.y + c0", phi1, 2, 0, lambda xi: dot(b, xi),
     [(0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 1, 1)]),
    # B1 = gam xi2 xi3 vanishes on the coordinate planes, so the axis directions are excluded
    ("Example 2: lam(a.y)^3 + gam y2 y3 + b.y + c0", phi2, 3, 0,
     lambda xi: gam * xi[1] * xi[2],
     [(1, 1, 1), (-1, -1, -1), (0, 1, 1), (0, 1, -1), (2, -1, 3)]),
]

KS = [10, 100, 1000, 10**4, 10**5, 10**6]


def run(name, Phi, m, k, B1, DIRECTIONS):
    theta = mpf(m - 1 - k) / (m - k)
    print("=" * 100)
    print(name, "  m =", m, " k =", k, " theta =", nstr(theta, 6))
    for dvec in DIRECTIONS:
        # the real zero xi = p + v t0 of S = a.y on the line p + R v (v = e1, a.v = 1)
        dhat = [mpf(c) for c in dvec]
        nd = sqrt(dot(dhat, dhat))
        dhat = [c / nd for c in dhat]
        t0hat = -dot(a, dhat)
        xihat = [dhat[0] + t0hat, dhat[1], dhat[2]]
        # binomial edge: C_m sigma^m + C_0 = 0 with C_m = (2 pi i)^d lam (a.v)^m, C_0 = (2 pi i)^(d-1) B1
        A = -B1(xihat) / (I2PI * lam)
        roots = [A ** (mpf(1) / m) * exp(I2PI * j / m) for j in range(m)]
        sig = max(roots, key=lambda z: im(z))
        print("-" * 100)
        print("direction p/|p| =", dvec, "  A(xi) =", nstr(A, 8),
              "  sigma with max Im =", nstr(sig, 8))
        if fabs(A) < mpf(10) ** (-30):
            print("   A(xi) = 0: B1 vanishes at this xi, an excluded direction")
            continue
        if im(sig) <= 0:
            print("   no root with Im sigma > 0 in this direction (then -xi has one): skipped")
            continue
        print("   %8s %14s %14s %16s %12s %12s %12s" %
              ("|p|", "Im s/|p|^th", "Im sigma", "Re L", "log10|u|", "residual", "rel.dev"))
        for K in KS:
            p = [int(round(K * float(c))) for c in dhat]
            P = sqrt(mpf(sum(c * c for c in p)))
            t0 = -dot(a, p)                       # real
            xi = [p[0] + t0, p[1], p[2]]
            Ap = -B1(xi) / (I2PI * lam)           # unnormalised: s^m ~ Ap
            sroots = [Ap ** (mpf(1) / m) * exp(I2PI * j / m) for j in range(m)]
            spred = max(sroots, key=lambda z: im(z))
            L0 = I2PI * (t0 + spred)
            f = lambda L: Phi(y_of(L, p)) - x
            L = findroot(f, L0, tol=mpf(10) ** (-45), maxsteps=200)
            s = L / I2PI - t0
            res = fabs(f(L))
            scale = P ** (m - 1) if m > 1 else 1
            print("   %8d %14s %14s %16s %12s %12s %12s" % (
                K, nstr(im(s) / P ** theta, 8), nstr(im(sig), 8), nstr(re(L), 10),
                nstr(re(L) / log(10), 8), nstr(res / scale, 3),
                nstr(fabs(s - spred) / fabs(spred), 3)))
            # sanity: the point lies on W (by construction) and is near P
            yy = y_of(L, p)
            sp = [exp(c) for c in yy]
            on_w = fabs(sp[1] - s_of_u(sp[0])[1]) + fabs(sp[2] - s_of_u(sp[0])[2])
            assert on_w < mpf(10) ** (-40), on_w
            # near P once 2 pi Im(sigma)|p|^theta is large; small |p| may still be far out
            if 2 * pi * im(sig) * P ** theta > 40:
                assert re(L) < -20, "solution is not near the puncture"


if __name__ == "__main__":
    for ex in EXAMPLES:
        run(*ex)
    print("=" * 100)
    print("residual = |Phi(y) - x| / |p|^(m-1); rel.dev = |s - s_pred| / |s_pred| (expected O(|p|^-theta'))")
