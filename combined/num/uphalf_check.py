"""Proposition UP and Proposition UPC at a non-real zero direction, theta = 1/2 (MULT_UNPINNED.md, sections 3-4).

X = {y1^2 = (Mz)_1 + c1, y2^2 = (Mz)_2 + c2}, z = (y3, y4), M a random complex invertible 2x2 matrix.
  X is the graph z = M^{-1}(y1^2 - c1, y2^2 - c2) over y' = (y1, y2): irreducible (= C^2), free
  (a rational affine relation would be a polynomial identity in y'), not invariant under any
  translation, so X x W is rotund (Proposition RS); C = Z(y1^2, y2^2) = 4 Pi_C, pi(X) = C^2.
W = {s2 = s1 + 2, s4 = s1 + s3}: schoen, free, fibred by lines over W' = {s2 = s1 + 2}.
Puncture s1 -> oo: u = 1/s1, r* = (-1, 0), n = (1, -1); tail Sigma_k: y2 = y1 + log(1 + 2e^{-y1}) + 2 pi i k.
  f = sqrt((Mz)_1) - sqrt((Mz)_2) vanishes simply at zeta1 = M^{-1}(1, 1) (non-real), a(zeta1) = (1,1),
  kappa = -1: the end of W' is reached for |arg w| < pi (principal sheet), an arc of length 2 pi > pi.
The polygon P_zeta1 = conv{0, zeta1_1, zeta1_2} (lambda = (0,0), (1,0), (0,1)); for each edge E with
  vertices lambda_a, lambda_b and nu = (lambda_b - lambda_a).zeta1, the predicted points are
  w ~ 2 pi i j / nu, z ~ w zeta1, for j of the sign that makes arg w the edge direction.
The equations are solved in logarithmic form (no oscillation) and then checked on W directly.
"""
import mpmath as mp
import random

mp.mp.dps = 40
random.seed(3)
PI2I = 2j * mp.pi


def rc():
    return mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))


M = mp.matrix([[rc(), rc()], [rc(), rc()]])
Minv = M ** -1
c1, c2 = rc(), rc()
zeta1 = Minv * mp.matrix([1, 1])
LAM = [(0, 0), (1, 0), (0, 1)]


def zof(t1, t2):
    v = Minv * mp.matrix([t1 ** 2 - c1, t2 ** 2 - c2])
    return v[0], v[1]


def logterms(t1, t2):
    """holomorphic logs of the three terms of s4 - s3 - s1 at e^y"""
    z1, z2 = zof(t1, t2)
    return {(0, 0): t1 + 1j * mp.pi, (1, 0): z1 + 1j * mp.pi, (0, 1): z2}


def system(k, j, la, lb):
    lc = [l for l in LAM if l not in (la, lb)][0]

    def f(t1, t2):
        L = logterms(t1, t2)
        return [t2 - t1 - mp.log1p(2 * mp.exp(-t1)) - PI2I * k,
                L[lb] - L[la] - 1j * mp.pi - mp.log1p(mp.exp(L[lc] - L[la])) - PI2I * j]
    return f


def resW(t1, t2):
    z1, z2 = zof(t1, t2)
    s = [mp.exp(t1), mp.exp(t2), mp.exp(z1), mp.exp(z2)]
    r1 = abs(s[1] - s[0] - 2) / max(abs(s[1]), abs(s[0]), 2)
    r2 = abs(s[3] - s[0] - s[2]) / max(abs(s[3]), abs(s[0]), abs(s[2]))
    rx = abs(t1 ** 2 - (M[0, 0] * z1 + M[0, 1] * z2) - c1) / abs(t1) ** 2
    return max(r1, r2, rx)


def edges():
    mu = {l: l[0] * zeta1[0] + l[1] * zeta1[1] for l in LAM}
    out = []
    for la, lb in ((LAM[0], LAM[1]), (LAM[0], LAM[2]), (LAM[1], LAM[2])):
        lc = [l for l in LAM if l not in (la, lb)][0]
        nu = mu[lb] - mu[la]
        for sgn in (1, -1):
            phi = mp.arg(sgn * 1j / nu)          # direction of w = 2 pi i j / nu with sign(j) = sgn
            e = mp.exp(1j * phi)
            if mp.re(e * mu[la]) > mp.re(e * mu[lc]):
                out.append((la, lb, nu, sgn, phi))
    return out


def solve(k, j, la, lb, nu):
    w0 = PI2I * j / nu
    t1 = mp.sqrt(w0)                          # the principal sheet: y' ~ (sqrt w, sqrt w)
    try:
        t = mp.findroot(system(k, j, la, lb), (t1, t1 + PI2I * k), tol=mp.mpf(10) ** -32, maxsteps=80)
    except (ValueError, ZeroDivisionError):
        return None, w0
    return (t[0], t[1]), w0


if __name__ == "__main__":
    print("zeta1 =", mp.nstr(zeta1[0], 6), mp.nstr(zeta1[1], 6),
          " (real up to a scalar?", abs(mp.im(zeta1[0] * mp.conj(zeta1[1]))) < 1e-12, ")")
    E = edges()
    for la, lb, nu, sgn, phi in E:
        print(f"\nedge {la}-{lb}: nu = {mp.nstr(nu, 5)}, edge direction phi = {mp.nstr(phi, 5)} "
              f"(good arc |phi| < pi: {abs(phi) < mp.pi}), j of sign {sgn:+d}")
        for k in (0, 1, -2, 5):
            for jm in (20, 80, 320, 1280):
                j = sgn * jm
                t, w0 = solve(k, j, la, lb, nu)
                if t is None:
                    print(f"  k={k:3d} j={j:6d}: no convergence")
                    continue
                z1, z2 = zof(*t)
                w = (z1 * zeta1[0].conjugate() + z2 * zeta1[1].conjugate()) / (abs(zeta1[0]) ** 2 + abs(zeta1[1]) ** 2)
                nz = mp.sqrt(abs(z1) ** 2 + abs(z2) ** 2)
                print(f"  k={k:3d} j={j:6d}  |z|={mp.nstr(nz, 6):>9}  |w/w0 - 1|={mp.nstr(abs(w / w0 - 1), 3):>9}"
                      f"  Re<r*,y'>={mp.nstr(-mp.re(t[0]), 5):>8}  |y2-y1-2pi i k|={mp.nstr(abs(t[1] - t[0] - PI2I * k), 3):>9}"
                      f"  res={mp.nstr(resW(*t), 3)}")
    print("\ncount (Proposition UPC): one edge, k in [-K, K], j of the right sign with |j| <= J")
    la, lb, nu, sgn, phi = E[0]
    for K, J in ((3, 40), (6, 160)):
        pts, bad = [], 0
        for k in range(-K, K + 1):
            for jm in range(10, J + 1, 2 if J > 40 else 1):
                t, w0 = solve(k, sgn * jm, la, lb, nu)
                if t is None or resW(*t) > mp.mpf(10) ** -25:
                    bad += 1
                    continue
                pts.append(t)
        dist = []
        for p in pts:
            if all(abs(p[0] - q[0]) + abs(p[1] - q[1]) > mp.mpf(10) ** -8 for q in dist):
                dist.append(p)
        rmax = max(mp.sqrt(sum(abs(v) ** 2 for v in (p[0], p[1]) + zof(*p))) for p in dist)
        print(f"  K={K}, J={J}: {len(pts)} solutions, {bad} failures, {len(dist)} distinct points,"
              f" all with |y| <= {mp.nstr(rmax, 5)}")
