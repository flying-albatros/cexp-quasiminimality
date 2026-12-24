"""Numerical check of Theorem K (bounded-scale Kronecker mechanism), combined/KRONECKER.md.

Setting: X = {Phi = x} in C^3, W = {A s = 1} a line in (C^x)^3, parametrised s(t) = S0 + t N.
Theorem K predicts, for a real zero xi0 of the top form Phi_d with l = grad Phi_d(xi0):
  exponential points y = 2*pi*i*p + log s(t) with p in Z^3 near K*xi0 and t near t0, where
  h(t0) := l . log s(t0) + c  lies on the line  -2*pi*i*closure(l . Z^3)   (c = Phi_{d-1}(xi0)).

Test 1 (K1, l.Z^3 dense in a line): the light cone Phi = y1^2 + y2^2 - y3^2 + lower terms,
  at irrational isotropic directions xi0 = (cos a, sin a, 1). Here Theorem E gives nothing
  (all leading roots are purely imaginary), and these directions are not lattice directions.
Test 2 (K2, l.Z^3 discrete): Phi = y1*y2*y3 + y2^2 + 2*y1*y3 at xi0 = (0, cos a, sin a), where
  l = (cos a sin a) e1 and the condition becomes s1(t0) = exp(-cot a).

For each case: Newton (mpmath, 50 digits) from the predicted t0 on the predicted sheet p, then an
independent check that y is an exponential point: |Phi(y) - x| and |A exp(y) - 1|.
"""
import itertools
import mpmath as mp
import numpy as np

mp.mp.dps = 50
TWO_PI_I = 2j * mp.pi

A = mp.matrix([[1, 2, -1], [mp.mpf(1) / 3, -1, mp.mpf(5) / 2]])   # W = {A s = (1,1)}


def line_param():
    # particular solution S0 and null vector N of A
    a = A
    N = mp.matrix([a[0, 1] * a[1, 2] - a[0, 2] * a[1, 1],
                   a[0, 2] * a[1, 0] - a[0, 0] * a[1, 2],
                   a[0, 0] * a[1, 1] - a[0, 1] * a[1, 0]])
    M = mp.matrix([[a[0, 0], a[0, 1]], [a[1, 0], a[1, 1]]])
    xy = mp.lu_solve(M, mp.matrix([1, 1]))
    S0 = mp.matrix([xy[0], xy[1], 0])
    return S0, N


S0, N = line_param()


def s_of(t):
    return [S0[j] + t * N[j] for j in range(3)]


def W_residual(y):
    s = [mp.e ** yj for yj in y]
    return max(abs(sum(A[i, j] * s[j] for j in range(3)) - 1) for i in range(2))


def solve_case(Phi, xi0, ell, c, x, K, t0, r=6):
    """Pick p near K*xi0 matching the predicted target, then Newton in t from t0."""
    s0 = s_of(t0)
    L0 = [mp.log(sj) for sj in s0]
    h0 = sum(ell[j] * L0[j] for j in range(3)) + c
    # target: h(t) + 2 pi i (l.p) = 0, and l.p = l.(p - K xi0) since l.xi0 = 0
    base = [int(mp.nint(K * xi0[j])) for j in range(3)]
    best = None
    for m in itertools.product(range(-r, r + 1), repeat=3):
        p = [base[j] + m[j] for j in range(3)]
        val = abs(h0 + TWO_PI_I * sum(ell[j] * p[j] for j in range(3)))
        if best is None or val < best[0]:
            best = (val, p)
    mismatch, p = best

    def F(t):
        s = s_of(t)
        y = [TWO_PI_I * p[j] + L0[j] + mp.log(s[j] / s0[j]) for j in range(3)]
        return Phi(y) - x

    try:
        t = mp.findroot(F, mp.mpc(t0), tol=mp.mpf(10) ** -40, maxsteps=200)
    except (ValueError, ZeroDivisionError):
        return None
    s = s_of(t)
    y = [TWO_PI_I * p[j] + L0[j] + mp.log(s[j] / s0[j]) for j in range(3)]
    return dict(p=p, mismatch=float(mismatch), t=t, dt=float(abs(t - t0)),
                res_phi=float(abs(Phi(y) - x)), res_W=float(W_residual(y)),
                absy=float(mp.sqrt(sum(abs(yj) ** 2 for yj in y))))


