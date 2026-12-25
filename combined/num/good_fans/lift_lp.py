"""For a corank-3 matroid M (given by a rank-3 vector configuration realising M*), enumerate all
corank-2 matroids N with M an elementary quotient of N (equivalently N* a rank-2 elementary quotient
of M*), and test whether the modification function f (div f = B(M) on B(N)) is the restriction of a
convex function: LP on every maximal chain of flats of N (as in ../matroid/quotient_lp.py).
Any convex N gives B(M) = B(N) ._st Y(P), hence goodness of B(M) by Theorem P-flat (GOOD_FANS.md)."""
import itertools, sys, numpy as np
from scipy.optimize import linprog

def analyse(name, cols):
    V = np.array(cols, float).T; n = V.shape[1]; E = range(n); FULL = frozenset(E)
    subsets = [frozenset(s) for k in range(n + 1) for s in itertools.combinations(E, k)]
    rMs = {S: (int(np.linalg.matrix_rank(V[:, sorted(S)], tol=1e-9)) if S else 0) for S in subsets}
    r3 = rMs[FULL]
    rM = {S: len(S) + rMs[FULL - S] - r3 for S in subsets}
    flats = lambda r: [S for S in subsets if all(r[S | {e}] > r[S] for e in E if e not in S)]
    Ms_flats = set(flats(rMs))
    dual = lambda r, rr: {S: len(S) + r[FULL - S] - rr for S in subsets}
    def rank2(L, blocks):
        return {S: (0 if not (S - L) else (1 if any((S - L) <= B for B in blocks) else 2)) for S in subsets}
    def partitions(items, allowed):
        items = sorted(items)
        if not items: yield []; return
        a = items[0]
        for B in allowed:
            if a in B and B <= frozenset(items):
                for rest in partitions(set(items) - B, allowed): yield [B] + rest
    out = []; seen = set()
    for L in [frozenset()] + [frozenset({i}) for i in E]:
        allowed = [F - L for F in Ms_flats if (L < F or (not L and F))]
        allowed = list({B for B in allowed if B and rMs[B | L] <= 2 and (B | L) in Ms_flats})
        for blocks in partitions(set(E) - L, allowed):
            if len(blocks) < 2: continue
            key = (L, frozenset(blocks))
            if key in seen: continue
            seen.add(key)
            rNs = rank2(L, blocks); rN = dual(rNs, 2)
            if rN[FULL] != n - 2 or any(rN[frozenset({e})] == 0 for e in E): continue
            if not all(rN[S | {e}] - rN[S] >= rM[S | {e}] - rM[S] for S in subsets for e in E if e not in S):
                continue
            FN = [H for H in flats(rN) if H and H != FULL]
            cut = {H: int(rM[H] == rN[H] - 1) for H in FN}
            A = np.array([[-1.0 if i in H else 0.0 for i in E] for H in FN]); b = -np.array([cut[H] for H in FN], float)
            feas = linprog(np.zeros(n), A_ub=A, b_ub=b, A_eq=[[1]*n], b_eq=[1], bounds=[(None, None)]*n).status == 0
            conv = None; nch = 0
            if feas:
                byrank = {k: [H for H in FN if rN[H] == k] for k in range(1, n - 2)}
                def chains(prefix, k):
                    if k == n - 2: yield prefix; return
                    for H in byrank[k]:
                        if not prefix or prefix[-1] < H: yield from chains(prefix + [H], k + 1)
                conv = True
                for c in chains([], 1):
                    nch += 1
                    Aeq = [[1]*n] + [[1.0 if i in H else 0.0 for i in E] for H in c]
                    if linprog(np.zeros(n), A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[1] + [cut[H] for H in c],
                               bounds=[(None, None)]*n).status != 0:
                        conv = False; break
            out.append((sorted(i + 1 for i in L), [sorted(i + 1 for i in B) for B in blocks], sum(cut.values()), feas, conv))
    nconv = [o for o in out if o[4]]
    print(f"{name}: elementary lifts N = {len(out)}, with convex modification function = {len(nconv)}")
    for o in nconv: print(f"    convex: loops(N*)={o[0]} parallel classes(N*)={o[1]} |cut|={o[2]}")
    sys.stdout.flush()
    return out

cfg = {
 "M_tri (control)": [(1,0,0),(1,1,0),(0,1,0),(0,1,1),(0,0,1),(1,0,2),(1,3,7)],
 "non-Fano dual": [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)],
 "(M(K4)+generic point) dual": [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1),(2,3,7)],
}
A = [np.array([0.,0,1]), np.array([1.,0,1]), np.array([3.,0,1])]
B = [np.array([0.,1,1]), np.array([2.,1,1]), np.array([5.,1,1])]
P1 = np.cross(np.cross(A[0], B[1]), np.cross(A[1], B[0])); P2 = np.cross(np.cross(A[0], B[2]), np.cross(A[2], B[0]))
P3 = np.cross(np.cross(A[1], B[2]), np.cross(A[2], B[1]))
cfg["Pappus dual"] = [tuple(v) for v in A + B] + [tuple(P / np.abs(P).max()) for P in (P1, P2, P3)]
for k, v in cfg.items(): analyse(k, v)
