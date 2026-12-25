"""Numerical check of Theorem E_2 (PRODUCTS_SURFACE.md section 2a): end charts reached by pushing a
real direction off a smooth real point xi0 of C (the imaginary regime away from real type).

Mechanism.  Let L = L(xi0) (rows grad F_i(xi0)), sigma = cone(v1, v2) a cone of Trop W at a regular
corner, V = [v1 v2], and LV invertible.  For theta = xi0 + eps*eta (eta real), the contact
equation F(V omega + 2 pi i theta) = 0 has the solution
    omega(eta) = -2 pi i M eps*eta + O(eps^2),   M := (LV)^-1 L,
so Re omega = 2 pi eps Im(M) eta + O(eps^2).  Im(M) has rank 2 - dim R, R := (row space of L) cap R^n.
  * R = 0: Re omega fills R^2 to first order, so it enters the open negative orthant.
  * R = R r: Re omega moves on the line R (-r.v2, r.v1), which meets the open negative orthant iff
    (r.v1)(r.v2) < 0 (the sign condition).
When Re omega0 < 0, Theorem E_m (GER) gives exponential points y = V w + log h(e^w) + 2 pi i K theta
with w ~ K omega0, for all large K with K theta integral.

Euler's identity L xi0 = 0 puts the row space inside the complexification of the real space
xi0^perp, so dim R >= 2*2 - (n - 1) = 5 - n: for n = 4 there is always a real line R r, and R = 0
needs n >= 5.

Examples (F_i(y) = y^T A_i y, A_i complex symmetric, F_i(xi0) = 0 at xi0 = (1, ..., 1);
Phi_i = F_i + linear + const; W has the corner t = 0 with s = t^V h(t)):
  (a) n = 5, R = 0: sigma = cone(e1, e2).
  (b) n = 4, R = R r: sigma = cone(e1, +-e2), the sign chosen so that (r.v1)(r.v2) < 0.
  (c) control: n = 4 with the other sign, where (r.v1)(r.v2) > 0: Re omega stays on a line through
      the second and fourth quadrants to first order, and no eta brings it into the negative
      orthant (checked on a circle of directions eta).
"""
import math
from fractions import Fraction
from mpmath import mp, mpf, mpc, matrix, exp, log, pi, findroot, fabs, nstr, re, im, svd_r

mp.dps = 50
I2PI = 2j * pi

RAW = ['0.7+0.3j', '-0.4+0.2j', '0.5-0.6j', '0.1+0.4j', '0.35-0.25j', '0.2-0.5j', '-0.3+0.8j',
       '0.6+0.1j', '-0.2-0.3j', '0.45+0.15j', '0.4+0.2j', '0.3-0.4j', '-0.5+0.5j', '0.7+0.2j',
       '-0.15+0.6j', '-0.1+0.6j', '0.5+0.3j', '0.2-0.7j', '-0.6+0.1j', '0.25+0.35j', '0.55-0.2j',
       '-0.35+0.45j', '0.15+0.25j', '-0.45-0.1j', '0.3+0.6j', '-0.2+0.5j', '0.6+0.1j', '-0.3-0.4j',
       '0.4+0.6j', '0.1-0.35j', '0.3+0.3j', '0.5-0.2j', '-0.7+0.2j', '0.1+0.5j', '0.65+0.05j',
       '0.6-0.1j', '-0.2+0.6j', '0.4+0.3j', '-0.5-0.2j', '-0.25+0.4j', '0.2+0.4j', '-0.6+0.2j',
       '0.3+0.5j', '0.5-0.4j', '0.35+0.2j', '-0.15-0.45j', '0.25+0.1j', '0.45-0.3j', '0.05+0.55j',
       '-0.4+0.25j']


def make_A(n, offset):
    vals = [mpc(complex(RAW[(offset + k) % len(RAW)])) for k in range(n * n)]
    A = matrix(n, n)
    for i in range(n):
        for j in range(n):
            A[i, j] = (vals[i * n + j] + vals[j * n + i]) / 2
    xi = matrix([1] * n)
    val = (xi.T * A * xi)[0]
    for i in range(n):
        A[i, i] -= val / n
    return A


