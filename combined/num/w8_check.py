"""Numerical check for Lemma W8 (PRODUCTS_SURFACE.md section 2h): a degenerate ray contact of
corank one is a wall contact, and Corollary FK1 of FACE_KRONECKER.md gives exponential points
unless every neighbour of the ray lies in R(zeta)^perp or R(zeta) is rational with an omitted
value.  The test case is the real hyperplane case of Lemma W7(b), where every maximal cone of
Trop(W) lies on one side of H_R, so that no cone carries an E_m contact at all.

Setting (n = 4).  phi = (0, 0, 1, sqrt 2), H = phi^perp (x) C, an irrational real hyperplane.
    X = { y3 + sqrt2 y4 + c1 = 0,  Q(y) + lam.y + c2 = 0 },   Q(y) = y.A y, A complex symmetric,
so C = C' = H cap {Q = 0} is a quadric cone in H, without real points (Im A > 0 on H_R).
W = C1 x C2 with C1 = {s2 = A1 + B1 s1}, C2 = {s4 = A2 + B2 s3}: the nine cones cone(v, w),
v in {e1, e2, -e1-e2} (phi = 0), w in {e3, e4, -e3-e4} (phi = 1, sqrt 2, -1 - sqrt 2), each on
one side of H_R.  X is free: H is irrational.
Checks:
  1. C has no real points; Re(C') = H_R (random targets are reached); every cone lies on one side
     of H_R, so no cone has a contact in its relative interior (Lemma W7(b)).
  2. The contacts on the ray e1 form a one-parameter family zeta = -e1 + i y (y in H_R, Q = 0).
     At a generic one: R(zeta) = R phi (dim 1), kappa = 0 and the height <phi, Re> vanishes on C'
     identically (degenerate in the sense of Corollary W6'), and (b): L e1 != 0.
  3. Corollary FK1 at the wall e1: Lambda = phi E = (0, 1, sqrt 2), a_P = 1, sqrt 2, -1 - sqrt 2,
     H = closure(Z + sqrt2 Z) = R.  h(s3) = log s3 + sqrt2 log(A2 + B2 s3) + c1 on Gamma_e1 = C2.
     A point s3* with Re h = 0, kappa in Z^3 with |kappa - K theta0| bounded and
     kappa3 + sqrt2 kappa4 close to -Im h(s3*)/2 pi, then exact exponential points
     y = (w, log(A1 + B1 e^w) + 2 pi i k2, log s3 + 2 pi i k3, log(A2 + B2 s3) + 2 pi i k4),
     w ~ K omega0, for K = 10^4 ... 10^10.
"""
from mpmath import (mp, mpf, mpc, matrix, findroot, nstr, re, im, fabs, pi, exp, log, sqrt,
                    lu_solve, floor, nint)
import random

mp.dps = 50
I2PI = 2j * pi
rnd = random.Random(5)
S2 = sqrt(2)
PHI = [mpf(0), mpf(0), mpf(1), S2]
# A = AR + i AI, AI positive definite on H_R
AR = matrix([[mpf('0.7'), mpf('0.2'), mpf('-0.4'), mpf('0.1')],
             [mpf('0.2'), mpf('-0.5'), mpf('0.3'), mpf('0.6')],
             [mpf('-0.4'), mpf('0.3'), mpf('0.9'), mpf('-0.2')],
             [mpf('0.1'), mpf('0.6'), mpf('-0.2'), mpf('-0.8')]])
AI = matrix([[mpf('1.0'), mpf('0.1'), mpf('0.2'), mpf('0')],
             [mpf('0.1'), mpf('1.2'), mpf('-0.1'), mpf('0.3')],
             [mpf('0.2'), mpf('-0.1'), mpf('0.8'), mpf('0.1')],
             [mpf('0'), mpf('0.3'), mpf('0.1'), mpf('1.1')]])
A = matrix(4, 4)
for a in range(4):
    for b in range(4):
        A[a, b] = mpc(AR[a, b], AI[a, b])
