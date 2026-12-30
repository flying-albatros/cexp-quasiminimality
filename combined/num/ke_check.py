"""
ke_check.py: Proposition KE (an escaping branch over a double rational plane with (E)).
MULT_GLOBAL.md, section 5.

Pi = span(e1, e2), y = (u, v) = (y1, y2 | y3, y4).
X = {y3^2 = g(u), y4 = h*y3 + h0}, g(u) = g1*u1 + g2*u2 + g0, h = sqrt(2) + 0.3i (irrational, so X
is free: its only containing hyperplane {y4 = h y3 + h0} is not rational).
C = Z(y3^2, y4 - h y3) = 2*Pi_C: a rational plane of multiplicity 2. Over Pi_C the end of X is the
two branches z_pm(u) = (pm sqrt(g(u)), h*(pm sqrt(g(u))) + h0), of degree 1/2 (Lemma ME): both
escape, with Re z(2 pi i kappa) ~ |kappa|^{1/2} rho_pm(kappa_hat).

W = {s3 = a0 + a1 s1 + a2 s2, s4 = b0 + b1 s1 + b2 s2}, a linear space, schoen; chi = (s3, s4) is
dominant of degree d = 1, so (E) holds at Pi.

The fixed point of Proposition KE, written in the torus coordinates: given kappa in Z^2,
iterate  s'' = e^v,  s' = M^{-1}(s'' - (a0, b0)),  u = Log s' + 2 pi i kappa,
v = z_pm(u) - 2 pi i k'' (k'' fixed at the start by the nearest integer to Im z/2pi).
A fixed point gives the exponential point y = (u, v + 2 pi i k''): e^y = s in W, y in X.
For the "-" branch, -rho lies in the open positive quadrant = p2(relint cone(e3, e4)), the corner
s3 = s4 = 0 of W-bar; for the "+" branch, s3, s4 -> infinity and s' -> infinity as well (a corner
whose cone has V' != 0).
"""
import sys

import mpmath as mp

sys.set_int_max_str_digits(0)

mp.mp.dps = 40
g1, g2, g0 = mp.mpf(1), mp.mpf('0.5'), mp.mpc('0.3', '-0.2')
h, h0 = mp.sqrt(2) + mp.mpc(0, '0.3'), mp.mpc('0.7', '0.4')
a0, a1, a2 = mp.mpc('1.1', '0.2'), mp.mpc('0.6', '-0.5'), mp.mpc('-0.8', '0.3')
b0, b1, b2 = mp.mpc('-0.9', '0.4'), mp.mpc('0.2', '0.7'), mp.mpc('1.3', '0.1')
M = mp.matrix([[a1, a2], [b1, b2]])
Minv = M**-1


def g(u):
    return g1 * u[0] + g2 * u[1] + g0


def zbranch(u, sgn, ref):
    """the branch sgn*sqrt(g(u)), continued from the reference value ref"""
    r = mp.sqrt(g(u))
    if abs(r - ref) > abs(-r - ref):
        r = -r
    return [r, h * r + h0]


def residuals(u, yv):
    """relative residuals of y = (u, yv) in X and of e^y in W (backward errors: each equation is
    divided by the largest of its terms)"""
    s1, s2, s3, s4 = mp.exp(u[0]), mp.exp(u[1]), mp.exp(yv[0]), mp.exp(yv[1])
    rX = max(abs(yv[0]**2 - g(u)) / max(abs(yv[0])**2, 1),
             abs(yv[1] - h * yv[0] - h0) / max(abs(yv[1]), 1))
    rW = max(abs(s3 - a0 - a1 * s1 - a2 * s2) / max(1, abs(s3), abs(a1 * s1), abs(a2 * s2)),
             abs(s4 - b0 - b1 * s1 - b2 * s2) / max(1, abs(s4), abs(b1 * s1), abs(b2 * s2)))
    return rX, rW


print("kappa = R*(cos t, sin t) rounded, t = 0.6; rho_pm = Re(pm sqrt(2 pi i g(kappa_hat))(1, h))")
t = mp.mpf('0.6')
kh = [mp.cos(t), mp.sin(t)]
zeta = mp.sqrt(2j * mp.pi * (g1 * kh[0] + g2 * kh[1]))
for sgn in (-1, 1):
    rho = [mp.re(sgn * zeta), mp.re(sgn * zeta * h)]
    print(f"\nbranch {'+' if sgn > 0 else '-'}: rho = ({mp.nstr(rho[0], 6)}, {mp.nstr(rho[1], 6)})")
    for e in range(2, 10):
        # the "+" branch has |s'| >> |s3|: the W-equation cancels about 0.1|kappa|^(1/2) digits
        mp.mp.dps = 40 + (int(0.2 * 10**(e / 2)) if sgn > 0 else 0)
        R = mp.mpf(10)**e
        kap = [mp.nint(R * kh[0]), mp.nint(R * kh[1])]
        u = [2j * mp.pi * kap[0], 2j * mp.pi * kap[1]]
        ref = sgn * mp.sqrt(g(u))
        v = zbranch(u, sgn, ref)
        kpp = [mp.nint(mp.im(v[0]) / (2 * mp.pi)), mp.nint(mp.im(v[1]) / (2 * mp.pi))]
        v = [v[0] - 2j * mp.pi * kpp[0], v[1] - 2j * mp.pi * kpp[1]]
        it = 0
        for it in range(1, 200):
            s2v = [mp.exp(v[0]), mp.exp(v[1])]
            sp = Minv * mp.matrix([s2v[0] - a0, s2v[1] - b0])
            u = [mp.log(sp[0]) + 2j * mp.pi * kap[0], mp.log(sp[1]) + 2j * mp.pi * kap[1]]
            zz = zbranch(u, sgn, ref)
            ref = zz[0]
            vn = [zz[0] - 2j * mp.pi * kpp[0], zz[1] - 2j * mp.pi * kpp[1]]
            step = max(abs(vn[0] - v[0]), abs(vn[1] - v[1]))
            v = vn
            if step < mp.mpf(10)**(-32):
                break
        yv = [v[0] + 2j * mp.pi * kpp[0], v[1] + 2j * mp.pi * kpp[1]]
        rX, rW = residuals(u, yv)
        Kn = mp.sqrt(kap[0]**2 + kap[1]**2)
        du = max(abs(u[0] - 2j * mp.pi * kap[0]), abs(u[1] - 2j * mp.pi * kap[1]))
        print(f"  |kappa| = 1e{e}: iterations = {it:3d}, Re y_v/|kappa|^(1/2) = "
              f"({mp.nstr(mp.re(yv[0]) / mp.sqrt(Kn), 6)}, "
              f"{mp.nstr(mp.re(yv[1]) / mp.sqrt(Kn), 6)}),"
              f" |u - 2 pi i kappa|/|kappa|^(1/2) = {mp.nstr(du / mp.sqrt(Kn), 4)},"
              f" res X = {mp.nstr(rX, 2)}, res W = {mp.nstr(rW, 2)}")