def setup(n, sgn):
    A = [make_A(n, 0), make_A(n, 17)]
    LIN = [[mpc(complex(RAW[(5 + 3 * i + j) % len(RAW)])) * mpf('0.5') for j in range(n)] for i in range(2)]
    CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]
    XV = [mpc('0.4', '-0.2'), mpc('0.1', '0.6')]
    V = matrix(n, 2)
    V[0, 0] = 1
    V[1, 1] = sgn
    units = [(mpc('0.7', '-0.4'), mpc('0.3', '0.9'), mpc('1.3', '0.5')),
             (mpc('-0.5', '0.6'), mpc('0.8', '0.2'), mpc('0.9', '-0.7')),
             (mpc('0.4', '0.3'), mpc('-0.6', '0.5'), mpc('1.1', '0.4'))]
    return A, LIN, CON, XV, V, units


def F(A, y):
    yv = matrix(y)
    return (yv.T * A * yv)[0]


def run(n, sgn, label, control=False):
    print("=" * 100)
    print(label)
    A, LIN, CON, XV, V, units = setup(n, sgn)
    xi = [mpf(1)] * n
    L = matrix(2, n)
    for i in range(2):
        g = 2 * A[i] * matrix(xi)
        for j in range(n):
            L[i, j] = g[j]
    LV = L * V
    M = LV ** -1 * L
    ImM = matrix(2, n)
    for i in range(2):
        for j in range(n):
            ImM[i, j] = im(M[i, j])
    sv = svd_r(ImM, compute_uv=False)
    rank = sum(1 for k in range(len(sv)) if sv[k] > mpf(10) ** -30)
    print("  |F_i(xi0)| =", [nstr(fabs(F(A[i], xi)), 2) for i in range(2)],
          "  singular values of Im[(LV)^-1 L]:", [nstr(sv[k], 4) for k in range(len(sv))],
          "  rank", rank, " => dim R =", 2 - rank)
    if rank == 1:
        # Im M = w (x) rho has rank one; a := (-w2, w1) kills it, r := a^T M is the real vector of
        # the row space, and (r.v1, r.v2) = a because M V = I.
        jj = max(range(2, n), key=lambda j: fabs(ImM[0, j]) + fabs(ImM[1, j]))
        w = [ImM[0, jj], ImM[1, jj]]
        a = [-w[1], w[0]]
        r = [a[0] * M[0, j] + a[1] * M[1, j] for j in range(n)]
        rv = [re(sum(r[j] * V[j, k] for j in range(n))) for k in range(2)]
        print("  real vector of the row space r =", [nstr(re(x), 5) for x in r],
              " (max |Im r| =", nstr(max(fabs(im(x)) for x in r), 2) + ")",
              "  (r.v1)(r.v2) =", nstr(rv[0] * rv[1], 5))
    # directions eta in span(e3, ..., en): the image Im(M) eta
    cols = list(range(2, n))
    if control:
        hits = 0
        for kk in range(360):
            ang = 2 * pi * kk / 360
            eta = [0, 0] + [math.cos(float(ang) + j) for j in range(len(cols))]
            img = [sum(ImM[i, j] * eta[j] for j in range(n)) for i in range(2)]
            if img[0] < -1e-12 and img[1] < -1e-12:
                hits += 1
        print("  directions eta (360 on a circle) with Im(M) eta in the open negative orthant:", hits)
        assert hits == 0
        return
    # least-squares eta with Im(M) eta = target in the negative orthant
    if rank == 2:
        target = [-1, -1]
    else:
        w = [-rv[1], rv[0]]                   # direction of the image line
        s = -1 if w[0] > 0 else 1
        target = [s * w[0], s * w[1]]
        assert target[0] < 0 and target[1] < 0
    B = matrix([[ImM[i, j] for j in cols] for i in range(2)])
    eta_c = B.T * (B * B.T) ** -1 * matrix(target)
    nrm = max(fabs(eta_c[k]) for k in range(len(cols)))
    eta_c = eta_c / nrm                       # |eta| ~ 1, so that eps*eta is a small perturbation
    eta_frac = [Fraction(0), Fraction(0)] + [Fraction(round(float(eta_c[k]) * 16), 16) for k in range(len(cols))]
    eps = Fraction(1, 200)
    theta_frac = [Fraction(1) + eps * x for x in eta_frac]
    theta = [mpf(x.numerator) / x.denominator for x in theta_frac]
    eta = [mpf(x.numerator) / x.denominator for x in eta_frac]
    first = [2 * pi * float(eps) * sum(ImM[i, j] * eta[j] for j in range(n)) for i in range(2)]
    print("  theta = (1, ..., 1) + eps*eta, eps =", eps, ", eta =", [str(x) for x in eta_frac])
    print("  first-order Re omega =", [nstr(x, 6) for x in first])

    def contact_eqs(w1, w2):
        z = [w1 * V[j, 0] + w2 * V[j, 1] + I2PI * theta[j] for j in range(n)]
        return [F(A[0], z), F(A[1], z)]
    start = [-I2PI * float(eps) * sum(M[i, j] * eta[j] for j in range(n)) for i in range(2)]
    om = findroot(contact_eqs, start, tol=mpf(10) ** (-40))
    om = [om[0], om[1]]
    print("  exact contact omega0 =", nstr(om[0], 10), ",", nstr(om[1], 10),
          "   Re omega0 < 0:", re(om[0]) < 0 and re(om[1]) < 0)
    assert re(om[0]) < 0 and re(om[1]) < 0
    den = 1
    for x in theta_frac:
        den = den * x.denominator // math.gcd(den, x.denominator)

    def Phi(y):
        return [F(A[i], y) + sum(LIN[i][j] * y[j] for j in range(n)) + CON[i] - XV[i] for i in range(2)]

    print("  %10s %26s %26s %12s %10s" % ("K", "w1/K", "w2/K", "|w/K-om0|", "resid/K^2"))
    for K in [den * m for m in (10, 100, 1000, 10**4, 10**5)]:
        k = [int(Fraction(K) * t) for t in theta_frac]

        def y_of(w1, w2):
            t1, t2 = exp(w1), exp(w2)
            y = [w1 * V[j, 0] + w2 * V[j, 1] + I2PI * k[j] for j in range(n)]
            for jj in range(2, n):
                u = units[jj - 2]
                y[jj] += log(u[2] + u[0] * t1 + u[1] * t2)
            return y
        sol = findroot(lambda w1, w2: Phi(y_of(w1, w2)), [K * om[0], K * om[1]],
                       tol=mpf(10) ** (-35), maxsteps=100)
        w = [sol[0], sol[1]]
        res = max(fabs(v) for v in Phi(y_of(*w))) / K ** 2
        dev = max(fabs(w[i] / K - om[i]) for i in range(2))
        print("  %10d %26s %26s %12s %10s" % (K, nstr(w[0] / K, 12), nstr(w[1] / K, 12),
                                              nstr(dev, 3), nstr(res, 2)))
        assert res < mpf(10) ** (-25) and re(w[0]) < 0 and re(w[1]) < 0


