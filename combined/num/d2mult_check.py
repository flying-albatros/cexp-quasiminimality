"""Proposition D2_0+ at a double zero direction (PRODUCTS_SURFACE.md, section 2d, the degenerate
cases after Proposition D2_0+).

n = 4, X = {y1 D1(z) = P(z), y2 D2(z) = Q(z)}, z = (y3, y4), with D1, D2 coprime cubics and P, Q
quadratics chosen so that P D2 + Q D1 = (z3 - z4)^2 E(z), E a cubic. So C' = {y1 = y2 = 0} = R_C,
R = span(e3, e4), b = 0, y' = (P/D1, Q/D2) = beta_1(z) exactly, and with n = (1, 1) (the normal
of log W' at 0 for W' = {s1 + s2 = 2}) f_1 = <n, beta_1> = (z3 - z4)^2 E/(D1 D2) has the double
zero direction zeta1 = (1, 1).
W = {s1 + s2 = 2, s1 + s3 + s4 = 0}: W' = {s1 + s2 = 2} contains e^{-b0} = (1, 1), and the fibres
{s3 + s4 = -s1} are free lines.
Prediction: with z = w zeta1 + t zeta2, zeta2 = (1, -1), the curve Sigma has t = tau w^(1/2),
tau^2 = -B D1 D2(zeta1)/(4 E(zeta1)), B = (P^2/D1^2 + Q^2/D2^2)(zeta1)/2; the fibre condition
1 + e^{z3} + e^{z4} + ... = 0 has zeros near Re w = O(|w|^(1/2)), w ~ 2 pi i j.
We find them by Newton on (z3, z4) for e^{y1} + e^{y2} = 2, e^{y1} + e^{z3} + e^{z4} = 0.
"""
import mpmath as mp

mp.mp.dps = 50


def cubic(c, z3, z4):
    return c[0] * z3 ** 3 + c[1] * z3 ** 2 * z4 + c[2] * z3 * z4 ** 2 + c[3] * z4 ** 3


def quad(c, z3, z4):
    return c[0] * z3 ** 2 + c[1] * z3 * z4 + c[2] * z4 ** 2


D1c = [mp.mpc(1, 0.2), mp.mpc(-0.5, 0), mp.mpc(0.3, 0.4), mp.mpc(2, 0)]
D2c = [mp.mpc(0.7, 0), mp.mpc(1, -0.3), mp.mpc(-1.2, 0), mp.mpc(0.4, 0.5)]
Ec = [mp.mpc(1, 0), mp.mpc(0.5, 0.5), mp.mpc(-0.3, 0), mp.mpc(0.8, -0.2)]


def mul(a, b):
    out = [mp.mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


# coefficient vectors in powers z3^(d-i) z4^i
target = mul([mp.mpc(1), mp.mpc(-2), mp.mpc(1)], Ec)          # (z3 - z4)^2 E, degree 5
# unknowns P = (p0, p1, p2), Q = (q0, q1, q2): P D2 + Q D1 = target
A = mp.matrix(6, 6)
for k in range(3):
    e = [mp.mpc(0)] * 3
    e[k] = mp.mpc(1)
    col = mul(e, D2c)
    for r in range(6):
        A[r, k] = col[r]
    col = mul(e, D1c)
    for r in range(6):
        A[r, 3 + k] = col[r]
sol = mp.lu_solve(A, mp.matrix(target))
Pc = [sol[0], sol[1], sol[2]]
Qc = [sol[3], sol[4], sol[5]]
chk = [a + b for a, b in zip(mul(Pc, D2c), mul(Qc, D1c))]
print("P D2 + Q D1 - (z3 - z4)^2 E: max coefficient error %s" % mp.nstr(max(abs(a - b) for a, b in zip(chk, target)), 3))


def ypr(z3, z4):
    return quad(Pc, z3, z4) / cubic(D1c, z3, z4), quad(Qc, z3, z4) / cubic(D2c, z3, z4)


z1 = (mp.mpf(1), mp.mpf(1))
B = (quad(Pc, *z1) ** 2 / cubic(D1c, *z1) ** 2 + quad(Qc, *z1) ** 2 / cubic(D2c, *z1) ** 2) / 2
Eval = cubic(Ec, *z1)
tau2 = -B * cubic(D1c, *z1) * cubic(D2c, *z1) / (4 * Eval)
print("B = %s, E(zeta1) = %s, tau^2 = %s" % (mp.nstr(B, 6), mp.nstr(Eval, 6), mp.nstr(tau2, 6)))
assert abs(B) > 1e-3


def G(z3, z4):
    y1, y2 = ypr(z3, z4)
    return [mp.exp(y1) + mp.exp(y2) - 2, mp.exp(y1) + mp.exp(z3) + mp.exp(z4)]


def newton(z3, z4, it=80):
    for _ in range(it):
        g = G(z3, z4)
        h = mp.mpf(10) ** -25
        g3 = G(z3 + h, z4)
        g4 = G(z3, z4 + h)
        J = mp.matrix([[(g3[0] - g[0]) / h, (g4[0] - g[0]) / h], [(g3[1] - g[1]) / h, (g4[1] - g[1]) / h]])
        d = mp.lu_solve(J, mp.matrix([-g[0], -g[1]]))
        z3, z4 = z3 + d[0], z4 + d[1]
        if max(abs(d[0]), abs(d[1])) < mp.mpf(10) ** -40:
            break
    return z3, z4, G(z3, z4)


tau = mp.sqrt(tau2)
found = []
for sgn in (1, -1):
    for j in (20, 40, 80, 160, 320, 640, 1280):
        # leading-order zero of 1 + e^{w+t} + e^{w-t} with t = sgn tau sqrt(w): iterate w
        w = 2j * mp.pi * j
        for _ in range(60):
            t = sgn * tau * mp.sqrt(w)
            w = mp.log(-1 / (mp.exp(t) + mp.exp(-t))) + 2j * mp.pi * j
        t = sgn * tau * mp.sqrt(w)
        z3, z4, g = newton(w + t, w - t)
        res = max(abs(g[0]), abs(g[1]))
        y1, y2 = ypr(z3, z4)
        wz, tz = (z3 + z4) / 2, (z3 - z4) / 2
        ratio = tz / mp.sqrt(wz)
        found.append((j, res))
        print("  sign %+d j=%-5d |z|=%-10s res=%-9s |y'|=%-9s t/sqrt(w)=%-22s (tau = %s)"
              % (sgn, j, mp.nstr(abs(wz), 6), mp.nstr(res, 3), mp.nstr(max(abs(y1), abs(y2)), 3),
                 mp.nstr(ratio, 6), mp.nstr(sgn * tau, 6)))
        assert res < mp.mpf(10) ** -30
        assert abs(ratio - sgn * tau) < 2 / abs(mp.sqrt(wz)) ** 0.5 + 0.05
        assert max(abs(y1), abs(y2)) < 5 / abs(wz)
print("OK: points along Sigma with t ~ tau w^(1/2), |y'| ~ 1/|z|, for every j tried")
