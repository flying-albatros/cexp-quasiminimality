"""Numerical check of the corner chart, Theorem LS2(gamma) (PRODUCTS_SURFACE.md, section 4).

Case (gamma): the second reduced row L2' is real on q-perp (L2'|q-perp = e * r, r real), so a bounded
point of the boundary curve D can never balance the drift (r.v_rho) log|u|.  At a corner of D,
where D = {u1 = 0} meets D' = {u2 = 0} (rays v_rho, v_rho', both in q-perp), the second row reads
    (r.v_rho) L1 + (r.v_rho') L2 + B + o(1) = 0,     L_i = log u_i,
which fixes L2 as a complex number, and the first row is the log-scale balance
    log(chi / w*) = kappa u1^k ... = -N1(Z) / (2 pi i K mu).
Sign condition (r.v_rho)(r.v_rho') < 0  <=>  Re L2 -> -infinity together with Re L1: the points run
into the corner along the direction v* = |Re L1| v_rho + |Re L2| v_rho' with r.v* = 0.
No Kronecker step is needed: every sheet p near K xi0 on the coincidence branch gives a solution.

Examples (real top forms, so L is real; xi0 has a rank-2 Q-span, so q = e1 is the only rational
direction in the row space):
  n = 3:  xi0 = (0, 1, sqrt 2),     r = (0, sqrt 2, -1)
          F1 = y1 (a2 y2 + a3 y3) + b1 y1^2 + g (sqrt2 y2 - y3)^2
          F2 = (sqrt2 y2 - y3)(e2 y2 + e3 y3) + y1 (f2 y2 + f3 y3) + f11 y1^2
  n = 4:  xi0 = (0, 1, sqrt 2, 0),  r = (0, sqrt 2, -1, sqrt 3)
          F1 = y1 (a.y) + b1 y1^2 + Q(sqrt2 y2 - y3, y4)
          F2 = (sqrt2 y2 - y3 + sqrt3 y4)(e2 y2 + e3 y3 + e4 y4) + y1 (f.y) + f11 y1^2
W: s = (w* (1 + kappa u1), u1 (1 + a u2), u2 (1 + b u1 + c u2) [, d0 + u1 + e u2]), corner u = 0,
v_rho = e2, v_rho' = e3, so r.v_rho = sqrt 2 > 0 and r.v_rho' = -1 < 0: the sign condition holds.
s1 omits w* on W (s1 = w* only on D = {u1 = 0}).  Predicted rates: Re L1 ~ -log K, Re L2 ~ -sqrt2 log K.
"""
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, findroot, fabs, nstr, re, nint

mp.dps = 70
I2PI = 2j * pi
S2, S3 = sqrt(2), sqrt(3)

# real top-form coefficients (case gamma), complex lower-order terms
a2, a3, a4 = mpf('0.7'), mpf('-0.4'), mpf('0.3')
b1, g, gp, gpp = mpf('0.25'), mpf('0.6'), mpf('-0.35'), mpf('0.45')
e2, e3, e4 = mpf('0.5'), mpf('0.3'), mpf('-0.2')
f2, f3, f4, f11 = mpf('-0.3'), mpf('0.45'), mpf('0.2'), mpf('0.15')
lin1 = [mpc('0.3', '0.2'), mpc('-0.5', '0.4'), mpc('0.2', '-0.3'), mpc('0.1', '0.25')]
lin2 = [mpc('-0.2', '0.5'), mpc('0.4', '0.1'), mpc('0.35', '-0.2'), mpc('-0.15', '0.3')]
k10, k20 = mpc('0.1', '-0.2'), mpc('-0.3', '0.1')
x1, x2 = mpc('0.6', '0.3'), mpc('-0.4', '0.5')
kappa, aa, bb, cc, d0, ee = (mpc('0.6', '0.8'), mpc('0.5', '-0.3'), mpc('0.3', '0.2'),
                             mpc('-0.2', '0.4'), mpc('1.3', '0.6'), mpc('0.4', '-0.25'))


def make(n):
    if n == 3:
        def F1(y):
            return y[0] * (a2 * y[1] + a3 * y[2]) + b1 * y[0] ** 2 + g * (S2 * y[1] - y[2]) ** 2

        def F2(y):
            return ((S2 * y[1] - y[2]) * (e2 * y[1] + e3 * y[2]) + y[0] * (f2 * y[1] + f3 * y[2])
                    + f11 * y[0] ** 2)
        xi0 = [mpf(0), mpf(1), S2]
    else:
        def F1(y):
            w1, w2 = S2 * y[1] - y[2], y[3]
            return (y[0] * (a2 * y[1] + a3 * y[2] + a4 * y[3]) + b1 * y[0] ** 2
                    + g * w1 ** 2 + gp * w1 * w2 + gpp * w2 ** 2)

        def F2(y):
            return ((S2 * y[1] - y[2] + S3 * y[3]) * (e2 * y[1] + e3 * y[2] + e4 * y[3])
                    + y[0] * (f2 * y[1] + f3 * y[2] + f4 * y[3]) + f11 * y[0] ** 2)
        xi0 = [mpf(0), mpf(1), S2, mpf(0)]

    def Phi1(y):
        return F1(y) + sum(lin1[i] * y[i] for i in range(n)) + k10

    def Phi2(y):
        return F2(y) + sum(lin2[i] * y[i] for i in range(n)) + k20
    return Phi1, Phi2, xi0


