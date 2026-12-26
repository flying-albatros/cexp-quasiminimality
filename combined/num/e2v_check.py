"""Numerical check of Theorem E2_V (combined/SURFACE_FIBRES.md, section 3).

Theorem E2_V is Lemma E2 of PRODUCTS_SURFACE.md section 2a for a non-product V, with the fibre fan
Sigma in place of Trop(W) and the K-adic End-Rouche theorem KGER (FIBRE_FAN.md section 3) in place of
Theorem E_m.  Pushing the direction off a smooth real point xi0 of C moves the contact 2 pi i xi0
into a maximal cone of Sigma, and KGER, with its K-adic weights, gives exponential points there.

The example (n = 4, surface fibres).
* X = {Phi1 = x1, Phi2 = x2}, Phi_i = F_i + l_i.y with
      F1 = y1 (r.y) + Q1(y2, y3, y4),  r = (0, 0.3, 1, -2)   (real),
      F2 = y1 (a.y) + Q2(y2, y3, y4),  a = (0, 1, i, 0)      (not real),
  Q1, Q2 random complex quadratic forms.  xi0 = e1 is a smooth real point of C = Z(F1, F2), with
  rows L = (r; a), and R(xi0) = (row space) cap R^4 = R r.
* Fibres (as in FIBRE_FAN.md section 2): G3 = y3 s1 + s2 + a3 s3 + a4 s4 - 1,
  G4 = b1 s1 + y4 s2 + b3 s3 + s4 - 1.  The fibre over y is an affine plane, and Sigma is the
  Bergman fan with flag cones cone(e_i, e_i + e_j).
* End sigma = cone(e3, e3 + e4), V = (e3 | e3 + e4), E = (e1 | e2), tau = (s1, s2).
  - Sign condition: (r.v1)(r.v2) = (1)(1 - 2) = -1 < 0.
  - GER's leading system (top y-degree parts of the initial forms) is zeta3 tau1 = zeta4 tau2 = 0,
    with no solution in the torus.  So the GER form of Lemma E2 (GENERAL_V.md section 5a) does not
    apply at this end.  With K-adic weights v = (-1, -1) the leading system is
    zeta3 t1 = 1, zeta4 t2 = 1, which is non-degenerate (TRI*).

What is checked.
(1) R(xi0) = R r, and the image of Im M, M = (L V)^{-1} L, is the line orthogonal to (r.v1, r.v2).
(2) A direction eta with Im(M) eta in the open negative quadrant, a rational theta = (integer
    vector)/N equal to xi0 + eps*eta, and the isolated root omega0 of F(V omega + 2 pi i theta) = 0,
    continued from omega = 0 at xi0 along the segment from xi0 to theta, with Re omega < 0 along
    the whole path.
(3) For K = N*k, Newton's method from the KGER prediction
        y = K zeta0 + (log K) E v + E log t0,   zeta0 = V omega0 + 2 pi i theta,
    converges to an exponential point of V.  Reported: the residual, |y/K - zeta0| (it decays like
    log K / K), tau / (K^v t0) -> 1, and Re y.
(4) Control: at sigma' = cone(e2, e2 + e3), where r.v1' = 0.3 and r.v2' = 1.3 have the same sign,
    (r.V') Im(M') = 0, so the first-order Re omega satisfies 0.3 Re omega1 + 1.3 Re omega2 = 0 for
    every eta and never lies in the open negative quadrant.  Exact roots for random small eta are
    also reported; Lemma E2 says nothing beyond first order there.
"""
import math

import mpmath as mp
import numpy as np

mp.mp.dps = 50
rng = np.random.default_rng(11)
cplx = lambda: complex(rng.normal(), rng.normal())

r = np.array([0.0, 0.3, 1.0, -2.0])
a = np.array([0.0, 1.0, 1j, 0.0])
Q1 = np.array([[cplx() for _ in range(3)] for _ in range(3)]); Q1 = (Q1 + Q1.T)/2
Q2 = np.array([[cplx() for _ in range(3)] for _ in range(3)]); Q2 = (Q2 + Q2.T)/2
l1 = [cplx() for _ in range(4)]; l2 = [cplx() for _ in range(4)]
x = (cplx(), cplx())
a3, a4, b1, b3 = cplx(), cplx(), cplx(), cplx()


