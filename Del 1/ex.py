import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def ode_rhs(t, y):
    return 1.8*y*(1 - (y/10000))

h = 0.1

def rk4(f, y0, tt):
    timeVector = tt
    solutionMatrix = np.zeros((len(timeVector), len(y0)))
    solutionMatrix[0,:] = y0
    
    for i in range(len(timeVector) -1):
        ti = timeVector[i]
        t2 = timeVector[i+1]
        yi = solutionMatrix[i]
        k1 = f(ti, yi)
        k2 = f(ti + h/2, yi + 0.5*h*k1)
        k3 = f(ti + h/2, yi + 0.5*h*k2)
        k4 = f(t2, yi +h*k3)
        ans = yi + (h/6)*(k1 + 2*k2 + 2*k3 +k4)
        solutionMatrix[i+1] = ans
    return timeVector, solutionMatrix


y0 = np.array([10])
ts = 0
te = 8
tspan = (ts, te)
tt = np.arange(ts, te, h)

sol = rk4(ode_rhs, y0, tt)

plt.plot(sol[0], sol[1])
plt.xlabel("t")
plt.ylabel("y(t)")
plt.show()