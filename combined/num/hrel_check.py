"""Numerical check for Theorem H (PRODUCTS_SURFACE.md section 2i), step 2: at a component C'
without real points, a ray whose contact set is infinite.  Lemma H says that the contact set of
a bad component must carry a 1-cycle.  Here it is a closed loop of contacts over one ray, so the
projection of C' from the ray is real; the generic contact on the loop is a corank-one wall
contact with a moving real covector, and Lemma W8 (Corollary FK1) gives exponential points.

Setting (n = 4), coordinates y = (y1, w) with w = (y2, y3, y4):
    X = { y1 - alpha.w = x1,  y2^2 + y3^2 - y4^2 + lam.y = x2 },
    alpha = (0.3, -0.5, 0.2 + i),  so Im(alpha) = (0, 0, 1).
C = C' = {y1 = alpha.w, w in D} with D = {w2^2 + w3^2 = w4^2}, a real conic cone.  C' has no real
points: y real in C' gives Im(alpha.w) = w4 = 0, then w2^2 + w3^2 = 0, so y = 0.  The projection
of C' from e1 is D, which is real and not a plane.  W = C1 x C2, C1 = {s2 = A1 + B1 s1},
C2 = {s4 = A2 + B2 s3}; the star of the ray e1 is {e3, e4, -e3-e4}.
Checks:
  1. The contacts of C' on -R_+ e1 are exactly zeta(t) = (-1 + i alpha_R.eta, i eta),
     eta = (cos t, sin t, 1): a closed loop (every converged random solve of Re zeta = -e1, with
     a random real linear condition added, lands on it).
  2. Along the loop R(zeta(t)) = R n0(t) with n0(t) proportional to (0, cos t, sin t, -1): one
     real row, moving with t (so rational for at most countably many t), n0(e1) = 0, L e1 != 0;
     a_P = n0(e3), n0(e4), n0(-e3-e4) are not all 0 (no flat star).
  3. FK1 at the wall e1, at t0 = 0.7: Lambda = n0 E, c' = l c, h(s3) = Lambda.log(A1, s3,
     A2 + B2 s3) + c' on Gamma_e1 = C2; a point s3* with Re h = 0, kappa = nint(K theta0) + delta
     with Lambda.kappa close to -Im h(s3*)/2 pi, then exact exponential points
     y = (w, log(A1 + B1 e^w) + 2 pi i k2, log s3 + 2 pi i k3, log(A2 + B2 s3) + 2 pi i k4),
     w ~ K omega0, for K = 10^4 ... 10^9.
"""
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, nint,
                    cos, sin, sqrt)
import random

