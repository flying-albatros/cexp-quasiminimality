"""
Example M05 of GLOBAL_N5.md (Lemma FP_n): W = M_{0,5} in (C^x)^5,
W = {(a, 1-a, b, 1-b, b-a)}.  Checks, at 40 digits:
 (1) each R_i (kernel of a forgetful monomial map) is a fibration subspace:
     the monomial map M_i (rows spanning R_i^perp) has rank 1 on T_pW;
 (2) minimality: along one fibre of W -> B_{R_i}, the dlog tangents span R_i (rank 3);
 (3) pairwise: R_i + R_j = R^5 and dim(R_i cap R_j) = 1; the lines l_{R_i}(p) are distinct;
 (4) W is free and not invariant under a one-dimensional subtorus:
     the intersection over random p of dlog T_pW contains no non-zero vector, and
     the dlog T_pW span C^5.
"""
import mpmath as mp
import random
mp.mp.dps = 40
random.seed(1)

def point(a, b):
    return [a, 1 - a, b, 1 - b, b - a]

def dlogT(a, b):
    # columns: d/da, d/db of log s
    s = point(a, b)
    da = [1, -1, 0, 0, -1]
    db = [0, 0, 1, -1, 1]
    return mp.matrix([[da[j] / s[j], db[j] / s[j]] for j in range(5)])

# monomial maps M_i: rows m with s^m the coordinates of the image in (C^x)^2
M = {
    'R1 (forget b)': [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0]],
    'R2 (forget a)': [[0, 0, 1, 0, 0], [0, 0, 0, 1, 0]],
    'R3 (forget oo)': [[1, -1, -1, 1, 0], [0, -1, -1, 0, 1]],
    'R4 (forget 0)': [[0, 1, 0, -1, 0], [0, 0, 0, -1, 1]],
    'R5 (forget 1)': [[1, 0, -1, 0, 0], [0, 0, -1, 0, 1]],
}

def rank(A, tol=mp.mpf(10) ** -25):
    U, S, V = mp.svd_c(A)
    return sum(1 for x in S if abs(x) > tol * max(1, max(abs(y) for y in S)))

def kernel_basis(rows):
    import sympy
    Mm = sympy.Matrix(rows)
    return [list(v) for v in Mm.nullspace()]

def rc():
    return mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2))

print("(1) rank of M_i . dlog T_pW at 5 random points (1 = fibration subspace)")
for name, rows in M.items():
    rk = [rank(mp.matrix(rows) * dlogT(rc(), rc())) for _ in range(5)]
    print("  ", name, rk)
    # identity of the image: lambda + mu = 1 (check numerically)
    a, b = rc(), rc()
    s = point(a, b)
    lam = mp.fprod([s[j] ** rows[0][j] for j in range(5)])
    mu = mp.fprod([s[j] ** rows[1][j] for j in range(5)])
    print("      image relation residual |lambda + mu - 1| or variant:",
          mp.nstr(min(abs(lam + mu - 1), abs(lam - mu - 1), abs(mu - lam - 1)), 3))

