"""For each corank-3 matroid M of the survey and each element v, test whether the modification function
f_v of B(M) over B(M\\v) has a LINEAR MINORANT (LP feasibility of P = {m : sum m = 1,
sum_{i in H} m_i >= [H in cut] for all proper flats H of M\\v}, conventions of ../matroid/quotient_lp.py).
This is the only hypothesis on f_v needed by Theorem Q (GOOD_FANS.md), besides div f_v = B(M) >= 0."""
import itertools, numpy as np
from scipy.optimize import linprog
exec(open('principal_survey.py').read().split("for name, cols in configs.items():")[0])
for name, cols in configs.items():
    n, subsets, rM = matroid_from_vectors(cols); E = frozenset(range(n))
    res = []
    for v in range(n):
        Ev = sorted(E - {v})
        Fv = [H for H in flats(E - {v}, rM) if H and H != E - {v}]
        cut = {H: int(rM[H | {v}] == rM[H]) for H in Fv}
        A = np.array([[-1.0 if e in H else 0.0 for e in Ev] for H in Fv]); b = -np.array([cut[H] for H in Fv], float)
        r = linprog(np.zeros(len(Ev)), A_ub=A, b_ub=b, A_eq=[[1] * len(Ev)], b_eq=[1], bounds=[(None, None)] * len(Ev))
        res.append(r.status == 0)
    print(f"{name}: elements v with a linear minorant of f_v: {[v + 1 for v in range(n) if res[v]]} (of {n})")