def find_t0s(hfun, target_line_dir, how_many=2):
    """Points t0 with h(t0) on the line R*target_line_dir through 0: sign changes of
    g = Im(h / target_line_dir) on a grid, refined by root-finding along the grid edge."""
    g = lambda t: mp.im(hfun(t) / target_line_dir)
    xs = np.linspace(-1.5, 1.5, 61)
    found = []
    for X in xs:
        for Y0, Y1 in zip(xs[:-1], xs[1:]):
            t_a, t_b = mp.mpc(X, Y0), mp.mpc(X, Y1)
            try:
                ga, gb = g(t_a), g(t_b)
            except (ValueError, ZeroDivisionError):
                continue
            if ga * gb < 0 and abs(ga) < 5 and abs(gb) < 5:
                try:
                    u = mp.findroot(lambda u: g(mp.mpc(X, u)), (Y0, Y1), solver='anderson')
                except (ValueError, ZeroDivisionError):
                    continue
                t0 = mp.mpc(X, u)
                if all(abs(t0 - f) > 0.5 for f in found):
                    found.append(t0)
                if len(found) >= how_many:
                    return found
    return found


def test1():
    print("Test 1: light cone + lower terms, irrational isotropic directions (K1)")
    lower = lambda y: 3 * y[0] - 2j * y[2] + 1
    Phi = lambda y: y[0] ** 2 + y[1] ** 2 - y[2] ** 2 + lower(y)
    for a in [mp.mpf(1), mp.mpf('2.3')]:
        xi0 = [mp.cos(a), mp.sin(a), mp.mpf(1)]
        ell = [2 * xi0[0], 2 * xi0[1], -2 * xi0[2]]          # real, l.Z^3 dense in R
        c = 3 * xi0[0] - 2j * xi0[2]                          # Phi_{d-1}(xi0)
        h = lambda t: sum(ell[j] * mp.log(s_of(t)[j]) for j in range(3)) + c
        # l real => closure(l.Z^3) = R, target line = -2 pi i R = iR: need Re h(t0) = 0
        t0s = find_t0s(h, 1j)
        if not t0s:
            print(f"  a={float(a)}: no t0 found")
        for t0 in t0s:
            print(f"  a={float(a):.2f}, t0={complex(t0):.4f}, Re h(t0)={float(mp.re(h(t0))):.1e}")
            for x in [0, mp.mpc(7, -3), 1000]:
                out = []
                for K in [10, 100, 1000, 10000]:
                    sol = solve_case(Phi, xi0, ell, c, x, K, t0)
                    if sol is None:
                        out.append(f"K={K}: Newton failed")
                    else:
                        out.append(f"K={K}: |F|={sol['res_phi']:.0e} |Ae^y-1|={sol['res_W']:.0e} "
                                   f"|t-t0|={sol['dt']:.1e} eps={sol['mismatch']:.0e} |y|={sol['absy']:.0f}")
                print(f"    x={complex(x)}: " + "; ".join(out))


def test2():
    print("Test 2: y1*y2*y3 + y2^2 + 2*y1*y3 (Construction 3 type), discrete case (K2)")
    Phi = lambda y: y[0] * y[1] * y[2] + y[1] ** 2 + 2 * y[0] * y[2]
    for a in [mp.mpf('0.7'), mp.mpf('1.2'), mp.mpf('2.5')]:
        xi0 = [mp.mpf(0), mp.cos(a), mp.sin(a)]
        mu = mp.cos(a) * mp.sin(a)
        ell = [mu, 0, 0]
        c = mp.cos(a) ** 2                                    # Phi_2(xi0) = xi0_2^2
        # condition: s1(t0) = exp(-c/mu) = exp(-cot a)
        target = mp.e ** (-c / mu)
        t0 = (target - S0[0]) / N[0]
        print(f"  a={float(a):.2f}: predicted s1 = exp(-cot a) = {float(target):.4f}, t0={complex(t0):.4f}")
        for x in [0, mp.mpc(7, -3), 1000]:
            out = []
            for K in [10, 100, 1000, 10000]:
                sol = solve_case(Phi, xi0, ell, c, x, K, t0)
                if sol is None:
                    out.append(f"K={K}: Newton failed")
                else:
                    out.append(f"K={K}: |F|={sol['res_phi']:.0e} |Ae^y-1|={sol['res_W']:.0e} "
                               f"|t-t0|={sol['dt']:.1e}")
            print(f"    x={complex(x)}: " + "; ".join(out))


if __name__ == "__main__":
    test1()
    test2()
