"""Proposition UP at a non-real zero direction, theta = 2/3 (MULT_UNPINNED.md, sections 2-3).

X = {y1^3 = G1(y), y2^3 = G2(y)}, G_k random complex polynomials of degree <= 2 (seed 7).
  Top forms y1^3, y2^3: C = Z(y1^3, y2^3) = 9 Pi_C, Pi = span(e3, e4); pi(X) = C^2 (case A).
W = {s2 = s1 + 2, s4 = s1 + s3}: schoen, free, fibred by lines in T_Pi-cosets over W' = {s2 = s1 + 2}.
Puncture s2 -> 0 of W' (v = (0, 1), r* = e2*, n = e1*): the quotient condition is
  y1 = log(e^{y2} - 2) + 2 pi i k (here k = 0, branch log(-2)), Re y2 -> -oo.
  theta_n = theta = 2/3, f = <n, a> = q1(z)^(1/3) (q1 the z-quadratic part of G1), zero directions
  zeta1 = the roots of q1 (non-real); kappa = <r*, a(zeta1)> = q2(zeta1)^(1/3) on a cube-root sheet.
Tail Sigma_0: z = w zeta1 + t(w) zeta2 with y1 fixed (Lemma UP2); on it the fibre function
  e^{y4} - e^{y1} - e^{y3} has zeros along the edge [lambda = (0,0), (0,1)] of P_zeta1 (the term e^{y3}
  is exponentially smaller: Re y3 -> -oo), at w ~ (log(-2) + 2 pi i j)/zeta1_2.
Only sheets with Re y2 < 0 (the sector Re(kappa w^(2/3)) < 0) are tried, and only the side where
  Re(w zeta1_1) < 0. Output: |z|, |y'|/|z|^(2/3) (bounded: y' ~ |z|^theta), Re y2 -> -oo, residuals.
"""
import mpmath as mp
import random

mp.mp.dps = 60
random.seed(7)


def rc():
    return mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))


# monomials of degree <= 2 in 4 variables
MONOS = [()] + [(i,) for i in range(4)] + [(i, j) for i in range(4) for j in range(i, 4)]
COEF = [{m: rc() for m in MONOS} for _ in range(2)]


def G(k, y):
    s = mp.mpc(0)
    for m, c in COEF[k].items():
        v = c
        for i in m:
            v *= y[i]
        s += v
    return s


def q(k, z):  # z-quadratic part of G_k
    c = COEF[k]
    return c[(2, 2)] * z[0] ** 2 + c[(2, 3)] * z[0] * z[1] + c[(3, 3)] * z[1] ** 2


def Phi(y):
    return [y[0] ** 3 - G(0, y), y[1] ** 3 - G(1, y)]


# zero directions of q1 on P^1: q1(1, x) = 0
c = COEF[0]
zeta1_list = [mp.matrix([1, r]) for r in mp.polyroots([c[(3, 3)], c[(2, 3)], c[(2, 2)]])]
zeta2 = mp.matrix([0, 1])
LOGM2 = mp.log(-2)  # end of W' over s2 -> 0, branch k1 = 0


def on_sigma(w, zeta1, branch, guess=None):
    """Solve Phi = 0 with y1 = log(e^{y2} - 2), z = w*zeta1 + t*zeta2, on a chosen sheet."""
    if guess is None:
        y2 = mp.cbrt(q(1, [w * zeta1[0], w * zeta1[1]])) * mp.exp(2j * mp.pi * branch / 3)
        t = mp.mpc(0)
        for _ in range(60):  # fixed-point start: small root in t of Phi_1, cube root for y2
            y1 = mp.log(mp.exp(y2) - 2)
            def g1(tt):
                z = [w * zeta1[0] + tt * zeta2[0], w * zeta1[1] + tt * zeta2[1]]
                return y1 ** 3 - G(0, [y1, y2, z[0], z[1]])
            a0, a1, a2 = g1(0), g1(1), g1(-1)  # quadratic in t: interpolate
            A = (a1 + a2) / 2 - a0
            B = (a1 - a2) / 2
            roots = mp.polyroots([A, B, a0])
            t = min(roots, key=abs)
            z = [w * zeta1[0] + t * zeta2[0], w * zeta1[1] + t * zeta2[1]]
            base = mp.cbrt(G(1, [y1, y2, z[0], z[1]]))
            cands = [base * mp.exp(2j * mp.pi * m / 3) for m in range(3)]
            y2 = min(cands, key=lambda v: abs(v - y2))
        guess = (t, y2)

    def eqs(t, y2):
        y1 = mp.log(mp.exp(y2) - 2)
        z = [w * zeta1[0] + t * zeta2[0], w * zeta1[1] + t * zeta2[1]]
        return Phi([y1, y2, z[0], z[1]])

    t, y2 = mp.findroot(eqs, guess)
    y1 = mp.log(mp.exp(y2) - 2)
    z = [w * zeta1[0] + t * zeta2[0], w * zeta1[1] + t * zeta2[1]]
    return [y1, y2, z[0], z[1]], (t, y2)


