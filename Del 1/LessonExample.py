import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def ODE_rhs(t, u):
    u1, u2 = u
    u_t = np.array([u2, -3*u2-2*u1])
    return u_t

u0 = (2, 1)

t0 = 0
t1 = 10

tspan = (t0, t1)
tt = np.arange(t0, t1, 0.1)
vdp = solve_ivp(ODE_rhs, tspan, u0, t_eval=tt)

plt.plot(vdp.t, vdp.y[0], label = "u(t)")
plt.plot(vdp.t, vdp.y[1], label = "u'(t)")
plt.title("Mitt försök till lösning")
plt.xlabel("t")
plt.ylabel("u")
plt.legend()
plt.show()