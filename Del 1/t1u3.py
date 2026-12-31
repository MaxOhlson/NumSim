from scipy.integrate import solve_ivp
import numpy as np
import matplotlib.pyplot as plt

def ode_rhs(t, u):
    u1, u2 = u
    u_t = -0.05*u2 -9.82*np.sin(u1)
    return np.array([u2, u_t])

t0 = 0
t1 = 10
tspan = (0, 10)
tt = np.arange(t0, t1, 0.1)
y0 = np.array([0, 3])

sol = solve_ivp(ode_rhs, tspan, y0, t_eval=tt)

plt.plot(sol.t, sol.y[0])
plt.show()