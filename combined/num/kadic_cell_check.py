#!/usr/bin/env python3
"""
Numerical check of the K-adic cell chart for fibres of dimension e = 2
(Theorem GKK_e / Corollary EK_e).

n = 4, e = 2.  X = {Phi_1 = Phi_2 = 0}, two real quadrics through the real
direction xi0 = (1, sqrt2, sqrt3, sqrt5):
   Q1 = y1^2 + y2^2 - y3^2,     Q2 = y4^2 - y1^2 - 2 y2^2,
   Phi_k = Q_k + phi_k . y + c0_k  (x absorbed).
L = (grad Q1(xi0); grad Q2(xi0)) is real (real type), rank 2.

Fibres: a fixed plane W0 = {s3' = 1 + s1 + s2, s4 = 1 + al s1 + be s2} in the
torus, twisted by y through s3' = y3 s3:
   G3 = y3 s3 - 1 - s1 - s2,     G4 = s4 - 1 - al s1 - be s2.
The K-adic tropical surface of the fibre is T = a0 + Trop(W0) with
a0 = (0,0,-1,0).  Since -a0 = (0,0,1,0) is not in Trop(W0), 0 is not in T:
the top-degree limit fibre T1(xi0) is empty and Theorem GK says nothing.

Trop(W0) is the Bergman fan of U_{3,5} on {s1,s2,s3',s4,1}; its maximal
cones are cone(rho_i, rho_ij) over flags {i} c {i,j}.  For each cone we solve
L (a0 + k1 rho_1 + k2 rho_2) = 0 and keep crossings with k1, k2 > 0
(transverse crossings of ker L with the relative interior of a maximal cell).
At such a point a the initial degeneration is a 2-dimensional orbit, read off
from the binomial initial forms of the five circuits.  The limit X-equations
L.(2 pi i delta + log t) + c = 0 fix the orbit point for EVERY lattice point
p near K xi0 (no Kronecker condition).  We check this by Newton on the full
4 x 4 system at every p of a 3^4 box.
"""
import itertools
import mpmath as mp

mp.mp.dps = 60
TPI = 2j * mp.pi

xi = [mp.mpf(1), mp.sqrt(2), mp.sqrt(3), mp.sqrt(5)]
zeta = [TPI * v for v in xi]
phi = [[mp.mpc(0.3, 0.2), mp.mpc(-0.4, 0.1), mp.mpc(0.2, -0.3), mp.mpc(0.5, 0.25)],
       [mp.mpc(-0.2, 0.35), mp.mpc(0.1, -0.2), mp.mpc(0.45, 0.1), mp.mpc(-0.3, -0.15)]]
c0 = [mp.mpc(0.7, -0.2), mp.mpc(-0.4, 0.6)]
al, be = mp.mpc(0.8, 0.5), mp.mpc(-0.6, 1.1)
a0 = [0, 0, -1, 0]


def Q1(y): return y[0] ** 2 + y[1] ** 2 - y[2] ** 2
def Q2(y): return y[3] ** 2 - y[0] ** 2 - 2 * y[1] ** 2


def gradQ(y):
    return [[2 * y[0], 2 * y[1], -2 * y[2], 0],
            [-2 * y[0], -4 * y[1], 0, 2 * y[3]]]


L = gradQ(xi)
c = [sum(phi[k][i] * xi[i] for i in range(4)) for k in range(2)]
print("Q1(xi0) = %s, Q2(xi0) = %s" % (mp.nstr(Q1(xi), 3), mp.nstr(Q2(xi), 3)))

# ---- Bergman fan of W0 (homogeneous coords x = (s1, s2, s3', s4, 1)) --------
E = [0, 1, 2, 3, 4]          # 4 = the constant "1" (hyperplane at infinity)


def ray(F):
    v = [mp.mpf(0)] * 5
    for e in F:
        v[e] -= 1
    shift = -v[4]
    return [v[i] + shift for i in range(4)]   # normalise the 5th coordinate to 0


