"""Check of Theorem KD (GLOBAL_N4.md §4): Kronecker sheets from the degree of chi.

X = {(y1 - a)(y2 - b) = e1, (y3 - c)(y4 - d) = e2}, a product of hyperbolas. Pi = span(e2, e4) is a
rigid rational plane of the cone: on the end, (y1, y3) = (a, c) + (e1/(y2 - b), e2/(y4 - d)).
W = {w1 = e^a (1 + w2^2), w3 = e^c w4 (1 + w2)}, chi = (w1, w3), deg chi = 2.
w* = (e^a, e^c) is omitted; its only preimage is the boundary point P = (w2, w4) = (0, 1), where
f = log(chi/w*) ~ (w2^2, (w4 - 1) + w2) is not etale, so Theorem BC2(a) does not apply.
Near w*, B = {w1 = e^a}, log B = {t1 = 0}; the target direction [e1/xi2 : e2/xi4] is never on it.
Theorem KD predicts 2 exponential points on every sheet k = (k2, k4), with w2 ~ +-sqrt(e1/(2 pi i k2)).
"""
import mpmath as mp

mp.mp.dps = 60
a, b, c, d = mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('-0.4'), mp.mpf('0.7')
e1, e2 = mp.mpc('1.3', '0.4'), mp.mpc('0.8', '-0.6')
TWO_PI_I = 2j * mp.pi


def system(v, k2, k4):
    w2, w4 = v
    y2 = mp.log(w2) + TWO_PI_I * k2
    y4 = mp.log(w4) + TWO_PI_I * k4
    return [1 + w2**2 - mp.exp(e1 / (y2 - b)), w4 * (1 + w2) - mp.exp(e2 / (y4 - d))]


def newton(v, k2, k4, its=80):
    v = [mp.mpc(x) for x in v]
    for _ in range(its):
        F = system(v, k2, k4)
        h = mp.mpf(10)**-30
        J = mp.matrix(2, 2)
        for j in range(2):
            vp = list(v); vp[j] += h
            Fp = system(vp, k2, k4)
            for i in range(2):
                J[i, j] = (Fp[i] - F[i]) / h
        dv = mp.lu_solve(J, mp.matrix(F))
        v = [v[0] - dv[0], v[1] - dv[1]]
        if max(abs(dv[0]), abs(dv[1])) < mp.mpf(10)**-50:
            break
    return v


def exp_point(v, k2, k4):
    w2, w4 = v
    y2 = mp.log(w2) + TWO_PI_I * k2
    y4 = mp.log(w4) + TWO_PI_I * k4
    y1 = a + e1 / (y2 - b)
    y3 = c + e2 / (y4 - d)
    y = [y1, y2, y3, y4]
    rX = max(abs((y1 - a) * (y2 - b) - e1), abs((y3 - c) * (y4 - d) - e2))
    w = [mp.exp(t) for t in y]
    rW = max(abs(w[0] - mp.exp(a) * (1 + w[1]**2)), abs(w[2] - mp.exp(c) * w[3] * (1 + w[1])))
    return y, rX, rW


print(__doc__)
print("Part 1. Two points on every sheet, and their position.")
print("  k2       k4       sign   |w2 sqrt(2 pi i k2/e1)| - 1    |w4 - 1|     res X     res W")
total, worst = 0, mp.mpf(0)
for (k2, k4) in [(10, 7), (100, 37), (1000, -400), (10**4, 3 * 10**4), (10**6, 10**6),
                 (-10**8, 5 * 10**7), (10**12, -3 * 10**11)]:
    roots = []
    for sgn in (1, -1):
        w20 = sgn * mp.sqrt(e1 / (TWO_PI_I * k2))
        v = newton([w20, 1 / (1 + w20)], k2, k4)
        y, rX, rW = exp_point(v, k2, k4)
        roots.append(v)
        worst = max(worst, rX, rW)
        dev = abs(v[0] * mp.sqrt(TWO_PI_I * k2 / e1)) - 1
        print(f"  {k2:<8g} {k4:<8g} {sgn:+d}     {mp.nstr(dev, 3):>12}             "
              f"{mp.nstr(abs(v[1] - 1), 3):>9}   {mp.nstr(rX, 2):>8}  {mp.nstr(rW, 2):>8}")
    assert abs(roots[0][0] - roots[1][0]) > abs(roots[0][0]) / 2, "the two roots coincide"
    assert all(abs(mp.im(mp.log(r[0]))) < mp.pi for r in roots)
    total += 2
