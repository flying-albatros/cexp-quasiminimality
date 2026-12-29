"""Check of Proposition HQ4 (GLOBAL_N4.md §2): the far field when the first normal term is real.

A branch at xi = e1 with real tangent plane E = span(e1, e2): zeta = e1 + tau^m e2 + gamma(tau),
gamma = gamma1 n + gamma2 n', psi = gamma2/gamma1. For a slice v = a n + a' n' (basis (v, n) of
N) and an edge direction r, the half-branch of {A_w = 0} tangent to a zero theta_j (r_p != 0)
or theta' (r_p = 0) is found by bisection for rho = 10^-2 .. 10^-5, as in hq2_check.py, and
kappa := sign(a') * sign(A_v / Im tau^m) there is recorded, for five slices v with a' of both
signs. HQ4(b) says that kappa does not depend on v; HQ4(c) predicts it from the leading term,
  sign(eps_j sin(m theta_j) Lambda_j(r, rho)), Lambda_j evaluated on h_j^0 at rho = 1e-12,
and HQ4(d) for r = +-xi as -sign(r_xi Z'), Z' the sign of Im(conj(tau^m) gamma2)/Im(tau^m).
For each run with sign(A_v / Im tau^m) = +1 the zero of G next to the arc is found and
L_tau(u + t r) = v is checked (u = (0.3, -0.2)): a contact of Proposition HQ2(b).
"""
import mpmath as mp

mp.mp.dps = 80
RHOS = [mp.mpf(10)**(-q) for q in (2, 3, 4, 5)]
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


def zero_near(f, th0):
    w = mp.mpf('0.2')
    for _ in range(60):
        if f(th0 - w) * f(th0 + w) <= 0:
            return bis(f, th0 - w, th0 + w), w
        w /= 2
    raise ValueError("no zero near the arc direction")


def arc(m, gv, gw, r, th0):
    """Sign of A_v/Im tau^m on the arc, and the residual of a contact if the sign is +."""
    signs, res = [], []
    for rho in RHOS:
        def parts(th):
            tau = rho * mp.expj(th)
            tb = mp.conj(tau**m)
            Aw = mp.im((r[1] - r[0] * tb) * gw(tau))
            Av = mp.im((r[1] - r[0] * tb) * gv(tau))
            Bw = mp.im((U[1] - U[0] * tb) * gw(tau))
            Bv = mp.im((U[1] - U[0] * tb) * gv(tau))
            return (mp.im(tau**m) - Bv) * Aw + Bw * Av, Aw, Av, Bv, tau
        tha, w = zero_near(lambda t: parts(t)[1], th0)
        G0, _, a_arc, _, ta = parts(tha)
        sg = int(mp.sign(a_arc / mp.im(ta**m)))
        signs.append(sg)
        if sg < 0:
            continue
        d = mp.mpf(10)**-70
        lo = None
        while d < w and lo is None:
            for side in (1, -1):
                if mp.sign(parts(tha + side * d)[0]) != mp.sign(G0):
                    lo, hi = tha, tha + side * d
                    break
            d *= 2
        th = bis(lambda t: parts(t)[0], min(lo, hi), max(lo, hi))
        _, _, Av, Bv, tau = parts(th)
        t = (mp.im(tau**m) - Bv) / Av
        x = (U[0] + t * r[0], U[1] + t * r[1])
        L = [mp.im((x[1] - x[0] * mp.conj(tau**m)) * g(tau)) / mp.im(tau**m) for g in (gv, gw)]
        res.append(max(abs(L[0] - 1), abs(L[1])))
    return signs, res


def pred_R(m, k, d, g1, g2, th0, r):
    rho = mp.mpf(10)**-12
    th, _ = zero_near(lambda t: mp.im(g1(rho * mp.expj(t))), th0)
    tau = rho * mp.expj(th)
    psi = g2(tau) / g1(tau)
    eps = mp.sign(mp.re(g1(tau)))
    lam = r[1] * mp.im(psi) - mp.mpf(d) / k * r[0] * rho**m * mp.sin(m * th0) * mp.re(psi)
    return int(mp.sign(eps * mp.sin(m * th0) * lam))


