"""The basic example (Lemma UPB of MULT_UNPINNED.md): X = {y3 = y1^2, y4 = y2^2}, C = 4 Pi_C, theta = 1/2,
W = {s2 = s1 + 2, s4 = s1 + s3} (fibred by lines in T_Pi-cosets over W' = {s2 = s1 + 2}).

X is the graph y = (t1, t2, t1^2, t2^2), so the unknowns are t = (t1, t2).

A. Puncture s1 -> oo of W' (v = (-1,-1), u = 1/s1, r* = (-1,0), n = (1,-1)): the tail Sigma_k is
   t2 = t1 + log(1 + 2 e^{-t1}) + 2 pi i k, Re t1 -> +oo; zero direction zeta1 = (1,1) (real), so
   Proposition UP_R applies with (T5) for k != 0:
   * tau*k > 0: pair ((0,0),(1,0)): -e^{t1} - e^{t1^2} = 0, i.e. t1^2 - t1 = i pi (2j+1);
   * tau*k < 0: pair ((0,0),(0,1)):  e^{t2^2} - e^{t1} = 0, i.e. (t1 + 2 pi i k)^2 - t1 = 2 pi i j.
   The third term is smaller by the margin m ~ 4 pi |k| |Im t1|.
B. Degenerate test k = 0: (T5) fails (the two t^2-terms cancel to leading order). Newton from the
   prediction of either pair; then from the third-order prediction t1^2 - 2 t1 + log(4 t1) = 2 pi i j.
C. Puncture s1 -> 0 (branch direction [e3], explicit tail of the remark after Lemma UPB):
   t2 = log(2 + e^{t1}) + 2 pi i k, Re t1 -> -oo, pair e^{t2^2} = e^{t1^2}: t1 = -sqrt(t2^2 + 2 pi i j).
   The pair dominates only once Re t1 < Re t2^2 - C, so the threshold R_k grows like k^4.
D. Count: the (k, j) grid of case A with tau = +1, and the number of distinct points.
"""
import mpmath as mp

mp.mp.dps = 40
PI2I = 2j * mp.pi


def eqs_inf(k):
    def f(t1, t2):
        return [t2 - t1 - mp.log1p(2 * mp.exp(-t1)) - PI2I * k,
                mp.exp(t2 ** 2 - t1) - 1 - mp.exp(t1 ** 2 - t1)]
    return f


def eqs_zero(k):
    def f(t1, t2):
        return [t2 - mp.log(2 + mp.exp(t1)) - PI2I * k,
                1 - mp.exp(t1 - t2 ** 2) - mp.exp(t1 ** 2 - t2 ** 2)]
    return f


def check_W(t1, t2):
    """relative residuals of the two equations of W at e^y, y = (t1, t2, t1^2, t2^2)"""
    s = [mp.exp(t1), mp.exp(t2), mp.exp(t1 ** 2), mp.exp(t2 ** 2)]
    r1 = abs(s[1] - s[0] - 2) / max(abs(s[1]), abs(s[0]), 2)
    r2 = abs(s[3] - s[0] - s[2]) / max(abs(s[3]), abs(s[0]), abs(s[2]))
    return max(r1, r2)


def solve(f, guess):
    try:
        t = mp.findroot(f, guess, tol=mp.mpf(10) ** -30, maxsteps=60)
        return t[0], t[1]
    except (ValueError, ZeroDivisionError):
        return None


def pred_inf(k, j, pair):
    if pair == 'A':   # t1^2 - t1 = i pi (2j+1)
        disc = 1 + 4 * 1j * mp.pi * (2 * j + 1)
    else:             # (t1 + 2 pi i k)^2 - t1 = 2 pi i j:  t1^2 + (4 pi i k - 1) t1 - 4pi^2k^2 - 2pi i j = 0
        b = 4j * mp.pi * k - 1
        c = -4 * mp.pi ** 2 * k ** 2 - PI2I * j
        r = [(-b + s * mp.sqrt(b * b - 4 * c)) / 2 for s in (1, -1)]
        t1 = max(r, key=lambda x: mp.re(x))
        return t1, t1 + PI2I * k
    t1 = (1 + mp.sqrt(disc)) / 2
    return t1, t1 + PI2I * k