mp.dps = 50
I2PI = 2j * pi
rnd = random.Random(11)
AL = [mpc('0.3', 0), mpc('-0.5', 0), mpc('0.2', 1)]
LAM = [mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')]
X1, X2 = mpc('0.25', '0.1'), mpc('-0.15', '0.3')
A1c, B1c = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2c, B2c = mpc('0.5', '-0.7'), mpc('1.1', '0.2')


def ftop(y):
    return [y[0] - sum(AL[k] * y[k + 1] for k in range(3)), y[1] ** 2 + y[2] ** 2 - y[3] ** 2]


def Lmat(y):
    return [[mpc(1), -AL[0], -AL[1], -AL[2]], [mpc(0), 2 * y[1], 2 * y[2], -2 * y[3]]]


def Phi(y):
    t = ftop(y)
    return [t[0] - X1, t[1] + sum(LAM[r] * y[r] for r in range(4)) - X2]


def zeta(t):
    eta = [cos(t), sin(t), mpf(1)]
    return [mpc(-1, sum(re(AL[k]) * eta[k] for k in range(3)))] + [mpc(0, x) for x in eta]


def n0_of(L):
    """The real covector in the complex row space of L (dim R = 1), normalised, and the
    singular values of the real 4 x 4 matrix of the conditions."""
    M = matrix([[im(L[0][r]), re(L[0][r]), im(L[1][r]), re(L[1][r])] for r in range(4)])
    U, S, V = mp.svd_r(M)
    k = [V[3, c] for c in range(4)]
    a_, b_ = mpc(k[0], k[1]), mpc(k[2], k[3])
    comb = [a_ * L[0][r] + b_ * L[1][r] for r in range(4)]
    n = [re(x) for x in comb]
    nm = max(fabs(x) for x in n)
    return [x / nm for x in n], max(fabs(im(x)) for x in comb) / nm, S, (a_ / nm, b_ / nm)


print("=" * 100)
print("1. The contacts of C' on -R_+ e1 form the closed loop zeta(t):")
for j in range(8):
    t = 2 * pi * j / 8
    z = zeta(t)
    res = max(fabs(x) for x in ftop(z))
    print("   t = %5s  Re zeta = (%s, %s, %s, %s)  |Phi_top| = %s" % (
        nstr(t, 3), nstr(re(z[0]), 3), nstr(re(z[1]), 2), nstr(re(z[2]), 2), nstr(re(z[3]), 2),
        nstr(res, 2)))
    assert res < 1e-45 and fabs(re(z[0]) + 1) < 1e-45 and max(fabs(re(z[r])) for r in (1, 2, 3)) < 1e-45
# completeness: zeta = -e1 + i u, u real; three real conditions; cut by a random linear one
worst = mpf(0)
nconv = 0
for trial in range(40):
    g = [mpf(rnd.uniform(-1, 1)) for _ in range(4)]
    g0 = mpf(rnd.uniform(-0.5, 0.5))

    def eqs(u1, u2, u3, u4):
        z = [mpc(-1, u1), mpc(0, u2), mpc(0, u3), mpc(0, u4)]
        f = ftop(z)
        return [re(f[0]), im(f[0]), re(f[1]), g[0] * u1 + g[1] * u2 + g[2] * u3 + g[3] * u4 - g0]
    try:
        u = findroot(eqs, [mpf(rnd.uniform(-2, 2)) for _ in range(3)] + [mpf(rnd.uniform(0.5, 1.5))],
                     tol=mpf(10) ** -40)
    except Exception:
        continue
    dev = max(fabs(u[3] - 1), fabs(u[1] ** 2 + u[2] ** 2 - 1),
              fabs(u[0] - sum(re(AL[k]) * u[k + 1] for k in range(3))))
    worst = max(worst, dev)
    nconv += 1
print("   %d of 40 random solves of {Phi_top = 0, Re zeta = -e1} converge, all on the loop (u4 = 1,"
      " u2^2 + u3^2 = 1, u1 = alpha_R.(u2,u3,u4)), max deviation %s" % (nconv, nstr(worst, 2)))
assert worst < 1e-35 and nconv >= 15

print("2. Along the loop: R(zeta(t)) = R n0(t), one real row, moving with t:")
for j in range(6):
    t = mpf('0.7') + 2 * pi * j / 6
    z = zeta(t)
    L = Lmat(z)
    n0, imr, S, _ = n0_of(L)
    phi = [mpf(0), cos(t), sin(t), mpf(-1)]
    pm = max(fabs(x) for x in phi)
    sgn = 1 if n0[3] * phi[3] > 0 else -1
    dev = max(fabs(sgn * n0[r] - phi[r] / pm) for r in range(4))
    aP = [n0[2], n0[3], -n0[2] - n0[3]]
    print("   t = %5s  sing. values %s  n0 = (%s)  |n0 - phi_t| = %s  a_P = %s" % (
        nstr(t, 3), ", ".join(nstr(x, 3) for x in S), ", ".join(nstr(x, 4) for x in n0),
        nstr(dev, 2), ", ".join(nstr(x, 3) for x in aP)))
    assert S[2] > 1e-3 and S[3] < 1e-40 and imr < 1e-40 and dev < 1e-40
    assert fabs(n0[0]) < 1e-40 and max(fabs(x) for x in aP) > 1e-3
    assert max(fabs(L[0][0]), fabs(L[1][0])) > 1e-3          # (b): L e1 != 0

# 3. The wall chart at t0
t0 = mpf('0.7')
z0 = zeta(t0)
L = Lmat(z0)
n0, imr, S, (la, lb) = n0_of(L)
Lam = [n0[1], n0[2], n0[3]]
th0 = [im(z0[r]) / (2 * pi) for r in range(4)]
om0 = z0[0]
c = [-X1, sum(LAM[r] * z0[r] for r in range(4))]
cpr = la * c[0] + lb * c[1]
print("3. FK1 at t0 = 0.7: Lambda = (%s), Lambda.theta0 = %s (Euler), omega0 = %s, c' = %s" % (
    ", ".join(nstr(x, 6) for x in Lam), nstr(sum(Lam[k] * th0[k + 1] for k in range(3)), 2),
    nstr(om0, 6), nstr(cpr, 6)))
assert fabs(sum(Lam[k] * th0[k + 1] for k in range(3))) < 1e-40
assert fabs(la * L[0][0] + lb * L[1][0]) < 1e-40      # l L kills e1


def hfun(s3):
    return Lam[0] * log(A1c) + Lam[1] * log(s3) + Lam[2] * log(A2c + B2c * s3) + cpr


r3 = findroot(lambda x: re(hfun(mpc(x, '0.4'))), mpf('0.6'))
s3s = mpc(r3, '0.4')
dh = Lam[1] / s3s + Lam[2] * B2c / (A2c + B2c * s3s)
tgt = -im(hfun(s3s)) / (2 * pi)
print("   s3* = %s: Re h = %s, h' = %s; target for Lambda.kappa: %s" % (
    nstr(s3s, 6), nstr(re(hfun(s3s)), 2), nstr(dh, 4), nstr(tgt, 6)))
assert fabs(re(hfun(s3s))) < 1e-40 and fabs(dh) > 1e-3


def lg(zz, z0_):
    return log(z0_) + log(zz / z0_)


print("    %12s %12s %14s %10s %11s %10s %10s" % ("K", "delta", "Lam.k - tgt", "|s3-s3*|",
                                                  "|w/K-om0|", "res/K", "W defect"))
for j in range(6):
    K = 10 ** (4 + j)
    base = [int(nint(K * th0[r])) for r in range(4)]
    best = None
    for rad in range(0, 25):
        for d2 in range(-rad, rad + 1):
            for d3 in range(-rad, rad + 1):
                for d4 in range(-rad, rad + 1):
                    if max(abs(d2), abs(d3), abs(d4)) != rad:
                        continue
                    kk = [base[1] + d2, base[2] + d3, base[3] + d4]
                    err = fabs(sum(Lam[q] * kk[q] for q in range(3)) - tgt)
                    if err < 0.02 and (best is None or err < best[0]):
                        best = (err, d2, d3, d4)
        if best is not None:
            break
    err, d2, d3, d4 = best
    k2, k3, k4 = base[1] + d2, base[2] + d3, base[3] + d4

    def yv(w, s3):
        return [w, lg(A1c + B1c * exp(w), A1c) + I2PI * k2, log(s3) + I2PI * k3,
                log(A2c + B2c * s3) + I2PI * k4]
    sol = findroot(lambda w, s3: Phi(yv(w, s3)), [K * om0, s3s], tol=mpf(10) ** -35, maxsteps=300)
    w, s3 = sol[0], sol[1]
    y = yv(w, s3)
    f = Phi(y)
    res = max(fabs(f[0]), fabs(f[1]) / K)
    sv_ = [exp(t) for t in y]
    dW = max(fabs(sv_[1] - (A1c + B1c * sv_[0])) / (fabs(sv_[1]) + fabs(A1c)),
             fabs(sv_[3] - (A2c + B2c * sv_[2])) / (fabs(sv_[3]) + fabs(A2c)))
    print("    %12d %12s %14s %10s %11s %10s %10s" % (
        K, "(%d,%d,%d)" % (d2, d3, d4), nstr(sum(Lam[q] * [k2, k3, k4][q] for q in range(3)) - tgt, 3),
        nstr(fabs(s3 - s3s), 3), nstr(fabs(w / K - om0), 3), nstr(res, 2), nstr(dW, 2)))
    assert re(w) < 0 and res < 1e-30 and dW < 1e-30 and fabs(s3 - s3s) < 0.1
    assert fabs(w / K - om0) < 300.0 / K
print("=" * 100)
print("The contact set of C' over the ray e1 is a closed loop (a 1-cycle, as Lemma H requires);")
print("its generic point is a corank-one wall contact with a moving real covector, and Corollary")
print("FK1 gives exponential points there (Theorem H, step 2).")
