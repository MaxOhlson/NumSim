import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def oderhs(t, u):
    u1, u2 = u
    u_t = np.array([u2, -u1])
    return u_t

t0 = 0
t1 = 100

tspan = (t0, t1)

u0 = np.array([1, 0])

tt = np.arange(t0, t1, 0.1)

vdp = solve_ivp(oderhs, tspan, u0, t_eval=tt)

plt.plot(vdp.t, vdp.y[0], label = "u(t)")
plt.plot(vdp.t, vdp.y[1], label = "u'(t)")
plt.title("Mitt försök till lösning")
plt.xlabel("t")
plt.ylabel("u")
plt.legend()
plt.show()