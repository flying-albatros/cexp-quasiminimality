"""
tg_check.py -- Example TG of NONSCHON_N4.md (section 9): charts on an snc model of a non-schoen surface.

W = {s3 = s2 - 2 s1 + 1, s4 = s2 - s1^2} in (C^x)^4: the graph of (f, g) = (b - 2a + 1, b - a^2)
over (a, b) = (s1, s2). V(f) and V(g) are tangent at (1, 1), so over the cone span(e3, e4) the
tropical compactification has a non-reduced corner, and W is not schoen. Two blow-ups give an
snc model with divisors  Vf~ (v = e3), Vg~ (v = e4), E2 (v = 2(e3+e4), coset type),
E~ (v = e3+e4, point type).
  chart A (alpha, phi2), E2 = {alpha = 0}, Vf~ = {phi2 = 0}:
      s = (1+alpha, 1+2alpha+alpha^2 phi2, alpha^2 phi2, alpha^2 (phi2-1))
  chart B (phi1, psi), E2 = {phi1 = 0}, E~ = {psi = 0}:
      s = (1+phi1 psi, 1+2phi1 psi+phi1^2 psi, phi1^2 psi, phi1^2 psi (1-psi))

Part 0. Structure: the charts lie on W; the number of points of W over (s3, s4) = (c3 t^3, c4 t)
        near (1, 1) is 2 = [Z^2 : Z v1 + Z v2] for v1 = 2(e3+e4), v2 = e3.
Part 1. Theorem E_m at the independent corner Vf~ cap E2 (cone(2(e3+e4), e3), index 2).
Part 2. Lemma WD at the coset-type divisor E2: a contact pinned on the lower ray R+(e3+e4),
        irrational wall n0 = (sqrt2, sqrt3, 1, -1).  No E_m contact exists at span(e3, e4).
Part 3. Theorem LSD(II.b) at the dependent corner E2 cap E~: rational wall q = e3* - e4*, the value
        w* = 1 of s3/s4 is omitted on E2 minus its corners, and s3/s4 - 1 = psi * unit (the case
        where the first-order node chart is empty); the points run in at |psi| ~ 1/K.
"""
import mpmath as mp
import random

mp.mp.dps = 80
random.seed(20261229)
I2PI = 2j * mp.pi


def rc(s=1.0):
    return mp.mpc(random.uniform(-s, s), random.uniform(-s, s))


def rr(s=1.0):
    return mp.mpf(random.uniform(-s, s))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def W_res(s):
    return max(abs(s[2] - (s[1] - 2 * s[0] + 1)), abs(s[3] - (s[1] - s[0] ** 2)))


def quad(M, z):
    return sum(M[i][j] * z[i] * z[j] for i in range(4) for j in range(4))


def grad_quad(M, z):
    return [sum((M[i][j] + M[j][i]) * z[j] for j in range(4)) for i in range(4)]


def random_quad_through(z0):
    M = [[rc() for _ in range(4)] for _ in range(4)]
    M = [[(M[i][j] + M[j][i]) / 2 for j in range(4)] for i in range(4)]
    # adjust M[0][0] (or another diagonal entry) so that Q(z0) = 0
    k = max(range(4), key=lambda i: abs(z0[i]))
    rest = quad(M, z0) - M[k][k] * z0[k] ** 2
    M[k][k] = -rest / z0[k] ** 2
    return M


def nint(x):
    return int(mp.nint(x))


print("Example TG: W = {s3 = s2 - 2 s1 + 1, s4 = s2 - s1^2}")
# ---------------------------------------------------------------------------------------------
print("\nPart 0. Structure")
for (al, p2) in [(mp.mpf('0.3'), mp.mpf('-0.7')), (rc(), rc())]:
    sA = [1 + al, 1 + 2 * al + al ** 2 * p2, al ** 2 * p2, al ** 2 * (p2 - 1)]
    print("  chart A point on W: residual %.1e" % float(W_res(sA)))
for (p1, ps) in [(rc(), rc())]:
    sB = [1 + p1 * ps, 1 + 2 * p1 * ps + p1 ** 2 * ps, p1 ** 2 * ps, p1 ** 2 * ps * (1 - ps)]
    print("  chart B point on W: residual %.1e" % float(W_res(sB)))
c3, c4 = rc(), rc()
for t in [mp.mpf('1e-4'), mp.mpf('1e-8'), mp.mpf('1e-16')]:
    # points of W with s3 = c3 t^3, s4 = c4 t:  (s1 - 1)^2 = s3 - s4, s2 = s3 + 2 s1 - 1
    disc = c3 * t ** 3 - c4 * t
    roots = [1 + mp.sqrt(disc), 1 - mp.sqrt(disc)]
    near = [r for r in roots if abs(r - 1) < mp.mpf('0.1')]
    # valuations of the chart-A coordinates alpha = s1 - 1, phi2 = s3/alpha^2
    al = roots[0] - 1
    p2 = c3 * t ** 3 / al ** 2
    va = mp.log(abs(al)) / mp.log(t)
    vp = mp.log(abs(p2)) / mp.log(t)
    print("  t = %.0e: %d points near (1,1); val(alpha) = %.4f, val(phi2) = %.4f,"
          " (1/2) v1 + 2 v2 = (0,0,3,1)" % (float(t), len(near), float(va), float(vp)))

