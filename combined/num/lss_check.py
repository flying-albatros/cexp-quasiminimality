"""Numerical check of Theorem LS_S, the singular log-scale chart (PRODUCTS_CURVE.md, section 4).

Setting.  S = q.y rational linear (here q = e1), Phi_d = S^m T with S^(m-j) | Phi_(d-j) for j < m,
and a root w* of g(w) = sum_i T_i(xi0) w^i whose value e^(w*) is omitted by s^q on W.  Then e^(w*)
is the boundary value of s^q at a puncture P with q.v_P = 0, and the chart is
    y = (w* + sigma, 2 pi i K xi0' + 2 pi i delta' + v_P' L + log h'(u)),
    sigma = Log(s^q(u) / e^(w*)) = kappa u^k + ...,
with sigma solving a Newton polygon in (K, sigma): first in powers of K, then in powers of log K.

Example: the quartic residue of Theorem P++ (n = 3, d = 4):
    Phi = lam y1^2 y2^2 + al y1 y2^2 + al' y1^2 y2 + be y2^2 + be' y1^2 + nu y1 y2
          + ph1 y1 + ph2 y2 + ph3 y3 + c0.
Phi_4 = lam y1^2 y2^2 has no smooth real zero; y1 y2 | Phi_3, so Theorem E+ is blind at both
factors; Theorem E fails at every puncture.  At S = y1, g(w) = xi2^2 (lam w^2 + al w + be), whose
roots are the same for every xi0 (so Theorem K_S2 needs s1 to take e^(w_+-)).
W: s(t) = (e^(w*) (1 + kappa t^k), t (1 + a t), t (b + t)), P = {t = 0}, v_P = (0, 1, 1), u = t.
xi0 = (0, 1, 0), lattice points p = (0, K, m).

With y2 = 2 pi i K + Z2, Phi - x = (2 pi i K)^2 gam(y1) + (2 pi i K) Pi_1 + Pi_2, where
    gam(w) = lam w^2 + al w + be,
    Pi_1 = 2 Z2 gam(y1) + al' y1^2 + nu y1 + ph2,
    Pi_2 = Z2^2 gam(y1) + Z2 (al' y1^2 + nu y1 + ph2) + be' y1^2 + ph1 y1 + ph3 Z3 + c0 - x.
Example A: w* a simple root:      sigma ~ -Pi_10 / (2 pi i K gam'(w*))            (beta* = 1).
Example B: w* a double root:      sigma ~ +-sqrt(-Pi_10 / (2 pi i K lam))          (beta* = 1/2).
Example C: double root, Pi_10 = 0: the edge (2,0),(1,1),(0,2) has the L-dependent constant term
           Pi_20 = ph3 Z3 + const, so sigma ~ +-sqrt(ph3 L / (4 pi^2 lam)) / K: a second, log-scale
           level of the Newton polygon (beta* = 1, gamma* = 1/2).
Here Pi_10 := al' w*^2 + nu w* + ph2.
For each K we solve the exact equation Phi(y(L)) = x in L = log u (Newton, started from the root
of the frozen quadratic in sigma) and compare sigma with the edge prediction.
"""
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, nstr, re, polyroots

mp.dps = 40
I2PI = 2j * pi

lam = mpc('0.7', '0.5')
al = mpc('-0.4', '0.9')
alp = mpc('0.5', '0.2')
bep = mpc('-0.3', '0.4')
nu = mpc('0.2', '-0.7')
ph1 = mpc('0.6', '0.1')
ph3 = mpc('0.8', '-0.3')
c0, x = mpc('0.15', '0.25'), mpc('0.9', '-0.4')
kappa, aa, bb = mpc('0.6', '0.8'), mpc('0.7', '-0.4'), mpc('1.3', '0.5')


def make(be, ph2):
    def Phi(y):
        y1, y2, y3 = y
        return (lam * y1 ** 2 * y2 ** 2 + al * y1 * y2 ** 2 + alp * y1 ** 2 * y2 + be * y2 ** 2
                + bep * y1 ** 2 + nu * y1 * y2 + ph1 * y1 + ph2 * y2 + ph3 * y3 + c0)
    return Phi


