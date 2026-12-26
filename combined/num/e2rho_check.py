"""Numerical check of Lemma E2rho (PRODUCTS_SURFACE.md section 2a): E_m charts at the cones next to
a ray on which the real conormal r vanishes.

Setting (n = 4).  X = {Phi_1 = Phi_2 = 0}, Phi_i = F_i + LIN_i.y + CON_i, with leading forms
    F1 = (r.z)(m.z) + Q1(z),   F2 = (l.z)(m'.z) + Q2(z),
where Q1, Q2 are quadratic forms with xi0 in their kernel and r.xi0 = l.xi0 = 0.  So xi0 is a
smooth real point of C with L(xi0) = ((m.xi0) r ; (m'.xi0) l) and R(xi0) = R r (l generic).
W = C1 x C2 with C1 = {s2 = a1 + b1 s1}, C2 = {s4 = a2 + b2 s3}.  Trop W has the nine cones
cone(v0, v), v0 in {e1, e2, -e1-e2}, v in {e3, e4, -e3-e4}.  r = (0, 0, r3, r4) vanishes on the
three rays of C1, so every cone has a zero ray, no cone has (r.v1)(r.v2) < 0, and Theorem E2(b)
is blind (case (T2)).

Lemma E2rho.  Let j(x) in T := ker L(xi0) have Re j(x) = x (x in r^perp), and
q(x) := Im II_r(j(x), j(x)), where II_r is the Hessian at xi0 of an equation G of C with
grad G(xi0) = r.  At sigma = cone(v0, v) the contacts zeta = w0 v0 + w v + 2 pi i theta of the
branch through 2 pi i xi0 satisfy
    (r.v) Re w = -q(v0) (Re w0)^2 / (4 pi) + O(|Re w0|^3),
and Re w0 takes both signs.  So sigma has contacts with -Re zeta in relint sigma near xi0 iff
q(v0)(r.v) > 0 (when q(v0) != 0), and then Theorem E_m gives exponential points
y = V w + log h(e^w) + 2 pi i k, k = K theta, w ~ K omega0.

Example I:  r = (0, 0, 1, -sqrt 2) irrational, xi0 = (1, 2, sqrt 2, 1).
Example II: r = q = (0, 0, 1, -1) rational, xi0 = (1, 2, 1, 1), C2 = {s4 = 1 + s3}, so that
  chi = s^q = s3/(1 + s3) omits w* = 1 on W, and LIN_1.xi0 = 0 makes w* = e^{-c_M} = 1 the
  coincidence value: the omitted rank-one rational case of section 3, where Lemma Q forbids
  sign changes of q on 2-cones.  The ray -e3-e4 is the coincidence ray (chi -> 1 there).

Checks, for each example:
  1. q on r^perp / R xi0 is an indefinite form (two null lines).
  2. At the cones cone(v0, v) with r.v != 0: b/a^2 -> -q(v0)/(4 pi r.v) (exact contacts).
  3. At every good cone: an exact contact at a rational theta with Re omega0 < 0, and
     exponential points for K = 2^12 * 10^j, j = 1..5 (residual, |w/K - omega0| ~ 1/K,
     relative defect of e^y on W).
  4. Control: at the cones with q(v0)(r.v) < 0, no contact of the branch through 2 pi i xi0
     with |theta - xi0| <= 0.01 has Re omega in the negative orthant (continuation in theta).
"""
from fractions import Fraction
from mpmath import (mp, mpf, mpc, matrix, sqrt, pi, findroot, nstr, re, im, exp, log, fabs,
                    lu_solve)

mp.dps = 60
I2PI = 2j * pi

