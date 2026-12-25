"""Numerical check of Theorem LS2, case (beta): the log-scale chart at a boundary curve of a surface
(PRODUCTS_SURFACE.md, section 4).

Setting (n = 4).  X = {Phi1 = x1, Phi2 = x2} in C^4, with top forms
    F1 = mu y1 y2 + Q1(y1, y3, y4),      F2 = y2 (l1 y1 + l3 y3 + l4 y4) + Q2(y1, y3, y4),
so xi0 = e2 is a smooth real point of C_X = Z(F1, F2), with gradients L1 = mu e1, L2 = (l1, 0, l3, l4).
The row space of L contains the rational vector q = e1 and no other rational direction
(l3/l4 not in Q).  After row reduction the rows are q and L2' = (0, 0, l3, l4); the coincidence
value is w* = exp(-c1/mu), c_i = (coefficient of y2 in Phi_i).
W is the rational surface
    s(u, g) = ( w* (1 + kappa u^k), g, u (1 + a g + b u), (cc + g)^3 (1 + e u) ),
so s1 = s^q omits w* on W, and equals it identically on the boundary curve D = {u = 0}, which lies
over the ray v_rho = e3 (q.v_rho = 0).  Theorem GK (with Proposition BR) therefore gives nothing at
xi0: the coincidence s^q = w* has no solution on W.

Case (beta): L2'.v_rho = l3 != 0, and G = Z l3 + Z l4 is a lattice in C (l3/l4 not real).
The second equation, l3 Z3 + l4 Z4 + c'' = O(log^2 K / K), contains the drift l3 log u with
log u ~ -(1/k) log K.  It is compensated by the sheet: p = (0, K, p3, p4) with
    2 pi i (l3 p3 + l4 p4) ~ -[ l3 log u + h_D(g) + c'' ],   h_D(g) = l3 log(1 + a g) + 3 l4 log(cc + g),
so |(p3, p4)| grows like log K, while the first equation is the log-scale balance
    log(1 + kappa u^k) = -N1(Z) / (2 pi i K mu),   N1 = Phi1 - x1.
For each K we choose (p3, p4) by rounding, solve the exact 2x2 system Phi1 = x1, Phi2 = x2 in
(L, g) = (log u, g) by Newton from the predicted point, and report the sheet, log|u|/log K,
the predicted-vs-actual u, and the residual.
"""
from mpmath import mp, mpf, mpc, log, exp, pi, findroot, fabs, nstr, re, im, matrix, lu_solve

mp.dps = 50
I2PI = 2j * pi

mu = mpc('0.9', '0.35')
l1, l3, l4 = mpc('0.4', '-0.3'), mpc('0.6', '0.25'), mpc('-0.2', '0.55')     # l3/l4 not real
Q1 = {(0, 0): mpc('0.3', '0.1'), (0, 2): mpc('-0.25', '0.2'), (0, 3): mpc('0.15', '0.3'),
      (2, 2): mpc('0.2', '-0.1'), (2, 3): mpc('-0.3', '0.25'), (3, 3): mpc('0.35', '0.15')}
Q2 = {(0, 0): mpc('-0.2', '0.3'), (0, 2): mpc('0.1', '0.4'), (0, 3): mpc('0.3', '-0.2'),
      (2, 2): mpc('-0.15', '-0.25'), (2, 3): mpc('0.25', '0.1'), (3, 3): mpc('0.1', '-0.3')}
