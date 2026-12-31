# 2:a ordningens ODE (se föreläsning)
#
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp
# Definiera högerledet hos ODEn
def oderhs(t,u,c,g):
    u1, u2 = u
    u_t = np.array([u2,-c*u2-g*np.sin(u1)])
    return u_t
# Set parameters
c = 0.5
g = 10
t0 = 0
#t0 = -10
t1 = 10
#t1 = 20
tspan = (t0, t1)
u0 = np.array([2.0, 0]) # initial values
tt = np.arange(t0, t1, 0.1) # Create timepoints for presentation
# Calling ode-solver
vdp = solve_ivp(oderhs, tspan, u0, t_eval=tt, args=(c,g))
#dp = solve_ivp(oderhs, tspan, u0, args=(c,g)) # This one without t_eval
# Plotta lösningen
# Tid lagras i vel.t och lösningen i vel.y .
# plottar y[0] och y[1], lösningen en array eftersom system
plt.plot(vdp.t, vdp.y[0], label="y(t)")
plt.plot(vdp.t, vdp.y[1], label="y'(t)")
plt.title('Ett system av ODE:er, demo')
plt.xlabel('t')
plt.ylabel('y')
plt.legend()
plt.show()
