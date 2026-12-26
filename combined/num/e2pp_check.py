"""Numerical check of Theorem E++_2 (combined/PRODUCTS_SURFACE.md, section 2e): a non-curvilinear
non-reduced real component, where both top forms vanish to order m along C'.

The example (n = 4, m = 2).
* C' = {y1 = y2 = 0} (a real plane), S = (y1, y2), and F_i = Q_i(y1, y2) with real quadratic
  forms Q1, Q2 without a common zero on P^1.  So C = C' with multiplicity m^2 = 4, and the
  Jacobian of (F1, F2) vanishes along C' (not curvilinear).
* Phi_i = F_i + l_i . y + k_i, with l_{i,3}, l_{i,4} real.  At xi_hat = e3 the next-order data are
  c_i = Phi_{i,1}(xi_hat) = l_{i,3} (real).
* The leading system at the scale w ~ K^{1 - 1/m} = K^{1/2}:  Q_i(omega) = -c_i/(2 pi i) = i c_i/(2 pi).
  For real data its roots are omega = e^{i pi/4} w1 with Q_i(w1) = c_i/(2 pi), so a real root w1
  gives Im omega = w1/sqrt 2, never 0.
* W near a corner: s = u^V h(u) with V = (v1 | v2), u = exp(2 pi i t), and the normal projection
  S(v) = (v_1, v_2).  The chart at a corner needs N^{-1} Im omega in the open positive quadrant,
  N := S V, that is Im omega in S(relint sigma).  Corners used:
  - the four quadrant corners cone(+-e1, +-e2), e.g. A = cone(e1, e2) with
    s = (u1(1 + a u2), u2(1 + b u1), d0 + u1 + e u2, d1 + f u1 + g u2), and B = cone(e1, -e2) with
    s2 = (1 + b u1)/u2;
  - the control corner C = cone(e1, 5 e1 + e2), N = [[1, 5], [0, 1]], whose cone S(sigma) is the
    thin sector of slopes in (0, 1/5).
* Exponential points over the lattice points p = (0, 0, K, p4):  y = 2 pi i (p + V t) + log h(u),
  with p1, p2 absorbed into t, unknown t in C^2.

What is checked.
(1) The four roots of the leading system.  For each root, exactly one quadrant corner has
    N^{-1} Im omega in the open positive quadrant: the four directions Im omega lie in the four
    open quadrants.  This is the degree argument of Lemma E++_2: the normal projection of the fan
    covers R^2.
(2) Corner A, and corner B for its root: Newton's method from t = sqrt(K) N^{-1} omega0 converges
    for K = 10^2 ... 10^8, with Im t / sqrt K -> N^{-1} Im omega0, |u| <= exp(-c sqrt K), and
    |t/sqrt K - N^{-1} omega0| decaying like K^{-1/2}.
(3) Control corner C: no root has N^{-1} Im omega in the open positive quadrant, so at leading
    order every candidate leaves the end.
"""
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, nstr, re, im, matrix, polyroots

mp.dps = 60
I2PI = 2j * pi

# real quadratic forms Q_i(w) = q_i0 w1^2 + q_i1 w1 w2 + q_i2 w2^2
Q = [[mpf('1.0'), mpf('-0.5'), mpf('0.3')], [mpf('-0.4'), mpf('0.9'), mpf('0.8')]]
# a target real root w1* with both components positive; c_i := 2 pi Q_i(w1*)
W1STAR = [mpf('1.0'), mpf('0.7')]
quad = lambda q, w: q[0] * w[0] ** 2 + q[1] * w[0] * w[1] + q[2] * w[1] ** 2
c = [2 * pi * quad(Q[i], W1STAR) for i in range(2)]
# linear terms: l_{i,3} = c_i (real) so that c_i = Phi_{i,1}(e3); other entries complex
lin = [[mpc('0.3', '0.2'), mpc('-0.25', '0.4'), c[0], mpf('0.45')],
       [mpc('-0.2', '0.35'), mpc('0.15', '-0.3'), c[1], mpf('-0.6')]]
kk = [mpc('0.1', '-0.2'), mpc('-0.3', '0.15')]
x = [mpc('0.5', '0.3'), mpc('-0.2', '0.4')]
aa, bb, d0, ee, d1, ff, gg = (mpc('0.5', '-0.3'), mpc('0.3', '0.2'), mpc('1.3', '0.6'), mpc('0.4', '-0.25'),
                              mpc('0.8', '-0.4'), mpc('-0.3', '0.5'), mpc('0.6', '0.1'))


def Phi(i, y):
    return quad(Q[i], [y[0], y[1]]) + sum(lin[i][j] * y[j] for j in range(4)) + kk[i] - x[i]


def leading_roots():
    """Roots omega of Q_i(omega) = i c_i/(2 pi): omega = e^{i pi/4} w1, Q_i(w1) = c_i/(2 pi) real."""
    rhs = [c[i] / (2 * pi) for i in range(2)]
    # eliminate: w1 = (z, 1) * w2  ->  Q_i(z, 1) w2^2 = rhs_i  ->  Q_0(z,1) rhs_1 - Q_1(z,1) rhs_0 = 0
    a2 = Q[0][0] * rhs[1] - Q[1][0] * rhs[0]
    a1 = Q[0][1] * rhs[1] - Q[1][1] * rhs[0]
    a0 = Q[0][2] * rhs[1] - Q[1][2] * rhs[0]
    out = []
    for z in polyroots([a2, a1, a0]):
        w2sq = rhs[0] / quad(Q[0], [z, 1])
        for sgn in (1, -1):
            w2 = sgn * sqrt(w2sq)
            w1 = [z * w2, w2]
            om = [exp(1j * pi / 4) * w1[0], exp(1j * pi / 4) * w1[1]]
            out.append(om)
    return out


