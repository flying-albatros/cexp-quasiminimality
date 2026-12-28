"""Check of Proposition HQ2 (GLOBAL_N4.md §2): a non-real leading normal term gives contacts.

Part 1 (the sign lemma). For a > b >= 1 and z in C^x, on the 2a zero rays of Re(z sigma^a) the
values Re(z sigma^b) take both signs. Checked for a <= 14, all b < a, 400 random phases each.

Part 2 (the far field). A branch at the real point xi = e1 with real tangent plane E = span(e1, e2):
zeta(tau) = e1 + tau^m e2 + sum_{j >= k} tau^j g_j, g_j in C^2 = N_C, with Re g_k, Im g_k
independent and later terms random (so the branch lies in no hyperplane). For a target
(u + t r, v) in E + N with r not parallel to xi, solve Re(omega zeta(tau)) = (u + t r, v) as in the
proof: omega = z(tau) tau^-k from the N-equation, then Newton in s = 1/tau from the predicted ray.
Reported: the largest relative residual of the four real equations, and the slope of
log|tau| against log t, which the proof predicts to be -1/(k - m).
"""
import random
import mpmath as mp

mp.mp.dps = 80
random.seed(5)

# Part 1
worst = None
for a in range(2, 15):
    for b in range(1, a):
        for _ in range(400):
            phase = random.uniform(0, 2 * mp.pi)
            vals = [mp.cos(b * (mp.pi / 2 - phase + j * mp.pi) / a + phase) for j in range(2 * a)]
            lo, hi = min(vals), max(vals)
            gap = min(-lo, hi)
            if worst is None or gap < worst[0]:
                worst = (gap, a, b)
print(f"Part 1: min over cases of min(-min, max) of Re(z sigma^b)/|z| on the zero rays: "
      f"{float(worst[0]):.3f} (a = {worst[1]}, b = {worst[2]}); positive means both signs")


def lsolve(g, v):
    M = mp.matrix([[mp.re(g[0]), -mp.im(g[0])], [mp.re(g[1]), -mp.im(g[1])]])
    x = mp.lu_solve(M, mp.matrix([v[0], v[1]]))
    return x[0] + 1j * x[1]


def far_field(m, k, gs, v, u, r, ts):
    def gam(tau):
        return [sum(g[i] * tau**j for j, g in gs) for i in range(2)]
    zv = lsolve(dict(gs)[k], v)
    a, b = k, k - m
    rows = []
    for t in ts:
        X, Y = u[0] + t * r[0], u[1] + t * r[1]
        eps = 1 if Y > 0 else -1
        cands = [(mp.pi / 2 - mp.arg(zv) + j * mp.pi) / a for j in range(2 * a)]
        th = max(cands, key=lambda th: eps * mp.re(zv * mp.expj(b * th)))
        lam = (abs(Y) / (eps * mp.re(zv * mp.expj(b * th)))) ** (mp.mpf(1) / b)
        s0 = lam * mp.expj(th)

        def F(sr, si):
            tau = 1 / (sr + 1j * si)
            om = lsolve(gam(tau), v) / 1  # Re(om gamma(tau)) = v
            return [mp.re(om) - X, mp.re(om * tau**m) - Y]
        sol = mp.findroot(F, (mp.re(s0), mp.im(s0)), tol=mp.mpf(10)**-60, maxsteps=200)
        tau = 1 / (sol[0] + 1j * sol[1])
        om = lsolve(gam(tau), v)
        zeta = [1, tau**m] + gam(tau)
        target = [X, Y, v[0], v[1]]
        res = max(abs(mp.re(om * zeta[i]) - target[i]) for i in range(4)) / (abs(X) + abs(Y))
        rows.append((t, abs(tau), res))
    return rows


def rc():
    return mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))


print("Part 2: m, k | worst relative residual | slope of log|tau| vs log t (predicted)")
ts = [mp.mpf(10)**e for e in (2, 4, 6, 8)]
for (m, k) in [(1, 2), (1, 3), (1, 4), (2, 3), (2, 5), (3, 4), (3, 7)]:
    gs = [(k, [mp.mpc(1, 0.3), mp.mpc(-0.4, 0.9)]), (k + 1, [rc(), rc()]), (k + 2, [rc(), rc()])]
    worst_res, slopes = 0, []
    for v in [(1, 0.5), (-0.7, 1.2), (0.2, -1.0)]:
        for r in [(1, 1), (-2, 1), (0.5, -1), (3, -0.2), (0, 1)]:
            rows = far_field(m, k, gs, v, (0.3, -0.2), r, ts)
            worst_res = max(worst_res, max(x[2] for x in rows))
            slopes.append((mp.log(rows[-1][1]) - mp.log(rows[-2][1])) / mp.log(100))
    print(f"  {m}, {k} | {float(worst_res):.1e} | {float(min(slopes)):.4f} .. "
          f"{float(max(slopes)):.4f} ({-1 / (k - m):.4f})  [15 targets x 4 values of t]")
