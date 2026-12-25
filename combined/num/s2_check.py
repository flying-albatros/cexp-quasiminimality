"""Numerical check of Theorem BC_2 (PRODUCTS_SURFACE.md section 4b): the s = 2 boundary charts.

Setting (n = 4, d = 2, q1 = e1, q2 = e2, Pi = {y1 = y2 = 0}):
    Phi_i = (y1 + c01) A_i(y) + (y2 + c02) B_i(y) + al_i y1 + be_i y2 + k_i,   i = 1, 2,
    X = {Phi_1 = x1, Phi_2 = x2},  A_i, B_i generic linear forms.
The top forms F_i = y1 A_i + y2 B_i vanish on the rational plane Pi, so at xi0 in Pi with
M(xi0) := [[A_1, B_1], [A_2, B_2]](xi0) invertible, the row space of L(xi0) is span(e1, e2):
a rational row space, s = 2.  The coincidence value is w* = (e^-c01, e^-c02), the same for every
xi0 in Pi (rigid).  With y = 2 pi i K xi0 + Z the equations are EXACTLY
    2 pi i K M(xi0) f + f1 A(Z) + f2 B(Z) + n = 0,   f := (Z1 + c01, Z2 + c02),
    n_i := k_i - x_i - al_i c01 - be_i c02,
so on the coincidence branch f ~ -M^-1 n / (2 pi i K), with no logarithm at leading order.

W (surfaces in (C^*)^4, parametrised by (t1, t2)); in all three, s1, s2 omit w* jointly on W:
  P (point coincidence, generic boundary point):
     s = (w1 (1 + a t1 + b t2), w2 (1 + c t1 + d t2), t1 (1 + e t2), g0 + t2).
     D = {t1 = 0} (v = e3), chi = (s1, s2) = w* only at the point P = (0, 0) of D.
  C (point coincidence at a corner):
     s = (w1 (1 + a t1 + b t2), w2 (1 + c t1 + d t2), t1 (1 + e t2), t2 (g0 + t1)).
     D = {t1 = 0} (v = e3) and D' = {t2 = 0} (v = e4) meet at P = (0, 0).
  D (curve coincidence):
     s = (w1 (1 + t1 (a + b t2)), w2 (1 + t1 (c + d t2)), t1 (1 + e t2), g0 + t2).
     chi = w* on all of D = {t1 = 0}; the points go to the point (0, g1) of D where
     (a + b g)/(c + d g) = nu1/nu2, nu := -M^-1 n.
Exponential points: y = 2 pi i p + log s(t1, t2) with p = (0, 0, p3, p4), (p3, p4) = K (1, 2) + delta;
two equations in the two unknowns (log t1, t2) [P, D] or (log t1, log t2) [C].
Prediction: (t1, t2) from the linear system for f, i.e. K t ~ const.  We check K t -> const,
|t/t_pred - 1| = O(log K / K), and residuals.
"""
from mpmath import mp, mpf, mpc, log, exp, pi, findroot, fabs, nstr, matrix, lu_solve

mp.dps = 90
I2PI = 2j * pi

A = [[mpc('0.7', '0.2'), mpc('-0.3', '0.5'), mpc('0.4', '-0.1'), mpc('0.9', '0.3')],
     [mpc('-0.2', '0.6'), mpc('0.5', '0.1'), mpc('-0.6', '0.4'), mpc('0.3', '-0.7')]]
B = [[mpc('0.35', '-0.45'), mpc('0.8', '0.25'), mpc('0.15', '0.6'), mpc('-0.4', '0.2')],
     [mpc('0.6', '0.3'), mpc('-0.25', '0.55'), mpc('0.7', '-0.35'), mpc('0.2', '0.45')]]
AL = [mpc('0.3', '-0.2'), mpc('-0.5', '0.4')]
BE = [mpc('0.45', '0.15'), mpc('0.2', '-0.6')]
KK = [mpc('0.25', '0.35'), mpc('-0.4', '0.1')]
XV = [mpc('0.6', '-0.3'), mpc('0.15', '0.5')]
C0 = [mpc('0.4', '0.3'), mpc('-0.2', '0.5')]
W1, W2 = exp(-C0[0]), exp(-C0[1])
a, b, c, d = mpc('0.7', '-0.4'), mpc('0.3', '0.9'), mpc('-0.5', '0.6'), mpc('0.8', '0.2')
e, g0 = mpc('0.45', '-0.35'), mpc('1.3', '0.5')
XI0 = [0, 0, 1, 2]


def lin(cf, y):
    return sum(ci * yi for ci, yi in zip(cf, y))


def Phi(y):
    return [(y[0] + C0[0]) * lin(A[i], y) + (y[1] + C0[1]) * lin(B[i], y)
            + AL[i] * y[0] + BE[i] * y[1] + KK[i] - XV[i] for i in range(2)]


M = matrix([[lin(A[0], XI0), lin(B[0], XI0)], [lin(A[1], XI0), lin(B[1], XI0)]])
n_vec = matrix([KK[i] - XV[i] - AL[i] * C0[0] - BE[i] * C0[1] for i in range(2)])
nu = -lu_solve(M, n_vec)                      # f ~ nu / (2 pi i K)


