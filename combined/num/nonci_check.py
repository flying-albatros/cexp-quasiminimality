"""nonci_check.py -- checks for the note on non-complete-intersection X (item 3).

X is the cone over a twisted cubic, in general linear position:
  x = A y + b,  X = {rank [[1 + x3, x1, x2], [x1, x2, x3]] <= 1} = (affine twisted cubic) x C.
Its closure in P^4 is the cone over a twisted cubic with vertex p = [e4] (x-coordinates), and
the hyperplane at infinity passes through p and meets the base cubic in three distinct points.
So P(C_X) is three concurrent, non-coplanar lines: generically reduced, not lci at p.

Part A (exact, sympy): the cone scheme (Lemmas CSX, LCI), linkage by two quadrics and by two
cubics (Lemma GL: N = {p} always, D_infinity moves with the choice).
Part B (mpmath, 50 digits): E_m charts of Y x W for a schoen W (a generic plane), at contacts on
the three planes of C_X, including contacts tending to the non-lci point p (Lemmas SX, BLX),
and at contacts on the residual plane (control: the points are on Y but not on X).
"""
import itertools
import random
from sympy import (Matrix, Rational, symbols, groebner, Poly, expand, I as sI, sqrt,
                   gcd, factor_list, nroots, simplify)
import mpmath as mp
import numpy as np

random.seed(20261229)
y1, y2, y3, y4 = Y = symbols('y1 y2 y3 y4')
lam, mu = symbols('lam mu')

# ---------------------------------------------------------------- the surface X
A = Matrix([[2, 1, 0, 1], [1, -1, 1, 0], [-4, 1, 3, 1], [1, 0, -1, 2]])
assert A.det() != 0
bvec = Matrix([Rational(1, 2), -1, Rational(1, 3), 2])
xv = A * Matrix(Y) + bvec                      # x as affine functions of y
x1, x2, x3, x4 = list(xv)
M = Matrix([[1 + x3, x1, x2], [x1, x2, x3]])
# signed minors, ordered so that M * (m1, m2, m3)^T = 0 (Cramer)
mins = [expand(M[0, 1] * M[1, 2] - M[0, 2] * M[1, 1]),
        expand(M[0, 2] * M[1, 0] - M[0, 0] * M[1, 2]),
        expand(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])]
assert all(expand(e) == 0 for e in (M * Matrix(mins)))
Ainv = A.inv()


def top(f):
    p = Poly(f, *Y)
    d = p.total_degree()
    return sum(c * y1**m[0] * y2**m[1] * y3**m[2] * y4**m[3]
               for m, c in zip(p.monoms(), p.coeffs()) if sum(m) == d)


def monomials(k):
    return [y1**a * y2**b * y3**c * y4**(k - a - b - c)
            for a in range(k + 1) for b in range(k + 1 - a) for c in range(k + 1 - a - b)]


print("Part A. The cone scheme of X (exact arithmetic)")
G = groebner(mins, *Y, order='grevlex', domain='QQ')
tops = [top(g) for g in G.exprs]
degs = sorted(Poly(t, *Y).total_degree() for t in tops)
print("  Groebner basis of I(X): %d elements, top degrees %s" % (len(G.exprs), degs))
T = [top(m) for m in mins]                      # the top forms of the three minors
GT = groebner(T, *Y, order='grevlex', domain='QQ')
print("  every top of the basis lies in (T1, T2, T3):",
      all(GT.reduce(t)[1] == 0 for t in tops))
lin = [t for t in tops if Poly(t, *Y).total_degree() == 1]
quad = Matrix([[Poly(t, *Y).coeff_monomial(m) for m in monomials(2)] for t in T])
print("  in(I) has no linear form: %s; dim in(I)_2 = %d, so in(I) needs 3 generators"
      % (len(lin) == 0, quad.rank()))

