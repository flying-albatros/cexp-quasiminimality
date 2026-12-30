"""
Lemma E2^f of GLOBAL_N5.md on an example (n = 5).

  F1 = y5 (y1 + i y3) + y2^2,   F2 = y5 (y2 + i y4) + y1^2,   C = Z(F1, F2),
  xi0 = e5 (a real point of C, smooth, with R(xi0) = 0),
  sigma = cone(e1, e3), V = (e1 | e3):  L(xi0) V is singular, but xi0 is isolated (multiplicity 2)
  in C ∩ (xi0 + span sigma).  So Theorem E_2 does not apply at sigma, and Lemma E2^f(i) does.
  W = {s = (a, 1 + a + 2b, b, 2 - a + b, 3 + 2a - b)}: a generic affine plane (U_{3,6}), schön,
  with the regular end s = (u1, 1 + u1 + 2u2, u2, 2 - u1 + u2, 3 + 2u1 - u2) along cone(e1, e3).
  X = {F1 = 1, F2 = 2}.
Part 1: the data at xi0.  Part 2: contacts zeta near 2 pi i xi0 with Re zeta in -relint sigma,
and the Jacobian L(zeta) V there.  Part 3: exponential points of X x W from the E_m family
y = V w + log h(e^w) + 2 pi i k, k = round(K theta), solved for w by Newton.
"""
import mpmath as mp
import sympy as sp
mp.mp.dps = 40
I = mp.mpc(0, 1)

def F(z):
    return [z[4] * (z[0] + I * z[2]) + z[1] ** 2, z[4] * (z[1] + I * z[3]) + z[0] ** 2]
def L(z):
    return mp.matrix([[z[4], 2 * z[1], I * z[4], 0, z[0] + I * z[2]],
                      [2 * z[0], z[4], 0, I * z[4], z[1] + I * z[3]]])
Vcols = (0, 2)

# ---------------- Part 1 ----------------
print("Part 1: the data at xi0 = e5")
xi0 = [mp.mpf(0)] * 4 + [mp.mpf(1)]
L0 = L(xi0)
print("  F(xi0) =", [mp.nstr(v, 3) for v in F(xi0)], " L(xi0) =", [[mp.nstr(L0[i, j], 3)
      for j in range(5)] for i in range(2)])
M = mp.matrix(4, 5)
for j in range(5):
    M[0, j], M[1, j] = mp.re(L0[0, j]), mp.im(L0[0, j])
    M[2, j], M[3, j] = mp.re(L0[1, j]), mp.im(L0[1, j])
U, S, Vh = mp.svd_r(M)
print("  singular values of (Re l1, Im l1, Re l2, Im l2):", [mp.nstr(x, 3) for x in S],
      "(rank 4: R(xi0) = 0)")
LV0 = mp.matrix([[L0[i, j] for j in Vcols] for i in range(2)])
print("  det L(xi0) V =", mp.nstr(mp.det(LV0), 3), "(singular: Theorem E2 does not apply at sigma)")
a, b = sp.symbols('a b')
sl = [sp.expand(1 * (a + sp.I * b) + 0), sp.expand(a ** 2)]
print("  slice C ∩ (xi0 + span sigma): F(a, 0, b, 0, 1) =", sl, " solutions:",
      sp.solve(sl, [a, b], dict=True))
# local multiplicity by the dimension of C[a,b]/(a + i b, a^2) localised at 0
G = sp.groebner(sl, a, b, order='lex')
print("  Groebner basis:", list(G.exprs), " -> quotient basis {1, b}: multiplicity 2 (Iso_sigma)")
yv = sp.symbols('y1:6')
Fs = [yv[4] * (yv[0] + sp.I * yv[2]) + yv[1] ** 2, yv[4] * (yv[1] + sp.I * yv[3]) + yv[0] ** 2]
# irreducibility on y5 != 0: graph over (y1, y2, y5); the locus y5 = 0 of C is the plane y1 = y2 = 0
print("  C ∩ {y5 = 0}:", sp.solve([f.subs(yv[4], 0) for f in Fs], [yv[0], yv[1]], dict=True),
      "(dimension 2 < 3: C is the closure of a graph, irreducible and reduced)")

# ---------------- Part 2 ----------------
def contact(x, z0):
    # unknowns z in C^5 (10 reals): F(z) = 0, Re z = x, Im z5 = 2 pi
    z = list(z0)
    for _ in range(60):
        Fv = F(z); Lz = L(z)
        res = [mp.re(Fv[0]), mp.im(Fv[0]), mp.re(Fv[1]), mp.im(Fv[1])]
        res += [mp.re(z[j]) - x[j] for j in range(5)] + [mp.im(z[4]) - 2 * mp.pi]
        J = mp.matrix(10, 10)
        for j in range(5):
            for k in range(2):
                J[2 * k, j], J[2 * k + 1, j] = mp.re(Lz[k, j]), mp.im(Lz[k, j])
                J[2 * k, 5 + j], J[2 * k + 1, 5 + j] = mp.re(I * Lz[k, j]), mp.im(I * Lz[k, j])
            J[4 + j, j] = 1
        J[9, 9] = 1
        d = mp.lu_solve(J, mp.matrix(res))
        z = [z[j] - d[j] - I * d[5 + j] for j in range(5)]
        if mp.norm(d) < mp.mpf(10) ** -35:
            break
    return z