CORNERS = {      # name: N = S V (columns S v1, S v2)
    "A=cone(e1,e2)": ((1, 0), (0, 1)),
    "B=cone(e1,-e2)": ((1, 0), (0, -1)),
    "cone(-e1,e2)": ((-1, 0), (0, 1)),
    "cone(-e1,-e2)": ((-1, 0), (0, -1)),
}
CONTROL = ("C=cone(e1,5e1+e2)", ((1, 0), (5, 1)))


def ninv_im(N, om):
    (a, b), (cc_, d) = N          # columns: S v1 = (a, b), S v2 = (cc_, d)
    det = a * d - cc_ * b
    v = [im(om[0]), im(om[1])]
    return [(d * v[0] - cc_ * v[1]) / det, (-b * v[0] + a * v[1]) / det]


def ys(t, p3, p4, sgn2):
    u1, u2 = exp(I2PI * t[0]), exp(I2PI * t[1])
    y1 = I2PI * t[0] + log(1 + aa * u2)
    if sgn2 == 1:
        y2 = I2PI * t[1] + log(1 + bb * u1)       # s2 = u2 (1 + b u1)
    else:
        y2 = -I2PI * t[1] + log(1 + bb * u1)      # s2 = (1 + b u1)/u2
    y3 = I2PI * p3 + log(d0 + u1 + ee * u2)
    y4 = I2PI * p4 + log(d1 + ff * u1 + gg * u2)
    return [y1, y2, y3, y4]


def run_corner(name, sgn2, om0):
    print("  corner %s, omega0 = (%s, %s)" % (name, nstr(om0[0], 6), nstr(om0[1], 6)))
    print("  %8s %14s %14s %16s %12s %10s" % ("K", "Im t1/sqrtK", "Im t2/sqrtK", "|t/sqrtK - t*|",
                                               "-log|u1|", "resid"))
    tstar = [om0[0], sgn2 * om0[1]]           # N^{-1} omega0 with N = diag(1, sgn2)
    devs = []
    for ex in (2, 3, 4, 5, 6, 8):
        K = 10 ** ex
        p3, p4 = K, 1
        F = lambda t1, t2: [Phi(0, ys([t1, t2], p3, p4, sgn2)) / K, Phi(1, ys([t1, t2], p3, p4, sgn2)) / K]
        sol = findroot(F, (sqrt(K) * tstar[0], sqrt(K) * tstar[1]), tol=mpf(10) ** (-50), maxsteps=100)
        t = [sol[0], sol[1]]
        resid = max(fabs(v) for v in F(t[0], t[1]))
        dev = max(fabs(t[k] / sqrt(K) - tstar[k]) for k in range(2))
        devs.append(dev)
        print("  %8s %14s %14s %16s %12s %10s" % (
            "1e%d" % ex, nstr(im(t[0]) / sqrt(K), 7), nstr(im(t[1]) / sqrt(K), 7), nstr(dev, 3),
            nstr(2 * pi * im(t[0]), 5), nstr(resid, 2)))
        assert resid < mpf(10) ** (-40)
        assert im(t[0]) > 0 and im(t[1]) > 0
    print("  deviation ratio K = 1e2 -> 1e8: %s (K^{-1/2} predicts 1e-3)" % nstr(devs[-1] / devs[0], 3))


def main():
    print("(1) Leading system Q_i(omega) = i c_i/(2 pi), c = (%s, %s)" % (nstr(c[0], 6), nstr(c[1], 6)))
    roots = leading_roots()
    for om in roots:
        res = max(fabs(quad(Q[i], om) - 1j * c[i] / (2 * pi)) for i in range(2))
        good = [name for name, N in CORNERS.items() if all(v > 0 for v in ninv_im(N, om))]
        print("  omega = (%s, %s), residual %s, Im omega = (%s, %s): good quadrant corner(s): %s" % (
            nstr(om[0], 5), nstr(om[1], 5), nstr(res, 2), nstr(im(om[0]), 4), nstr(im(om[1]), 4),
            ", ".join(good)))
        assert len(good) == 1
    print("  Each root has exactly one good quadrant corner: the projected fan covers R^2.")

    print("\n(2) The chart at a good corner.")
    omA = [om for om in roots if all(v > 0 for v in ninv_im(CORNERS["A=cone(e1,e2)"], om))][0]
    run_corner("A=cone(e1,e2)", 1, omA)
    omB = [om for om in roots if all(v > 0 for v in ninv_im(CORNERS["B=cone(e1,-e2)"], om))][0]
    run_corner("B=cone(e1,-e2)", -1, omB)

    print("\n(3) Control corner %s." % CONTROL[0])
    for om in roots:
        v = ninv_im(CONTROL[1], om)
        print("  omega = (%s, %s): N^-1 Im omega = (%s, %s)" % (nstr(om[0], 4), nstr(om[1], 4),
                                                              nstr(v[0], 4), nstr(v[1], 4)))
        assert not all(w > 0 for w in v)
    print("  No root has N^-1 Im omega in the open positive quadrant: no chart at this corner.")


if __name__ == "__main__":
    main()
