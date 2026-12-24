# Escape diagnostic at the EAC frontier.  System in (y1,y2) with parameter x:
#   F1 = 1 + e^{y1} + e^{x y2},   F2 = 1 + e^{y2} + e^{x y1} + y1*y2
# Frequencies depend on x and degenerate on the real axis; the mixing term y1*y2 puts the fibre
# outside L x W.  A witness via an existential formula needs ALL solutions to escape to infinity
# as x approaches an uncountable boundary curve.  We map m(x) = min |y| over solutions.
import numpy as np, warnings, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
warnings.filterwarnings("ignore")
rng = np.random.default_rng(5)
starts = (rng.uniform(-3,3,(500,2)) + 1j*rng.uniform(-3,3,(500,2)))
def solve_all(x):
    Y = starts.copy()
    for _ in range(60):
        y1,y2 = Y[:,0],Y[:,1]
        F1 = 1+np.exp(y1)+np.exp(x*y2); F2 = 1+np.exp(y2)+np.exp(x*y1)+y1*y2
        a,b = np.exp(y1), x*np.exp(x*y2)          # dF1/dy1, dF1/dy2
        c,d = x*np.exp(x*y1)+y2, np.exp(y2)+y1    # dF2/dy1, dF2/dy2
        det = a*d-b*c
        dy1 = ( d*F1-b*F2)/det; dy2 = (-c*F1+a*F2)/det
        Y = Y - np.column_stack([dy1,dy2])
        Y[~np.isfinite(Y)] = 50
    y1,y2 = Y[:,0],Y[:,1]
    res = np.abs(1+np.exp(y1)+np.exp(x*y2)) + np.abs(1+np.exp(y2)+np.exp(x*y1)+y1*y2)
    ok = (res < 1e-9) & (np.abs(Y).max(axis=1) < 20)
    return np.linalg.norm(Y[ok],axis=1)
n=61; A=np.linspace(-3,3,n); B=np.linspace(-2,2,n); M=np.full((n,n),np.nan); cnt=np.zeros((n,n))
for i,b in enumerate(B):
    for j,a in enumerate(A):
        r = solve_all(a+1j*b)
        cnt[i,j] = len(np.unique(np.round(r,6)))
        if len(r): M[i,j] = r.min()
print(f"grid {n}x{n}: x-points with no solution found: {int(np.isnan(M).sum())}")
print(f"min|y| over grid: max {np.nanmax(M):.2f}, median {np.nanmedian(M):.2f}")
# behaviour as x approaches the real axis (Im x -> 0) along a few vertical lines
for a in [-2.0, -0.5, 0.7, 2.3]:
    vals=[(bb, solve_all(a+1j*bb).min()) for bb in [0.5,0.1,0.02,0.0,-0.02,-0.1,-0.5]]
    print(f"Re x={a:4}: " + ", ".join(f"Im={bb:+.2f}:{v:.2f}" for bb,v in vals))
plt.figure(figsize=(7,4.5)); plt.imshow(M, origin="lower", extent=[-3,3,-2,2], aspect="auto", cmap="viridis")
plt.colorbar(label="min |y| over solutions"); plt.xlabel("Re x"); plt.ylabel("Im x")
plt.title("Escape diagnostic: 1+e^{y1}+e^{x y2}=0, 1+e^{y2}+e^{x y1}+y1 y2=0")
plt.tight_layout(); plt.savefig("/home/user/cexp-not-quasiminimal/num/escape_map.png", dpi=110)
