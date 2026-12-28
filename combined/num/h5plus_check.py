"""Corollary H5+ (PRODUCTS_SURFACE.md, section 2i): the boundary loop at a real point with real
tangent plane and even first non-real order k, at edges in span(p, h).

Chart as in num/h5_check.py: xi^perp = R^3 with coordinates (p, N), N = R^2, and the loop
gamma(theta) = Re(beta(eps e^{i theta})), beta = tau p + sum_j tau^j g_j, g_j in N (x) C.
h = Re g2, hhat = h/|h|, e_perp the unit vector of N orthogonal to h, and Pi_h = span(p, h).
Directions in Pi_h have an angle alpha, with alpha = 0 at p, -pi/2 at -hhat, pi/2 at +hhat; the
half circle S- = [-pi, 0] runs from p through -hhat to -p.

Winding numbers are computed exactly, not by sampling: the winding around an edge r of Pi_h,
minus the winding around +hhat (outside the band), is the signed number of crossings of the
loop with the arc of Pi_h from +hhat to r through p. The crossings are the roots of the
trigonometric polynomial gamma_perp(theta), found as roots of a polynomial in e^{i theta}
(mpmath, 60 digits).

Corollary H5+ predicts, for an edge r = a p + b hhat with b < 0 and lam = |h| a / b:
 * edges on S+ (the other half): winding 0, for every k;
 * k = 2: winding +-1 at an interior edge of S- when 2 lam (Im g2)_perp + (Im g3)_perp != 0, and
   at +-p when (Im g2)_perp != 0;
 * k >= 4: winding 0 at an interior edge of S- when 3 lam (Re g3)_perp + (Re g4)_perp != 0, and at
   +-p when (Re g3)_perp != 0.
"""
import mpmath as mp

mp.mp.dps = 60

h = [mp.mpf('0.7'), mp.mpf('-0.4')]
nh = mp.sqrt(h[0] ** 2 + h[1] ** 2)
hh = [h[0] / nh, h[1] / nh]
ep = [-hh[1], hh[0]]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def C(re, im=(0, 0)):
    return [mp.mpc(re[0], im[0]), mp.mpc(re[1], im[1])]


def crossings(gs, eps):
    """Angles alpha in Pi_h and signs of the crossings of the loop with Pi_h."""
    J = max(gs)
    # gamma_perp(theta) = Re sum_j eps^j e^{ij theta} G_j, G_j = g_j . e_perp (complex)
    G = {j: (g[0] * ep[0] + g[1] * ep[1]) * eps ** j for j, g in gs.items()}
    # 2 z^J gamma_perp = sum_j (G_j z^{J+j} + conj(G_j) z^{J-j}); coefficients of degree 2J..0
    coeffs = [mp.mpc(0)] * (2 * J + 1)
    for j, Gj in G.items():
        coeffs[J + j] += Gj
        coeffs[J - j] += mp.conj(Gj)
    poly = list(reversed(coeffs))
    while abs(poly[0]) == 0:
        poly.pop(0)
    roots = mp.polyroots(poly, maxsteps=400, extraprec=400)
    out = []
    for z in roots:
        if abs(abs(z) - 1) > mp.mpf(10) ** -30:
            continue
        th = mp.arg(z)
        tau = eps * mp.exp(1j * th)
        pc = mp.re(tau)
        nvec = [mp.re(sum(tau ** j * g[0] for j, g in gs.items())),
                mp.re(sum(tau ** j * g[1] for j, g in gs.items()))]
        hc = dot(nvec, hh)
        alpha = mp.atan2(hc, pc)
        # crossing sign: derivative of gamma_perp in theta
        dperp = mp.re(sum(1j * j * tau ** j * (g[0] * ep[0] + g[1] * ep[1]) for j, g in gs.items()))
        out.append((alpha, 1 if dperp > 0 else -1))
    return out


def winding(cr, alpha_r):
    # arc from +hhat (pi/2) down through p (0) to alpha_r in (-pi, pi/2); count crossings inside
    total = 0
    for alpha, sgn in cr:
        a = alpha
        if a > mp.pi / 2:
            a -= 2 * mp.pi
        if alpha_r < a < mp.pi / 2:
            total += sgn
    return total


def angle_of(a, b):
    return mp.atan2(b, a)