def quad3(Q, y):
    z = y[1:]
    return sum(Q[i, j]*z[i]*z[j] for i in range(3) for j in range(3))


def Ftop(y):
    return [y[0]*sum(r[i]*y[i] for i in range(4)) + quad3(Q1, y),
            y[0]*sum(a[i]*y[i] for i in range(4)) + quad3(Q2, y)]


def Fall(y):
    s = [mp.exp(t) for t in y]
    f = Ftop(y)
    return [f[0] + sum(l1[i]*y[i] for i in range(4)) - x[0],
            f[1] + sum(l2[i]*y[i] for i in range(4)) - x[1],
            y[2]*s[0] + s[1] + a3*s[2] + a4*s[3] - 1,
            b1*s[0] + y[3]*s[1] + b3*s[2] + s[3] - 1]


L = np.array([r, a])
xi0 = np.array([1.0, 0, 0, 0])


def real_part_dim(L):
    """dim_R of (row space of L) cap R^n, via the complex kernel of L."""
    _, s, vh = np.linalg.svd(L)
    ker = vh[np.sum(s > 1e-12):].conj()          # rows n with L n = 0 (bilinear pairing)
    A = np.vstack([ker.real, ker.imag])
    return L.shape[1] - np.linalg.matrix_rank(A, tol=1e-10)


def run_end(Vcols, label):
    V = np.array(Vcols, dtype=float).T            # n x 2
    LV = L @ V
    M = np.linalg.solve(LV, L)
    ImM = M.imag
    rV = r @ V
    print(f"  {label}: r.v = ({rV[0]:+.2f}, {rV[1]:+.2f}); det(LV) = {complex(np.linalg.det(LV)):.3f}; "
          f"|(r.V) Im M| = {np.abs(rV @ ImM).max():.1e} (the image of Im M is orthogonal to r.V)")
    return V, M, ImM


def solve_root(V, theta, w_guess):
    f = lambda w1, w2: Ftop([w1*V[i, 0] + w2*V[i, 1] + 2j*mp.pi*theta[i] for i in range(4)])
    w = mp.findroot(f, [mp.mpc(w_guess[0]), mp.mpc(w_guess[1])], tol=mp.mpf(10)**-40, maxsteps=100)
    return [w[0], w[1]]


