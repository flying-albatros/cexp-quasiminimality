"""Numerical check of Lemmas E2' and TC (PRODUCTS_SURFACE.md section 2b): end charts at real points of
C that are singular in C.

Theorem PS needs a smooth real point of C, and Corollary W' a component of C without real points.
Both fail in the two examples below, where every component of C has real points and every real
point is singular in C.

(a) Lemma E2' (n = 4).  F1 = y1^2 + y2^2, F2 = y3^2 - y4^2.  C is the four planes
    {y1 = +-i y2, y3 = +-y4}; its real points are the lines R(0,0,1,+-1), each on two planes.
    On C' = {y1 + i y2 = 0, y3 - y4 = 0} the rows of L' are (1, i, 0, 0), (0, 0, 1, -1), so
    R' = R r with r = e3 - e4.  The cone sigma = cone(e1 + e3, e2 + e4) has (r.v1)(r.v2) = -1 < 0
    and L'V invertible, so the contact moves into the open negative orthant when the direction is
    pushed off xi0 = (0, 0, 1, 1).
    Control: sigma' = cone(e1 + e3, e2 + e3) has (r.v1)(r.v2) = +1, and there Re w1 = -Re w2
    exactly, for every direction.
(b) Lemma TC (n = 5).  F1 = y1^2 + y2^2 + y3^2, F2 = y4 y5.  The component
    C' = {y1^2 + y2^2 + y3^2 = 0, y4 = 0} has real points only on R e5, where it is singular.  Its
    tangent cone there is C' itself, and Q = C'/C e5 has no real points, with Re Q = {a4 = 0}.
    sigma = cone(e1 + e4, e2 - e4), on which a4 changes sign, gives a contact near e5.

In both, W is a surface with a regular corner along sigma, s = t^V h(t), and Theorem E_m (GER)
produces exponential points y = V w + log h(e^w) + 2 pi i k, k = K theta, with w/K -> omega0.
"""
from fractions import Fraction
from mpmath import mp, mpf, mpc, matrix, exp, log, pi, findroot, fabs, nstr, re, im, sqrt

mp.dps = 50
I2PI = 2j * pi


def lcm_den(fr):
    d = 1
    for x in fr:
        q = x.denominator
        a, b = d, q
        while b:
            a, b = b, a % b
        d = d * q // a
    return d


def run_points(n, V, Phi, logh, theta_frac, om0, label):
    """E_m points for theta (rational), starting from K*omega0."""
    print("  %10s %24s %24s %11s %9s %10s" % ("K", "w1/K", "w2/K", "|w/K-om0|", "K*dev", "resid/K"))
    den = lcm_den(theta_frac)
    for m in (10, 100, 1000, 10**4, 10**5):
        K = den * m
        k = [int(Fraction(K) * t) for t in theta_frac]

        def y_of(w1, w2):
            t = (exp(w1), exp(w2))
            lh = logh(t)
            return [w1 * V[j][0] + w2 * V[j][1] + lh[j] + I2PI * k[j] for j in range(n)]
        sol = findroot(lambda w1, w2: Phi(y_of(w1, w2)), [K * om0[0], K * om0[1]],
                       tol=mpf(10) ** (-35), maxsteps=100)
        w = [sol[0], sol[1]]
        res = max(fabs(v) for v in Phi(y_of(*w))) / K
        dev = max(fabs(w[i] / K - om0[i]) for i in range(2))
        print("  %10d %24s %24s %11s %9s %10s" % (K, nstr(w[0] / K, 12), nstr(w[1] / K, 12),
                                                  nstr(dev, 3), nstr(dev * K, 4), nstr(res, 2)))
        assert res < mpf(10) ** (-25), label
        assert re(w[0]) < 0 and re(w[1]) < 0, label
        assert dev * K < mpf(60), label