def margin(t1, t2):
    """Re of E_(0,1) - E_(1,0) = Re(t2^2 - t1^2): the distance of the third term"""
    return mp.re(t2 ** 2 - t1 ** 2)


def line(tag, k, j, pred, t):
    t1, t2 = t
    z = mp.sqrt(abs(t1 ** 2) ** 2 + abs(t2 ** 2) ** 2)
    ny = mp.sqrt(abs(t1) ** 2 + abs(t2) ** 2)
    print(f"  {tag} k={k:4d} j={j:6d}  |z|={mp.nstr(z, 6):>10}  |y'|/|z|^(1/2)={mp.nstr(ny / mp.sqrt(z), 5):>7}"
          f"  Re y1={mp.nstr(mp.re(t1), 5):>8}  |t1-pred|={mp.nstr(abs(t1 - pred[0]), 3):>8}"
          f"  margin={mp.nstr(margin(t1, t2), 4):>9}  res={mp.nstr(check_W(t1, t2), 3)}")


if __name__ == "__main__":
    print("A. puncture s1 -> oo, Proposition UP_R with (T5), k != 0")
    for k in (1, 2, 5, -1, -2, -5):
        for j in (10, 40, 160, 640, -10, -40, -160, -640):
            tau = 1 if j > 0 else -1          # Im t1 has the sign of j for pair A
            pair = 'A' if tau * k > 0 else 'B'
            pred = pred_inf(k, j, pair)
            t = solve(eqs_inf(k), pred)
            if t is None:
                print(f"  {pair} k={k:4d} j={j:6d}  no convergence")
                continue
            line(pair, k, j, pred, t)
    print("\nB. degenerate test k = 0")
    for j in (10, 40, 160, 640):
        for pair in ('A', 'B'):
            pred = pred_inf(0, j, pair)
            t = solve(eqs_inf(0), pred)
            if t is None:
                print(f"  {pair} k=0 j={j}: no convergence from the pair prediction")
            else:
                print(f"  {pair} k=0 j={j}: converged, |t1-pred|={mp.nstr(abs(t[0] - pred[0]), 3)}, "
                      f"res={mp.nstr(check_W(*t), 3)}")
        g = mp.findroot(lambda x: x ** 2 - 2 * x + mp.log(4 * x) - PI2I * j,
                        1 + mp.sqrt(1 + PI2I * j))
        t = solve(eqs_inf(0), (g, g + mp.log1p(2 * mp.exp(-g))))
        if t is None:
            print(f"  third-order prediction j={j}: no convergence")
        else:
            line('3rd', 0, j, (g, g), t)
    print("\nC. puncture s1 -> 0 (branch direction), explicit tail y2 = log(2 + e^{y1}) + 2 pi i k")
    for k in (0, 1, 2):
        # the tail regime needs Re y1 < Re y2^2, i.e. |j| >> (2 pi k)^4 / (2 pi): R_k grows with k
        for j in ((10, 40, 160, 640, 2560, -640) if k < 2 else (20000, 80000, -80000)):
            t2p = mp.log(2) + PI2I * k
            pred = (-mp.sqrt(t2p ** 2 + PI2I * j), t2p)
            t = solve(eqs_zero(k), pred)
            if t is None:
                print(f"  C k={k} j={j}: no convergence")
                continue
            line('C', k, j, pred, t)
    print("\nD. count on the (k, j) grid, case A, tau = +1 (pair A for k > 0)")
    pts, fails = [], 0
    for k in range(1, 9):
        for j in range(5, 65):
            pred = pred_inf(k, j, 'A')
            t = solve(eqs_inf(k), pred)
            if t is None or check_W(*t) > mp.mpf(10) ** -25 or abs(t[0] - pred[0]) > 1:
                fails += 1
                continue
            pts.append(t)
    distinct = []
    for p in pts:
        if all(abs(p[0] - q[0]) + abs(p[1] - q[1]) > mp.mpf(10) ** -10 for q in distinct):
            distinct.append(p)
    print(f"  {len(pts)} of {8 * 60} (k, j) pairs give a point within 1 of the prediction"
          f" ({fails} failures); {len(distinct)} distinct points")
