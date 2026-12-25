"""Numerical check of the Face-Kronecker theorem (combined/FACE_KRONECKER.md, Theorem FK):
exponential points from a contact on a wall (a ray) of Trop(W), which Theorem E_m does not use.

n = 4, W = {a.s = 1, b.s = 1} (dim 2), X = {Phi1 = x1, Phi2 = x2} (dim k = 2), random quadrics.
Wall tau = ray(e4) (s4 -> 0 alone).  V_tau = [e4], E_tau = [e1, e2, e3].  Boundary curve
Gamma = W-bar cap O_tau = {a1 s1 + a2 s2 + a3 s3 = 1, b1 s1 + b2 s2 + b3 s3 = 1}, a line in (C^*)^3.
Contact: zeta0 = (2 pi i theta0, omega0) with Phi_top(zeta0) = 0, Re omega0 < 0 (one real ray).
Next order: L = DPhi_top(zeta0) (2x4), ell with ell.L.V_tau = 0, lambda = ell.L.E_tau (1x3),
c' = ell.(Phi_{d-1}(zeta0) part).  Equation on Gamma: lambda.log(gamma) + c' + 2 pi i lambda.kappa = 0.
Euler: lambda.theta0 = 0, so only lambda.kappa matters.  Dense case: theta0 irrational direction.
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 40
rng = np.random.default_rng(11)
cplx = lambda: complex(rng.normal(), rng.normal())
a = [cplx() for _ in range(4)]
b = [cplx() for _ in range(4)]
Q1 = np.array([[cplx() for _ in range(4)] for _ in range(4)]); Q1 = (Q1 + Q1.T)/2
Q2 = np.array([[cplx() for _ in range(4)] for _ in range(4)]); Q2 = (Q2 + Q2.T)/2
l1 = [cplx() for _ in range(4)]; l2 = [cplx() for _ in range(4)]
x = (cplx(), cplx())
Qs, ls = [Q1, Q2], [l1, l2]
quad = lambda Q, y: sum(Q[i, j]*y[i]*y[j] for i in range(4) for j in range(4))


def F(y):
    s = [mp.exp(t) for t in y]
    return [quad(Q1, y) + sum(l1[i]*y[i] for i in range(4)) - x[0],
            quad(Q2, y) + sum(l2[i]*y[i] for i in range(4)) - x[1],
            sum(a[i]*s[i] for i in range(4)) - 1,
            sum(b[i]*s[i] for i in range(4)) - 1]


def contact():
    """Solve Phi_top(2 pi i th1, 2 pi i th2, 2 pi i th3, om) = 0 with th real, Re om < 0, |th| = 1.
    Unknowns: th (3 real, normalised), om (complex): 4 real equations, 4 real unknowns (after
    normalisation th3 = 1 - ... ). Use parametrisation th = (cos p cos q, cos p sin q, sin p)."""
    best = []
    for _ in range(400):
        p, q = rng.uniform(-1.5, 1.5), rng.uniform(-3.1, 3.1)
        om = complex(rng.normal(), rng.normal())*4
        def G(pp, qq, omr, omi):
            th = [mp.cos(pp)*mp.cos(qq), mp.cos(pp)*mp.sin(qq), mp.sin(pp)]
            z = [2j*mp.pi*th[0], 2j*mp.pi*th[1], 2j*mp.pi*th[2], mp.mpc(omr, omi)]
            v1, v2 = quad(Q1, z), quad(Q2, z)
            return [mp.re(v1), mp.im(v1), mp.re(v2), mp.im(v2)]
        try:
            r = mp.findroot(G, [p, q, om.real, om.imag], tol=1e-30, maxsteps=60)
        except Exception:
            continue
        pp, qq, omr, omi = [r[i] for i in range(4)]
        if omr < -0.05:
            th = [mp.cos(pp)*mp.cos(qq), mp.cos(pp)*mp.sin(qq), mp.sin(pp)]
            best.append((th, mp.mpc(omr, omi)))
            break
    return best[0]


if __name__ == "__main__":
    th0, om0 = contact()
    zeta0 = [2j*mp.pi*th0[0], 2j*mp.pi*th0[1], 2j*mp.pi*th0[2], om0]
    print("theta0 =", [float(t) for t in th0], " omega0 =", complex(om0))
    # L = DPhi_top(zeta0)
    L = mp.matrix(2, 4)
    for j in range(2):
        for i in range(4):
            L[j, i] = 2*sum(Qs[j][i, l]*zeta0[l] for l in range(4))
    LV = [L[0, 3], L[1, 3]]
    ell = [LV[1], -LV[0]]   # ell . L V = 0
    lam = [ell[0]*L[0, i] + ell[1]*L[1, i] for i in range(3)]
    cvec = [sum(ls[j][i]*zeta0[i] for i in range(4)) for j in range(2)]   # Phi_{d-1}(zeta0) = linear part
    cp = ell[0]*cvec[0] + ell[1]*cvec[1]
    print("Euler check lambda.theta0 =", complex(sum(lam[i]*th0[i] for i in range(3))))
    # boundary line Gamma: parametrise by s3 = g: solve a1 s1 + a2 s2 = 1 - a3 g, b1 s1 + b2 s2 = 1 - b3 g
    M = mp.matrix([[a[0], a[1]], [b[0], b[1]]]); Mi = M**-1
    def gamma(g):
        v = Mi*mp.matrix([1 - a[2]*g, 1 - b[2]*g])
        return [v[0], v[1], g]
    h = lambda g: sum(lam[i]*mp.log(gamma(g)[i]) for i in range(3))
    g0 = mp.mpc(0.3, 0.2)
    dh = mp.diff(h, g0)
    print("h(g0) =", complex(h(g0)), " h'(g0) =", complex(dh))
    gstar = -(h(g0) + cp)/(2j*mp.pi)    # need lambda.kappa ~ gstar
    print("target lambda.kappa =", complex(gstar))
    for K in [20, 40, 80, 160, 320, 640]:
        center = [K*th0[i] for i in range(3)]
        bestk, bestd = None, 1e9
        R = 9
        c0 = [int(mp.nint(t)) for t in center]
        for d in itertools.product(range(-R, R + 1), repeat=3):
            k = [c0[i] + d[i] for i in range(3)]
            dist = abs(sum(lam[i]*k[i] for i in range(3)) - gstar)
            if dist < bestd:
                bestd, bestk = dist, k
        k = bestk
        # solve the 1-dim equation for g exactly at this k, then w-hat from the range equation
        hk = lambda g: h(g) + cp + 2j*mp.pi*sum(lam[i]*k[i] for i in range(3))
        g = mp.findroot(hk, g0)
        gam = gamma(g)
        dhat = [k[i] - K*th0[i] for i in range(3)]
        rhs = [sum(L[j, i]*(mp.log(gam[i]) + 2j*mp.pi*dhat[i]) for i in range(3)) + cvec[j] for j in range(2)]
        what = -(LV[0].conjugate()*rhs[0] + LV[1].conjugate()*rhs[1])/(abs(LV[0])**2 + abs(LV[1])**2)
        y0 = [mp.log(gam[0]) + 2j*mp.pi*k[0], mp.log(gam[1]) + 2j*mp.pi*k[1], mp.log(gam[2]) + 2j*mp.pi*k[2],
              K*om0 + what]
        try:
            y = mp.findroot(lambda p, q, r, s: F([p, q, r, s]), y0, tol=mp.mpf(10)**-35, maxsteps=80)
        except Exception as ex:
            print(f"K={K}: |lam.k - target|={float(bestd):.2e}  Newton failed ({type(ex).__name__})"); continue
        y = [y[i] for i in range(4)]
        res = max(abs(t) for t in F(y))
        print(f"K={K:4d}: kappa={k}, |kappa - K theta0| = {float(mp.norm(mp.matrix(dhat))):5.2f}, |g - g0| = {float(abs(g - g0)):.3f};"
              f"  residual {float(res):.0e};  |y - y_pred| = {float(max(abs(y[i]-y0[i]) for i in range(4))):.2e};"
              f"  Re y = ({', '.join(f'{float(mp.re(t)):.2f}' for t in y)});"
              f"  |y/K - zeta0| = {float(max(abs(y[i]/K - zeta0[i]) for i in range(4))):.2e}")
