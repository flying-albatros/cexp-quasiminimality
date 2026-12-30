"""
Example SR_5 and Proposition D2_A / Lemma FT of GLOBAL_N5.md.

n = 5, R = span(e4, e5), y' = (y1, y2, y3), z = (y4, y5).
  F1 = (y1 + y3)(y1 - 2 y3)(y1 - 3 y3),  F2 = (y2 + 2 y3)(y2 - 3 y3)(2 y2 - y3)
  X = {y4 + F1(y') = 0, y5 + F2(y') = 0}    (graph of z = -F(y'))
  W = {s2 = 1 + s1, s3 = 2 + s1, s5 = s1 + s4}
Part 0: the claims of Example SR_5 (cone, freeness, no invariant subtorus, (E) fails, c = 0).
Part 1: the data of Lemma FT at the puncture t -> oo of W' = {(t, 1+t, 2+t)}:
        u = 1/t, v_P = -(1,1,1), h'(u) = (1, 1+u, 1+2u), g = u s5 - u s4 - 1.
Part 2: exponential points on the sheets k = (0, 0, K) (kappa = e3, Lemma FT(b)) and k = 0,
        found by solving the two-term tie equations and refining on the full fibre equation
        G(L) = u e^{z5} - u e^{z4} - 1,  u = e^L,  y' = v_P L + log h'(u) + 2 pi i k,  z = -F(y').
"""
import mpmath as mp
import sympy as sp
import random
mp.mp.dps = 60
random.seed(3)

# ---------------- Part 0 -----------------
y1, y2, y3 = sp.symbols('y1 y2 y3')
F1 = (y1 + y3) * (y1 - 2 * y3) * (y1 - 3 * y3)
F2 = (y2 + 2 * y3) * (y2 - 3 * y3) * (2 * y2 - y3)
print("Part 0: Example SR_5")
sol = sp.solve([F1.subs(y3, 1), F2.subs(y3, 1)], [y1, y2], dict=True)
print("  lines of D through (a, b, 1):", sorted([(s[y1], s[y2]) for s in sol]),
      " count =", len(sol), " = d1*d2 =", sp.degree(F1, y1) * 3)
# lines with y3 = 0: F1(y1,y2,0) = y1^3, F2 = 2 y2^3 -> only 0, so all lines are listed
print("  F1, F2 at y3 = 0:", sp.expand(F1.subs(y3, 0)), ",", sp.expand(F2.subs(y3, 0)),
      "(no line of D in {y3 = 0})")
# freeness of X: y1, y2, y3, F1, F2 linearly independent modulo constants
mons = sp.Poly(F1, y1, y2, y3).monoms() + sp.Poly(F2, y1, y2, y3).monoms()
basis = sorted(set(mons) | {(1, 0, 0), (0, 1, 0), (0, 0, 1)})
rows = []
for f in [y1, y2, y3, F1, F2]:
    P = sp.Poly(f, y1, y2, y3)
    rows.append([P.coeff_monomial(m) for m in basis])
print("  rank of (y1, y2, y3, F1, F2) in the monomial basis:", sp.Matrix(rows).rank(),
      "(5: X free)")
# W: parametrised by (a, c): s = (a, 1+a, 2+a, c, a+c)
def sW(a, c):
    return [a, 1 + a, 2 + a, c, a + c]
def dlogW(a, c):
    s = sW(a, c)
    da = [1, 1, 1, 0, 1]
    dc = [0, 0, 0, 1, 1]
    return mp.matrix([[da[j] / s[j], dc[j] / s[j]] for j in range(5)])
def rc():
    return mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2))
pts = [(rc(), rc()) for _ in range(4)]
A = mp.matrix(5, 8)
for q, (a, c) in enumerate(pts):
    D = dlogW(a, c)
    for j in range(5):
        A[j, 2 * q], A[j, 2 * q + 1] = D[j, 0], D[j, 1]
U, S, V = mp.svd_c(A)
print("  singular values of [dlog T_pW, 4 points]:", [mp.nstr(x, 3) for x in S], "(rank 5: W free)")
B = mp.matrix(15, 8)
for q in range(1, 4):
    D0 = dlogW(*pts[0]); Dq = dlogW(*pts[q])
    for j in range(5):
        B[5 * (q - 1) + j, 0], B[5 * (q - 1) + j, 1] = D0[j, 0], D0[j, 1]
        B[5 * (q - 1) + j, 2 * q], B[5 * (q - 1) + j, 2 * q + 1] = -Dq[j, 0], -Dq[j, 1]
U, S, V = mp.svd_c(B)
print("  smallest singular value of the common-vector system:", mp.nstr(min(S), 4),
      "(> 0: W not invariant under a one-dimensional subtorus)")