def s_of(kind, t1, t2):
    if kind == "P":
        return [W1 * (1 + a * t1 + b * t2), W2 * (1 + c * t1 + d * t2), t1 * (1 + e * t2), g0 + t2]
    if kind == "C":
        return [W1 * (1 + a * t1 + b * t2), W2 * (1 + c * t1 + d * t2), t1 * (1 + e * t2), t2 * (g0 + t1)]
    return [W1 * (1 + t1 * (a + b * t2)), W2 * (1 + t1 * (c + d * t2)), t1 * (1 + e * t2), g0 + t2]


def y_of(kind, p, L1, X2):
    """L1 = log t1; X2 = t2 (P, D) or log t2 (C).  Branches: log s1, log s2 near -c0."""
    t1 = exp(L1)
    t2 = exp(X2) if kind == "C" else X2
    s = s_of(kind, t1, t2)
    if kind == "P":
        logs = [-C0[0] + log(1 + a * t1 + b * t2), -C0[1] + log(1 + c * t1 + d * t2),
                L1 + log(1 + e * t2), log(s[3])]
    elif kind == "C":
        logs = [-C0[0] + log(1 + a * t1 + b * t2), -C0[1] + log(1 + c * t1 + d * t2),
                L1 + log(1 + e * t2), X2 + log(g0 + t1)]
    else:
        logs = [-C0[0] + log(1 + t1 * (a + b * t2)), -C0[1] + log(1 + t1 * (c + d * t2)),
                L1 + log(1 + e * t2), log(s[3])]
    return [I2PI * pj + lj for pj, lj in zip(p, logs)], t1, t2


def predict(kind, K):
    f = [nu[0] / (I2PI * K), nu[1] / (I2PI * K)]
    if kind in ("P", "C"):
        det = a * d - b * c
        t1 = (d * f[0] - b * f[1]) / det
        t2 = (-c * f[0] + a * f[1]) / det
        return t1, t2
    # curve coincidence: t1 (a + b g, c + d g) = f  =>  (a + b g) f2 = (c + d g) f1
    g = (c * f[0] - a * f[1]) / (b * f[1] - d * f[0])
    return f[0] / (a + b * g), g


def run(kind, label):
    print("=" * 100)
    print(label)
    print("  nu = -M^-1 n =", nstr(nu[0], 8), ",", nstr(nu[1], 8))
    if kind == "D":
        g1 = (c * nu[0] - a * nu[1]) / (b * nu[1] - d * nu[0])
        print("  limit point on D: t2 -> g1 =", nstr(g1, 10), "  (s at the limit:",
              nstr(fabs(g0 + g1), 4), "= |s4| != 0, so it is a generic point of D)")
    print("  %8s %6s %24s %24s %13s %13s %10s" % ("K", "delta", "K t1", "K t2 (or t2)",
                                                  "|t1/pred-1|", "|t2/pred-1|", "resid"))
    for K in [10, 100, 10**3, 10**4, 10**6, 10**9, 10**12, 10**20]:
        for dl in [(0, 0), (3, -2)]:
            p = [0, 0, K + dl[0], 2 * K + dl[1]]
            t1p, t2p = predict(kind, K)
            x0 = [log(t1p), log(t2p) if kind == "C" else t2p]
            F = lambda L1, X2: Phi(y_of(kind, p, L1, X2)[0])
            sol = findroot(F, x0, tol=mpf(10) ** (-50), maxsteps=100)
            y, t1, t2 = y_of(kind, p, sol[0], sol[1])
            res = max(fabs(v) for v in Phi(y)) / K
            sv = s_of(kind, t1, t2)
            ok = max(fabs(exp(y[j]) - sv[j]) / fabs(sv[j]) for j in range(4))
            assert ok < mpf(10) ** (-60), ok
            K2 = K * t2 if kind != "D" else t2
            print("  %8.0e %6s %24s %24s %13s %13s %10s" % (
                K, str(dl), nstr(K * t1, 10), nstr(K2, 10), nstr(fabs(t1 / t1p - 1), 3),
                nstr(fabs(t2 / t2p - 1), 3), nstr(res, 2)))
            assert res < mpf(10) ** (-40)


if __name__ == "__main__":
    print("M(xi0) =", [[nstr(M[i, j], 6) for j in range(2)] for i in range(2)])
    run("P", "P: point coincidence at a generic point of the boundary curve D = {t1 = 0}")
    run("C", "C: point coincidence at the corner D cap D' (t1, t2 -> 0 at the same rate 1/K)")
    run("D", "D: curve coincidence (chi = w* on D); the points go to a generic point of D")
    print("=" * 100)
    print("In all three: K t -> constant (no log K at leading order), with relative error O(log K / K)")
    print("from the cross terms f A(Z) with |Z| ~ log K; the sheet offset delta is arbitrary")
    print("(no Kronecker condition).  resid = max |Phi_i(y) - x_i| / K.")
