"""Numerical check of Corollary FK2 (combined/FACE_KRONECKER.md): a RATIONAL contact ray on a face of
codimension r = 2, where Corollary FK' (dense case) does not apply.

n = 6.  W = {A s = 1} in (C^*)^6, A a random complex 3x6 matrix: a linear space of dimension m = 3,
hence schoen.  X = {Phi_j = x_j, j = 1, 2, 3}, three quadrics in C^6 (k = 3).
Face tau = ray(e6) (s6 -> 0 alone), of dimension 1 = m - r, so r = 2.  V_tau = [e6],
E_tau = [e1..e5].  Boundary variety Gamma = {A' s' = 1} in (C^*)^5 (A' = first five columns), a
plane: dimension r = 2.

The contact.  theta0 in Z^5 is chosen rational and primitive, omega0 with Re omega0 < 0, and the
quadrics are adjusted so that zeta0 = (2 pi i theta0, omega0) lies on C = Z(Phi_top).  The contact
set at tau has dimension k - r = 1: the rational ray through zeta0.  So ker Lambda = R theta0 is
rational, H = closure(Lambda Z^5) is a lattice in C^2 (not dense), and FK' does not apply.
Lambda has real rank 4 = 2r, so FK2 does.

The construction (proof of FK2).
* The end rho = cone(e1, e1+e2) of Gamma (s1, s2 -> 0, s1 << s2) is regular, with
  log gamma = V_rho w + E_rho log g_rho(e^w).
* Pick kappa* in Z^5 such that w* = (Lambda V_rho)^{-1}(-2 pi i Lambda kappa* - b) lies deep in
  the end (Re w* <= -R).  Solve h(w) = -2 pi i Lambda kappa* on Gamma near w*.
* For each K put kappa = K theta0 + kappa*.  Then Lambda kappa = Lambda kappa* exactly, by Euler.
  Get w-hat from the range equation, and run Newton on the full system of 6 equations.
"""
import itertools

import mpmath as mp
import numpy as np

mp.mp.dps = 40
rng = np.random.default_rng(5)
cplx = lambda: complex(rng.normal(), rng.normal())
n = 6
A = [[cplx() for _ in range(n)] for _ in range(3)]
theta0 = [1, -2, 1, 3, -1]
omega0 = mp.mpc(-1.0, 2.0)
zeta0 = [2j*mp.pi*t for t in theta0] + [omega0]

M = np.array([[cplx() for _ in range(n)] for _ in range(n)]); M = (M + M.T)/2
Qs = []
for j in range(3):
    Q = np.array([[cplx() for _ in range(n)] for _ in range(n)]); Q = (Q + Q.T)/2
    qz = sum(Q[a, b]*zeta0[a]*zeta0[b] for a in range(n) for b in range(n))
    mz = sum(M[a, b]*zeta0[a]*zeta0[b] for a in range(n) for b in range(n))
    Qs.append([[mp.mpc(Q[a, b]) - qz/mz*mp.mpc(M[a, b]) for b in range(n)] for a in range(n)])
ls = [[cplx() for _ in range(n)] for _ in range(3)]
xs = [cplx() for _ in range(3)]
quad = lambda Q, y: mp.fsum(Q[a][b]*y[a]*y[b] for a in range(n) for b in range(n))


def F(y):
    s = [mp.exp(t) for t in y]
    return [quad(Qs[j], y) + mp.fsum(ls[j][i]*y[i] for i in range(n)) - xs[j] for j in range(3)] + \
           [mp.fsum(A[j][i]*s[i] for i in range(n)) - 1 for j in range(3)]


