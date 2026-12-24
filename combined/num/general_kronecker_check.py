"""Numerical check of Theorem GK (Kronecker mechanism for general V), combined/GENERAL_V.md.

V = Z(Phi_1..Phi_e, G_{e+1}..G_n) in C^n x (C^x)^n, Phi_k in C[y] (they cut out X = pi_1(V)),
G_j in C[y, s] (they cut out the fibres V_y, which move with y). Theorem GK predicts exponential
points y = 2*pi*i*p + log(tau) with p near K*xi0, xi0 a real point of the asymptotic cone of X,
and tau near a point tau0 of the LIMIT FIBRE T1(xi0) = {tau : G_j^top(xi0, tau) = 0}, where
  h(tau0) := L log(tau0) + c  =  -2*pi*i * L p,   L = (grad Phi_k,top(xi0))_k,  c_k = Phi_k,d-1(xi0).

Procedure, for each K:
  1. choose tau0 = tau(sigma0) on T1(xi0) (Example A: on the curve {Re h = 0}; Example B: any);
  2. choose p near K*xi0 with L p closest to -h(tau0)/(2 pi i) (lattice search);
  3. solve the SECONDARY system on T1:  h(tau(sigma)) + 2 pi i L p = 0  ->  sigma1;
  4. Newton on the FULL n x n system G(2 pi i p + log tau, tau) = 0 from tau(sigma1);
  5. independent check at y: |Phi_k(y)| / K^{d_k}, |G_j(y, exp(y))| / K^{D_j}.
The theorem predicts |tau* - tau(sigma1)| = O(1/K).

Example A (e = 1, n = 3, fibres are curves moving with y; pi_1(V) = a quadric surface):
  Phi = y1^2 + y2^2 - y3^2 + 3 y1 - 2i y3 + 1 - x
  G2  = y3 (s1 + 2 s2 - s3 - 1) + y1 s2 + s1 s3 - 2
  G3  = y3 (s1 - s2 + 3 s3 - 2) + y2 s1 + s2 - 1
Not a product; dim pi_1(V) = 2 = n - 1, outside Brownawell-Masser and Mantova-Masser.
Example B (e = 2, n = 5, fibres are surfaces; L Z^5 dense in C^2, the "dense case" GK2):
  Phi_k = Q_k(y) - Q_k(xi0) (y.y)/(xi0.xi0) + a_k.y + b_k   (k = 1, 2; random complex Q_k, a_k)
  G_j   = sum_i y_i (B_ji . s - beta_ji) + C_j . s - gamma_j   (j = 3, 4, 5; random complex)
"""
import itertools
import numpy as np
import mpmath as mp

mp.mp.dps = 30
TPI = 2j * mp.pi


def affine_param(M, m, free):
    """tau with M tau = m (M: (n-e) x n), parametrised by the coordinates in `free`."""
    n = M.cols
    bound = [i for i in range(n) if i not in free]
    Mb = mp.matrix([[M[r, i] for i in bound] for r in range(M.rows)])

    def tau(sig):
        rhs = mp.matrix([m[r] - sum(M[r, free[k]] * sig[k] for k in range(len(free)))
                         for r in range(M.rows)])
        tb = mp.lu_solve(Mb, rhs)
        t = [None] * n
        for k, i in enumerate(free):
            t[i] = mp.mpc(sig[k])
        for k, i in enumerate(bound):
            t[i] = tb[k]
        return t
    return tau


