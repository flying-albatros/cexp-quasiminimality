"""Numerical check of Theorem E+_2 (PRODUCTS_SURFACE.md section 2c): the surface version of Theorem E+
at a corner of Trop(W), for a cone C that is non-reduced along a real component.

Example (n = 4, real X).
  Phi_1 = (y1 - sqrt2 y2)^2 + y3 + 0.3 y4 + c1,   Phi_2 = y3 y4 - y1^2 + l2.y + c2.
  So F1 = S^2 with S = y1 - sqrt2 y2 (m = 2), and F2 = y3 y4 - y1^2.  C = Z(S^2, F2) is the real
  quadric cone C' = {S = 0, y3 y4 = 2 y2^2} counted twice.  The Jacobian of (F1, F2) has rank 1
  on C', so C has no smooth point (Theorem PS does not apply); C' has real points (Corollary W'
  does not apply); and C' is real, so its conormal is real and Lemma E2' is blind (real type).
  Condition (c) fails (S does not divide Phi_{1,1} = y3 + 0.3 y4), so theta* = 1/2 and the edge
  polynomial is the binomial  -4 pi^2 s1^2 + 2 pi i U(xi) = 0,  U = y3 + 0.3 y4.
W: a surface with a regular corner along sigma = cone(e1, e3), given near the corner by
  s = (u1 h1(u), h2(u), u2 h3(u), h4(u)),  h_j = c_j + a_j u1 + b_j u2.
Exponential points: y = 2 pi i (k + V t) + log h(u), u_j = exp(2 pi i t_j), V = [e1, e3], for a
lattice point k and t in C^2.

Base point: tau0(k) in R^2 with xi(k) := k + V tau0 on C'_R:  xi = (sqrt2 k2, k2, 2 k2^2/k4, k4).
At xi, r2 := grad F2 = (-2 xi1, 0, xi4, xi3).  With N = [grad S . V ; r2 . V] = [[1, 0], [-2 xi1, xi4]],
a := N^-1 e1 = (1, 2 xi1/xi4) spans ker(r2.V) and lies in the open positive quadrant: this is the
sign condition (r2.v1)(r2.v2) = (-2 xi1)(xi4) < 0.  (Here a is normalised by grad S . V a = 1, so
s1 is the S-normal displacement; the note normalises by l(beta) = 1 instead.)  The theorem predicts
  t = tau0 + s1 a + O(1),  s1^2 = i U(xi)/(2 pi)  (U(xi) ~ K),  Im s1 > 0,
so Im t -> +infinity in both coordinates like K^(1/2), and |u_j| <= exp(-c K^(1/2)).
Control: at the corner cone(-e1, e4), (r2.v1)(r2.v2) > 0, and a' = (-1, 2 xi1/xi3) has mixed signs.
The script solves the truncated system there near both E+ positions: each solution has one
coordinate of Im t going to -infinity, so the end of that corner is never reached.
Truncation (density, Corollary Z+_2): the approximant t° solves the same system with h(u) replaced
by h(0); |t - t°| is of the size of |u|.
"""
from mpmath import mp, mpf, mpc, sqrt, exp, log, pi, findroot, fabs, nstr, re, im

mp.dps = 60
I2PI = 2j * pi
S2 = sqrt(2)
L2 = [mpc('0.2'), mpc('-0.35'), mpc('0.15'), mpc('0.25')]
C1, C2 = mpc('0.4'), mpc('-0.3')
H = [(mpc('1.2', '0.3'), mpc('0.5', '-0.4'), mpc('-0.3', '0.6')),
     (mpc('0.8', '-0.5'), mpc('-0.4', '0.3'), mpc('0.6', '0.2')),
     (mpc('1.1', '0.4'), mpc('0.3', '0.5'), mpc('-0.5', '-0.3')),
     (mpc('0.9', '0.2'), mpc('0.4', '-0.6'), mpc('0.2', '0.5'))]


def Phi(y):
    return [(y[0] - S2 * y[1]) ** 2 + y[2] + mpf('0.3') * y[3] + C1,
            y[2] * y[3] - y[0] ** 2 + sum(L2[j] * y[j] for j in range(4)) + C2]


def y_of(k, t1, t2, truncate=False):
    u = (mpc(0), mpc(0)) if truncate else (exp(I2PI * t1), exp(I2PI * t2))
    lh = [log(H[j][0] + H[j][1] * u[0] + H[j][2] * u[1]) for j in range(4)]
    return [I2PI * (k[0] + t1) + lh[0], I2PI * k[1] + lh[1],
            I2PI * (k[2] + t2) + lh[2], I2PI * k[3] + lh[3]]


def guess(k):
    xi = [S2 * k[1], mpf(k[1]), mpf(2 * k[1] ** 2) / k[3], mpf(k[3])]
    tau0 = [xi[0] - k[0], xi[2] - k[2]]
    U = xi[2] + mpf('0.3') * xi[3]
    s1 = sqrt(1j * U / (2 * pi))
    if im(s1) < 0:
        s1 = -s1
    a2 = 2 * xi[0] / xi[3]
    return xi, tau0, s1, [tau0[0] + s1, tau0[1] + a2 * s1 + s1 ** 2 / xi[3]], a2


