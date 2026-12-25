"""For corank-3 matroids M = dual of a rank-3 point configuration, list the elements v whose modular
cut in M\\v is principal (Corollary MR's reduction step), and test principal-reducibility."""
import itertools, numpy as np
from fractions import Fraction

def matroid_from_vectors(cols):
    V = np.array(cols, dtype=float).T
    n = V.shape[1]; E = frozenset(range(n))
    subsets = [frozenset(s) for k in range(n + 1) for s in itertools.combinations(range(n), k)]
    rs = {S: (int(np.linalg.matrix_rank(V[:, sorted(S)], tol=1e-9)) if S else 0) for S in subsets}
    r = int(rs[E])
    return n, subsets, {S: len(S) + rs[E - S] - r for S in subsets}      # rank function of the dual M

def flats(ground, rk):
    G = frozenset(ground)
    out = []
    for k in range(len(G) + 1):
        for S in itertools.combinations(sorted(G), k):
            S = frozenset(S)
            if all(rk[S | {e}] > rk[S] for e in G - S): out.append(S)
    return out

def principal_elements(ground, rk):
    G = frozenset(ground); rG = rk[G]; res = []
    for v in sorted(G):
        if rk[G - {v}] < rG: continue                                    # coloop
        Fv = [H for H in flats(G - {v}, rk) if H != G - {v}]
        cut = [H for H in Fv if rk[H | {v}] == rk[H]]
        mins = [H for H in cut if not any(K < H for K in cut)]
        if len(mins) <= 1: res.append(v)
    return res

def reducible(ground, rk, memo={}):
    G = frozenset(ground)
    if G in memo: return memo[G]
    corank = len(G) - rk[G]
    if corank <= 2: memo[G] = (True, []); return memo[G]
    for v in principal_elements(G, rk):
        ok, path = reducible(G - {v}, rk)
        if ok: memo[G] = (True, [v] + path); return memo[G]
    memo[G] = (False, []); return memo[G]

configs = {
    "M_tri (triangle + side points + generic)": [(1,0,0),(1,1,0),(0,1,0),(0,1,1),(0,0,1),(1,0,2),(1,3,7)],
    "non-Fano": [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)],
    "M(K4) + generic point": [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1),(2,3,7)],
    "3 lines concurrent at 1, a 4th line {3,5,6}, + generic": [(0,0,1),(1,0,1),(2,0,1),(0,1,1),(0,2,1),(1,1,1),(2,2,1),(3,7,1)],
    "Pappus": [(0,0,1),(1,0,1),(3,0,1),(0,1,1),(1,1,1),(3,1,1)],   # placeholder, replaced below
    "two disjoint 3-lines + 2 generic": [(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,2,1),(2,4,1),(3,1,7),(5,2,3)],
    "uniform U(3,8)^* (generic 8 points)": [(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,2,3),(2,5,1),(3,1,4),(1,7,2)],
}
# Pappus configuration: points on two lines y=0 and y=1 (in affine coords), plus three intersection points
A = [np.array([0.,0,1]), np.array([1.,0,1]), np.array([3.,0,1])]
B = [np.array([0.,1,1]), np.array([2.,1,1]), np.array([5.,1,1])]
cross = lambda p, q: np.cross(p, q)
def meet(l1, l2): return np.cross(l1, l2)
P1 = meet(cross(A[0], B[1]), cross(A[1], B[0])); P2 = meet(cross(A[0], B[2]), cross(A[2], B[0])); P3 = meet(cross(A[1], B[2]), cross(A[2], B[1]))
configs["Pappus"] = [tuple(v) for v in A + B + [P1/np.abs(P1).max(), P2/np.abs(P2).max(), P3/np.abs(P3).max()]]
for name, cols in configs.items():
    n, subsets, rM = matroid_from_vectors(cols)
    E = frozenset(range(n))
    simple = all(rM[frozenset({e})] == 1 for e in E) and all(rM[frozenset(p)] == 2 for p in itertools.combinations(range(n), 2))
    pe = principal_elements(E, rM)
    ok, path = reducible(E, rM, {})
    print(f"{name}: n={n}, rank M={rM[E]}, corank={n - rM[E]}, M simple={simple}, "
          f"principal elements={[v+1 for v in pe]}, principal-reducible={ok} path={[v+1 for v in path]}")

# ---- convex (not necessarily principal) modification functions: LP test over all deletions ----
from scipy.optimize import linprog
def convex_elements(ground, rk):
    G = frozenset(ground); out = []
    for v in sorted(G):
        if rk[G - {v}] < rk[G]: continue
        Ev = sorted(G - {v}); idx = {e: i for i, e in enumerate(Ev)}
        Fv = [H for H in flats(G - {v}, rk) if H and H != G - {v}]
        cut = {H: int(rk[H | {v}] == rk[H]) for H in Fv}
        A = np.array([[-1.0 if e in H else 0.0 for e in Ev] for H in Fv]); b = -np.array([cut[H] for H in Fv], float)
        nE = len(Ev); rr = rk[G - {v}]
        byr = {t: [H for H in Fv if rk[H] == t] for t in range(1, rr)}
        def chains(prefix, t):
            if t == rr: yield prefix; return
            for H in byr[t]:
                if not prefix or prefix[-1] < H: yield from chains(prefix + [H], t + 1)
        ok = linprog(np.zeros(nE), A_ub=A, b_ub=b, A_eq=[[1]*nE], b_eq=[1], bounds=[(None, None)]*nE).status == 0
        if ok:
            for ch in chains([], 1):
                Aeq = [[1]*nE] + [[1.0 if e in H else 0.0 for e in Ev] for H in ch]
                if linprog(np.zeros(nE), A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[1] + [cut[H] for H in ch],
                           bounds=[(None, None)]*nE).status != 0:
                    ok = False; break
        if ok: out.append(v)
    return out
print("--- elements with convex modification function (LP) ---")
for name in ["non-Fano", "M(K4) + generic point", "Pappus", "M_tri (triangle + side points + generic)"]:
    n, subsets, rM = matroid_from_vectors(configs[name]); E = frozenset(range(n))
    print(f"{name}: convex elements = {[v+1 for v in convex_elements(E, rM)]}")
