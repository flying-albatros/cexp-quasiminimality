"""Numerical check of the General End-Rouché theorem (combined/END_ROUCHE_GENERAL.md).

Example 1 (sigma = 0, imaginary directions only; V is NOT a product):
    G1 = y1*s2 - 2*y2*s1 + y1 - 3*s1*s2 + 1
    G2 = y1*y2*s1**2 + y2**2*s2 - y1*y2 + s1 - 5
  Top y-degree parts at y = i*xi give a system in t in (C^*)^2 with isolated solutions t0.
  Prediction: exponential points y = 2*pi*i*K*theta + Log t0 + O(1/K) for theta in Z^2, K large.

Example 2 (a 2-dimensional end; disproof_side Construction 8, outside all proved EAC cases):
    W = {a.s = 1, b.s = 1} in (C^*)^4,  X = {y1*y2 + y3*y4 = x, y1^2 - y2*y3 + y4 = 0}.
  For the flag cone sigma = cone(e_i, e_i + e_j) of Trop(W) (s_i, s_j -> 0), the leading system is
    Phi1_top(zeta) = Phi2_top(zeta) = 0,  zeta = w1*e_i + w2*(e_i + e_j) + 2*pi*i*theta,
  and we need a root with Re w1, Re w2 < 0 (or both > 0, then flip theta).  The O(1) part of y
  in the coordinates k, l not in {i, j} solves the initial system a_k s_k + a_l s_l = 1,
  b_k s_k + b_l s_l = 1.
  Prediction: a solution near y = K*zeta0 + eta0 for every x and every large K.
"""
import itertools
import numpy as np
import mpmath as mp

mp.mp.dps = 30
rng = np.random.default_rng(1)


def newton_np(F, J, z, it=60):
    for _ in range(it):
        f = F(z)
        try:
            dz = np.linalg.solve(J(z), -f)
        except np.linalg.LinAlgError:
            return None
        z = z + dz
        if np.linalg.norm(dz) < 1e-13 * (1 + np.linalg.norm(z)):
            return z
    return z if np.linalg.norm(F(z)) < 1e-9 else None


# ---------------- Example 1 ----------------
def ex1():
    print("Example 1: sigma = 0 (non-product V)")
    G1 = lambda y, s: y[0]*s[1] - 2*y[1]*s[0] + y[0] - 3*s[0]*s[1] + 1
    G2 = lambda y, s: y[0]*y[1]*s[0]**2 + y[1]**2*s[1] - y[0]*y[1] + s[0] - 5
    for theta in [(1, 2), (3, -1)]:
        th = np.array(theta, float)
        # leading system in t (top y-degree parts evaluated at y = i*theta; homogeneous in y)
        L = lambda t: np.array([th[0]*(t[1] + 1) - 2*th[1]*t[0],
                                th[0]*th[1]*t[0]**2 + th[1]**2*t[1] - th[0]*th[1]])
        JL = lambda t: np.array([[-2*th[1], th[0]], [2*th[0]*th[1]*t[0], th[1]**2]])
        roots = []
        for _ in range(40):
            r = newton_np(L, JL, rng.normal(size=2) + 1j*rng.normal(size=2))
            if r is not None and min(abs(r)) > 1e-6 and all(np.linalg.norm(r - q) > 1e-6 for q in roots):
                roots.append(r)
        for t0 in roots:
            for K in [5, 50, 500]:
                k = [K*theta[0], K*theta[1]]
                y0 = [2j*mp.pi*k[i] + mp.log(mp.mpc(t0[i])) for i in range(2)]
                F = lambda u0, u1: [G1([u0, u1], [mp.exp(u0), mp.exp(u1)]), G2([u0, u1], [mp.exp(u0), mp.exp(u1)])]
                y = mp.findroot(F, y0)
                res = max(abs(v) for v in F(*y))
                tK = [mp.exp(v) for v in y]
                print(f"  theta={theta} t0=({complex(t0[0]):.3f},{complex(t0[1]):.3f}) K={K:4d}: "
                      f"|G|={float(res):.1e}  |e^y - t0|={float(max(abs(tK[i]-t0[i]) for i in range(2))):.2e}  |y|={float(abs(y[0])+abs(y[1])):.0f}")


