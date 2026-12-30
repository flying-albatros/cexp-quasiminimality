"""
pinned_check.py -- Proposition D2_0+ on a pinned sheet of a non-reduced D2 plane (MULT_PLANES.md 4).

W = {s1 + s2 = c, s1 + s3 + s4 = 0}, so W' = {s1 + s2 = c}, Pi = span(e3, e4) is in R(W),
and near s1 = 1 the fibre equation is G = s1 + s3 + s4 (exponents 0, e3*, e4*).
L1 := y3 + alpha*y4, L2 := y4 + gamma*y3 (complex alpha, gamma, a2).

(P1) e = 1.  X1 = {y1 (y1 - 1) L1 = 1,  y2 (y2 - 1) L2 = a2}.  Top forms y1^2 L1, y2^2 L2, so Pi_C
     has multiplicity 4 in C. The pinned sheet y1 -> 0, y2 -> 1 (unramified, e = 1) has pinned
     value (0, 1); e^{(0,1)} = (1, e) lies on W' iff c = 1 + e. psi = e^{y1} + e^{y2} - c has
     first term f_1 = -1/L1 + e*a2/L2, with the simple zero direction zeta1 where L2 = e*a2*L1.
(P2) e = 2.  X2 = {y1^2 L1 = 1,  (y2 - 1)^2 L2 = a2}.  Same multiplicity 4. The sheet
     y1 = L1^{-1/2}, y2 = 1 + eps*(a2/L2)^{1/2} (e = 2) has pinned value (0, 1); its first term
     f_{1/2} = L1^{-1/2} + e*eps*(a2/L2)^{1/2} vanishes where L2 = e^2*a2*L1. Here Sigma has the
     sublinear correction t(w) ~ tau0 * w^{1/2} of Corollary PN_1(d).
For both, the script follows Sigma: z = w*zeta1 + t*zeta2 with psi = 0, then the fibre zeros
near the edge [0, mu_3] (1 + e^{z3} = 0, e^{z4} small), polishes on the full 4 x 4 system at 50
digits, and records |y|, |y' - (0, 1)|, t(w)/w^{1/2} and the direction of y.
Control: c = 1 + e + 0.1 (pinned value off W'): Newton from the same starts does not converge to
points of X x W near the sheet (Lemma D2_0(b), Corollary PN_1(b)).
"""
import mpmath as mp

mp.mp.dps = 50
E = mp.e
alpha = mp.mpc(0.3, 0.2)
gamma = mp.mpc(-0.4, 0.5)
a2 = mp.mpc(0.7, -0.3)


def L1(z):
    return z[0] + alpha * z[1]


def L2(z):
    return z[1] + gamma * z[0]


def sheet(kind, z, eps=1):
    if kind == 1:
        y1 = (1 - mp.sqrt(1 + 4 / L1(z))) / 2          # root of y^2 - y - 1/L1 near 0
        y2 = (1 + mp.sqrt(1 + 4 * a2 / L2(z))) / 2     # root of y^2 - y - a2/L2 near 1
    else:
        y1 = 1 / mp.sqrt(L1(z))
        y2 = 1 + eps * mp.sqrt(a2 / L2(z))
    return y1, y2


def Phi(kind, y):
    z = (y[2], y[3])
    if kind == 1:
        return [y[0] * (y[0] - 1) * L1(z) - 1, y[1] * (y[1] - 1) * L2(z) - a2]
    return [y[0] ** 2 * L1(z) - 1, (y[1] - 1) ** 2 * L2(z) - a2]