def main():
    print("(1) The real point xi0 = e1.")
    print(f"  F_top(xi0) = {np.abs(Ftop(list(xi0))).max():.1e};  rank L = {np.linalg.matrix_rank(L)};"
          f"  dim_R R(xi0) = {real_part_dim(L)} (R = R r)")

    print("\n(2) The end sigma = cone(e3, e3+e4), with the sign condition.")
    V, M, ImM = run_end([[0, 0, 1, 0], [0, 0, 1, 1]], "sigma")
    eta = np.linalg.lstsq(ImM, -np.array([1.0, 1.0]), rcond=None)[0]
    print(f"  eta = {np.round(eta, 4)},  Im(M) eta = {np.round(ImM @ eta, 6)}")
    eps, N = 0.01, 50
    theta = np.round(N*(xi0 + eps*eta))/N
    # Continue the root omega = 0 at theta = xi0 along theta(lam) = xi0 + lam (theta - xi0).
    w = None
    path = []
    for lam in np.linspace(0.05, 1.0, 20):
        th = xi0 + lam*(theta - xi0)
        guess = -2j*np.pi*(M @ (th - xi0)) if w is None else [complex(w[0]), complex(w[1])]
        w = solve_root(V, th, guess)
        path.append((lam, float(mp.re(w[0])), float(mp.re(w[1]))))
    w0 = w
    w_pred = -2j*np.pi*(M @ (theta - xi0))
    print(f"  N = {N}, theta = {theta}; first-order omega = ({w_pred[0]:.4f}, {w_pred[1]:.4f});"
          f" root omega0 = ({complex(w0[0]):.4f}, {complex(w0[1]):.4f})")
    print("  continuation from omega = 0 at xi0: Re omega along the path, lam = "
          + ", ".join(f"{lam:.2f}: ({a_:.4f}, {b_:.4f})" for lam, a_, b_ in path[::4]))
    assert all(a_ < 0 and b_ < 0 for _, a_, b_ in path), "Re omega leaves the open negative quadrant"
    zeta0 = [w0[0]*V[i, 0] + w0[1]*V[i, 1] + 2j*mp.pi*theta[i] for i in range(4)]
    print(f"  |F_top(zeta0)| = {float(max(abs(t) for t in Ftop(zeta0))):.1e};"
          f"  Re zeta0 = ({', '.join(f'{float(mp.re(t)):.4f}' for t in zeta0)})")
    # The KGER weights and the leading fibre zero.
    v = (-1, -1)
    t0 = (1/zeta0[2], 1/zeta0[3])
    jac_fibre = abs(zeta0[2]*zeta0[3])
    print(f"  GER leading system: zeta3 tau1 = zeta4 tau2 = 0 has no torus solution "
          f"(zeta3, zeta4 = {complex(zeta0[2]):.3f}, {complex(zeta0[3]):.3f} are non-zero).")
    print(f"  K-adic leading system zeta3 t1 = 1, zeta4 t2 = 1: t0 = ({complex(t0[0]):.4f},"
          f" {complex(t0[1]):.4f}), |Jacobian| = {float(jac_fibre):.3f} (non-degenerate: TRI*)")

    print("\n(3) Exponential points from KGER, K = N k.")
    E = [[1, 0, 0, 0], [0, 1, 0, 0]]
    rows = []
    for k in [2, 4, 8, 16, 32, 64, 128]:
        K = N*k
        shift = [mp.log(K)*sum(E[l][i]*v[l] for l in range(2)) + sum(E[l][i]*mp.log(t0[l]) for l in range(2))
                 for i in range(4)]
        y0 = [K*zeta0[i] + shift[i] for i in range(4)]
        y = mp.findroot(lambda p, q, s_, t: Fall([p, q, s_, t]), y0, tol=mp.mpf(10)**-45, maxsteps=100)
        y = [y[i] for i in range(4)]
        res = max(abs(t) for t in Fall(y))
        s = [mp.exp(t) for t in y]
        resc = [s[l]/(mp.mpf(K)**v[l]*t0[l]) for l in range(2)]
        dev = max(abs(y[i]/K - zeta0[i]) for i in range(4))
        rows.append((K, dev))
        print(f"  K={K:6d}: residual {float(res):.0e}; |y/K - zeta0| = {float(dev):.2e}"
              f" (K|y/K - zeta0|/log K = {float(dev*K/mp.log(K)):.3f});"
              f" tau/(K^v t0) = ({complex(resc[0]):.5f}, {complex(resc[1]):.5f});"
              f" Re y = ({', '.join(f'{float(mp.re(t)):9.2f}' for t in y)})")
        assert res < mp.mpf(10)**-30
    assert rows[-1][1] < rows[0][1]/10, "no convergence of y/K to zeta0"

    print("\n(4) Control: sigma' = cone(e2, e2+e3), no sign change of r.")
    V2, M2, ImM2 = run_end([[0, 1, 0, 0], [0, 1, 1, 0]], "sigma'")
    best = -1e9
    for _ in range(2000):
        e = rng.normal(size=4)
        ro = 2*np.pi*(ImM2 @ e)
        best = max(best, min(-ro[0], -ro[1]))
    print(f"  first order: max over 2000 random eta of min(-Re omega1, -Re omega2) = {best:.2e}"
          " (<= 0: never in the open negative quadrant)")
    worst = -1e9
    for _ in range(40):
        e = rng.normal(size=4); e /= np.linalg.norm(e)
        th = xi0 + 0.01*e
        wp = -2j*np.pi*(M2 @ (th - xi0))
        w = solve_root(V2, th, wp)
        worst = max(worst, float(min(-mp.re(w[0]), -mp.re(w[1]))))
    print(f"  exact roots, |eta| = 0.01, 40 random directions: max of min(-Re omega1, -Re omega2) ="
          f" {worst:.2e}.  Lemma E2 makes no claim beyond first order; this only shows that the"
          " first-order mechanism is absent here.")


if __name__ == "__main__":
    main()