# circuits: linear relations sum_e coef_e x_e = 0
circuits = [
    {2: 1, 4: -1, 0: -1, 1: -1},                                   # s3' = 1 + s1 + s2
    {3: 1, 4: -1, 0: -al, 1: -be},                                  # s4 = 1 + al s1 + be s2
    {3: 1, 2: -al, 4: -(1 - al), 1: -(be - al)},                   # eliminate s1
    {3: 1, 2: -be, 4: -(1 - be), 0: -(al - be)},                   # eliminate s2
    {3: 1, 2: -1, 0: -(al - 1), 1: -(be - 1)},                     # eliminate 1
]


def weight(w, e):
    return w[e] if e < 4 else mp.mpf(0)


crossings = []
for i in E:
    for j in E:
        if i == j:
            continue
        r1, r2 = ray([i]), ray([i, j])
        M = mp.matrix([[sum(L[k][m] * r1[m] for m in range(4)),
                        sum(L[k][m] * r2[m] for m in range(4))] for k in range(2)])
        rhs = mp.matrix([-sum(L[k][m] * a0[m] for m in range(4)) for k in range(2)])
        if abs(mp.det(M)) < mp.mpf(10) ** -30:
            continue
        kap = mp.lu_solve(M, rhs)
        if kap[0] > 0 and kap[1] > 0:
            w = [kap[0] * r1[m] + kap[1] * r2[m] for m in range(4)]
            crossings.append(((i, j), r1, r2, w))
names = {0: "s1", 1: "s2", 2: "s3'", 3: "s4", 4: "1"}
print("transverse crossings of ker L with relint of maximal cones of a0 + Trop(W0):")
for (i, j), r1, r2, w in crossings:
    a = [a0[m] + w[m] for m in range(4)]
    print("  flag {%s} c {%s,%s}: a = %s" % (names[i], names[i], names[j],
                                            [mp.nstr(v, 5) for v in a]))


def orbit_base(w, r1, r2):
    """Initial forms at w of the two generators g3, g4 of W0 (sigma-coordinates);
    solve them on a slice transversal to span(r1, r2) by Newton in log tau.
    Returns log tau0, the residual, and the check that the Jacobian has rank 2
    with kernel spanned by the cell directions (condition (a) along the orbit)."""
    gens = [
        {(0, 0, 1, 0): mp.mpc(1), (0, 0, 0, 0): mp.mpc(-1), (1, 0, 0, 0): mp.mpc(-1),
         (0, 1, 0, 0): mp.mpc(-1)},
        {(0, 0, 0, 1): mp.mpc(1), (0, 0, 0, 0): mp.mpc(-1), (1, 0, 0, 0): -al,
         (0, 1, 0, 0): -be},
    ]
    inits = []
    for g in gens:
        wt = {al_: sum(w[m] * al_[m] for m in range(4)) for al_ in g}
        mx = max(wt.values())
        inits.append({al_: g[al_] for al_ in g if abs(wt[al_] - mx) < mp.mpf(10) ** -20})
    # slice: <lt, n_k> = 0 for two vectors n_k with [<r_i, n_k>] invertible
    import random
    random.seed(1)
    nvec = [[mp.mpf(random.uniform(-1, 1)) for _ in range(4)] for _ in range(2)]

    def eqs(lt):
        tau = [mp.exp(v) for v in lt]
        out = []
        for h in inits:
            out.append(sum(cf * mp.fprod(tau[m] ** al_[m] for m in range(4))
                           for al_, cf in h.items()))
        for nv in nvec:
            out.append(sum(nv[m] * lt[m] for m in range(4)))
        return mp.matrix(out)

    def jac(lt):
        tau = [mp.exp(v) for v in lt]
        M = mp.matrix(4, 4)
        for r, h in enumerate(inits):
            for m in range(4):
                M[r, m] = sum(cf * al_[m] * mp.fprod(tau[q] ** al_[q] for q in range(4))
                              for al_, cf in h.items())
        for r, nv in enumerate(nvec):
            for m in range(4):
                M[2 + r, m] = nv[m]
        return M

    best = None
    for trial in range(20):
        lt = mp.matrix([mp.mpc(random.uniform(-1, 1), random.uniform(-3, 3)) for _ in range(4)])
        for _ in range(100):
            f = eqs(lt)
            if mp.norm(f) < mp.mpf(10) ** -50:
                break
            try:
                lt = lt - mp.lu_solve(jac(lt), f)
            except ZeroDivisionError:
                break
        rr = mp.norm(eqs(lt))
        if best is None or rr < best[1]:
            best = (lt, rr)
        if rr < mp.mpf(10) ** -45:
            break
    lt, rr = best
    # condition (a): the 2 x 4 Jacobian of the initial forms in log tau has rank 2,
    # and kills r1, r2 (the orbit directions)
    Jfull = jac(lt)
    J2 = mp.matrix([[Jfull[r, m] for m in range(4)] for r in range(2)])
    kill = mp.norm(J2 * mp.matrix(r1)) + mp.norm(J2 * mp.matrix(r2))
    sv = mp.svd_r(mp.matrix([[abs(J2[r, m]) for m in range(4)] for r in range(2)]), compute_uv=False) if False else None
    rank_ok = abs(mp.det(J2 * J2.H)) > mp.mpf(10) ** -20
    return [lt[m] for m in range(4)], rr, (kill, rank_ok)


