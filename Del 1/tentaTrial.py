from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
import numpy as np

def odeRHS(t, u, c, d):
    u1, u2 = u
    u_t = np.array([u2, c*(1-u1**2)*u2 - d*u1])
    return u_t

c = 10
d = 0.5

t0 = 0
t1 = 100

tspan = (t0, t1)

u0 = np.array([0, -0.5])

tt = np.arange(t0, t1, 0.1)

vdp = solve_ivp(odeRHS, tspan, u0, t_eval=tt, args=(c,d))
plt.plot(vdp.t, vdp.y[0], label="u(t)")
plt.plot(vdp.t, vdp.y[1], label="u'(t)")
plt.title("Mitt försök till lösning")
plt.xlabel("t")
plt.ylabel("u")
plt.legend()
plt.show()

