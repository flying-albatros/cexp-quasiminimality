"""Numerical check of Theorem LS (log-scale chart at a puncture), combined/CHART_COMPLETENESS.md.

Two examples in case (B) of Theorem P (KRONECKER.md section 4), where no earlier theorem of the
project gives exponential points: every coincidence value e^{-kappa_q} is omitted by s^q on W,
and Theorem E fails at every puncture with Phi_d(v_P) != 0.

Theorem LS predicts exponential points y = 2 pi i p + log s, with s -> a puncture P where the
omitted value is the boundary value of s^q, p near K xi_0 with q.p fixed, and
log|u| ~ -log K for the local parameter u at P: the real part of y grows only
logarithmically, on the puncture side.

Example 1 (n = 2):  Phi = y1 y2 + c1 y1 + c2 y2 + c0,  W = {s1 = w (1 + g s2)}.
  c2 = -log w and c1 = -log(-1/g) put us in case (B): s1 omits w (attained at s2 = 0), s2 omits
  -1/g (attained at s1 = 0). LS at xi0 = (0, 1), q = (1, 0), P = {s2 -> 0}, u = s2.
Example 2 (n = 3, Construction 3 of disproof_side):  Phi = y1 y2 y3 + beta.y + beta0,
  W = the line s_j(t) = 1 + m_j (t - tau_j), with m chosen so that s1 = 1 exactly where s2 = 0,
  s2 = 1 where s3 = 0, s3 = 1 where s1 = 0. Each s_j omits 1 on W, and kappa_q = 0 for each
  factor y_j, so this is case (B). Here dim pi_1(V) = 2 = n - 1 and n = 3, outside
  Brownawell-Masser, Mantova-Masser and Gallinaro's L x W.
  LS at xi0 = (0, 1, sqrt 2), q = e1, P = {t -> tau1} (s2 -> 0, s1 -> 1), u = s2.
For each K the script solves the single equation Phi(2 pi i p + log s(t)) = x for t near the
LS prediction, then checks the solution independently at y, with s = exp(y).
"""
import mpmath as mp

mp.mp.dps = 40
TPI = 2j * mp.pi


def example1():
    w = mp.mpc(0.7, 0.4)
    g = mp.mpc(1.3, -0.6)
    c2 = -mp.log(w)
    c1 = -mp.log(-1 / g)
    c0 = mp.mpc(0.3, 0.2)
    x = mp.mpc(1.1, 0)
    Phi = lambda y: y[0] * y[1] + c1 * y[0] + c2 * y[1] + c0 - x
    onW = lambda s: s[0] - w * (1 + g * s[1])            # W = {s1 = w (1 + g s2)}
    N0 = c1 * mp.log(w) + c0 - x                        # LS non-degeneracy, must be != 0
    print("Example 1 (n = 2): case (B) of Theorem P; N0 =", mp.nstr(N0, 6))
    print("   K      |u|          |u|*|y2|/|N0/g|   Re y2      -log K     |Phi-x|      |s - W|")
    for K in [10, 100, 1000, 10**4, 10**5, 10**6]:
        p2 = K
        def F(u):
            y2 = TPI * p2 + mp.log(u)
            y1 = mp.log(w * (1 + g * u))                # branch p1 = 0: y1 -> log w
            return Phi([y1, y2])
        u = -N0 / (g * TPI * p2)
        for _ in range(3):                              # fixed-point refinement of the guess
            u = -N0 / (g * (TPI * p2 + mp.log(u)))
        u = mp.findroot(F, u, tol=mp.mpf(10) ** -35)
        y = [mp.log(w * (1 + g * u)), TPI * p2 + mp.log(u)]
        s = [mp.e ** v for v in y]                      # independent exponential
        res_phi = abs(Phi(y))
        res_w = abs(onW(s))
        print("%7d  %.3e    %.6f        %8.4f   %8.4f   %.1e     %.1e" % (
            K, float(abs(u)), float(abs(u) * abs(y[1]) / abs(N0 / g)), float(mp.re(y[1])),
            float(-mp.log(K)), float(res_phi), float(res_w)))


def example2():
    tau = [mp.mpc(0.3, 0.7), mp.mpc(-0.8, 0.2), mp.mpc(0.5, -0.9)]
    m = [-1 / (tau[2] - tau[0]), -1 / (tau[0] - tau[1]), -1 / (tau[1] - tau[2])]
    a = [1 - m[j] * tau[j] for j in range(3)]           # s_j(t) = a_j + m_j t
    s_of = lambda t: [a[j] + m[j] * t for j in range(3)]
    # sanity: s1 = 1 where s2 = 0 (t = tau1), etc.
    chk = max(abs(s_of(tau[0])[1]), abs(s_of(tau[1])[2]), abs(s_of(tau[2])[0]))
    beta = [mp.mpc(0.4, -0.3), mp.mpc(0.7, 0.2), mp.mpc(-0.5, 0.6)]
    beta0 = mp.mpc(0.2, 0)
    x = mp.mpc(1.3, 0.4)
    Phi = lambda y: y[0] * y[1] * y[2] + sum(beta[j] * y[j] for j in range(3)) + beta0 - x
    # W membership test: (s_j - a_j)/m_j equal for j = 1, 2, 3
    onW = lambda s: max(abs((s[0] - a[0]) / m[0] - (s[1] - a[1]) / m[1]),
                        abs((s[0] - a[0]) / m[0] - (s[2] - a[2]) / m[2]))
    xi = [mp.mpf(0), mp.mpf(1), mp.sqrt(2)]
    s3P = s_of(tau[0])[2]
    print("\nExample 2 (n = 3, Construction 3): case (B) of Theorem P;"
          " line check %.1e, s1(P) = %s, s2(P) = %s" % (
              float(chk), mp.nstr(s_of(tau[0])[0], 6), mp.nstr(s_of(tau[0])[1], 3)))
    print("   K      |t-tau1|     K|t-tau1|   Re y2      -log K     Re y3     |Phi-x|/K^2  |s - W|")
    for K in [10, 100, 1000, 10**4, 10**5, 10**6]:
        p = [0, K, int(mp.nint(K * xi[2]))]             # q.p = p1 = 0 (coincidence branch)
        def ylog(t):
            s = s_of(t)
            return [TPI * p[j] + mp.log(s[j]) for j in range(3)]
        F = lambda t: Phi(ylog(t))
        # LS prediction: m1 (t - tau1) y2 y3 + beta2 y2 + beta3 y3 ~ 0
        t = tau[0] + mp.mpf(10) ** -8
        for _ in range(6):
            y = ylog(t)
            t = tau[0] - (beta[1] * y[1] + beta[2] * y[2]) / (m[0] * y[1] * y[2])
        t = mp.findroot(F, t, tol=mp.mpf(10) ** -34)
        y = ylog(t)
        s = [mp.e ** v for v in y]                      # independent exponential
        print("%7d  %.3e    %.5f    %8.4f   %8.4f   %8.4f   %.1e      %.1e" % (
            K, float(abs(t - tau[0])), float(K * abs(t - tau[0])), float(mp.re(y[1])),
            float(-mp.log(K)), float(mp.re(y[2])), float(abs(Phi(y)) / K ** 2), float(onW(s))))
    print("   (Re y3 -> log|s3(P)| = %.4f; y1 -> 0, so s1 -> 1: the omitted value)" %
          float(mp.log(abs(s3P))))


if __name__ == "__main__":
    example1()
    example2()
