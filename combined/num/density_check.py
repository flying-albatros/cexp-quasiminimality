"""Numerical check of Theorem Z_m (combined/DENSITY_EM.md): Zariski density at a 2-dimensional end.

Setting (n = 4, m = 2).
  W = {a.s = 1, b.s = 1} in (C^*)^4 (a linear space, hence schoen), random a, b.
  End sigma = cone(e1, e1+e2): s1, s2 -> 0 with s1/s2 -> 0.  Toric coordinates s1 = u1*u2, s2 = u2,
  (s3, s4) = tau, and near the end tau = g(u) = M^{-1}(1 - a1 u1 u2 - a2 u2, 1 - b1 u1 u2 - b2 u2).
  Exponential family on W:  y(w, k) = V w + E log g(e^w) + 2 pi i E k,  V = [e1, e1+e2], E = [e3, e4].
  Algebraic approximants:   y~(w, k) = V w + E log g(0) + 2 pi i E k.

  X = {Phi1 = x1, Phi2 = x2}, Phi2 a random quadric, and
    "face"    (X free):     Phi1 = (y1 - 2 y2) * L(y) + l(y) + c0   (L, l random linear forms),
    "control" (X not free): Phi1 = y1 - 2 y2 - c1.
  In both cases every contact on the component {zeta1 = 2 zeta2} of the cone at infinity has
  Re omega0 on the ray (1, 1): the end coordinates u1, u2 have the same exponential rate.  This is
  the "face case" of Theorem Z_m, where the leading terms of a polynomial can tie, and the ratio
  r := s1/s2^2 = u1/u2 = exp(y1 - 2 y2) is the only new quantity at leading order.

Checks.
  1. Exponential points exist at the lattice points k of a sector, and |w(k) - w~(k)| decays like
     |u(k)| = exp(-c|k|) (Lemma 2 of the note).
  2. Rank test.  For the exponential points y(k) (76 lattice points of the sector), form the matrix
     with columns r^i * y^a (i <= e, |a| <= d).  If the points satisfy no relation
     sum_i A_i(y) r^i = 0 with deg A_i <= d other than those forced by X, its rank is (e+1)*h_X(d),
     where h_X(d) is the dimension of the degree-<=d part of C[y]/I(X).
     face:    h_X = 5, 13, 25 (complete intersection of two quadrics); predicted full rank.
     control: r = exp(c1) is constant on the exponential points, so the rank is h_X(d) = 4, 9, 16.
     Singular values below the working precision are counted as zero; the face case is repeated
     at a higher precision to show that the small kept singular values are genuine.
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np


def setup(case, seed=7):
    rng = np.random.default_rng(seed)
    cplx = lambda: complex(rng.normal(), rng.normal())
    P = {}
    P["a"] = [cplx() for _ in range(4)]
    P["b"] = [cplx() for _ in range(4)]
    P["L"] = [cplx() for _ in range(4)]
    P["l"] = [cplx() for _ in range(4)]
    P["c0"] = cplx()
    Q = np.array([[cplx() for _ in range(4)] for _ in range(4)])
    P["Q"] = (Q + Q.T)/2
    P["q"] = [cplx() for _ in range(4)]
    P["q0"] = cplx()
    P["x"] = (cplx(), cplx())
    P["c1"] = cplx()
    P["case"] = case
    return P


def make(P):
    a, b, Q = P["a"], P["b"], P["Q"]
    Minv = mp.matrix([[a[2], a[3]], [b[2], b[3]]])**-1

    def g(u1, u2):
        t = Minv*mp.matrix([1 - a[0]*u1*u2 - a[1]*u2, 1 - b[0]*u1*u2 - b[1]*u2])
        return t[0], t[1]

    tau_p = g(0, 0)
    alpha = (mp.log(tau_p[0]), mp.log(tau_p[1]))
    quad = lambda y: sum(Q[i, j]*y[i]*y[j] for i in range(4) for j in range(4))

    def Phi(y):
        if P["case"] == "face":
            f1 = (y[0] - 2*y[1])*sum(P["L"][i]*y[i] for i in range(4)) \
                 + sum(P["l"][i]*y[i] for i in range(4)) + P["c0"]
        else:
            f1 = y[0] - 2*y[1] - P["c1"]
        f2 = quad(y) + sum(P["q"][i]*y[i] for i in range(4)) + P["q0"]
        return [f1 - P["x"][0], f2 - P["x"][1]]

    def y_alg(w, k):
        return [w[0] + w[1], w[1], alpha[0] + 2j*mp.pi*k[0], alpha[1] + 2j*mp.pi*k[1]]

    def y_exp(w, k):
        t1, t2 = g(mp.exp(w[0]), mp.exp(w[1]))
        return [w[0] + w[1], w[1], mp.log(t1) + 2j*mp.pi*k[0], mp.log(t2) + 2j*mp.pi*k[1]]

    def leading_root(k):
        # component w1 = w2 = om of the leading system: Phi2_top(om*(2,1,0,0) + 2 pi i (0,0,k1,k2)) = 0
        p = [2, 1, 0, 0]
        z0 = [0, 0, 2j*mp.pi*k[0], 2j*mp.pi*k[1]]
        A = quad(p)
        B = 2*sum(Q[i, j]*p[i]*z0[j] for i in range(4) for j in range(4))
        C = quad(z0)
        disc = mp.sqrt(B*B - 4*A*C)
        om = min([(-B + disc)/(2*A), (-B - disc)/(2*A)], key=lambda z: mp.re(z))
        return (om, om)

    def solve(fam, w0, k):
        F = lambda w1, w2: Phi(fam([w1, w2], k))
        r = mp.findroot(F, [w0[0], w0[1]], tol=mp.mpf(10)**(-mp.mp.dps + 5), maxsteps=100)
        return (r[0], r[1])

    return Phi, y_alg, y_exp, leading_root, solve


def exponential_points(P, Rmax=15):
    Phi, y_alg, y_exp, leading_root, solve = make(P)
    pts = [(k1, k2) for k1 in range(-Rmax, Rmax + 1) for k2 in range(-Rmax, Rmax + 1)
           if 2 <= math.hypot(k1, k2) <= Rmax and 245 <= math.degrees(math.atan2(k2, k1)) % 360 <= 285]
    data = []
    for k in pts:
        wt = solve(y_alg, leading_root(k), k)
        w = solve(y_exp, wt, k)
        y = y_exp(w, k)
        assert max(abs(v) for v in Phi(y)) < mp.mpf(10)**(-mp.mp.dps//2)
        data.append((y, mp.exp(y[0] - 2*y[1])))
    return pts, data


def check1(P):
    Phi, y_alg, y_exp, leading_root, solve = make(P)
    print(f"[1] case={P['case']}: exponential points along the ray of angle 265 degrees")
    for R in [1, 2, 3, 4, 5, 6, 8]:
        k = (round(R*math.cos(math.radians(265))), round(R*math.sin(math.radians(265))))
        om = leading_root(k)
        wt = solve(y_alg, om, k)
        w = solve(y_exp, wt, k)
        y = y_exp(w, k)
        s = [mp.exp(v) for v in y]
        res = max([abs(v) for v in Phi(y)] + [abs(sum(P["a"][i]*s[i] for i in range(4)) - 1),
                                               abs(sum(P["b"][i]*s[i] for i in range(4)) - 1)])
        print(f"    k={str(k):9s} Re omega0={float(mp.re(om[0])):7.2f}  |u2|={float(abs(mp.exp(w[1]))):.1e}"
              f"  |w - w~|={float(abs(w[0] - wt[0]) + abs(w[1] - wt[1])):.1e}  residual={float(res):.0e}"
              f"  r = s1/s2^2 = {complex(s[0]/s[1]**2):.6f}")


def svals(rows):
    A = mp.matrix(rows)
    for j in range(A.cols):
        mx = max(abs(A[i, j]) for i in range(A.rows))
        for i in range(A.rows):
            A[i, j] /= mx
    return sorted([float(abs(s)) for s in mp.svd_c(A, compute_uv=False)], reverse=True)


def check2(P, combos, floor):
    pts, data = exponential_points(P)
    hX = {"face": {1: 5, 2: 13, 3: 25}, "control": {1: 4, 2: 9, 3: 16}}[P["case"]]
    print(f"[2] case={P['case']} at {mp.mp.dps} digits: {len(data)} exponential points")
    monos = lambda d: [a for a in itertools.product(range(d + 1), repeat=4) if sum(a) <= d]
    for d, e in combos:
        cols = monos(d)
        rows = []
        for (y, r) in data:
            ym = [mp.fprod([y[i]**a[i] for i in range(4)]) for a in cols]
            rows.append([r**i*v for i in range(e + 1) for v in ym])
        s = svals(rows)
        rank = sum(1 for v in s if v > floor)
        kept = s[rank - 1]
        dropped = f"{s[rank]:.1e}" if rank < len(s) else "none"
        print(f"    y-degree <= {d}, r-degree <= {e}: {len(cols)*(e+1):2d} columns, rank {rank:2d}"
              f"  [if no relation: {(e+1)*hX[d]}; if r constant: {hX[d]}]"
              f"  smallest kept sv {kept:.1e}, largest dropped sv {dropped}")


if __name__ == "__main__":
    combos = [(1, 1), (2, 1), (1, 2), (2, 2), (3, 1)]
    mp.mp.dps = 50
    for case in ["face", "control"]:
        check1(setup(case))
    for case in ["face", "control"]:
        check2(setup(case), combos, 1e-30)
    mp.mp.dps = 90
    check2(setup("face"), [(2, 2), (3, 1)], 1e-60)
