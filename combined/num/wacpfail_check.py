"""Numerical check for proof_side/WACP_FAILS.md.

Part 1 (Theorem SP, N = 3): w1 (w2 - z w3) = 1, e^{w2} = e^{w3} = d on z(s) = xi + i s.
  For a tuned xi, |w1| grows from about p to exp(p) in time O(1/p^2).
Part 2 (Theorem NW, N = 6): slots j mod 3,
  u_j (x_{j-1} - z_j x_{j-2}^2) = 1,   e^{x_j} = d - u_j^20 e^{u_j},   z_j(s) = i xi_j + s, d = i/2.
  The branch is continued in s for the full coupled system (no equation is dropped) through
  consecutive stages; the lattice number of the active slot must jump to the prescribed integer.
"""
import sys
from multiprocessing import Pool

import mpmath as mp

mp.mp.dps = 330                               # before pi is evaluated
TPI = 2j * mp.pi


def part1():
    d = mp.mpc(0, 1) / 2
    al = mp.log(d)
    print("Part 1: N = 3, speed is not linear")
    for p in (10, 20, 40):
        q = int(0.37 * p) + 1
        w2, w3 = TPI * q + al, TPI * p + al
        eta = mp.exp(-p)
        z0 = (w2 - eta) / w3                      # w2 - z0 w3 = eta
        xi, s0 = mp.re(z0), mp.im(z0)
        P = lambda s: w2 - (xi + 1j * s) * w3
        ds = 1 / (p * abs(w3))                    # here |P| is about 1/p
        g = mp.log(abs(1 / P(s0))) - mp.log(max(abs(1 / P(s0 - ds)), abs(w3)))
        print(f"  p={p:3d}: |w1| at s0-ds = {mp.nstr(abs(1/P(s0-ds)), 4)}, at s0 = "
              f"{mp.nstr(abs(1/P(s0)), 4)}, ds = {mp.nstr(ds, 3)}, gain in log|w| = {mp.nstr(g, 4)}")


m = 20


def F(u):
    return mp.mpc(0, 1) / 2 - u**m * mp.exp(u)


def zeta(b, c, D, al):
    """(2 pi i c + al - i/D)/(2 pi i b + al)^2; Im = xi, Re = time of closest approach."""
    return (TPI * c + al - 1j / D) / (TPI * b + al)**2


def plan(n0, stages, al):
    """integers n_0 < n_1 < ... and parameters xi with the nested windows of Section 5"""
    xi0 = [mp.mpf('-0.175'), mp.mpf('-0.185'), mp.mpf('-0.18')]
    n, win, xi = [n0], {}, list(xi0)

    def nxt(b, target):                           # M with Im zeta(b, M, oo) closest to target
        f = lambda M: mp.im(zeta(b, M, mp.inf, al))
        return int(mp.nint((target - f(0)) / (f(1) - f(0))))
    k = 0
    while len(n) < stages + 3:                    # n_{k+1} from (n_k, target for slot k+2)
        slot = (k + 2) % 3
        n.append(nxt(n[k], xi[slot]))
        if k >= 1:                                # D_{k-1} is now known: it fixes window W_{k-1}
            old = n[k - 2] if k >= 2 else 0
            j = n[k + 1] - old - 5
            sl = (k + 1) % 3
            W = [mp.im(zeta(n[k - 1], n[k], 2 * mp.pi * j + t, al)) for t in (-0.5, 0, 0.5)]
            if sl in win:
                assert min(win[sl][0], win[sl][2]) < W[1] < max(win[sl][0], win[sl][2])
            win[sl], xi[sl] = W, W[1]
        k += 1
    return n, xi


def solve(s, x, u, xi, al):
    """solution of the six equations at s near the previous solution (x, u)"""
    y = list(x)
    for _ in range(40):
        z = []
        for j in range(3):
            v = 1 / (y[(j - 1) % 3] - (1j * xi[j] + s) * y[(j - 2) % 3]**2)
            pred = x[j]
            if mp.re(v) > 5 and mp.re(u[j]) > 5:
                pred = x[j] + v - u[j] + m * (mp.log(v) - mp.log(u[j]))
            t = mp.log(F(v))
            t += TPI * mp.nint(mp.im(pred - t) / (2 * mp.pi))
            if abs(t - pred) > 1.6:
                return None
            z.append(t)
        e = max(abs(z[j] - y[j]) for j in range(3))
        y = z
        if e < mp.mpf(10)**(-40):
            return y, [1 / (y[(j - 1) % 3] - (1j * xi[j] + s) * y[(j - 2) % 3]**2)
                       for j in range(3)]
    return None