# ---------------------------------------------------------------------------------------------
print("\nPart 1. Theorem E_m at the corner Vf~ cap E2, cone(2(e3+e4), e3), index 2")
v1 = [0, 0, 2, 2]
v2 = [0, 0, 1, 0]
om = [mp.mpc('-0.5', '0.2'), mp.mpc('-0.8', '-0.3')]
th = [mp.mpf('0.31'), mp.mpf('-0.47'), mp.mpf('0.13'), mp.mpf('0.29')]
z0 = [v1[i] * om[0] + v2[i] * om[1] + I2PI * th[i] for i in range(4)]
print("  zeta0 =", [mp.nstr(x, 6) for x in z0])
print("  -Re zeta0 =", [mp.nstr(-x.real, 4) for x in z0], " (x3 > x4 > 0: relint of the cone)")
r = [rc() for _ in range(4)]
ell = list(r)
ell[0] = -(r[1] * z0[1] + r[2] * z0[2] + r[3] * z0[3]) / z0[0]
M = random_quad_through(z0)
lam = [rc() for _ in range(4)]
x1, x2 = rc(3), rc(3)
# leading system in omega: ell.(V om + 2 pi i th) = 0, Q(V om + 2 pi i th) = 0
gq = grad_quad(M, z0)
J = mp.matrix([[dot(ell, v1), dot(ell, v2)], [dot(gq, v1), dot(gq, v2)]])
print("  leading system: |det Jacobian| = %.3f (non-degenerate, isolated root)" % float(abs(mp.det(J))))


def yA(w1, w2, p):
    al, p2 = mp.exp(w1), mp.exp(w2)
    return [mp.log(1 + al) + I2PI * p[0],
            mp.log(1 + 2 * al + al ** 2 * p2) + I2PI * p[1],
            2 * w1 + w2 + I2PI * p[2],
            2 * w1 + 1j * mp.pi + mp.log(1 - p2) + I2PI * p[3]]  # branch of log(phi2 - 1)


def XA(y):
    return [dot(ell, y) - x1, quad(M, y) + dot(lam, y) - x2]


for K in [10, 20, 40, 80, 160, 320]:
    p = [nint(K * t) for t in th]
    f = lambda w1, w2: XA(yA(w1, w2, p))
    try:
        w = mp.findroot(f, (K * om[0], K * om[1]))
    except Exception as e:
        print("  K = %4d: no convergence (%s)" % (K, str(e)[:40]))
        continue
    y = yA(w[0], w[1], p)
    s = [mp.exp(c) for c in y]
    err = max(abs(y[i] / K - z0[i]) for i in range(4))
    print("  K = %4d: res(X) = %.1e, res(W) = %.1e, |alpha| = %.1e, |phi2| = %.1e,"
          " K|y/K - zeta0| = %.3f" % (K, float(max(abs(c) for c in XA(y))), float(W_res(s)),
                                      float(abs(mp.exp(w[0]))), float(abs(mp.exp(w[1]))),
                                      float(K * err)))

# ---------------------------------------------------------------------------------------------
print("\nPart 2. Lemma WD at the coset-type divisor E2 (a contact pinned on R+(e3+e4))")
n0 = [mp.sqrt(2), mp.sqrt(3), mp.mpf(1), mp.mpf(-1)]
print("  n0 =", [mp.nstr(x, 6) for x in n0], "; n0.v(E2) = 0, n0.e3 = 1, n0.e4 = -1,"
      " n0.(e3+e4) = 0")
thr = [rr() for _ in range(4)]
c = dot(n0, thr) / dot(n0, n0)
th2 = [thr[i] - c * n0[i] for i in range(4)]
om0 = mp.mpc('-0.6', '0.25')
z2 = [v1[i] * om0 + I2PI * th2[i] for i in range(4)]
print("  zeta0 =", [mp.nstr(x, 6) for x in z2], "; Re zeta0 on -R+(e3+e4)")
M2 = random_quad_through(z2)
lam2 = [rc() for _ in range(4)]
x1b, x2b = mp.mpc('0.7', '0.4'), rc(3)
gq2 = grad_quad(M2, z2)
print("  (b): L v(E2) = (0, %s) != 0;  span(e3,e4) meets Re(C) = n0-perp only in R(e3+e4)"
      % mp.nstr(dot(gq2, v1), 5))


