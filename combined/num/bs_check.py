"""
bs_check.py: a non-real component of multiplicity 2 (MULT_GLOBAL.md, section 5).

C' = {y1 = L(y'), Q(y') = 0}, y' = (y2, y3, y4), Q = y2^2 + y3^2 - y4^2 (real light cone),
L(y') = lam . y' with lam complex: a non-real quadric cone in the non-real hyperplane
{y1 = L(y')}, in no real hyperplane, whose projection along e1 is the real cone {Q = 0}.

X = {Phi1 = Q(y')^2 + G1(y) = 0, Phi2 = (y1 - L(y')) l(y) + G2(y) = 0},
G1 random of degree <= 3, G2 random of degree <= 1, l random linear.
C = Z(Q^2, (y1 - L) l) = 2 C' + 2 {Q = l = 0}: C' has multiplicity m = 2 and is curvilinear,
with normal form N2 = y1 - L (reduced row), N1 = Q (multiple row), A = [[0, 1], [l, 0]],
and a = Phi_{1,3}(zeta0) (Lemma MS).

W = C1 x C2, C1 = {s2 = 1 + s1}, C2 = {s4 = 1 + s3} (schoen). The cones at the ray e1 are
cone(e1, e3), cone(e1, e4), cone(e1, -e3-e4).

Part 1 (Proposition BS(a), Corollary BS2). A ray contact zeta0 = (L(i eta), i eta),
Q(eta) = 0, Re zeta0 = -a0 e1. R(zeta0) = R phi with phi = grad Q(eta) (real), c = -i,
B_j = -i nu_j with nu_j^2 = -a, and beta_j(sigma) = B_j / phi(v2). Newton is started at the
predicted point w = K(omega0 + omega_hat), n = M0 omega_hat = (K^{-1/2} nu_j, 0), and the
found w2 is compared with w2_pred = K omega0_2 + K^{1/2} beta_j.

Part 2 (Lemma EM). An interior contact of multiplicity 2 at cone(e1, e3); the two perturbed
roots lie at distance ~ K^{-1/2} from the double root omega0(theta_K).
"""
import mpmath as mp

mp.mp.dps = 50
import random

random.seed(11)


def rc(s=1.0):
    return mp.mpc(random.uniform(-s, s), random.uniform(-s, s))


lam = [mp.mpc('0.3', '0.7'), mp.mpc('-0.4', '0.2'), mp.mpc('0.5', '-0.9')]
lcoef = [rc() for _ in range(4)]
# G1: degree <= 3 polynomial in 4 variables
MON3 = []
for a in range(4):
    for b in range(4):
        for c in range(4):
            for d in range(4):
                if a + b + c + d <= 3:
                    MON3.append((a, b, c, d))
G1c = {m: rc() for m in MON3}
G2c = {m: rc() for m in [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]}


def mono(y, m):
    return y[0]**m[0] * y[1]**m[1] * y[2]**m[2] * y[3]**m[3]


def G1(y, deg=None):
    return sum(c * mono(y, m) for m, c in G1c.items() if deg is None or sum(m) == deg)


def G2(y):
    return sum(c * mono(y, m) for m, c in G2c.items())


def L(yp):
    return lam[0] * yp[0] + lam[1] * yp[1] + lam[2] * yp[2]


def Q(yp):
    return yp[0]**2 + yp[1]**2 - yp[2]**2


def ell(y):
    return sum(lcoef[i] * y[i] for i in range(4))


def Phi(y):
    yp = y[1:]
    return [Q(yp)**2 + G1(y), (y[0] - L(yp)) * ell(y) + G2(y)]


def lg1p(u):
    # log(1 + u), principal branch, for small or moderate u
    return mp.log(1 + u)


# corner charts of W = C1 x C2 at the cones containing e1
def y_e3(w, k):  # cone(e1, e3): s1 = u1, s2 = 1 + u1, s3 = u2, s4 = 1 + u2
    return [w[0], lg1p(mp.exp(w[0])) + 2j * mp.pi * k[1], w[1],
            lg1p(mp.exp(w[1])) + 2j * mp.pi * k[3]]