# (E) fails at a real point of each component: L(xi) has zero z-part, and the s'-part of
# dlog T_sW has rank 1 (W' is a curve)
def gradF(yv):
    g1 = [sp.diff(F1, v).subs({y1: yv[0], y2: yv[1], y3: yv[2]}) for v in (y1, y2, y3)]
    g2 = [sp.diff(F2, v).subs({y1: yv[0], y2: yv[1], y3: yv[2]}) for v in (y1, y2, y3)]
    return [[float(x) for x in g1] + [0.0, 0.0], [float(x) for x in g2] + [0.0, 0.0]]
worst = 0
for (aa, bb) in [(-1, -2), (2, 3), (3, sp.Rational(1, 2))]:
    Lxi = mp.matrix(gradF((aa, bb, 1)))
    for _ in range(3):
        M2 = Lxi * dlogW(rc(), rc())
        worst = max(worst, abs(mp.det(M2)))
print("  max |det L(xi) dlog T_sW| over 3 components x 3 points:", mp.nstr(worst, 3),
      "((E) fails)")
print("  degree-2 parts of Phi_1, Phi_2: 0, 0  (c = 0: Theorem RO_2 has c~ constant)")

# ---------------- Part 1 -----------------
print("\nPart 1: Lemma FT data at the puncture t -> oo")
vP = [-1, -1, -1]
def Fnum(yv):
    a, b, c = yv
    return [(a + c) * (a - 2 * c) * (a - 3 * c), (b + 2 * c) * (b - 3 * c) * (2 * b - c)]
def DFnum(yv):
    a, b, c = yv
    d1 = [(a - 2 * c) * (a - 3 * c) + (a + c) * (a - 3 * c) + (a + c) * (a - 2 * c), 0,
          (a - 2 * c) * (a - 3 * c) - 2 * (a + c) * (a - 3 * c) - 3 * (a + c) * (a - 2 * c)]
    d2 = [0, (b - 3 * c) * (2 * b - c) + (b + 2 * c) * (2 * b - c) + 2 * (b + 2 * c) * (b - 3 * c),
          2 * (b - 3 * c) * (2 * b - c) - 3 * (b + 2 * c) * (2 * b - c) - (b + 2 * c) * (b - 3 * c)]
    return [d1, d2]
alpha = [-x for x in Fnum(vP)]
DA = [[-x for x in row] for row in DFnum(vP)]
print("  e = 3, alpha = A(v_P) =", alpha, " DA(v_P) =", DA,
      " rank =", sp.Matrix(DA).rank())
for phis in (5, 7):
    phi = mp.pi * phis / 6
    kap = [0, 0, 1]
    beta = [sum(DA[i][j] * kap[j] for j in range(3)) for i in range(2)]
    b = [mp.re(2j * mp.pi * mp.exp(1j * 2 * phi) * beta[i]) for i in range(2)]
    det = alpha[0] * b[1] - alpha[1] * b[0]
    print("  phi* = %d pi/6: cos(3 phi*) = %s, b(e3) = (%s, %s), det(alpha, b) = %s"
          % (phis, mp.nstr(mp.cos(3 * phi), 3), mp.nstr(b[0], 6), mp.nstr(b[1], 6), mp.nstr(det, 6)))

# ---------------- Part 2 -----------------
def data(L, k):
    u = mp.exp(L)
    yp = [-L + 2j * mp.pi * k[0], -L + mp.log(1 + u) + 2j * mp.pi * k[1],
          -L + mp.log(1 + 2 * u) + 2j * mp.pi * k[2]]
    dyp = [-1, -1 + u / (1 + u), -1 + 2 * u / (1 + 2 * u)]
    Fv = Fnum(yp)
    DF = DFnum(yp)
    z = [-Fv[0], -Fv[1]]
    dz = [-sum(DF[i][j] * dyp[j] for j in range(3)) for i in range(2)]
    E4, E5 = L + z[0], L + z[1]          # exponents of the terms -u e^{z4}, u e^{z5}
    return u, yp, z, E4, E5, 1 + dz[0], 1 + dz[1]

def normalised(L, k, pair):
    # G = e^{E5} - e^{E4} - 1, divided by the first term of the pair
    u, yp, z, E4, E5, dE4, dE5 = data(L, k)
    if pair == '40':      # divide by -1
        return 1 + mp.exp(E4) - mp.exp(E5), dE4 * mp.exp(E4) - dE5 * mp.exp(E5)
    if pair == '50':      # divide by -1
        return 1 + mp.exp(E4) - mp.exp(E5), dE4 * mp.exp(E4) - dE5 * mp.exp(E5)
    # '54': divide by -e^{E4}
    v = 1 + mp.exp(-E4) - mp.exp(E5 - E4)
    dv = -dE4 * mp.exp(-E4) - (dE5 - dE4) * mp.exp(E5 - E4)
    return v, dv