print(f"  {total} points, two distinct ones on each sheet; worst residual {mp.nstr(worst, 2)}")

print("\nPart 2. Every sheet of a box: count of distinct exponential points.")
found, sheets = 0, 0
for k2 in range(200, 216):
    for k4 in range(-40, 41, 5):
        sheets += 1
        pts = []
        for sgn in (1, -1):
            w20 = sgn * mp.sqrt(e1 / (TWO_PI_I * k2))
            v = newton([w20, 1 / (1 + w20)], k2, k4)
            y, rX, rW = exp_point(v, k2, k4)
            if rX < mp.mpf(10)**-40 and rW < mp.mpf(10)**-40:
                if all(abs(y[1] - q[1]) > mp.mpf(10)**-10 for q in pts):
                    pts.append(y)
        found += len(pts)
print(f"  {sheets} sheets (k2 = 200..215, k4 = -40..40 step 5): {found} distinct points"
      f" (prediction 2 per sheet: {2 * sheets})")

print("\nPart 3. The points tend to P, where f is not etale: det Df along the solutions (k4 = k2).")
for k2 in (10**2, 10**4, 10**6, 10**8):
    w20 = mp.sqrt(e1 / (TWO_PI_I * k2))
    v = newton([w20, 1 / (1 + w20)], k2, k2)
    w2, w4 = v
    jac = 2 * w2 / ((1 + w2**2) * w4)
    print(f"  k2 = {k2:<6g} |w2| = {mp.nstr(abs(w2), 4):>9}   det Df = {mp.nstr(abs(jac), 4):>9}"
          f"   det Df / |w2| = {mp.nstr(abs(jac / w2), 6)}")


print("\nPart 4. Proposition KD2: a frozen tangent offset, outside Theorem KD.")
print("  X = {(y1 - a)(y2 - b)^2 = e1, (y3 - c)(y4 + tau y2 - d) = e2}, same W. The offset is")
print("  z1 = (0, e2/(u2 + tau u1)): direction [0 : 1], on Lambda = {t1 = 0}, so Theorem KD does")
print("  not apply. The transverse order is j' = 2 (e1/u1^2) and the branch {t1 = 0} is a line,")
print("  so e = j' = 2 < j' + 1 and Proposition KD2 predicts two points per sheet,")
print("  with w2 ~ +-sqrt(e1)/(2 pi i k2).")
tau = mp.mpc('0.5', '0.3')


def system2(v, k2, k4):
    w2, w4 = v
    y2 = mp.log(w2) + TWO_PI_I * k2
    y4 = mp.log(w4) + TWO_PI_I * k4
    return [1 + w2**2 - mp.exp(e1 / (y2 - b)**2), w4 * (1 + w2) - mp.exp(e2 / (y4 + tau * y2 - d))]


def newton2(v, k2, k4, its=80):
    v = [mp.mpc(x) for x in v]
    for _ in range(its):
        F = system2(v, k2, k4)
        h = mp.mpf(10)**-30
        J = mp.matrix(2, 2)
        for jj in range(2):
            vp = list(v); vp[jj] += h
            Fp = system2(vp, k2, k4)
            for i in range(2):
                J[i, jj] = (Fp[i] - F[i]) / h
        dv = mp.lu_solve(J, mp.matrix(F))
        v = [v[0] - dv[0], v[1] - dv[1]]
        if max(abs(dv[0]), abs(dv[1])) < mp.mpf(10)**-50:
            break
    return v


