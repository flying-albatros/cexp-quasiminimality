"""REVIEW.md #A1: a point where the 'non-biholomorphic' condition of Lemma T is vacuous.

C = {f = g = 0} in C^4 (k = 2), with
    f = (z1^2+z2^2)^2 + z3^4 + z4^4 + eps*(z3*z1^3 + z4*z2^3),   g = z2*z3 - z1*z4.
eta = (1, i, 0, 0) is a smooth point of C, C has no real points (f > 0 on R^4 minus 0),
and T_eta C = span_C(e1, e2) is a complexified real subspace, so Re(eta) = e1 lies in T_eta C.

Claim checked here: for EVERY real B: R^4 -> R^2 with B(Re eta) = 0, the restriction of B_C to
T_eta C is singular. So once Re(A eta) lies in span(tau) (k = 2 linear conditions on q_tau o A),
the point A eta is automatically critical for pi_tau|AC: 0 extra conditions, not 2.
By contrast, at a generic point zeta of C the same determinant is a non-zero complex number for
random B with B Re(zeta) = 0, and it vanishes only on a codimension-2 set of B.
"""
import numpy as np
rng = np.random.default_rng(0)
eps = 0.1

def f(z):
    z1, z2, z3, z4 = z
    return (z1**2 + z2**2)**2 + z3**4 + z4**4 + eps*(z3*z1**3 + z4*z2**3)

def g(z):
    z1, z2, z3, z4 = z
    return z2*z3 - z1*z4

def grad(F, z, h=1e-7):
    out = np.zeros(4, complex)
    for j in range(4):
        e = np.zeros(4, complex); e[j] = h
        out[j] = (F(z + e) - F(z - e))/(2*h)
    return out

def tangent_basis(z):
    J = np.vstack([grad(f, z), grad(g, z)])          # 2 x 4 complex Jacobian
    _, s, Vh = np.linalg.svd(J)
    return Vh.conj().T[:, 2:], s                      # kernel (4 x 2), singular values

eta = np.array([1, 1j, 0, 0], complex)
print("f(eta), g(eta) =", f(eta), g(eta))
T, s = tangent_basis(eta)
print("singular values of the Jacobian at eta (both > 0 => smooth):", s)
# T_eta C should be span(e1, e2): components 3, 4 vanish
print("max |components 3,4| of a basis of T_eta C:", np.abs(T[2:, :]).max())

# real-point check: min of f on random real unit vectors
X = rng.normal(size=(200000, 4)); X /= np.linalg.norm(X, axis=1)[:, None]
fx = (X[:, 0]**2 + X[:, 1]**2)**2 + X[:, 2]**4 + X[:, 3]**4 + eps*(X[:, 2]*X[:, 0]**3 + X[:, 3]*X[:, 1]**3)
print("min f on 2e5 random real unit vectors (should be > 0):", fx.min())

def random_B_killing(x):
    """random real 2x4 B with B x = 0"""
    B = rng.normal(size=(2, 4))
    P = np.eye(4) - np.outer(x, x)/np.dot(x, x)
    return B @ P

def det_on_T(B, T):
    return np.linalg.det(B.astype(complex) @ T)

x = eta.real
dets = [abs(det_on_T(random_B_killing(x), T)) for _ in range(1000)]
print("eta:   max |det(B_C|T)| over 1000 random B with B Re(eta)=0:", max(dets))

# a generic point of C: solve for a random point by Newton from a random start
def newton_point(z, steps=60):
    for _ in range(steps):
        J = np.vstack([grad(f, z), grad(g, z)])
        F = np.array([f(z), g(z)])
        dz = np.linalg.lstsq(J, -F, rcond=None)[0]
        z = z + dz
    return z
z0 = newton_point(rng.normal(size=4) + 1j*rng.normal(size=4))
print("generic point residual:", abs(f(z0)), abs(g(z0)))
T0, _ = tangent_basis(z0)
dets0 = [abs(det_on_T(random_B_killing(z0.real), T0)) for _ in range(1000)]
print("generic: min |det(B_C|T)| over 1000 random B with B Re(zeta)=0:", min(dets0), " median:", np.median(dets0))
