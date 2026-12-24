import numpy as np
from scipy.optimize import least_squares
exec(open('cone.py').read().split("rng = np.random.default_rng(1)")[0])
rng = np.random.default_rng(1)
b, c = rng.normal(size=3), rng.normal(size=3) * rng.uniform(0.2, 2)   # trial 0 data
a = b + 1j * c
Phi = lambda z: np.array([np.sum(z ** 2), z[3] - a @ z[:3]])
# re-find the plane of trial 0
V = rng.normal(size=(20000, 4)); V /= np.linalg.norm(V, axis=1)[:, None]
best = None
for _ in range(3000):
    P = np.linalg.qr(rng.normal(size=(4, 2)))[0]
    ph = np.linspace(0, np.pi, 90)
    d = np.array([in_A(P @ np.array([np.cos(t), np.sin(t)]), b, c) for t in ph])
    if best is None or d.max() < best[0]:
        best = (d.max(), P)
P = best[1]
print("a =", np.round(a, 4)); print("Pi basis:\n", np.round(P, 4))
# (1) brute force: for v on Pi's circle, min over w in R^4 of |Phi(v + i w)|  (many restarts)
def minres(v):
    f = lambda w: np.concatenate([Phi(v + 1j * w).real, Phi(v + 1j * w).imag])
    return min(np.linalg.norm(least_squares(f, rng.normal(size=4) * s).fun)
               for s in (0.3, 1, 3) for _ in range(15))
ph = np.linspace(0, np.pi, 181)
mins = [minres(P @ np.array([np.cos(t), np.sin(t)])) for t in ph]
print(f"(1) on Pi: min over the circle of  min_w |Phi(v+iw)|  = {min(mins):.4f}   (0 would mean Pi meets Re C_X)")
# (2) sanity of in_A: for random v with disc >= 0 brute force finds a zero; with disc < 0 it does not
ok = 0; tot = 0
for v in V[:300]:
    d = in_A(v, b, c)
    if d is None: continue
    r = minres(v); tot += 1
    ok += (d >= 0) == (r < 1e-8)
print(f"(2) in_A agrees with brute force on {ok}/{tot} random directions")
# (3) the cone condition gives |Re y| ~ |Im y| on X itself: sample X points far out
x = 7 - 2j
