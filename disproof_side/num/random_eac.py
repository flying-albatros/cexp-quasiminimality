# Random search for EAC counterexamples outside all proved cases (n=3, dim pi_1(V)=2, mixing):
#   P1 = a.s + d1*u1*s2 + b.u + c   = 0
#   P2 = a'.s + d2*u2*s3 + b'.u + c' = 0
#   P3 = u1*u2 + u3^2 + e1*u1 + e0  = 0      (pure additive, nonlinear)
# with s = exp(u).  An instance with no exponential point would be a candidate counterexample.
import numpy as np, warnings; warnings.filterwarnings("ignore")
rng = np.random.default_rng(4)
def cz(*shape): return rng.normal(size=shape)+1j*rng.normal(size=shape)
def instance():
    return dict(a=cz(3), ap=cz(3), b=cz(3), bp=cz(3), c=cz(), cp=cz(), d1=cz(), d2=cz(), e1=cz(), e0=cz())
def residual(p, z):
    u1,u3 = z
    u2 = -(u3**2 + p['e1']*u1 + p['e0'])/u1
    u = np.array([u1,u2,u3]); s = np.exp(u)
    return np.array([p['a']@s + p['d1']*u1*s[1] + p['b']@u + p['c'],
                     p['ap']@s + p['d2']*u2*s[2] + p['bp']@u + p['cp']])
def solve(p, starts):
    for _ in range(starts):
        z = rng.uniform(-3,3,2)+1j*rng.uniform(-6,6,2)
        for _ in range(60):
            if abs(z[0])<1e-10: break
            r = residual(p,z); h=1e-7
            J = np.column_stack([(residual(p,z+np.array([h,0]))-r)/h, (residual(p,z+np.array([0,h]))-r)/h])
            try: d = np.linalg.solve(J,r)
            except np.linalg.LinAlgError: break
            if not np.all(np.isfinite(d)): break
            z = z-d
            if np.linalg.norm(d)<1e-11:
                if np.linalg.norm(residual(p,z))<1e-8: return True
                break
    return False
N=150; bad=[]
for i in range(N):
    p = instance()
    if not solve(p, 300): bad.append(p)
still = [p for p in bad if not solve(p, 6000)]
print(f"random instances: {N}; no point after 300 starts: {len(bad)}; after 6000 more: {len(still)}")