def run(ex, K, sigma0, T=2000, ncand=60):
    """Lattice points are searched in a thin cylinder around the ray R+ xi0, between K and K+T:
    only the part of p - K xi0 perpendicular to xi0 matters (Euler: L xi0 = 0), and moving
    along xi0 only changes K."""
    n, e = ex['n'], ex['e']
    xi0, L, c, tau_of = ex['xi0'], ex['L'], ex['c'], ex['tau_of']
    t0 = tau_of(sigma0)
    Lg0 = [mp.log(v) for v in t0]
    h = lambda t: [sum(L[k][i] * (Lg0[i] + mp.log(t[i] / t0[i])) for i in range(n)) + c[k]
                   for k in range(e)]
    gstar = np.array([complex(-v / TPI) for v in h(t0)])
    Ln = np.array([[complex(L[k][i]) for i in range(n)] for k in range(e)])
    xin = np.array([float(v) for v in xi0])
    R = np.rint(np.outer(np.arange(K, K + T), xin)).astype(np.int64)        # T x n
    ms = np.array(list(itertools.product(range(-1, 2), repeat=n)))           # 3^n x n
    vals = (R @ Ln.T)[:, None, :] + (ms @ Ln.T)[None, :, :]
    err = np.linalg.norm(vals - gstar, axis=2).ravel()
    order = np.argsort(err)[:ncand]
    for idx in order:
        it, im = divmod(int(idx), len(ms))
        p = [int(v) for v in R[it] + ms[im]]
        Keff = float(np.dot(p, xin) / np.dot(xin, xin))
        dperp = float(np.linalg.norm(np.array(p) - Keff * xin))
        Lp = [sum(L[k][i] * p[i] for i in range(n)) for k in range(e)]
        sec = lambda *sg: [hv + TPI * lp for hv, lp in zip(h(tau_of(list(sg))), Lp)]
        try:
            s1 = mp.findroot(sec, [mp.mpc(v) for v in sigma0], tol=mp.mpf(10) ** -25)
        except (ValueError, ZeroDivisionError):
            continue
        s1 = list(s1) if isinstance(s1, mp.matrix) else [s1]
        if max(abs(a - b) for a, b in zip(s1, sigma0)) > 0.5:
            continue
        t1 = tau_of(s1)
        if min(abs(v) for v in t1) < 1e-3:
            continue
        # full system, normalised by K^degree
        def full(*t):
            y = [TPI * p[i] + Lg0[i] + mp.log(t[i] / t0[i]) for i in range(n)]
            return ex['F'](y, list(t), Keff)
        try:
            ts = mp.findroot(full, t1, tol=mp.mpf(10) ** -22, maxsteps=100)
        except (ValueError, ZeroDivisionError):
            return dict(K=K, ok=False, why='full Newton failed')
        ts = list(ts)
        y = [TPI * p[i] + Lg0[i] + mp.log(ts[i] / t0[i]) for i in range(n)]
        s_indep = [mp.e ** yi for yi in y]                    # independent exponential
        res = max(abs(r) for r in ex['F'](y, s_indep, Keff))
        return dict(K=K, Keff=Keff, dperp=dperp, ok=True, eps=float(err[idx]),
                    dsec=float(max(abs(a - b) for a, b in zip(s1, sigma0))),
                    dfull=float(max(abs(a - b) for a, b in zip(ts, t1))),
                    res=float(res), absy=float(mp.sqrt(sum(abs(v) ** 2 for v in y))))
    return dict(K=K, ok=False, why='no admissible lattice point / secondary root')


# ---------------- Example A ----------------
def example_A(a, x):
    xi0 = [mp.cos(a), mp.sin(a), mp.mpf(1)]
    L = [[2 * xi0[0], 2 * xi0[1], -2 * xi0[2]]]
    c = [3 * xi0[0] - 2j * xi0[2]]
    x1, x2, x3 = xi0
    M = mp.matrix([[x3, 2 * x3 + x1, -x3], [x3 + x2, -x3, 3 * x3]])
    m = mp.matrix([x3, 2 * x3])
    tau_of = affine_param(M, m, [0])

    def F(y, s, K):
        Phi = y[0] ** 2 + y[1] ** 2 - y[2] ** 2 + 3 * y[0] - 2j * y[2] + 1 - x
        G2 = y[2] * (s[0] + 2 * s[1] - s[2] - 1) + y[0] * s[1] + s[0] * s[2] - 2
        G3 = y[2] * (s[0] - s[1] + 3 * s[2] - 2) + y[1] * s[0] + s[1] - 1
        return [Phi / K ** 2, G2 / K, G3 / K]
    return dict(n=3, e=1, xi0=xi0, L=L, c=c, tau_of=tau_of, F=F)