def F(y):
    s = [mp.exp(v) for v in y]
    return mp.matrix([
        Q1(y) + sum(phi[0][i] * y[i] for i in range(4)) + c0[0],
        Q2(y) + sum(phi[1][i] * y[i] for i in range(4)) + c0[1],
        y[2] * s[2] - 1 - s[0] - s[1],
        s[3] - 1 - al * s[0] - be * s[1]])


def J(y):
    s = [mp.exp(v) for v in y]
    g = gradQ(y)
    M = mp.matrix(4, 4)
    for i in range(4):
        M[0, i] = g[0][i] + phi[0][i]
        M[1, i] = g[1][i] + phi[1][i]
    M[2, 0], M[2, 1], M[2, 2], M[2, 3] = -s[0], -s[1], s[2] + y[2] * s[2], 0
    M[3, 0], M[3, 1], M[3, 2], M[3, 3] = -al * s[0], -be * s[1], 0, s[3]
    return M


def newton(Fs, Js, y0, tol=mp.mpf(10) ** -45, maxit=80):
    y = mp.matrix(y0)
    for _ in range(maxit):
        f = Fs(y)
        nf = mp.norm(f)
        if nf < tol:
            return y, nf
        dy = mp.lu_solve(Js(y), -f)
        lam = mp.mpf(1)
        for _ in range(40):
            yn = y + lam * dy
            if mp.norm(Fs(yn)) < nf:
                break
            lam /= 2
        y = yn
    return y, mp.norm(Fs(y))