LAM = [mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')]
C1, C2 = mpc('0.25', '0.1'), mpc('-0.15', '0.3')
A1c, B1c = mpc('0.8', '0.3'), mpc('-0.6', '0.5')
A2c, B2c = mpc('0.5', '-0.7'), mpc('1.1', '0.2')


def dot(u, v):
    return sum(u[i] * v[i] for i in range(4))


def Qf(y):
    return sum(y[a] * A[a, b] * y[b] for a in range(4) for b in range(4))


def gradQ(y):
    return [2 * sum(A[a, b] * y[b] for b in range(4)) for a in range(4)]


# basis of H_R: e1, e2, h3 = (0, 0, sqrt2, -1)
HB = [[mpf(1), 0, 0, 0], [0, mpf(1), 0, 0], [0, 0, S2, mpf(-1)]]


def hvec(c):
    return [sum(c[k] * HB[k][r] for k in range(3)) for r in range(4)]


print("=" * 100)
# 1. no real points: min |Q| on the unit sphere of H_R; Im Q > 0 there
mn = mpf(10)
for _ in range(4000):
    c = [mpf(rnd.gauss(0, 1)) for _ in range(3)]
    x = hvec(c)
    nx = sqrt(dot(x, x))
    x = [t / nx for t in x]
    mn = min(mn, im(Qf(x)))
print("1. Im Q on the unit sphere of H_R >= %s (sampled): C' = H cap {Q = 0} has no real points"
      % nstr(mn, 3))
assert mn > 0
# Re(C') = H_R: random targets x in H_R are real parts of points of C'


def reach(x):
    # zeta = x + i y, y in H_R (3 real unknowns, fix y1 = 0.37), Q(zeta) = 0 (2 real equations)
    def eqs(b, c):
        y = hvec([mpf('0.37'), b, c])
        z = [x[r] + 1j * y[r] for r in range(4)]
        q = Qf(z)
        return [re(q), im(q)]
    best = None
    for st in [(0.5, 0.5), (-0.5, 0.5), (0.5, -0.5), (-0.5, -0.5), (1.5, 0.1), (-1.5, -0.1),
               (0.1, 1.5), (0.1, -1.5)]:
        try:
            s = findroot(eqs, [mpf(st[0]), mpf(st[1])], tol=mpf(10) ** -40)
            best = s
            break
        except Exception:
            continue
    return best


nreach = 0
NT = 40
for _ in range(NT):
    c = [mpf(rnd.gauss(0, 1)) for _ in range(3)]
    x = hvec(c)
    if reach(x) is not None:
        nreach += 1
print("   Re(C') = H_R: %d of %d random targets in H_R reached (with Im z1 fixed; Lemma W7(b))"
      % (nreach, NT))
assert nreach >= NT * 3 // 4
RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}
print("   phi on the rays: %s;  %s" % (
    ", ".join("%s: %s" % (k, nstr(dot(PHI, v), 3)) for k, v in RAYS1.items()),
    ", ".join("%s: %s" % (k, nstr(dot(PHI, v), 3)) for k, v in RAYS2.items())))
print("   so each of the nine cones lies on one side of H_R and none meets it in its relative"
      " interior: no E_m contact")

# 2. contacts on the ray e1: zeta = -e1 + i y, y in H_R


def ray_contact(c3, start):
    # zeta = -e1 + i y, y = y1 e1 + y2 e2 + c3 h3 in H_R; solve Q(zeta) = 0 for (y1, y2)
    def eqs(y1, y2):
        y = hvec([y1, y2, c3])
        z = [-1 + 1j * y[0], 1j * y[1], 1j * y[2], 1j * y[3]]
        q = Qf(z)
        return [re(q), im(q)]
    s = findroot(eqs, [mpf(start[0]), mpf(start[1])], tol=mpf(10) ** -45)
    y = hvec([s[0], s[1], c3])
    return [-1 + 1j * y[0], 1j * y[1], 1j * y[2], 1j * y[3]]


starts = [(a, b) for a in (-2, -1, -0.5, 0.5, 1, 2) for b in (-2, -1, -0.5, 0.5, 1, 2)]
start = None
for st in starts:
    try:
        ray_contact(mpf('0.3'), st)
        start = st
        break
    except Exception:
        continue
assert start is not None
fam = []
prev = start
for c3 in [mpf('0.3'), mpf('0.32'), mpf('0.34'), mpf('0.36')]:
    z = ray_contact(c3, prev)
    fam.append(z)
    prev = (im(z[0]), im(z[1]))
print("2. Contacts on the ray e1 (Re zeta = -e1), a one-parameter family; four of them:")
for z in fam:
    print("   zeta = (%s, %s, %s, %s)" % tuple(nstr(t, 5) for t in z))
z0 = fam[1]
L1 = PHI
L2 = gradQ(z0)
# real dimension of T cap R^4: T = ker (phi, gradQ)
import numpy as np
Mre = np.array([[float(L1[r]) for r in range(4)], [float(re(L2[r])) for r in range(4)],
                [float(im(L2[r])) for r in range(4)]])
sv = np.linalg.svd(Mre)[1]
print("   at zeta0 = %s-th: singular values of the real rows (phi, Re dQ, Im dQ): %s -> dim R = 1,"
      " R = R phi" % (2, ", ".join("%.3g" % x for x in sv)))
assert sv[-1] > 1e-6
print("   kappa = 0: the equation with gradient phi is G = phi.y, linear, so <phi, Re zeta> = 0 on"
      " all of C' (height identically 0)")
Le1 = [dot(L1, [1, 0, 0, 0]), dot(L2, [1, 0, 0, 0])]
print("   (b): L e1 = (%s, %s) != 0, so rank(L V_tau) = 1" % (nstr(Le1[0], 3), nstr(Le1[1], 4)))
assert fabs(Le1[1]) > 1e-3