def pred_X(m, g2, th0, r):
    tau = mp.mpf(10)**-12 * mp.expj(th0)
    Z = mp.sign(mp.im(mp.conj(tau**m) * g2(tau)) / mp.im(tau**m))
    return int(-mp.sign(r[0] * Z))


def case(label, m, k, d, c, g1, g2, edges):
    print(label)
    ok = bad = contacts = 0
    worst = mp.mpf(0)
    arcs = [((j * mp.pi - mp.arg(c)) / k, 'R') for j in range(2 * k)]
    arcs += [((j * mp.pi - mp.arg(c)) / (k - m), 'X') for j in range(2 * (k - m))]
    for th, kind in arcs:
        if abs(mp.sin(m * th)) < 1e-9:
            continue
        for r in edges:
            if (kind == 'R') != (r[1] != 0):
                continue
            r = (mp.mpf(r[0]), mp.mpf(r[1]))
            p = pred_R(m, k, d, g1, g2, th, r) if kind == 'R' else pred_X(m, g2, th, r)
            kap = []
            for (a, ap) in SLICES:
                a, ap = mp.mpf(a), mp.mpf(ap)
                gv = lambda t, a=a, ap=ap: g2(t) / ap
                gw = lambda t, a=a, ap=ap: g1(t) - (a / ap) * g2(t)
                signs, res = arc(m, gv, gw, r, th)
                kap += [s * int(mp.sign(ap)) for s in signs]
                contacts += len(res)
                if res:
                    worst = max(worst, max(res))
            good = all(x == p for x in kap)
            ok, bad = ok + good, bad + (not good)
            print(f"  {kind}-arc {float(th):+.3f} r=({float(r[0]):+.1f},{float(r[1]):+.0f}): "
                  f"kappa predicted {p:+d}; found " + ''.join('+' if x > 0 else '-' for x in kap)
                  + ('' if good else '  MISMATCH'))
    print(f"  {ok} (arc, edge) pairs as predicted, {bad} not; {contacts} contacts solved, "
          f"residuals <= {float(worst):.0e}")


EDGES = [(1, 1), (-1, 1), (3, -1), (-0.5, -1), (1, 0), (-1, 0)]
SLICES = [(0.6, 1), (-1.5, 1), (2, 1), (0.3, -1), (-2, -1)]
# E1: m = 1, k = 2, gamma1 = u^2 with u = sqrt(c) tau, psi = f u^2 + i g u^3 (d = 2):
# Im psi has order 3 = m + d on h_j^0 for j even and vanishes identically for j odd.
c = mp.mpc('0.7', '0.4')
sc = mp.sqrt(c)
f, g = mp.mpf('1.3'), mp.mpf('0.9')
case("E1: m=1, k=2, d=2, psi = 1.3 u^2 + 0.9i u^3", 1, 2, 2, c, lambda t: (sc * t)**2,
     lambda t: (sc * t)**2 * (f * (sc * t)**2 + 1j * g * (sc * t)**3), EDGES)
# E2: m = 2, k = 3, gamma1 = u^3 with u = c^(1/3) tau, psi = f u + i g u^2 (d = 1): at the
# usable zero with u real, Im psi has order 2 < m + d = 3, a case beyond Proposition HQ2(e).
c = mp.mpc('0.5', '-0.9')
cu = mp.cbrt(c)
f, g = mp.mpf('0.8'), mp.mpf('-1.1')
case("E2: m=2, k=3, d=1, psi = 0.8 u - 1.1i u^2", 2, 3, 1, c, lambda t: (cu * t)**3,
     lambda t: (cu * t)**3 * (f * (cu * t) + 1j * g * (cu * t)**2), EDGES)
# E3: m = 1, gamma1 = i tau^2, gamma2 = gamma1^4, a real normal curve with l = 4.
c = mp.mpc(0, 1)
case("E3: m=1, gamma1 = i tau^2, gamma2 = gamma1^4", 1, 2, 6, c,
     lambda t: c * t**2, lambda t: (c * t**2)**4,
     [(1, 1), (1, -1), (-1, 1), (-1, -1), (1, 0), (-1, 0)])