def part_a():
    print("=" * 100)
    print("(a) Lemma E2', n = 4: C = {y1 = +-i y2, y3 = +-y4}, xi0 = (0, 0, 1, 1)")
    xi0 = [mpf(0), mpf(0), mpf(1), mpf(1)]
    # C is singular at xi0: grad F1 = (2y1, 2y2, 0, 0) = 0 there
    gF1 = [2 * xi0[0], 2 * xi0[1], 0, 0]
    gF2 = [0, 0, 2 * xi0[2], -2 * xi0[3]]
    print("  grad F1(xi0) =", [nstr(x, 3) for x in gF1], " grad F2(xi0) =", [nstr(x, 3) for x in gF2],
          " -> rank L(xi0) = 1: xi0 is singular in C (no smooth real point anywhere)")
    print("  C' = {y1 + i y2 = 0, y3 - y4 = 0}: rows (1, i, 0, 0), (0, 0, 1, -1), rank 2; R' = R(e3 - e4)")
    l1 = [mpc('0.3', '0'), mpc('-0.2', '0'), mpc('0.5', '0'), mpc('0.1', '0')]   # real X
    l2 = [mpc('-0.4', '0'), mpc('0.25', '0'), mpc('0.15', '0'), mpc('0.35', '0')]
    c = [mpc('0.7', '0'), mpc('-0.3', '0')]

    def Phi(y):
        return [y[0] ** 2 + y[1] ** 2 + sum(l1[j] * y[j] for j in range(4)) + c[0],
                y[2] ** 2 - y[3] ** 2 + sum(l2[j] * y[j] for j in range(4)) + c[1]]
    U = [(mpc('1.3', '0.4'), mpc('0.6', '-0.5'), mpc('-0.4', '0.7')),
         (mpc('0.9', '-0.6'), mpc('-0.5', '0.3'), mpc('0.8', '0.2'))]

    def logh(t):                      # s = (t1, t2, t1 u3(t), t2 u4(t))
        u3 = U[0][0] + U[0][1] * t[0] + U[0][2] * t[1]
        u4 = U[1][0] + U[1][1] * t[0] + U[1][2] * t[1]
        return [0, 0, log(u3), log(u4)]
    V = [[1, 0], [0, 1], [1, 0], [0, 1]]       # v1 = e1 + e3, v2 = e2 + e4
    r = [0, 0, 1, -1]
    rv = [sum(r[j] * V[j][i] for j in range(4)) for i in range(2)]
    Lp = matrix([[1, 1j, 0, 0], [0, 0, 1, -1]])
    LV = Lp * matrix(V)
    print("  sigma = cone(e1 + e3, e2 + e4): (r.v1)(r.v2) =", rv[0] * rv[1], "  det L'V =", nstr(LV[0, 0] * LV[1, 1] - LV[0, 1] * LV[1, 0], 4))
    eps = Fraction(1, 50)
    theta_frac = [eps, Fraction(0), Fraction(1), Fraction(1)]    # pushed off xi0 along e1
    th = [mpf(x.numerator) / x.denominator for x in theta_frac]

    def g(w1, w2):                                               # the equations of C'
        z = [w1 * V[j][0] + w2 * V[j][1] + I2PI * th[j] for j in range(4)]
        return [z[0] + 1j * z[1], z[2] - z[3]]
    om = findroot(g, [mpc(-0.1, 0), mpc(-0.1, 0)], tol=mpf(10) ** (-45))
    om = [om[0], om[1]]
    z = [om[0] * V[j][0] + om[1] * V[j][1] + I2PI * th[j] for j in range(4)]
    print("  theta = xi0 + eps e1, eps =", eps, ": contact omega0 =", nstr(om[0], 10), ",", nstr(om[1], 10))
    print("    predicted Re omega = pi (th2 + th3 - th4 - th1) =", nstr(pi * (th[1] + th[2] - th[3] - th[0]), 10))
    print("    contact off the other planes: |z1 - i z2| =", nstr(fabs(z[0] - 1j * z[1]), 4),
          " |z3 + z4| =", nstr(fabs(z[2] + z[3]), 4))
    assert re(om[0]) < 0 and re(om[1]) < 0
    assert fabs(re(om[0]) - pi * (th[1] + th[2] - th[3] - th[0])) < mpf(10) ** (-40)
    run_points(4, V, Phi, logh, theta_frac, om, "(a)")
    # control cone: v1 = e1 + e3, v2 = e2 + e3, (r.v1)(r.v2) = +1
    Vc = [[1, 0], [0, 1], [1, 1], [0, 0]]
    worst = mpf(0)
    for trial in range(200):
        thc = [mpf((7 * trial) % 13 - 6) / 7, mpf((5 * trial) % 11 - 5) / 9,
               mpf((3 * trial) % 7 - 3) / 5, mpf((11 * trial) % 17 - 8) / 6]

        def gc(w1, w2):
            z = [w1 * Vc[j][0] + w2 * Vc[j][1] + I2PI * thc[j] for j in range(4)]
            return [z[0] + 1j * z[1], z[2] - z[3]]
        oc = findroot(gc, [mpc(0.1, 0.1), mpc(0.1, -0.1)], tol=mpf(10) ** (-40))
        worst = max(worst, fabs(re(oc[0]) + re(oc[1])))
    print("  control cone(e1 + e3, e2 + e3), (r.v1)(r.v2) = +1: max |Re w1 + Re w2| over 200 directions =",
          nstr(worst, 3), " -> never in the open negative orthant")
    assert worst < mpf(10) ** (-35)


