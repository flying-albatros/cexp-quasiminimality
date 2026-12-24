"""Which rank-5 matroids N on 7 elements have M_tri as an elementary quotient, and for which of
them is the modification function f_M (f(-e_H) = -[H in modular cut]) the restriction to B(N)
of a convex function (h_P = f on every maximal chain cone), and is P full-dimensional (positive)?
If some N passes both, Theorem P with Sigma' = B(N) gives weak RI for B(M_tri)."""
import itertools, numpy as np
from scipy.optimize import linprog
V = np.array([[1,1,0,0,0,1,1],[0,1,1,1,0,0,3],[0,0,0,1,1,2,7]])
E = range(7); FULL = frozenset(E)
def rk_vec(S): return int(np.linalg.matrix_rank(V[:, sorted(S)])) if S else 0
subsets = [frozenset(s) for k in range(8) for s in itertools.combinations(E, k)]
rMs = {S: rk_vec(S) for S in subsets}                       # M*_tri (rank 3)
rM = {S: len(S) + rMs[FULL - S] - 3 for S in subsets}         # M_tri (rank 4)
def flats(r):
    return [S for S in subsets if all(r[S | {e}] > r[S] for e in E if e not in S)]
Ms_flats = set(flats(rMs))
def dual(r, rr): return {S: len(S) + r[FULL - S] - rr for S in subsets}
def rank2(L, blocks):
    def r(S):
        T = S - L
        if not T: return 0
        return 1 if any(T <= B for B in blocks) else 2
    return {S: r(S) for S in subsets}
def partitions(items, allowed):
    items = sorted(items)
    if not items: yield []; return
    a = items[0]
    for B in allowed:
        if a in B and B <= frozenset(items):
            for rest in partitions(set(items) - B, allowed): yield [B] + rest
results = []
seen = set()
for L in [frozenset()] + [frozenset({i}) for i in E]:
    allowed = [F - L for F in Ms_flats if L < F or (not L and F)]
    allowed = [B for B in allowed if B and rMs[B | L] <= 2 and (B | L) in Ms_flats]
    for blocks in partitions(set(E) - L, allowed):
        if len(blocks) < 2: continue
        key = (L, frozenset(blocks))
        if key in seen: continue
        seen.add(key)
        rNs = rank2(L, blocks); rN = dual(rNs, 2)
        if rN[FULL] != 5 or any(rN[frozenset({e})] == 0 for e in E): continue   # loopless N
        # elementary quotient check: r_N(T)-r_N(S) >= r_M(T)-r_M(S) for S<=T (enough: single additions)
        if not all(rN[S | {e}] - rN[S] >= rM[S | {e}] - rM[S] for S in subsets for e in E if e not in S):
            continue
        FN = [H for H in flats(rN) if H and H != FULL]
        cut = {H: int(rM[H] == rN[H] - 1) for H in FN}
        A = np.array([[-1.0 if i in H else 0.0 for i in E] for H in FN]); b = -np.array([cut[H] for H in FN], float)
        # positivity: maximise t s.t. sum_H m >= cut + t
        res = linprog(c=[0]*7 + [-1], A_ub=np.hstack([A, np.ones((len(FN), 1))]), b_ub=b,
                      A_eq=[[1]*7 + [0]], b_eq=[1], bounds=[(None, None)]*7 + [(None, 1)])
        feas = res.status == 0; tmax = -res.fun if feas else None
        # convexity: every maximal chain of flats admits m in P with equality on the chain
        conv = None
        if feas:
            byrank = {k: [H for H in FN if rN[H] == k] for k in range(1, 5)}
            chains = [c for c in itertools.product(*[byrank[k] for k in range(1, 5)])
                      if all(c[i] < c[i + 1] for i in range(3))]
            conv = True
            for c in chains:
                Aeq = [[1]*7] + [[1.0 if i in H else 0.0 for i in E] for H in c]
                beq = [1] + [cut[H] for H in c]
                r2 = linprog(c=[0]*7, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*7)
                if r2.status != 0: conv = False; break
        results.append((sorted(L), [sorted(B) for B in blocks], sum(cut.values()), feas, tmax, conv))
print(f"candidate N (M_tri an elementary quotient): {len(results)}")
for L, bl, ncut, feas, t, conv in results:
    print(f"L={L} blocks={bl} |cut|={ncut} P_nonempty={feas} max_slack={None if t is None else round(t,4)} convex={conv}")
good = [r for r in results if r[3] and r[5] and r[4] > 1e-9]
print("N giving convex AND positive modification function:", len(good))
