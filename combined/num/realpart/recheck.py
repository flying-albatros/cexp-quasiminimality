import numpy as np, sys
from scipy.optimize import least_squares
exec(open('ci.py').read().split("def in_A(")[0].replace("m_cc = min(", "m_cc = 0 and min("))
def in_A_wide(v):
    for sc in [0.5, 1, 2, 5, 10, 30, 100]:
        for _ in range(60):
            r = least_squares(lambda w: F(v + 1j * w) / (1 + np.linalg.norm(w)) ** 3, rng.normal(size=4) * sc)
            if np.linalg.norm(F(v + 1j * r.x)) < 1e-9 * (1 + np.linalg.norm(r.x)) ** 3:
                return True, np.linalg.norm(r.x)
    return False, None
def in_A_narrow(v, tries=40):
    for _ in range(tries):
        r = least_squares(lambda w: F(v + 1j * w), rng.normal(size=4) * rng.choice([0.5, 1, 2]))
        if np.linalg.norm(r.fun) < 1e-10: return True
    return False
V = rng.normal(size=(400, 4)); V /= np.linalg.norm(V, axis=1)[:, None]
missed = [v for v in V if not in_A_narrow(v)]
found = [in_A_wide(v) for v in missed]
print(f"{kind} seed {seed}: narrow search missed {len(missed)}/400; wide search finds {sum(f for f, _ in found)} of those "
      f"(|Im zeta| up to {max([n for f, n in found if f] or [0]):.1f}); still missing: {sum(not f for f, _ in found)}")