M1 = [mpc('0.5', '0.1'), mpc('0.2'), mpc('0.4', '-0.3'), mpc('-0.2', '0.6')]
M2 = [mpc('-0.3', '0.2'), mpc('0.6'), mpc('0.1', '0.4'), mpc('0.5', '-0.1')]
ALPHA = (mpc('0.7', '0.4'), mpc('-0.2', '0.5'), mpc('0.3', '-0.6'), mpc('0.25', '0.15'))
BETA = (mpc('0.4', '0.1'), mpc('-0.5', '0.3'), mpc('0.2', '0.2'), mpc('-0.1', '0.35'))
RAYS1 = {"e1": [1, 0, 0, 0], "e2": [0, 1, 0, 0], "-e1-e2": [-1, -1, 0, 0]}
RAYS2 = {"e3": [0, 0, 1, 0], "e4": [0, 0, 0, 1], "-e3-e4": [0, 0, -1, -1]}


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


class Example:
    def __init__(self, name, r, xi0, A1, B1, A2, B2, lin1):
        self.name, self.r, self.xi0 = name, r, xi0
        self.A1, self.B1, self.A2, self.B2 = A1, B1, A2, B2
        l_raw = [mpc(1), mpc('-0.4', '0.7'), mpc('0.2', '-0.5'), mpc(0)]
        self.l = list(l_raw)
        self.l[3] = -sum(l_raw[k] * xi0[k] for k in range(3)) / xi0[3]
        # a real basis of xi0^perp: x1 e1 + x2 e2 + x3 e3 + x4 e4 with x.xi0 = 0
        self.ua = [xi0[1], -xi0[0], mpf(0), mpf(0)]
        self.ub = [mpf(0), mpf(0), xi0[3], -xi0[2]]
        self.uc = [xi0[3], mpf(0), mpf(0), -xi0[0]]
        for u in (self.ua, self.ub, self.uc):
            assert fabs(dot(u, xi0)) < 1e-50
        assert fabs(dot(r, xi0)) < 1e-50 and fabs(dot(self.l, xi0)) < 1e-50
        self.LIN = [lin1, [mpc('-0.1', '0.4'), mpc('0.35', '0.05'), mpc('0.15', '-0.25'),
                           mpc('0.5', '0.2')]]
        self.CON = [mpc('0.25', '0.1'), mpc('-0.15', '0.3')]
        self.mxi = dot(M1, xi0)

    def Q1(self, z):
        a, b, c = dot(self.ua, z), dot(self.ub, z), dot(self.uc, z)
        return ALPHA[0] * a * a + ALPHA[1] * b * c + ALPHA[2] * c * c + ALPHA[3] * a * b

    def Q2(self, z):
        a, b, c = dot(self.ua, z), dot(self.ub, z), dot(self.uc, z)
        return BETA[0] * a * b + BETA[1] * b * b + BETA[2] * c * c + BETA[3] * a * c

    def F(self, z):
        return [dot(self.r, z) * dot(M1, z) + self.Q1(z), dot(self.l, z) * dot(M2, z) + self.Q2(z)]

    def Phi(self, y):
        f = self.F(y)
        return [f[i] + dot(self.LIN[i], y) + self.CON[i] for i in range(2)]

    def onW(self, s):
        d1 = fabs(s[1] - (self.A1 + self.B1 * s[0])) / (fabs(s[1]) + fabs(self.A1) + fabs(self.B1 * s[0]))
        d2 = fabs(s[3] - (self.A2 + self.B2 * s[2])) / (fabs(s[3]) + fabs(self.A2) + fabs(self.B2 * s[2]))
        return max(d1, d2)

    def logh(self, n0, n1, t1, t2):
        """log h with s = t^V h(t) near the corner over cone(n0, n1)."""
        A1, B1, A2, B2 = self.A1, self.B1, self.A2, self.B2

        def lg(z, z0):                     # a branch of log z continuous near z = z0 != 0
            return log(z0) + log(z / z0)
        h = {"e1": [mpc(0), lg(A1 + B1 * t1, A1)], "e2": [lg((t1 - A1) / B1, -A1 / B1), mpc(0)],
             "-e1-e2": [mpc(0), lg(B1 + A1 * t1, B1)]}[n0]
        g = {"e3": [mpc(0), lg(A2 + B2 * t2, A2)], "e4": [lg((t2 - A2) / B2, -A2 / B2), mpc(0)],
             "-e3-e4": [mpc(0), lg(B2 + A2 * t2, B2)]}[n1]
        return h + g

    def j_of(self, x):
        """j in T = {r.h = 0, l.h = 0} with Re j = x (x in r^perp), Im j orthogonal to xi0."""
        rl, il = [re(c) for c in self.l], [im(c) for c in self.l]
        rows = [il, rl, self.r, self.xi0]
        vals = [dot(rl, x), -dot(il, x), 0, 0]
        M = matrix(4, 4)
        rhs = matrix(4, 1)
        for i in range(4):
            for k in range(4):
                M[i, k] = rows[i][k]
            rhs[i] = vals[i]
        t = lu_solve(M, rhs)
        j = [x[k] + 1j * t[k] for k in range(4)]
        assert fabs(dot(self.r, j)) < 1e-40 and fabs(dot(self.l, j)) < 1e-40
        return j

    def qform(self, x):
        # G := F1/(m.xi0) has grad G(xi0) = r; on T, II_r(h, h) = 2 Q1(h)/(m.xi0) since r.h = 0
        return im(2 * self.Q1(self.j_of(x)) / self.mxi)

    def contact(self, V, theta, start=(0, 0)):
        def eqs(w0, w):
            return self.F([w0 * V[0][k] + w * V[1][k] + I2PI * theta[k] for k in range(4)])
        s = findroot(eqs, [mpc(start[0]), mpc(start[1])], tol=mpf(10) ** -50, maxsteps=60)
        return s[0], s[1]

    def transverse(self, V):
        g = [mpf('0.3'), mpf('-0.7'), mpf('0.45'), mpf('0.2')]
        basis = []
        for b in [V[0], V[1], self.xi0]:
            b = [mpf(x) for x in b]
            for c in basis:
                b = [b[k] - dot(b, c) * c[k] for k in range(4)]
            nb = sqrt(dot(b, b))
            basis.append([x / nb for x in b])
        for c in basis:
            g = [g[k] - dot(g, c) * c[k] for k in range(4)]
        ng = sqrt(dot(g, g))
        return [x / ng for x in g]


