"""Numerical check of the K-adic End-Rouche theorem (combined/FIBRE_FAN.md, Theorem KGER).

A non-product V in C^4 x (C^*)^4 with two-dimensional fibres:
    V = {Phi1 = x1, Phi2 = x2, G3 = 0, G4 = 0},  Phi1, Phi2 random quadrics,
    G3 = y3*s1 + s2 + a3*s3 + a4*s4 - 1,
    G4 = b1*s1 + y4*s2 + b3*s3 + s4 - 1.
For fixed y the fibre V_y is a 2-plane in the torus; its tropical fan Sigma is the Bergman fan with
flag cones cone(e_i, e_i + e_j) (s_i, s_j -> 0, s_i << s_j).  The fibre coefficients y3, y4 have
y-degree 1, the others degree 0.  At some ends this forces the boundary coordinates to drift like
powers of K, which the bounded ansatz of GER cannot see.

End A: sigma = cone(e3, e3+e4), tau = (s1, s2).  The initial fibre system y3*tau1 + tau2 = 1,
  b1*tau1 + y4*tau2 = 1 has its solution of size 1/K.  GER's leading system zeta3*tau1 = zeta4*tau2 = 0
  has no solution in the torus.  K-adic weights v = (-1, -1): leading system
  zeta3*t1 = 1, zeta4*t2 = 1, so tau ~ (1/(K zeta3), 1/(K zeta4)).
End B: sigma = cone(e1, e1+e3), tau = (s2, s4).  Initial system tau1 + a4*tau2 = 1,
  y4*tau1 + tau2 = 1, solution tau1 ~ 1/K: v = (-1, 0), leading system a4*t2 = 1,
  zeta4*t1 + t2 = 1.

For each end: find theta in Z^4 and a root omega0 of Phi_top(V omega + 2 pi i theta) = 0 with
Re omega0 < 0, start Newton at the K-adic prediction
    y = K*zeta0 + (log K)*E v + E log t0,
and report the residual, Re y against -log K, and the convergence of the rescaled boundary coordinates.
"""
import math

import mpmath as mp
import numpy as np

mp.mp.dps = 40
rng = np.random.default_rng(3)
cplx = lambda: complex(rng.normal(), rng.normal())
a3, a4, b1, b3 = cplx(), cplx(), cplx(), cplx()
Q1 = np.array([[cplx() for _ in range(4)] for _ in range(4)]); Q1 = (Q1 + Q1.T)/2
Q2 = np.array([[cplx() for _ in range(4)] for _ in range(4)]); Q2 = (Q2 + Q2.T)/2
l1 = [cplx() for _ in range(4)]; l2 = [cplx() for _ in range(4)]
x = (cplx(), cplx())
quad = lambda Q, y: sum(Q[i, j]*y[i]*y[j] for i in range(4) for j in range(4))


def F(y):
    s = [mp.exp(t) for t in y]
    return [quad(Q1, y) + sum(l1[i]*y[i] for i in range(4)) - x[0],
            quad(Q2, y) + sum(l2[i]*y[i] for i in range(4)) - x[1],
            y[2]*s[0] + s[1] + a3*s[2] + a4*s[3] - 1,
            b1*s[0] + y[3]*s[1] + b3*s[2] + s[3] - 1]


ENDS = {
    # name: (V columns, E columns, v, leading tau-solution as a function of zeta, description)
    "A: cone(e3, e3+e4)": ([2, (2, 3)], [0, 1], (-1, -1), lambda z: (1/z[2], 1/z[3])),
    "B: cone(e1, e1+e3)": ([0, (0, 2)], [1, 3], (-1, 0), lambda z: ((1 - 1/a4)/z[3], 1/a4)),
}


def vec(col):
    e = [0, 0, 0, 0]
    for c in (col if isinstance(col, tuple) else (col,)):
        e[c] += 1
    return e


def run(name, Vcols, Ecols, v, tlead):
    V = [vec(c) for c in Vcols]
    E = [vec(c) for c in Ecols]
    zeta = lambda w, th: [w[0]*V[0][i] + w[1]*V[1][i] + 2j*mp.pi*th[i] for i in range(4)]
    found = None
    for th in [(0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, -1, 0, 0),
               (-1, 2, 0, 0), (0, 1, 1, 0), (1, 0, 0, 1), (0, 1, 0, 1), (1, 0, 1, 0), (0, 0, 1, 1)]:
        f = lambda w1, w2: [quad(Q1, zeta([w1, w2], th)), quad(Q2, zeta([w1, w2], th))]
        for _ in range(60):
            st = [mp.mpc(*rng.normal(size=2))*5, mp.mpc(*rng.normal(size=2))*5]
            try:
                r = mp.findroot(f, st, tol=1e-30, maxsteps=60)
            except Exception:
                continue
            if mp.re(r[0]) < -0.05 and mp.re(r[1]) < -0.05:
                try:
                    t_try = tlead(zeta((r[0], r[1]), th))
                except ZeroDivisionError:
                    continue
                if min(abs(t) for t in t_try) > 1e-12:
                    found = (th, (r[0], r[1]))
                    break
        if found:
            break
    th, w0 = found
    z0 = zeta(w0, th)
    t0 = tlead(z0)
    print(f"End {name}: theta = {th}, omega0 = ({complex(w0[0]):.3f}, {complex(w0[1]):.3f}), v = {v}")
    for K in [4, 8, 16, 32, 64, 128]:
        shift = [mp.log(K)*sum(E[l][i]*v[l] for l in range(2)) + sum(E[l][i]*mp.log(t0[l]) for l in range(2))
                 for i in range(4)]
        y0 = [K*z0[i] + shift[i] for i in range(4)]
        y = mp.findroot(lambda p, q, r, s: F([p, q, r, s]), y0, tol=mp.mpf(10)**-35, maxsteps=80)
        y = [y[i] for i in range(4)]
        res = max(abs(t) for t in F(y))
        s = [mp.exp(t) for t in y]
        tau = [mp.fprod([s[i]**E[l][i] for i in range(4)]) for l in range(2)]
        resc = [tau[l]/(mp.mpf(K)**v[l]*t0[l]) for l in range(2)]
        dev = max(abs(y[i]/K - z0[i]) for i in range(4))
        print(f"   K={K:4d}: residual {float(res):.0e};  Re y = ({', '.join(f'{float(mp.re(t)):8.2f}' for t in y)});"
              f"  -log K = {-math.log(K):6.3f};  tau/(K^v t0) = ({complex(resc[0]):.4f}, {complex(resc[1]):.4f});"
              f"  |y/K - zeta0| = {float(dev):.1e}")


if __name__ == "__main__":
    for name, (Vc, Ec, v, tl) in ENDS.items():
        run(name, Vc, Ec, v, tl)