if __name__ == "__main__":
    run(5, 1, "(a) n = 5, generic complex rows: R = 0, sigma = cone(e1, e2)")
    # for n = 4 find the sign making (r.v1)(r.v2) < 0
    for sgn in (1, -1):
        A, LIN, CON, XV, V, units = setup(4, sgn)
        L = matrix(2, 4)
        for i in range(2):
            g = 2 * A[i] * matrix([1, 1, 1, 1])
            for j in range(4):
                L[i, j] = g[j]
        M = (L * V) ** -1 * L
        ImM = matrix([[im(M[i, j]) for j in range(4)] for i in range(2)])
        jj = max(range(2, 4), key=lambda j: fabs(ImM[0, j]) + fabs(ImM[1, j]))
        w = [ImM[0, jj], ImM[1, jj]]
        if -w[1] * w[0] < 0:                  # (r.v1)(r.v2) = a1 a2 = -w1 w2
            good = sgn
    run(4, good, "(b) n = 4, R = R r: sigma = cone(e1, %se2) satisfies the sign condition" % ("+" if good > 0 else "-"))
    run(4, -good, "(c) control, n = 4: sigma = cone(e1, %se2) violates the sign condition" % ("+" if -good > 0 else "-"),
        control=True)
    print("=" * 100)
    print("(a), (b): Re omega0 < 0 and the E_m points exist for every K (w/K -> omega0 like 1/K).")
    print("(c): to first order no direction eta brings Re omega into the open negative orthant.")