def part2(args):
    n0, stages = args
    out = []
    say = out.append
    al = mp.log(mp.mpc(0, 1) / 2)
    n, xi = plan(n0, stages, al)
    say(f"\nPart 2: N = 6, start n_0 = {n0}; planned lattice numbers "
        + ", ".join(mp.nstr(mp.mpf(t), 8) for t in n))
    say("  xi = " + ", ".join(mp.nstr(t, 25) for t in xi))
    s = -mp.mpf(n[1])**mp.mpf(-0.75)
    x = [TPI * n[j] + al for j in range(3)]
    x, u = solve(s, x, [mp.mpf(1) / n0] * 3, xi, al)
    for k in range(1, stages + 1):
        a, b, c, e = n[k - 1], n[k], n[k + 1], n[k + 2]
        A, B = (k + 2) % 3, k % 3                 # active slot, slot of w (driven by Q)
        C = (k + 1) % 3                           # slot of y (driven by R)
        w0, y0 = TPI * b + al, TPI * c + al
        P0 = lambda t: y0 - (1j * xi[A] + t) * w0**2
        end = -mp.mpf(c)**mp.mpf(-0.75)
        ds, cnt = (end - s) / 50, 0
        lo = dict(F=mp.inf, Q=mp.inf, R=mp.inf)
        umax = det = 0
        while s < end:
            while True:
                s1 = min(s + ds, end)
                u0, u1 = u[A], 1 / P0(s1)
                du, L = abs(u1 - u0), m * mp.log(abs(u0) + 2) + 40
                ok = du <= mp.mpf('0.07') * min(abs(u0), abs(u1))
                if (abs(mp.re(u0)) < L or abs(mp.re(u1)) < L) and mp.re(u0) < 5:
                    ok = ok and du <= mp.mpf('0.6')
                r = solve(s1, x, u, xi, al) if ok else None
                if r:
                    break
                ds /= 2
            x, u = r
            s, cnt, ds = s1, cnt + 1, ds * mp.mpf('1.6')
            lo['F'] = min(lo['F'], abs(F(u[A])))
            lo['Q'] = min(lo['Q'], abs(1 / u[B]))
            lo['R'] = min(lo['R'], abs(1 / u[C]))
            umax = max(umax, abs(u[A]))
            if cnt % 4:
                continue
            # Jacobian of the reduced 3x3 system: dx_j = G_j (dx_{j-1} - 2 z_j x_{j-2} dx_{j-2})
            G = [-(v**m) * mp.exp(v) * (1 + m / v) / F(v) * (-v * v) for v in u]
            h = [2 * (1j * xi[j] + s) * x[(j - 2) % 3] for j in range(3)]
            M = mp.eye(3)
            for j in range(3):
                M[j, (j - 1) % 3] -= G[j]
                M[j, (j - 2) % 3] += G[j] * h[j]
            det = max(det, abs(mp.det(M) - 1))
        err = max(abs(mp.exp(x[j]) - F(u[j])) for j in range(3))
        say(f"  stage {k}: slot {A} from {mp.nstr(mp.mpf(a), 8)} to "
              f"{mp.nstr(mp.re((x[A] - al) / TPI), 20)}, planned {mp.nstr(mp.mpf(e), 20)}, "
              f"difference {mp.nstr(abs((x[A] - al) / TPI - e), 2)}")
        say(f"     end s = {mp.nstr(s, 5)}, steps {cnt}, max|u| = {mp.nstr(umax, 5)}, min|F| = "
              f"{mp.nstr(lo['F'], 4)}, min|Q|/b^2 = {mp.nstr(lo['Q'] / mp.mpf(b)**2, 4)}, "
              f"min|R|/a = {mp.nstr(lo['R'] / a, 4)}")
        say(f"     max|Jacobian - 1| = {mp.nstr(det, 3)}, residual {mp.nstr(err, 2)}, other slots "
              f"moved by {mp.nstr(max(abs(x[B] - w0), abs(x[C] - y0)), 2)}")
    return "\n".join(out)


if __name__ == "__main__":
    part1()
    sys.stdout.flush()
    with Pool(2) as pool:
        for text in pool.imap(part2, [(1000, 2), (3000, 1)]):
            print(text, flush=True)