def part_b():
    print("=" * 100)
    print("(b) Lemma TC, n = 5: C' = {y1^2 + y2^2 + y3^2 = 0, y4 = 0}, real points only on R e5")
    # singular along R e5: grad(y1^2+y2^2+y3^2) = 2(y1, y2, y3, 0, 0) vanishes there
    print("  grad(y1^2 + y2^2 + y3^2) at e5 = 0, so C' is singular at e5;"
          " Q = C'/C e5 = {y1^2 + y2^2 + y3^2 = 0, y4 = 0} in C^4 has no real points")
    l1 = [mpc('0.2', '0'), mpc('-0.3', '0'), mpc('0.4', '0'), mpc('0.15', '0'), mpc('-0.25', '0')]
    l2 = [mpc('0.35', '0'), mpc('0.1', '0'), mpc('-0.2', '0'), mpc('0.3', '0'), mpc('0.05', '0')]
    c = [mpc('0.6', '0'), mpc('-0.45', '0')]

    def Phi(y):
        return [y[0] ** 2 + y[1] ** 2 + y[2] ** 2 + sum(l1[j] * y[j] for j in range(5)) + c[0],
                y[3] * y[4] + sum(l2[j] * y[j] for j in range(5)) + c[1]]
    H = [(mpc('1.1', '0.3'), mpc('0.4', '-0.6'), mpc('-0.3', '0.5')),
         (mpc('0.8', '-0.4'), mpc('-0.6', '0.2'), mpc('0.5', '0.4')),
         (mpc('1.2', '0.5'), mpc('0.3', '0.3'), mpc('-0.5', '-0.2')),
         (mpc('0.7', '0.6'), mpc('0.2', '-0.4'), mpc('0.6', '0.1')),
         (mpc('0.9', '-0.2'), mpc('-0.4', '-0.5'), mpc('0.3', '0.6'))]

    def logh(t):                      # s = t^V h(t), h_j = H0 + H1 t1 + H2 t2
        return [log(H[j][0] + H[j][1] * t[0] + H[j][2] * t[1]) for j in range(5)]
    V = [[1, 0], [0, 1], [0, 0], [1, -1], [0, 0]]       # v1 = e1 + e4, v2 = e2 - e4
    eps = Fraction(1, 10)
    theta_frac = [eps / 4, Fraction(0), eps / 2, Fraction(0), Fraction(1)]   # near e5
    th = [mpf(x.numerator) / x.denominator for x in theta_frac]
    # contact on C': z4 = w1 - w2 + 2 pi i th4 = 0 and Q3(z1, z2, z3) = 0; take Re w1 < 0
    a, b, cc = I2PI * th[0], I2PI * (th[1] + th[3]), (I2PI * th[2]) ** 2
    disc = -(a - b) ** 2 - 2 * cc
    w1 = (-(a + b) - sqrt(disc)) / 2
    w2 = w1 + I2PI * th[3]
    om = [w1, w2]
    z = [om[0] * V[j][0] + om[1] * V[j][1] + I2PI * th[j] for j in range(5)]
    print("  theta =", [str(x) for x in theta_frac], ": contact omega0 =", nstr(om[0], 10), ",", nstr(om[1], 10))
    print("    on C': |Q3(z)| =", nstr(fabs(z[0] ** 2 + z[1] ** 2 + z[2] ** 2), 3), " |z4| =", nstr(fabs(z[3]), 3),
          ";  off C'' = {Q3 = 0, y5 = 0}: |z5| =", nstr(fabs(z[4]), 4),
          ";  discriminant (real, > 0) =", nstr(disc, 6))
    assert re(om[0]) < 0 and re(om[1]) < 0
    run_points(5, V, Phi, logh, theta_frac, om, "(b)")


if __name__ == "__main__":
    part_a()
    part_b()
    print("=" * 100)
    print("(a): xi0 is singular in C, yet the component's own equations give a contact in the open")
    print("     negative orthant, and E_m points with w/K -> omega0; the control cone never does.")
    print("(b): C' is singular at its real points; its tangent cone modulo C e5 has no real points and")
    print("     gives the contact; E_m points with w/K -> omega0 like 1/K.")
