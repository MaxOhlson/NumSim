import numpy as np
from scipy.optimize import fsolve
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def ode_rhs(t, u):
    u1, u2 = u
    u_t = -3*u2 -2*u1
    return np.array([u2, u_t])

u0 = np.array([2,1])
t0 = 0
t1 = 10
h = 0.1


tspan = (t0, t1)
tt = np.arange(t0, t1, h)

sol = solve_ivp(ode_rhs, tspan, u0, t_eval=tt)

plt.plot(sol.t, sol.y[0])
plt.xlabel("t")
plt.ylabel("y(t)")
plt.show()

