# Re-examine targets x where the random-start search in transient_cover.py finds no solution, by
# path continuation: take a solution at a nearby x0 and track it along x0 -> x in small steps.
import numpy as np, warnings; warnings.filterwarnings("ignore")
from transient_cover import a, b, PHIS, solve

def newton(phi, dphi, y, x, iters=30):
    for _ in range(iters):
        E = np.exp(y)
        F = np.array([E @ a - 1, E @ b - 1, phi(y[None])[0] - x])
        J = np.vstack([a*E, b*E, dphi(y[None])[0]])
        y = y - np.linalg.solve(J, F)
    E = np.exp(y)
    return y, abs(E @ a - 1) + abs(E @ b - 1) + abs(phi(y[None])[0] - x)

def track(phi, dphi, y, x0, x1, steps=400):
    for t in np.linspace(0, 1, steps + 1)[1:]:
        y, r = newton(phi, dphi, y, x0 + t*(x1 - x0), iters=8)
        if not np.isfinite(r) or r > 1e-6:
            return None, r
    return newton(phi, dphi, y, x1)

for name, (phi, dphi) in PHIS.items():
    xs = [u + 1j*v for u in np.linspace(-60, 60, 9) for v in np.linspace(-60, 60, 9)]
    xs += list(np.linspace(-200, 200, 21))
    found = {}
    for x in xs:
        S = solve(phi, dphi, x)
        if len(S): found[x] = S[np.argmin(np.linalg.norm(S, axis=1))]
    misses = [x for x in xs if x not in found]
    report = []
    for x in misses:
        ok = False
        for x0 in sorted(found, key=lambda z: abs(z - x))[:6]:
            y, r = track(phi, dphi, found[x0], x0, x)
            if y is not None and r < 1e-10:
                ok = True; report.append(f"x={x:.0f}: reached by continuation from {x0:.0f} "
                                         f"(|y|={np.linalg.norm(y):.1f}, residual {r:.0e})"); break
        if not ok: report.append(f"x={x:.0f}: NOT reached from 6 neighbours")
    print(f"Phi = {name}: {len(misses)} misses after random starts")
    for line in report: print("   " + line)