def yE2(w, L2, k):
    al, p2 = mp.exp(w), mp.exp(L2)
    return [mp.log(1 + al) + I2PI * k[0],
            mp.log(1 + 2 * al + al ** 2 * p2) + I2PI * k[1],
            2 * w + L2 + I2PI * k[2],
            2 * w + 1j * mp.pi + mp.log(1 - p2) + I2PI * k[3]]  # branch of log(phi2 - 1)


def XE2(y):
    return [dot(n0, y) - x1b, quad(M2, y) + dot(lam2, y) - x2b]


lims = []
for K in [10, 20, 40, 80, 160, 320]:
    k = [nint(K * t) for t in th2]
    R = x1b - I2PI * dot(n0, k)
    T = mp.exp(R)
    p2 = T / (T - 1)
    j = (R - (mp.log(p2) - 1j * mp.pi - mp.log(1 - p2))) / I2PI
    L2 = mp.log(p2) + I2PI * nint(j.real)
    f = lambda w, L: XE2(yE2(w, L, k))
    try:
        sol = mp.findroot(f, (K * om0, L2))
    except Exception as e:
        print("  K = %4d: no convergence (%s)" % (K, str(e)[:40]))
        continue
    y = yE2(sol[0], sol[1], k)
    s = [mp.exp(cc) for cc in y]
    p2K = mp.exp(sol[1])
    lims.append(p2K)
    rey = [y[i].real / K for i in range(4)]
    print("  K = %4d: res(X) = %.1e, res(W) = %.1e, |alpha| = %.1e, phi2 = %s,"
          " Re y/K = (%.4f, %.4f, %.4f, %.4f)"
          % (K, float(max(abs(cc) for cc in XE2(y))), float(W_res(s)), float(abs(mp.exp(sol[0]))),
             mp.nstr(p2K, 5), *[float(x) for x in rey]))
print("  |chi(phi2)| = |phi2/(phi2-1)| at the limits:",
      [mp.nstr(abs(z / (z - 1)), 8) for z in lims], " e^{Re x1} =", mp.nstr(mp.exp(x1b.real), 8))

# ---------------------------------------------------------------------------------------------
print("\nPart 3. Theorem LSD(II.b) at the dependent corner E2 cap E~ (q = e3* - e4*, w* = 1)")
v = [0, 0, 1, 1]
th3 = [mp.mpf('0.23'), mp.mpf('-0.41'), mp.mpf('0.17'), mp.mpf('0.17')]
om3 = mp.mpc('-0.7', '0.15')
z3 = [v[i] * om3 + I2PI * th3[i] for i in range(4)]
M3 = random_quad_through(z3)
lam3 = [rc() for _ in range(4)]
l1 = [rc() for _ in range(4)]
l1c = rc()
x2c = rc(3)
print("  zeta0 =", [mp.nstr(x, 6) for x in z3], "; q.zeta0 = 0, ell1(zeta0) =",
      mp.nstr(dot(l1, z3), 6))
print("  X = {(y3 - y4) ell1(y) = 1, Q(y) + lam.y = x2}: free, q.y -> 0 = -c', w* = e^0 = 1")
print("  on E2 (phi1 = 0): s3/s4 = 1/(1 - psi) omits 1 off the corner psi = 0;"
      " on E~ (psi = 0): s3/s4 = 1")


def yB(Wv, psi, k, sign=1):
    rt = sign * mp.exp((Wv + mp.log(psi)) / 2)  # rt = phi1 psi, with phi1^2 psi = e^W
    return [mp.log(1 + rt) + I2PI * k[0],
            mp.log(1 + 2 * rt + mp.exp(Wv)) + I2PI * k[1],
            Wv + I2PI * k[2],
            Wv + mp.log(1 - psi) + I2PI * k[3]]


def XB(y):
    return [(y[2] - y[3]) * (dot(l1, y) + l1c) - 1, quad(M3, y) + dot(lam3, y) - x2c]


for K in [10, 20, 40, 80, 160, 320, 640]:
    k = [nint(K * t) for t in th3]
    k[3] = k[2]  # the coincidence branch q.kappa = 0
    f = lambda Wv, ps: XB(yB(Wv, ps, k))
    try:
        sol = mp.findroot(f, (K * om3, 1 / (K * dot(l1, z3))))
    except Exception as e:
        print("  K = %4d: no convergence (%s)" % (K, str(e)[:40]))
        continue
    y = yB(sol[0], sol[1], k)
    s = [mp.exp(cc) for cc in y]
    phi1 = mp.sqrt(mp.exp(sol[0]) / sol[1])
    print("  K = %4d: res(X) = %.1e, res(W) = %.1e, K psi = %s, |phi1| = %.1e,"
          " |s3/s4 - 1| = %.1e" % (K, float(max(abs(cc) for cc in XB(y))), float(W_res(s)),
                                    mp.nstr(K * sol[1], 6), float(abs(phi1)),
                                    float(abs(s[2] / s[3] - 1))))
print("  predicted K psi -> 1/ell1(zeta0) =", mp.nstr(1 / dot(l1, z3), 6))
