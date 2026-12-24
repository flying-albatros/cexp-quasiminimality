"""Check the two identities behind the linking proof, for balanced 2-fans in R^4:
 (a) Sigma_P = sum_sigma W_sigma |det(sigma,P)| [sigma]_P  (sigma oriented so that [sigma]^[P] = [R^4]) is a cycle;
 (b) lk_{S^3}(S(P), link of Sigma_P) = deg_P(Sigma) = sum over (P+v) ∩ Sigma of W_sigma |det(sigma,P)|  (> 0),
     with lk computed independently as the signed count of crossings of the arcs of the link with an open
     hemisphere bounded by S(P)."""
import numpy as np, itertools
rng = np.random.default_rng(7)
r1 = [np.array([-1., 0]), np.array([0., -1]), np.array([1., 1])]
prod_rays = [np.r_[r, 0, 0] for r in r1] + [np.r_[0, 0, r] for r in r1]
prod_cones = [(i, j) for i in range(3) for j in range(3, 6)]
E = list(np.eye(4)) + [-np.ones(4)]
berg_cones = list(itertools.combinations(range(5), 2))
def cov(a, b):                      # covolume of the lattice Z a + Z b (a,b primitive generators of a unimodular cone)
    return np.sqrt(np.linalg.det(np.array([a, b]) @ np.array([a, b]).T))
def detP(a, b, P):                  # |det| of [orthonormal basis of span(a,b), orthonormal basis of P]
    Q = np.linalg.qr(np.stack([a, b], 1))[0]
    return abs(np.linalg.det(np.c_[Q, P]))
for trial in range(6):
    while True:
        M = rng.integers(-3, 4, size=(4, 4))
        if abs(np.linalg.det(M)) > 0.5: break
    rays, cones = ([M @ r for r in prod_rays], prod_cones) if trial % 2 == 0 else ([M @ r for r in E], berg_cones)
    # tropical weights m_sigma: product fan / Bergman fan have m = 1 before the map; after an integer map M the
    # pushforward weight is the lattice index [Lambda_sigma(target) : M Lambda_sigma]; metric weight W = m * covol
    W = []
    for (i, j) in cones:
        a, b = rays[i], rays[j]
        # saturated lattice of span(a,b) in Z^4: covolume = gcd of 2x2 minors of [a b]
        minors = [round(a[p] * b[q] - a[q] * b[p]) for p, q in itertools.combinations(range(4), 2)]
        g = np.gcd.reduce(np.abs(minors)); m = g     # index of Z a + Z b in its saturation
        W.append(m * cov(a, b) / g)                    # = m * covol(saturation) = covol(Z a + Z b)
    P = np.linalg.qr(rng.normal(size=(4, 2)))[0]
    vol4 = lambda A: np.linalg.det(A)
    # (a) cycle check at each ray
    worst = 0
    for t in range(len(rays)):
        s = 0.0
        for c, (i, j) in enumerate(cones):
            if t not in (i, j): continue
            a, b = (rays[i], rays[j]) if t == i else (rays[j], rays[i])     # a = the ray tau, b = other ray
            orient = np.sign(vol4(np.c_[a, b, P]))       # sign of [a,b]^[P]: +1 means (a,b) is the P-orientation
            # boundary of oriented cone (a,b) at ray a: with [sigma] = a^b, d(a^b) at a is -[a] (convention), sign:
            s += W[c] * detP(a, b, P) * orient * (-1.0)
        worst = max(worst, abs(s))
    # (b) deg_P via a generic translate, and lk via hemisphere crossings
    v = rng.normal(size=4) * 1e-3
    deg = 0.0
    for c, (i, j) in enumerate(cones):
        a, b = rays[i], rays[j]
        # (P + v) ∩ cone(a,b): solve s a + t b - P x = v, need s,t > 0
        sol = np.linalg.solve(np.c_[a, b, -P], v)
        if sol[0] > 0 and sol[1] > 0: deg += W[c] * detP(a, b, P)
    u = np.linalg.qr(np.c_[P, rng.normal(size=4)])[0][:, 2]            # unit u ⟂ P
    nu = np.linalg.qr(np.c_[P, u, rng.normal(size=4)])[0][:, 3]        # normal of H = P ⊕ R u
    lk = 0.0
    for c, (i, j) in enumerate(cones):
        a, b = rays[i] / np.linalg.norm(rays[i]), rays[j] / np.linalg.norm(rays[j])
        orient = np.sign(vol4(np.c_[a, b, P]))
        # arc from a to b (oriented by the P-orientation of the cone): x(t) = (1-t) a + t b, t in (0,1)
        fa, fb = nu @ a, nu @ b
        if np.sign(fa) != np.sign(fb):
            t = fa / (fa - fb); x = (1 - t) * a + t * b
            if u @ x > 0:                      # crossing inside the open hemisphere D = {x in H, <u,x> > 0}
                # orientation of D: (outward u-direction?) use cone level: D ~ half-space of H; sign = orientation
                # of [arc direction] ^ [D] where D oriented as (u) ^ (P)  (boundary orientation of S(P))
                d = (b - a) * orient
                lk += W[c] * detP(rays[i], rays[j], P) * np.sign(vol4(np.c_[d, u, P]))
    print(f"fan {trial} ({'product' if trial % 2 == 0 else 'Bergman'}): max |boundary| at rays = {worst:.2e};  "
          f"deg_P = {deg:.4f};  linking number via hemisphere = {lk:.4f}")