# the three planes span(u_w, e4) in x-coordinates, u_w = (w^2, w, 1, 0), w^3 = 1
om = (-1 + sI * sqrt(3)) / 2
planes_x = [(Matrix([w**2, w, 1, 0]), Matrix([0, 0, 0, 1])) for w in (1, om, om**2)]
planes_y = [(Ainv * u, Ainv * e) for (u, e) in planes_x]   # cone: x_top = A y
ok = True
for (u, e) in planes_y:
    for t in T:
        val = expand(t.subs({Y[i]: lam * u[i] + mu * e[i] for i in range(4)}))
        ok = ok and simplify(val) == 0
print("  the top forms vanish on the three planes A^-1 span(u_w, e4):", ok)


def hf_quotient(Gb, k):
    # standard monomials of degree k for the Groebner basis Gb (grevlex)
    lms = [Poly(g, *Y).monoms(order='grevlex')[0] for g in Gb.exprs]
    cnt = 0
    for m in monomials(k):
        e = Poly(m, *Y).monoms()[0]
        if not any(all(e[i] >= l[i] for i in range(4)) for l in lms):
            cnt += 1
    return cnt


# Hilbert function of the radical ideal of the three planes, by evaluation at random points
mp.mp.dps = 30
rpts = []
for (u, e) in planes_y:
    for _ in range(40):
        a, c = complex(random.random(), random.random()), complex(random.random(), random.random())
        rpts.append([complex(a * complex(u[i]) + c * complex(e[i])) for i in range(4)])
hf_in, hf_rad = [], []
for k in range(0, 7):
    hf_in.append(hf_quotient(GT, k))
    mons = monomials(k)
    Mev = mp.matrix([[complex(m.subs(dict(zip(Y, pt)))) for m in mons] for pt in rpts])
    arr = np.array([[complex(Mev[i, j]) for j in range(Mev.cols)] for i in range(Mev.rows)])
    s = np.linalg.svd(arr, compute_uv=False)
    hf_rad.append(int(sum(s > 1e-9 * s[0])))
print("  Hilbert function of C[y]/in(I), k = 0..6:          ", hf_in)
print("  Hilbert function of the three planes (evaluation):", hf_rad)
print("  equal, and = 3k + 1: in(I) is the radical ideal of the three planes:",
      hf_in == hf_rad == [3 * k + 1 for k in range(7)])
p_y = Ainv * Matrix([0, 0, 0, 1])
grads_p = [[expand(t.diff(v)).subs(dict(zip(Y, list(p_y)))) for v in Y] for t in T]
print("  vertex p = [A^-1 e4] =", list(p_y.T))
print("  all gradients of T1, T2, T3 vanish at p (embedding dimension 3):",
      all(g == 0 for row in grads_p for g in row))
# local generators at p: in x-coordinates the T_j involve only x1, x2, x3 (cone with vertex p)
Tx = [expand(t.subs(dict(zip(Y, list(Ainv * Matrix(symbols('X1 X2 X3 X4'))))))) for t in T]
print("  in x-coordinates the top forms do not involve x4:",
      all(Poly(t, *symbols('X1 X2 X3 X4')).degree(symbols('X4')) <= 0 for t in Tx))
print("  so at p the ideal is homogeneous in three local coordinates and needs 3 generators:"
      " p is in N (Lemma LCI)")
# lci (rank 2 Jacobian) at a generic point of each plane
rk = []
for (u, e) in planes_y:
    pt = {Y[i]: Rational(3, 7) * u[i] + Rational(5, 11) * e[i] for i in range(4)}
    J = Matrix([[expand(t.diff(v)).subs(pt) for v in Y] for t in T])
    rk.append(J.rank(simplify=True))
print("  Jacobian rank at a generic point of each plane:", rk)

# ---------------------------------------------------------------- linkage by two quadrics
print("\n  Linkage by two quadrics (Lemma GL, d1 = d2 = 2)")
c = Matrix([[1, -2, 3], [2, 1, -1]])
F = [sum(c[i, j] * T[j] for j in range(3)) for i in range(2)]
wv = c.row(0).cross(c.row(1))                    # residual plane: M_top(x) w = 0
Mtop = Matrix([[x3 - bvec[2], x1 - bvec[0], x2 - bvec[1]],
               [x1 - bvec[0], x2 - bvec[1], x3 - bvec[2]]])  # top part, in y
