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
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, im, re, nstr, log10, polyroots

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


bet = mpc('-0.55', '0.35')
g = [mpc('0.2', '-0.5'), mpc('0.7', '0.1'), mpc('-0.4', '0.6')]
f2 = [mpc('0.3', '0.45'), mpc('-0.6', '0.2'), mpc('0.25', '-0.7')]


def quad2(y):
    """A generic quadratic form, used as Phi_2 in Example 4."""
    return f2[0] * y[1] ** 2 + f2[1] * y[1] * y[2] + f2[2] * y[2] ** 2 + mpc('0.15', '0.1') * y[0] * y[2]


def phi3(y):
    # m = 3 with S^2 | Phi_2 (k = 2): Theorem E+ in Newton-polygon form, edge (0,3)-(2,0)
    return lam * dot(a, y) ** 3 + bet * dot(a, y) ** 2 + dot(b, y) + c0


def phi4(y):
    # d = m = 4 with Phi_3 = S^2 (g.y) (k = 2): three-term edge (0,4), (1,2), (2,0)
    return lam * dot(a, y) ** 4 + dot(a, y) ** 2 * dot(g, y) + quad2(y) + dot(b, y) + c0


# Edge polynomials sum_a C_a(xi) s^a = sum_{(j,a) on the edge} (2 pi i)^(-j) c_{j,a}(xi) s^a,
# with c_{0,m} = lam (a.v)^m = lam (v = e1).  They are homogeneous: the roots scale like |p|^theta.
EXAMPLES = [
    # name, Phi, d, theta, edge(xi) -> {a: C_a}, directions
    ("Example 1: lam(a.y)^2 + b.y + c0   [m = 2, k = 0, binomial edge (0,2)-(1,0)]",
     phi1, 2, mpf(1) / 2, lambda xi: {2: lam, 0: dot(b, xi) / I2PI},
     [(0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 1, 1)]),
    # B1 = gam xi2 xi3 vanishes on the coordinate planes, so the axis directions are excluded
    ("Example 2: lam(a.y)^3 + gam y2 y3 + b.y + c0   [m = 3, k = 0, binomial edge (0,3)-(1,0)]",
     phi2, 3, mpf(2) / 3, lambda xi: {3: lam, 0: gam * xi[1] * xi[2] / I2PI},
     [(1, 1, 1), (-1, -1, -1), (0, 1, 1), (0, 1, -1), (2, -1, 3)]),
    ("Example 3: lam(a.y)^3 + bet(a.y)^2 + b.y + c0   [m = 3, k = 2, Newton form, edge (0,3)-(2,0)]",
     phi3, 3, mpf(1) / 3, lambda xi: {3: lam, 0: dot(b, xi) / I2PI ** 2},
     [(0, 0, 1), (0, 0, -1), (0, 1, 0), (1, 1, 1), (2, -1, 3)]),
    ("Example 4: lam(a.y)^4 + (a.y)^2 (g.y) + Phi_2 + b.y + c0   [m = 4, k = 2, edge (0,4),(1,2),(2,0)]",
     phi4, 4, mpf(1) / 2, lambda xi: {4: lam, 2: dot(g, xi) / I2PI, 0: quad2(xi) / I2PI ** 2},
     [(0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 1, 1), (2, -1, 3)]),
]

KS = [10, 100, 1000, 10**4, 10**5, 10**6]


def edge_roots(coeffs):
    deg = max(coeffs)
    return polyroots([coeffs.get(i, 0) for i in range(deg, -1, -1)], maxsteps=200, extraprec=60)


def run(name, Phi, d, theta, edge, DIRECTIONS):
    print("=" * 100)
    print(name, "  theta* =", nstr(theta, 6))
    for dvec in DIRECTIONS:
        # the real zero xi = p + v t0 of S = a.y on the line p + R v (v = e1, a.v = 1)
        dhat = [mpf(c) for c in dvec]
        nd = sqrt(dot(dhat, dhat))
        dhat = [c / nd for c in dhat]
        t0hat = -dot(a, dhat)
        xihat = [dhat[0] + t0hat, dhat[1], dhat[2]]
        ch = edge(xihat)
        print("-" * 100)
        if all(fabs(v) < mpf(10) ** (-30) for kk, v in ch.items() if kk != max(ch)):
            print("direction p/|p| =", dvec, ": lower edge coefficients vanish, an excluded direction")
            continue
        roots = edge_roots(ch)
        sig = max(roots, key=lambda z: im(z))
        print("direction p/|p| =", dvec, "  edge roots sigma =", [nstr(r, 5) for r in roots])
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
            spred = max(edge_roots(edge(xi)), key=lambda z: im(z))
            # start Newton from the nearest root of the frozen polynomial (u = 0), which is
            # exact up to O(u): G(s) = Phi(2 pi i (p + e1 (t0 + s)) + log h(0)) - x, degree d in s
            lh0 = [mpf(0), log(s_of_u(mpf(0))[1]), log(s_of_u(mpf(0))[2])]
            G = lambda sv: Phi([I2PI * (p[0] + t0 + sv) + lh0[0], I2PI * p[1] + lh0[1],
                                I2PI * p[2] + lh0[2]]) - x
            Rr, N = fabs(spred), 16
            pts = [Rr * exp(I2PI * kk / N) for kk in range(N)]
            vals = [G(z) for z in pts]
            coef = [sum(vals[kk] * pts[kk] ** (-j) for kk in range(N)) / N for j in range(d + 1)]
            froz = polyroots(coef[::-1], maxsteps=200, extraprec=80)
            s0 = min(froz, key=lambda z: fabs(z - spred))
            f = lambda L: Phi(y_of(L, p)) - x
            L = findroot(f, I2PI * (t0 + s0), tol=mpf(10) ** (-45), maxsteps=200)
            s = L / I2PI - t0
            res = fabs(f(L))
            print("   %8d %14s %14s %16s %12s %12s %12s" % (
                K, nstr(im(s) / P ** theta, 8), nstr(im(sig), 8), nstr(re(L), 10),
                nstr(re(L) / log(10), 8), nstr(res / P ** (d - 1), 3),
                nstr(fabs(s - spred) / fabs(spred), 3)))
            # sanity: the point lies on W (by construction) and is near P
            yy = y_of(L, p)
            sp = [exp(c) for c in yy]
            on_w = fabs(sp[1] - s_of_u(sp[0])[1]) + fabs(sp[2] - s_of_u(sp[0])[2])
            assert on_w < mpf(10) ** (-40), on_w
            assert res / P ** (d - 1) < mpf(10) ** (-40), res
            # near P once 2 pi Im(sigma)|p|^theta is large; small |p| may still be far out
            if 2 * pi * im(sig) * P ** theta > 40:
                assert re(L) < -20, "solution is not near the puncture"


if __name__ == "__main__":
    for ex in EXAMPLES:
        run(*ex)
    print("=" * 100)
    print("residual = |Phi(y) - x| / |p|^(d-1); rel.dev = |s - s_pred| / |s_pred|, with s_pred the edge root")