print("(2) span of dlog tangents along one fibre (rank 3 = minimal)")
for name, rows in M.items():
    a0, b0 = rc(), rc()
    s0 = point(a0, b0)
    target = [mp.fprod([s0[j] ** r[j] for j in range(5)]) for r in rows]
    # tangent of the fibre = kernel of rows . dlogT; follow the fibre in small steps
    a, b = a0, b0
    tans = []
    for step in range(8):
        J = mp.matrix(rows) * dlogT(a, b)   # 2x2, rank 1
        # kernel vector of J (rank 1): (J[0,1], -J[0,0]) or from row 2
        if abs(J[0, 0]) + abs(J[0, 1]) > abs(J[1, 0]) + abs(J[1, 1]):
            k = [J[0, 1], -J[0, 0]]
        else:
            k = [J[1, 1], -J[1, 0]]
        nk = mp.sqrt(abs(k[0]) ** 2 + abs(k[1]) ** 2)
        k = [k[0] / nk, k[1] / nk]
        D = dlogT(a, b)
        tans.append([D[j, 0] * k[0] + D[j, 1] * k[1] for j in range(5)])
        # RK4-free crude step (enough to visit distinct points of the fibre)
        h = mp.mpf('0.15')
        a, b = a + h * k[0], b + h * k[1]
        # project back to the fibre by Newton on the image coordinates
        for it in range(30):
            s = point(a, b)
            val = [mp.fprod([s[j] ** r[j] for j in range(5)]) for r in rows]
            res = [val[0] - target[0], val[1] - target[1]]
            Jv = mp.matrix(2, 2)
            Ds = dlogT(a, b)
            for i in range(2):
                for c in range(2):
                    Jv[i, c] = val[i] * sum(rows[i][j] * Ds[j, c] for j in range(5))
            # least-squares step (Jv is rank 1): minimum-norm solution
            U, S, V = mp.svd_c(Jv)
            delta = [0, 0]
            for q in range(2):
                if abs(S[q]) > mp.mpf(10) ** -30:
                    coef = sum(mp.conj(U[i, q]) * res[i] for i in range(2)) / S[q]
                    delta = [delta[c] - coef * mp.conj(V[q, c]) for c in range(2)]
            a, b = a + delta[0], b + delta[1]
        s = point(a, b)
        val = [mp.fprod([s[j] ** r[j] for j in range(5)]) for r in rows]
    resid = max(abs(val[0] - target[0]), abs(val[1] - target[1]))
    T = mp.matrix(tans).T
    print("  ", name, "rank of dlog tangents along fibre:", rank(T, mp.mpf(10) ** -12),
          " fibre residual", mp.nstr(resid, 3))

print("(3) pairwise R_i + R_j and R_i cap R_j; distinct lines l_{R_i}(p)")
import sympy
K = {name: sympy.Matrix(kernel_basis(rows)) for name, rows in M.items()}
names = list(M)
for i in range(5):
    for j in range(i + 1, 5):
        Si = sympy.Matrix.vstack(K[names[i]], K[names[j]])
        rsum = Si.rank()
        inter = 3 + 3 - rsum
        print("   %-15s %-15s dim sum = %d, dim intersection = %d" % (names[i], names[j], rsum, inter))
a, b = rc(), rc()
D = dlogT(a, b)
lines = []
for name, rows in M.items():
    J = mp.matrix(rows) * D
    k = [J[0, 1], -J[0, 0]] if abs(J[0, 0]) + abs(J[0, 1]) > 0 else [J[1, 1], -J[1, 0]]
    v = [D[j, 0] * k[0] + D[j, 1] * k[1] for j in range(5)]
    lines.append(v)
mind = mp.inf
for i in range(5):
    for j in range(i + 1, 5):
        A = mp.matrix([lines[i], lines[j]]).T
        U, S, V = mp.svd_c(A)
        mind = min(mind, S[1] / S[0])
print("   min over pairs of sigma_2/sigma_1 for (l_i, l_j) at a random p:", mp.nstr(mind, 5),
      "(> 0: distinct lines)")

print("(4) freeness and no one-dimensional invariance")
pts = [(rc(), rc()) for _ in range(4)]
A = mp.matrix(5, 8)
for q, (a, b) in enumerate(pts):
    D = dlogT(a, b)
    for j in range(5):
        A[j, 2 * q] = D[j, 0]
        A[j, 2 * q + 1] = D[j, 1]
print("   rank of [dlog T_pW over 4 points] =", rank(A), "(5: W in no coset of a subtorus)")
# common vector v in all dlog T_pW: v = D_q c_q for all q -> linear system
B = mp.matrix(5 * 3, 2 * 4)
for q in range(1, 4):
    D0 = dlogT(*pts[0]); Dq = dlogT(*pts[q])
    for j in range(5):
        B[5 * (q - 1) + j, 0] = D0[j, 0]; B[5 * (q - 1) + j, 1] = D0[j, 1]
        B[5 * (q - 1) + j, 2 * q] = -Dq[j, 0]; B[5 * (q - 1) + j, 2 * q + 1] = -Dq[j, 1]
U, S, V = mp.svd_c(B)
print("   smallest singular value of the common-vector system:", mp.nstr(min(S), 5),
      "(> 0: no vector in every dlog T_pW, so no invariant subtorus)")
