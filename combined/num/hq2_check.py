"""Check of Proposition HQ2 (GLOBAL_N4.md §2): contacts from the slices parallel to E.

A branch at the real point xi = e1 with real tangent plane E = span(e1, e2):
zeta(tau) = e1 + tau^m e2 + gamma(tau), gamma valued in N_C = C^2 (real basis n = (1,0),
n' = (0,1) of N). For a slice direction v, a basis (v, w) of N, an edge u + R_+ r of T_v and a
zero theta* as in Proposition HQ2(b), steps 3-5 of the proof are carried out: for rho = 10^-1 ..
10^-4 the zero theta_rho of G(rho e^{i theta}) near theta* is found, t_rho is computed, and
L_tau(u + t_rho r) = v is verified. Reported: t_rho (which should grow like rho^(m - k_v)),
theta_rho - theta*, and the residual |L_tau(u + t r) - v|.
Case (c): Re g_k, Im g_k independent. Case (d): g_k = c n real-proportional, v not on R n,
w = n. Case (b) with v = n. Control: the edge with the other sign of r_p gives t_rho < 0.
"""
import mpmath as mp

mp.mp.dps = 60


def arc(m, gam, v, w, u, r, thstar, rhos=(1e-1, 1e-2, 1e-3, 1e-4), eta=mp.mpf('0.05')):
    v, w, u, r = ([mp.mpf(str(x)) for x in y] for y in (v, w, u, r))
    det = v[0] * w[1] - v[1] * w[0]

    def coords(y):  # coordinates of y in the basis (v, w)
        return ((y[0] * w[1] - y[1] * w[0]) / det, (v[0] * y[1] - v[1] * y[0]) / det)

    def parts(rho, th):
        tau = rho * mp.expj(th)
        g = gam(tau)
        A = coords([mp.im((r[1] - r[0] * mp.conj(tau**m)) * gi) for gi in g])
        B = coords([mp.im((u[1] - u[0] * mp.conj(tau**m)) * gi) for gi in g])
        G = (mp.im(tau**m) - B[0]) * A[1] + B[1] * A[0]
        return G, A, B, tau
    rows = []
    for rho in [mp.mpf(str(x)) for x in rhos]:
        lo, hi = thstar - eta, thstar + eta
        if parts(rho, lo)[0] * parts(rho, hi)[0] > 0:
            rows.append((rho, None, None, None))
            continue
        for _ in range(200):  # bisection
            mid = (lo + hi) / 2
            if parts(rho, lo)[0] * parts(rho, mid)[0] <= 0:
                hi = mid
            else:
                lo = mid
        th = (lo + hi) / 2
        G, A, B, tau = parts(rho, th)
        t = (mp.im(tau**m) - B[0]) / A[0]
        x = (u[0] + t * r[0], u[1] + t * r[1])
        L = [mp.im((x[1] - x[0] * mp.conj(tau**m)) * gi) / mp.im(tau**m) for gi in gam(tau)]
        rows.append((rho, t, th - thstar, max(abs(L[0] - v[0]), abs(L[1] - v[1]))))
    return rows


def show(label, rows, kv, m):
    print(label)
    for rho, t, dth, res in rows:
        if t is None:
            print(f"    rho = {float(rho):.0e}: no sign change of G")
        else:
            print(f"    rho = {float(rho):.0e}: t = {float(t):+.4e}  t*rho^(k_v-m) = "
                  f"{float(t * rho**(kv - m)):+.5f}  theta-theta* = {float(dth):+.2e}  "
                  f"residual = {float(res):.1e}")


u = (0.3, -0.2)
# case (c): m = 1, k = 2, g_2 non-real-proportional, later terms random
gc = lambda tau: [mp.mpc(1, 0.3) * tau**2 + mp.mpc(0.4, -0.7) * tau**3,
                  mp.mpc(-0.4, 0.9) * tau**2 + mp.mpc(-0.2, 0.5) * tau**4]
v, w = (0.6, 1.0), (1.0, -0.3)
det = mp.mpf('0.6') * mp.mpf('-0.3') - 1
bw = (mp.mpf('0.6') * mp.mpc(-0.4, 0.9) - mp.mpc(1, 0.3)) / det     # w-coordinate of g_2
bv = (mp.mpc(1, 0.3) * mp.mpf('-0.3') - mp.mpc(-0.4, 0.9)) / det    # v-coordinate of g_2
for j in range(4):
    th = (j * mp.pi - mp.arg(bw)) / 2
    sg = mp.sign(mp.sin(th) * mp.im(bv * mp.expj(2 * th)))
    show(f"(c) m=1, k=2, v={v}, theta*={float(th):+.3f}, r=(0.4, {int(sg):+d})",
         arc(1, gc, v, w, u, (0.4, float(sg)), th), 2, 1)
# case (d): g_2 = c n, the n'-coordinate starts at order 4
c, c2 = mp.mpc(0.7, 0.4), mp.mpc(-0.3, 0.8)
gd = lambda tau: [c * tau**2 + mp.mpc(0.2, -0.5) * tau**3, c2 * tau**4 + mp.mpc(0.1, 0.3) * tau**5]
v, w = (0.6, 1.0), (1.0, 0.0)
for j in range(4):
    th = (j * mp.pi - mp.arg(c)) / 2
    sg = mp.sign(mp.sin(th) * mp.im(c2 * mp.expj(4 * th)) / v[1])
    show(f"(d) m=1, k=2, k'=4, v={v}, theta*={float(th):+.3f}, r=(0.4, {int(sg):+d})",
         arc(1, gd, v, w, u, (0.4, float(sg)), th), 4, 1)
# case (b) with v = n for the same branch: zeros of Im(c2 e^{4 i theta})
v, w = (1.0, 0.0), (0.0, 1.0)
for j in range(4):
    th = (j * mp.pi - mp.arg(c2)) / 4
    sg = mp.sign(mp.sin(th) * mp.im(c * mp.expj(2 * th)))
    show(f"(b) v=n, theta*={float(th):+.3f}, r=(-0.7, {int(sg):+d})",
         arc(1, gd, v, w, u, (-0.7, float(sg)), th), 2, 1)
# a cusp: m = 2, k = 3, case (d) with k' = 5
gm = lambda tau: [mp.mpc(0.5, -0.9) * tau**3, mp.mpc(0.8, 0.2) * tau**5 + mp.mpc(0.3, 0.1) * tau**6]
v, w = (-0.5, 1.0), (1.0, 0.0)
for j in range(6):
    th = (j * mp.pi - mp.arg(mp.mpc(0.5, -0.9))) / 3
    s2 = mp.sin(2 * th)
    if abs(s2) < 1e-6:
        continue
    sg = mp.sign(s2 * mp.im(mp.mpc(0.8, 0.2) * mp.expj(5 * th)) / v[1])
    show(f"(d) m=2, k=3, k'=5, v={v}, theta*={float(th):+.3f}, r=(0.4, {int(sg):+d})",
         arc(2, gm, v, w, u, (0.4, float(sg)), th), 5, 2)
    break
# control: the other sign of r_p in case (d), first zero
th = (0 * mp.pi - mp.arg(c)) / 2
sg = -mp.sign(mp.sin(th) * mp.im(c2 * mp.expj(4 * th)) / 1.0)
show(f"control, (d) with the other sign: r=(0.4, {int(sg):+d})",
     arc(1, gd, (0.6, 1.0), (1.0, 0.0), u, (0.4, float(sg)), th), 4, 1)