Mt = Mtop.applyfunc(lambda f: expand(f))
res_forms = list(Mt * wv.T)
# a basis of the residual plane in y
sol = Matrix([[Poly(f, *Y).coeff_monomial(v) for v in Y] for f in res_forms]).nullspace()
ok = all(simplify(expand(f.subs({Y[i]: lam * sol[0][i] + mu * sol[1][i] for i in range(4)})))
         == 0 for f in F)
print("  F1, F2 vanish on the residual plane {M_top(x) w = 0}, w = c1 x c2:", ok)
print("  the residual plane contains p:",
      all(expand(f.subs(dict(zip(Y, list(p_y))))) == 0 for f in res_forms))
Bm = Matrix.hstack(sol[0], sol[1])
inter = []
for (u, e) in planes_y:
    inter.append(Matrix.hstack(Bm, u, e).rank(simplify=True))
print("  rank of [residual plane, plane_w] for the three planes (3 = they meet in the line p):",
      inter)
# D_infinity: gradients of F1, F2 along each line, away from p
dd = []
for (u, e) in planes_y:
    q = {Y[i]: lam * u[i] + mu * e[i] for i in range(4)}
    Jq = Matrix([[expand(f.diff(v)).subs(q) for v in Y] for f in F]).applyfunc(expand)
    mins2 = [expand(Jq[:, [i, j]].det()) for i, j in itertools.combinations(range(4), 2)]
    g = 0
    for m2 in mins2:
        g = gcd(g, m2)
    dd.append(factor_list(g))
print("  gcd of the 2x2 minors of (grad F1, grad F2) on each line (lam, mu coordinates):")
for f in dd:
    print("    ", f)
print("  only lam = 0, the vertex p: Sigma = N = {p}, D_infinity is empty")

# ---------------------------------------------------------------- linkage by two cubics
print("\n  Linkage by two cubics (d1 = d2 = 3): D_infinity moves, N = {p} stays")


def dinf(seed):
    rnd = random.Random(seed)
    ell = [[sum(Rational(rnd.randint(-5, 5), rnd.randint(1, 4)) * v for v in Y)
            for j in range(3)] for i in range(2)]   # top parts of the affine-linear coefficients
    Fc = [expand(sum(ell[i][j] * T[j] for j in range(3))) for i in range(2)]
    out = []
    for (u, e) in planes_y:
        q = {Y[i]: lam * u[i] + e[i] for i in range(4)}          # the line, mu = 1
        Jq = Matrix([[expand(f.diff(v)).subs(q) for v in Y] for f in Fc]).applyfunc(expand)
        mins2 = [expand(Jq[:, [i, j]].det()) for i, j in itertools.combinations(range(4), 2)]
        # all minors vanish to order >= 2 at lam = 0 (the vertex p): divide by lam^2
        lam_order = min(min(mm[0] for mm in Poly(m2, lam).monoms()) for m2 in mins2 if m2 != 0)
        polys = [Poly(expand(m2 / lam**lam_order), lam) for m2 in mins2 if m2 != 0]
        # common roots: roots of one generic combination that kill every minor
        comb = sum(Rational(k + 2, k + 3) * pp.as_expr() for k, pp in enumerate(polys))
        cand = [complex(r) for r in nroots(expand(comb), n=30, maxsteps=200)]
        common = []
        for r in cand:
            vals = [abs(complex(pp.as_expr().subs(lam, r))) for pp in polys]
            scale = max(abs(complex(cf)) for pp in polys for cf in pp.all_coeffs())
            if max(vals) < 1e-12 * scale * (1 + abs(r)) ** 6:
                common.append(r)
        out.append((lam_order, common))
    return out


for seed in (1, 2):
    o = dinf(seed)
    print("   choice %d:" % seed)
    for k, (lo, rts) in enumerate(o):
        print("     line %d: order of vanishing at p (lam = 0): %d; D-points lam/mu = %s"
              % (k, lo, ", ".join("%.6f%+.6fi" % (r.real, r.imag) for r in rts)))