def grad(F, x, n):
    hh = mpf(10) ** (-20)
    out = []
    for i in range(n):
        xp = list(x); xm = list(x)
        xp[i] += hh; xm[i] -= hh
        out.append((F(xp) - F(xm)) / (2 * hh))
    return out


def run(n, Ks):
    Phi1, Phi2, xi0 = make(n)
    # linearisation at xi0: rows mu e1 and L2 = (l1, e*r); constants c_i = Phi_{i,1}(xi0)
    G1 = grad(lambda y: Phi1(y) - Phi1([0] * n), xi0, n)       # = grad F1(xi0) + lin1 (affine part)
    L1v = [G1[i] - lin1[i] for i in range(n)]
    G2 = grad(lambda y: Phi2(y) - Phi2([0] * n), xi0, n)
    L2v = [G2[i] - lin2[i] for i in range(n)]
    mu, l1 = L1v[0], L2v[0]
    assert max(fabs(c) for c in L1v[1:]) < mpf(10) ** (-15)
    c1 = sum(lin1[i] * xi0[i] for i in range(n))
    c2 = sum(lin2[i] * xi0[i] for i in range(n))
    e_ = L2v[1] / S2                                        # L2' = e_ * r
    r = [0, S2, -1] + ([S3] if n == 4 else [])
    assert max(fabs(L2v[i] - e_ * r[i]) for i in range(1, n)) < mpf(10) ** (-15)
    logw = -c1 / mu
    cpp = c2 - l1 * c1 / mu
    print("=" * 104)
    print("n =", n, "  mu =", nstr(mu, 6), "  L2' = e*r with e =", nstr(e_, 6), " (real: case gamma)",
          "  r.v_rho =", nstr(r[1], 5), " r.v_rho' =", nstr(r[2], 5))
    print("  %8s %10s %13s %13s %13s %13s %11s" % ("K", "delta3", "ReL1/logK",
                                                  "ReL2/logK", "ReL2/ReL1", "|u1/pred-1|", "resid/K^2"))

    def logh_tail(u1, u2):
        out = [log(1 + aa * u2), log(1 + bb * u1 + cc * u2)]
        if n == 4:
            out.append(log(d0 + u1 + ee * u2))
        return out

    for K in Ks:
        for dp3 in (0,):
            # sheets differing by v_rho' = e3 give the same point (a branch of log u2); distinct
            # points come from distinct K
            p2, p3 = K, int(nint(S2 * K)) + dp3
            p4 = 0
            delta3 = p3 - S2 * K
            # leading order: second row gives L2 = sqrt2 L1 + B; first row gives u1
            B = -I2PI * delta3 + cpp / e_
            if n == 4:
                B += S3 * (I2PI * p4 + log(d0))
            L1 = -log(mpf(K))
            for _ in range(80):
                L2 = S2 * L1 + B
                Z = [logw, L1, I2PI * delta3 + L2] + ([I2PI * p4 + log(d0)] if n == 4 else [])
                N1 = Phi1(Z) - x1
                u1 = (exp(-N1 / (I2PI * K * mu)) - 1) / kappa
                L1 = log(u1)
            upred = u1

            def ys(La, Lb):
                u1v, u2v = exp(La), exp(Lb)
                tail = logh_tail(u1v, u2v)
                y = [logw + log(1 + kappa * u1v), I2PI * p2 + La + tail[0], I2PI * p3 + Lb + tail[1]]
                if n == 4:
                    y.append(I2PI * p4 + tail[2])
                return y
            KK = mpf(K) ** 2
            F = lambda La, Lb: [(Phi1(ys(La, Lb)) - x1) / KK, (Phi2(ys(La, Lb)) - x2) / KK]
            sol = findroot(F, (L1, S2 * L1 + B), tol=mpf(10) ** (-110), maxsteps=100)
            La, Lb = sol[0], sol[1]
            res = max(fabs(v) for v in F(La, Lb))
            lk = log(mpf(K))
            print("  %8s %10s %13s %13s %13s %13s %11s" % (
                "1e%d" % round(float(log(K, 10))), nstr(delta3, 4), nstr(re(La) / lk, 7),
                nstr(re(Lb) / lk, 7), nstr(re(Lb) / re(La), 7), nstr(fabs(exp(La) / upred - 1), 3),
                nstr(res, 3)))
            assert res < mpf(10) ** (-55)
            assert re(La) < -3 and re(Lb) < -3


if __name__ == "__main__":
    Ks = [10 ** e for e in (3, 4, 6, 8, 12, 20, 30)]
    run(3, Ks)
    run(4, Ks)
    print("=" * 104)
    print("Both coordinates go to 0 on log scales, Re L2 / Re L1 -> sqrt 2 = -(r.v_rho)/(r.v_rho'),")
    print("for every K, with no Kronecker condition on the sheet: only the sign condition is used.")
