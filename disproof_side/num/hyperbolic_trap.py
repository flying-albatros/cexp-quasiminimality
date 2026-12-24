# Construction 2 (hyperbolic trap):  G1 = e^{y2} - (e^{y1}-2)(e^{x y1}+3),  G2 = 1 + h e^{x y2} e^{y1}.
# On the curve C_x = {G1 = 0} (a hyperbolic log-covering), e^{x y2} = g^x e^{2 pi i x k} is tiny on
# sheets k >> 0 when Im x > 0, so G2 ~ 1 there.  Does G2 really avoid 0 on C_x?
import numpy as np, warnings; warnings.filterwarnings("ignore")
rng = np.random.default_rng(3)
def sols(x, h, n=3000):
    Y = rng.uniform(-8, 8, (n, 2)) + 1j*rng.uniform(-8, 8, (n, 2))
    for _ in range(80):
        y1, y2 = Y[:, 0], Y[:, 1]
        E1, Ex1, E2, Ex2 = np.exp(y1), np.exp(x*y1), np.exp(y2), np.exp(x*y2)
        G1 = E2 - (E1-2)*(Ex1+3); G2 = 1 + h*Ex2*E1
        a = -(E1*(Ex1+3) + (E1-2)*x*Ex1); b = E2
        e = h*Ex2*E1;                      f = h*x*Ex2*E1
        det = a*f - b*e
        Y = Y - np.column_stack([(f*G1-b*G2)/det, (-e*G1+a*G2)/det]); Y[~np.isfinite(Y)] = 1e3
    y1, y2 = Y[:, 0], Y[:, 1]
    r = np.abs(np.exp(y2)-(np.exp(y1)-2)*(np.exp(x*y1)+3)) + np.abs(1+h*np.exp(x*y2)*np.exp(y1))
    return Y[(r < 1e-9) & (np.abs(Y).max(axis=1) < 30)]
for x in [0.4+0.8j, -1.3+0.5j, 2.1+1.7j, 0.7+0.05j]:
    for h in [1e-1, 1e-3, 1e-6]:
        S = sols(x, h)
        k = np.round(np.imag(S[:, 1])/(2*np.pi)) if len(S) else []
        print(f"x={x}, h={h:g}: {len(np.unique(np.round(S,6),axis=0))} distinct solutions, "
              f"min|y|={np.linalg.norm(S,axis=1).min() if len(S) else float('nan'):.2f}, "
              f"sheet index Im(y2)/2pi in [{min(k) if len(k) else 0:.0f},{max(k) if len(k) else 0:.0f}]")
