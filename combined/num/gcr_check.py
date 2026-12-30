r"""
gcr_check.py -- Theorem GCR and the charts of W~ at an exceptional coincidence divisor.

W  = {s1 = (s3 - c)^2 + s2,  s4 = 1 + s1}  in (C^x)^4,  c = 0.8 + 0.3i.
  * W is free, and NOT schoen: its closure in the toric variety of cone(e1, e2) meets the
    orbit O_sigma, sigma = cone(e1, e2), in the single point P0 = (0, 0, c, 1) with
    multiplicity 2 (part 0 checks the length of the scheme).  The boundary curves
    D1 = {s1 = 0} and D2 = {s2 = 0} of the closure are tangent at P0.
  * An snc compactification W~ near P0: blow up twice.  Coordinates (z, w) with
    s = (z^2 (1 + w), z^2 w, c + z, 1 + z^2 (1 + w)).  E2 = {z = 0} is an exceptional
    divisor with v_E2 = 2(e1 + e2), in the interior of sigma; D1 = {w = -1}, D2 = {w = 0}.
  * chi = s4 omits w* = 1 on W.  The coincidence divisors near P0 are D1 (k = 1) and E2
    (k = 2): chi - 1 = s1 = z^2 (1 + w).

X  = {Phi1 = y4 * l(y) + c1 = 0,  Phi2 = y1^2 + y2^2 - y3^2 + mu*y1*y4 + m.y + c2 = 0},
  l(y) = y1 + 0.6 y2 + 0.9 y3.  C' = {y4 = 0, y1^2 + y2^2 = y3^2} is a real quadric cone in the
  rational hyperplane q^perp, q = e4: real type, s = 1 at the points xi0 used, case (gamma).
  At xi0 = (xi1, xi2, sqrt(xi1^2 + xi2^2), 0): q = e4, r = grad F2(xi0), t := -r1/r2 = -xi1/xi2.

Theorem GCR predicts, near P0:
  * t < 1: the corner D1 /\ E2 has (r.v_D1)(r.v_E2) < 0.  Theorem LS2c there gives rates
    |1 + w| ~ K^-(1 - t), |z| ~ K^(-t/2).
  * t > 1: the corner E2 /\ D2 (E2 the coincidence divisor, k = 2, k' = 0):
    |z| ~ K^(-1/2), |w| ~ K^-(t - 1).
  * t = 1: r.v_E2 = 0, case (alpha) at E2: |z|^2 ~ 1/K, and w -> a point of E2 on the level
    curve |w/(1 + w)| = A2/A1 (a level set of Re h_E2).
  The constants: A1 = |c1|/(2 pi |l(xi0)|) = lim |s1| K,
                 A2 = A1^t exp(-(r3 log|c| + m.xi0)/r2) = lim |s2| K^t.
Every sheet p with p4 = 0 (the coincidence branch) and |p - K xi0| bounded gives points,
two of them (z and -z): the multiplicity 2 of the corner.
Control: on a sheet with p4 = 1, Newton finds no point near P0.
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 80
PI = mp.pi
I = mp.mpc(0, 1)

c = mp.mpc('0.8', '0.3')
c1 = mp.mpc('0.7', '-0.4')
c2 = mp.mpc('-0.3', '0.5')
alpha, beta = mp.mpf('0.6'), mp.mpf('0.9')
mu = mp.mpf('0.35')
mvec = [mp.mpf('0.4'), mp.mpf('-0.25'), mp.mpf('0.15'), mp.mpf('0.2')]


def ell(y):
    return y[0] + alpha * y[1] + beta * y[2]


def Phi1(y):
    return y[3] * ell(y) + c1


def Phi2(y):
    return (y[0]**2 + y[1]**2 - y[2]**2 + mu * y[0] * y[3]
            + sum(mi * yi for mi, yi in zip(mvec, y)) + c2)


def part0():
    r"""Length of the scheme W-bar /\ {s1 = s2 = 0} (multiplicity of the corner)."""
    s1, s2, s3, s4 = sp.symbols('s1 s2 s3 s4')
    cc = sp.Rational(4, 5)  # the length does not depend on c != 0
    Id = [s1 - (s3 - cc)**2 - s2, s4 - 1 - s1, s1, s2]
    G = sp.groebner(Id, s1, s2, s3, s4, order='lex')
    print("Part 0. Groebner basis of W-bar /\\ O_sigma (c = 4/5):", list(G.exprs))
    print("  length = degree in s3 of the s3-generator =",
          sp.degree([g for g in G.exprs if g.free_symbols == {s3}][0], s3),
          "(2: not transverse, so W is not schoen)")
    # tangency of D1 and D2 at P0 in the coordinates (b, z) = (s2, s3 - c)
    print("  D1 = {b = -z^2}, D2 = {b = 0}: tangent at the origin.\n")


def solve_point(xi, K, p, sigma, z_ref=None, verbose=False):
    """Exponential point on sheet p, branch sigma (z or -z).  Unknowns L1 = log s1,
    L2 = log s2 (any branch); s3 = c + z, z = sigma sqrt(s1 - s2), s4 = 1 + s1."""
    p = [mp.mpf(v) for v in p]

    def ys(L1, L2, zr):
        s1, s2 = mp.exp(L1), mp.exp(L2)
        z = zr * mp.sqrt((s1 - s2) / zr**2)  # continuous branch near zr
        y = [L1 + 2 * PI * I * p[0], L2 + 2 * PI * I * p[1],
             mp.log(c + z) + 2 * PI * I * p[2], mp.log(1 + s1) + 2 * PI * I * p[3]]
        return y, s1, s2, z

    # leading-order start: row 1 for s1, real/imaginary row 2 for s2 (s3 = c, s4 = 1)
    lxi = ell(xi)
    r = [2 * xi[0], 2 * xi[1], -2 * xi[2], mu * xi[0]]
    delta = [p[j] - K * xi[j] for j in range(4)]
    s1_0 = -c1 / (2 * PI * I * K * lxi)
    L1_0 = mp.log(s1_0)
    cpp = sum(mi * xj for mi, xj in zip(mvec, xi))
    L2_0 = -(r[0] * L1_0 + r[2] * mp.log(c) + 2 * PI * I * sum(r[j] * delta[j]
             for j in range(4)) + cpp) / r[1]
    s2_0 = mp.exp(L2_0)
    zr = sigma * mp.sqrt(s1_0 - s2_0)

    def F(L1, L2):
        y, _, _, _ = ys(L1, L2, zr)
        return [Phi1(y), Phi2(y)]

    # stage 1: model with s3 = c fixed, to get a good start
    def F1(L1, L2):
        y = [L1 + 2 * PI * I * p[0], L2 + 2 * PI * I * p[1],
             mp.log(c) + 2 * PI * I * p[2], mp.log(1 + mp.exp(L1)) + 2 * PI * I * p[3]]
        return [Phi1(y), Phi2(y)]
    L1, L2 = mp.findroot(F1, (L1_0, L2_0))
    zr = sigma * mp.sqrt(mp.exp(L1) - mp.exp(L2))
    L1, L2 = mp.findroot(F, (L1, L2))
    y, s1, s2, z = ys(L1, L2, zr)
    res = max(abs(v) for v in F(L1, L2))
    S = [mp.exp(v) for v in y]
    wres = max(abs(S[0] - (S[2] - c)**2 - S[1]), abs(S[3] - 1 - S[0]))
    w = s2 / z**2
    return dict(y=y, s1=s1, s2=s2, z=z, w=w, res=res, wres=wres)


def constants(xi, t):
    lxi = ell(xi)
    r = [2 * xi[0], 2 * xi[1], -2 * xi[2], mu * xi[0]]
    cpp = sum(mi * xj for mi, xj in zip(mvec, xi))
    A1 = abs(c1) / (2 * PI * abs(lxi))
    A2 = A1**t * mp.exp(-(r[2] * mp.log(abs(c)) + cpp) / r[1])
    return A1, A2, r


def run_case(t, Ks):
    xi1, xi2 = -mp.mpf(t), mp.mpf(1)
    xi = [xi1, xi2, mp.sqrt(xi1**2 + xi2**2), mp.mpf(0)]
    A1, A2, r = constants(xi, t)
    print(f"Case t = {t}:  xi0 = ({mp.nstr(xi[0], 4)}, 1, {mp.nstr(xi[2], 6)}, 0),"
          f"  r.v_D1 = {mp.nstr(r[0], 4)}, r.v_E2 = {mp.nstr(2 * (r[0] + r[1]), 4)},"
          f"  r.v_D2 = {mp.nstr(r[1], 4)}")
    print(f"  predicted A1 = lim |s1|K = {mp.nstr(A1, 8)},  A2 = lim |s2|K^t = {mp.nstr(A2, 8)}")
    if t < 1:
        print(f"  corner D1/\\E2: predicted |1+w|K^(1-t) -> A1/A2 = {mp.nstr(A1 / A2, 8)},"
              f"  |z|K^(t/2) -> sqrt(A2) = {mp.nstr(mp.sqrt(A2), 8)}")
    elif t > 1:
        print(f"  corner E2/\\D2: predicted |z|K^(1/2) -> sqrt(A1) = {mp.nstr(mp.sqrt(A1), 8)},"
              f"  |w|K^(t-1) -> A2/A1 = {mp.nstr(A2 / A1, 8)}")
    else:
        print(f"  case (alpha) at E2: predicted |w/(1+w)| -> A2/A1 = {mp.nstr(A2 / A1, 8)},"
              f"  |z|^2 K |1+w| -> A1 = {mp.nstr(A1, 8)}")
    for K in Ks:
        K = mp.mpf(K)
        p = [mp.nint(K * xi[0]), mp.nint(K * xi[1]), mp.nint(K * xi[2]), 0]
        for sigma in (1, -1):
            try:
                P = solve_point(xi, K, p, sigma)
            except Exception as e:  # noqa
                print(f"  K=1e{int(mp.log10(K))} sigma={sigma:+d}: no convergence ({e})")
                continue
            s1, s2, z, w = P['s1'], P['s2'], P['z'], P['w']
            line = (f"  K=1e{int(mp.nint(mp.log10(K))):<2d} sigma={sigma:+d}: |s1|K={mp.nstr(abs(s1) * K, 8)}"
                    f"  |s2|K^t={mp.nstr(abs(s2) * K**t, 8)}")
            if t < 1:
                line += (f"  |1+w|K^(1-t)={mp.nstr(abs(1 + w) * K**(1 - t), 8)}"
                         f"  |z|K^(t/2)={mp.nstr(abs(z) * K**(mp.mpf(t) / 2), 8)}")
            elif t > 1:
                line += (f"  |z|K^(1/2)={mp.nstr(abs(z) * mp.sqrt(K), 8)}"
                         f"  |w|K^(t-1)={mp.nstr(abs(w) * K**(t - 1), 8)}")
            else:
                line += (f"  w={mp.nstr(w, 6)}  |w/(1+w)|={mp.nstr(abs(w / (1 + w)), 8)}"
                         f"  |z|^2K|1+w|={mp.nstr(abs(z)**2 * K * abs(1 + w), 8)}")
            line += f"  res={mp.nstr(P['res'], 2)}  onW={mp.nstr(P['wres'], 2)}"
            print(line)
    print()


def sheets_case():
    """t = 1/2: several sheets at one K, all on the coincidence branch p4 = 0."""
    t = mp.mpf('0.5')
    xi = [-t, mp.mpf(1), mp.sqrt(t**2 + 1), mp.mpf(0)]
    K = mp.mpf(10)**8
    base = [mp.nint(K * xi[j]) for j in range(3)]
    print("Sheets at t = 1/2, K = 1e8: every sheet with p4 = 0 gives two points.")
    for d in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (3, -2, 5), (-7, 4, -1)]:
        p = [base[0] + d[0], base[1] + d[1], base[2] + d[2], 0]
        out = []
        for sigma in (1, -1):
            P = solve_point(xi, K, p, sigma)
            out.append(f"sigma={sigma:+d}: |1+w|K^(1/2)={mp.nstr(abs(1 + P['w']) * mp.sqrt(K), 7)}"
                       f" res={mp.nstr(P['res'], 2)}")
        print(f"  offset {d}: " + "; ".join(out))
    print()


def control():
    """Sheet with p4 = 1: off the coincidence branch.  Newton from the analogous start."""
    t = mp.mpf('0.5')
    xi = [-t, mp.mpf(1), mp.sqrt(t**2 + 1), mp.mpf(0)]
    print("Control: p4 = 1 (not the coincidence branch), t = 1/2.")
    for K in [mp.mpf(10)**4, mp.mpf(10)**8]:
        p = [mp.nint(K * xi[0]), mp.nint(K * xi[1]), mp.nint(K * xi[2]), 1]
        try:
            P = solve_point(xi, K, p, 1)
            print(f"  K=1e{int(mp.nint(mp.log10(K)))}: Newton converged to |s1| = {mp.nstr(abs(P['s1']), 6)},"
                  f" |s2| = {mp.nstr(abs(P['s2']), 6)}, res = {mp.nstr(P['res'], 2)}"
                  f" (far from P0 if |s1| is not small)")
        except Exception as e:  # noqa
            print(f"  K=1e{int(mp.nint(mp.log10(K)))}: no convergence near P0 ({str(e)[:60]})")
    print()


if __name__ == '__main__':
    part0()
    Ks = [10**k for k in (2, 4, 6, 8, 10, 12)]
    run_case(mp.mpf('0.5'), Ks)
    run_case(mp.mpf(1), Ks)
    run_case(mp.mpf(2), Ks)
    sheets_case()
    control()
