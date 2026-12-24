import itertools, numpy as np
V = np.array([[1,0,0],[1,1,0],[0,1,0],[0,1,1],[0,0,1],[1,0,2],[1,3,7]]).T  # columns = points 1..7
n = V.shape[1]
col = [frozenset(t) for t in itertools.combinations(range(n),3) if abs(np.linalg.det(V[:,list(t)]))<1e-9]
print("collinear triples (1-based):", sorted(tuple(i+1 for i in sorted(t)) for t in col))
# matroid of W = ker V (dual); check simplicity of M = (M*)^*: no loops/parallels in M <=> no coloops/2-cocircuits in M*
r = lambda S: np.linalg.matrix_rank(V[:,list(S)]) if S else 0
cocirc = [S for k in (1,2) for S in itertools.combinations(range(n),k) if r(set(range(n))-set(S)) < 3]
print("M* cocircuits of size <=2:", cocirc)
# nontrivial lines pairwise intersections
lines = {}
for t in col:
    a,b = sorted(t)[:2]; L = frozenset(i for i in range(n) if r({a,b,i})<3); lines[L]=1
L = list(lines); print("lines:", [sorted(i+1 for i in l) for l in L])
print("pairwise meets:", [sorted(i+1 for i in (L[i]&L[j])) for i in range(len(L)) for j in range(i+1,len(L))])
