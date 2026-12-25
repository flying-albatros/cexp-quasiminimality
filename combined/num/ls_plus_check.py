"""Numerical check of Theorem LS+ (CHART_COMPLETENESS.md, section 2.8).

Theorem LS+ (log-scale chart, any contact order).  Let xi0 be a smooth real zero of Phi_d with
grad Phi_d(xi0) = mu q (q primitive integral), c = Phi_{d-1}(xi0), and P a puncture with
q.v_P = 0 at which s^q = w*(1 + kappa u^k + ...), w* = exp(-c/mu), with any k >= 1.  Write
    Phi(2 pi i K xi0 + Z) - x = sum_j (2 pi i K)^(d-j) P_j(Z)
and H = {q.Z = -c/mu}.  Let j1 be the least j with P_j not identically zero on H.  Then there are
exponential points near P, on the lattice sheets p = K xi0 + delta (q.p = -j0), with
    u^k ~ -nu(L) / ((2 pi i K)^(j1-1) mu kappa),   nu(L) = P_j1(Z0(delta) + v_P L),
so log|u| = -((j1 - 1)/k) log K + O(log log K).

The point of the check is the case j1 = 3 with k = 3.  There the old estimate of the cross
terms, (2 pi i K) |grad P_2| |u| ~ K |u| log K, grows like K^(1/3) (log K)^2 relative to nu.  The
theorem says those cross terms cancel: P_2 = (q.Z + c/mu) A(Z), so grad P_2 is parallel to q on
H, and q.eps(u) = O(u^k).

Setting: n = 3, q = e1, xi0 = e2, v_P = (0, 1, 1).
  Phi_3 = mu y1 y2^2 + y2 (q11 y1^2 + q13 y1 y3) + C3(y1, y3)       (no y2^2 y3, no y3^2 y2)
  Phi_2, Phi_1 generic except phi23 = q13 phi22/mu, psi2 = phi12 phi22/mu - q11 phi22^2/mu^2,
which makes P_2 vanish on H (so nu^(2) = 0 for every admissible delta, and Theorem LS is blind).
  W: s(t) = (w (1 + kappa t^k), t (1 + a t), t (b + t)), w = exp(-c/mu), P = {t = 0}, u = t.
Example A: k = 2.  Example B: k = 3.  Example C (control): psi2 shifted by 0.3, so P_2 is a
nonzero constant on H, j1 = 2, and the scale switches to log|u| = -(1/k) log K.
"""
import sympy as sp
from mpmath import mp, mpc, mpf, log, exp, pi, findroot, fabs, nstr

mp.dps = 50
I2PI = 2j * pi

# ---------------------------------------------------------------- coefficients (Gaussian rationals)
R = sp.Rational
mu = R(9, 10) + R(3, 10) * sp.I
q11, q13 = R(2, 5) - R(1, 5) * sp.I, -R(3, 10) + R(1, 2) * sp.I
g1, g2, g3, g4 = (R(1, 5) + R(1, 10) * sp.I, -R(1, 2) + R(3, 10) * sp.I,
                  R(3, 5) - R(2, 5) * sp.I, R(7, 20) + R(1, 4) * sp.I)
f11, f12, f13, f22, f33 = (R(3, 10) + R(1, 5) * sp.I, -R(2, 5) + R(1, 10) * sp.I,
                           R(1, 5) - R(3, 5) * sp.I, R(1, 2) + R(7, 10) * sp.I,
                           -R(1, 4) + R(3, 20) * sp.I)
f23 = sp.simplify(q13 * f22 / mu)
p1, p3 = R(7, 10) - R(3, 10) * sp.I, -R(1, 5) + R(2, 5) * sp.I
p2_degenerate = sp.simplify(f12 * f22 / mu - q11 * f22 ** 2 / mu ** 2)
c0, xval = R(1, 10) - R(1, 5) * sp.I, R(4, 5) + R(3, 5) * sp.I

y1, y2, y3, K = sp.symbols('y1 y2 y3 K')
Z1, Z2, Z3 = sp.symbols('Z1 Z2 Z3')


def make_phi(p2):
    phi3 = mu * y1 * y2 ** 2 + y2 * (q11 * y1 ** 2 + q13 * y1 * y3) + \
        g1 * y1 ** 3 + g2 * y1 ** 2 * y3 + g3 * y1 * y3 ** 2 + g4 * y3 ** 3
    phi2 = f11 * y1 ** 2 + f12 * y1 * y2 + f13 * y1 * y3 + f22 * y2 ** 2 + f23 * y2 * y3 + f33 * y3 ** 2
    phi1 = p1 * y1 + p2 * y2 + p3 * y3
    return sp.expand(phi3 + phi2 + phi1 + c0), sp.expand(phi3)


def levels(phi):
    """P_j(Z) with Phi(2 pi i K xi0 + Z) - x = sum_j (2 pi i K)^(3-j) P_j(Z), xi0 = e2."""
    T = sp.symbols('T')                           # T = 2 pi i K
    expr = sp.expand(phi.subs({y1: Z1, y2: T + Z2, y3: Z3}, simultaneous=True) - xval)
    poly = sp.Poly(expr, T)
    return {j: sp.expand(poly.coeff_monomial(T ** (3 - j))) for j in range(4)}