# ---------------------------------------------------------------- Part B: exponential points
print("\nPart B. E_m charts of Y x W (50 digits)")
mp.mp.dps = 50
Af = mp.matrix([[mp.mpf(int(A[i, j])) for j in range(4)] for i in range(4)])
bf = [mp.mpf(bvec[i].p) / bvec[i].q for i in range(4)]
al = [mp.mpc(2, 1), mp.mpc(-1, 0.5), mp.mpc(0.7, -1.3)]     # s3 = al0 + al1 s1 + al2 s2
be = [mp.mpc(-1.5, 0.4), mp.mpc(0.3, 1.1), mp.mpc(1.2, 0.2)]  # s4 = be0 + be1 s1 + be2 s2
# complex c, so that the residual plane is not real and its real span crosses cone(e1, e2)
cc = mp.matrix([[mp.mpc(0, 3), mp.mpc(-2, 2), mp.mpc(-3, -2)],
                [mp.mpc(-3, -1), mp.mpc(0, 3), mp.mpc(-2, 0)]])


def xof(y):
    return [sum(Af[i, j] * y[j] for j in range(4)) + bf[i] for i in range(4)]


def minors_x(x):
    m11, m12, m13 = 1 + x[2], x[0], x[1]
    m21, m22, m23 = x[0], x[1], x[2]
    return [m12 * m23 - m13 * m22, m13 * m21 - m11 * m23, m11 * m22 - m12 * m21]


wres = [cc[0, 1] * cc[1, 2] - cc[0, 2] * cc[1, 1],
        cc[0, 2] * cc[1, 0] - cc[0, 0] * cc[1, 2],
        cc[0, 0] * cc[1, 1] - cc[0, 1] * cc[1, 0]]


def resid_plane(x):     # the two affine-linear equations of X^L = {M(x) w = 0}
    return [(1 + x[2]) * wres[0] + x[0] * wres[1] + x[1] * wres[2],
            x[0] * wres[0] + x[1] * wres[1] + x[2] * wres[2]]


def Phi(y):
    m = minors_x(xof(y))
    return [sum(cc[i, j] * m[j] for j in range(3)) for i in range(2)]


Ainvf = Af ** -1
v0 = [Ainvf[i, 3] for i in range(4)]                      # the real direction of p
nv0 = mp.sqrt(sum(t ** 2 for t in v0))
om_f = mp.exp(2j * mp.pi / 3)


def to_y(ux):
    return [sum(Ainvf[i, j] * ux[j] for j in range(4)) for i in range(4)]


pl = {}
for name, w in (("C_X plane, w = exp(2 pi i/3)", om_f),
                ("C_X plane, w = exp(-2 pi i/3)", om_f ** 2)):
    pl[name] = (to_y([w ** 2, w, 1, 0]), v0)
zx = [wres[2] * wres[2] - wres[0] * wres[1],           # (w2, w3, w1) x (w1, w2, w3)
      wres[0] * wres[0] - wres[1] * wres[2],
      wres[1] * wres[1] - wres[2] * wres[0]]
pl["residual plane C_{X^L}"] = (to_y(zx + [0]), v0)


def check_in_plane_equations():
    a, b = pl["residual plane C_{X^L}"]
    xs = [sum(Af[i, j] * a[j] for j in range(4)) for i in range(4)]
    return max(abs(xs[2] * wres[0] + xs[0] * wres[1] + xs[1] * wres[2]),
               abs(xs[0] * wres[0] + xs[1] * wres[1] + xs[2] * wres[2]))


