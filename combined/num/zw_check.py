"""Proposition ZW (DENSITY_N4.md, section 4): imaginary parts of arcs of wall contacts.

Contacts of a cone C' over -v0 are the zeta = -v0 + i eta in C'. Q(gamma) is the space of
rational covectors vanishing on eta along an arc. We take H = {y4 = 0} (rational, q = e4), so
e4 is always in Q(gamma), and look at C' = {y4 = 0, f(y1, y2, y3) = 0} for two real forms f that
have no real zeros except 0 (so C' is not of real type and is not dividing):
 1. f = y1^2 + y2^2 + y3^2: for rational v0 the contacts satisfy v0.eta = 0 and |eta| = |v0|,
    a circle in the rational plane v0^perp cap H: dim Q(gamma) = 2 (the exception of ZW(a)).
 2. f = y1^4 + y2^4 + y3^4 + y1^2 y2^2: the arc of contacts over -v0 is not planar, so
    dim Q(gamma) = 1 (Q = Q e4) and Proposition ZW(b) applies (Case B).
For each arc we sample points eta(s), and report the singular values of the matrix of the
eta(s) (3 columns, coordinates in H); a plane shows up as a zero singular value.
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 40

print("1. Quadric cone, exact: Re and Im of f(-v0 + i eta) for symbolic v0, eta")
v = sp.symbols("v1:4", real=True)
e = sp.symbols("e1:4", real=True)
z = [-v[j] + sp.I * e[j] for j in range(3)]
fq = sum(zj ** 2 for zj in z)
re, im = sp.simplify(sp.re(sp.expand(fq))), sp.simplify(sp.im(sp.expand(fq)))
print("   Re f =", re, "   Im f =", im)
assert sp.simplify(im + 2 * sum(v[j] * e[j] for j in range(3))) == 0
print("   so every contact over -v0 has v0.eta = 0: the arc lies in the plane v0^perp cap H,")
print("   which is rational when v0 is. dim Q(gamma) = 2 for every rational v0.")


def arc_points(f, v0, n=25, t0=None):
    """Points eta = (e1, e2, t) with f(-v0 + i eta) = 0, for t in a range, by Newton in (e1, e2)."""
    pts = []
    guess = None
    # find a first point by a coarse search in (e1, e2) at t = t0
    best = None
    for a in range(-30, 31):
        for b in range(-30, 31):
            et = [mp.mpf(a) / 10, mp.mpf(b) / 10, t0]
            val = abs(f([-v0[j] + 1j * et[j] for j in range(3)]))
            if best is None or val < best[0]:
                best = (val, et[:2])
    guess = best[1]
    for i in range(n):
        t = t0 + mp.mpf(i) / (4 * n)
        x = [mp.mpf(guess[0]), mp.mpf(guess[1])]
        for _ in range(80):
            def F(x):
                val = f([-v0[0] + 1j * x[0], -v0[1] + 1j * x[1], -v0[2] + 1j * t])
                return [mp.re(val), mp.im(val)]
            Fx = F(x)
            h = mp.mpf(10) ** -20
            J = mp.matrix(2, 2)
            for j in range(2):
                xx = list(x)
                xx[j] += h
                Fj = F(xx)
                J[0, j] = (Fj[0] - Fx[0]) / h
                J[1, j] = (Fj[1] - Fx[1]) / h
            d = mp.lu_solve(J, mp.matrix([-Fx[0], -Fx[1]]))
            x = [x[0] + d[0], x[1] + d[1]]
            if max(abs(d[0]), abs(d[1])) < mp.mpf(10) ** -30:
                break
        assert max(abs(c) for c in F(x)) < mp.mpf(10) ** -25
        pts.append([x[0], x[1], t])
        guess = x
    return pts


def report(name, f, v0, t0):
    pts = arc_points(f, v0, t0=t0)
    A = mp.matrix(pts)
    U, S, V = mp.svd_r(A)
    order = sorted(range(3), key=lambda i: -S[i])
    sv = [S[i] for i in order]
    normal = [V[order[2], j] for j in range(3)]
    print("   %-7s v0 = (%s): %d points; singular values %s"
          % (name, ", ".join(mp.nstr(c, 3) for c in v0), len(pts),
             ", ".join(mp.nstr(x, 4) for x in sv)))
    if sv[2] < mp.mpf(10) ** -25:
        m = max(abs(c) for c in normal)
        print("           plane normal (in y1, y2, y3) = (%s)"
              % ", ".join(mp.nstr(c / m, 8) for c in normal))
    return sv, normal


fquad = lambda w: w[0] ** 2 + w[1] ** 2 + w[2] ** 2
fquart = lambda w: w[0] ** 4 + w[1] ** 4 + w[2] ** 4 + w[0] ** 2 * w[1] ** 2

print("\n2. Sampled arcs over -v0")
for v0 in ([1, 2, 0], [2, -1, 3], [1, 1, 0]):
    v0m = [mp.mpf(c) for c in v0]
    sv, nq = report("quadric", fquad, v0m, mp.mpf(0.3))
    assert sv[2] < mp.mpf(10) ** -25
    m = max(abs(c) for c in nq)
    vn = max(abs(c) for c in v0m)
    assert min(max(abs(nq[j] / m - sg * v0m[j] / vn) for j in range(3)) for sg in (1, -1)) < 1e-20
    sv, nt = report("quartic", fquart, v0m, mp.mpf(0.3))
    if v0 == [1, 1, 0]:
        assert sv[2] < mp.mpf(10) ** -25
    else:
        assert sv[2] > mp.mpf(10) ** -6
print("   The quadric arcs are planar, with normal v0 (third singular value 0): dim Q(gamma) = 2.")
print("   The quartic arcs over (1, 2, 0) and (2, -1, 3) are not planar: Q(gamma) = Q e4, dim 1, and")
print("   Proposition ZW(b) applies (Case B). Over (1, 1, 0) the arc found lies in the rational")
print("   plane eta1 + eta2 = 0: there z2 = conj(z1), so f(-v0 + i eta) is real and only Re f = 0")
print("   remains. Special data can force dim Q(gamma) = 2 for other arcs than quadric ones.")
print("OK")
