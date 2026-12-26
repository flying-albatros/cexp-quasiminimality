"""Proposition NP (PRODUCTS_SURFACE.md, section 2e): weighted initial systems at a multiple real
component.  The case c == 0 with equal orders m = 3, where the next-order part vanishes along C'.

n = 4, C' = {y1 = y2 = 0}, S = (y1, y2), w = S(y)/(2 pi i).
    X:  Phi_i = Q_i(y1, y2) + B_i(y1, y2) L_i(y3, y4) + l_i(y) - x_i,  i = 1, 2,
        Q_i cubic forms (order 3 along C'), B_i, L_i linear forms, so Phi_{i,2} = B_i L_i has
        order 1 along C' and c_i = Phi_{i,2}(xi) = 0 on C'.
    W:  the generic plane of uo_check.py, at its corner s1 = s2 = 0 (N_sigma = I).
The weights: Phi_{i,3} has size K^{3 alpha}, Phi_{i,2} has size K^{1 + alpha}, Phi_{i,1} size K.
They tie at alpha = 1/2, and the initial system is I_i(W) = Q_i(W) + B_i(W) L_i(xi)/(2 pi i) = 0,
with 8 non-zero roots.  Prediction: (y1, y2) = 2 pi i K^{1/2} (W0 + O(K^{-1/2})).
"""
from mpmath import mp, mpc, mpf, exp, log, pi, findroot, nstr, fabs, im, re, polyroots

mp.dps = 60
I2PI = 2j * pi
a, b, c, d = mpc('0.7', '0.2'), mpc('-0.4', '0.5'), mpc('0.3', '-0.6'), mpc('0.9', '0.1')
Qc = [(mpc('1.0'), mpc('0.3', '0.1'), mpc('-0.5'), mpc('0.2', '-0.2')),     # y1^3, y1^2 y2, y1 y2^2, y2^3
      (mpc('0.4', '0.2'), mpc('1.0'), mpc('0.6', '-0.1'), mpc('-0.7'))]
Bc = [(mpc('0.8', '0.1'), mpc('-0.3')), (mpc('0.2'), mpc('0.9', '-0.2'))]
Lc = [(mpc('0.5', '0.2'), mpc('1.0')), (mpc('-0.6'), mpc('0.4', '0.3'))]
lc = [[mpc('0.2', '0.1'), mpc('-0.3'), mpc('0.5'), mpc('0.1', '0.3')],
      [mpc('-0.1'), mpc('0.4', '-0.2'), mpc('0.2'), mpc('-0.3', '0.1')]]
xs = [mpc('0.3', '-0.2'), mpc('-0.1', '0.4')]


def Q(i, u, v):
    q = Qc[i]
    return q[0] * u ** 3 + q[1] * u ** 2 * v + q[2] * u * v ** 2 + q[3] * v ** 3


def B(i, u, v):
    return Bc[i][0] * u + Bc[i][1] * v


def Lf(i, u, v):
    return Lc[i][0] * u + Lc[i][1] * v


def s34(s1, s2):
    r1, r2 = -(1 + s1 + s2), -(1 + 2 * s1 + 3 * s2)
    det = a * d - b * c
    return (r1 * d - b * r2) / det, (a * r2 - c * r1) / det


def ys(y1, y2, p3, p4):
    s3, s4 = s34(exp(y1), exp(y2))
    return [y1, y2, I2PI * p3 + log(s3), I2PI * p4 + log(s4)]


def eqs(y1, y2, p3, p4, K):
    y = ys(y1, y2, p3, p4)
    out = []
    for i in range(2):
        Phi = Q(i, y[0], y[1]) + B(i, y[0], y[1]) * Lf(i, y[2], y[3]) + \
            sum(lc[i][k] * y[k] for k in range(4)) - xs[i]
        out.append(Phi / (I2PI ** 3 * K ** mpf('1.5')))
    return out


xi = (mpf(1), mpf(2))                       # xi = (0, 0, 1, 2)
Lx = [Lf(i, xi[0], xi[1]) for i in range(2)]


def I(i, u, v):
    return Q(i, u, v) + B(i, u, v) * Lx[i] / I2PI


# non-zero roots of the initial system: W = r*(1, z): eliminate r^2 between the two equations
# Q_i(1,z) r^2 = -B_i(1,z) L_i/(2 pi i)  =>  Q_1(1,z) B_2(1,z) L_2 - Q_2(1,z) B_1(1,z) L_1 = 0 (degree 4)
def poly_coeffs():
    from mpmath import matrix
    # build the quartic in z numerically by interpolation
    zs = [mpc(k, 0.37 * k) for k in range(5)]
    vals = [Q(0, 1, z) * B(1, 1, z) * Lx[1] - Q(1, 1, z) * B(0, 1, z) * Lx[0] for z in zs]
    A = matrix([[z ** (4 - j) for j in range(5)] for z in zs])
    from mpmath import lu_solve
    return lu_solve(A, matrix(vals))


co = poly_coeffs()
roots = polyroots([co[j] for j in range(5)], maxsteps=200, extraprec=200)
cands = []
for z in roots:
    r2 = -B(0, 1, z) * Lx[0] / (I2PI * Q(0, 1, z))
    for sgn in (1, -1):
        r = sgn * r2 ** mpf('0.5')
        W0 = (r, r * z)
        res = max(fabs(I(0, *W0)), fabs(I(1, *W0)))
        ok = im(W0[0]) > 0 and im(W0[1]) > 0
        cands.append((W0, res, ok))
print("non-zero roots of the initial system (residual, Im in open quadrant):")
for W0, res, ok in cands:
    print("   W0 = (%-26s, %-26s)  |I| = %-9s %s" % (nstr(W0[0], 8), nstr(W0[1], 8), nstr(res, 2), ok))
W0 = [w for w, r_, ok in cands if ok][0]
print("using W0 =", nstr(W0[0], 8), nstr(W0[1], 8))
print("%8s %26s %26s %11s %12s %10s %10s" % ("K", "W1", "W2", "|W - W0|", "log10|s1|",
                                            "resid", "e^y on W"))
for e in [4, 6, 8, 10, 12, 14]:
    K = mpf(10) ** e
    p3, p4 = K * xi[0], K * xi[1]
    sc = I2PI * K ** mpf('0.5')
    sol = findroot(lambda u, v: eqs(u, v, p3, p4, K), [sc * W0[0], sc * W0[1]], tol=mpf(10) ** -45,
                   maxsteps=80)
    y1, y2 = sol[0], sol[1]
    W = (y1 / sc, y2 / sc)
    r = max(fabs(v) for v in eqs(y1, y2, p3, p4, K))
    y = ys(y1, y2, p3, p4)
    s = [exp(v) for v in y]
    onW = max(fabs(1 + s[0] + s[1] + a * s[2] + b * s[3]), fabs(1 + 2 * s[0] + 3 * s[1] + c * s[2] + d * s[3]))
    print("%8s %26s %26s %11s %12s %10s %10s" % ("1e%d" % e, nstr(W[0], 9), nstr(W[1], 9),
          nstr(fabs(W[0] - W0[0]) + fabs(W[1] - W0[1]), 3), nstr(re(y1) / log(mpf(10)), 6),
          nstr(r, 3), nstr(onW, 3)))