def sigma0_A(ex):
    """a point of the limit fibre line where Re h = 0 (l is real): sign change in s1."""
    tau_of, L, c = ex['tau_of'], ex['L'], ex['c']
    def reh(sg):
        t = tau_of([sg])
        return mp.re(sum(L[0][i] * mp.log(t[i]) for i in range(3)) + c[0])
    out = []
    xs = np.linspace(-2, 2, 81)
    for X in xs:
        for Y0, Y1 in zip(xs[:-1], xs[1:]):
            try:
                ga, gb = reh(mp.mpc(X, Y0)), reh(mp.mpc(X, Y1))
            except (ValueError, ZeroDivisionError):
                continue
            if ga * gb < 0 and abs(ga) < 3 and abs(gb) < 3:
                u = mp.findroot(lambda u: reh(mp.mpc(X, u)), (Y0, Y1), solver='anderson')
                s0 = mp.mpc(X, u)
                t = tau_of([s0])
                if min(abs(v) for v in t) > 0.05 and all(abs(s0 - o) > 0.5 for o in out):
                    out.append(s0)
            if len(out) >= 2:
                return [[v] for v in out]
    return [[v] for v in out]


# ---------------- Example B ----------------
def example_B(x, seed=7):
    rng = np.random.default_rng(seed)
    n = 5
    rc = lambda *sh: rng.normal(size=sh) + 1j * rng.normal(size=sh)
    xi0n = rng.normal(size=n); xi0n /= np.linalg.norm(xi0n)
    xi0 = [mp.mpf(v) for v in xi0n]
    Q = [rc(n, n) for _ in range(2)]
    Q = [(q + q.T) / 2 for q in Q]
    a = [rc(n) for _ in range(2)]
    b = rc(2)
    B = rc(3, n, n)          # B[j][i] . s  multiplies y_i in G_{j}
    beta = rc(3, n)
    C = rc(3, n)
    gam = rc(3)
    mpq = lambda q: [[mp.mpc(q[i, j]) for j in range(n)] for i in range(n)]
    Qm = [mpq(q) for q in Q]
    quad = lambda q, y: sum(q[i][j] * y[i] * y[j] for i in range(n) for j in range(n))
    qx = [quad(q, xi0) for q in Qm]
    xx = sum(v * v for v in xi0)
    L = [[2 * sum(Qm[k][i][j] * xi0[j] for j in range(n)) - 2 * qx[k] * xi0[i] / xx
          for i in range(n)] for k in range(2)]
    c = [sum(mp.mpc(a[k][i]) * xi0[i] for i in range(n)) for k in range(2)]
    # limit fibre: sum_i xi0_i (B_ji . tau - beta_ji) = 0, j = 3..5
    M = mp.matrix([[sum(xi0[i] * mp.mpc(B[j][i][l]) for i in range(n)) for l in range(n)]
                   for j in range(3)])
    m = mp.matrix([sum(xi0[i] * mp.mpc(beta[j][i]) for i in range(n)) for j in range(3)])
    tau_of = affine_param(M, m, [3, 4])

    def F(y, s, K):
        yy = sum(v * v for v in y)
        Phis = [quad(Qm[k], y) - qx[k] * yy / xx
                + sum(mp.mpc(a[k][i]) * y[i] for i in range(n)) + mp.mpc(b[k]) - x[k]
                for k in range(2)]
        Gs = [sum(y[i] * (sum(mp.mpc(B[j][i][l]) * s[l] for l in range(n)) - mp.mpc(beta[j][i]))
                  for i in range(n))
              + sum(mp.mpc(C[j][l]) * s[l] for l in range(n)) - mp.mpc(gam[j]) for j in range(3)]
        return [v / K ** 2 for v in Phis] + [v / K for v in Gs]
    return dict(n=n, e=2, xi0=xi0, L=L, c=c, tau_of=tau_of, F=F)