def run(ex):
    r, xi0 = ex.r, ex.xi0
    print("#" * 100)
    print(ex.name)
    print("=" * 100)
    print("1. The form q on r^perp / R xi0 (spanned by e1, e2, since xi0 is not in span(e1, e2))")
    qa, qb = ex.qform([1, 0, 0, 0]), ex.qform([0, 1, 0, 0])
    qab = (ex.qform([1, 1, 0, 0]) - qa - qb) / 2
    disc = qab ** 2 - qa * qb
    print("  q(x e1 + y e2) = %s x^2 + 2 (%s) x y + %s y^2,  discriminant %s (> 0: indefinite)"
          % (nstr(qa, 8), nstr(qab, 8), nstr(qb, 8), nstr(disc, 8)))
    assert disc > 0
    print("  q on the zero rays of C1:",
          ", ".join("q(%s) = %s" % (k, nstr(ex.qform(v), 8)) for k, v in RAYS1.items()))
    print("  q(xi0) =", nstr(ex.qform(xi0), 3), " (xi0 lies in the kernel)")
    print("  r.v on the rays of C2:", ", ".join("%s: %s" % (k, nstr(dot(r, v), 5)) for k, v in RAYS2.items()))
    print("=" * 100)
    print("2. The second-order law: b/a^2 against -q(v0)/(4 pi r.v), contacts at theta = xi0 + tau u")
    print("   (u transverse to v0, v, xi0; 'sym' is the mean over tau = +-1e-5, removing the O(tau) term)")
    print("  %-18s %8s %11s | %13s %13s %13s | %s" % ("cone", "r.v", "q(v0)", "tau=1e-3", "sym 1e-5",
                                                       "prediction", "good"))
    good, bad = [], []
    for n0, v0 in RAYS1.items():
        for n1, v in RAYS2.items():
            rv = dot(r, v)
            if fabs(rv) < 1e-40:
                print("  cone(%-6s,%-6s) %8s   (both rays in r^perp: not a cone of the lemma)" % (n0, n1, "0"))
                continue
            V = [v0, v]
            u = ex.transverse(V)
            pred = -ex.qform(v0) / (4 * pi * rv)
            ratios = []
            for tau in (mpf('1e-3'), mpf('1e-5'), mpf('-1e-5')):
                w0, w = ex.contact(V, [xi0[k] + tau * u[k] for k in range(4)])
                ratios.append(re(w) / re(w0) ** 2)
            sym = (ratios[1] + ratios[2]) / 2
            ok = ex.qform(v0) * rv > 0
            (good if ok else bad).append((n0, n1))
            print("  cone(%-6s,%-6s) %8s %11s | %13s %13s %13s | %s" % (
                n0, n1, nstr(rv, 4), nstr(ex.qform(v0), 6), nstr(ratios[0], 8), nstr(sym, 8),
                nstr(pred, 8), "yes" if ok else "no"))
            assert fabs(sym - pred) < 1e-5 * (1 + fabs(pred))
    print("  good cones (q(v0)(r.v) > 0):", good)
    print("=" * 100)
    print("3. Exponential points at the good cones")
    for (n0, n1) in good:
        v0, v = RAYS1[n0], RAYS2[n1]
        V = [v0, v]
        u = ex.transverse(V)
        pred = -ex.qform(v0) / (4 * pi * dot(r, v))
        w0p, _ = ex.contact(V, [xi0[k] + mpf('1e-4') * u[k] for k in range(4)])
        sgn = -1 if re(w0p) > 0 else 1
        best, cur = None, (0, 0)
        for j in range(1, 61):
            tau = sgn * mpf(j) / 400
            cur = ex.contact(V, [xi0[k] + tau * u[k] for k in range(4)], start=cur)
            a, b = re(cur[0]), re(cur[1])
            if a < 0 and b < 0 and fabs(b - pred * a * a) < mpf('0.3') * fabs(pred * a * a):
                best = (tau, cur)        # the largest tau still in the second-order regime
        tau, start = best
        DEN = 2 ** 12
        theta_frac = [Fraction(round(float(xi0[k] + tau * u[k]) * DEN), DEN) for k in range(4)]
        theta = [mpf(x.numerator) / x.denominator for x in theta_frac]
        w0, w = ex.contact(V, theta, start=start)
        print("  cone(%s, %s): tau = %s, theta = xi0 + tau u rounded to 2^-12" % (n0, n1, nstr(tau, 4)))
        print("    exact contact omega0 = (%s, %s);  Re omega0 < 0: %s;  second-order Re w = %s"
              % (nstr(w0, 10), nstr(w, 10), re(w0) < 0 and re(w) < 0, nstr(pred * re(w0) ** 2, 6)))
        assert re(w0) < 0 and re(w) < 0
        print("    %10s %24s %24s %10s %9s %9s %10s" % ("K", "w1/K", "w2/K", "|w/K-om0|", "res/K^2",
                                                        "W defect", "|chi|"))
        for K in [DEN * 10 ** j for j in range(1, 6)]:
            k = [int(Fraction(K) * t) for t in theta_frac]

            def y_of(x0, x1):
                hh = ex.logh(n0, n1, exp(x0), exp(x1))
                return [x0 * v0[i] + x1 * v[i] + hh[i] + I2PI * k[i] for i in range(4)]
            sol = findroot(lambda x0, x1: ex.Phi(y_of(x0, x1)), [K * w0, K * w],
                           tol=mpf(10) ** -45, maxsteps=100)
            x = [sol[0], sol[1]]
            y = y_of(*x)
            res = max(fabs(c) for c in ex.Phi(y)) / K ** 2
            dev = max(fabs(x[0] / K - w0), fabs(x[1] / K - w))
            s = [exp(c) for c in y]
            chi = exp(dot(r, y)) if ex.rational else None
            print("    %10d %24s %24s %10s %9s %9s %10s" % (
                K, nstr(x[0] / K, 12), nstr(x[1] / K, 12), nstr(dev, 3), nstr(res, 2),
                nstr(ex.onW(s), 2), nstr(fabs(chi), 3) if chi is not None else "-"))
            assert res < mpf(10) ** -35 and re(x[0]) < 0 and re(x[1]) < 0 and ex.onW(s) < 1e-40
    print("=" * 100)
    print("4. Control: the cones with q(v0)(r.v) < 0, along the contact branch through 2 pi i xi0")
    for (n0, n1) in bad:
        V = [RAYS1[n0], RAYS2[n1]]
        u = ex.transverse(V)
        near, far = 0, []
        for sgn in (1, -1):
            cur = (0, 0)
            for j in range(1, 401):
                tau = sgn * mpf(j) / 4000                     # |tau| <= 0.1
                cur = ex.contact(V, [xi0[k] + tau * u[k] for k in range(4)], start=cur)
                if re(cur[0]) < 0 and re(cur[1]) < 0:
                    if fabs(tau) <= mpf('0.01'):
                        near += 1
                    else:
                        far.append(tau)
        msg = "none" if not far else "for %s <= |tau| <= %s" % (
            nstr(min(fabs(t) for t in far), 3), nstr(max(fabs(t) for t in far), 3))
        print("  cone(%-6s,%-6s): orthant contacts with |tau| <= 0.01: %d of 200;"
              " with 0.01 < |tau| <= 0.1: %s" % (n0, n1, near, msg))
        assert near == 0


