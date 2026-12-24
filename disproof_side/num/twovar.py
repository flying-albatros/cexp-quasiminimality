# E = {x : exists y1,y2 with F1 = F2 = 0}, families mixing e^{x y1} with two quantified variables.
# Fibres V_x lie outside all proved EAC cases (not BM, not Mantova-Masser, not L x W).
# A region of x with no solutions would refute quasiminimality.
import numpy as np, warnings, sys; warnings.filterwarnings("ignore")
rng = np.random.default_rng(2)
fams = {
 "A: e^y1+e^y2+y2, e^{x y1}+y1 e^y2-2": (
   lambda x,y1,y2: np.array([np.exp(y1)+np.exp(y2)+y2, np.exp(x*y1)+y1*np.exp(y2)-2]),
   lambda x,y1,y2: np.array([[np.exp(y1), np.exp(y2)+1],
                             [x*np.exp(x*y1)+np.exp(y2), y1*np.exp(y2)]])),
 "B: e^y1+y1 y2-1, e^{x y1}+e^{i y2}-y1": (
   lambda x,y1,y2: np.array([np.exp(y1)+y1*y2-1, np.exp(x*y1)+np.exp(1j*y2)-y1]),
   lambda x,y1,y2: np.array([[np.exp(y1)+y2, y1],
                             [x*np.exp(x*y1)-1, 1j*np.exp(1j*y2)]])),
 "C: e^{x e^y1}-y2, e^y2+y1^2-x": (
   lambda x,y1,y2: np.array([np.exp(x*np.exp(y1))-y2, np.exp(y2)+y1**2-x]),
   lambda x,y1,y2: np.array([[x*np.exp(y1)*np.exp(x*np.exp(y1)), -1],
                             [2*y1, np.exp(y2)]])),
}
def solve(F, J, x, starts, warm):
    cands = list(warm) + [rng.uniform(-3,3,2)+1j*rng.uniform(-6,6,2) for _ in range(starts)]
    for z in cands:
        z = np.array(z, dtype=complex)
        for _ in range(50):
            try: d = np.linalg.solve(J(x,*z), F(x,*z))
            except np.linalg.LinAlgError: break
            if not np.all(np.isfinite(d)): break
            z = z - d
            if np.linalg.norm(d) < 1e-12:
                if np.linalg.norm(F(x,*z)) < 1e-9: return z
                break
    return None
n = 21
for name,(F,J) in fams.items():
    unsolved = []; warm=[]
    for a in np.linspace(-3,3,n):
        for b in np.linspace(-3,3,n):
            x = a+1j*b
            z = solve(F,J,x,150,warm[-3:])
            if z is None: unsolved.append(x)
            else: warm.append(z)
    still = [x for x in unsolved if solve(F,J,x,4000,[]) is None]
    print(f"{name}: grid {n}x{n} over [-3,3]^2: unsolved after 150 starts {len(unsolved)}, "
          f"after 4000 more {len(still)} {np.round(still,2) if still else ''}")