# ---------------- Example 2 ----------------
a4 = rng.normal(size=4) + 1j*rng.normal(size=4)
b4 = rng.normal(size=4) + 1j*rng.normal(size=4)


def phis_top(z):
    return np.array([z[0]*z[1] + z[2]*z[3], z[0]**2 - z[1]*z[2]])


def ex2(xs=(0, 25+40j, -100), Ks=(3, 10, 40, 200)):
    print("Example 2: two-dimensional ends of W (Construction 8)")
    found = 0
    for i, j in itertools.permutations(range(4), 2):
        k, l = [m for m in range(4) if m not in (i, j)]
        v1 = np.eye(4)[i]; v2 = np.eye(4)[i] + np.eye(4)[j]
        # initial system of W on this end: a_k s_k + a_l s_l = 1, b_k s_k + b_l s_l = 1
        sk, sl = np.linalg.solve(np.array([[a4[k], a4[l]], [b4[k], b4[l]]]), np.ones(2))
        z = lambda w, th: w[0]*v1 + w[1]*v2 + 2j*np.pi*th
        roots, theta = [], None
        for th_try in itertools.product(range(-2, 3), repeat=4):
            th_try = np.array(th_try, float)
            if not th_try.any():
                continue
            Fw = lambda w: phis_top(z(w, th_try))
            def Jw(w, h=1e-7):
                return np.column_stack([(Fw(w + h*e) - Fw(w - h*e))/(2*h) for e in np.eye(2)])
            for _ in range(12):
                r = newton_np(Fw, Jw, 3*(rng.normal(size=2) + 1j*rng.normal(size=2)))
                if r is not None and np.linalg.norm(Fw(r)) < 1e-9 and abs(np.linalg.det(Jw(r))) > 1e-8 \
                        and ((r.real < -1e-6).all() or (r.real > 1e-6).all()):
                    roots, theta = [r], th_try
                    break
            if roots:
                break
        for w0 in roots:
            re = w0.real
            if re[0] < -1e-6 and re[1] < -1e-6:
                th, w = theta, w0
            elif re[0] > 1e-6 and re[1] > 1e-6:
                th, w = -theta, -w0          # symmetry: (w, theta) -> (-w, -theta)
            else:
                continue
            zeta0 = z(w, th)
            found += 1
            print(f"  cone(e{i+1}, e{i+1}+e{j+1}) theta={th.astype(int)} omega0=({w[0]:.3f},{w[1]:.3f})")
            for x in xs:
                line = []
                for K in Ks:
                    y0 = [mp.mpc(K*zeta0[m]) for m in range(4)]
                    y0[k] += mp.log(mp.mpc(sk)); y0[l] += mp.log(mp.mpc(sl))
                    A = [mp.mpc(c) for c in a4]; B = [mp.mpc(c) for c in b4]
                    def F(u1, u2, u3, u4):
                        u = [u1, u2, u3, u4]; e = [mp.exp(t) for t in u]
                        return [sum(A[m]*e[m] for m in range(4)) - 1, sum(B[m]*e[m] for m in range(4)) - 1,
                                u[0]*u[1] + u[2]*u[3] - x, u[0]**2 - u[1]*u[2] + u[3]]
                    try:
                        y = mp.findroot(F, y0, tol=1e-20, maxsteps=60)
                        res = max(abs(t) for t in F(*y))
                        dev = max(abs(y[m]/K - zeta0[m]) for m in range(4))
                        line.append(f"K={K}: |F|={float(res):.0e}, |y/K-zeta0|={float(dev):.1e}")
                    except Exception:
                        line.append(f"K={K}: no convergence")
                print(f"    x={x}: " + "; ".join(line))
            break   # one root per cone is enough
    print(f"  cones with a root in the right orthant: {found} of 12")


if __name__ == "__main__":
    ex1()
    ex2()