if __name__ == "__main__":
    print("Phi_top(zeta0) =", [complex(quad(Qs[j], zeta0)) for j in range(3)])
    L = mp.matrix(3, n)
    for j in range(3):
        for i in range(n):
            L[j, i] = 2*mp.fsum(Qs[j][i][b]*zeta0[b] for b in range(n))
    LV = mp.matrix([L[j, 5] for j in range(3)])
    # ell: 2x3 with ell . LV = 0 (rows orthogonal to LV in the bilinear sense)
    e1 = mp.matrix([LV[1], -LV[0], 0])
    e2 = mp.matrix([LV[2], 0, -LV[0]])
    ell = [e1, e2]
    Lam = mp.matrix(2, 5)
    for r in range(2):
        for i in range(5):
            Lam[r, i] = mp.fsum(ell[r][j]*L[j, i] for j in range(3))
    cvec = [mp.fsum(ls[j][i]*zeta0[i] for i in range(n)) for j in range(3)]
    cp = [mp.fsum(ell[r][j]*cvec[j] for j in range(3)) for r in range(2)]
    print("Euler check |Lambda theta0| =", float(mp.norm(Lam*mp.matrix(theta0))))
    RL = np.array([[float(mp.re(Lam[r, i])) for i in range(5)] for r in range(2)] +
                  [[float(mp.im(Lam[r, i])) for i in range(5)] for r in range(2)])
    print("real rank of Lambda:", np.linalg.matrix_rank(RL), "(2r = 4)")
    # end rho = cone(e1, e1+e2) of Gamma
    A3 = mp.matrix([[A[j][i] for i in range(2, 5)] for j in range(3)])
    A3i = A3**-1

    def g_rho(z1, z2):
        v = A3i*mp.matrix([1 - A[j][0]*z1*z2 - A[j][1]*z2 for j in range(3)])
        return [v[0], v[1], v[2]]

    def loggamma(w):
        g = g_rho(mp.exp(w[0]), mp.exp(w[1]))
        return [w[0] + w[1], w[1]] + [mp.log(t) for t in g]

    def h(w):
        lg = loggamma(w)
        return [mp.fsum(Lam[r, i]*lg[i] for i in range(5)) + cp[r] for r in range(2)]

    LVr = mp.matrix([[Lam[r, 0], Lam[r, 0] + Lam[r, 1]] for r in range(2)])
    print("|det(Lambda V_rho)| =", float(abs(mp.det(LVr))))
    lg0 = [mp.log(t) for t in g_rho(0, 0)]
    b = [mp.fsum(Lam[r, 2 + i]*lg0[i] for i in range(3)) + cp[r] for r in range(2)]
    # choose kappa* so that w* sits just inside the end region (Re w* <= -R) with |w*| and |kappa*|
    # small: the next-order shift eta must stay bounded and small for the K-expansion to be accurate
    R = 4
    best = None
    LVri = LVr**-1
    for kk in itertools.product(range(-4, 5), repeat=5):
        z = [-2j*mp.pi*mp.fsum(Lam[r, i]*kk[i] for i in range(5)) for r in range(2)]
        wst = LVri*mp.matrix([z[0] - b[0], z[1] - b[1]])
        if max(mp.re(wst[0]), mp.re(wst[1])) > -R:
            continue
        score = abs(wst[0] + R + 1) + abs(wst[1] + R + 1) + 0.5*sum(abs(t) for t in kk)
        if best is None or score < best[0]:
            best = (score, kk, z, wst)
    _, kstar, zstar, wst = best
    w = mp.findroot(lambda a, c: [h([a, c])[0] - zstar[0], h([a, c])[1] - zstar[1]], [wst[0], wst[1]])
    print(f"kappa* = {kstar},  Re w* = ({float(mp.re(wst[0])):.2f}, {float(mp.re(wst[1])):.2f}),"
          f"  |w - w*| = {float(abs(w[0]-wst[0]) + abs(w[1]-wst[1])):.1e}")
    lg = loggamma([w[0], w[1]])
    for K in [20, 80, 320, 1280, 5120, 20480]:
        kappa = [K*theta0[i] + kstar[i] for i in range(5)]
        rhs = [mp.fsum(L[j, i]*(lg[i] + 2j*mp.pi*kstar[i]) for i in range(5)) + cvec[j] for j in range(3)]
        num = mp.fsum(mp.conj(LV[j])*rhs[j] for j in range(3))
        den = mp.fsum(abs(LV[j])**2 for j in range(3))
        what = -num/den
        y0 = [lg[i] + 2j*mp.pi*kappa[i] for i in range(5)] + [K*omega0 + what]
        try:
            y = mp.findroot(lambda *v: F(list(v)), y0, tol=mp.mpf(10)**-35, maxsteps=80)
        except Exception as ex:
            print(f"K={K}: Newton failed ({type(ex).__name__})"); continue
        y = [y[i] for i in range(n)]
        res = max(abs(t) for t in F(y))
        dev = max(abs(y[i]/K - zeta0[i]) for i in range(n))
        print(f"K={K:4d}: residual {float(res):.0e};  |y - y_pred| = {float(max(abs(y[i]-y0[i]) for i in range(n))):.2e};"
              f"  Re y = ({', '.join(f'{float(mp.re(t)):.2f}' for t in y)});  |y/K - zeta0| = {float(dev):.2e}")