def tie(L, k, pair, m):
    u, yp, z, E4, E5, dE4, dE5 = data(L, k)
    if pair == '40':
        return E4 - 1j * mp.pi * (2 * m + 1), dE4
    if pair == '50':
        return E5 - 2j * mp.pi * m, dE5
    return E5 - E4 - 2j * mp.pi * m, dE5 - dE4

def newton(fun, L, it=80):
    for _ in range(it):
        v, dv = fun(L)
        if dv == 0:
            return None
        step = v / dv
        L = L - step
        if abs(step) < mp.mpf(10) ** (-45) * max(1, abs(L)):
            return L
        if abs(L) > 1e4:
            return None
    return None

def cubic_start(k, pair, m):
    # leading cubic in L of the tie equation at u = 0
    c = [2j * mp.pi * k[0], 2j * mp.pi * k[1], 2j * mp.pi * k[2]]
    Ls = sp.symbols('L')
    yp = [-Ls + sp.I * 2 * sp.pi * k[0], -Ls + sp.I * 2 * sp.pi * k[1], -Ls + sp.I * 2 * sp.pi * k[2]]
    f1 = sp.expand(((yp[0] + yp[2]) * (yp[0] - 2 * yp[2]) * (yp[0] - 3 * yp[2])))
    f2 = sp.expand(((yp[1] + 2 * yp[2]) * (yp[1] - 3 * yp[2]) * (2 * yp[1] - yp[2])))
    if pair == '40':
        expr = Ls - f1 - sp.I * sp.pi * (2 * m + 1)
    elif pair == '50':
        expr = Ls - f2 - 2 * sp.I * sp.pi * m
    else:
        expr = -f2 + f1 - 2 * sp.I * sp.pi * m
    coeffs = [complex(sp.N(cc, 30)) for cc in sp.Poly(expr, Ls).all_coeffs()]
    return [mp.mpc(r) for r in mp.polyroots(coeffs, maxsteps=200, extraprec=200)]

def check_point(L, k):
    u, yp, z, E4, E5, _, _ = data(L, k)
    y = yp + z
    s = [mp.exp(v) for v in y]
    Phi = [y[3] + Fnum(yp)[0], y[4] + Fnum(yp)[1]]
    big = max(abs(s[0]), abs(s[3]), abs(s[4]))
    resW = max(abs(s[1] - 1 - s[0]) / abs(s[0]), abs(s[2] - 2 - s[0]) / abs(s[0]),
               abs(s[4] - s[0] - s[3]) / big)
    terms = [abs(mp.exp(E5)), abs(mp.exp(E4)), mp.mpf(1)]
    return max(abs(Phi[0]), abs(Phi[1])), resW, terms, yp, z

