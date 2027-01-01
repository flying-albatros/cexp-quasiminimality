"""Check for combined/WEIGHTED_WALLS.md (Theorem WW), 60 digits and more.

n = 5, k = 2, r = 3, W = {(t, 1 + t, v, 1 + v, v - 2 + t)}, so W' = {(t, 1 + t)}, puncture P: t = 0,
u_P = (1, 0). Wall Re z = 0, Re y' in the ray -u_P, at the scales y' ~ K, z ~ K^2 (e = 2):
  X: y1 = i*y2 + z3/y2,   q.z = c*y2^2/(2 pi i) + a*i*y2 + b*y2^(-1) + d,   q = (q1, q2, 0).
For k2 = K we have y2 = 2 pi i K up to an exponentially small term and Re y1 ~ -2 pi K.
Cases: q irrational (Kronecker); a real, a != 0 (Re q.z of size K: v runs into an end);
q = (1, 0, 0) with e^d = -2 attained; q = (0, 1, 0) with e^d = 1 omitted by 1 + v.
"""
from mpmath import mp, mpf, mpc, pi, log, exp, sqrt, findroot, nint, floor

I = mpc(0, 1)


def run(name, q, c, a, b, d, Ks):
    print(name)
    for K in Ks:
        mp.dps = 60 + int(8 * K)           # t = e^{y1} is about e^{-2 pi K}
        q1, q2 = (f() for f in q)
        cc, dd = c(), d()
        k3 = K * K // 3
        y2 = 2 * pi * I * K
        rhs = cc * y2 ** 2 / (2 * pi * I) + a * I * y2 + b / y2 + dd
        # lattice: q1*j1 + q2*j2 close to Im rhs/(2 pi) minus the phase at the base point v0
        v0 = mpc('0.7', '0.4')
        want = (rhs.imag - (q1 * log(v0) + q2 * log(1 + v0)).imag) / (2 * pi)
        best = None
        for j2 in (range(-200, 201) if q1 and q2 else [0]):
            lead = q1 if q1 else q2
            j1 = nint((want - (q2 * j2 if q1 and q2 else 0)) / lead)
            err = abs(lead * j1 + (q2 * j2 if q1 and q2 else 0) - want)
            if best is None or err < best[0]:
                best = (err, int(j1), j2)
        j1, j2 = (best[1], best[2]) if q1 else (0, best[1])
        c0 = rhs - 2 * pi * I * (q1 * j1 + q2 * j2)     # q.log(v, 1+v) = c0
        # start: solve on the boundary curve t = 0 in the coordinate w = log v
        if a:
            w0 = c0 / (q1 + q2) if c0.real > 0 else c0 / q1
        elif q1 and q2:
            w0 = findroot(lambda w: q1 * w + q2 * log(1 + exp(w)) - c0, log(v0), tol=1e-20)
        elif q1:
            w0 = c0 / q1
        else:
            w0 = log(exp(c0) - 1)

        def eqs(t_, w):
            """unknowns: t_ = y1 and w = log v"""
            t, v = exp(t_), exp(w)
            yy2 = 2 * pi * I * K + log(1 + t)
            z3 = 2 * pi * I * k3 + log(v - 2 + t)
            e1 = t_ - I * yy2 - z3 / yy2
            e2 = (q1 * (w + 2 * pi * I * j1) + q2 * (log(1 + v) + 2 * pi * I * j2)
                  - (cc * yy2 ** 2 / (2 * pi * I) + a * I * yy2 + b / yy2 + dd))
            return e1, e2
        y10 = I * y2 + (2 * pi * I * k3 + log(exp(w0) - 2)) / y2
        sol = findroot(eqs, (y10, w0), tol=mpf(10) ** (-mp.dps + 25), maxsteps=60)
        res = max(abs(x) for x in eqs(*sol))
        print(f"  K = {K:4d}: log|t| = {mp.nstr(sol[0].real, 8):>11s}, log v = "
              f"{mp.nstr(sol[1], 8):>28s}, residual < 1e{int(mp.ceil(log(res + mpf(10)**(-mp.dps), 10)))}")


Ks = (3, 10, 30, 100)
one, zero = (lambda: mpf(1)), (lambda: mpf(0))
run("irrational conormal q = (1, sqrt 2), c = sqrt 3", (one, lambda: sqrt(mpf(2))),
    lambda: sqrt(mpf(3)), 0, 0, zero, Ks)
run("the same with a = 0.3: Re q.z ~ -0.6 pi K", (one, lambda: sqrt(mpf(2))),
    lambda: sqrt(mpf(3)), mpf(3) / 10, 0, zero, Ks)
run("the same with a = -0.3: Re q.z ~ 0.6 pi K", (one, lambda: sqrt(mpf(2))),
    lambda: sqrt(mpf(3)), -mpf(3) / 10, 0, zero, Ks)
run("q = (1,0), c = 1, value e^d = -2 attained", (one, zero), one, 0, 1, lambda: log(mpc(-2)), Ks)
run("q = (0,1), c = 1, value 1 omitted, decaying term 1/y2", (zero, one), one, 0, 1, zero, Ks)
