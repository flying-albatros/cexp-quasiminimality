"""Fast fixed-sheet version of Theorem E_m's reduction for X x W(M_tri) (analytic Jacobians, mpmath).
Coordinates on the end of W along the flag cone: log s = Vlog w + E lam, with V s = 0 solved for lam
(inner Newton from the end point), and the outer Newton solves Phi(Vlog w + E lam(w) + 2 pi i k) = x
for w from w0 = K omega0, with the sheet k = round(K theta) fixed.  E_m predicts a root with
y = K zeta0 + O(1), i.e. K*|y/K - zeta0| bounded, and distinct sheets give distinct exponential points."""
import numpy as np, mpmath as mp, sys
exec(open('eac_mtri.py').read().split("shown = 0")[0])     # matroid, quadrics A,c, contacts, end_point
mp.mp.dps = 60
Vm = mp.matrix(V.tolist())
Am = [mp.matrix([[mp.mpc(Aj[i, l]) for l in range(n)] for i in range(n)]) for Aj in A]
cm = [mp.matrix([mp.mpc(v) for v in cj]) for cj in c]
def setup(ch, b):
    Fl = [frozenset()] + list(ch) + [frozenset(E)]
    blocks = [sorted(Fl[t] - Fl[t - 1]) for t in range(1, 5)]
    Vlog = np.column_stack([-ind(F) for F in ch] + [np.sign(b) * np.ones(n)])
    Emat = np.column_stack([np.eye(n)[i] for B in blocks for i in B[1:]])
    return mp.matrix(Vlog.tolist()), mp.matrix(Emat.tolist()), np.column_stack([Vlog, Emat])
def inner(VL, EM, w, lam):
    for _ in range(60):
        ls = VL * w + EM * lam
        mx = max(mp.re(ls[i]) for i in range(n))
        s = mp.matrix([mp.exp(ls[i] - mx) for i in range(n)])
        G = Vm * s
        J = Vm * mp.diag(s) * EM
        d = mp.lu_solve(J, -G)
        lam = lam + d
        if mp.norm(d) < mp.mpf(10) ** -45: break
    ls = VL * w + EM * lam; mx = max(mp.re(ls[i]) for i in range(n))
    s = mp.matrix([mp.exp(ls[i] - mx) for i in range(n)])
    return lam, s
def solve(ch, a, b, zeta, x, K):
    VL, EM, VE = setup(ch, b)
    omega0 = [*a, abs(b)]; theta = zeta.imag / (2 * np.pi)
    k = mp.matrix([2j * mp.pi * int(v) for v in np.round(K * theta)])
    coef = np.linalg.solve(VE.astype(complex), end_point(ch))
    lam = mp.matrix([mp.mpc(v) for v in coef[4:]])
    w = mp.matrix([mp.mpc(K * o) for o in omega0])
    for it in range(80):
        lam, s = inner(VL, EM, w, lam)
        y = VL * w + EM * lam + k
        F = mp.matrix([(y.T * Am[j] * y)[0] + (cm[j].T * y)[0] - x for j in range(4)])
        Jg = Vm * mp.diag(s)
        JL, JR = Jg * EM, Jg * VL                        # d lam / d w, column by column
        dlam = mp.matrix(EM.cols, VL.cols)
        for t in range(VL.cols):
            col = mp.lu_solve(JL, -JR.column(t))
            for r in range(EM.cols): dlam[r, t] = col[r]
        dy = VL + EM * dlam
        dPhi = mp.matrix(4, n)
        for j in range(4):
            g = 2 * Am[j] * y + cm[j]
            for i in range(n): dPhi[j, i] = g[i]
        d = mp.lu_solve(dPhi * dy, -F)
        w = w + d
        if mp.norm(d) < mp.mpf(10) ** -40: break
    lam, s = inner(VL, EM, w, lam)
    y = VL * w + EM * lam + k
    mx = max(mp.re(y[i]) for i in range(n))
    rW = mp.norm(Vm * mp.matrix([mp.exp(y[i] - mx) for i in range(n)]))
    rX = max(abs((y.T * Am[j] * y)[0] + (cm[j].T * y)[0] - x) for j in range(4))
    dev = max(abs(y[i] / K - complex(zeta[i])) for i in range(n))
    return y, float(rW), float(rX), float(dev), it
for idx, (ch, a, b, zeta) in enumerate(contacts[:3]):
    print(f"flag {[sorted(i+1 for i in F) for F in ch]}  omega0={np.round([*a, abs(b)],3)}"); sys.stdout.flush()
    for x in (0, 3 + 4j, -50):
        pts = []; line = []
        for K in (8, 16, 32, 64, 128):
            try:
                y, rW, rX, dev, it = solve(ch, a, b, zeta, mp.mpc(x), K)
                pts.append(y); line.append(f"K={K}: res={max(rW, rX):.0e} K*dev={K*dev:.2f} ({it} it)")
            except Exception as ex:
                line.append(f"K={K}: fail ({type(ex).__name__})")
        dmin = min((float(mp.norm(p - q)) for i, p in enumerate(pts) for q in pts[i+1:]), default=float('nan'))
        print(f"   x={x}: " + "; ".join(line) + f"; min distance between the {len(pts)} points = {dmin:.1f}")
        sys.stdout.flush()
