"""Checks for combined/STRUCTURE_QUOTIENT.md, Theorem RC(b) (section 2).

X = {y1 l(y) = 1, Q(y) + mu.y + c2 = 0} in C^5, C' = {y1 = 0, Q = 0} real, in the one rational
hyperplane y1 = 0, coincidence value w* = 1 of chi = s1.
Part 1 (location L1): W = {(1+a, f2, f3, f4, b)}, f_i = al_i + be_i a b. The fibre chi = 1 in W is a
  coset of T_e5, Lin(C') = <e5>, and the linear term of Q is so chosen that no point of X over C'
  has real part near log|s| of that coset. The points sit over the exceptional curve ab = z.
Part 2 (location L2): W = {(1+ab, a, b, 1+a, 1+b)}: chi omits 1; the points run into a = b = 0.
"""
from mpmath import mp, mpf, mpc, log, pi, matrix, lu_solve, exp, sqrt

mp.dps = 120
I = mpc(0, 1)


def newton(G, x, steps=60):
    """Newton's method for two equations in two unknowns, in relative steps."""
    x = [mpc(t) for t in x]
    for _ in range(steps):
        F = G(x)
        h = mpf(10) ** (-50)
        J = matrix(2, 2)
        for j in range(2):
            y = list(x)
            y[j] = x[j] + h
            Fp = G(y)
            for i in range(2):
                J[i, j] = (Fp[i] - F[i]) / h
        d = lu_solve(J, matrix([-F[0], -F[1]]))
        x = [x[0] + d[0], x[1] + d[1]]
        if abs(d[0]) + abs(d[1]) < mpf(10) ** (-45):
            return x, max(abs(t) for t in G(x))
        if abs(x[0]) > 1e6 or abs(x[1]) > 1e6:
            break
    return None, None


ell = [mpf(0), mpf(1), sqrt(mpf(2)), mpf(-1), sqrt(mpf(3)) / 2]
dot = lambda u, v: sum(p * q for p, q in zip(u, v))
c2 = mpf(3) / 10

print("Part 1: location L1, fibre a coset of T_v with v in Lin(C')")
al = [mpf(1), mpf(1), mpf(1)]
be = [mpf(1), mpc(2, 0.5), mpc(-1, 1)]
xi = [mpf(0), sqrt(mpf(5)), mpf(1), mpf(2), sqrt(mpf(7))]     # xi2^2 = xi3^2 + xi4^2
Q = lambda y: y[1] ** 2 - y[2] ** 2 - y[3] ** 2 + 10 * y[1] + c2
print("  real part of the second row on the fibre itself: xi2 (0 + 5) = %.2f, never 0"
      % float(5 * xi[1]))
for e in (2, 4, 8, 16, 24):
    K = mpf(10) ** e * mpf("1.2345678901234567890123")
    kap = [0] + [int(mp.nint(K * t)) for t in xi[1:]]
    lead = lambda k: Q([mpf(0)] + [2 * pi * I * t for t in k[1:]]) / (4 * pi * I * K)
    # leading order: xi2 log(1+z) + lead(k) = xi3 log(1+be3 z) + xi4 log(1+be4 z), z near -1
    rhs = xi[2] * log(al[1] - be[1]) + xi[3] * log(al[2] - be[2])
    w = (rhs - lead(kap)) / xi[1]
    m = int(mp.nint(w.imag / (2 * pi)))    # move the integer part of the argument into k2
    k = [0, kap[1] + m] + kap[2:]
    w = (rhs - lead(k)) / xi[1]
    z0 = -1 + exp(w)

    def y_of(x):                           # unknowns w = log(1+z), z = ab, and tau = log b
        z, tau = exp(x[0]) - 1, x[1]
        a = z * exp(-tau)
        return [log(1 + a), x[0] + 2 * pi * I * k[1]] + [
            log(al[i] + be[i] * z) + 2 * pi * I * k[i + 1] for i in (1, 2)] + [
            tau + 2 * pi * I * k[4]]

    def G(x):
        y = y_of(x)
        return [y[0] * dot(ell, y) - 1, Q(y) / K]
    b0 = z0 * dot(ell, [0] + [2 * pi * I * t for t in k[1:]])
    x, res = newton(G, [w, log(b0)])
    if x is None:
        print("  K = 1e%d: no convergence" % e)
        continue
    y, z = y_of(x), exp(x[0]) - 1
    a, b = z * exp(-x[1]), exp(x[1])
    s = [1 + a] + [al[i] + be[i] * a * b for i in range(3)] + [b]
    err = max(abs(exp(y[i]) / s[i] - 1) for i in range(5))
    print("  K = 1e%-2d  z = ab = %s, log|b|/log K = %.3f, residuals %.0e, %.0e" % (
        e, mp.nstr(z, 6), float(x[1].real / log(K)), float(res), float(err)))

print("Part 2: location L2, an omitted value and a corner with lambda(v_a) lambda(v_b) < 0")
# Q = y2^2 - y3^2 - y4^2 + sqrt2 y5^2
xi3, xi4, xi5 = mpf(1), mpf(2), sqrt(mpf(7)) / 5
xi = [mpf(0), sqrt(xi3 ** 2 + xi4 ** 2 - sqrt(mpf(2)) * xi5 ** 2), xi3, xi4, xi5]
Q = lambda y: y[1] ** 2 - y[2] ** 2 - y[3] ** 2 + sqrt(mpf(2)) * y[4] ** 2 + 3 * y[2] + c2
th = xi[1] / xi[2]
print("  theta = -lambda_a/lambda_b = %.4f; predicted slope of log|a| in log K: -1/(1+theta) = %.4f"
      % (float(th), float(-1 / (1 + th))))
prev = None
for e in (4, 8, 16, 24, 32):
    K = mpf(10) ** e * mpf("1.2345678901234567890123")
    k = [0] + [int(mp.nint(K * t)) for t in xi[1:]]

    def y_of(x):                           # unknowns log a, log b
        a, b = exp(x[0]), exp(x[1])
        return [log(1 + a * b), x[0] + 2 * pi * I * k[1], x[1] + 2 * pi * I * k[2],
                log(1 + a) + 2 * pi * I * k[3], log(1 + b) + 2 * pi * I * k[4]]

    def G(x):
        y = y_of(x)
        return [y[0] * dot(ell, y) - 1, Q(y) / K]
    base = [0] + [2 * pi * I * t for t in k[1:]]
    # leading equations: a b = 1/l, second row linear in (log a, log b)
    q0 = Q(base) / K
    A = matrix([[1, 1], [2 * base[1] / K, -2 * base[2] / K]])
    x0 = lu_solve(A, matrix([-log(dot(ell, base)), -q0]))
    x, res = newton(G, [x0[0], x0[1]])
    if x is None:
        print("  K = 1e%d: no convergence" % e)
        continue
    slope = "" if prev is None else ", slope %.4f" % float((x[0].real - prev[1]) / log(K / prev[0]))
    prev = (K, x[0].real)
    print("  K = 1e%-2d  log|a| = %.3f, log|b| = %.3f, residual %.0e%s" % (
        e, float(x[0].real), float(x[1].real), float(res), slope))
