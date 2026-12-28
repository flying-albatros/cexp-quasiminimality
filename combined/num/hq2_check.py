"""Check of Proposition HQ2 (GLOBAL_N4.md §2): contacts from the slices parallel to E.

A branch at the real point xi = e1 with real tangent plane E = span(e1, e2):
zeta(tau) = e1 + tau^m e2 + gamma(tau), with gamma = gamma_v v + gamma_w w in a basis (v, w) of N.
For an edge u + R_+ r of T_v and a zero theta_j as in Proposition HQ2(b), steps 4-5 of the proof
are carried out: for rho = 10^-1 .. 10^-4 the half-branch h_j of {A_w = 0} near theta_j is found
by bisection, then the zero of G next to it, then t_rho, and L_tau(u + t_rho r) = v is checked.
Reported per run: the sign of A_v / Im tau^m on h_j, t_rho * rho^(e - m) (e the order of A_v on
h_j, so this should converge), and the largest residual of L_tau(u + t r) = v.
"""
import mpmath as mp

mp.mp.dps = 80
RHOS = [mp.mpf(10)**(-q) for q in (1, 2, 3, 4)]
U = (mp.mpf('0.3'), mp.mpf('-0.2'))


def bis(f, a, b):
    fa = f(a)
    for _ in range(260):
        c = (a + b) / 2
        fc = f(c)
        if fa * fc <= 0:
            b = c
        else:
            a, fa = c, fc
    return (a + b) / 2


def run(m, gv, gw, r, th0, e):
    r = (mp.mpf(r[0]), mp.mpf(r[1]))
    out = []
    for rho in RHOS:
        def parts(th):
            tau = rho * mp.expj(th)
            tb = mp.conj(tau**m)
            Aw = mp.im((r[1] - r[0] * tb) * gw(tau))
            Av = mp.im((r[1] - r[0] * tb) * gv(tau))
            Bw = mp.im((U[1] - U[0] * tb) * gw(tau))
            Bv = mp.im((U[1] - U[0] * tb) * gv(tau))
            return (mp.im(tau**m) - Bv) * Aw + Bw * Av, Aw, Av, Bv, tau
        w = mp.mpf('0.2')
        while parts(th0 - w)[1] * parts(th0 + w)[1] > 0:
            w /= 2
        tha = bis(lambda t: parts(t)[1], th0 - w, th0 + w)
        G0, _, a_arc, _, ta = parts(tha)
        sgn = int(mp.sign(a_arc / mp.im(ta**m)))
        # the zero of G next to the arc: scan outwards geometrically on both sides
        lo = hi = None
        d = mp.mpf(10)**-70
        while d < w and lo is None:
            for side in (1, -1):
                if mp.sign(parts(tha + side * d)[0]) != mp.sign(G0):
                    lo, hi = tha, tha + side * d
                    break
            d *= 2
        if lo is None:
            out.append((sgn, None, None))
            continue
        th = bis(lambda t: parts(t)[0], min(lo, hi), max(lo, hi))
        G, Aw, Av, Bv, tau = parts(th)
        t = (mp.im(tau**m) - Bv) / Av
        x = (U[0] + t * r[0], U[1] + t * r[1])
        L = [mp.im((x[1] - x[0] * mp.conj(tau**m)) * g(tau)) / mp.im(tau**m) for g in (gv, gw)]
        out.append((sgn, t * rho**(e - m), max(abs(L[0] - 1), abs(L[1]))))
    return out


def show(label, rows):
    s = '  '.join(f"[{x[0]:+d} {float(x[1]):+.4f}]" if x[1] is not None else f"[{x[0]:+d} none]"
                  for x in rows)
    res = max((x[2] for x in rows if x[2] is not None), default=None)
    print(f"{label}\n    sign, t*rho^(e-m): {s}   residual <= "
          f"{float(res):.0e}" if res is not None else f"{label}\n    {s}")


m1 = 1
# (d): g_2 not real-proportional; basis v = (0.6, 1), w = (1, -0.3) of N = R^2
g2 = (mp.mpc(1, 0.3), mp.mpc(-0.4, 0.9))
g3 = (mp.mpc(0.4, -0.7), mp.mpc(0, 0))
g4 = (mp.mpc(0, 0), mp.mpc(-0.2, 0.5))
v, w = (mp.mpf('0.6'), mp.mpf(1)), (mp.mpf(1), mp.mpf('-0.3'))
det = v[0] * w[1] - v[1] * w[0]


