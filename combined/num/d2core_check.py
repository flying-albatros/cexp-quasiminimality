"""Proposition D2_0+ (PRODUCTS_SURFACE.md, section 2d): the two-scale core when e^{-b0} lies on W'.

n = 4, R = span(e3, e4), C' = R_C = {y1 = y2 = 0}, quotient coordinates y' = (y1, y2), z = (y3, y4).
    X:  y1 (y3 + al*y4) = a1,   y2 (y4 + ga*y3) = a2,
    W:  s1 + s2 = c,  s1 + s3 + s4 = 0     (W' = {s1 + s2 = c}, fibres {s3 + s4 = -s1}).
Near C', X pins y' = beta(z) = (a1/(z3 + al z4), a2/(z4 + ga z3)) -> 0, so b == b0 = 0 is constant
(the two-scale core of Lemma D2_0), and e^{-b0} = (1, 1) lies on W' iff c = 2.

* c = 2: the curve Sigma = {z : e^{beta(z)} in W'} is asymptotic to the complex line through zeta1,
  the zero direction of <n, beta1> with n = (1, 1) normal to log W' at 0.  On it the fibre condition
  e^{z3} + e^{z4} + e^{y1} = 0 is an exponential polynomial in one variable w, whose zeros near
  w_j = (i pi (2j + 1) - c3)/mu1 give exponential points for every large |j| (Newton).
* c = 2.1 (control): e^{-b0} is not on W', and Lemma D2_0(b) says there are no exponential points
  near C'; Newton from the same starting points does not converge to points near C'.
"""
from mpmath import mp, mpc, mpf, exp, pi, findroot, nstr, fabs, im

mp.dps = 50
a1, a2 = mpc(1), mpc('0.7', '0.2')
al, ga = mpc('0.3', '0.5'), mpc('-0.4', '0.2')


def beta(z3, z4):
    return a1 / (z3 + al * z4), a2 / (z4 + ga * z3)


def eqs(z3, z4, c):
    y1, y2 = beta(z3, z4)
    return [exp(y1) + exp(y2) - c, exp(y1) + exp(z3) + exp(z4)]


Z1 = (a1 + a2 * al, -(a1 * ga + a2))     # <n, beta1>(z) = 0 along C zeta1, n = (1, 1)
Z2 = (mpc(0), mpc(1))


def t_of(w, c):
    """Sigma near infinity: z = w*zeta1 + t*zeta2 with eq. 1 exact."""
    return findroot(lambda t: eqs(w * Z1[0] + t * Z2[0], w * Z1[1] + t * Z2[1], c)[0], mpc(0))


def run(c, label):
    print("=" * 96)
    print("%s: W' = {s1 + s2 = %s}; e^{-b0} = (1, 1) %s W'" % (label, nstr(c, 3),
                                                            "on" if c == 2 else "not on"))
    if c == 2:
        print("  zeta1 = (%s, %s)" % (nstr(Z1[0], 6), nstr(Z1[1], 6)))
        for w in [mpc(0, 50), mpc(0, 5000), mpc(300, 300)]:
            print("  Sigma: z = w zeta1 + t(w) zeta2 with w = %-12s t(w) = %s"
                  % (nstr(w, 5), nstr(t_of(w, c), 12)))
    t0 = t_of(mpc(0, 10 ** 6), mpf(2))
    mu1, mu2 = Z1[0], Z1[1]
    c3 = t0 * Z2[0]
    sgn = 1 if im(mu2 / mu1) > 0 else -1       # side where e^{mu2 w} is negligible
    print("  %6s %26s %26s %10s %10s %10s" % ("j", "z3", "z4", "|y'|", "resid", "|z - z_j|"))
    for k in (5, 10, 20, 40, 80, 160, 320, 640):
        j = sgn * k
        w0 = (1j * pi * (2 * j + 1) - c3) / mu1
        zz = [w0 * Z1[0] + t0 * Z2[0], w0 * Z1[1] + t0 * Z2[1]]
        try:
            sol = findroot(lambda u, v: eqs(u, v, c), zz, tol=mpf(10) ** -40, maxsteps=60)
            u, v = sol[0], sol[1]
            r = max(fabs(x) for x in eqs(u, v, c))
            y1, y2 = beta(u, v)
            near = max(fabs(y1), fabs(y2)) < mpf('0.1') and fabs(u - zz[0]) + fabs(v - zz[1]) < 1
            print("  %6d %26s %26s %10s %10s %10s %s" % (j, nstr(u, 9), nstr(v, 9),
                  nstr(max(fabs(y1), fabs(y2)), 3), nstr(r, 3),
                  nstr(fabs(u - zz[0]) + fabs(v - zz[1]), 3), "" if near else "(far from C')"))
        except Exception:
            print("  %6d  no convergence" % j)


if __name__ == "__main__":
    run(mpf(2), "Part 1")
    run(mpf('2.1'), "Part 2 (control)")