def run_sheet(k, mlist, label):
    found = []
    for m in mlist:
        for pair in ('40', '50', '54'):
            for L0 in cubic_start(k, pair, m):
                if mp.re(L0) > -2:
                    continue
                L1 = newton(lambda L: tie(L, k, pair, m), L0)
                if L1 is None or mp.re(L1) > -2:
                    continue
                L2 = newton(lambda L: normalised(L, k, pair), L1)
                if L2 is None or mp.re(L2) > -2:
                    continue
                if any(abs(L2 - Lf) < mp.mpf(10) ** -20 for Lf, _ in found):
                    continue
                found.append((L2, pair))
    print("\n%s: sheet k = %s, %d tie values m, %d distinct zeros with Re L < -2"
          % (label, k, len(mlist), len(found)))
    worstX = worstW = 0
    pairs = {}
    for L, pair in found:
        rX, rW, terms, yp, z = check_point(L, k)
        worstX, worstW = max(worstX, rX), max(worstW, rW)
        srt = sorted(terms, reverse=True)
        pairs[pair] = pairs.get(pair, 0) + 1
    print("   zeros by tie: %s;  max |Phi(y)| = %s;  max relative residual on W = %s"
          % (pairs, mp.nstr(worstX, 3), mp.nstr(worstW, 3)))
    found.sort(key=lambda t: abs(t[0]))
    for L, pair in found[:: max(1, len(found) // 6)]:
        rX, rW, terms, yp, z = check_point(L, k)
        nyp = mp.sqrt(sum(abs(v) ** 2 for v in yp))
        nz = mp.sqrt(sum(abs(v) ** 2 for v in z))
        srt = sorted(terms, reverse=True)
        print("   L = %-34s arg L/pi = %7.4f  |z|/|y'| = %9.2f  third/second term = %8.1e  tie %s"
              % (mp.nstr(L, 10), float(mp.arg(L) / mp.pi), float(nz / nyp),
                 float(srt[2] / srt[1]), pair))
    return found

print("\nPart 2: exponential points of X x W at the puncture t -> oo, sheets k = (0, 0, k3)")
print("  Lemma FT(b) predicts ties at arg L = phi* + s1/rho, rho = |L|, where s1 is a breakpoint")
print("  of the upper envelope of the lines l_lambda(s) = sigma0 (lambda.a) s + lambda.b(k).")
lam = {'5': (0, 1), '4': (1, 0), '0': (0, 0)}
def predicted(k3, phi):
    sig0 = -3 * mp.im(mp.exp(3j * phi))
    beta = [k3 * DA[0][2], k3 * DA[1][2]]
    b = [mp.re(2j * mp.pi * mp.exp(2j * phi) * beta[i]) for i in range(2)]
    lines = {key: (sig0 * (l[0] * alpha[0] + l[1] * alpha[1]), l[0] * b[0] + l[1] * b[1])
             for key, l in lam.items()}
    out = {}
    for p1, p2 in (('4', '0'), ('5', '0'), ('5', '4')):
        (m1, c1), (m2, c2) = lines[p1], lines[p2]
        s1 = (c2 - c1) / (m1 - m2)
        top = m1 * s1 + c1
        if all(mm * s1 + cc <= top + 1e-20 for mm, cc in lines.values()):
            out[p1 + p2] = s1
    return out
def run_FT(k3, phis, rho, width=3):
    phi = mp.pi * phis / 6
    k = (0, 0, k3)
    pred = predicted(k3, phi)
    rows = []
    for pair, s1 in pred.items():
        L0 = rho * mp.exp(1j * (phi + s1 / rho))
        v0, _ = tie(L0, k, pair, 0)
        shift = 1 if pair == '40' else 0
        m0 = int(mp.nint((mp.im(v0) - shift * mp.pi) / (2 * mp.pi)))
        for m in range(m0 - width, m0 + width + 1):
            L1 = newton(lambda L: tie(L, k, pair, m), L0)
            if L1 is None:
                continue
            L2 = newton(lambda L: normalised(L, k, pair), L1)
            if L2 is None or abs(L2 - L0) > rho / 5:
                continue
            if any(abs(L2 - r[0]) < mp.mpf(10) ** -20 for r in rows):
                continue
            rX, rW, terms, yp, z = check_point(L2, k)
            nyp = mp.sqrt(sum(abs(v) ** 2 for v in yp))
            nz = mp.sqrt(sum(abs(v) ** 2 for v in z))
            srt = sorted(terms, reverse=True)
            rows.append((L2, pair, s1, rX, rW, srt[2] / srt[1], nz / nyp))
    print("  k3 = %2d, phi* = %d pi/6, rho = %4d: predicted ties %s"
          % (k3, phis, rho, {kk: mp.nstr(v, 5) for kk, v in pred.items()}))
    for pair in pred:
        rr = [r for r in rows if r[1] == pair]
        if not rr:
            print("     tie %s: no zero found" % pair)
            continue
        ss = [rho * (((mp.arg(r[0]) - phi + mp.pi) % (2 * mp.pi)) - mp.pi) for r in rr]
        print("     tie %s: %d zeros (of %d tie values m); rho(arg L - phi*) in [%s, %s]; "
              "max third/second term %s" % (pair, len(rr), 2 * width + 1,
              mp.nstr(min(ss), 5), mp.nstr(max(ss), 5), mp.nstr(max(r[5] for r in rr), 2)))
        print("        max |Phi(y)| = %s, max rel. residual on W = %s, min |z|/|y'| = %s,"
              " max Re L = %s" % (mp.nstr(max(r[3] for r in rr), 2),
              mp.nstr(max(r[4] for r in rr), 2), mp.nstr(min(r[6] for r in rr), 4),
              mp.nstr(max(mp.re(r[0]) for r in rr), 5)))
for k3 in (1, -1, 2):
    for phis in (5, 7):
        for rho in (50, 200, 800):
            run_FT(k3, phis, rho)
print("\nPart 3: the sheet k = 0 (kappa = 0, where b(kappa) = 0 and Lemma FT does not apply)")
for M0 in (10, 100, 1000, 10000):
    run_sheet((0, 0, 0), [M0 + j for j in range(4)] + [-M0 - j for j in range(4)],
              "k = 0, m near +-%d" % M0)
