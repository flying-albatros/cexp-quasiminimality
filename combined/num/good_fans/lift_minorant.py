"""Like lift_lp.py, but only tests whether the modification function f_N of each elementary lift N has a
linear minorant (the hypothesis of Theorem Q); no convexity test."""
import itertools, numpy as np
from scipy.optimize import linprog
src = open('lift_lp.py').read()
src = src.replace("            conv = None; nch = 0\n            if feas:", "            conv = None; nch = 0\n            if False:")
src = src.replace("    nconv = [o for o in out if o[4]]\n    print(f\"{name}: elementary lifts N = {len(out)}, with convex modification function = {len(nconv)}\")\n    for o in nconv: print(f\"    convex: loops(N*)={o[0]} parallel classes(N*)={o[1]} |cut|={o[2]}\")",
                  "    nf = [o for o in out if o[3]]\n    print(f\"{name}: elementary lifts N = {len(out)}, with a linear minorant of f_N = {len(nf)}\")\n    for o in nf[:8]: print(f\"    minorant: loops(N*)={o[0]} parallel classes(N*)={o[1]} |cut|={o[2]}\")")
exec(src)