# ---------------- Example C ----------------
def example_C(x, seed=11):
    """e = 2, n = 4, REAL X (real quadrics through a real direction xi0): L is real, so
    closure(L Z^4) = R^2 is not all of C^2. The secondary condition splits into
    Re: L log|tau| = -Re c on the limit fibre (an amoeba-plane intersection, Lemma H_e), and
    Im: solved by the lattice (Kronecker in R^2)."""
    rng = np.random.default_rng(seed)
    n = 4
    rc = lambda *sh: rng.normal(size=sh) + 1j * rng.normal(size=sh)
    xi0n = rng.normal(size=n); xi0n /= np.linalg.norm(xi0n)
    xi0 = [mp.mpf(v) for v in xi0n]
    Q = [rng.normal(size=(n, n)) for _ in range(2)]
    Q = [(q + q.T) / 2 for q in Q]
    a = [rc(n) for _ in range(2)]
    b = rc(2)
    B = rc(2, n, n)
    beta = rc(2, n)
    C = rc(2, n)
    gam = rc(2)
    Qm = [[[mp.mpf(q[i, j]) for j in range(n)] for i in range(n)] for q in Q]
    quad = lambda q, y: sum(q[i][j] * y[i] * y[j] for i in range(n) for j in range(n))
    qx = [quad(q, xi0) for q in Qm]
    xx = sum(v * v for v in xi0)
    L = [[2 * sum(Qm[k][i][j] * xi0[j] for j in range(n)) - 2 * qx[k] * xi0[i] / xx
          for i in range(n)] for k in range(2)]
    c = [sum(mp.mpc(a[k][i]) * xi0[i] for i in range(n)) for k in range(2)]
    M = mp.matrix([[sum(xi0[i] * mp.mpc(B[j][i][l]) for i in range(n)) for l in range(n)]
                   for j in range(2)])
    m = mp.matrix([sum(xi0[i] * mp.mpc(beta[j][i]) for i in range(n)) for j in range(2)])
    tau_of = affine_param(M, m, [2, 3])

    def F(y, s, K):
        yy = sum(v * v for v in y)
        Phis = [quad(Qm[k], y) - qx[k] * yy / xx
                + sum(mp.mpc(a[k][i]) * y[i] for i in range(n)) + mp.mpc(b[k]) - x[k]
                for k in range(2)]
        Gs = [sum(y[i] * (sum(mp.mpc(B[j][i][l]) * s[l] for l in range(n)) - mp.mpc(beta[j][i]))
                  for i in range(n))
              + sum(mp.mpc(C[j][l]) * s[l] for l in range(n)) - mp.mpc(gam[j]) for j in range(2)]
        return [v / K ** 2 for v in Phis] + [v / K for v in Gs]
    return dict(n=n, e=2, xi0=xi0, L=L, c=c, tau_of=tau_of, F=F)