print("\nPart 2: contacts near p0 = 2 pi i e5 with Re zeta = -eps (e1 + 2 e3) in -relint sigma")
p0 = [0, 0, 0, 0, 2j * mp.pi]
contacts = []
for eps in (mp.mpf('0.1'), mp.mpf('0.01'), mp.mpf('0.001')):
    x = [-eps, 0, -2 * eps, 0, 0]
    z = contact(x, [mp.mpc(v) for v in p0])
    Lz = L(z)
    LV = mp.matrix([[Lz[i, j] for j in Vcols] for i in range(2)])
    contacts.append(z)
    print("  eps = %-6s |F(zeta)| = %-9s |zeta - p0| = %-10s Re zeta = %s  det L(zeta)V = %s"
          % (mp.nstr(eps, 3), mp.nstr(max(abs(v) for v in F(z)), 2),
             mp.nstr(mp.sqrt(sum(abs(z[j] - p0[j]) ** 2 for j in range(5))), 4),
             [mp.nstr(mp.re(v), 4) for v in z], mp.nstr(mp.det(LV), 4)))
print("  (det != 0: each contact is a simple, hence isolated, root of w -> F(V w + 2 pi i theta))")

# ---------------- Part 3 ----------------
def s_of_u(u1, u2):
    return [u1, 1 + u1 + 2 * u2, u2, 2 - u1 + u2, 3 + 2 * u1 - u2]
def y_of_w(w, k):
    u1, u2 = mp.exp(w[0]), mp.exp(w[1])
    s = s_of_u(u1, u2)
    y = [w[0] + 2j * mp.pi * k[0], mp.log(s[1]) + 2j * mp.pi * k[1], w[1] + 2j * mp.pi * k[2],
         mp.log(s[3]) + 2j * mp.pi * k[3], mp.log(s[4]) + 2j * mp.pi * k[4]]
    dy = [[1, 0], [u1 / s[1], 2 * u2 / s[1]], [0, 1], [-u1 / s[3], u2 / s[3]],
          [2 * u1 / s[4], -u2 / s[4]]]
    return y, dy
xval = [1, 2]
print("\nPart 3: exponential points of X x W, X = {F1 = 1, F2 = 2}, from the contact eps = 0.1")
print("  (the sheet offset delta = y - K zeta0 is bounded, of size ~ |L|^2/|det L(zeta0)V|)")
z0 = contacts[0]
theta = [mp.im(v) / (2 * mp.pi) for v in z0]
for K in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
    k = [int(mp.nint(K * t)) for t in theta]
    # linear prediction: K L(zeta0) delta = O(1) with delta_j = log h_j(0) + 2 pi i (k_j - K theta_j)
    # for j = 2, 4, 5 and delta_{1,3} = V-part solved from L(zeta0) V delta_w = -L(zeta0) delta_other
    L0z = L(z0)
    dlt = [0, mp.log(1) + 2j * mp.pi * (k[1] - K * theta[1]), 0,
           mp.log(2) + 2j * mp.pi * (k[3] - K * theta[3]), mp.log(3) + 2j * mp.pi * (k[4] - K * theta[4])]
    rhs = mp.matrix([-sum(L0z[i, j] * dlt[j] for j in (1, 3, 4)) for i in range(2)])
    LVz = mp.matrix([[L0z[i, j] for j in Vcols] for i in range(2)])
    dw = mp.lu_solve(LVz, rhs)
    w = [K * z0[0] - 2j * mp.pi * k[0] + dw[0], K * z0[2] - 2j * mp.pi * k[2] + dw[1]]
    ok = False
    for _ in range(100):
        y, dy = y_of_w(w, k)
        Fv = F(y); Ly = L(y)
        r = [Fv[0] - xval[0], Fv[1] - xval[1]]
        J = mp.matrix(2, 2)
        for i in range(2):
            for c in range(2):
                J[i, c] = sum(Ly[i, j] * dy[j][c] for j in range(5))
        d = mp.lu_solve(J, mp.matrix(r))
        w = [w[0] - d[0], w[1] - d[1]]
        if mp.norm(d) < mp.mpf(10) ** -30:
            ok = True
            break
    y, dy = y_of_w(w, k)
    s = [mp.exp(v) for v in y]
    u1, u2 = s[0], s[2]
    resW = max(abs(s[1] - (1 + u1 + 2 * u2)), abs(s[3] - (2 - u1 + u2)), abs(s[4] - (3 + 2 * u1 - u2)))
    resX = max(abs(F(y)[0] - 1), abs(F(y)[1] - 2))
    dist = mp.sqrt(sum(abs(y[j] / K - z0[j]) ** 2 for j in range(5)))
    print("  K = %-6d converged %s  |F(y) - x| = %-8s |e^y - W| = %-8s |y/K - zeta0| = %-9s"
          " K|y/K - zeta0| = %-8s Re(w)/K = (%s, %s)" % (K, ok, mp.nstr(resX, 2), mp.nstr(resW, 2),
                                   mp.nstr(dist, 3), mp.nstr(K * dist, 4),
                                   mp.nstr(mp.re(w[0]) / K, 5), mp.nstr(mp.re(w[1]) / K, 5)))
print("  (Re w -> -oo in the cone of sigma: the points go to the regular end s1, s3 -> 0)")
