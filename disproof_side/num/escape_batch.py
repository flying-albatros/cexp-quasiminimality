# Batch escape diagnostic: 12 random 2-variable systems with x-dependent exponents and mixing.
#   F_i = c_i0 + sum_{j=1..3} c_ij exp(a_ij(x) y1 + b_ij(x) y2) + d_i y1 y2,
# a_ij, b_ij drawn from {0, 1, -1, 2, x, -x, x+1, 2x, 1-x}.  For each family map
# m(x) = min |y| over solutions on a 25x25 grid of x in [-3,3]x[-2,2]; a blow-up of m along a curve,
# or an empty fibre, would signal an escape boundary (the shape a counterexample needs).
import numpy as np, warnings; warnings.filterwarnings("ignore")
rng = np.random.default_rng(6)
choices = [lambda x:0*x, lambda x:1+0*x, lambda x:-1+0*x, lambda x:2+0*x, lambda x:x,
           lambda x:-x, lambda x:x+1, lambda x:2*x, lambda x:1-x]
names = ["0","1","-1","2","x","-x","x+1","2x","1-x"]
def family():
    c = rng.normal(size=(2,4))+1j*rng.normal(size=(2,4)); d = rng.normal(size=2)+1j*rng.normal(size=2)
    A = rng.integers(0,9,(2,3)); B = rng.integers(0,9,(2,3))
    return c,d,A,B
def solve_all(fam, x, starts):
    c,d,A,B = fam
    a = np.array([[choices[A[i,j]](x) for j in range(3)] for i in range(2)])
    b = np.array([[choices[B[i,j]](x) for j in range(3)] for i in range(2)])
    Y = starts.copy()
    for _ in range(60):
        y1,y2 = Y[:,0],Y[:,1]
        F = []; J = []
        for i in range(2):
            E = [np.exp(a[i,j]*y1+b[i,j]*y2) for j in range(3)]
            F.append(c[i,0]+sum(c[i,j+1]*E[j] for j in range(3))+d[i]*y1*y2)
            J.append((sum(c[i,j+1]*a[i,j]*E[j] for j in range(3))+d[i]*y2,
                      sum(c[i,j+1]*b[i,j]*E[j] for j in range(3))+d[i]*y1))
        det = J[0][0]*J[1][1]-J[0][1]*J[1][0]
        dy1 = ( J[1][1]*F[0]-J[0][1]*F[1])/det; dy2 = (-J[1][0]*F[0]+J[0][0]*F[1])/det
        Y = Y-np.column_stack([dy1,dy2]); Y[~np.isfinite(Y)] = 50
    y1,y2 = Y[:,0],Y[:,1]
    res = 0
    for i in range(2):
        res = res+np.abs(c[i,0]+sum(c[i,j+1]*np.exp(a[i,j]*y1+b[i,j]*y2) for j in range(3))+d[i]*y1*y2)
    ok = (res<1e-9)&(np.abs(Y).max(axis=1)<25)
    return np.linalg.norm(Y[ok],axis=1)
starts = rng.uniform(-3,3,(400,2))+1j*rng.uniform(-3,3,(400,2))
n=25; X=[a+1j*b for b in np.linspace(-2,2,n) for a in np.linspace(-3,3,n)]
for k in range(12):
    fam = family(); m = np.array([ (lambda r: r.min() if len(r) else np.nan)(solve_all(fam,x,starts)) for x in X])
    empty = int(np.isnan(m).sum())
    # retry empties with many more starts
    big = rng.uniform(-6,6,(4000,2))+1j*rng.uniform(-6,6,(4000,2))
    still = sum(1 for x,v in zip(X,m) if np.isnan(v) and len(solve_all(fam,x,big))==0)
    A,B = fam[2],fam[3]
    ex = "; ".join(f"e^({names[A[i,j]]})y1+({names[B[i,j]]})y2" for i in range(1) for j in range(3))
    print(f"family {k:2d}: empty fibres {empty} -> after 4000 starts {still}; "
          f"max min|y| {np.nanmax(m):6.2f}, median {np.nanmedian(m):5.2f}   [F1 exps: {ex}]")