allok = True
first_all = {}
for (i, j), r1, r2, w in crossings:
    a = [a0[m] + w[m] for m in range(4)]
    logtau, res, (kill, rank_ok) = orbit_base(w, r1, r2)
    print("\n-- crossing on flag {%s} c {%s,%s}: initial-form residual %s,"
          " J.r = %s, rank 2: %s"
          % (names[i], names[i], names[j], mp.nstr(res, 3), mp.nstr(kill, 3), rank_ok))
    # gap: smallest drop in weight below the top in any circuit
    gaps = []
    for C in circuits[:2]:
        ws = sorted(set([weight(w, e) for e in C]), reverse=True)
        if len(ws) > 1:
            gaps.append(ws[0] - ws[1])
    eta = min(gaps)
    print("   K-adic gap eta = %s" % mp.nstr(eta, 5))
    # twist: s3 = sigma3'/y3, so log t = log tau + (0,0,-log zeta3,0)
    base = [logtau[0], logtau[1], logtau[2] - mp.log(zeta[2]), logtau[3]]
    LR = mp.matrix([[sum(L[k][m] * r1[m] for m in range(4)),
                     sum(L[k][m] * r2[m] for m in range(4))] for k in range(2)])
    print("   %10s %4s %5s %10s %12s %16s %10s" %
          ("K", "#p", "#ok", "max|dl|", "max dev", "K dev/(logK)^2", "max relres"))
    for E10 in (2, 3, 4, 6, 8):
        K0 = mp.mpf(10) ** E10
        pc = [int(mp.nint(K0 * v)) for v in xi]
        devs, scs, ress, dls = [], [], [], []
        npts = 0
        nok_ = 0
        for m in itertools.product((-1, 0, 1), repeat=4):
            p = [pc[q] + m[q] for q in range(4)]
            K = sum(p[q] * xi[q] for q in range(4)) / sum(v * v for v in xi)
            delta = [p[q] - K * xi[q] for q in range(4)]
            rhs = mp.matrix([-c[k] - TPI * sum(L[k][q] * delta[q] for q in range(4))
                             - sum(L[k][q] * base[q] for q in range(4)) for k in range(2)])
            u = mp.lu_solve(LR, rhs)
            logt = [base[q] + u[0] * r1[q] + u[1] * r2[q] for q in range(4)]
            y0 = [TPI * p[q] + a[q] * mp.log(K) + logt[q] for q in range(4)]
            sc = [1 / K, 1 / K, 1 / (K ** (1 + a[2])) if 1 + a[2] > 0 else 1,
                  1 / K ** max(a[3], a[0], a[1], 0)]
            # natural sizes: G3 ~ max(K^{1+a3}, K^{a1}, K^{a2}, 1), G4 ~ max(K^{a4}, K^{a1}, K^{a2}, 1)
            s3n = max(1 + a[2], a[0], a[1], 0)
            s4n = max(a[3], a[0], a[1], 0)
            sc = [1 / K, 1 / K, 1 / K ** s3n, 1 / K ** s4n]
            Fs = lambda yy: mp.matrix([sc[q] * F(yy)[q] for q in range(4)])
            Js = lambda yy: mp.matrix([[sc[q] * J(yy)[q, r] for r in range(4)] for q in range(4)])
            ys, rr = newton(Fs, Js, y0)
            dev = mp.norm(ys - mp.matrix(y0))
            ok = rr < mp.mpf(10) ** -30 and dev < 1
            if E10 >= 3:
                allok = allok and ok
            nok_ = nok_ + (1 if ok else 0)
            npts += 1
            devs.append(dev); ress.append(rr); dls.append(mp.norm(mp.matrix(delta)))
            scs.append(dev * K / mp.log(K) ** 2)
        key = (i, j)
        if nok_ == npts and key not in first_all:
            first_all[key] = E10
        if nok_ < npts:
            first_all.pop(key, None)
        print("   %10s %4d %5d %10s %12s %16s %10s" % (
            mp.nstr(K0, 3), npts, nok_, mp.nstr(max(dls), 3), mp.nstr(max(devs), 3),
            mp.nstr(max(scs), 4), mp.nstr(max(ress), 3)))

print("\nlimit fibre T1(xi0): top y-degree parts are -y3*s3... -> 'y3 s3' alone in G3,"
      " so zeta3*s3 = 0 has no torus solution: T1 is empty.")
print("(#ok: relative residual < 1e-30 and |y* - y_pred| < 1.  K = 100 is pre-asymptotic"
      " and not counted in the summary.)")
print("SUMMARY (per crossing: smallest K0 = 10^k from which every lattice point of the box"
      " passes at every larger K0 tested):")
for (i, j), r1, r2, w in crossings:
    k = first_all.get((i, j))
    print("   flag {%s} c {%s,%s}: %s" % (names[i], names[i], names[j],
                                        ("10^%d" % k) if k is not None else "never"))