def contact(a, b):
    """zeta = alpha a + beta b in the plane with Re zeta_3 = Re zeta_4 = 0 and
    Re zeta_1, Re zeta_2 < 0. The plane contains the real v0, so its real parts fill a real
    3-space H; the contacts over -relint sigma form the half-line over the ray of H in -sigma,
    plus i R v0."""
    rows = [[mp.re(a[k]), -mp.im(a[k]), mp.re(b[k]), -mp.im(b[k])] for k in (2, 3)]
    R = mp.matrix(rows)
    # kernel of R (2-dimensional) from the SVD
    U, Sv, Vh = mp.svd_r(R, full_matrices=True)
    ker = [[Vh[2, j] for j in range(4)], [Vh[3, j] for j in range(4)]]
    zs = []
    for kv in ker:
        alpha, beta = mp.mpc(kv[0], kv[1]), mp.mpc(kv[2], kv[3])
        zs.append([alpha * a[i] + beta * b[i] for i in range(4)])
    re12 = [(mp.re(z[0]), mp.re(z[1])) for z in zs]
    # the kernel combination with zero real part is i v0; take the other one
    k = 0 if abs(re12[0][0]) + abs(re12[0][1]) > abs(re12[1][0]) + abs(re12[1][1]) else 1
    z = zs[k]
    if not (mp.re(z[0]) * mp.re(z[1]) > 0):
        return None
    if mp.re(z[0]) > 0:
        z = [-t for t in z]
    # remove the i v0 component, for a canonical choice
    tpar = sum(mp.im(z[i]) * v0[i] for i in range(4)) / nv0 ** 2
    z = [z[i] - 1j * tpar * v0[i] for i in range(4)]
    nz = mp.sqrt(sum(abs(t) ** 2 for t in z))
    return [t / nz for t in z]


def em_point(a, b, zeta, K):
    # sheet: k3, k4 = nint(K Im zeta_{3,4} / 2 pi); leading root on the plane span(a, b)
    k3 = int(mp.nint(K * mp.im(zeta[2]) / (2 * mp.pi)))
    k4 = int(mp.nint(K * mp.im(zeta[3]) / (2 * mp.pi)))
    Mm = mp.matrix([[a[2], b[2]], [a[3], b[3]]])
    ab = mp.lu_solve(Mm, mp.matrix([2j * mp.pi * k3, 2j * mp.pi * k4]))
    w0 = [ab[0] * a[0] + ab[1] * b[0], ab[0] * a[1] + ab[1] * b[1]]

    def yof(w1, w2):
        s1, s2 = mp.exp(w1), mp.exp(w2)
        return [w1, w2, mp.log(al[0] + al[1] * s1 + al[2] * s2) + 2j * mp.pi * k3,
                mp.log(be[0] + be[1] * s1 + be[2] * s2) + 2j * mp.pi * k4]

    def eqs(w1, w2):
        f = Phi(yof(w1, w2))
        nrm = 1 + abs(w1) ** 2 + abs(w2) ** 2
        return [f[0] / nrm, f[1] / nrm]

    w = mp.findroot(eqs, (w0[0], w0[1]), tol=mp.mpf(10) ** -44, maxsteps=200)
    y = yof(w[0], w[1])
    x = xof(y)
    nx = 1 + sum(abs(t) ** 2 for t in x)
    exp_res = max(abs(mp.exp(y[2]) - (al[0] + al[1] * mp.exp(y[0]) + al[2] * mp.exp(y[1]))),
                  abs(mp.exp(y[3]) - (be[0] + be[1] * mp.exp(y[0]) + be[2] * mp.exp(y[1]))))
    Yres = max(abs(t) for t in Phi(y)) / nx
    Xres = max(abs(t) for t in minors_x(x)) / nx
    Lres = max(abs(t) for t in resid_plane(x)) / mp.sqrt(nx)
    ny = mp.sqrt(sum(abs(t) ** 2 for t in y))
    ip = sum(y[i] * mp.conj(zeta[i]) for i in range(4)) / ny
    pdist = mp.sqrt(max(0, 1 - abs(ip) ** 2))
    return dict(Yres=Yres, Xres=Xres, Lres=Lres, exp_res=exp_res, pdist=pdist, ny=ny,
                Rew=(mp.re(w[0]), mp.re(w[1])))


def pdist_to_p(z):
    ip = sum(z[i] * v0[i] / nv0 for i in range(4))
    return mp.sqrt(max(0, 1 - abs(ip) ** 2))