def solve(k, truncate=False, start=None):
    xi, tau0, s1, g, a2 = guess(k)
    st = start if start is not None else g
    sol = findroot(lambda a, b: Phi(y_of(k, a, b, truncate)), st, tol=mpf(10) ** (-45), maxsteps=200)
    return [sol[0], sol[1]], xi, tau0, s1, a2


def main():
    print("=" * 108)
    print("(a) the corner cone(e1, e3) satisfies the sign condition: points over every lattice point")
    print("  %-26s %9s %18s %18s %10s %12s %10s %10s" %
          ("k", "K", "Im t1/sqrtK", "Im t2/sqrtK", "|u|max", "|t - t°|", "resid", "dev/K^.5"))
    rows = []
    for mexp in (2, 3, 4, 5, 6, 7, 8):
        m = 10 ** mexp
        for k in ((0, m, 0, m), (3, m + 1, -2, m + 2)):
            t, xi, tau0, s1, a2 = solve(k)
            K = mpf(k[1])
            res = max(fabs(v) for v in Phi(y_of(k, t[0], t[1])))
            u = [fabs(exp(I2PI * t[0])), fabs(exp(I2PI * t[1]))]
            tt, _, _, _, _ = solve(k, truncate=True, start=t)
            dtr = max(fabs(t[0] - tt[0]), fabs(t[1] - tt[1]))
            # leading prediction: t - tau0 = s1*(1, a2) + O(1)
            dev = max(fabs(t[0] - tau0[0] - s1), fabs(t[1] - tau0[1] - a2 * s1))
            print("  %-26s %9s %18s %18s %10s %12s %10s %10s" %
                  (str(k), nstr(K, 3), nstr(im(t[0]) / sqrt(K), 10), nstr(im(t[1]) / sqrt(K), 10),
                   nstr(max(u), 3), nstr(dtr, 3), nstr(res, 2), nstr(dev / sqrt(K), 3)))
            assert res < mpf(10) ** (-30)
            assert im(t[0]) > 0 and im(t[1]) > 0
            assert dtr < 100 * max(u) + mpf(10) ** (-40)
            rows.append((K, im(t[0]) / sqrt(K), im(s1) / sqrt(K)))
    print("  Im t1/sqrt(K) -> Im sigma, the binomial root:  last ratio",
          nstr(rows[-1][1], 12), " vs predicted", nstr(rows[-1][2], 12))
    print("=" * 108)
    print("(b) control: the corner cone(-e1, e4), where (r2.v1)(r2.v2) = (2 xi1)(xi3) > 0.")
    print("    Solve the truncated system (u = 0) at that corner near both E+ positions; a point of the")
    print("    end would need Im t in the open positive quadrant.")
    Vc = ((-1, 0), (0, 0), (0, 0), (0, 1))     # columns v1 = -e1, v2 = e4

    def y_c(k, t1, t2):
        return [I2PI * (k[0] - t1) + log(H[0][0]), I2PI * k[1] + log(H[1][0]),
                I2PI * k[2] + log(H[2][0]), I2PI * (k[3] + t2) + log(H[3][0])]

    for m in (10 ** 3, 10 ** 6):
        k = (0, m, 2 * m, 0)                    # base point xi = (sqrt2 m, m, 2m, m) on C'
        xi = [S2 * m, mpf(m), mpf(2 * m), mpf(m)]
        tau0 = [-xi[0], xi[3]]
        U = xi[2] + mpf('0.3') * xi[3]
        sig = sqrt(1j * U / (2 * pi))
        ap = [mpf(-1), 2 * xi[0] / xi[2]]        # N' = [[-1, 0], [2 xi1, xi3]], a' = N'^-1 e1
        for root in (sig, -sig):
            g = [tau0[0] + ap[0] * root, tau0[1] + ap[1] * root + root ** 2 / xi[2]]
            sol = findroot(lambda a, b: Phi(y_c(k, a, b)), g, tol=mpf(10) ** (-45), maxsteps=200)
            res = max(fabs(v) for v in Phi(y_c(k, sol[0], sol[1])))
            it = [im(sol[0]) / sqrt(m), im(sol[1]) / sqrt(m)]
            print("  K = %8d, root Im sigma = %+.4f: solution Im t = (%+.4f, %+.4f) * sqrt(K), resid %s  -> %s" %
                  (m, float(im(root) / sqrt(m)), float(it[0]), float(it[1]), nstr(res, 2),
                   "mixed signs" if it[0] * it[1] < 0 else "SAME SIGN"))
            assert res < mpf(10) ** (-30)
            assert it[0] * it[1] < 0
    print("=" * 108)
    print("(a): every lattice point tested carries an exponential point at the corner, with Im t ~ K^(1/2)")
    print("     in both coordinates and |t - t°| of the size of |u| (exponentially small).")
    print("(b): against the sign condition both solutions of the truncated system leave the quadrant:")
    print("     one coordinate of Im t goes to -infinity like K^(1/2), so |u| blows up and the end")
    print("     parametrisation of this corner is never reached.")


if __name__ == "__main__":
    main()