def symbolic_report(phi, phi3, label):
    print("-" * 100)
    print(label)
    grad = [sp.diff(phi3, v).subs({y1: 0, y2: 1, y3: 0}) for v in (y1, y2, y3)]
    print("  Phi_3(e2) =", phi3.subs({y1: 0, y2: 1, y3: 0}), "  grad Phi_3(e2) =", grad,
          " (= mu e1, so xi0 = e2 is a smooth real zero with rational normal q = e1)")
    P = levels(phi)
    c = sp.expand(P[1].subs({Z1: 0, Z2: 0, Z3: 0}))          # P_1 = mu Z1 + c
    onH = {Z1: -c / mu}
    out = {}
    for j in range(4):
        r = sp.simplify(sp.expand(P[j].subs(onH)))
        out[j] = r
        print("  P_%d restricted to H: %s" % (j, sp.nsimplify(r) if r == 0 else
                                               ("Z2-free: %s" % (sp.diff(r, Z2) == 0))))
    return P, c, out


# ---------------------------------------------------------------- numerics
def run(label, phi, P, c, k, kappa, a, b, ms, Ks):
    j1 = min(j for j in range(1, 4) if sp.simplify(sp.expand(P[j].subs({Z1: -c / mu}))) != 0)
    print("=" * 100)
    print(label, "   k =", k, "  j1 =", j1, "  predicted log|u|/log K -> -(j1-1)/k =",
          nstr(-mpf(j1 - 1) / k, 6))
    fPhi = sp.lambdify((y1, y2, y3), phi - xval, 'mpmath')
    fP = sp.lambdify((Z1, Z2, Z3), P[j1], 'mpmath')
    gP2 = [sp.lambdify((Z1, Z2, Z3), sp.diff(P[2], v), 'mpmath') for v in (Z1, Z2, Z3)]
    muN, cN = mpc(complex(mu)), mpc(complex(c))
    logw = -cN / muN                                  # branch with j0 = 0
    kap, aa, bb = mp.mpmathify(kappa), mp.mpmathify(a), mp.mpmathify(b)
    logb = log(bb)

    def logh(u):
        return [logw + log(1 + kap * u ** k), log(1 + aa * u), log(bb + u)]

    print("  %4s %8s %3s %18s %14s %12s %12s %14s" % ("m", "K", "r", "L", "log|u|/logK",
                                                     "|u/u_pred-1|", "resid/K^2", "crude/|nu|"))
    for m in ms:
        for Kv in Ks:
            p = [0, Kv, m]
            Z0 = [logw, mpf(0), I2PI * m + logb]
            nu = lambda L: fP(Z0[0], Z0[1] + L, Z0[2] + L)
            lead = (I2PI * Kv) ** (j1 - 1) * muN * kap
            for r in range(k):
                L = -mpf(j1 - 1) / k * log(Kv)
                for _ in range(60):                    # fixed point for the prediction
                    L = (log(-nu(L) / lead) + I2PI * r) / k
                upred = exp(L)

                def g(Lv):
                    u = exp(Lv)
                    lh = logh(u)
                    y = [I2PI * p[0] + lh[0], I2PI * p[1] + Lv + lh[1], I2PI * p[2] + Lv + lh[2]]
                    return fPhi(*y)
                Ls = findroot(g, L, tol=mpf(10) ** (-40), maxsteps=100)
                u = exp(Ls)
                res = fabs(g(Ls)) / Kv ** 2
                # the old, crude bound on the cross terms: (2 pi K) |grad P_2(Z_b)| |eps(u)|
                Zb = [Z0[0], Z0[1] + Ls, Z0[2] + Ls]
                eps = [x - y for x, y in zip(logh(u), logh(mpf(0)))]
                gn = sum(fabs(gg(*Zb)) ** 2 for gg in gP2) ** 0.5
                en = sum(fabs(e) ** 2 for e in eps) ** 0.5
                # level 2 sits at (2 pi K)^(d-2), the balance at (2 pi K)^(d-j1)
                crude = (2 * pi * Kv) ** (j1 - 2) * gn * en / fabs(nu(Ls))
                print("  %4d %8d %3d %18s %14s %12s %12s %14s" % (
                    m, Kv, r, nstr(Ls, 10), nstr(log(fabs(u)) / log(Kv), 8),
                    nstr(fabs(u / upred - 1), 3), nstr(res, 3), nstr(crude, 4)))
                assert res < mpf(10) ** (-30)
                assert fabs(u) < mpf('0.05') or Kv < 1000


if __name__ == "__main__":
    phiD, phi3 = make_phi(p2_degenerate)
    P, c, onH = symbolic_report(phiD, phi3, "Degenerate example (P_2 vanishes on H):")
    assert onH[0] == 0 and onH[1] == 0 and onH[2] == 0 and onH[3] != 0
    phiC, _ = make_phi(p2_degenerate + R(3, 10))
    PC, cC, onHC = symbolic_report(phiC, phi3, "Control (psi2 shifted by 3/10):")
    assert onHC[2] != 0
    Ks = [10, 100, 1000, 10**4, 10**5, 10**6]
    run("Example A (P_2 = 0 on H)", phiD, P, c, 2, '0.6+0.8j', '0.7-0.4j', '1.3+0.5j', [0, 1], Ks)
    run("Example B (P_2 = 0 on H)", phiD, P, c, 3, '0.6+0.8j', '0.7-0.4j', '1.3+0.5j', [0], Ks)
    run("Example C (control, P_2 = const != 0 on H)", phiC, PC, cC, 3, '0.6+0.8j', '0.7-0.4j',
        '1.3+0.5j', [0], Ks)
    print("=" * 100)
    print("resid = |Phi(y) - x| / K^2.  crude/|nu| = (2 pi K)^(j1-2) |grad P_2| |eps(u)| / |nu|, the old")
    print("bound on the level-2 cross terms relative to the balancing term.  In Example B (k = 3) it grows")
    print("like K^(1/3), so without the cancellation P_2 = (q.Z + c/mu) A(Z) the balance would fail;")
    print("in the control (j1 = 2) it tends to 0, as in Theorem LS.")