def run(label, be, ph2, wstar, k, m, mode):
    Phi = make(be, ph2)
    gam = lambda w: lam * w ** 2 + al * w + be
    dgam = lambda w: 2 * lam * w + al
    Pi10 = alp * wstar ** 2 + nu * wstar + ph2
    print("=" * 100)
    print(label, "  k =", k, " m =", m, "  gam(w*) =", nstr(fabs(gam(wstar)), 3),
          " gam'(w*) =", nstr(dgam(wstar), 6), " Pi_10 =", nstr(Pi10, 6))
    print("  %8s %3s %18s %13s %13s %13s %11s" % ("K", "r", "sigma", "log|u|/logK",
                                                   "|s/s_edge-1|", "|s/s_lead-1|", "resid/K^2"))
    logb = log(bb)
    for K in [10, 100, 1000, 10**4, 10**5, 10**6]:
        def frozen_coeffs(L):
            # Phi(w* + sig, 2 pi i K + L, 2 pi i m + L + log b) - x as a quadratic in sig
            Z2, Z3 = L, I2PI * m + L + logb
            vals = []
            for sv in (mpf(0), mpf(1), mpf(-1)):
                vals.append(Phi([wstar + sv, I2PI * K + Z2, Z3]) - x)
            c0q = vals[0]
            c2q = (vals[1] + vals[2]) / 2 - c0q
            c1q = (vals[1] - vals[2]) / 2
            return c2q, c1q, c0q

        def lead(L, sign):
            Z3 = I2PI * m + L + logb
            if mode == 'A':
                return -Pi10 / (I2PI * K * dgam(wstar))
            if mode == 'B':
                return sign * sqrt(-Pi10 / (I2PI * K * lam))
            Pi20 = ph3 * Z3 + bep * wstar ** 2 + ph1 * wstar + c0 - x
            return sign * sqrt(-Pi20 / ((I2PI * K) ** 2 * lam))

        signs = [1] if mode == 'A' else [1, -1]
        for sign in signs:
            for r in range(k):
                L = log(lead(-log(K), sign) / kappa) / k
                for _ in range(80):
                    sl = lead(L, sign)
                    c2q, c1q, c0q = frozen_coeffs(L)
                    rts = polyroots([c2q, c1q, c0q])
                    se = min(rts, key=lambda z: fabs(z - sl))
                    u = ((exp(se) - 1) / kappa) ** (mpf(1) / k) * exp(I2PI * r / k)
                    L = log(u)

                def f(Lv):
                    u = exp(Lv)
                    y = [wstar + log(1 + kappa * u ** k), I2PI * K + Lv + log(1 + aa * u),
                         I2PI * m + Lv + log(bb + u)]
                    return Phi(y) - x
                Ls = findroot(f, L, tol=mpf(10) ** (-30), maxsteps=100)
                us = exp(Ls)
                sig = log(1 + kappa * us ** k)
                c2q, c1q, c0q = frozen_coeffs(Ls)
                se = min(polyroots([c2q, c1q, c0q]), key=lambda z: fabs(z - lead(Ls, sign)))
                sl = lead(Ls, sign)
                res = fabs(f(Ls)) / K ** 2
                print("  %8d %3d %18s %13s %13s %13s %11s" % (
                    K, r, nstr(sig, 6), nstr(log(fabs(us)) / log(K), 7),
                    nstr(fabs(sig / se - 1), 3), nstr(fabs(sig / sl - 1), 3), nstr(res, 3)))
                assert res < mpf(10) ** (-25)


if __name__ == "__main__":
    beA, ph2A = mpc('0.3', '-0.6'), mpc('-0.35', '0.45')
    wA = polyroots([lam, al, beA])[0]
    run("Example A (simple root)", beA, ph2A, wA, 1, 0, 'A')
    run("Example A' (simple root, contact order k = 2)", beA, ph2A, wA, 2, 0, 'A')
    beB = al ** 2 / (4 * lam)
    wB = -al / (2 * lam)
    run("Example B (double root)", beB, ph2A, wB, 1, 0, 'B')
    ph2C = -(alp * wB ** 2 + nu * wB)
    run("Example C (double root, Pi_10 = 0: log-scale second level)", beB, ph2C, wB, 1, 0, 'C')
    print("=" * 100)
    print("s_edge: root of the frozen quadratic in sigma (all K-levels, u-corrections dropped);")
    print("s_lead: the leading term of the Newton polygon (both levels).  In Example C the")
    print("relative gap to s_lead decays only like (log K)^(-1/2), from the point (1,1) below the")
    print("second-level edge, while |s/s_edge - 1| decays like a power of K.")
