import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

y0 = np.array([0, -0.5])
c = 10
d = 0.5
h = 0.1
t0 = 0
t1 = 50
tspan = (t0, t1)
tt = np.arange(t0, t1, h)

def ode_rhs (t, y):
    y1,y2 = y
    y_t = c*(1-(y1**2))*y2 -d*y1
    return np.array([y2, y_t])

sol = solve_ivp(ode_rhs, tspan, y0, t_eval=tt)
plt.plot(sol.t, sol.y[0,:])
plt.xlabel("t")
plt.ylabel("y")
plt.show()