def run(kind, c, js):
    if kind == 1:
        zeta1 = (1 - E * a2 * alpha, E * a2 - gamma)
    else:
        zeta1 = (1 - E ** 2 * a2 * alpha, E ** 2 * a2 - gamma)
    zeta2 = (mp.mpf(0), mp.mpf(1))
    ratio = zeta1[1] / zeta1[0]
    sgn = 1 if mp.im(ratio) > 0 else -1     # need Re(w*zeta1_4) < 0 on the edge 1 + e^{z3} = 0
    print(f"  zeta1 = ({mp.nstr(zeta1[0], 6)}, {mp.nstr(zeta1[1], 6)}), Im(zeta1_4/zeta1_3) ="
          f" {mp.nstr(mp.im(ratio), 6)}")
    rows = []
    for j in js:
        jj = sgn * j
        w0 = 1j * mp.pi * (2 * jj + 1) / zeta1[0]
        zc = (w0 * zeta1[0], w0 * zeta1[1])
        eps = 1
        if kind == 2:
            r = -(1 / mp.sqrt(L1(zc))) / (E * mp.sqrt(a2 / L2(zc)))
            eps = 1 if mp.re(r) > 0 else -1

        def zz(w, t):
            return (w * zeta1[0] + t * zeta2[0], w * zeta1[1] + t * zeta2[1])

        def Q(w, t):
            y1, y2 = sheet(kind, zz(w, t), eps)
            return mp.exp(y1) + mp.exp(y2) - c

        def Fib(w, t):
            z = zz(w, t)
            y1, _ = sheet(kind, z, eps)
            return mp.exp(y1) + mp.exp(z[0]) + mp.exp(z[1])

        # start for t: e = 1: t bounded; e = 2: t ~ tau0 w^{1/2} (formula in MULT_PLANES.md 6.3)
        if kind == 1:
            tinit = mp.mpc(0)
        else:
            l1 = L1(zeta2) / L1(zeta1)
            l2 = L2(zeta2) / L2(zeta1)
            y1c, _ = sheet(2, zc, eps)
            tinit = (1 + 1 / E) / (y1c * L1(zeta1) * (l1 - l2))
        try:
            t0 = mp.findroot(lambda t: Q(w0, t), tinit)
            w, t = mp.findroot([lambda w, t: Q(w, t), lambda w, t: Fib(w, t)], (w0, t0))
            z = zz(w, t)
            y1, y2 = sheet(kind, z, eps)
            y = [y1, y2, z[0], z[1]]

            def full(a, b, cc, d):
                p1, p2 = Phi(kind, [a, b, cc, d])
                return [p1, p2, mp.exp(a) + mp.exp(b) - c, mp.exp(a) + mp.exp(cc) + mp.exp(d)]
            y = list(mp.findroot(full, tuple(y)))
        except Exception as ex:  # noqa: BLE001
            rows.append((jj, None, str(ex)[:50]))
            continue
        res = max(abs(v) for v in full(*y))
        nz = mp.sqrt(abs(y[2]) ** 2 + abs(y[3]) ** 2)
        dev = mp.sqrt(abs(y[0]) ** 2 + abs(y[1] - 1) ** 2)
        # direction of z versus zeta1: |z/|z| - phase * zeta1/|zeta1||
        zeta1n = mp.sqrt(abs(zeta1[0]) ** 2 + abs(zeta1[1]) ** 2)
        lam = (y[2] * mp.conj(zeta1[0]) + y[3] * mp.conj(zeta1[1])) / zeta1n ** 2
        ang = mp.sqrt(abs(y[2] - lam * zeta1[0]) ** 2 + abs(y[3] - lam * zeta1[1]) ** 2) / nz
        rows.append((jj, (nz, dev, t / mp.sqrt(w), t / w, ang), res))
    return rows


z1p = (1 - E ** 2 * a2 * alpha, E ** 2 * a2 - gamma)
z2p = (mp.mpf(0), mp.mpf(1))
l1p, l2p = L1(z2p) / L1(z1p), L2(z2p) / L2(z1p)
TAU0 = abs((1 + 1 / E) * mp.sqrt(L1(z1p)) / (L1(z1p) * (l1p - l2p)))
for kind in (1, 2):
    print(f"(P{kind}) e = {kind}: c = 1 + e (pinned value on W')")
    if kind == 2:
        print(f"  predicted |tau0| = |t/w^(1/2)| limit = (1 + 1/e)|L1(zeta1)|^(1/2)/"
              f"|L1(zeta1)(l1 - l2)| = {mp.nstr(TAU0, 8)}")
    for jj, data, res in run(kind, 1 + E, [5, 10, 20, 40, 80, 160, 320, 640]):
        if data is None:
            print(f"  j = {jj:5d}: no convergence ({res})")
            continue
        nz, dev, tw, tw1, ang = data
        print(f"  j = {jj:5d}: |z| = {mp.nstr(nz, 7):>10}, |y' - (0,1)| = {mp.nstr(dev, 4):>9},"
              f" |y'-(0,1)|*|z|^(1/e) = {mp.nstr(dev * nz ** (mp.mpf(1) / kind), 5):>7},"
              f" |t/w^(1/2)| = {mp.nstr(abs(tw), 5):>7}, |t/w| = {mp.nstr(abs(tw1), 3):>8},"
              f" angle(z, zeta1) = {mp.nstr(ang, 3):>8}, residual = {mp.nstr(res, 3)}")
    print(f"(P{kind}) control: c = 1 + e + 0.1 (pinned value off W')")
    ok = 0
    for jj, data, res in run(kind, 1 + E + mp.mpf('0.1'), [5, 10, 20, 40, 80]):
        if data is None:
            print(f"  j = {jj:5d}: no convergence ({res})")
            continue
        nz, dev, tw, tw1, ang = data
        near = dev < mp.mpf('0.5')
        print(f"  j = {jj:5d}: converged to |z| = {mp.nstr(nz, 6)}, |y' - (0,1)| = "
              f"{mp.nstr(dev, 4)}, residual = {mp.nstr(res, 3)}"
              f"{'  (near the sheet!)' if near and res < 1e-30 else ''}")