def coords(y):
    return ((y[0] * w[1] - y[1] * w[0]) / det, (v[0] * y[1] - v[1] * y[0]) / det)


gam = lambda t: [g2[i] * t**2 + g3[i] * t**3 + g4[i] * t**4 for i in range(2)]
gvd = lambda t: coords(gam(t))[0]
gwd = lambda t: coords(gam(t))[1]
bv, bw = coords(g2)
for j in range(4):
    th = (j * mp.pi - mp.arg(bw)) / 2
    sg = int(mp.sign(mp.sin(th) * mp.im(bv * mp.expj(2 * th))))
    show(f"(d) m=1 k=2, theta_j={float(th):+.3f}, r=(0.4,{sg:+d})", run(1, gvd, gwd, (0.4, sg), th, 2))
# (e): g_2 = c n, the n'-coordinate from tau^4; v = (0.6, 1) not on R n, w = n = (1, 0)
c, c2 = mp.mpc(0.7, 0.4), mp.mpc(-0.3, 0.8)
gn = lambda t: c * t**2 + mp.mpc(0.2, -0.5) * t**3          # n-coordinate
gn2 = lambda t: c2 * t**4 + mp.mpc(0.1, 0.3) * t**5         # n'-coordinate
gve = lambda t: gn2(t) / 1                                   # v-coordinate in basis (v, n), v = (0.6, 1)
gwe = lambda t: gn(t) - mp.mpf('0.6') * gn2(t)               # n-coordinate in that basis
for j in range(4):
    th = (j * mp.pi - mp.arg(c)) / 2
    sg = int(mp.sign(mp.sin(th) * mp.im(c2 * mp.expj(4 * th))))
    show(f"(e) m=1 k=2 k'=4, theta_j={float(th):+.3f}, r=(0.4,{sg:+d})", run(1, gve, gwe, (0.4, sg), th, 4))
# (c) at v = n for the same branch: gamma_v = n-coordinate, gamma_w = n'-coordinate
for j in range(4):
    th = (j * mp.pi - mp.arg(c2)) / 4
    sg = int(mp.sign(mp.sin(th) * mp.im(c * mp.expj(2 * th))))
    show(f"(c) v=n, theta_j={float(th):+.3f}, r=(-0.7,{sg:+d})", run(1, gn, gn2, (-0.7, sg), th, 2))
# a cusp, m = 2, k = 3, k' = 5, case (e) with v = (-0.5, 1), w = n
cc, cc2 = mp.mpc(0.5, -0.9), mp.mpc(0.8, 0.2)
gnc = lambda t: cc * t**3
gn2c = lambda t: cc2 * t**5 + mp.mpc(0.3, 0.1) * t**6
for j in range(6):
    th = (j * mp.pi - mp.arg(cc)) / 3
    if abs(mp.sin(2 * th)) > 1e-6:
        sg = int(mp.sign(mp.sin(2 * th) * mp.im(cc2 * mp.expj(5 * th))))
        show(f"(e) cusp m=2 k=3 k'=5, theta_j={float(th):+.3f}, r=(0.4,{sg:+d})",
             run(2, gn2c, lambda t: gnc(t) + mp.mpf('0.5') * gn2c(t), (0.4, sg), th, 5))
        break
# (f): gamma on a real curve: gamma_w = z, gamma_v = F(z) = 1.3 z^2 - 0.6 z^3, l = 2
zf = lambda t: c * t**2 + mp.mpc(0.1, 0.2) * t**3
Ff = lambda t: mp.mpf('1.3') * zf(t)**2 - mp.mpf('0.6') * zf(t)**3
for j in range(4):
    th = (j * mp.pi - mp.arg(c)) / 2
    eps = int(mp.sign(mp.re(c * mp.expj(2 * th))))
    for rx in (-1, 1):
        show(f"(f) theta_j={float(th):+.3f} eps_j={eps:+d}, r=({0.8 * rx:+.1f},1), "
             f"predicted sign {-rx:+d}", run(1, Ff, zf, (0.8 * rx, 1), th, 5))
# an edge parallel to xi (r_p = 0) in case (d): arcs of Im(conj(tau) gamma_w) = 0
for j in range(2):
    th = j * mp.pi - mp.arg(bw)
    for sx in (-1, 1):
        show(f"(b) edge r=({sx:+d},0), theta_j={float(th):+.3f}", run(1, gvd, gwd, (sx, 0), th, 3))
