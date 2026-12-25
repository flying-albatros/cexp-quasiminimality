"""End-to-end check of Theorem G for X x W, W = ker V (matroid M_tri, rank 4 in C^7), X = {Phi = x} a
3-fold cut out by 4 random quadrics (with linear terms).  Steps:
 1. find isolated contacts zeta0 of C = Z(Phi_top) with relint of maximal cones of B(M_tri)
    (cones over flags F1<F2<F3 of flats, lineality R*1 split by the sign of b);
 2. for each contact, start Newton (mpmath) at y0 = K*Re(zeta0) + 2*pi*i*round(K*Im(zeta0)/2pi) + delta,
    with delta the end point of W along the flag (product of the rank-1 minors), and solve
    V e^y = 0, Phi(y) = x  for several K and x;  report residual, |y/K - zeta0| and distinctness."""
import itertools, numpy as np, mpmath as mp
from scipy.optimize import least_squares
mp.mp.dps = 60
rng = np.random.default_rng(7)
V = np.array([[1,1,0,0,0,1,1],[0,1,1,1,0,0,3],[0,0,0,1,1,2,7]], float); n = 7; E = list(range(n))
L = np.linalg.svd(V)[2][3:].conj().T            # 7x4 basis of ker V
rk = lambda S: int(np.linalg.matrix_rank(L[sorted(S), :], tol=1e-9)) if S else 0   # rank function of M_tri
subs = [frozenset(s) for k in range(1, n) for s in itertools.combinations(E, k)]
flats = [S for S in subs if all(rk(S | {e}) > rk(S) for e in E if e not in S)]
byr = {t: [F for F in flats if rk(F) == t] for t in (1, 2, 3)}
chains = [c for c in itertools.product(byr[1], byr[2], byr[3]) if c[0] < c[1] < c[2]]
print(f"maximal chains of flats: {len(chains)}")
# random quadrics Phi_j(y) = y^T A_j y + c_j . y ;  top forms Q_j = y^T A_j y
A = [(lambda M: (M + M.T) / 2)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) for _ in range(4)]
c = [rng.normal(size=n) + 1j * rng.normal(size=n) for _ in range(4)]
Q = lambda z: np.array([z @ Aj @ z for Aj in A])
ind = lambda F: np.array([1.0 if i in F else 0.0 for i in E])
contacts = []
for ch in chains:
    G = np.array([-ind(F) for F in ch]).T           # 7x3 generators
    def res(p):                                    # p = (a1,a2,a3,b, eta(7))
        a, b, eta = p[:3], p[3], p[4:]
        z = G @ a + b + 1j * eta
        q = Q(z)
        return np.concatenate([q.real, q.imag, [a.sum() - 1]])
    for trial in range(6):
        p0 = np.concatenate([rng.dirichlet(np.ones(3)), rng.normal(size=1), rng.normal(size=n)])
        lo = np.concatenate([[0.0]*3, [-np.inf], [-np.inf]*n]); hi = np.concatenate([[1.0]*3, [np.inf], [np.inf]*n])
        sol = least_squares(res, p0, bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        a, b = sol.x[:3], sol.x[3]
        if np.linalg.norm(res(sol.x)) < 1e-11 and a.min() > 0.02 and abs(b) > 0.02:
            zeta = G @ a + b + 1j * sol.x[4:]
            # isolatedness: Jacobian of omega -> Q(Vs omega + i eta) at omega0 (Vs = [G, sign(b) 1])
            Vs = np.column_stack([G, np.sign(b) * np.ones(n)])
            J = np.column_stack([2 * np.array([Aj @ zeta for Aj in A]) @ Vs[:, t] for t in range(4)])
            if abs(np.linalg.det(J)) > 1e-6:
                contacts.append((ch, a, b, zeta)); break
print(f"chains with an isolated contact found: {len(contacts)} (searched {len(chains)} chains, 6 starts each)")

def end_point(ch):
    """delta with e^delta in the initial degeneration of W along the flag: block B_t gets the rank-1 minor."""
    F = [frozenset()] + list(ch) + [frozenset(E)]
    s = np.zeros(n, complex)
    for t in range(1, 5):
        B = sorted(F[t] - F[t - 1]); prev = sorted(F[t - 1])
        N = np.eye(4) if not prev else np.linalg.svd(L[prev, :])[2][rk(F[t - 1]):].conj().T
        M = L[B, :] @ N
        u = np.linalg.svd(M)[0][:, 0]
        s[B] = u
    return np.log(s.astype(complex))

def F_sys(x):
    Vm = [[mp.mpf(v) for v in row] for row in V]
    Am = [[[mp.mpc(Aj[i, k]) for k in range(n)] for i in range(n)] for Aj in A]
    cm = [[mp.mpc(cj[i]) for i in range(n)] for cj in c]
    def F(*y):
        e = [mp.exp(t) for t in y]
        out = [sum(Vm[r][i] * e[i] for i in range(n)) for r in range(3)]
        for j in range(4):
            out.append(sum(y[i] * sum(Am[j][i][k] * y[k] for k in range(n)) for i in range(n))
                       + sum(cm[j][i] * y[i] for i in range(n)) - x)
        return out
    return F

shown = 0
for ch, a, b, zeta in contacts[:4]:
    delta = end_point(ch)
    print(f"flag {[sorted(i+1 for i in F) for F in ch]}  a={np.round(a,3)}  b={b:+.3f}")
    for x in (0, 3 + 4j, -50):
        F = F_sys(mp.mpc(x)); line = []; prev = None
        for K in (6, 12, 24, 48):
            k = np.round(K * zeta.imag / (2 * np.pi))
            y0 = [mp.mpc(K * zeta.real[i] + delta[i].real, 2 * np.pi * k[i] + delta[i].imag) for i in range(n)]
            try:
                y = mp.findroot(F, y0, tol=mp.mpf(10) ** -40, maxsteps=80)
                r = max(abs(t) for t in F(*y))
                dev = max(abs(y[i] / K - complex(zeta[i])) for i in range(n))
                line.append(f"K={K}: |F|={float(r):.0e} |y/K-z0|={float(dev):.2f}")
            except Exception as ex:
                line.append(f"K={K}: no conv")
        print(f"   x={x}: " + "; ".join(line))