print("  k2       k4       sign   |w2 2 pi i k2/sqrt(e1)| - 1    res X     res W")
found, sheets, worst = 0, 0, mp.mpf(0)
for (k2, k4) in [(10, 7), (100, 37), (1000, -400), (10**4, 3 * 10**4), (10**6, 10**6),
                 (10**9, -2 * 10**9)]:
    for sgn in (1, -1):
        w20 = sgn * mp.sqrt(e1) / (TWO_PI_I * k2)
        v = newton2([w20, 1 / (1 + w20)], k2, k4)
        w2, w4 = v
        y2 = mp.log(w2) + TWO_PI_I * k2
        y4 = mp.log(w4) + TWO_PI_I * k4
        y1 = a + e1 / (y2 - b)**2
        y3 = c + e2 / (y4 + tau * y2 - d)
        rX = max(abs((y1 - a) * (y2 - b)**2 - e1), abs((y3 - c) * (y4 + tau * y2 - d) - e2))
        rW = max(abs(mp.exp(y1) - mp.exp(a) * (1 + mp.exp(y2)**2)),
                 abs(mp.exp(y3) - mp.exp(c) * mp.exp(y4) * (1 + mp.exp(y2))))
        worst = max(worst, rX, rW)
        dev = abs(w2 * TWO_PI_I * k2 / mp.sqrt(e1)) - 1
        print(f"  {k2:<8g} {k4:<8g} {sgn:+d}     {mp.nstr(dev, 3):>12}             "
              f"{mp.nstr(rX, 2):>8}  {mp.nstr(rW, 2):>8}")
for k2 in range(300, 316):
    for k4 in range(-40, 41, 5):
        sheets += 1
        pts = []
        for sgn in (1, -1):
            w20 = sgn * mp.sqrt(e1) / (TWO_PI_I * k2)
            v = newton2([w20, 1 / (1 + w20)], k2, k4)
            w2, w4 = v
            y2 = mp.log(w2) + TWO_PI_I * k2
            res = max(abs(t) for t in system2(v, k2, k4))
            if res < mp.mpf(10)**-40 and abs(mp.im(mp.log(w2))) < mp.pi:
                if all(abs(y2 - q) > mp.mpf(10)**-10 for q in pts):
                    pts.append(y2)
        found += len(pts)
print(f"  worst residual {mp.nstr(worst, 2)}; box k2 = 300..315, k4 = -40..40 step 5: {sheets}"
      f" sheets, {found} distinct points (prediction {2 * sheets})")


print("\nPart 5. Proposition KD2 under a double cancellation: the adapted coordinates.")
print("  W5 = {w1 = e^a (1 + w2 + kap (w4 - 1)^2), w3 = e^c w4 (1 + w2)}, deg chi = 3. The fibre")
print("  over w* is two regular points and the boundary point P = (w2, w4) = (0, 1). The image of")
print("  {w2 = 0} gives the branch Gamma = {t1 = g(t2)}, g(t) = log(1 + kap (e^t - 1)^2), of order")
print("  m = 2. X5: y3 = c + e2/(y4 - d), y1 = a + kap (y3 - c)^2 + kap (y3 - c)^3 + e1/(y2 - b)^4.")
print("  The offset is frozen along nu = [0 : 1] (j = 1), j' = jm = 2, and the distance")
print("  D = t1 - g(t2) of the targets to Gamma has order e = 4 >= j' + 1. On the sheet at P,")
print("  w2 ~ D(2 pi i k): the targets lie at distance |k|^-4 from Gamma, below the error")
print("  |k|^-3 log|k| of linear coordinates.")
mp.mp.dps = 120
TWO_PI_I = 2j * mp.pi
kap = mp.mpc('0.9', '0.2')


def ends5(w2, w4, k2, k4):
    y2 = mp.log(w2) + TWO_PI_I * k2
    y4 = mp.log(w4) + TWO_PI_I * k4
    y3 = c + e2 / (y4 - d)
    y1 = a + kap * (y3 - c)**2 + kap * (y3 - c)**3 + e1 / (y2 - b)**4
    return y1, y2, y3, y4


def system5(v, k2, k4):
    w2, w4 = v
    y1, y2, y3, y4 = ends5(w2, w4, k2, k4)
    return [1 + w2 + kap * (w4 - 1)**2 - mp.exp(y1 - a), w4 * (1 + w2) - mp.exp(y3 - c)]