def y_e4(w, k):  # cone(e1, e4): s4 = u2, s3 = u2 - 1 = -(1 - u2)
    return [w[0], lg1p(mp.exp(w[0])) + 2j * mp.pi * k[1],
            1j * mp.pi + mp.log(1 - mp.exp(w[1])) + 2j * mp.pi * k[2], w[1]]


def y_e34(w, k):  # cone(e1, -e3-e4): s3 = 1/u2, s4 = (1 + u2)/u2
    return [w[0], lg1p(mp.exp(w[0])) + 2j * mp.pi * k[1], -w[1] + 2j * mp.pi * k[2],
            -w[1] + lg1p(mp.exp(w[1]))]


def solve(ychart, k, w0):
    f = lambda a, b: Phi(ychart([a, b], k))
    sol = mp.findroot(f, (w0[0], w0[1]), tol=mp.mpf(10)**(-40), maxsteps=200)
    w = [sol[0], sol[1]]
    res = max(abs(v) for v in Phi(ychart(w, k)))
    return w, res


print("=" * 100)
print("Part 1: ray contact on e1, corner points by root splitting (Proposition BS(a))")
print("=" * 100)
for t in [mp.mpf('0.7'), mp.mpf('2.1')]:
    eta = [mp.cos(t), mp.sin(t), mp.mpf(1)]
    if mp.im(L(eta)) < 0:
        eta = [-x for x in eta]
    a0 = mp.im(L(eta))
    zeta0 = [L([1j * x for x in eta])] + [1j * x for x in eta]
    a = G1(zeta0, deg=3)
    phi = [0, 2 * eta[0], 2 * eta[1], -2 * eta[2]]
    c = -1j
    nus = [mp.sqrt(-a), -mp.sqrt(-a)]
    print(f"\ncontact t = {t}: Re zeta0 = {mp.nstr(mp.re(zeta0[0]), 6)} e1 (a0 = "
          f"{mp.nstr(a0, 6)}), a = {mp.nstr(a, 6)}, phi = "
          f"({', '.join(mp.nstr(x, 5) for x in phi)})")
    print(f"  phi(e3) = {mp.nstr(phi[2], 5)}, phi(e4) = {mp.nstr(phi[3], 5)}, "
          f"phi(-e3-e4) = {mp.nstr(-phi[2] - phi[3], 5)}  (sum 0: balancing)")
    cones = [
        ("cone(e1,e3)", [0, 0, 1, 0], y_e3,
         lambda K: [0, mp.nint(K * eta[0] / (2 * mp.pi)), 0, mp.nint(K * eta[2] / (2 * mp.pi))],
         lambda: [zeta0[0], 1j * eta[1]]),
        ("cone(e1,e4)", [0, 0, 0, 1], y_e4,
         lambda K: [0, mp.nint(K * eta[0] / (2 * mp.pi)), mp.nint(K * eta[1] / (2 * mp.pi)), 0],
         lambda: [zeta0[0], 1j * eta[2]]),
        ("cone(e1,-e3-e4)", [0, 0, -1, -1], y_e34,
         lambda K: [0, mp.nint(K * eta[0] / (2 * mp.pi)),
                    mp.nint(K * (eta[1] - eta[2]) / (2 * mp.pi)), 0],
         lambda: [zeta0[0], -1j * eta[2]]),
    ]
    for name, v2, ychart, kfun, om0fun in cones:
        phiv2 = sum(phi[i] * v2[i] for i in range(4))
        # M0 = [[dN1(v0), dN1(v2)], [dN2(v0), dN2(v2)]], N1 = Q, N2 = y1 - L
        dN1v2 = 1j * phiv2
        dN2v2 = v2[0] - L(v2[1:])
        M0 = mp.matrix([[0, dN1v2], [1, dN2v2]])
        M0inv = M0**-1
        for j, nu in enumerate(nus):
            B = -1 * nu / c
            beta = B / phiv2
            line = f"  {name:16s} root {j}: Re beta = {mp.nstr(mp.re(beta), 6):>10s}"
            print(line + ("  (corner side)" if mp.re(beta) < 0 else "  (outer side)"))
            # on the outer side no corner point is predicted; try only small K there
            exps = (2, 3, 4, 5, 6, 7) if mp.re(beta) < 0 else (2, 3, 4)
            for K in [mp.mpf(10)**e for e in exps]:
                k = kfun(K)
                om0 = om0fun()
                n = mp.matrix([K**mp.mpf(-0.5) * nu, 0])
                omh = M0inv * n
                w0 = [K * (om0[0] + omh[0]), K * (om0[1] + omh[1])]
                try:
                    w, res = solve(ychart, k, w0)
                except Exception as e:
                    print(f"      K = 1e{int(mp.log10(K))}: no convergence ({str(e)[:40]})")
                    continue
                w2pred = K * om0[1] + mp.sqrt(K) * beta
                dev = abs(w[1] - w2pred) / mp.sqrt(K)
                print(f"      K = 1e{int(mp.log10(K))}: Re w2/K^(1/2) = "
                      f"{mp.nstr(mp.re(w[1]) / mp.sqrt(K), 7):>11s}, "
                      f"|w2 - w2_pred|/K^(1/2) = {mp.nstr(dev, 3):>9s}, "
                      f"|u2| = {mp.nstr(abs(mp.exp(w[1])), 3):>9s}, "
                      f"Re w1/K = {mp.nstr(mp.re(w[0]) / K, 6)}, residual = {mp.nstr(res, 2)}")