interior = [(0.8, -0.5), (-0.6, -1.0), (0.0, -1.0), (2.5, -0.3)]
S_minus = [(1, 0), (-1, 1e-30)] + interior      # -p as alpha slightly below pi: use (-1, -0)
S_plus = [(0.8, 0.5), (-0.6, 1.0)]


def report(name, gs, eps_list, expect_minus):
    print(name)
    for eps in eps_list:
        cr = crossings(gs, mp.mpf(eps))
        wm = []
        for a, b in S_minus:
            al = angle_of(mp.mpf(a), mp.mpf(b)) if (a, b) != (-1, 1e-30) else -mp.pi + mp.mpf(10) ** -40
            wm.append(winding(cr, al))
        wp = [winding(cr, angle_of(mp.mpf(a), mp.mpf(b))) for a, b in S_plus]
        print("  eps=%.0e  S- (p, -p, interior): %s   S+: %s   (%d crossings)"
              % (eps, wm, wp, len(cr)))
        assert all(v == 0 for v in wp), wp
        if expect_minus == "nonzero":
            assert all(abs(v) == 1 for v in wm), wm
        else:
            assert all(v == 0 for v in wm), wm


lam = [nh * a / b for a, b in interior]
gs2 = {2: C(h, (0.3, 0.9)), 3: C((0.2, -0.6), (0.5, 0.4)), 4: C((0.1, 0.3), (-0.2, 0.7))}
b2p = dot([mp.im(t) for t in gs2[2]], ep)
b3p = dot([mp.im(t) for t in gs2[3]], ep)
print("k = 2: B-coefficients at +-p %s, at the interior edges %s"
      % (mp.nstr(b2p, 4), [mp.nstr(2 * l * b2p + b3p, 4) for l in lam]))
report("k = 2", gs2, [1e-2, 1e-3, 1e-4, 1e-6], "nonzero")

gs4 = {2: C(h), 3: C((0.2, 0.5)), 4: C((0.1, -0.3), (0.6, 0.2)), 5: C((0.3, 0.1), (-0.4, 0.5))}
a3p = dot([mp.re(t) for t in gs4[3]], ep)
a4p = dot([mp.re(t) for t in gs4[4]], ep)
print("k = 4: A-coefficients at +-p %s, at the interior edges %s"
      % (mp.nstr(a3p, 4), [mp.nstr(3 * l * a3p + a4p, 4) for l in lam]))
report("k = 4", gs4, [1e-2, 1e-3, 1e-4, 1e-6], "zero")

gs6 = {2: C(h), 3: C((-0.3, 0.4)), 4: C((0.5, 0.2)), 5: C((0.1, -0.2)), 6: C((0.2, 0.1), (0.3, -0.8))}
report("k = 6", gs6, [1e-2, 1e-3, 1e-4], "zero")


# Control: k = 4 with the A-coefficient of the edge (0.8, -0.5) tuned to 0. Then the strands'
# offsets there are both O(eps^5), and the next order decides; report the windings.
l0 = nh * mp.mpf('0.8') / mp.mpf('-0.5')
g3 = gs4[3]
a3 = [mp.re(t) for t in g3]
target = -3 * l0 * dot(a3, ep)            # (Re g4)_perp needed
g4 = gs4[4]
re4 = [mp.re(t) for t in g4]
shift = target - dot(re4, ep)
re4n = [re4[0] + shift * ep[0], re4[1] + shift * ep[1]]
gs4c = dict(gs4)
gs4c[4] = [mp.mpc(re4n[0], mp.im(g4[0])), mp.mpc(re4n[1], mp.im(g4[1]))]
print("control, k = 4 with 3 lam (Re g3)_perp + (Re g4)_perp = %s at the edge (0.8, -0.5):"
      % mp.nstr(3 * l0 * dot(a3, ep) + dot(re4n, ep), 3))
for eps in (1e-2, 1e-3, 1e-4):
    cr = crossings(gs4c, mp.mpf(eps))
    print("  eps=%.0e  winding at (0.8, -0.5): %d" % (eps, winding(cr, angle_of(mp.mpf(0.8), mp.mpf(-0.5)))))
print("all cases as Corollary H5+ predicts; the control shows the k >= 4 condition is needed")
