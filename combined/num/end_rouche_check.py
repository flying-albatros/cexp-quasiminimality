"""Numerical check of Proposition D' (End-Rouché) in COMBINED.md / PROP_D.md.

V_x = {Phi(y) = x} x W,  Phi = y1^2 + y2^2 + y3^2,  W = {a + sigma*b} a line in (C^*)^3.
Puncture sigma -> infinity has valuation vector v = (-1,-1,-1); local parameter tau = 1/sigma = e^w:
    y_j(w, k) = v_j*w + Log b_j + Log(1 + (a_j/b_j) e^w) + 2*pi*i*k_j      (e^{y_j} = a_j + b_j/tau).
Prediction: for theta = (1,0,0), p(omega) = Phi_3top(v*omega + 2*pi*i*theta) has the root
    omega0 = (2*pi/3)*(i - sqrt 2)   (Re < 0),
so for every x and every large K there is a solution with k = K*theta and w ~ K*omega0.
We find it by Newton from the predicted point and verify Phi(y) = x and e^y in W.
"""
import mpmath as mp
mp.mp.dps = 40
a = [mp.mpc(1.3, 0.4), mp.mpc(-0.7, 1.1), mp.mpc(0.5, -0.9)]
b = [mp.mpc(0.8, -0.3), mp.mpc(1.2, 0.6), mp.mpc(-1.1, 0.2)]
v = [-1, -1, -1]
theta = [1, 0, 0]
omega0 = (2 * mp.pi / 3) * (1j - mp.sqrt(2))

def y_of(w, k):
    return [v[j] * w + mp.log(b[j]) + mp.log(1 + (a[j] / b[j]) * mp.exp(w)) + 2j * mp.pi * k[j] for j in range(3)]

def Phi(y):
    return sum(t * t for t in y)

def solve(x, K):
    k = [K * t for t in theta]
    f = lambda w: Phi(y_of(w, k)) - x
    w = mp.findroot(f, K * omega0)
    y = y_of(w, k)
    # membership in W: e^{y_j} = a_j + sigma b_j for one common sigma
    sig = [(mp.exp(y[j]) - a[j]) / b[j] for j in range(3)]
    return w, y, abs(Phi(y) - x), max(abs(sig[j] - sig[0]) / abs(sig[0]) for j in range(3))

if __name__ == "__main__":
    print("omega0 =", mp.nstr(omega0, 8))
    print(f"{'x':>14} {'K':>5} {'w/K':>26} {'|w/K-omega0|':>13} {'|Phi-x|':>9} {'W-resid':>9} {'|y|':>9}")
    for x in [0, 1, 25 + 40j, -100j, 1e4]:
        for K in [2, 5, 20, 100, 1000]:
            w, y, r1, r2 = solve(mp.mpc(x), K)
            print(f"{str(x):>14} {K:>5} {mp.nstr(w / K, 10):>26} {float(abs(w / K - omega0)):13.2e} "
                  f"{float(r1):9.1e} {float(r2):9.1e} {float(mp.sqrt(sum(abs(t)**2 for t in y))):9.1f}")