def newton5(v, k2, k4, its=200):
    v = [mp.mpc(x) for x in v]
    for _ in range(its):
        F = system5(v, k2, k4)
        J = mp.matrix(2, 2)
        for jj in range(2):
            h = abs(v[jj]) * mp.mpf(10)**-30
            vp = list(v); vp[jj] += h
            Fp = system5(vp, k2, k4)
            for i in range(2):
                J[i, jj] = (Fp[i] - F[i]) / h
        dv = mp.lu_solve(J, mp.matrix(F))
        lam = 1
        while abs(lam * dv[0]) > abs(v[0]) / 2:
            lam /= 2
        v = [v[0] - lam * dv[0], v[1] - lam * dv[1]]
        if max(abs(dv[0]) / abs(v[0]), abs(dv[1])) < mp.mpf(10)**-90:
            break
    return v


def starts5(k2, k4):
    t2 = e2 / (TWO_PI_I * k4 - d)
    t1 = kap * t2**2 + kap * t2**3 + e1 / (TWO_PI_I * k2 - b)**4
    D0 = t1 - mp.log(1 + kap * (mp.exp(t2) - 1)**2)
    out = [(D0, mp.exp(t2))]
    for w4 in mp.polyroots([kap, -kap, -1]):
        out.append((-kap * (w4 - 1)**2, w4))
    return out, D0


def residual5(v, k2, k4):
    y1, y2, y3, y4 = ends5(v[0], v[1], k2, k4)
    rX = max(abs(y3 - c - e2 / (y4 - d)),
             abs(y1 - a - kap * (y3 - c)**2 - kap * (y3 - c)**3 - e1 / (y2 - b)**4))
    rW = max(abs(mp.exp(y1) - mp.exp(a) * (1 + mp.exp(y2) + kap * (mp.exp(y4) - 1)**2)),
             abs(mp.exp(y3) - mp.exp(c) * mp.exp(y4) * (1 + mp.exp(y2))))
    return rX, rW


print("  k2        k4        |w2|        |w2/D(2 pi i k) - 1|   |k|^-3 log|k|   res X    res W"
      "   other two sheets: res")
worst = mp.mpf(0)
for (k2, k4) in [(10, 7), (100, 80), (1000, -700), (10**4, 3 * 10**4), (10**6, 10**6),
                 (10**8, -5 * 10**7)]:
    st, D0 = starts5(k2, k4)
    sols = [newton5(s, k2, k4) for s in st]
    res = [residual5(v, k2, k4) for v in sols]
    worst = max([worst] + [max(r) for r in res])
    assert all(abs(mp.im(mp.log(v[0]))) < mp.pi for v in sols)
    assert min(abs(sols[p][0] - sols[q][0]) for p in range(3) for q in range(p)) > abs(D0)
    K = mp.sqrt(k2**2 + k4**2)
    print(f"  {k2:<9g} {k4:<9g} {mp.nstr(abs(sols[0][0]), 3):>10}  {mp.nstr(abs(sols[0][0] / D0 - 1), 3):>12}"
          f"           {mp.nstr(mp.log(K) / K**3, 3):>9}    {mp.nstr(res[0][0], 2):>8} {mp.nstr(res[0][1], 2):>8}"
          f"   {mp.nstr(max(res[1] + res[2]), 2)}")
found, sheets = 0, 0
for k2 in range(300, 316):
    for k4 in range(240, 321, 5):
        sheets += 1
        pts = []
        st, D0 = starts5(k2, k4)
        for s in st:
            v = newton5(s, k2, k4)
            if max(abs(x) for x in system5(v, k2, k4)) < mp.mpf(10)**-80 \
                    and abs(mp.im(mp.log(v[0]))) < mp.pi:
                y2 = mp.log(v[0]) + TWO_PI_I * k2
                if all(abs(y2 - q) > mp.mpf(10)**-10 for q in pts):
                    pts.append(y2)
        found += len(pts)
print(f"  worst residual {mp.nstr(worst, 2)}; box k2 = 300..315, k4 = 240..320 step 5: {sheets}"
      f" sheets, {found} distinct points (prediction 3 per sheet: {3 * sheets})")