def F(y):  # fibre equation, normalised
    a, b, d = mp.exp(y[3]), mp.exp(y[0]), mp.exp(y[2])
    return (a - b - d) / max(abs(a), abs(b), abs(d))


def residuals(y):
    s = [mp.exp(v) for v in y]
    r1, r2 = Phi(y)
    sc = [max(1, abs(y[0]) ** 3, abs(G(0, y))), max(1, abs(y[1]) ** 3, abs(G(1, y)))]
    return [abs(r1) / sc[0], abs(r2) / sc[1],
            abs(s[1] - s[0] - 2) / max(abs(s[1]), abs(s[0]), 2),
            abs(s[3] - s[0] - s[2]) / max(abs(s[3]), abs(s[0]), abs(s[2]))]


def run(zeta1, branch, j_list):
    """Edge e^{y4} vs e^{y1} = -2: Re y3 << 0, y4 = log(e^{y1} + e^{y3}) + 2 pi i j."""
    found = []
    for j in j_list:
        target = LOGM2 + 2j * mp.pi * j
        w = target / zeta1[1]  # linear prediction, then correct for t(w) on Sigma
        guess = None
        try:
            def h(ww):
                yy, _ = on_sigma(ww, zeta1, branch, guess)
                return yy[3] - mp.log(mp.exp(yy[0]) + mp.exp(yy[2])) - 2j * mp.pi * j
            for _ in range(6):
                y, guess = on_sigma(w, zeta1, branch, guess)
                w = w - h(w) / zeta1[1]
            w = mp.findroot(h, w, solver='secant', tol=mp.mpf(10) ** -45, maxsteps=80)
            y, guess = on_sigma(w, zeta1, branch, guess)
            # polish on the full system in log form (4 unknowns)
            def full(a, b, c, d):
                r1, r2 = Phi([a, b, c, d])
                return [r1, r2, a - mp.log(mp.exp(b) - 2),
                        d - mp.log(mp.exp(a) + mp.exp(c)) - 2j * mp.pi * j]
            y = list(mp.findroot(full, tuple(y)))
        except Exception as e:  # noqa: BLE001
            found.append((j, None, str(e)[:60]))
            continue
        found.append((j, y, residuals(y)))
    return found


if __name__ == "__main__":
    print("zero directions zeta1 of q1:", [mp.nstr(z[1], 8) for z in zeta1_list])
    for zi, zeta1 in enumerate(zeta1_list):
        # the edge direction of w: Re(w*zeta1_2) bounded, need Re(w*zeta1_1) -> -inf
        for sgn in (1, -1):
            jl = [sgn * j for j in (5, 10, 20, 40, 80, 160)]
            w0 = (2j * mp.pi * jl[-1]) / zeta1[1]
            if mp.re(w0 * zeta1[0]) > 0:
                continue  # e^{y3} would dominate: wrong side of the edge
            for branch in range(3):
                y2 = mp.cbrt(q(1, [w0 * zeta1[0], w0 * zeta1[1]])) * mp.exp(2j * mp.pi * branch / 3)
                if mp.re(y2) > -1:
                    continue  # this sheet does not reach the end s2 -> 0
                print(f"\nzeta1 #{zi}, side {sgn:+d}, sheet {branch}:")
                for j, y, res in run(zeta1, branch, jl):
                    if y is None:
                        print(f"  j={j:5d}: no convergence ({res})")
                        continue
                    nz = abs(mp.sqrt(abs(y[2]) ** 2 + abs(y[3]) ** 2))
                    ny = abs(mp.sqrt(abs(y[0]) ** 2 + abs(y[1]) ** 2))
                    print(f"  j={j:5d}: |z|={mp.nstr(nz, 6):>9}  |y'|={mp.nstr(ny, 6):>8}"
                          f"  |y'|/|z|^(2/3)={mp.nstr(ny / nz ** (mp.mpf(2) / 3), 5):>7}"
                          f"  Re y2={mp.nstr(mp.re(y[1]), 6):>9}  Re y3={mp.nstr(mp.re(y[2]), 6):>9}"
                          f"  max residual={mp.nstr(max(res), 3)}")
