#!/usr/bin/env python3
"""
Example H of CURVE_FIBRES.md section 7h: a zero chart at a NON-SIMPLE zero cluster
(Theorem KZ', the Newton polygon of f with the target point).

n = 2, q = e1, xi0 = (0, 1), w* constant:
   Phi = (y1 - w*) y2 + c0 - x,  so  y1 = w* + sigma_X,  sigma_X = (x - c0)/y2;
   fibre: s1 = e^{w*} (1 + f),  f = (1/s2)(1 - s2^2/y2)^2 + beta (1 - s2^2/y2)/y2,
   G = y2^2 s2 (s1 - e^{w*}) - e^{w*} [ (y2 - s2^2)^2 + beta s2 (y2 - s2^2) ].
K-adic curve inside q^perp: the edge from the crossing vertex (0,0) to (0,2/3), on which
val f = a2 rises to the kink value 1/2 at a = (0, 1/2) and falls again.  The vertex curves at
(0,0) and (0,2/3) omit e^{w*}, so this is the residual case (R).  At the kink the reduction of
f is lambda^{-1}(1 - lambda^2/zeta2)^2: a DOUBLE zero at lambda^2 = zeta2.  The beta-term splits
it at order 1/K into two simple zeros at distance ~ K^{-1/2}, each with nu = 1.  So Theorem KZ
(nu < 1 and K-adic simplicity) applies to neither zero.

Theorem KZ': the kink value 1/2 is < 1.  In lambda := s2/sqrt(y2), mu := lambda - lambda_z, the
Newton polygon of f - target has the points (0, 1) [target sigma_X ~ 1/K], (1, 1) [beta-term],
(2, 1/2) [the double zero]; its first edge ends at m1 = 2 with slope -1/4.  Prediction: two
exponential points near each of lambda_z = +-1 over every K, with
   4 mu^2 / sqrt(y2) = sigma_X   (lambda_z = 1),   -4 mu^2 / sqrt(y2) = sigma_X   (lambda_z = -1),
so |mu| ~ K^{-1/4}, far outside the cluster (size ~ K^{-1/2}); relative error O(K^{-1/4}).
"""
import mpmath as mp

mp.mp.dps = 50
TPI = 2j * mp.pi
ws = mp.mpc(0.3, -0.7)            # w*
c0mx = mp.mpc(-1.2, 0.5)          # c0 - x
beta = mp.mpc(0.8, 0.6)
ew = mp.exp(ws)


def F(y):
    s1, s2 = mp.exp(y[0]), mp.exp(y[1])
    y2 = y[1]
    return mp.matrix([(y[0] - ws) * y2 + c0mx,
                      y2 ** 2 * s2 * (s1 - ew) - ew * ((y2 - s2 ** 2) ** 2 + beta * s2 * (y2 - s2 ** 2))])


def J(y, h=mp.mpf(10) ** -25):
    M = mp.matrix(2, 2)
    for j in range(2):
        e = [mp.mpc(0), mp.mpc(0)]
        e[j] = h
        fp = F([y[0] + e[0], y[1] + e[1]])
        fm = F([y[0] - e[0], y[1] - e[1]])
        for i in range(2):
            M[i, j] = (fp[i] - fm[i]) / (2 * h)
    return M


def newton(y0, scl, tol=mp.mpf(10) ** -40, maxit=100):
    y = mp.matrix(y0)
    Fs = lambda yy: mp.matrix([scl[i] * F(yy)[i] for i in range(2)])
    for _ in range(maxit):
        f = Fs(y)
        nf = mp.norm(f)
        if nf < tol:
            return y, nf
        Jm = J(y)
        Js = mp.matrix([[scl[i] * Jm[i, j] for j in range(2)] for i in range(2)])
        dy = mp.lu_solve(Js, -f)
        lam = mp.mpf(1)
        for _ in range(40):
            yn = y + lam * dy
            if mp.norm(Fs(yn)) < nf:
                break
            lam /= 2
        y = yn
    return y, mp.norm(Fs(y))


def predict(K, lz, sign):
    """Self-consistent leading balance: y2 = 2 pi i K + log s2, s2 = lambda sqrt(y2),
       lambda = lz + mu, with lz * 4 mu^2/sqrt(y2) = sigma_X = -c0mx / y2."""
    y2 = TPI * K
    for _ in range(60):
        sq = mp.sqrt(y2)
        mu = sign * mp.sqrt(lz * (-c0mx / y2) * sq / 4)
        lam = lz + mu
        y2n = TPI * K + mp.log(lam * sq)
        if abs(y2n - y2) < mp.mpf(10) ** -45:
            y2 = y2n
            break
        y2 = y2n
    return [ws - c0mx / y2, y2], mu


print("%9s %6s %5s %12s %12s %15s %17s %14s %10s" % (
    "K", "lam_z", "sign", "|mu|", "K^(1/4)|mu|", "K^(1/2)|dmu|", "cluster K^(1/2)", "|mu|/cluster", "relres"))
allok = True
for E in (2, 3, 4, 6, 8, 10):
    K = mp.mpf(10) ** E
    sols = []
    for lz in (mp.mpf(1), mp.mpf(-1)):
        for sign in (1, -1):
            y0, mu_p = predict(K, lz, sign)
            ys, rr = newton(y0, [1 / K, 1 / K ** 3])
            y2 = ys[1]
            mu = mp.exp(y2) / mp.sqrt(y2) - lz
            # the zero cluster of f near lz (in lambda): mu = 0 and mu ~ beta lz^2/(2 sqrt(y2)) for lz = 1
            clus = abs(beta / (2 * mp.sqrt(y2)))
            ok = rr < mp.mpf(10) ** -35 and abs(mu - mu_p) < abs(mu_p) / 2
            for q in sols:
                if mp.norm(ys - q) < mp.mpf(10) ** -20:
                    ok = False
            sols.append(ys)
            allok = allok and ok
            print("%9s %6s %5d %12s %12s %15s %17s %14s %10s" % (
                mp.nstr(K, 3), mp.nstr(lz, 2), sign, mp.nstr(abs(mu), 4),
                mp.nstr(K ** (mp.mpf(1) / 4) * abs(mu), 5), mp.nstr(mp.sqrt(K) * abs(mu - mu_p), 4),
                mp.nstr(mp.sqrt(K) * clus, 4), mp.nstr(abs(mu) / clus, 4), mp.nstr(rr, 3)))
print("\nTheorem KZ (simple zero, nu < 1) applies to neither zero of the cluster (each has nu = 1);")
print("the Newton polygon with the target point predicts m1 = 2 points per cluster at |mu| ~ K^(-1/4).")
print("SUMMARY: four distinct points per K, each within the predicted K^(-1/4) balance:", allok)
