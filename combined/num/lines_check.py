"""
lines_check.py -- line fibres in case B (MULT_PLANES.md 3c-3d): a constant rational direction with an
exceptional direction, and a varying direction.

W = {w2 = w1 + 2, w4 = w1 + w3} as in ciex_check.py: W' = {w2 = w1 + 2}, fibre W_{w'} the line
{w4 = w1 + w3} with puncture rays e3, e4, -e3-e4. The quotient points are the zeros y1 of
g(y) = e^{-sqrt2 y} - e^{y} - 2, with y2 = -sqrt2 y1.

(CR) X_c = {y2 = -sqrt2 y1, y3 = y1^3}: top forms y2 + sqrt2 y1, -y1^3, so C = 3 Pi_C; X_c + C e4 = X_c;
     fibres are the lines {y3 = y1^3} of direction e4, which is exceptional (e4 is a puncture ray
     of the fibre). The character s^q = s3 omits exactly the value -w1 on W_{w'} (at s4 -> 0).
     A quotient point is bad iff e^{y1^3} = -e^{y1}, iff y1^3 - y1 lies in i pi (2Z + 1).
     The script shows Re(y1^3 - y1) -> +-oo along the quotient points (Proposition CD(e)), so only
     finitely many are bad, and computes exponential points
     y = (y1, -sqrt2 y1, y1^3, log(e^{y1} + e^{y1^3}) + 2 pi i k).
(VD) X_v = {y2 = -sqrt2 y1, y3 + y1 y4 = y1^3}: C = 3 Pi_C, fibres the lines y3 = y1^3 - y1 y4 of
     direction (-y1, 1), which varies. Exceptional directions [e3], [e4], [e3 + e4] occur only at
     y1 = 0 (e4) and y1 = -1 (e3 + e4), which are not quotient points. Over a quotient point the
     fibre equation is h(y4) = e^{y4} - e^{y1} - e^{y1^3 - y1 y4}, an exponential polynomial with
     frequencies {1, 0, -y1}; the script counts its zeros with |y4| <= R (argument principle) and
     polishes some exponential points on the full system.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
S2 = mp.sqrt(2)


def gq(y):
    return mp.exp(-S2 * y) - mp.exp(y) - 2


def quotient_zeros(T):
    found = []
    for x0 in np.arange(-3, 3.01, 0.75):
        for t0 in np.arange(-T - 1, T + 1.01, 0.4):
            try:
                z = mp.findroot(gq, mp.mpc(x0, t0), tol=1e-30, maxsteps=50)
            except Exception:  # noqa: BLE001
                continue
            if abs(mp.im(z)) <= T and abs(gq(z)) < 1e-20:
                if all(abs(z - w) > 1e-8 for w in found):
                    found.append(z)
    return sorted(found, key=lambda v: mp.im(v))


qz = quotient_zeros(400)
print(f"{len(qz)} quotient points with |Im y1| <= 400")

print("(CR) constant rational direction e4, omitted value -w1:")
dist = []
for z in qz:
    v = z ** 3 - z
    k = mp.nint((mp.im(v) / mp.pi - 1) / 2)
    d = abs(v - 1j * mp.pi * (2 * k + 1))
    dist.append((abs(mp.im(z)), mp.re(v), d))
dist.sort()
for row in dist[::12][:12]:
    print(f"   |Im y1| = {mp.nstr(row[0], 6):>9}: Re(y1^3 - y1) = {mp.nstr(row[1], 8):>14},"
          f" distance of y1^3 - y1 to i pi (2Z + 1) = {mp.nstr(row[2], 6)}")
print(f"   minimum over all {len(qz)} quotient points of that distance:"
      f" {mp.nstr(min(r[2] for r in dist), 6)} (bad points: none)")
print(f"   |Re(y1^3 - y1)| >= {mp.nstr(min(abs(r[1]) for r in dist if r[0] > 50), 6)} for"
      f" |Im y1| > 50: e^{{y1^3}} tends to 0 or oo, the omitted value -e^{{y1}} stays bounded")


def full_c(a1, a2, a3, a4):
    return [a2 + S2 * a1, a3 - a1 ** 3, mp.exp(a2) - mp.exp(a1) - 2,
            mp.exp(a4) - mp.exp(a1) - mp.exp(a3)]


for z in qz[len(qz) // 2: len(qz) // 2 + 3]:
    for kk in (0, 5):
        y4 = mp.log(mp.exp(z) + mp.exp(z ** 3)) + 2j * mp.pi * kk
        sol = mp.findroot(full_c, (z, -S2 * z, z ** 3, y4))
        print(f"   point y1 = {mp.nstr(z, 8)}, k = {kk}: residual {mp.nstr(max(abs(v) for v in full_c(*sol)), 3)}")

print("(VD) varying direction (-y1, 1):")
print("   g(0) =", mp.nstr(gq(0), 6), " g(-1) =", mp.nstr(gq(-1), 6),
      "-> the exceptional directions do not occur over quotient points")


def count_fibre(y1v, R, n=None):
    y1c = complex(y1v)
    c3 = y1c ** 3
    th = np.linspace(0, 2 * np.pi, n or int(300 * R * (1 + abs(y1c))) + 4000, endpoint=False)
    path = R * np.exp(1j * th)
    T = np.vstack([path, np.full_like(path, y1c + 1j * np.pi), c3 - y1c * path + 1j * np.pi])
    M = np.max(T.real, axis=0)
    vals = np.sum(np.exp(T - M), axis=0)
    ph = np.angle(vals)
    d = np.diff(np.concatenate([ph, ph[:1]]))
    d = (d + np.pi) % (2 * np.pi) - np.pi
    assert np.max(np.abs(d)) < 0.8
    return int(round(np.sum(d) / (2 * np.pi)))


for z in qz[len(qz) // 2: len(qz) // 2 + 3]:
    cnt = [count_fibre(z, R) for R in (50, 100, 200)]
    print(f"   y1 = {mp.nstr(z, 8)}: zeros of h with |y4| <= 50, 100, 200: {cnt}")


def full_v(a1, a2, a3, a4):
    return [a2 + S2 * a1, a3 + a1 * a4 - a1 ** 3, mp.exp(a2) - mp.exp(a1) - 2,
            mp.exp(a4) - mp.exp(a1) - mp.exp(a3)]


for z in qz[len(qz) // 2 + 1: len(qz) // 2 + 3]:
    # balance e^{y4} = -e^{y1^3 - y1 y4} (the edge [-y1, 1] of the frequencies):
    # y4 = (y1^3 + i pi (2k + 1))/(1 + y1), taking the k for which e^{y1} is the smallest term
    h = lambda y4: mp.exp(y4) - mp.exp(z) - mp.exp(z ** 3 - z * y4)  # noqa: E731
    starts = [(z ** 3 + 1j * mp.pi * (2 * kk + 1)) / (1 + z) for kk in range(-60, 61)]
    starts = [st for st in starts if mp.re(st) > mp.re(z) + 5][:6]
    seen = []
    for st in starts:
        try:
            y4 = mp.findroot(h, st)
        except Exception:  # noqa: BLE001
            continue
        if any(abs(y4 - u) < 1e-10 for u in seen):
            continue
        seen.append(y4)
        sol = mp.findroot(full_v, (z, -S2 * z, z ** 3 - z * y4, y4))
        print(f"   point y1 = {mp.nstr(sol[0], 8)}, y4 = {mp.nstr(sol[3], 8)}: residual"
              f" {mp.nstr(max(abs(v) for v in full_v(*sol)), 3)}")