# 3. Corollary FK1 at the wall e1
lam_ = [PHI[1], PHI[2], PHI[3]]
aP = [dot(PHI, RAYS2[k]) for k in ("e3", "e4", "-e3-e4")]
print("3. FK1 at the wall e1: Lambda = phi E = (%s, %s, %s); a_P = %s (sum %s); H = closure(Z +"
      " sqrt2 Z) = R" % (nstr(lam_[0], 3), nstr(lam_[1], 3), nstr(lam_[2], 4),
                         ", ".join(nstr(x, 4) for x in aP), nstr(sum(aP), 2)))
th0 = [im(z0[r]) / (2 * pi) for r in range(4)]
om0 = z0[0]
print("   theta0 = (%s, %s, %s), Lambda theta0 = %s (Euler), omega0 = %s" % (
    nstr(th0[1], 5), nstr(th0[2], 5), nstr(th0[3], 5), nstr(th0[2] + S2 * th0[3], 3),
    nstr(om0, 5)))


def hfun(s3):
    return log(s3) + S2 * log(A2c + B2c * s3) + C1


# a point s3* with Re h = 0
s3s = findroot(lambda r: re(hfun(mpc(r, '0.4'))), mpf('0.5'))
s3s = mpc(s3s, '0.4')
dh = 1 / s3s + S2 * B2c / (A2c + B2c * s3s)
tstar = -im(hfun(s3s)) / (2 * pi)
print("   s3* = %s on Gamma_e1 = C2: Re h(s3*) = %s, h'(s3*) = %s, target kappa3 + sqrt2 kappa4 ="
      " %s" % (nstr(s3s, 6), nstr(re(hfun(s3s)), 2), nstr(dh, 4), nstr(tstar, 6)))
assert fabs(dh) > 1e-3


def lg(zz, z0_):
    return log(z0_) + log(zz / z0_)


print("    %12s %8s %22s %10s %11s %10s %10s" % ("K", "delta", "k3+sqrt2 k4 - target", "|s3-s3*|",
                                                  "|w/K-om0|", "residual", "W defect"))
pts = []
for j in range(7):
    K = 10 ** (4 + j)
    base = [int(nint(K * th0[r])) for r in range(4)]
    best = None
    for rad in range(0, 61):            # the smallest box |delta| <= rad with an error < 0.02
        for d3 in range(-rad, rad + 1):
            for d4 in range(-rad, rad + 1):
                if max(abs(d3), abs(d4)) != rad:
                    continue
                err = fabs(base[2] + d3 + S2 * (base[3] + d4) - tstar)
                if err < 0.02 and (best is None or err < best[0]):
                    best = (err, d3, d4)
        if best is not None:
            break
    err, d3, d4 = best
    k2, k3, k4 = base[1], base[2] + d3, base[3] + d4
    # equation (1): exact on the curve
    s3 = findroot(lambda s: hfun(s) + I2PI * (k3 + S2 * k4), s3s, tol=mpf(10) ** -45)
    s4 = A2c + B2c * s3

    def yv(w):
        return [w, lg(A1c + B1c * exp(w), A1c) + I2PI * k2, log(s3) + I2PI * k3,
                log(s4) + I2PI * k4]

    def Phi2(w):
        y = yv(w)
        return Qf(y) + dot(LAM, y) + C2
    w = findroot(Phi2, K * om0, tol=mpf(10) ** -40, maxsteps=200)
    y = yv(w)
    r1 = fabs(y[2] + S2 * y[3] + C1)
    r2 = fabs(Phi2(w)) / K ** 2
    sv_ = [exp(t) for t in y]
    dW = max(fabs(sv_[1] - (A1c + B1c * sv_[0])) / (fabs(sv_[1]) + fabs(A1c)),
             fabs(sv_[3] - (A2c + B2c * sv_[2])) / (fabs(sv_[3]) + fabs(A2c)))
    pts.append(y)
    print("    %12d %8s %22s %10s %11s %10s %10s" % (
        K, "(%d,%d)" % (d3, d4), nstr(k3 + S2 * k4 - tstar, 3), nstr(fabs(s3 - s3s), 3),
        nstr(fabs(w / K - om0), 3), nstr(max(r1, r2), 2), nstr(dW, 2)))
    assert re(w) < 0 and max(r1, r2) < 1e-30 and dW < 1e-30 and fabs(s3 - s3s) < 0.05
    assert fabs(w / K - om0) < 200.0 / K
print("=" * 100)
print("The real hyperplane case of Lemma W7(b) with every cone on one side of H_R has no E_m")
print("contact, but its ray contacts are wall contacts with irrational Lambda, and Corollary FK1")
print("gives exponential points y = K zeta0 + O(1), with e^y running into the boundary curve of W")
print("at the ray e1.")