print()
print("=" * 100)
print("Part 2: interior contact of multiplicity 2 at cone(e1, e3) (Lemma EM)")
print("=" * 100)
for t4 in [mp.mpf('0.4'), mp.mpf('1.3')]:
    t2 = mp.sqrt(1 + t4**2)
    found = False
    for sgn in (1, -1):
        for sg4 in (1, -1):
            zp = [sgn * 1j * t2, mp.mpf(-1), sg4 * 1j * t4]
            if mp.re(L(zp)) < 0:
                found = True
                break
        if found:
            break
    if not found:
        print("no sign choice with Re L < 0")
        continue
    th2, th4 = sgn * t2 / (2 * mp.pi), sg4 * t4 / (2 * mp.pi)
    print(f"\ncontact z' = ({mp.nstr(zp[0], 5)}, -1, {mp.nstr(zp[2], 5)}), "
          f"Re omega0 = ({mp.nstr(mp.re(L(zp)), 5)}, -1)")
    for j in (0, 1):
        print(f"  root {j}:")
        for K in [mp.mpf(10)**e for e in (2, 3, 4, 5, 6, 7)]:
            k = [0, mp.nint(K * th2), 0, mp.nint(K * th4)]
            tK2, tK4 = 2 * mp.pi * k[1] / K, 2 * mp.pi * k[3] / K
            om2 = -mp.sqrt(tK2**2 - tK4**2)
            zpK = [1j * tK2, om2, 1j * tK4]
            om1 = L(zpK)
            zetaK = [om1] + zpK
            a = G1(zetaK, deg=3)
            phiK = 2 * om2  # dN1(e3) = dQ/dy3 at zeta = 2 y3
            M0 = mp.matrix([[0, phiK], [1, -lam[1]]])
            nu = mp.sqrt(-a) * (1 if j == 0 else -1)
            omh = M0**-1 * mp.matrix([K**mp.mpf(-0.5) * nu, 0])
            w0 = [K * (om1 + omh[0]), K * (om2 + omh[1])]
            w, res = solve(y_e3, k, w0)
            dist = mp.sqrt(abs(w[0] / K - om1)**2 + abs(w[1] / K - om2)**2)
            pred = mp.sqrt(abs(omh[0])**2 + abs(omh[1])**2)
            print(f"    K = 1e{int(mp.log10(K))}: K^(1/2) |omega_K - omega0(theta_K)| = "
                  f"{mp.nstr(dist * mp.sqrt(K), 7):>10s} (predicted "
                  f"{mp.nstr(pred * mp.sqrt(K), 7)}), Re omega_K = "
                  f"({mp.nstr(mp.re(w[0] / K), 5)}, {mp.nstr(mp.re(w[1] / K), 5)}), "
                  f"residual = {mp.nstr(res, 2)}")