print("  W = {s3 = al0 + al1 s1 + al2 s2, s4 = be0 + be1 s1 + be2 s2}, a generic plane (schoen);")
print("  the cone sigma = cone(e1, e2), where W is the graph (s3, s4) = g(s1, s2), g(0) != 0.")
print("  Y = {Phi1 = Phi2 = 0}, Phi_i = sum_j c_ij m_j with complex c; Y = X u X^L, where X^L is"
      " the affine plane M(x) w = 0, w = c1 x c2.")
print("  the residual direction satisfies the plane equations (residual %s)"
      % mp.nstr(check_in_plane_equations(), 3))
print("  Columns: |y|; max |Phi_i(y)|/(1+|x|^2) (on Y); max |m_j(y)|/(1+|x|^2), j = 1, 2, 3"
      " (on X);")
print("  equations of X^L/(1+|x|); |e^y - W| (on W); sin of the angle between [y] and [zeta].")
for name, (a, b) in pl.items():
    det4 = mp.det(mp.matrix([[a[i], b[i], 1 if i == 0 else 0, 1 if i == 1 else 0]
                             for i in range(4)]))
    zeta = contact(a, b)
    print("  %s: |det(a, b, e1, e2)| = %s (the contact is isolated);"
          % (name, mp.nstr(abs(det4), 3)))
    print("    contact zeta = %s" % [mp.nstr(t, 4) for t in zeta])
    for K in (200, 2000, 20000):
        r = em_point(a, b, zeta, K)
        print("    K=%6d |y|=%9s  Y %8s  X %8s  X^L %8s  W %8s  angle %8s"
              % (K, mp.nstr(r['ny'], 5), mp.nstr(r['Yres'], 2), mp.nstr(r['Xres'], 2),
                 mp.nstr(r['Lres'], 2), mp.nstr(r['exp_res'], 2), mp.nstr(r['pdist'], 3)))

print("\n  Branch-locality at the non-lci point p (Lemma BLX): contacts"
      " zeta_t = zeta + i t v0/|v0|")
print("  on the plane w = exp(2 pi i/3). Re zeta_t = Re zeta, so zeta_t is a contact, and")
print("  [zeta_t] -> p as t -> infinity.")
a, b = pl["C_X plane, w = exp(2 pi i/3)"]
zeta = contact(a, b)
for t in (0, 3, 10, 30, 100, 300):
    zt = [zeta[i] + 1j * t * v0[i] / nv0 for i in range(4)]
    nz = mp.sqrt(sum(abs(s_) ** 2 for s_ in zt))
    zt = [s_ / nz for s_ in zt]
    K = 2000 * (1 + t) ** 2
    r = em_point(a, b, zt, K)
    print("    t=%4d  dist([zeta_t], p)=%8s  K=%9d  Y %8s  X %8s  X^L %8s  W %8s  angle %8s"
          % (t, mp.nstr(pdist_to_p(zt), 3), K, mp.nstr(r['Yres'], 2), mp.nstr(r['Xres'], 2),
             mp.nstr(r['Lres'], 2), mp.nstr(r['exp_res'], 2), mp.nstr(r['pdist'], 3)))
print("  The same contacts on the residual plane, for comparison:")
a, b = pl["residual plane C_{X^L}"]
zeta = contact(a, b)
for t in (0, 10, 100):
    zt = [zeta[i] + 1j * t * v0[i] / nv0 for i in range(4)]
    nz = mp.sqrt(sum(abs(s_) ** 2 for s_ in zt))
    zt = [s_ / nz for s_ in zt]
    K = 2000 * (1 + t) ** 2
    r = em_point(a, b, zt, K)
    print("    t=%4d  dist([zeta_t], p)=%8s  K=%9d  Y %8s  X %8s  X^L %8s  W %8s  angle %8s"
          % (t, mp.nstr(pdist_to_p(zt), 3), K, mp.nstr(r['Yres'], 2), mp.nstr(r['Xres'], 2),
             mp.nstr(r['Lres'], 2), mp.nstr(r['exp_res'], 2), mp.nstr(r['pdist'], 3)))
