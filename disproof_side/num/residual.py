# Residual one-variable loophole: can ALL zeros of H(x,.) lie on special curves V(T) for many x?
# Test H with an iterated top exponential where the special family is as rich as possible:
#   H(x,y) = e^{e^y} - e^{x} * (e^y - x)   ... special family: e^y = x + 2 pi i k gives e^{e^y}=e^x
#   but on it H = e^x(1 - (e^y - x)) = e^x(1 - 2 pi i k) != 0 except never; so no special zeros.
# Second test, designed to have special zeros: H(x,y) = e^{e^y} - e^{x} + (e^y - x)*(e^y - x - 1)
#   special zeros: e^y = x (k=0) gives H = 0.  Count zeros of H(x,.) in a box vs special ones.
import numpy as np, warnings; warnings.filterwarnings("ignore")
def H(x,y):  return np.exp(np.exp(y)) - np.exp(x) + (np.exp(y)-x)*(np.exp(y)-x-1)
def Hy(x,y):
    w=np.exp(y); return np.exp(w)*w + w*(2*w-2*x-1)
def zeros(x, R=3.0, T=12.0, n=40):
    found=[]
    for a in np.linspace(-R,R,n):
        for b in np.linspace(-T,T,4*n):
            y=a+1j*b
            for _ in range(40):
                d=H(x,y)/Hy(x,y); y=y-d
                if not np.isfinite(y): break
                if abs(d)<1e-13: break
            if np.isfinite(y) and abs(H(x,y))<1e-9 and abs(y.real)<=R and abs(y.imag)<=T \
               and all(abs(y-z)>1e-6 for z in found): found.append(y)
    return found
rng=np.random.default_rng(3)
for _ in range(6):
    x = complex(rng.uniform(-2,2), rng.uniform(-2,2))
    Z = zeros(x)
    special = [z for z in Z if abs(np.exp(z)-x) < 1e-6]
    print(f"x={x:.2f}: zeros in box {len(Z)}, special (e^y = x) {len(special)}, non-special {len(Z)-len(special)}")
