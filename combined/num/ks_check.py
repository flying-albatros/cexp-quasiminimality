"""Numerical check of Theorem K_S, the singular Kronecker chart (PRODUCTS_CURVE.md, section 3).

Setting.  Phi_d = S^m T with S real irreducible, and S^(m-j) | Phi_(d-j) for 1 <= j < m (the case
where Theorem E+ is blind).  Then, at a smooth real zero xi0 of S with T(xi0) != 0,
    Phi(2 pi i K xi0 + Z) - x = (2 pi i K)^(d-m) [ g(l'.Z) + O(1/K) ],   l' = grad S(xi0),
    g(w) = sum_i T_i(xi0) w^i,   where Phi_(d-m+i) = S^i T_i.
So exponential points y = 2 pi i p + log s(t) with p near K xi0 come from solutions of the LINEAR
Kronecker problem  l'.log s(t) + 2 pi i l'.p = w*,  w* a root of g.  If l' is not a real multiple
of a rational vector, l'.Z^n is dense in R, and the problem is solvable for every free curve.

Example (n = 3, d = 4, m = 2): S = y1^2 + y2^2 - y3^2 (the light cone, irreducible),
    Phi = lam S^2 + S (mm.y) + Phi_2 + Phi_1 + c0,
so Phi_4 = lam S^2 has no smooth real zero, and S | Phi_3: Theorems K, E+ do not apply at S.
xi0 = (1, sqrt 2, sqrt 3) lies on the cone and l' = 2 (1, sqrt 2, -sqrt 3) is irrational.
W is the line s(t) = alpha + beta t.

For each K:
  * t0 is fixed once with Re h(t0) = Re w*, h(t) = l'.Log s(t); g* = Im(w* - h(t0)) / (2 pi).
  * p = round(K xi0) + m, with m in a box chosen to make |l'.p - g*| small (Kronecker).
  * t_pred solves the limit equation h(t) + 2 pi i l'.p = w* exactly.
  * t_K solves the exact equation Phi(2 pi i p + Log s(t)) = x by Newton from t_pred.
We report |l'.p - g*|, |t_K - t_pred| (expected O(1/K)), the residual and l'.Z - w*.
"""
import itertools
from mpmath import mp, mpf, mpc, sqrt, log, pi, findroot, fabs, nstr, re, im

mp.dps = 40
I2PI = 2j * pi

lam = mpc('0.8', '0.35')
mm = [mpc('0.3', '-0.4'), mpc('-0.5', '0.2'), mpc('0.25', '0.6')]
Q = [[mpc('0.4', '0.1'), mpc('-0.2', '0.3'), mpc('0.15', '-0.25')],
     [mpc('-0.2', '0.3'), mpc('0.35', '-0.45'), mpc('0.1', '0.2')],
     [mpc('0.15', '-0.25'), mpc('0.1', '0.2'), mpc('-0.3', '0.15')]]
b1 = [mpc('0.6', '-0.2'), mpc('-0.1', '0.5'), mpc('0.3', '0.3')]
c0, x = mpc('0.2', '-0.1'), mpc('1.1', '0.4')
alpha = [mpc('0.9', '0.4'), mpc('-0.6', '1.1'), mpc('1.3', '-0.5')]
beta = [mpc('0.7', '-0.3'), mpc('0.5', '0.6'), mpc('-0.8', '0.45')]


def dot(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


def S(y):
    return y[0] ** 2 + y[1] ** 2 - y[2] ** 2


def quad(y):
    return sum(Q[i][j] * y[i] * y[j] for i in range(3) for j in range(3))


def Phi(y):
    return lam * S(y) ** 2 + S(y) * dot(mm, y) + quad(y) + dot(b1, y) + c0


def s_of(t):
    return [alpha[j] + beta[j] * t for j in range(3)]


def Log_s(t):
    return [log(sj) for sj in s_of(t)]


xi0 = [mpf(1), sqrt(2), sqrt(3)]
lp = [2 * xi0[0], 2 * xi0[1], -2 * xi0[2]]            # l' = grad S(xi0), real and irrational
assert fabs(S(xi0)) < mpf(10) ** (-30)

# g(w) = lam w^2 + M(xi0) w + Phi_2(xi0)  (T = lam, T_1 = M = mm.y, T_0 = Phi_2)
A2, A1, A0 = lam, dot(mm, xi0), quad(xi0)
disc = sqrt(A1 ** 2 - 4 * A2 * A0)
roots = [(-A1 + disc) / (2 * A2), (-A1 - disc) / (2 * A2)]


def h(t):
    return dot(lp, Log_s(t))


def run(wstar, label):
    print("=" * 96)
    print(label, "  w* =", nstr(wstar, 10))
    # t0 on the horizontal line Im t = 0.3 with Re h(t0) = Re w*
    t0 = findroot(lambda r: re(h(mpc(r, '0.3'))) - re(wstar), mpf('0.2'))
    t0 = mpc(t0, '0.3')
    gstar = im(wstar - h(t0)) / (2 * pi)
    print("  t0 =", nstr(t0, 12), "  h(t0) =", nstr(h(t0), 12), "  g* =", nstr(gstar, 12))
    print("  %8s %12s %8s %14s %14s %12s %14s" % ("K", "|l'.p-g*|", "|delta|", "|tK-tpred|",
                                                  "K|tK-tpred|", "resid/K^2", "|l'.Z - w*|"))
    for K in [10, 100, 1000, 10**4, 10**5, 10**6]:
        p0 = [int(round(K * float(c))) for c in xi0]
        best = None
        for mvec in itertools.product(range(-4, 5), repeat=3):
            pv = [p0[i] + mvec[i] for i in range(3)]
            e = fabs(dot(lp, pv) - gstar)
            if best is None or e < best[0]:
                best = (e, pv)
        err, p = best
        tpred = findroot(lambda t: h(t) + I2PI * dot(lp, p) - wstar, t0)
        f = lambda t: Phi([I2PI * p[i] + Log_s(t)[i] for i in range(3)]) - x
        try:
            tK = findroot(f, tpred, tol=mpf(10) ** (-32), maxsteps=100)
        except ValueError:
            print("  %8d %12s   Newton from t_pred did not converge (K below the asymptotic range)"
                  % (K, nstr(err, 3)))
            continue
        Z = [I2PI * (p[i] - K * xi0[i]) + Log_s(tK)[i] for i in range(3)]
        dl = sqrt(sum((p[i] - K * xi0[i]) ** 2 for i in range(3)))
        print("  %8d %12s %8s %14s %14s %12s %14s" % (
            K, nstr(err, 3), nstr(dl, 3), nstr(fabs(tK - tpred), 4), nstr(K * fabs(tK - tpred), 5),
            nstr(fabs(f(tK)) / K ** 2, 3), nstr(fabs(dot(lp, Z) - wstar), 4)))
        assert fabs(f(tK)) / K ** 2 < mpf(10) ** (-25)


if __name__ == "__main__":
    print("S(xi0) =", nstr(S(xi0), 5), "  l' =", [nstr(c, 8) for c in lp])
    print("g(w) = lam w^2 + M(xi0) w + Phi_2(xi0), roots:", [nstr(r, 10) for r in roots])
    for r, lab in zip(roots, ["root w_+", "root w_-"]):
        run(r, lab)
    print("=" * 96)
    print("K|tK - tpred| bounded means t_K = t_pred + O(1/K): the chart is the linear Kronecker")
    print("problem in l' = grad S(xi0), as Theorem K_S says.  l'.Z - w* -> 0 likewise.")