ph1 = [mpc('0.5', '0.2'), mpc('0.3', '-0.6'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')]
ph2 = [mpc('-0.3', '0.4'), mpc('0.6', '0.2'), mpc('0.1', '-0.5'), mpc('-0.2', '0.2')]
c10, c20 = mpc('0.2', '-0.3'), mpc('-0.1', '0.25')
x1, x2 = mpc('0.7', '0.4'), mpc('-0.5', '0.6')
kappa, aa, bb, cc, ee = mpc('0.6', '0.8'), mpc('0.5', '-0.3'), mpc('0.3', '0.2'), mpc('1.2', '0.4'), mpc('0.4', '-0.2')


def quad(Q, y):
    return sum(v * y[i] * y[j] for (i, j), v in Q.items())


def Phi1(y):
    return mu * y[0] * y[1] + quad(Q1, y) + sum(ph1[i] * y[i] for i in range(4)) + c10


def Phi2(y):
    return y[1] * (l1 * y[0] + l3 * y[2] + l4 * y[3]) + quad(Q2, y) + sum(ph2[i] * y[i] for i in range(4)) + c20


c1, c2 = ph1[1], ph2[1]            # Phi_{i,1}(xi0) with xi0 = e2
logw = -c1 / mu                    # branch with j0 = 0, so p1 = 0
cpp = c2 - l1 * c1 / mu            # c'' after row reduction


def gofeta(eta):
    """The point of D in the log-coordinate eta = log(cc + g) around the corner g = -cc."""
    return -cc + exp(eta)


def hD(eta):
    return l3 * log(1 + aa * gofeta(eta)) + 3 * l4 * eta


def y_of(L, eta, K, p3, p4, k):
    u, g = exp(L), gofeta(eta)
    return [logw + log(1 + kappa * u ** k), I2PI * K + log(g),
            I2PI * p3 + L + log(1 + aa * g + bb * u), I2PI * p4 + 3 * eta + log(1 + ee * u)]


def run(k, eta0, Ks):
    print("=" * 108)
    print("contact order k =", k, "  start point g0 =", nstr(gofeta(eta0), 6),
          "  lattice G = Z l3 + Z l4, l3/l4 =", nstr(l3 / l4, 6))
    print("  %8s %10s %14s %16s %13s %13s %11s" % ("K", "(p3, p4)", "|p|/log K", "g",
                                                  "log|u|/logK", "|u/u_pred-1|", "resid/K"))
    for K in Ks:
        Ls = -log(mpf(K)) / k
        # the sheet: 2 pi i (l3 p3 + l4 p4) ~ -(l3 L + hD(eta0) + c''), nearest lattice point
        tau = -(l3 * Ls + hD(eta0) + cpp) / I2PI
        A = matrix([[re(l3), re(l4)], [im(l3), im(l4)]])
        sol = lu_solve(A, matrix([re(tau), im(tau)]))
        best = None
        for d3 in range(-2, 3):
            for d4 in range(-2, 3):
                q3, q4 = int(round(float(sol[0]))) + d3, int(round(float(sol[1]))) + d4
                r = fabs(tau - (l3 * q3 + l4 * q4))
                if best is None or r < best[0]:
                    best = (r, q3, q4)
        _, p3, p4 = best
        # leading-order prediction: eta from the second equation, u from the first
        eta, L = eta0, Ls
        for _ in range(60):
            eta = findroot(lambda e: hD(e) + l3 * L + cpp + I2PI * (l3 * p3 + l4 * p4), eta)
            g = gofeta(eta)
            Z = [logw, log(g), I2PI * p3 + L + log(1 + aa * g), I2PI * p4 + 3 * eta]
            u = (-(Phi1(Z) - x1) / (I2PI * K * mu * kappa)) ** (mpf(1) / k)
            L = log(u)
        upred = u
        F = lambda Lv, ev: [Phi1(y_of(Lv, ev, K, p3, p4, k)) - x1, Phi2(y_of(Lv, ev, K, p3, p4, k)) - x2]
        sol = findroot(F, (L, eta), tol=mpf(10) ** (-40), maxsteps=100)
        Lsol, esol = sol[0], sol[1]
        usol = exp(Lsol)
        res = max(fabs(v) for v in F(Lsol, esol)) / K
        print("  %8s %10s %14s %16s %13s %13s %11s" % (
            "1e%d" % round(float(log(K, 10))), "(%d, %d)" % (p3, p4),
            nstr((p3 ** 2 + p4 ** 2) ** 0.5 / log(K), 4), nstr(gofeta(esol), 6),
            nstr(log(fabs(usol)) / log(K), 7), nstr(fabs(usol / upred - 1), 3), nstr(res, 3)))
        assert res < mpf(10) ** (-35)
        assert fabs(usol) < mpf('0.1')


if __name__ == "__main__":
    Ks = [10 ** e for e in (3, 4, 6, 8, 12, 16, 20, 30)]
    eta0 = log(mpf('0.15')) - 0.5j * pi          # g0 = -cc - 0.15 i
    run(1, eta0, Ks)
    run(2, eta0, Ks)
    print("=" * 104)
    print("The sheet (p3, p4) grows like log K (it absorbs the drift l3 log u), while g stays near g0; u -> 0 at the")
    print("log-scale rate log|u| = -(1/k) log K + O(log log K); |u/u_pred - 1| -> 0.")