S2 = sqrt(2)
LIN1 = [mpc('0.3', '-0.2'), mpc('0.1', '0.5'), mpc('-0.4', '0.1'), mpc('0.2', '0.3')]
exI = Example("Example I: r = (0, 0, 1, -sqrt 2) irrational, xi0 = (1, 2, sqrt 2, 1)",
              [mpf(0), mpf(0), mpf(1), -S2], [mpf(1), mpf(2), S2, mpf(1)],
              mpc('0.8', '0.3'), mpc('-0.6', '0.5'), mpc('0.5', '-0.7'), mpc('1.1', '0.2'), LIN1)
exI.rational = False
run(exI)

xi0II = [mpf(1), mpf(2), mpf(1), mpf(1)]
lin1 = list(LIN1)
lin1[3] = -sum(lin1[k] * xi0II[k] for k in range(3)) / xi0II[3]      # LIN_1.xi0 = 0: w* = 1
exII = Example("Example II: r = q = (0, 0, 1, -1) rational, xi0 = (1, 2, 1, 1), C2 = {s4 = 1 + s3}"
               " (chi = s^q omits w* = 1)",
               [mpf(0), mpf(0), mpf(1), mpf(-1)], xi0II,
               mpc('0.8', '0.3'), mpc('-0.6', '0.5'), mpc(1), mpc(1), lin1)
exII.rational = True
cM = dot(exII.LIN[0], xi0II) / exII.mxi
print("#" * 100)
print("Example II data: c_M = LIN_1.xi0/(m.xi0) =", nstr(cM, 3), "so w* = e^{-c_M} = 1;")
print("  on W, chi = s3/s4 = s3/(1 + s3) never equals 1; the rays of C2 have q.v = 1, -1, 0, and")
print("  every cone of Trop W has a ray in q^perp, as Lemma Q requires.")
run(exII)
print("#" * 100)
print("In both examples every cone has a zero ray of r, so Theorem E2(b) is blind. The cones with")
print("q(v0)(r.v) > 0 carry E_m contacts near xi0 and exponential points; the others carry no")
print("contact near xi0 (contacts further out, where the cubic term takes over, are not claimed).")
print("In Example II (omitted rational coincidence) |chi| -> 0 or infinity at the E_m points: they")
print("run into a corner, not to the coincidence curve, and need no log-scale chart.")
