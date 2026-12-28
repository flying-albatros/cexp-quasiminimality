"""Lemma AH (PRODUCTS_SURFACE.md, section 1): an affine hyperplane times a free curve in n' = 3.

W' = {w(u) = (u, 1 - u, u^2 + u + 3)}, a free curve. X' = {a.y = c}.
Case A (a not a complex multiple of a real vector): near the puncture u = 0 (v_P = e1) the
exponential points are y_k = (L, log(1 - u), log(u^2 + u + 3)) + 2 pi i k with u = e^L, for the
lattice points k with (Im a).k < -M, and y_k - (c0 + 2 pi i M(k)) = O(|u_k|).
Case B (a = lambda a_R, a_R real): the points lie over a level arc of a_R.log|w|, one for each
k in a slab {a_R.k in J}.
We solve by Newton, report residuals, and check that the points are not on a fixed quadric
of X' (they lie on no proper algebraic subset, Lemma AH).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40


def logs(u):
    return [mp.log(u), mp.log(1 - u), mp.log(u * u + u + 3)]


def quad(y, a):
    # a fixed non-zero quadratic polynomial on X' (in the coordinates y2, y3)
    return (y[1] - 0.3) ** 2 + 0.7 * y[1] * y[2] - (1.1 + 0.2j) * y[2] - 0.5


print("Case A: a = (1, 0.5+0.3i, -0.2+0.7i), c = 0.4-0.1i, puncture u = 0")
a = [mp.mpc(1, 0), mp.mpc(0.5, 0.3), mp.mpc(-0.2, 0.7)]
c = mp.mpc(0.4, -0.1)
g0 = [0, mp.log(1), mp.log(3)]
c0 = [(c - sum(a[i] * g0[i] for i in range(3))) * (1 if i == 0 else 0) + g0[i] for i in range(3)]
maxres, maxdev_ratio, minquad = 0, 0, mp.inf
count = 0
for k2 in range(-6, 1):
    for k3 in range(-6, 1):
        for k1 in (0, 3):
            k = [k1, k2, k3]
            depth = 0.3 * k2 + 0.7 * k3
            if depth > -2:
                continue
            ak = sum(a[i] * k[i] for i in range(3))
            L0 = c - sum(a[i] * g0[i] for i in range(3)) - 2j * mp.pi * ak
            f = lambda L: a[0] * L + a[1] * mp.log(1 - mp.e ** L) + a[2] * mp.log(mp.e ** (2 * L) + mp.e ** L + 3) + 2j * mp.pi * ak - c
            L = mp.findroot(f, L0)
            u = mp.e ** L
            y = [L + 2j * mp.pi * k[0], mp.log(1 - u) + 2j * mp.pi * k[1], mp.log(u * u + u + 3) + 2j * mp.pi * k[2]]
            res = abs(sum(a[i] * y[i] for i in range(3)) - c)
            ew = [mp.e ** y[0] - u, mp.e ** y[1] - (1 - u), mp.e ** y[2] - (u * u + u + 3)]
            res = max(res, max(abs(x) for x in ew))
            Mk = [k[i] - ak * (1 if i == 0 else 0) for i in range(3)]
            q = [c0[i] + 2j * mp.pi * Mk[i] for i in range(3)]
            dev = max(abs(y[i] - q[i]) for i in range(3))
            maxres = max(maxres, res)
            maxdev_ratio = max(maxdev_ratio, dev / abs(u))
            minquad = min(minquad, abs(quad(y, a)))
            count += 1
print(f"  {count} points, residual <= {mp.nstr(maxres, 3)}, |y_k - (c0 + 2 pi i M(k))| / |u_k| <= "
      f"{mp.nstr(maxdev_ratio, 4)}, min |quadric| = {mp.nstr(minquad, 4)}")
assert maxres < mp.mpf(10) ** -30 and maxdev_ratio < 10 and minquad > 1e-3

print("Case B: a = (1+0.5i)(1, sqrt 2, pi/3), c = 0.2+0.9i")
lam = mp.mpc(1, 0.5)
aR = [mp.mpf(1), mp.sqrt(2), mp.pi / 3]
c = mp.mpc(0.2, 0.9)
cp = c / lam
# level arc of h = aR . log|w| = Re cp, through a regular point: param by real t, solve for s
# at u = t + i s; then Im F along the arc, F = aR . log w (principal branch near the start)


def F(u):
    lw = logs(u)
    return sum(aR[i] * lw[i] for i in range(3))


u_start = mp.findroot(lambda x: mp.re(F(x)) - mp.re(cp), mp.mpf(0.5))
pts = []
target = (mp.im(cp) - mp.im(F(u_start))) / (2 * mp.pi)
for k1 in range(-12, 13):
    for k2 in range(-12, 13):
        for k3 in range(-25, 26):
            k = [k1, k2, k3]
            if abs(sum(aR[i] * k[i] for i in range(3)) - target) > 0.03:
                continue
            rhs = cp - 2j * mp.pi * sum(aR[i] * k[i] for i in range(3))
            try:
                u = mp.findroot(lambda x: F(x) - rhs, u_start)
            except Exception:
                continue
            if abs(u - u_start) > 0.4:
                continue
            lw = logs(u)
            y = [lw[i] + 2j * mp.pi * k[i] for i in range(3)]
            res = abs(sum(lam * aR[i] * y[i] for i in range(3)) - c)
            ew = max(abs(mp.e ** y[0] - u), abs(mp.e ** y[1] - (1 - u)), abs(mp.e ** y[2] - (u * u + u + 3)))
            pts.append((k, max(res, ew), abs(quad(y, None))))
print(f"  {len(pts)} points over the arc, max residual {mp.nstr(max(p[1] for p in pts), 3)}, "
      f"min |quadric| = {mp.nstr(min(p[2] for p in pts), 4)}")
assert len(pts) >= 10 and max(p[1] for p in pts) < mp.mpf(10) ** -30 and min(p[2] for p in pts) > 1e-3
print("both cases as Lemma AH describes")
