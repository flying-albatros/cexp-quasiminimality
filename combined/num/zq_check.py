"""Numerical check for Proposition Z_q (SURFACE_FIBRES.md section 2b).

A non-product V with surface fibres (n = 4, e = 2) whose cone at infinity has a
component C' = {y4 = 0, y1^2 + y2^2 + y3^2 = 0} inside the rational hyperplane
e4-perp, so every end chart on C' is an aligned resonance (Lemma ZR_V(4)).

  X:      Phi1 = y1*y4 + y2 - x1,  Phi2 = y1^2 + y2^2 + y3^2 + y3 - x2   (free)
  fibre:  s3 = y1 + 1 + s1 + s2,   s2*s4 = s1*(y2 + 2 + s1 - s2)

End coordinates s = u^V tau^E with V = [(1,0,0,1), (0,1,0,-1)], E = [e3, e4]:
u = (s1, s2), tau = (s3, s2*s4/s1), and the fibre near u = 0 is the graph
tau = (y1 + 1 + u1 + u2, y2 + 2 + u1 - u2). The end value gamma(y) = (y1 + 1, y2 + 2)
depends on y (a non-product), with K-adic weight v = (1, 1).

Contacts: zeta = V omega + 2 pi i E kappa with
  omega0(kappa) = (-a - i pi k2, -a + i pi k2),  a = pi sqrt(k2^2 + 2 k1^2),
so Re omega0 is always proportional to (-1, -1): the direction is fixed by q V = (1, -1).

Checked:
 (1) exponential points over lattice points kappa on several rays, by Newton from the
     truncated (u = 0) approximants; residuals and exponential smallness of u;
 (2) the fixed direction: Re(w1 - w2) = O(log K), and |u1/u2| * |tau2| -> |e^{q*}| with
     q* = -omega2/omega1 (no log K drift in q.y = y4, and the K-power predicted by
     -(qE.v)/m0 = -1);
 (3) the edge identity at lattice points: e^{w1 - w2} = e^{h(y)}, h(y) = y4 - log(y2 + 2),
     up to the exponentially small u-terms;
 (4) the edge combination f = s2*s4 - e^c * s2, whose leading part on the edge in direction
     q V is Pi(y) = e^{y4} - e^c: on a ray with c := q*(ray), |f/u2| decays only like
     log K / K, never exponentially (tameness along rays), so f does not vanish there;
 (5) control, X not free (Phi1 replaced by y4 - c0): the same contacts and chart, and the
     same f with c = c0 vanishes at every exponential point to working precision.
"""
from mpmath import mp, mpf, mpc, exp, log, sqrt, pi, fabs, findroot, matrix

mp.dps = 60
X1 = mpc('0.3', '0.1')
X2 = mpc('-0.7', '0.2')
C0 = mpc('0.25', '-0.4')     # the constant of the non-free control


def omega0(k1, k2):
    a = pi * sqrt(mpf(k2) ** 2 + 2 * mpf(k1) ** 2)
    return (mpc(-a, -pi * k2), mpc(-a, pi * k2))


def point(w1, w2, k1, k2, full):
    u1, u2 = (exp(w1), exp(w2)) if full else (mpc(0), mpc(0))
    t1 = w1 + 1 + u1 + u2
    t2 = w2 + 2 + u1 - u2
    y3 = log(t1) + 2j * pi * k1
    y4 = w1 - w2 + log(t2) + 2j * pi * k2
    return (w1, w2, y3, y4), (u1, u2, t1, t2)


def eqs(k1, k2, full, free):
    def F(w1, w2):
        (y1, y2, y3, y4), _ = point(w1, w2, k1, k2, full)
        e1 = (y1 * y4 + y2 - X1) if free else (y4 - C0)
        e2 = y1 ** 2 + y2 ** 2 + y3 ** 2 + y3 - X2
        return [e1, e2]
    return F


def solve(k1, k2, free):
    o1, o2 = omega0(k1, k2)
    wa = findroot(eqs(k1, k2, False, free), (o1, o2), tol=mpf(10) ** (-50), maxsteps=200)
    wf = findroot(eqs(k1, k2, True, free), (wa[0], wa[1]), tol=mpf(10) ** (-55),
                  maxsteps=200)
    return (wa[0], wa[1]), (wf[0], wf[1])


def run(free, rays, Ks, label):
    print(f"=== {label} ===")
    worst = mpf(0)
    for (r1, r2) in rays:
        print(f"ray kappa ~ K*({r1}, {r2})")
        print("    K   resid    -log|u|/K   ReDw/logK   ||u1/u2||t2|-|e^q*||"
              "  |y4-q*|*K/logK   |e^{w1-w2}/e^h - 1|   |f/u2|")
        for K in Ks:
            k1, k2 = int(round(K * r1)), int(round(K * r2))
            (wa1, wa2), (w1, w2) = solve(k1, k2, free)
            (y1, y2, y3, y4), (u1, u2, t1, t2) = point(w1, w2, k1, k2, True)
            res = max(abs(v) for v in eqs(k1, k2, True, free)(w1, w2))
            worst = max(worst, res)
            # exponential point: s = e^y must lie on the fibre over y
            s = [exp(y1), exp(y2), exp(y3), exp(y4)]
            fib = max(abs(s[2] - (y1 + 1 + s[0] + s[1])),
                      abs(s[1] * s[3] - s[0] * (y2 + 2 + s[0] - s[1])) / abs(s[0]))
            worst = max(worst, fib / max(abs(s[2]), 1))
            o1, o2 = omega0(k1, k2)
            qstar = -o2 / o1 if free else C0
            Kn = sqrt(mpf(k1) ** 2 + mpf(k2) ** 2)
            dec = -max(log(abs(u1)), log(abs(u2))) / Kn
            ratio = (w1.real - w2.real) / log(Kn)
            mag = abs(abs(exp(w1 - w2)) * abs(t2) - abs(exp(qstar)))
            drift = abs(y4 - qstar) * Kn / log(Kn)
            h = y4 - log(y2 + 2)
            edge = abs(exp(w1 - w2) / exp(h) - 1)
            c = qstar
            f = s[1] * s[3] - exp(c) * s[1]
            fu = abs(f / s[1])
            print(f"  {K:>5} {float(res):9.1e} {float(dec):10.4f} {float(ratio):11.4f}"
                  f" {float(mag):14.3e} {float(drift):16.4f} {float(edge):20.3e}"
                  f" {float(fu):10.3e}")
    print(f"worst residual (X-equations and fibre equations) = {float(worst):.1e}")
    return worst


rays = [(1, mpf('0.5')), (1, mpf('-0.3')), (mpf('0.4'), 1)]
Ks = [10, 100, 1000, 10000]
w_free = run(True, rays, Ks, "free X: f = s2 s4 - e^{q*} s2 with q* = q*(ray)")
w_ctrl = run(False, rays, Ks, "control, X in {y4 = c0}: f = s2 s4 - e^{c0} s2")
assert w_free < mpf(10) ** (-45) and w_ctrl < mpf(10) ** (-45)
print("all residuals below 1e-45")
