# Construction 3 (transient cover).  L = {s in (C^x)^3 : a.s = 1, b.s = 1} is a line; the curve
#   C = {y in C^3 : e^y in L}
# is the Z^3-homology cover of a 3-punctured line (transient: random walk on Z^3 is transient),
# so the Picard-type "omits only a polar set" constraint for parabolic curves does not apply.
# E_Phi = {x : exists y in C, Phi(y) = x}, with V = {Phi = x} x L (n = 3, dim pi_1 = 2, X x W with
# X nonlinear: outside Brownawell-Masser, Mantova-Masser and L x W).  Does Phi|C omit anything?
import numpy as np, warnings, sys; warnings.filterwarnings("ignore")
rng = np.random.default_rng(21)
a = rng.normal(size=3) + 1j*rng.normal(size=3); b = rng.normal(size=3) + 1j*rng.normal(size=3)
PHIS = {
  "sum of squares y1^2+y2^2+y3^2": (lambda y: (y**2).sum(1), lambda y: 2*y),
  "product y1*y2*y3":              (lambda y: y.prod(1),
                                    lambda y: np.column_stack([y[:,1]*y[:,2], y[:,0]*y[:,2], y[:,0]*y[:,1]])),
  "y1*y2 + y3^3":                  (lambda y: y[:,0]*y[:,1] + y[:,2]**3,
                                    lambda y: np.column_stack([y[:,1], y[:,0], 3*y[:,2]**2])),
}
def solve(phi, dphi, x, n=2500, iters=80):
    Y = rng.uniform(-6, 6, (n, 3)) + 1j*rng.uniform(-40, 40, (n, 3))
    for _ in range(iters):
        E = np.exp(Y)
        F = np.column_stack([E @ a - 1, E @ b - 1, phi(Y) - x])
        J = np.stack([a[None, :]*E, b[None, :]*E, dphi(Y)], axis=1)       # (n,3,3)
        try: step = np.linalg.solve(J, F[:, :, None])[:, :, 0]
        except np.linalg.LinAlgError: step = np.zeros_like(F)
        Y = Y - step; Y[~np.isfinite(Y)] = 1e3; Y[np.abs(Y) > 1e3] = 1e3
    E = np.exp(Y)
    r = np.abs(E @ a - 1) + np.abs(E @ b - 1) + np.abs(phi(Y) - x)
    return Y[(r < 1e-8) & (np.abs(Y).max(1) < 200)]
def scan():
  for name, (phi, dphi) in PHIS.items():
      xs = [u + 1j*v for u in np.linspace(-60, 60, 9) for v in np.linspace(-60, 60, 9)]
      xs += [t for t in np.linspace(-200, 200, 21)]           # the real axis, where Phi's real form
      miss, ms, misses = 0, [], []                                         # might steer values away
      for x in xs:
          S = solve(phi, dphi, x)
          if len(S) == 0:
              S = solve(phi, dphi, x, n=20000)
          if len(S) == 0: miss += 1; misses.append(x)
          else: ms.append(np.linalg.norm(S, axis=1).min())
      print(f"Phi = {name}: {len(xs)} targets x, no solution found for {miss}; "
            f"min|y| ranges {min(ms):.1f}..{max(ms):.1f}; misses: {misses}")

if __name__ == '__main__':
    scan()