def sigma0_C(ex, how_many=2, seed=0):
    """points of the limit fibre on the amoeba-plane intersection  L log|tau| = -Re c
    (two real equations on a complex surface): random sampling, then minimum-norm
    Gauss-Newton in the four real coordinates of sigma."""
    tau_of, L, c = ex['tau_of'], ex['L'], ex['c']
    def resid(z):
        t = tau_of([mp.mpc(z[0], z[1]), mp.mpc(z[2], z[3])])
        return mp.matrix([sum(L[k][i] * mp.log(abs(t[i])) for i in range(4)) + mp.re(c[k])
                          for k in range(2)]), t
    rng = np.random.default_rng(seed)
    starts = []
    for _ in range(3000):
        z = list(rng.normal(size=4) * 2)
        try:
            r, t = resid(z)
        except (ValueError, ZeroDivisionError):
            continue
        if min(abs(w) for w in t) > 0.05:
            starts.append((float(mp.norm(r)), z))
    starts.sort(key=lambda q: q[0])
    out = []
    for _, z in starts[:30]:
        z = mp.matrix([mp.mpf(v) for v in z])
        for _ in range(60):
            r, t = resid(z)
            if mp.norm(r) < mp.mpf(10) ** -25:
                break
            h = mp.mpf(10) ** -12
            J = mp.matrix(2, 4)
            for q in range(4):
                dz = z.copy(); dz[q] += h
                J[:, q] = (resid(dz)[0] - r) / h
            z = z - J.T * mp.lu_solve(J * J.T, r)
        r, t = resid(z)
        if mp.norm(r) < mp.mpf(10) ** -20 and min(abs(w) for w in t) > 0.05 and max(abs(w) for w in t) < 50:
            s0 = [mp.mpc(z[0], z[1]), mp.mpc(z[2], z[3])]
            if all(max(abs(a - b) for a, b in zip(s0, o)) > 0.3 for o in out):
                out.append(s0)
        if len(out) >= how_many:
            break
    return out


def fmt(r):
    if not r['ok']:
        return f"K={r['K']}: FAIL ({r['why']})"
    return (f"K={r['Keff']:.0f}: res={r['res']:.0e} eps={r['eps']:.0e} |d_perp|={r['dperp']:.1f} "
            f"|sig1-sig0|={r['dsec']:.0e} |tau*-tau(sig1)|={r['dfull']:.1e} "
            f"(x K/|d_perp|: {r['dfull'] * r['Keff'] / max(r['dperp'], 1e-9):.2f})")


def main_C():
    print("Example C: e = 2, n = 4, real X (amoeba-plane case), surface fibres")
    for x in [(0, 0), (mp.mpc(3, 1), -2)]:
        exC = example_C(x)
        s0s = sigma0_C(exC)
        if not s0s:
            print("  no amoeba-plane point found")
        for s0 in s0s:
            t = exC['tau_of'](s0)
            reh = [float(sum(exC['L'][k][i] * mp.log(abs(t[i])) for i in range(4)) + mp.re(exC['c'][k]))
                   for k in range(2)]
            print(f"  x={tuple(complex(v) for v in x)}, sigma0={[complex(v) for v in s0]}, "
                  f"Re h(tau0)={reh}")
            print("    " + "; ".join(fmt(run(exC, K, s0, T=4000)) for K in [100, 1000, 10000]))


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "C":
        main_C()
        sys.exit()
    print("Example A: e = 1, n = 3, non-product V with moving curve fibres (light-cone X)")
    for a in [mp.mpf(1), mp.mpf('2.3')]:
        exA = example_A(a, 0)
        for s0 in sigma0_A(exA):
            print(f"  a={float(a)}, sigma0={complex(s0[0]):.4f}")
            for x in [0, mp.mpc(7, -3), 500]:
                exA = example_A(a, x)
                print(f"    x={complex(x)}: " + "; ".join(fmt(run(exA, K, s0, T=800)) for K in [100, 1000, 10000]))
    print("Example B: e = 2, n = 5, dense case (L Z^5 dense in C^2), surface fibres")
    for x in [(0, 0), (mp.mpc(3, 1), -2)]:
        exB = example_B(x)
        for s0 in [[mp.mpc(0.5, 0.3), mp.mpc(-0.4, 0.6)], [mp.mpc(-0.8, -0.2), mp.mpc(0.3, 0.9)]]:
            t = exB['tau_of'](s0)
            print(f"  x={tuple(complex(v) for v in x)}, sigma0={[complex(v) for v in s0]}, "
                  f"min|tau0|={float(min(abs(v) for v in t)):.2f}")
            print("    " + "; ".join(fmt(run(exB, K, s0, T=20000)) for K in [100, 1000, 10000]))
    main_C()
